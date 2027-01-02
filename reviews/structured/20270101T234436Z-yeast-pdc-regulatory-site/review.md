# Can the pyruvate and pyruvamide structures identify which yeast enzymes form acetoin?

- Review: 20270101T234436Z-yeast-pdc-regulatory-site
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2027-01-01T23:44:19.039314Z
- Finished UTC: 2027-01-01T23:44:36.666273Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The three yeast decarboxylases share the residues around the two pyruvates in the Pdc1 D28A model. Pdc6 lacks the Tyr157 hydroxyl near pyruvamide in a separate brewery structure. These observations distinguish two ligand sites but leave five acetoin assignments unverified.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: The complete yeast acetoin pathway, the three exact mappings, three detailed mechanisms and all rendered links. I compared the sequences with the structure files, checked the strain labels against the pyruvate table and assessed whether either fusion study identifies an acetoin catalyst.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 0c359d774d9c55ee8c89200e4b0f4c474f713e5d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-440 | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml | maintained | pyruvate fermentation to acetoin III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | Rendered all 330 records. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-440 | All source mappings agree with the earlier export. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-pdc-regulatory-site-0101/kgx | passed | True | gomodel:YeastPathways_PWY3O-440 | The independently exported 21,126 edges and 6,877 nodes match the page downloads. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-440 | Ruff checks passed. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-440 | The closed schema validated 330 records. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-440 | All identifier and label policies passed for 330 records. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-440 | History checks passed for all record events. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | All 330 records agree with the generated pages. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-440 | Project validation passed for all 330 records. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-440 | 8527 passed, 3 skipped, 22 warnings. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-440 | The curation commit passed whitespace checks. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The record has 54 participants, 16 reactions, 199 edges including 38 predictions and 126 references. The PDC1, PDC5 and PDC6 mappings agree with their S288C protein records.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The Pdc1 models and the brewery structure show different ligand contacts. The pyruvamide pocket near Tyr157 differs among isozymes. The residues near the Cys221 ligand agree. The activation assays do not locate an incoming aldehyde.

I aligned the three 563-residue reference sequences with the three deposited polymers. Two scoring matrices gave the same numbering without gaps. I then measured distances between ligand and protein heavy atoms across all chains of each deposited model. At a cutoff of 5 Å the four catalytic pyruvates in 2VK1 give 12 distinct positions in total. Each regulatory pyruvate gives the same 11. The count depends on the cutoff. Position 285 differs in Pdc5 and lies just outside the regulatory set. The two pyruvamides in 1QPB occupy different sites. One contacts Tyr157 and the other lies near the cofactor. The structures show neither acetaldehyde condensation nor a binding pose for an incoming aldehyde.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-440.

Conserved pyruvate contacts and the response to an analogue cannot establish acetoin formation by Pdc5 or Pdc6. The recombinant pyruvate omission experiment limits assignment of the two-aldehyde reaction to Pdc1.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-440.

All 199 pathway links and 29 detailed links resolve. The export preserves 1,495 direct and 181 endpoint evidence entries. The three mechanisms retain 153 evidence entries. All 20,927 edges outside this record are unchanged.

## Findings

### isozyme-carboligation: Resolve the five remaining isozyme-specific acetoin side reactions

major / open / confirmed; issue key: acetoin-20261212-isozyme-carboligation.

The six imported assignments share citations to unresolved yeast preparations. A brewery preparation formed acetoin from acetaldehyde. The recombinant study reported no measurable acetoin without pyruvate for wild type, D28A and E477Q. This control limits extrapolation from the mixed reaction to acetaldehyde-only condensation. The brewery result does not identify Pdc1. Neither study isolates Pdc5 or Pdc6 for either reaction.

Disposition: All three reference sequences agree near the two modeled pyruvates. The brewery analogue and the spontaneous fusion cannot identify which native isozyme makes acetoin. The recombinant omission control still limits the Pdc1 assignment with acetaldehyde alone. The four Pdc5 and Pdc6 assignments still need product measurements with each substrate pair.

## Recommended Actions And Acceptance Checks

### resolve-carboligation

Check forward acetoin measurements for Pdc1 with acetaldehyde alone and for Pdc5 and Pdc6 with either substrate pair. Verify the protein identity, reactants present and product readout. Retain the brewery and mixed-substrate measurements under their own preparation identities.

- Separate PDC isozyme decarboxylation from acetoin carboligation evidence.
- Persist justified changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml; Complete maintained record including source mappings, enzyme qualifiers, reaction detail, and evidence for each link. | supports | The record has 54 participants, 16 reactions, 199 edges including 38 predictions and 126 references. The PDC1, PDC5 and PDC6 mappings agree with their S288C protein records. |
| predecessor | reviews/structured/20270101T152752Z-yeast-acetoin-stereochemistry/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The preceding review retained five conditional decarboxylase assignments. It distinguished acetoin formation from the corresponding diols from the two proposed carbon–carbon bond forming reactions. |
| projection | pages/records/gomodel_YeastPathways_PWY3O-440.html; Acetoin record page, 199 pathway links and 29 reaction detail links, browser, map, index and graph downloads. | supports | All 199 pathway links and 29 detailed links resolve. The export preserves 1,495 direct and 181 endpoint evidence entries. The three mechanisms retain 153 evidence entries. All 20,927 edges outside this record are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-pdc-regulatory-site-0101-application.json; Application for the twenty reduction coefficients. The preceding application is research/causal_graphs/2026-12-10/yeast-bdh1-oxidation-0101-application.json. | supports | Ten existing edges gain evidence on the two pockets, the activation assays and the fusion strains. The five conditional assignments retain their prediction labels. The identities, coefficients and endpoint qualifiers are unchanged. |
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
| acetoin-profile-pdc6-soluble | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A826–G826 and M826 | supports | For P26263 (PDC6), four maps provided a measurement. The estimated cytosolic fraction in each was 1.0. Two maps were unquantified. This result cannot exclude a minor pool elsewhere. |
| acetoin-profile-design | PMID:41330938; Results, steady-state maps, Figure 1a–b and Methods, Yeast strains and Cytosolic pool analysis | supports | Unperturbed W303-derived yeast was mapped in three biological replicates with two technical replicates each. The authors estimated the cytosolic fraction using intensities weighted by protein recovery across all seven fractions. |
| acetoin-profile-release | PMID:41330938; Results, recovery in the cytosol fraction, Figure 1 and Supplementary Figure 1 callout | supports | Some organelle contents entered the supernatant. The authors specifically caution that damaged nuclei can release proteins into this fraction. Conversely, cytosolic complexes may sediment with organelles. A recovery estimate need not equal the fraction in the cytosol of intact cells. |
| acetoin-profile-supernatant | PMID:28658629; Table S2A row 1352, A–M, O, Q, S, U and individual peptide counts V–BO | supports | The single-protein group 1403 identifies Pdc6 in three of four total lysates and all four postmitochondrial supernatants. Neither mitochondrial fraction yielded a quantified value in this experiment. The corresponding mean intensity cells L and M are blank. |
| acetoin-profile-ratio | PMID:28658629; Table S2B row 676, A–Q, and Table S2C row 1329, A–K | supports | A separate mitochondrial comparison identified Pdc6 in group 1529 with 12 unique peptides and 49.2% sequence coverage. The four log2 ratios of purified to crude fractions are 0.35428, −0.10090, 0.14086 and 0.04100. The mean is 0.10881. The authors retained this group in class 1. |
| acetoin-profile-classification | DOI:10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, row 2638, A–B, F, L–M, AO–AX and BH. Compare Table S2A row 1352. | supports | Pdc6 appears in List A and in the high-confidence mitochondrial set. The two zero mitochondrial intensities summarize a survey with zero quantified replicates in those fractions. A different measurement supplies the class 1 assignment. Column BH gives no submitochondrial site. |
| acetoin-profile-pdc1-soluble | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A141–G141 and M141 | supports | P06169 (PDC1) has a mean cytosolic fraction of 0.9317 with standard deviation 0.0036 across six measurements. The complementary estimate of 0.0683 combines the sedimented fractions. |
| acetoin-profile-group | PMID:28658629; Table S2A row 2293 (A–D, I), S2G row 820 (A–D, M) and S2H row 823 (A–D) | supports | Group 2344 of the subcellular survey and group 934 of the submitochondrial survey each include both YLR044C and YLR134W. The leading accession is P06169 in both. Neither group assigns a mitochondrial signal to Pdc1 or Pdc5 individually. |
| acetoin-profile-depleted | PMID:28658629; Table S2B rows 3072 and 3191, A–Q. Table S2C rows 2210 and 2259, A–K. | supports | The mitochondrial comparison distinguishes Pdc1 and Pdc5, reporting 107 and 6 unique peptides, respectively. Each of the four log2 ratios of purified to crude mitochondrial abundance is negative for both proteins. The means are −2.485 and −2.696. Neither protein entered the filtered class 1 set. |
| acetoin-profile-pdc5-soluble | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A456–G456 and M456 | supports | P16467 (PDC5) has a mean cytosolic fraction of 0.7759 with standard deviation 0.3850 across six measurements. The mean masks considerable variation among maps. |
| acetoin-profile-marker | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A59–F59. Compare Supplementary Data 2, (B) row 39 and Supplementary Data 3, SVM predictions row 59. | supports | The classifier assigns Pdc1 to the cytosol with very high confidence. Pdc1 itself was a cytosolic marker. The classification is not independent confirmation of the marker annotation. The recovery estimate comes from a separate calculation. |
| acetoin-profile-identity | DOI:10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, A–B, F, H and AS, AX, BJ in rows 4310, 4400 and 2638 | supports | The sequence for each of Pdc1, Pdc5 and Pdc6 matches its reviewed yeast reference. The group numbers change between experiments. Pdc1 and Pdc5 share groups 2344 and 934 in two experiments but have separate groups 2419 and 2469 in the purified versus crude mitochondrial comparison. |
| acetoin-profile-dispersion | PMID:28658629; Table S2B K676–L676 and L2, compared with Table S2C H1329–K1329 | supports | Column L is headed SEM. For Pdc6 its value of 0.19136 matches the sample standard deviation of the four log2 ratios. The standard error calculated from those four values is 0.09568. Membership in the authors’ class does not demonstrate a specific intramitochondrial location. |
| acetoin-profile-marker-list | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx; Supplementary Data 2, (B) row 39 and (A) rows 729, 1099 and 1503. | supports | All three reference labels say cytosol. Among these isozymes only Pdc1 is listed as a compartment marker. The labels for Pdc5 and Pdc6 in the reference table are not classifier outputs. |
| acetoin-profile-linked-pools | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx; Supplementary Data 3, MC split rows 981, 1543 and 1718, columns A–S. Check ReferenceMaps_normalized_data row 112 and SVM predictions row 59. | supports | The means, standard deviations and counts of measured maps agree with Supplementary Data 1. Only Pdc1 has a complete set of sedimented profiles and an SVM call among these three. Its classifier score of 0.9938 and cytosolic recovery of 0.9317 are distinct quantities. |
| acetoin-profile-raw-isozymes | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt lines 192, 538 and 925 with header counted. Check majority IDs, peptide counts and all six LFQ maps. | supports | The Pdc1, Pdc5 and Pdc6 rows contain single accessions with 35, 5 and 1 unique peptides, respectively. Pdc5 has zero cytosolic intensity in map 1 and zero sedimented intensities in map 5. For Pdc6 only maps 1, 2, 4 and 6 have signal, all in the cytosolic fraction. Zero intensity is not proof of absence. |
| acetoin-profile-six-profiles | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip; Supplementary Data 14, Steady State Maps, domqc_settings, YeastMarkers and AnalysedDatasets, 0/1 normalized data. Compare Supplementary Data 3 row 112. | supports | The profile settings exclude the cytosol channel. The 36 Pdc1 normalized values agree with division by each map’s six-fraction total. The paper separately weights seven fractions by protein recovery for the cytosolic estimate. Raw intensity ratios alone cannot reproduce that estimate. |
| acetoin-profile-classification-method | https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/PMC5494306.1.xml; Morgenstern et al., Figures 1 and 2, high-confidence set criteria and Table S2 legend, parts A–C. | supports | The filtered class 1 group required greater than 20% coverage and standard deviation below 0.75. Subcellular profiling and the four-replicate purified versus crude comparison have distinct depositions, PXD006128 and PXD006151. The experiments do not measure acetoin. |
| acetoin-profile-fraction-control | https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc1.pdf; Document S1, Figure S5A, third ratio panel, pp. 12–13, and Table S4A, third block, p. 18. | supports | Figure S5A includes a Pdc6 ratio point. The separate Pdc6 entry at YGR087C in Table S4A is in regular type. The caption reserves boldface for proteins selected for additional experimental validation. The point does not by itself demonstrate mitochondrial import. |
| acetoin-profile-third-table | https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc4.xlsx; Table S3, Legend &amp; Footnotes and High-confidence mito. proteome, A318–J318. | supports | The list includes P26263 at YGR087C without a submitochondrial assignment. Columns G through I give the same rounded whole-cell copy numbers as Table S2D row 1506. These numbers are not copies within mitochondria. |
| acetoin-profile-precision | PMID:28658629; Table S2C H2210–K2210 and H2259–K2259, compared with Table S2B K3072–L3072 and K3191–L3191. | supports | For Pdc1 and Pdc5, column L also reproduces the sample standard deviation of the four ratios, 0.43907 and 0.14372. Dividing by two gives the standard errors. The site assignment does not depend on a significance test inferred from that heading. |
| acetoin-profile-whole-cell | PMID:28658629; Table S2D row 1506, A–N and Table S2E row 1506, A–I. Compare Table S1 row 2638, AZ–BD. | supports | In the absolute quantification experiment Pdc6 has its own group 1588 with eight unique peptides. The estimates round to 101, 106 and 487 copies per cell on glucose, galactose and glycerol. The authors grade their accuracy as medium. No compartment was assigned by these counts. |
| pdc-cycle-prep | PMID:22300533; Experimental procedures, overexpression and purification of YPDC variants. References 22 (DOI 10.1021/bi002855u) and 24. | supports | The authors expressed yeast PDC in Escherichia coli BL21(DE3). The YPDC reference protein carried a C-terminal His6 tag. Their purification citation includes Liu et al. The article distinguishes this preparation from the substituted proteins. |
| pdc-cycle-lineage | PMID:17182735; Materials and Methods, bacterial strains and plasmids and purification of proteins. Reference 36 (DOI 10.1021/bi002855u). | supports | This laboratory identifies pET22b(+)-pdcI as its source of C-terminal His6 yeast PDC and cites the same Liu et al. preparation. This supports the Pdc1 assignment by provenance. The complete sequence of the later assay sample remains unverified. |
| pdc-cycle-assay | PMID:22300533; Experimental procedures, determination of YPDC activity. Table 1, YPDC row. | supports | The assay coupled acetaldehyde from pyruvate to alcohol dehydrogenase and followed NADH loss at 340 nm with ThDP and Mg²⁺ present. Table 1 reports a turnover number of 60 per second per subunit for YPDC. |
| pdc-cycle-hill | PMID:22300533; Table 1, YPDC row and footnote d. Results, steady-state kinetics. | supports | The reference enzyme shows substrate activation with a Hill coefficient of 1.88 ± 0.06 and half-maximal rate at 1.1 ± 0.2 mM pyruvate. The C221E/C222A row is a prior double-mutant result. |
| pdc-cycle-route | PMID:22300533; Introduction, first paragraph and discussion of Scheme 1A. Compare Discussion on the 310 nm signal. | supports | The authors describe pyruvate addition to bound ThDP to give lactyl-ThDP, decarboxylation to an enamine and formation of hydroxyethyl-ThDP before acetaldehyde release. The cofactor participates throughout the catalytic cycle. |
| pdc-cycle-nmr | PMID:22300533; Results, transient-state NMR paragraph for YPDC and Figure 8, bottom two traces and caption. Compare Figure 9. | supports | The authors report lactyl-ThDP, hydroxyethyl-ThDP and ThDP after quenching YPDC with pyruvate at 35 ms. They group hydroxyethyl-ThDP and enamine in the steady-state interpretation. The 54.4% and 59% values in the upper traces belong to E51D and E477Q. |
| pdc-cycle-quench | PMID:15888311; Review, discussion of acid quenching and the E1 component of the Escherichia coli pyruvate dehydrogenase complex near Figure 6. | context_only | The review explains that acid quenching can convert enamine into hydroxyethyl-ThDP. This example supplies a methodological caution for the yeast spectra. It does not measure either intermediate in yeast. |
| pdc-cycle-reverse | PMID:19476485; Figure 9 and adjacent text on mixing yeast PDC with acetaldehyde. | context_only | The authors assign a signal near 310 nm after adding acetaldehyde to yeast PDC to the iminopyrimidine form of hydroxyethyl-ThDP. They credit unpublished observations. The reverse experiment gives neither a forward release rate nor an isozyme assignment. |
| pdc-cycle-identity | CHEBI:58939; ChEBI 255, term CHEBI:58939, label, definition, chemrof:generalized_empirical_formula and chemrof:charge. | supports | ChEBI defines the hydroxyethyl adduct as a dianion with formula C14H20N4O8P2S. The specified charge describes the chosen formal representation. The entry does not specify the configuration of the hydroxyethyl group. |
| pdc-cycle-balance | CHEBI:58939; ChEBI 255, formula and charge fields for CHEBI:58937, CHEBI:58939 and CHEBI:15343. | supports | The dianions of ThDP and hydroxyethyl-ThDP differ by C2H4O, the formula of acetaldehyde. Regeneration of one ThDP with release of one acetaldehyde conserves atoms and charge. This is a formal balance check. |
| pdc-cycle-site | PMID:19246454; Results, comparison of PYR–ScPDC D28A and E477Q structures around Table 1 and discussion of the regulatory site. | supports | The paper assigns pyruvate near Cys221 in both variants and near thiamine diphosphate in D28A. It considers an equilibrium between covalent and noncovalent binding at the regulatory site. The Kluyveromyces lactis complex used a substrate analogue. |
| pdc-cycle-d28 | DOI:10.2210/pdb2vk1/pdb; 2VK1, _atom_site, author chains A–D, Cys221 SG, TPP 600 C2, PYR 602 and 603 CA. | supports | Across the four D28A chains the mean separation of PYR 603 from Cys221 is 2.12 Å. A different ligand, PYR 602, lies a mean 1.69 Å from ThDP C2. The two positions distinguish regulatory and catalytic sites. |
| pdc-cycle-e477 | DOI:10.2210/pdb2vk8/pdb; 2VK8, _chem_comp and _atom_site, chains A–D, Cys221 SG and 2OP 1566 CA. | context_only | The E477Q model places 2OP at distances of 1.955–2.107 Å from Cys221. The deposit names this component (2S)-2-hydroxypropanoic acid. The paper interprets a pyruvate adduct here. The component code alone cannot establish pyruvate identity. |
| pdc-cycle-early | PMID:8180188; MED abstract, C221S, C222S and double-substitution comparison. | context_only | The authors report loss of substrate activation with C221S and retention with C222S in yeast PDC. These comparisons concern particular substitutions. The abstract does not establish the same response for every change at residue 221. |
| pdc-cycle-late | PMID:28170226; MED abstract, steady-state and transient measurements of six variants including C221A/C222A. | context_only | The later study reports residual activation in all tested variants and associates covalent binding with efficient activation. It distinguishes a faster transition from an absolute requirement for the covalent bond. |
| pdc-cycle-kin | PMID:11412092; MED abstract, kinetic interpretation of D28 and E477 variants. | context_only | The authors interpret the variant data as compatible with catalysis by enzyme that has yet to undergo substrate activation. The proposed kinetic model allows more than one catalytic route. |
| pdc-cycle-pur1 | PMID:23423327; pp. 9442–9445, purified proteins, Figure 2 and Table 2, ScPDC1. | supports | Purified Pdc1 showed a sigmoidal response to pyruvate with a Hill coefficient of 1.9. The authors interpret the response as substrate activation during decarboxylation. The assay coupled acetaldehyde reduction to NADH loss. |
| pdc-cycle-ext1 | PMID:22904058; pp. 7542–7543, pyruvate assay and Table 4, IMZ030, footnote a. | supports | An independent extract expressing untagged Pdc1 gave a Hill coefficient of 1.9 ± 0.1 for pyruvate. The authors used a separate fit for the Michaelis constant and maximum rate. The extract measurement does not locate a regulatory site. |
| pdc-cycle-pur5 | PMID:23423327; pp. 9442–9445, purified proteins, Figure 2 and Table 2, ScPDC5. | supports | Purified Pdc5 showed a sigmoidal response to pyruvate with a Hill coefficient of 1.6. The authors interpret the response as substrate activation during decarboxylation. The assay coupled acetaldehyde reduction to NADH loss. |
| pdc-cycle-ext5 | PMID:22904058; pp. 7542–7543, pyruvate assay and Table 4, IMZ024, footnote a. | supports | An independent extract expressing untagged Pdc5 gave a Hill coefficient of 2.3 ± 0.2 for pyruvate. The authors used a separate fit for the Michaelis constant and maximum rate. The extract measurement does not locate a regulatory site. |
| pdc-cycle-pur6 | PMID:23423327; pp. 9442–9445, purified proteins, Figure 2 and Table 2, ScPDC6. | supports | Purified Pdc6 showed a sigmoidal response to pyruvate with a Hill coefficient of 1.7. The authors interpret the response as substrate activation during decarboxylation. The assay coupled acetaldehyde reduction to NADH loss. |
| pdc-cycle-ext6 | PMID:22904058; pp. 7542–7543, pyruvate assay and Table 4, IMZ031, footnote a. | supports | An independent extract expressing untagged Pdc6 gave a Hill coefficient of 2.2 ± 0.1 for pyruvate. The authors used a separate fit for the Michaelis constant and maximum rate. The extract measurement does not locate a regulatory site. |
| pdc-cycle-pyr | RHEA:45484; Rhea RDF, 45485/rh:substrates → 45484_L/rh:contains1 → Participant_45484_compound_3719/rh:compound → Compound_3719. | supports | Rhea 45485 specifies pyruvate (CHEBI:15361) as a substrate with coefficient 1. |
| pdc-cycle-hyd | RHEA:45484; Rhea RDF, 45485/rh:substrates → 45484_L/rh:contains1 → Participant_45484_compound_3249/rh:compound → Compound_3249. | supports | Rhea 45485 specifies H(+) (CHEBI:15378) as a substrate with coefficient 1. |
| pdc-cycle-ald | RHEA:45484; Rhea RDF, 45485/rh:products → 45484_R/rh:contains1 → Participant_45484_compound_3952/rh:compound → Compound_3952. | supports | Rhea 45485 specifies acetaldehyde (CHEBI:15343) as a product with coefficient 1. |
| pdc-cycle-gas | RHEA:45484; Rhea RDF, 45485/rh:products → 45484_R/rh:contains1 → Participant_45484_compound_4391/rh:compound → Compound_4391. | supports | Rhea 45485 specifies CO2 (CHEBI:16526) as a product with coefficient 1. |
| pdc-cycle-mixed-variants | PMID:17083961; PMC1702321, author manuscript, sections 2.4 and 3.2, Figures 5–6 and Table 1 discussion. | context_only | The E477Q and D28A acetoin assays included acetaldehyde and started with pyruvate. Product identification included GC-MS and proton NMR. A wild-type yield appears in the introductory discussion. The variant results leave the five native isozyme assignments open. |
| pdc-cycle-different-product | PMID:26022970; MED abstract, stated objective and product in the pdc-null background. | context_only | The altered Pdc1 experiment measured phenylacetylcarbinol. Its outcome does not resolve acetoin production by an individual isozyme. |
| pdc-cycle-two-readouts | PMID:11327837; MED abstract, C221A/C222A steady-state and progress-curve observations. | context_only | The authors describe loss of the steady-state activation signature in C221A/C222A and a lag in progress curves. The later variant study reports residual activation. These results caution against declaring activity or activation absolutely dependent on a single bond. |
| pdc-cycle-order | PMID:11900538; MED abstract, transitions in wild-type yeast PDC and E477Q. | context_only | The authors distinguish two transitions and propose that regulatory and active-site binding can occur in either order. An effect of added acetaldehyde on conformation is insufficient to establish formation of acetoin from two acetaldehydes. |
| pdc-cycle-histidine | PMID:9477949; MED abstract, Hill coefficients in the H92 substitution series. | context_only | Substituting glycine, alanine or cysteine for H92 reduced the reported Hill coefficient from 2.0 to 1.2–1.3. These measurements support a change in the response to substrate and provide no assay of the two acetoin routes. |
| acetoin-control-construct | PMID:11412091 https://doi.org/10.1021/bi002856m; p. 7370, Enzyme Purification, WT and E477Q | supports | The recombinant wild type and E477Q each carried a C-terminal His₆ tag. Both came from E. coli BL21 and underwent metal affinity purification. The article does not report complete sequences for the preparations used in the assays. |
| acetoin-control-d28prep | PMID:11412091 https://doi.org/10.1021/bi002856m; p. 7370, Enzyme Purification, D28A and D28N | supports | The authors expressed both Asp28 variants in E. coli BL21 and purified them by salt fractionation and anion exchange. They describe the C-terminal His₆ tag specifically for wild type and E477Q. |
| acetoin-control-assays | PMID:11412091 https://doi.org/10.1021/bi002856m; pp. 7370–7371, YPDC Assays and p. 7373, Studies of Acetolactate Production | context_only | Different coupled assays followed acetaldehyde and acetoin. For acetoin, butanediol dehydrogenase coupled product reduction to NADH loss. Adding acetolactate decarboxylase allowed the authors to estimate acetolactate by subtraction. |
| acetoin-control-omission | PMID:11412091 https://doi.org/10.1021/bi002856m; p. 7372, Results, final sentence on acetoin production before Figure 4 on p. 7373 | supports | The authors report no measurable acetoin without pyruvate for wild-type yeast PDC, E477Q or D28A. They do not include D28N in that statement. The result concerns these preparations under the assay conditions and supplies no numerical upper bound. |
| acetoin-control-sensitivity | PMID:11412091 https://doi.org/10.1021/bi002856m; p. 7373, Studies of Acetolactate Production, wild type at pH 5.1 | context_only | The authors place a possible wild-type acetolactate rate of 0.01 unit/mg at the sensitivity limit. That estimate concerns the difference between two assays. It cannot set a detection threshold for acetoin when pyruvate was omitted. |
| acetoin-control-lag | PMID:11412091 https://doi.org/10.1021/bi002856m; p. 7375, Discussion, Acetoin Production by Wild-Type YPDC and Its Variants | supports | With pyruvate present, more wild-type enzyme shortened the delay before acetoin appeared. Added acetaldehyde eliminated it. The authors describe these circular dichroism traces without showing them. They attribute the delay to accumulation of acetaldehyde. |
| acetoin-control-wtKm | PMID:11412091 https://doi.org/10.1021/bi002856m; p. 7372, Table 2 notes a and b and pp. 7375–7376, Discussion of wild-type rates | supports | Rapid acetaldehyde production prevented a direct determination of its apparent Km for wild-type acetoin formation. The estimate of about 5 mM assumes constant acetaldehyde accumulation. The authors caution that the actual value could be lower. |
| acetoin-control-e477response | PMID:11412091 https://doi.org/10.1021/bi002856m; pp. 7371–7372, Results and Figure 2A–B, E477Q | supports | Adding acetaldehyde during pyruvate turnover increased the E477Q acetoin rate about 54-fold. The authors report only about a 10% increase for wild type. The E477Q acetaldehyde series in Figure 2A retained pyruvate and the pyruvate series in Figure 2B retained acetaldehyde. |
| acetoin-control-e477cd | PMID:11412091 https://doi.org/10.1021/bi002856m; p. 7373, Figure 4 and Results on circular dichroism | supports | Adding pyruvate to E477Q and acetaldehyde produced a negative circular dichroism signal assigned to acetoin. The signal persisted after heating. The separate acetolactate signal from Asp28 variants changed on heating. |
| acetoin-control-d28a | PMID:11412091 https://doi.org/10.1021/bi002856m; pp. 7372–7373, Results on D28A and Figure 3A–B | supports | D28A formed acetoin as added acetaldehyde increased at fixed pyruvate. With acetaldehyde present, the pyruvate series showed a rising rate followed by a decline. The figure distinguishes acetoin, acetolactate and acetaldehyde formation. |
| acetoin-control-inhibition | PMID:11412091 https://doi.org/10.1021/bi002856m; p. 7372, Table 2, pyruvate dependence of D28A acetoin formation and Results for Figure 3B | supports | The D28A acetoin rate increased at low pyruvate and declined at higher pyruvate. The fit gives a half-saturation concentration of 0.96 mM and an inhibition constant near 12 mM. The residual rate stayed above zero. These values describe a kinetic fit to this variant. |
| acetoin-control-d28n | PMID:11412091 https://doi.org/10.1021/bi002856m; p. 7372, Table 1 footnote c and Results on D28N | context_only | D28N also formed acetoin with both substrates. Its acetoin row used a different pyruvate concentration from the table heading. The reported substrate inhibition did not permit a reliable limiting rate at high pyruvate. D28N was a separate preparation from D28A. |
| acetoin-control-contrast | PMID:11412091 https://doi.org/10.1021/bi002856m; pp. 7373–7374, Studies of Acetolactate Production and Figure 5 | context_only | D28A and D28N produced substantial acetolactate as well as acetoin. The authors report no detectable acetolactate with E477Q in the pH range tested. Heating the Asp28 products could convert acetolactate into racemic acetoin. |
| acetoin-control-standard | PMID:11412091 https://doi.org/10.1021/bi002856m; p. 7371, circular dichroism methods and p. 7374, Table 3 | context_only | The authors calibrated acetoin ellipticity by assuming 50% enantiomeric excess for wild type at pH 6.0. The wild-type entry of 50.00% in Table 3 is therefore a calibration point. It cannot independently confirm the stereochemical composition of a brewery preparation. |
| acetoin-control-chiral | PMID:11412091 https://doi.org/10.1021/bi002856m; p. 7374, Table 3, acetoin column at pH 6.0 and abstract | context_only | The paper assigns the excess to the R enantiomer. Relative to the assumed wild-type value of 50%, the authors estimated 65.76% for E477Q, 63.86% for D28A and 53.52% for D28N at pH 6.0. All four values describe mixtures. |
| acetoin-control-partition | PMID:11412091 https://doi.org/10.1021/bi002856m; pp. 7375 and 7379, Discussion of acetoin formation and post-decarboxylation rates | supports | The authors propose that the enamine formed after carbon dioxide loss can react with acetaldehyde to give acetoin. The E477Q rate comparison supports a slow step after decarboxylation on the acetaldehyde branch. The comparison does not time individual steps in wild type. |
| acetoin-control-companion | PMID:11412090 https://pubmed.ncbi.nlm.nih.gov/11412090/; Abstract, substitutions and exchange at C2 | context_only | The companion yeast decarboxylase study lists D28A and E477Q among four active-site substitutions. It reports altered kinetic constants without a detectable change in C2 hydrogen exchange for those two variants. It does not list D28N among the four. |
| acetoin-control-abstract | PMID:11412091 https://pubmed.ncbi.nlm.nih.gov/11412091/; Indexed abstract, carboligation products and variant rate comparison. | context_only | The abstract distinguishes acetoin from acetolactate and compares E477Q, D28A and D28N. It reports higher acetoin rates for E477Q and D28N than for wild type. The omission result comes from the Results section of this same paper. |
| acetoin-pool-branch | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; Baykal et al., Figure 1, arrows from the enamine and labels beneath the products. | context_only | In the proposed mechanism the ThDP-bound enamine adds to acetaldehyde to give acetoin. Addition to a second pyruvate gives acetolactate. Protonation of the enamine instead leads toward acetaldehyde release. |
| acetoin-pool-start | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; Section 2.4, first and last sentences for the yeast variants and initiation of acetoin formation. | supports | The D28A and E477Q yeast enzymes were supplied with 100 mM acetaldehyde, MgCl₂ and thiamine diphosphate at pH 6.0. Addition of 20 mM pyruvate started the assay. These measurements cannot establish condensation of acetaldehyde alone. |
| acetoin-pool-dprep | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; Sections 2.4 and 2.8, D28A concentration and preparation. | supports | The yeast D28A preparation was present at 3.35 mg/mL. The authors refer to an earlier purification protocol for this variant. They explicitly describe a His₆ tag for E477Q only among the two yeast preparations. |
| acetoin-pool-eprep | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; Sections 2.4 and 2.8, E477Q concentration and purification. | supports | The yeast E477Q preparation carried a C-terminal His₆ tag and was purified on Talon resin. Its assay concentration was 0.24 mg/mL. The D28A comparison used a different protein concentration. |
| acetoin-pool-ident | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; Section 3.2, opening paragraph and Figure 5, curves a–d. | supports | The authors confirmed acetoin by GC-MS and proton NMR. The D28A and E477Q traces c and d show negative circular dichroism near 278 nm, assigned to an excess of R-acetoin. The two positive traces belong to bacterial E1 variants. |
| acetoin-pool-dgc | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; Section 3.2 and Table 1, YPDC-D28A row, Acetoin column and footnotes a and b. | supports | The authors report 68% acetoin yield for D28A and 88% enantiomeric excess in favor of R-acetoin by chiral gas chromatography. Table 1 reports the yield in parentheses. The chromatograms in Figure 6 omit D28A. |
| acetoin-pool-egc | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; Section 3.2, Table 1, YPDC-E477Q Acetoin column, and Figure 6, middle trace. | supports | The authors report 98% acetoin yield and 94% R enantiomeric excess for E477Q. In Figure 6 the yeast preparation gives a larger R peak than S peak. The racemic reference and the bacterial E636Q comparison occupy separate traces. |
| acetoin-pool-split | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; Section 3.2, paragraph after Table 1, D28A proton NMR comparison. | supports | With both substrates present the authors found a 30 to 70 molar ratio of acetolactate to acetoin for D28A. They suggest diversion to acetolactate helps explain the lower acetoin yield. The ratio compares the amounts of two different products. |
| acetoin-pool-heat | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; Section 3.3, opening discussion of acetolactate stability and circular dichroism. | context_only | The authors report conversion of heated acetolactate to racemic acetoin. They estimated acetolactate enantiomeric excess from circular dichroism. Its thermal behavior limits interpretation of an acetoin signal without product controls. |
| acetoin-pool-loss | PMID:33881948 https://pubmed.ncbi.nlm.nih.gov/33881948/; Europe PMC MED 33881948, resultList.result[0].abstractText, H14 and H14-02 comparison. | context_only | In H14-02, lacking PDC1 and PDC5, Zhang et al. report a 40.91% drop in total pyruvate decarboxylase activity and a 12.79-fold increase in acetoin concentration relative to H14. The abstract reports similar trends in the second haploid background. |
| acetoin-pool-diol | PMID:33881948 https://pubmed.ncbi.nlm.nih.gov/33881948/; Europe PMC MED 33881948, resultList.result[0].abstractText, final product comparisons. | context_only | The H14 parent yielded very little 2,3-butanediol. The double deletion strain H14-02 contained 1.420 ± 0.063 g/L of this diol. The abstract does not separate acetoin formation from its subsequent conversion or report a Pdc6 product assay. |
| acetoin-pool-drain | PMID:19966022 https://pubmed.ncbi.nlm.nih.gov/19966022/; Europe PMC MED 19966022, resultList.result[0].abstractText, BDH1 and BDH2 deletions. | context_only | Loss of BDH1 increased acetoin and decreased 2,3-butanediol in two yeast strains under two growth conditions. The authors found no significant change in either pool after loss of BDH2. Acetoin concentration therefore depends on the enzymes that consume it. |
| acetoin-pool-alternative | PMID:2180695 https://pubmed.ncbi.nlm.nih.gov/2180695/; Europe PMC MED 2180695, resultList.result[0].abstractText, initial separation and product assignments. | context_only | Two NADPH-dependent enzymes purified from the cytosolic fraction of baker’s yeast reduced diacetyl to different acetoin enantiomers. One formed R-acetoin and the other S-acetoin. Neither activity was assigned to a PDC gene. |
| acetoin-pool-wine | PMID:19329666 https://pubmed.ncbi.nlm.nih.gov/19329666/; Europe PMC MED 19329666, resultList.result[0].abstractText, comparison of native and altered Bdh1. | context_only | In a glycerol-overproducing wine strain, Ehsani et al. attributed conversion of 85 to 90% of accumulated acetoin to 2,3-butanediol to increased levels of native or altered Bdh1. This separate background cannot quantify acetoin consumption in H14-02. |
| acetoin-aldehyde-single | PMID:8828822 https://pubmed.ncbi.nlm.nih.gov/8828822/; Abstract, first two sentences, purification and subunit comparison | supports | The haploid S. cerevisiae strain YSH 4.127-1A expressed only PDC1 among the three structural genes. Its purified enzyme was a homotetramer of about 240 kDa. The brewer’s enzyme in this comparison had two sizes of subunit at a similar total mass. |
| acetoin-aldehyde-kinetics | PMID:8828822 https://pubmed.ncbi.nlm.nih.gov/8828822/; Abstract, kinetic comparison and substrate response in the haploid preparation | supports | The haploid preparation gave a sigmoidal rate curve with increasing substrate. With pyruvamide the curve became hyperbolic. The authors report similar kinetic behavior for the two preparations. The abstract gives no measurement of acetoin formation. |
| acetoin-aldehyde-forms | PMID:8257682 https://doi.org/10.1021/bi00212a012; NLM abstract, first and second sentences. Compare the preparation and curves in Figure 1. | supports | Stivers and Washabaugh measured acetoin formation from acetaldehyde labeled at C1 with hydrogen, deuterium or tritium. The S. carlsbergensis mixture and the separated α₄ fraction differed in kinetic parameters and isotope effects. The authors compared each with and without pyruvamide. |
| acetoin-aldehyde-alpha | PMID:8257682 https://doi.org/10.1021/bi00212a012; NLM abstract, third and fourth sentences, primary isotope effects in the α₄ fraction | supports | From the dependence of the deuterium isotope effect on acetaldehyde concentration, the authors estimated an intrinsic isotope effect of 4.1 for removal of the proton from the α carbon of enzyme-bound hydroxyethyl-ThDP. This is a kinetic inference about the donor. |
| acetoin-aldehyde-coupling | PMID:8257682 https://doi.org/10.1021/bi00212a012; NLM abstract, last sentence, interpretation of carbon isotope discrimination. Compare the mixed-substrate method on p. 13475. | supports | The authors favor coupling proton removal to carbon–carbon bond formation. They argue against rate-limiting formation of a discrete enamine before addition. The carbon isotope experiment included pyruvate and cannot by itself establish the mechanism with acetaldehyde alone. |
| acetoin-aldehyde-label | PMID:7577997 https://pubmed.ncbi.nlm.nih.gov/7577997/; Indexed abstract, first two sentences, single turnover with pyruvamide | context_only | With pyruvate and S. carlsbergensis decarboxylase, acetaldehyde and solvent reached 43 ± 4% and 54 ± 2% of the initial specific radioactivity of ThDP labeled with tritium at C2. These measurements concern acetaldehyde production. |
| acetoin-aldehyde-cleavage | PMID:7577997 https://pubmed.ncbi.nlm.nih.gov/7577997/; Indexed abstract, sentences 3–4, fate of the ThDP C2 hydron | context_only | The authors report at most 3% return of the abstracted hydron to C2. They propose transfer to the α carbon of bound hydroxyethyl-ThDP followed by cleavage to acetaldehyde and bound ThDP. This experiment followed cleavage in the direction of aldehyde release. |
| acetoin-aldehyde-solvent | PMID:7577998 https://pubmed.ncbi.nlm.nih.gov/7577998/; Abstract, single-turnover cofactor reprotonation and the one- to ten-turnover product comparison | context_only | The solvent tritium discrimination ratio for reprotonation of ThDP at C2 was 1.0 in a single turnover. For acetaldehyde the ratio rose from 0.39 in one turnover to 0.86 in ten. The authors infer distinct protonation events for the cofactor and the adduct in the brewery preparation. |
| acetoin-aldehyde-sum | CHEBI:58939 https://www.ebi.ac.uk/chebi/CHEBI%3A58939; ChEBI 255, CHEBI:58939 and CHEBI:58937, formulas and charges. Compare the formula of CHEBI:15343. | supports | Hydroxyethyl-ThDP has formula C14H20N4O8P2S and charge −2. Addition of one neutral acetaldehyde to the ThDP dianion gives this composition. The formula cannot specify the proton transfers or the configuration of the adduct. |
| acetoin-aldehyde-boundary | RHEA:54364 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, 54365 equation and RXN3O-470 cross-reference, 54364_L contains2 and 54364_R contains1 | supports | Rhea 54365 links to RXN3O-470. Two molecules of acetaldehyde (CHEBI:15343) give one acetoin (CHEBI:15688). The equation leaves both the enzyme and the configuration of acetoin unspecified. |
| acetoin-aldehyde-abstract | PMID:8257682 https://pubmed.ncbi.nlm.nih.gov/8257682/; NLM AbstractText, primary hydrogen isotope effects and final carbon isotope interpretation. Compare the printed method on p. 13475. | supports | The NLM abstract linked by the original reading gives the estimate of 4.1 for the intrinsic deuterium isotope effect. The estimate applies to removal of a proton from the adduct. The 1.10 ± 0.02 carbon discrimination comes from a distinct mixed-substrate assay. Neither number is a fraction of product derived from one substrate. |
| acetoin-aldehyde-thesis | WRAP 110304 https://wrap.warwick.ac.uk/id/eprint/110304/; Bornemann, Warwick thesis (1992), pp. 91–93, Figures 2.61 and 2.62 and Table 2.8, YPDC column and footnotes b and c. | context_only | With acetaldehyde alone, proton NMR did not detect acetoin from commercial yeast enzyme. Gas chromatography gave a relative initial rate of 0.001% against the pyruvate decarboxylation reference of 100%. The mixed substrates gave 0.05% in the same column. These normalized rates cannot set a detection limit for the recombinant assay. |
| acetoin-bdh1-gene | UniProtKB:P39714 https://rest.uniprot.org/uniprotkb/P39714.json; Entry 195, genes[0], organism and uniProtKBCrossReferences[20]. | supports | The reviewed S288C BDH1 product maps to YAL060W and SGD S000000056. The reference sequence does not identify the allele in each assay strain. |
| acetoin-bdh1-master | UniProtKB:P39714 https://rest.uniprot.org/uniprotkb/P39714.json; Entry 195, catalytic activity, RHEA:24340 and evidence PMID 10938079. | supports | The entry links Bdh1 to the R,R-diol and R-acetoin pair. Its equation places the diol on the left. The graph follows the reduction measured with NADH in the cited study. |
| acetoin-bdh1-enzyme | PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/; Europe PMC MED 10938079, abstract, YAL060W expression and product analysis. | supports | The authors purified the dimer after expressing YAL060W from an inducible multicopy plasmid. They resolved products by gas chromatography. |
| acetoin-bdh1-pair | PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/; Europe PMC MED 10938079, abstract, reduction of racemic acetoin. | supports | With NADH, purified YAL060W product reduced R-acetoin to (2R,3R)-2,3-butanediol and S-acetoin to meso-2,3-butanediol. The reported kinetic constants apply to the mixture. |
| acetoin-bdh1-reverse | PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/; Europe PMC MED 10938079, abstract, oxidation of the two diols. | supports | In reverse assays, the R,R and meso diols gave R- and S-acetoin, respectively, with NAD⁺. NADP did not substitute. The enzyme did not oxidize the resulting acetoins further to diacetyl in that assay. |
| acetoin-bdh1-prep | PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render; p. 1708, purification of Bdh1p and the two tagged preparations. | supports | The authors purified untagged Bdh1p from WV36-405 lacking ARA1 and carrying pYES2-BDH1. They prepared the His-tagged protein and the Fdh1 fusion separately. |
| acetoin-bdh1-rates | PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render; p. 1708, Table 2, R- and S-acetoin and diacetyl rows. | supports | For yeast Bdh1p, the reported Michaelis constants were 3 ± 0.6 mM for the acetoin mixture and 60 ± 2 mM for diacetyl. Turnover numbers were 1,625 ± 83 and 1,735 ± 165 per second, respectively. The table does not resolve the two acetoin rates. |
| acetoin-bdh1-product | PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render; pp. 1709–1710, Results and Fig. 1A, diacetyl with purified Bdh1p. | supports | With NADH and a formate dehydrogenase regeneration system, purified Bdh1p converted diacetyl to (2R,3R)-2,3-butanediol in 95% yield. The authors also detected a small amount of R-acetoin. |
| acetoin-bdh1-spike | PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render; p. 1711, Fig. 2A and B and legend. | supports | After the authors added the meso and S,S diols, their peaks separated from the R,R product of the purified enzyme reaction. This control distinguishes the diol stereoisomers. |
| acetoin-bdh1-filtrate | PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render; p. 1710, Results, yeast alcohol dehydrogenase products and filtrate experiment. | supports | The authors report that yeast alcohol dehydrogenase formed S-acetoin from diacetyl and that treating the filtrate with Bdh1p gave meso-2,3-butanediol. The main text describes the result. The supplementary traces were not checked separately. |
| acetoin-bdh1-profile | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; p. 674, Fig. 3A–D and legend, culture supernatants at 71 hours. | supports | In the FY834 series, supernatants from cells lacking BDH1 showed two prominent acetoin peaks, with R larger than S. The strong R,R-diol peak in wild type persisted after loss of BDH2 alone but was absent from the corresponding position in both BDH1 deletion traces. |
| acetoin-bdh1-residual | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; p. 674, Results below Fig. 3, separate 70-hour comparison of FY derivatives. | supports | With BDH1 deleted, additional loss of ARA1 lowered meso-diol from 0.18 ± 0.03 to 0.120 ± 0.006 g/L. R,R-diol was barely detectable in both strains. Neither acetoin enantiomer differed significantly between them. |
| acetoin-bdh1-ratio | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; pp. 678–679, Discussion, acetoin ratios and reference 4. | context_only | The authors compare an R to S acetoin ratio of 3.1 in BDH1 deletion strains with 3.3 attributed to the brewery decarboxylase study of Chen and Jordan. Similar ratios cannot identify a specific PDC gene product. |
| acetoin-bdh1-stereo | CHEBI:15686 https://www.ebi.ac.uk/chebi/CHEBI%3A15686; ChEBI 255, CHEBI:15686 and CHEBI:15687, subclass relations, labels and InChIKeys. | supports | R- and S-acetoin are distinct stereoisomers under the common acetoin term CHEBI:15688. An assignment to the parent term leaves the configuration unspecified. |
| acetoin-bdh1-diols | CHEBI:15686 https://www.ebi.ac.uk/chebi/CHEBI%3A15686; ChEBI 255, CHEBI:16982 and CHEBI:75460, labels, synonyms and InChIKeys. | supports | The two diols have the same formula and distinct stereochemical identifiers. CHEBI:75460 is the meso form, also named (2R,3S)-butane-2,3-diol. CHEBI:16982 is the R,R form. |
| acetoin-bdh1-formation | GO:0045151 https://amigo.geneontology.org/amigo/term/GO:0045151; GO:0045151, label and definition. | supports | The process includes chemical reactions that form acetoin. It does not specify the source of the four carbons. |
| acetoin-bdh1-disubstrates | RHEA:22902 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, RHEA:22902, equation and substrates for master 22900. | supports | The directional reaction uses butane-2,3-dione (CHEBI:16583), NADH(2-) (CHEBI:57945), hydron (CHEBI:15378). Each participant has coefficient one. |
| acetoin-bdh1-diproducts | RHEA:22902 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, RHEA:22902, equation and products for master 22900. | supports | The directional reaction releases (R)-acetoin (CHEBI:15686), NAD(1-) (CHEBI:57540). Each participant has coefficient one. |
| acetoin-bdh1-rrsubstrates | RHEA:24342 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, RHEA:24342, equation and substrates for master 24340. | supports | The directional reaction uses (R)-acetoin (CHEBI:15686), NADH(2-) (CHEBI:57945), hydron (CHEBI:15378). Each participant has coefficient one. |
| acetoin-bdh1-rrproducts | RHEA:24342 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, RHEA:24342, equation and products for master 24340. | supports | The directional reaction releases (R,R)-butane-2,3-diol (CHEBI:16982), NAD(1-) (CHEBI:57540). Each participant has coefficient one. |
| acetoin-bdh1-mesosubstrates | RHEA:75421 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, RHEA:75421, equation and substrates for master 75419. | supports | The directional reaction uses (S)-acetoin (CHEBI:15687), NADH(2-) (CHEBI:57945), hydron (CHEBI:15378). Each participant has coefficient one. |
| acetoin-bdh1-mesoproducts | RHEA:75421 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, RHEA:75421, equation and products for master 75419. | supports | The directional reaction releases meso-butane-2,3-diol (CHEBI:75460), NAD(1-) (CHEBI:57540). Each participant has coefficient one. |
| acetoin-tracer-lot | PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3; Methods, pp. 727–728, yeast preparation and isolation of acetoin. | supports | Juni fractionated an extract of dried brewery yeast D-422 with ethanol. After isolation, the acetoin tested negative for residual acetaldehyde and pyruvate. The study gives no PDC gene assignment. |
| acetoin-tracer-control | PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3; Results, p. 728, tests for acetolactate in the yeast preparation. | supports | Added α-acetolactate released carbon dioxide at the spontaneous rate. A β-keto acid test did not detect acetolactate after acetoin had accumulated from pyruvate and acetaldehyde. The tests cannot exclude a transient or low-abundance intermediate. |
| acetoin-tracer-fragments | PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3; Table I and discussion of periodate cleavage, pp. 730–731. | supports | With [2-¹⁴C]acetaldehyde and unlabeled pyruvate, periodate cleavage of acetoin yielded acetaldehyde from the alcohol carbon and its methyl group and acetic acid from the carbonyl carbon and its methyl group. The respective specific activities were 15,300 and 1,820 on the same scale. |
| acetoin-tracer-inference | PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3; Equations 1 and 2 and discussion following Table II, pp. 729–731. | supports | Juni interprets the stronger labeling of the alcohol side of acetoin as evidence for loss of carbon dioxide from pyruvate before condensation. The proposed alternative through acetolactate predicts stronger labeling on the carbonyl side. |
| acetoin-tracer-workup | PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3; Results, p. 731, optical rotation control immediately before Table II. | supports | Both fragments retained some label. Repeating an earlier alkaline isolation procedure with bacterial acetoin changed its specific rotation from −81° to −41°. This is a workup control. It does not quantify carbon redistribution in the yeast sample. |
| acetoin-tracer-yield | PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3; Table III and accompanying text, pp. 732–733, paired 20 minute rows. | supports | At 20 minutes the reported acetoin yield relative to pyruvate use was 10.3% with added acetaldehyde and 4.6% without it. Carbon dioxide evolution provided the estimate of pyruvate use and declined with added acetaldehyde. Both conditions contained pyruvate. |
| acetoin-tracer-series | PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3; Acetoin Formation and Carboxylase Activity, pp. 732–733. | supports | Five yeast extracts gave similar ratios of acetoin to estimated pyruvate consumption. Limited fractionation failed to separate acetoin formation from decarboxylase activity. This does not identify the active protein. |
| acetoin-tracer-bound | DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233; Introduction, p. 79, equations 1–3. | supports | The authors propose that enzyme-bound thiamine diphosphate accepts pyruvate and that decarboxylation yields bound hydroxyethyl-ThDP. Their second reaction releases acetaldehyde and regenerates the cofactor. These equations describe a model. |
| acetoin-tracer-attack | DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233; Introduction, p. 79, equation 4 and definition of AMC. | supports | The authors propose a competing reaction of bound hydroxyethyl-ThDP with free acetaldehyde. Their equation returns thiamine diphosphate and forms acetylmethylcarbinol, their name for acetoin. It does not resolve the proton transfers. |
| acetoin-tracer-purity | DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233; Experimental procedure, p. 80, strain and Table I. | supports | The parent strain was S. cerevisiae LK2G12. During partial purification, specific activity rose from 95.3 to 1,620 on the initial carbon dioxide assay scale. The 45.3% recovery in the last fraction refers to decarboxylation. The preparation was not assigned to an isozyme. |
| acetoin-tracer-release | DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233; Determination of Acetaldehyde, p. 81 and Figure 1. | supports | In the pyruvate assay the authors trapped released acetaldehyde with semicarbazide and measured absorbance at 222.5 nm. An enzyme-free control corrected for acetaldehyde liberated on acidification. |
| acetoin-tracer-assay | DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233; Determination of AMC, p. 81 and Figure 1. | supports | The acetoin assay supplied both pyruvate and acetaldehyde with thiamine diphosphate and magnesium. An enzyme-free blank corrected the Westerfeld signal. The two time courses used different amounts of fraction 2 and were normalized to a common volume. |
| acetoin-tracer-ratio | DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233; Calculation of activity ratio, p. 82. | supports | The activity ratio divides the maximum rate of acetaldehyde formation by the maximum rate of acetoin synthesis measured in separate assays. It is not a partition of a single pyruvate flux. |
| acetoin-tracer-aging | PMID:5681431 https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/508e332a-a2c7-4fa0-8bf8-52a465f35ea1/content; Results, p. 91, comparison of stored samples in the discussion of Figure 3. | supports | Repeated freezing and thawing of a wild-type preparation over about three months accompanied a drop in the activity ratio from 56 to 10.4. The comparison used aliquots of the same batch. |
| acetoin-tracer-protease | PMID:5681431 https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/508e332a-a2c7-4fa0-8bf8-52a465f35ea1/content; Results, p. 93 and Figure 6 on p. 94. | supports | After one hour with a yeast protease preparation, the authors report about 90% lower acetaldehyde formation and 60% higher acetoin formation by partially purified wild-type decarboxylase. The zero-time sample lacked added protease. The graph uses separate vertical scales. |
| acetoin-tracer-proxy | PMID:5681431 https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/508e332a-a2c7-4fa0-8bf8-52a465f35ea1/content; Results, p. 94, text beside Figures 5 and 6. | supports | The authors used acetoin formation as an indicator of the ability to form the bound intermediate. They inferred selective impairment of its cleavage. They did not directly measure the intermediate in the protease experiment. |
| acetoin-tracer-recovery | PMID:14946183 https://www.researchgate.net/publication/8704827_Mechanisms_of_formation_of_acetoin_by_yeasts_and_mammalian_tissue; Tables I and II, pp. 730–731, origins and recoveries of the fragments. | context_only | The yeast experiment reports 0.449 and 0.624 recovered from 0.533 cleaved. Their specific activities give a ratio of 15,300 to 1,820, about 8.4. Unequal recovery precludes treating this ratio as total recovered label. Table II used labeled pyruvate in pig heart. |
| acetoin-tracer-rounding | PMID:14946183 https://www.researchgate.net/publication/8704827_Mechanisms_of_formation_of_acetoin_by_yeasts_and_mammalian_tissue; Table III, p. 732, 40 minute mixed-substrate row. | context_only | The displayed amounts give 100 × 1.57 / 17.0 = 9.235%, or 9.2% at one decimal place. The table reports 9.3%. Rounding of the underlying amounts could account for the difference. The paired comparison uses the two 20 minute rows. |
| acetoin-tracer-volumes | DOI:10.1016/0003-9861(68)90204-X https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/ebf616ac-de50-4ace-95d1-8d6a635e1d0b/content; Table I on p. 80 and Figure 1 on p. 81, activity and volume scales. | context_only | The roughly 17-fold enrichment and 45.3% recovery refer to the carbon dioxide assay. The separate time courses used 0.0033 and 0.075 mL of fraction 2 and were scaled to 0.05 mL. The activity ratio does not measure a partition of product in one incubation. |
| acetoin-tracer-axes | PMID:5681431 https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/508e332a-a2c7-4fa0-8bf8-52a465f35ea1/content; Figure 6 and legend, p. 94, scales and control. | context_only | The acetoin curve levels off at about 45 minutes while the acetaldehyde signal continues to decrease. The curves have different vertical scales. The panel shows a zero-time sample without protease and lacks a matched untreated 60 minute time course. |
| acetoin-tracer-index | PMID:20266494 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A20266494+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC, MED 20266494, Gross and Werkman, Archives of Biochemistry 15 (1947), pp. 125–131. | context_only | The index identifies the earlier yeast juice isotope study. Its bibliographic record cannot supply the quantitative experiment or independently confirm the explanation for a difference in label distribution. |
| ara1-gene | UniProtKB:P38115 https://rest.uniprot.org/uniprotkb/P38115.json; UniProtKB P38115, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21 and #/sequence/length. | supports | The 344-residue S288C reference for ARA1 has locus YBR149W and SGD accession S000000353. This mapping identifies the protein. It does not equate the sequence of every experimental construct with S288C. |
| ara1-prep | PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf; Sections 2.5 and 3.3, pp. 1638–1640, and Figure 4A. | supports | The authors cloned ARA1 from S. cerevisiae cDNA, checked the insert by sequencing and expressed a His-tagged protein from pET15b(+) in E. coli ER2566. The nickel affinity preparation gave a single band near 40 kDa. The growth experiment used BY4742 derivatives. |
| ara1-gc | PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf; Section 2.8 and Figure 6A–C, p. 1642, standards and comparison with and without NADPH. | supports | The diacetyl peak persisted without NADPH. With NADPH the dominant product peak matched the acetoin standard. The authors analyzed the products by gas chromatography and did not distinguish R-acetoin from S-acetoin in this comparison. |
| ara1-cofactor | PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf; Sections 2.7 and 3.4 and Figure 5A, forward pH profile. | supports | With diacetyl and NADPH, the highest plotted rate occurs near pH 5. The authors report no significant activity with NADH over the tested range. This comparison concerns the recombinant Ara1 preparation. |
| ara1-reverse | PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf; Section 3.4 and Figure 5B, acetoin with NADP(+). | supports | Oxidation of acetoin with NADP(+) was below detection at pH values under 8 and increased in the alkaline range. The reverse assay does not establish a net direction in living yeast. |
| ara1-kinetics | PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf; Section 3.5, pp. 1641–1642, and Table 1, diacetyl row. | context_only | The Results give a diacetyl Michaelis constant of 5.0 mM. Table 1 gives 7.7 mM. Both report a turnover number of 6.9 per second. The two values for the Michaelis constant remain unreconciled. |
| ara1-uncertain | PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf; Section 3.4, p. 1641, and Figure 6D and its caption, p. 1642. | context_only | After incubation with acetoin and NADPH, the caption assigns a small amount of butanediol. The Results describe the peak near 13 minutes as poorly resolved and its identity as uncertain. This trace cannot assign a diol stereoisomer. |
| ara1-purified | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; González et al., p. 671, Ara1p purification, and p. 674, product analysis. | supports | The researchers isolated His-tagged Ara1 from WV36-405 lacking BDH1 and carrying pYES2-ARA1-6His. The substrate was a mixture of R- and S-acetoin. They separated products by chiral gas chromatography coupled to mass spectrometry. |
| ara1-control | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Figure 5A–B, p. 676, acetoin reduction and control chromatograms. | supports | With NADPH regeneration, the 24-hour reaction containing tagged Ara1 gave peaks for (2S,3S)-2,3-butanediol and meso-2,3-butanediol. The control lacked Ara1 and showed neither diol peak. Both traces still show both acetoin enantiomers. |
| ara1-fy | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Results, p. 674, 70-hour comparison of FY834 derivatives. | supports | The authors compared triplicate cultures lacking BDH1 with cultures lacking both BDH1 and ARA1 under respirofermentative conditions. They reported no significant difference between these strains for either acetoin enantiomer. The R,R-diol was barely detectable in both. |
| ara1-meso | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Results, p. 674, 70-hour comparison and t test for the meso isomer. | supports | In the FY strain lacking BDH1, the meso-diol concentration was 0.18 ± 0.03 g/L. With ARA1 also deleted it was 0.120 ± 0.006 g/L. The authors report P = 0.027 for the difference. |
| ara1-ss | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Results, p. 674, 70-hour comparison and t test for the S,S isomer. | supports | In the FY strain lacking BDH1, the S,S-diol concentration was 0.053 ± 0.005 g/L. With ARA1 also deleted it was 0.038 ± 0.001 g/L. The authors report P = 0.036 for the difference. |
| ara1-other | PMID:33845171 https://pubmed.ncbi.nlm.nih.gov/33845171/; Europe PMC MED 33845171, abstract, reductase comparison in vitro and in engineered yeast. | supports | Bae and colleagues report that Ara1, Ypr1 and Ymr226c each reduced R-acetoin to meso-2,3-butanediol in vitro. Only Ara1 and Ypr1 contributed to that product in their engineered yeast. The abstract does not specify the cofactor for each isolated enzyme. |
| ara1-inp | RHEA:35609 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, RHEA:35609, equation and substrates, master 35607, compounds 5157, 3438 and 3249. | supports | The directed reduction consumes one butane-2,3-dione (CHEBI:16583), one NADPH(4-) (CHEBI:57783) and one hydron (CHEBI:15378). The database equation specifies the species independently of the catalyst. |
| ara1-out | RHEA:35609 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, RHEA:35609, equation and products, master 35607, compounds 1221 and 5188. | supports | One acetoin (CHEBI:15688) and one NADP(3-) (CHEBI:58349) appear on the product side. The acetoin identifier does not specify a configuration. |
| ara1-diols | CHEBI:16812 https://www.ebi.ac.uk/chebi/CHEBI%3A16812; ChEBI 255, preferred labels, formulas and InChIKeys of CHEBI:16812, CHEBI:75460 and CHEBI:16982. | supports | The S,S, meso and R,R forms of butane-2,3-diol share the formula C4H10O2 and have distinct InChIKeys. The S,S and meso peaks therefore refer to different compounds even though their formulas match. |
| acetolactate-setup | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; PMC1702321, sections 2.3 and 2.8, P8 and P13. | supports | The authors used purified yeast D28A at 3.35 mg/mL with magnesium and thiamine diphosphate at pH 6. They started the acetolactate assay with 20 mM pyruvate. They specify a His₆ tag for E477Q and cite the earlier purification method for D28A. |
| acetolactate-time | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; PMC1702321, Figure 4 and section 3.1, P21. | supports | The D28A spectra develop a positive band near 300 nm over scans about four minutes apart. The authors assign it to acetolactate from two pyruvates. They report very slow formation at 4 mM pyruvate and no detectable acetolactate in their separate assay with 4 mM each of pyruvate and benzaldehyde. |
| acetolactate-sign | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; PMC1702321, Figure 7, trace c versus a and b, and section 3.3, P28–P29. | supports | Trace c for yeast D28A has a positive band near 300 nm. The authors assign this sign to S-acetolactate using an earlier calibration. The two negative bands at that wavelength belong to bacterial E1 variants. |
| acetolactate-amount | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; PMC1702321, Table 1, YPDC-D28A row, acetolactate column and footnotes a and c. Section 3.3, P28–P30. | supports | With pyruvate as sole substrate, acetolactate was the major D28A product. The authors report 92% yield and 40% enantiomeric excess in favor of S. They estimated the excess from circular dichroism after removing protein. Heating converts acetolactate to racemic acetoin. |
| acetolactate-other | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; PMC1702321, Table 1, YPDC-E477Q row and section 3.3, P29. | supports | E477Q formed acetoin in the mixed assay. The authors report no acetolactate for E477Q. This comparison concerns two substituted yeast enzymes. |
| acetolactate-branch | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; PMC1702321, Figure 1, branches from the enamine, and section 3.3, P28. | supports | The proposed mechanism releases carbon dioxide from the first pyruvate. Addition of the resulting enzyme-bound intermediate to another pyruvate gives acetolactate. Reaction with acetaldehyde instead gives acetoin. |
| acetolactate-comparison | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; PMC1702321, sections 2.3–2.4 and 3.2, P8–P9 and P24–P26. Table 1, YPDC-D28A row and footnotes a–c. | supports | The acetoin assay included 100 mM acetaldehyde with 20 mM pyruvate. The authors report 68% acetoin yield and a 30 to 70 molar ratio of acetolactate to acetoin by proton NMR. The yield calculation referring to starting pyruvate appears in the discussion of bacterial E1. The acetolactate assay used pyruvate alone. |
| acetolactate-axis | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/; PMC1702321, sections 2.9 and 3.2–3.3, P14, P22 and P30. Table 1, footnotes b and c. | supports | The authors used different optical path lengths for acetoin and acetolactate. The bands peak near 278 and 300 nm, respectively. They determined acetoin enantiomeric excess by chiral gas chromatography and acetolactate excess by circular dichroism. |
| acetolactate-stoich | RHEA:25250 https://www.rhea-db.org/rhea/25250; Rhea 142, 25250 equation, status, substrates 25249_L and products 25249_R. | supports | The approved forward equation uses two pyruvates and one hydron to form one (2S)-2-acetolactate and one carbon dioxide. It specifies the S product without identifying a particular enzyme. |
| acetolactate-acetoin | RHEA:54368 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, 54368 equation and both sides 54368_L and 54368_R, contains1 entries. | supports | In the direction that forms acetoin, the balanced reaction consumes one pyruvate, one acetaldehyde and one hydron per acetoin and carbon dioxide. |
| acetolactate-stereo | CHEBI:58476 https://www.ebi.ac.uk/chebi/CHEBI%3A58476; ChEBI 255, CHEBI:58476, label, definition, formula, charge and InChI tetrahedral layer. | supports | The anion of (2S)-2-hydroxy-2-methyl-3-oxobutanoic acid has formula C5H7O4 and charge −1. The entry specifies the S configuration at C2. |
| acetolactate-pyr | RHEA:25250 https://www.rhea-db.org/rhea/25250; Rhea 142, 25250 → 25249_L → contains2 → Participant_25249_compound_3719 → Compound_3719 → CHEBI:15361. | supports | The substrate side uses pyruvate with coefficient two. |
| acetolactate-proton | RHEA:25250 https://www.rhea-db.org/rhea/25250; Rhea 142, 25250 → 25249_L → contains1 → Participant_25249_compound_3249 → Compound_3249 → CHEBI:15378. | supports | One hydron enters the forward reaction. |
| acetolactate-product | RHEA:25250 https://www.rhea-db.org/rhea/25250; Rhea 142, 25250 → 25249_R → contains1 → Participant_25249_compound_5122 → Compound_5122 → CHEBI:58476. | supports | The product side contains one (2S)-2-acetolactate. |
| acetolactate-co2 | RHEA:25250 https://www.rhea-db.org/rhea/25250; Rhea 142, 25250 → 25249_R → contains1 → Participant_25249_compound_4391 → Compound_4391 → CHEBI:16526. | supports | The product side contains one carbon dioxide. |
| acetolactate-f1 | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/#F1; Figure 1, products branching from the enzyme-bound intermediate | context_only | The drawing shows separate arrows for addition of pyruvate and addition of an aldehyde. Only the first leads to acetolactate. The scheme proposes a mechanism. It does not give rates. |
| acetolactate-f4 | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/#F4; Figure 4, circular dichroism scans of the D28A reaction | supports | The traces show an increasing positive band near 300 nm. They do not resolve the amounts of both enantiomers separately. |
| acetolactate-f7 | PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/#F7; Figure 7, labels a through c and structures beside the traces | supports | Trace c rises from below zero at short wavelengths to a positive peak near 300 nm. The two bacterial traces have negative bands near that wavelength. The drawing assigns S to the positive band. |
| ilv-cat | UniProtKB:P07342 https://rest.uniprot.org/uniprotkb/P07342.json; UniProtKB P07342, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/5, /33 and /36. | supports | The S288C reference for Ilv2 is P07342. The reviewed entry connects ILV2 at YMR108W to SGD S000004714, GeneID 855135 and RefSeq NP_013826.1. |
| ilv-rx | UniProtKB:P07342 https://rest.uniprot.org/uniprotkb/P07342.json; UniProtKB P07342, #/comments/0 and #/comments/1, reaction and physiologicalReactions/0. | supports | The entry assigns Ilv2 to Rhea 25249 in the forward direction 25250. The second pyruvate supplies the acceptor for the S-acetolactate reaction. A different acceptor, 2-ketobutyrate, gives a different product. The entry cites PMID 10213630. |
| ilv-reg | UniProtKB:P25605 https://rest.uniprot.org/uniprotkb/P25605.json; UniProtKB P25605, #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/21 and #/comments/0. | supports | P25605 is the S288C product of ILV6 at YCL009C, SGD S000000515. The entry assigns it a regulatory role in the synthase and cites the yeast reconstitution experiment for stimulation of Ilv2. |
| ilv-eq | RHEA:25250 https://www.rhea-db.org/rhea/25250; Rhea RDF 142, 25250, equation and participants of 25249_L and 25249_R. | supports | Two pyruvates and one hydron give one (2S)-2-acetolactate and one carbon dioxide. This equation describes the chemistry shared by the two catalysts. It does not identify the source of an observed product. |
| ilv-prep | PMID:10213630 https://pubmed.ncbi.nlm.nih.gov/10213630/; Europe PMC MED 10213630, abstract, expression and purification of the two subunits. | supports | The authors identify the catalytic protein as Ilv2 and the small subunit encoded by YCL009c as Ilv6. They expressed the yeast proteins separately in Escherichia coli and purified each before combining them. |
| ilv-stim | PMID:10213630 https://pubmed.ncbi.nlm.nih.gov/10213630/; Europe PMC MED 10213630, abstract, reconstitution and valine inhibition. | supports | Adding Ilv6 increased the reported specific activity from 6.8 ± 0.7 to 49.0 ± 1.8 units per mg. Valine partly inhibited the reconstituted enzyme. ATP partly reversed that inhibition. Reconstitution favored high potassium phosphate concentrations near neutral pH. |
| ilv-stoich | PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf; p. 749, Introduction, first paragraph. Compare p. 750, AHAS activity assay. | supports | The authors describe two pyruvates forming one acetolactate. The alternative condensation consumes pyruvate and 2-ketobutyrate. They supplied pyruvate alone as the carbon substrate in the activity assay. |
| ilv-assay | PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf; pp. 750–751, Experimental, E. coli growth and protein expression, AHAS activity assay and definition of activity. | supports | The authors expressed both yeast subunits in E. coli. They assayed activity with 200 mM pyruvate, thiamine diphosphate, magnesium and FAD. They expressed specific activity per mg of catalytic subunit and defined one unit as one micromole of acetolactate per minute. |
| ilv-color | PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf; p. 750, AHAS activity assay, reaction termination, conversion and calibration. | supports | After 20 minutes the authors added sulfuric acid and heated the mixture at 60 °C for 15 minutes to convert acetolactate to acetoin. They used acetoin to calibrate the color measurement at 525 nm. This procedure does not resolve the original acetolactate enantiomers. |
| ilv-km | PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf; p. 753, Table 1, rows without effectors and with 1 mM valine. | supports | Without added effectors the apparent pyruvate Michaelis constants were 2.1 ± 0.3 mM for the catalytic subunit and 13.3 ± 1.6 mM for the reconstituted enzyme. With 1 mM valine the corresponding values were 2.5 ± 0.1 and 18.6 ± 1.3 mM. |
| ilv-binding | PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf; pp. 752–754, subunit association, Figure 2, Table 1 and discussion of valine inhibition. | supports | High phosphate favored association of the subunits. With 1 mM valine, gel filtration still recovered both in one peak. The authors considered dissociation an inadequate explanation for inhibition. Elution alone could not distinguish changes in shape from changes in assembly size. |
| ilv-method | PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10; Materials and Methods, beer fermentation and headspace gas chromatography. | supports | The authors heated sealed vials at 65 °C for 90 minutes before chromatography to convert α-acetolactate to diacetyl. Their total diacetyl measurement combines the diacetyl already present with that produced during heating. |
| ilv-peak | PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10; Results and Figure 1A caption, RKY2139 and RKY2315. | supports | The reported peaks at eight hours were 0.126 mg/L for wild type and 0.847 mg/L for the petite mutant. The authors describe a representative fermentation. These values concern total diacetyl after heating. |
| ilv-slower | PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10; Results and Figure 2A caption, lanes 1–3. | supports | A second Ilv2 band in the petite strain RKY2315 migrated like the slower band in RKY2139 treated with an uncoupler. The authors identified this band as the precursor based on the effect of impaired mitochondrial import. |
| ilv-part | PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10; Results on Ilv2 precursor distribution and Figure 2B caption, lanes 1–6. | supports | About 60% of the Ilv2 precursor in the petite mutant was in the supernatant. Mature Ilv2 sedimented mainly with the mitochondrial fraction, as did aconitase. About 5% of the aconitase signal was soluble. Mitochondrial breakage could contribute to that signal. |
| ilv-trunc | PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10; Results on the diploid heterozygote and Figure 2B caption, lanes 1–3 and 7–9. | supports | RKY2491 retained one wild-type ILV2 allele. The other lacked the first 55 codons. About 60% of the combined mature and truncated signal was soluble, compared with 7% of mature Ilv2 in wild type. The two forms in RKY2491 migrated together. |
| ilv-experiment | PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10; Results on ILV2/ILV2-Δ55 and Figure 3 caption, RKY2139 and RKY2491. | supports | The strain with one truncated allele gave total diacetyl levels comparable to the petite strain. Figure 3 compares the heterozygote with wild type. The study did not separate the contribution of each allele to acetolactate formation. |
| ilv-tags | PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf; p. 750, Cell lysis and protein purification, first paragraph. | supports | Both recombinant subunits carried hexahistidine tags in the 2001 study. The researchers used metal affinity chromatography to purify them. The measurements apply to these preparations. |
| ilv-locus | GeneID 855135 https://www.ncbi.nlm.nih.gov/gene/855135; NCBI Gene summary for 855135, name, otheraliases and organism.taxid. | supports | NCBI associates ILV2 and YMR108W with GeneID 855135 in S288C. The reviewed protein cross-reference points back to this locus. The shared locus does not establish the full sequence of a recombinant enzyme. |
| oye-diacetyl-oye2 | UniProtKB:Q03558 https://www.uniprot.org/uniprotkb/Q03558/entry; UniProtKB 2026_03, results[2515], primaryAccession, organism, proteinDescription and uniProtKBCrossReferences[0]. | supports | The reviewed S288C protein Q03558 belongs to taxon 559292. Its SGD cross-reference links OYE2 to SGD:S000001222. This gives a reference identity for the corresponding brewery yeast enzyme. The strain sequences may differ. |
| oye-diacetyl-oye2f | UniProtKB:Q03558 https://www.uniprot.org/uniprotkb/Q03558/entry; UniProtKB 2026_03, results[2515].comments[0].cofactors[0]. | supports | The cofactor field for OYE2 identifies FMN as CHEBI:58210 and cites PMID:8454584 with ECO:0000305. This is a curated assignment. The recombinant protein spectra supply separate experimental evidence. |
| oye-diacetyl-oye3 | UniProtKB:P41816 https://www.uniprot.org/uniprotkb/P41816/entry; UniProtKB 2026_03, results[1817], primaryAccession, organism, proteinDescription and uniProtKBCrossReferences[0]. | supports | The reviewed S288C protein P41816 belongs to taxon 559292. Its SGD cross-reference links OYE3 to SGD:S000006092. This gives a reference identity for the corresponding brewery yeast enzyme. The strain sequences may differ. |
| oye-diacetyl-oye3f | UniProtKB:P41816 https://www.uniprot.org/uniprotkb/P41816/entry; UniProtKB 2026_03, results[1817].comments[0].cofactors[0]. | supports | The cofactor field for OYE3 identifies FMN as CHEBI:58210 and cites PMID:8454584 with ECO:0000305. This is a curated assignment. The recombinant protein spectra supply separate experimental evidence. |
| oye-diacetyl-flavin | CHEBI:58210 https://www.ebi.ac.uk/chebi/CHEBI:58210; CHEBI:58210, definition, charge and formula. | supports | ChEBI assigns FMN(3-) a net charge of −3 and formula C17H18N4O9P. This identifier supplies a conventional ionic form. The protein spectra do not establish the protonation state of bound FMN. |
| oye-diacetyl-native | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Purification of diacetyl reductase activity, Figure 2 and identification of the two bands. | supports | The active fraction from stationary-phase S. cerevisiae brewing yeast contained two prominent proteins. Mass spectrometry identified the 45 kDa species as Oye2. The authors also identified alanine racemase. The fraction alone cannot assign the entire activity to Oye2. |
| oye-diacetyl-strain | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Cloning OYE isoforms and Diacetyl reduction by OYE, source of each cDNA. | supports | The investigators used S. cerevisiae brewing yeast cDNA for OYE2 and OYE3. The OYE1 comparator came from S. pastorianus. The authors confirmed the cloned sequences by sequencing. They give no S288C allele assignment for the two test proteins. |
| oye-diacetyl-preparation | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Purification of recombinant OYE enzymes and Figure 3A. | supports | The researchers expressed the two pET30b(+) constructs for ScOYE2 and ScOYE3 separately in Escherichia coli ER2566 and purified the proteins by nickel affinity chromatography. These were distinct preparations from the yeast fraction. |
| oye-diacetyl-spectra | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Diacetyl reduction by OYE, Figure 3B and legend. | supports | The purified recombinant Oye proteins had absorption maxima near 375 and 461 nm. The authors assign the spectrum to bound oxidized flavin mononucleotide (FMN). |
| oye-diacetyl-oxygen | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Reductase activity and Diacetyl reduction by OYE, oxygen control and product assay. | supports | Oxygen can also accept electrons from these enzymes. The researchers depleted residual oxygen in kinetic assays and separately used gas chromatography to establish formation of acetoin. A fall in absorbance at 340 nm alone would leave the product uncertain. |
| oye-diacetyl-protocol | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Gas chromatography methods and Figure 4A–E legend. | supports | The methods specify 5 mM NADPH. The legend gives 10 mM for panels C–E. Both specify 10 mM diacetyl and 10 μM enzyme. Panel B omits NADPH from the Oye1 reaction. It supplies no separate omission control for each S. cerevisiae isoform. |
| oye-diacetyl-gc2 | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Diacetyl reduction by OYE, Figure 4A and D and legend. | supports | The authors assigned the product from recombinant Oye2, diacetyl and NADPH to acetoin by gas chromatography against a mixture containing acetoin. This comparison gives no enantiomer assignment. |
| oye-diacetyl-gc3 | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Diacetyl reduction by OYE, Figure 4A and E and legend. | supports | The authors also report that recombinant Oye3 gave acetoin from diacetyl and NADPH. They compare the product with 3-hydroxy-2-butanone in the standard mixture and leave its configuration unspecified. |
| oye-diacetyl-end | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Diacetyl reduction by OYE, prolonged incubations after Figure 4. | supports | The authors report no 2,3-butanediol from either acetoin or diacetyl on prolonged incubation with Oye1 or Oye2. They do not report this test for Oye3. |
| oye-diacetyl-kin2 | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Table 1, OYE2 row, diacetyl columns and Figure 5A legend. | supports | For diacetyl, the published Oye2 measurements give a Michaelis constant of 6.8 ± 1.2 mM and a turnover number of 7.4 ± 0.6 per minute. The authors measured steady-state rates separately from product identification. |
| oye-diacetyl-kin3 | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Table 1, OYE3 row, diacetyl columns and Figure 5A legend. | supports | For diacetyl, the published Oye3 measurements give a Michaelis constant of 11.1 ± 0.2 mM and a turnover number of 1.9 ± 0.3 per minute. The table reports a lower specificity constant for Oye3 than for Oye2. |
| oye-diacetyl-trace | DOI:10.82308/40958 https://doi.org/10.82308/40958; Chapter 3, pp. 78–80, Figure 3.3A–E and caption. | supports | The standard acetoin peak is near 15 minutes. The Oye2 trace in D and the Oye3 trace in E show small peaks in that region. The Oye1 trace without NADPH in B lacks a comparable peak. The early peak marked by an asterisk accompanies NADPH. The traces do not give absolute product amounts. |
| oye-diacetyl-regime | DOI:10.82308/40958 https://doi.org/10.82308/40958; Chapter 3, pp. 82–85 and 91, Figures 3.5–3.6 and Table 3.1. | supports | The thesis reports separate low and high concentration fits for Oye2. Oye3 had no measurable activity at low micromolar diacetyl. Its activity at higher concentrations is consistent with product detection in the millimolar assay. The later paper gives one estimate per enzyme. |
| oye-diacetyl-loss | DOI:10.82308/40958 https://doi.org/10.82308/40958; Connecting text after Chapter 3, pp. 97–98, Figure CT2. | supports | BY4742 cells lacking both OYE2 and OYE3 removed added diacetyl with similar efficiency to the control. The author reports no significant difference in fermentation profiles. Figure CT2 measures doubling time under added diacetyl, a separate readout from substrate removal. |
| oye-diacetyl-residual | DOI:10.82308/40958 https://doi.org/10.82308/40958; Connecting text after Chapter 4, pp. 124–125, Figures CT3 and CT4. | supports | Fractionation of both wild type and the double deletion gave two activity peaks. The author assigned the first to D-arabinose dehydrogenase and left the second unidentified. The second peak cannot be attributed to either deleted enzyme. |
| oye-diacetyl-specificity | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Results, kinetic comparison immediately before Figure 5 and Table 1, first three numerical columns for diacetyl. | supports | The three rows list specificity constants of 8.3, 1.0 and 0.2 for Oye1, Oye2 and Oye3. Oye1 has a reported Michaelis constant of 3.5 ± 0.6 mM and a turnover number of 29 ± 2.0 per minute. The stated eightfold to sixteenfold range conflicts with the Oye1 to Oye3 comparison. |
| oye-diacetyl-range | PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955; Reductase activity, last sentence, and Figure 5A legend. | supports | Both descriptions begin at 1 μM. The methods give an upper concentration of 128 mM for the kinetic experiments. The caption describes diacetyl concentrations up to 64 mM for the plotted experiment. The extent of overlap is unclear. |
| bdh-balance-gene1 | Entrez:851239 https://www.ncbi.nlm.nih.gov/gene/851239; Entrezgene_gene, Gene-ref locus, locus-tag and SGD Dbtag. Entrezgene_locus, chromosome I, Seq-interval. | supports | Gene 851239 is BDH1 at YAL060W (SGD:S000000056) in S288C. It occupies bases 35,155–36,303 on the plus strand of NC_001133.9. |
| bdh-balance-gene2 | Entrez:851238 https://www.ncbi.nlm.nih.gov/gene/851238; Entrezgene_gene, Gene-ref locus, locus-tag and SGD Dbtag. Entrezgene_locus, chromosome I, Seq-interval. | supports | Gene 851238 is BDH2 at YAL061W (SGD:S000000057) in S288C. It occupies bases 33,448–34,701 on the plus strand of NC_001133.9. |
| bdh-balance-protein | UniProtKB:P39714 https://rest.uniprot.org/uniprotkb/P39714.json; Reviewed P39714, entry version 195, genes, organism and GeneID and SGD cross-references. | supports | UniProtKB links the S288C (R,R)-butanediol dehydrogenase to BDH1, YAL060W, Gene 851239 and SGD S000000056. |
| bdh-balance-design | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Pages 671–672, microarray analysis, oligonucleotide probes and dye swaps. Figure 6, caption and key. | supports | The authors measured BDH1 and BDH2 RNA with different 60-base probes after 40 hours. They compared each FY834 single deletion with wild type in four biological replicates and the double deletion in two. Dye swaps gave 20 hybridizations in total. |
| bdh-balance-rna1 | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Page 675, expression of Bdh2p, and Figure 6 on page 676, black bars for FY834 and the BDH2 deletion. | supports | BDH1 RNA in the strain lacking BDH2 was approximately 20% of the wild-type signal. The authors caution on page 677 that a lower RNA level need not imply a lower Bdh1 protein level. |
| bdh-balance-rna2 | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Page 675, expression of Bdh2p, and Figure 6 on page 676, gray bars for FY834 and the BDH1 deletion. | supports | BDH2 RNA in the strain lacking BDH1 was approximately half the wild-type signal. The plot reports means and standard deviations in arbitrary units. |
| bdh-balance-curve | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Pages 672–673, metabolite levels and Figure 2A–B, four FY834 genotypes and both time courses. | supports | In both growth conditions the parent and the BDH2 deletion accumulated 2,3-butanediol with little acetoin remaining. The BDH1 deletion and the double deletion retained acetoin with little diol. Growth and glucose use were similar within each comparison. |
| bdh-balance-pair | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Pages 672 and 674, chiral analysis and Figure 3A–D. Compare the labeled acetoin peaks at 71 hours. | supports | R-acetoin and S-acetoin accumulated in the medium after loss of BDH1 with or without BDH2. The R peak was larger. The authors report only traces of acetoin in FY834 and in the single BDH2 deletion. |
| bdh-balance-rr | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Pages 672 and 674, Figure 3A–D, (2R,3R)-diol assignment. | supports | The R,R-diol was the major diol in FY834 and in the single BDH2 deletion. The authors report loss of this product when BDH1 was deleted. The two strains lacking BDH1 still had a meso-diol peak. |
| bdh-balance-meso | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Pages 672 and 674, Figure 3, meso-diol peaks in panels A and C versus B and D. | supports | The parent and the BDH2 deletion accumulated both R,R- and meso-diol. The BDH1 deletion and the double deletion retained only a small meso-diol pool and traces of S,S-diol. These are extracellular measurements. |
| bdh-balance-extract | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Page 675, Figure 4A, B and D, mixed acetoin, NADH and the stereoisomer standards. | supports | The FY834 extract produced R,R- and meso-diol with NADH and mixed acetoin. In the corresponding extract lacking Bdh1 neither peak was detected with NADH. The assay supplied both acetoin enantiomers together. |
| bdh-balance-alternate | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Page 675, Figure 4B–D, extract lacking Bdh1 and product standards. | supports | Replacing NADH with NADPH in the assay of the BDH1 deletion extract revealed meso- and S,S-diol formation. The experiment does not assign all residual activity to one protein. |
| bdh-balance-compare | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Page 675, results below Figure 4, WV36-405 extracts lacking chromosomal BDH1. | supports | With BDH1 supplied on a plasmid, the extract had 14.4 U/mg NADH-dependent acetoin reductase activity. The corresponding BDH2 and empty-vector extracts lacked detectable activity. The study gives no numerical detection limit for this comparison. |
| bdh-balance-probe-BDH1 | RefSeq NM_001178202.2 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=NM_001178202.2&amp;rettype=gb&amp;retmode=text; NM_001178202.2, ORIGIN positions 1090–1149. Compare both probes from González et al., page 672, against all contiguous 60-base windows in both orientations. | context_only | The published BDH1 probe has one exact match in this reference transcript, at the indicated coordinates. The closest match of the other probe to this transcript has 31 mismatches. The comparison covers the two S288C transcripts. |
| bdh-balance-probe-BDH2 | RefSeq NM_001178203.1 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=NM_001178203.1&amp;rettype=gb&amp;retmode=text; NM_001178203.1, ORIGIN positions 1195–1254. Compare both probes from González et al., page 672, against all contiguous 60-base windows in both orientations. | context_only | The published BDH2 probe has one exact match in this reference transcript, at the indicated coordinates. The closest match of the other probe to this transcript has 20 mismatches. The comparison covers the two S288C transcripts. |
| bdh-balance-p39713 | UniProtKB:P39713 https://rest.uniprot.org/uniprotkb/P39713.json; Reviewed entry 183, gene name and locus, GeneID, SGD, function comment and catalytic activity for RHEA:22900. | context_only | P39713 identifies BDH2 at YAL061W. The function comment pairs a diol with S-acetoin, while the reaction annotation pairs R-acetoin with diacetyl. The substrates and stereochemistry differ. No Bdh2 reaction was assigned from this entry. |
| bdh-balance-commercial | PMID:16820460 https://pmc.ncbi.nlm.nih.gov/articles/PMC1489326/; Cambon et al., Tables 1 and 2, VL1, K1M and BC strain series, acetoin and butanediol columns. | context_only | In the three commercial yeast backgrounds, the authors report total acetoin and butanediol for each genotype. Acetoin was below detection in the three parental rows. The assay does not give separate enantiomer amounts or identify a specific pyruvate decarboxylase. |
| bdh-balance-v5 | PMID:19329666 https://pubmed.ncbi.nlm.nih.gov/19329666/; Ehsani et al., Europe PMC MED abstract, comparison of the two cofactor preferences in wine yeast. | context_only | The abstract reports that Bdh1 abundance and NADH availability limit conversion of acetoin to the diol in the tested background. This is the same study as the earlier wine comparison. It does not measure a particular Pdc reaction. |
| bdh-balance-lanes | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; González et al., page 677, Figure 8A lanes 4 and 5 and Figure 8B lanes 2–5. Read each panel with its own lane key. | context_only | Both carboxy-terminally His-tagged proteins appear on the immunoblot. The activity gel has bands for the untagged and tagged Bdh1 controls in lanes 2 and 3. The corresponding Bdh2 samples in lanes 4 and 5 have no visible activity. The blot does not measure abundance of the untagged proteins. |
| bdh-balance-timing | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; Pages 672–676, Figure 3 and the Results on the separate comparison with the additional ARA1 deletion. Figure 6 gives the RNA sampling time. | context_only | RNA was sampled at 40 hours. The chiral traces in Figure 3 come from the 71-hour comparison. The separate 70-hour experiment used an additional ARA1 deletion. The residual S,S- and meso-diol amounts in that experiment do not belong to the BDH1 and BDH2 double deletion. |
| pdc-activity-prep | PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/; Methods, sections s0015 and s0020. Results, section s0060, paragraph 7. | supports | The authors purified tagged proteins from yeast expression collections. They assayed the pyruvate decarboxylases after storage and again immediately after a new purification. The methods describe several tag arrangements without assigning a specific one to each of the three Pdc preparations. |
| pdc-activity-storage | PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/; Results, section s0060, paragraph 7 on EC 4.1.1.1. | supports | After storage at −70 °C, Pdc1 and Pdc5 gave turnover numbers of 3 and 2 per second, respectively. Pdc6 had no detectable activity. After a new purification the authors reported about 10 per second for each enzyme and attributed the loss of activity to storage. |
| pdc-activity-readout | PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/; Methods, section s0020, paragraphs 1–3. Table 2, PDC rows. | supports | The study used spectrophotometric assays of nicotinamide cofactors with coupling reactions where needed. It fitted initial rates over a range of substrate concentrations. The PDC rows report turnover and a pyruvate parameter. They give no rate of acetoin formation. |
| pdc-activity-cells | PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/; Methods, sections s0025 and s0030. Table 3, column headings. | supports | The protein estimates come from continuous cultures of Y23925, a diploid BY4743 derivative. The authors measured peptides in the soluble fraction against a labeled QconCAT standard. The last column in Table 3 gives values from an earlier study. |
| pdc-activity-strain | PMID:21931151 https://pmc.ncbi.nlm.nih.gov/articles/PMC3237070/; Methods, Preparation of Yeast Cell Extract for QconCAT Quantification, first paragraph. | supports | The authors used a diploid BY4743 derivative heterozygous for deletion of HO for the QconCAT measurements. They identify it by YDL227C. |
| pdc-activity-rate1 | PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/; Table 2 (t0010), PDC, Pdc1p, kcat and Kpyr rows, Value and SEM (%) columns. | supports | For Pdc1 the reported turnover number was 12.1 per second and the fitted pyruvate parameter was 8.5 mM. The respective standard errors were 3.5% and 10%. |
| pdc-activity-count1 | PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/; Table 3 (t0015), PDC, Pdc1p, UniProt id, Molecules/cell and SEM (%) columns. | supports | The authors assigned Pdc1 to P06169 and reported 3,220,000 molecules per cell with a standard error of 0.8%. This is an abundance estimate for the sampled yeast cultures. |
| pdc-activity-match1 | UniProtKB:P06169 https://rest.uniprot.org/uniprotkb/P06169.json; genes[0], organism, uniProtKBCrossReferences[33] and sequence.value, residues 512–520 and 485–505. | supports | The S288C entry links PDC1 (YLR044C) to SGD S000004034. The two peptide targets reported by Carroll and colleagues match residues 512–520 and 485–505. Each distinguishes Pdc1 from the other two reference isozymes even when leucine and isoleucine are treated as equivalent. |
| pdc-activity-rate5 | PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/; Table 2 (t0010), PDC, Pdc5p, kcat and Kpyr rows, Value and SEM (%) columns. | supports | For Pdc5 the reported turnover number was 10.3 per second and the fitted pyruvate parameter was 7.08 mM. The respective standard errors were 2.1% and 5.7%. |
| pdc-activity-count5 | PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/; Table 3 (t0015), PDC, Pdc5p, UniProt id, Molecules/cell and SEM (%) columns. | supports | The authors assigned Pdc5 to P16467 and reported 37,200 molecules per cell with a standard error of 19.1%. This is an abundance estimate for the sampled yeast cultures. |
| pdc-activity-match5 | UniProtKB:P16467 https://rest.uniprot.org/uniprotkb/P16467.json; genes[0], organism, uniProtKBCrossReferences[24] and sequence.value, residues 180–202 and 512–520. | supports | The S288C entry links PDC5 (YLR134W) to SGD S000004124. The two peptide targets reported by Carroll and colleagues match residues 180–202 and 512–520. Each distinguishes Pdc5 from the other two reference isozymes even when leucine and isoleucine are treated as equivalent. |
| pdc-activity-rate6 | PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/; Table 2 (t0010), PDC, Pdc6p, kcat and Kpyr rows, Value and SEM (%) columns. | supports | For Pdc6 the reported turnover number was 9.21 per second and the fitted pyruvate parameter was 2.92 mM. Both standard error fields are blank. |
| pdc-activity-count6 | PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/; Table 3 (t0015), PDC, Pdc6p, UniProt id, Molecules/cell and SEM (%) columns. | supports | The authors assigned Pdc6 to P26263 and reported 19,700 molecules per cell with a standard error of 1.7%. This is an abundance estimate for the sampled yeast cultures. |
| pdc-activity-match6 | UniProtKB:P26263 https://rest.uniprot.org/uniprotkb/P26263.json; genes[0], organism, uniProtKBCrossReferences[23] and sequence.value, residues 512–529 and 540–551. | supports | The S288C entry links PDC6 (YGR087C) to SGD S000003319. The two peptide targets reported by Carroll and colleagues match residues 512–529 and 540–551. Each distinguishes Pdc6 from the other two reference isozymes even when leucine and isoleucine are treated as equivalent. |
| pdc-activity-signal1 | PMID:21931151 https://pmc.ncbi.nlm.nih.gov/articles/PMC3237070/; Results, pyruvate decarboxylase comparison, Pdc1p peptide paragraph. | supports | The two Pdc1 peptides gave consistent results in batch cultures. The authors found a larger signal in batch than in continuous cultures and raised differences in growth conditions as a possible explanation. |
| pdc-activity-signal5 | PMID:21931151 https://pmc.ncbi.nlm.nih.gov/articles/PMC3237070/; Results, pyruvate decarboxylase comparison, Pdc5p and Pdc6p peptide paragraph and following sentence. | supports | Neither Pdc5 peptide yielded an analyte signal in the targeted comparison. A separate label-free analysis suggested low expression. The targeted result alone cannot establish absence of Pdc5. |
| pdc-activity-signal6 | PMID:21931151 https://pmc.ncbi.nlm.nih.gov/articles/PMC3237070/; Results, pyruvate decarboxylase comparison, Pdc6p peptide paragraph. | supports | Selected reaction monitoring detected the first of the two Pdc6 peptide targets. The authors report 23,400 molecules per cell for the extract with the strongest signal. The authors give no across-sample mean in this passage. |
| pdc-activity-carroll | PMID:21931151 https://pubmed.ncbi.nlm.nih.gov/21931151/; Europe PMC, MED record, PMID, DOI, PMCID, authors and title. | context_only | The bibliographic record associates the Carroll et al. QconCAT study with PMC3237070 and DOI 10.1074/mcp.M111.007633. The peptide interpretation comes from the article text. |
| pdc-activity-smallbone | PMID:23831062 https://pubmed.ncbi.nlm.nih.gov/23831062/; Europe PMC, MED record, PMID, DOI, PMCID, authors and title. | context_only | The bibliographic record associates the Smallbone et al. kinetic study with PMC3764422 and DOI 10.1016/j.febslet.2013.06.043. The tables and model supplement supply the quantitative evidence. |
| pdc-activity-balance | PMID:23831062 https://pmc-oa-opendata.s3.amazonaws.com/PMC3764422.1/mmc1.pdf; Supplementary data, mmc1.pdf, page 2, PDC1, PDC5 and PDC6 rate laws, and page 3, pyruvate and acetaldehyde balances. | context_only | The three rate expressions each use pyruvate. All three rates enter the pyruvate balance with negative signs and the acetaldehyde balance with positive signs. The model includes sinks for acetaldehyde in the acetate branch and alcohol dehydrogenase reactions. It gives no acetoin flux. |
| v5-acetoin-ald | UniProtKB:P54115 https://www.uniprot.org/uniprotkb/P54115/entry; P54115, gene, organism, function and SGD cross-reference 20, counting from zero. | supports | The reviewed S288C entry links ALD6 at YPL061W to SGD S000005982. It describes a cytosolic enzyme that oxidizes acetaldehyde to acetate and preferentially uses NADP⁺. |
| v5-acetoin-gpd | UniProtKB:Q00055 https://www.uniprot.org/uniprotkb/Q00055/entry; Q00055, gene, organism and SGD cross-reference 30, counting from zero. | supports | The reviewed S288C sequence identifies GPD1 at YDL022W and links SGD S000002180. This identifies the yeast glycerol-3-phosphate dehydrogenase independently of the expression plasmid. |
| v5-acetoin-method | PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/; Methods, fermentation products and volatile compounds. Results preceding Table 2. | supports | The authors measured acetoin and 2,3-butanediol by gas chromatography and acetaldehyde enzymatically. Diacetyl had a separate mass spectrometric assay with a deuterated standard. The endpoint comparison used the wine yeast V5 and its BDH1 deletion derivative after glucose exhaustion. |
| v5-acetoin-loss | PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/; Table 2, acetoin and diacetyl columns, V5 and V5 bdh1. | supports | The authors report no detectable acetoin for V5 and 401 ± 11 mg/L for the deletion. Diacetyl increased from 7.9 ± 0.5 to 15.8 ± 0.3 µg/L. The acetoin column does not separate enantiomers. |
| v5-acetoin-diols | PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/; Table 2, diol column headings, values and footnote. Results above the table. | supports | V5 gave 428 ± 107 mg/L in the combined R,R and S,S column. The mutant had no detectable signal there. Meso-diol fell from 126 ± 25 to 84 ± 22 mg/L. The text assigns the active product to R,R, but the grouped column gives no separate R,R concentration. |
| v5-acetoin-context | PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/; Table 1 and Results introducing Figure 2. | supports | The comparison uses a V5 derivative lacking ALD6 with extra GPD1. The two additional strains express native Bdh1 or the 221,222,223 variant. The background with extra GPD1 alone supplies the comparator for both constructs. |
| v5-acetoin-prelim | PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/; Table 3, acetoin and total diol columns. Figure 2, middle and lower panels. | supports | In the preliminary series, acetoin means were 1,492, 935 and 361 mg/L for the comparator, extra native Bdh1 and the altered enzyme. The corresponding diol means were 193, 559 and 1,042 mg/L. The figure shows one time course. The three final cell densities were similar. |
| v5-acetoin-time | PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/; Figure 3, acetoin and 2,3-butanediol panels and legend. Table 5, concentration columns. | supports | In one run, acetoin peaked and then fell in both Bdh1 overexpression strains. The comparator ended at 5.9 g/L and the two strains at 0.5 and 0.6 g/L. The corresponding acetaldehyde endpoints were 0.14, 0.12 and 0.12 g/L. The later acetoin concentrations integrate formation and removal. |
| v5-acetoin-rep | PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/; Table 4, acetoin and diol columns for the higher starting sugar level and table note. | supports | Across two independent experiments, the comparator and the two Bdh1 strains gave mean acetoin concentrations of 7.6, 0.8 and 0.9 g/L. The corresponding total diol means were 2.4, 8.9 and 8.9 g/L. These are separate summaries from the single time course in Figure 3. |
| v5-acetoin-activity | PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/; Methods on enzyme assays and Results accompanying Figure 3 and Table 5. | supports | Extract assays followed cofactor absorbance with acetoin. With extra native Bdh1 the NADH-dependent activity was 2.0 ± 0.06 U/mg. The variant gave 1.8 ± 0.1 U/mg with NADPH. These rates do not resolve acetoin enantiomers or directly measure cofactor concentrations in cells. |
| v5-acetoin-switch | PMID:19507198 https://pubmed.ncbi.nlm.nih.gov/19507198/; Abstract, comparison of native Bdh1 and the triple variant. | supports | The authors report a change in coenzyme preference. The triple variant with NADPH approached the performance of native Bdh1 with NADH. This comparison gives no basis for assigning the altered preference to wild-type Bdh1. |
| v5-acetoin-diacetyl | PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/; Table 6, diacetyl row, concentration footnote and associated Results. Compare Table 1. | supports | The last three diacetyl means were 32.7, 14.3 and 16.0 µg/L. The headings print GDP1. Table 1 and the Results identify the series as extra GPD1 without and with extra native or variant Bdh1. These measurements are distinct from the simple BDH1 deletion in Table 2. |
| v5-acetoin-compare | PMID:16820460 https://pmc.ncbi.nlm.nih.gov/articles/PMC1489326/; Table 2, rows for VL1, K1M and BC and their derivatives. Footnote a and Results introducing Table 2. | supports | The three wine yeast groups each compare the parent, loss of Ald6, extra Gpd1 and the combination. Measurements followed sugar exhaustion. Acetoin was undetectable in all six samples without extra Gpd1. The table gives concentrations without uncertainty estimates for individual strains. |
| v5-acetoin-aldehyde | PMID:16820460 https://pmc.ncbi.nlm.nih.gov/articles/PMC1489326/; Table 2, acetaldehyde in mg/L, ordered VL1, K1M and BC. | supports | Acetaldehyde rose from 16, 39 and 9 mg/L in the parents to 105, 183 and 95 mg/L with extra Gpd1. Removing Ald6 in those overexpression strains gave 182, 228 and 320 mg/L. Without extra Gpd1, loss of Ald6 gave 8, 18 and 10 mg/L. |
| v5-acetoin-alcohol | PMID:16820460 https://pmc.ncbi.nlm.nih.gov/articles/PMC1489326/; Table 2, acetoin and butanediol in g/L, GPD1 and GPD1 ald6 rows in each strain group. | supports | Acetoin rose from 5.4 to 6.2 g/L in VL1, from 4.2 to 5.8 in K1M and from 2.9 to 9.5 in BC when ALD6 was deleted in the GPD1 overexpression strains. The diol increased in VL1 and BC but decreased in K1M. The measurements cannot identify the acetoin-forming isozyme. |
| v5-acetoin-v5f2 | PMID:19329666 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c10d/2681661/b6680db978e3/zam0100999370002.jpg; Figure 2, growth and two product panels | context_only | The three strains finish with similar cell densities. At the last point the acetoin series ranks the comparator above native Bdh1 and the variant. The diol series gives the reverse order. |
| v5-acetoin-v5f3 | PMID:19329666 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c10d/2681661/63c046a9b5da/zam0100999370003.jpg; Figure 3, second row, paired product time courses | context_only | The squares rise toward 6 g/L acetoin. Both sets of triangles rise and then decline toward similar endpoints as diol concentrations increase. These are individual curves. They cannot replace the Table 4 means. |
| v5-acetoin-wine-epmc | PMID:19329666 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19329666+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC record and abstract compared with Tables 2–5 | context_only | The abstract summarizes the effect of changing Bdh1 expression. The full article separates deletion, preliminary expression and later high-sugar comparisons. I kept the earlier abstract snapshot and used the article for each quantitative result. |
| v5-acetoin-compare-epmc | PMID:16820460 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A16820460+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC abstract on the commercial strains | context_only | Three commercial strains were compared after removal of both ALD6 copies with GPD1 overexpression. The paired strain values come from the public full-text table, independently of this abstract. |
| v5-acetoin-assay-epmc | PMID:17311582 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17311582+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC abstract on a comparison of yeast pyruvate decarboxylase preparations | context_only | The abstract reports acetoin comparisons between yeast preparations. It does not assign acetoin formation to an individual Saccharomyces cerevisiae Pdc isozyme with a defined substrate pair. I did not use those comparisons as native catalytic evidence. |
| pdc2-assay-conditions | PMID:37285346 https://doi.org/10.1371/journal.pone.0286744; Methods, promoter assays and Results, Figure 2A and legend. | supports | The authors compared 1 kb promoter fusions to YFP in S. cerevisiae. They measured fluorescence by flow cytometry with 0.4 mg/L thiamine or none added. Each bar summarizes three independently grown samples. The figure shows means and standard deviations. |
| pdc2-assay-strains | DOI:10.1371/journal.pone.0286744.s001 https://doi.org/10.1371/journal.pone.0286744.s001; Sheet1, A6:B9 and A60:B60, A65:B66. | supports | The authors list DC126 for the THI2 disruption and DC143 for the THI3 disruption. DC235 lacks PDC2 and carries PDC1 under the ADH1 promoter. DB397 and DB398 report the PDC1 and PDC5 promoters, respectively. The bypass in DC235 distinguishes it from the other disruptions. |
| pdc2-assay-p1thi2 | PMID:37285346 https://doi.org/10.1371/journal.pone.0286744; Figure 2A, ScPDC1pr, wild type and Scthi2Δ, left axis. | supports | Without added thiamine the PDC1 reporter gave about 1.2 million fluorescence units after THI2 deletion and 0.46 million in wild type. With thiamine the two means were closer, both below 0.8 million. These are estimates from the plot. The experiment does not show direct repression by Thi2. |
| pdc2-assay-p1thi3 | PMID:37285346 https://doi.org/10.1371/journal.pone.0286744; Figure 2A, ScPDC1pr, wild type and Scthi3Δ. | supports | The THI3 deletion gave higher mean PDC1 reporter output in both conditions. With thiamine the plotted means were about 1.9 million units for the deletion and 0.65 million for wild type. Without added thiamine the means were about 1.0 million and 0.46 million. The figure does not report a test of these differences. |
| pdc2-assay-p5thi2 | PMID:37285346 https://doi.org/10.1371/journal.pone.0286744; Figure 2A, ScPDC5pr, wild type and Scthi2Δ. | supports | Without added thiamine, the PDC5 reporter mean in the THI2 deletion was about 1.2 million fluorescence units compared with 0.3 million in wild type. With thiamine both signals were near the baseline of the plot. The deletion leaves induction intact. |
| pdc2-assay-p5thi3 | PMID:37285346 https://doi.org/10.1371/journal.pone.0286744; Figure 2A, ScPDC5pr, wild type and Scthi3Δ. | supports | In the THI3 deletion, the plotted PDC5 reporter mean rose from less than 0.1 million fluorescence units with thiamine to about 1.1 million without added thiamine. The corresponding wild-type mean without added thiamine was about 0.3 million. These comparisons concern promoter output. |
| pdc2-assay-q5 | PMID:25494835 https://pubmed.ncbi.nlm.nih.gov/25494835/; Figure 5, lower panel, 59A allelic series at 24 and 20 °C. | supports | Within the 59A background, the PDC5 transcript signal ranked lowest with the original THI3 allele, higher with the S288C allele and highest after deletion. The approximate log2 readings were 4, 4.5 and 5.5 at 24 °C and 2.5, 3.5 and 6 at 20 °C. These are relative expression values during fermentation. |
| pdc2-assay-caution | PMID:25494835 https://pubmed.ncbi.nlm.nih.gov/25494835/; Figure 5, Methods on gene expression and discussion of the 59A deletion. | supports | The study compared the native 59A strain with a THI3 replacement and a deletion in that background. The authors propose that a more severe shortage of thiamine could account for the increase in PDC5 RNA after deletion. The experiment leaves this explanation open. |
| pdc2-assay-alleles | PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x; Page 471, left column, thi2-1 and thi3-1 comparisons, Tables 1 and 2. | supports | PDC5 remained inducible in the thi2-1 and thi3-1 backgrounds. The authors describe a missense change in Thi2 and a premature stop in Thi3. The mutant RT-PCR data are not shown. Induction in these strains does not imply equal expression in deletion strains. |
| pdc2-assay-chip | PMID:22404710 https://doi.org/10.1111/j.1574-6968.2012.02543.x; Figure 1a–d, PDC5 position B, and Results on Pdc2 recruitment. | supports | The authors report that Pdc2 association with PDC5 persisted without Thi2 or Thi3. Thi2 gave no detectable signal at the assayed PDC5 segment, although several THI promoters gave positive signals. The assay measures promoter association separately from transcription. |
| pdc2-assay-chipconstruct | PMID:22404710 https://doi.org/10.1111/j.1574-6968.2012.02543.x; Table 1, Figure 1c–d and legend, strains YPH500, NKC19 and NKC18. | supports | The chromatin assay compared tagged Pdc2 in wild type and separate thi2 and thi3 deletion strains. A second set of samples tested tagged Thi2. The PDC5 amplicon at position B spans −418 to −371 relative to the translation start. |
| pdc2-assay-length | DOI:10.1371/journal.pone.0286744.s006 https://doi.org/10.1371/journal.pone.0286744.s006; S4 Fig. A, ScPDC5pr, black and gray bars, and the article legend. | supports | Under thiamine starvation, the 2 kb and 1 kb PDC5 reporters gave mean fluorescence of about 330,000 and 250,000 units, respectively. Both lengths gave a signal in S. cerevisiae. This panel does not compare thiamine concentrations or establish equal output. |
| pdc2-assay-map | DOI:10.1371/journal.pone.0286744.s002 https://doi.org/10.1371/journal.pone.0286744.s002; Sheet1, rows 48–51 and 89–94, compared with S1 Table row 88. | supports | The PDC1 and PDC5 promoter fusions are separate from DB541. DB541 places the S. cerevisiae PDC5 interval labeled −405 to −315 in a C. glabrata PMU1 promoter driving YFP. The stated interval overlaps only part of the −410 to −379 probe tested with isolated Pdc2. |
| pdc2-assay-transplant | DOI:10.1371/journal.pone.0286744.s005 https://doi.org/10.1371/journal.pone.0286744.s005; S3 Fig., the CgPMU1pr and 90 bp ScPDC5pr groups and their strain labels. | context_only | The short PDC5 insert gave higher mean fluorescence without added thiamine in C. glabrata wild type and in the Cgthi3 deletion. The response was lost in the Cgpdc2 deletion. The recipient promoter alone lacked the increase. These are measurements in the heterologous host. |
| pdc2-assay-host | PMID:37285346 https://doi.org/10.1371/journal.pone.0286744; Figures 6B and 8A–B, ScPDC5pr in C. glabrata, and S3 Fig. legend. | context_only | The 1 kb S. cerevisiae PDC5 reporter in C. glabrata still responded after loss of CgThi3. Its mean without thiamine was lower than in that host’s wild type. The short insert in S3 Fig. showed the opposite ordering. The reporters differ in both promoter length and surrounding DNA. |
| pdc2-assay-deletion | PMID:22404710 https://doi.org/10.1111/j.1574-6968.2012.02543.x; Figure 2, low-thiamine column, integrated lacZ constructs at −418, −390 and −345. | supports | The reporter values dropped from 224 to 39 to 8 on the plotted scale as the upstream boundary moved from −418 to −390 to −345. The internal deletion of −397 to −346 gave 4 compared with 278 for the long promoter. These comparisons do not define a minimal binding sequence. |
| pdc2-assay-tether | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; Table 1, section 3.1 and Figure 1, Y187 and NKC25. | supports | The experiment tethered full-length Pdc2 through the Gal4 DNA-binding domain. The MEL1 reporter rose at low thiamine in Y187. In the THI3 deletion strain NKC25, output stayed close to the high-thiamine level in both conditions. The bars are means of two independent experiments. |
| pdc2-assay-twohybrid | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; Table 1 and Figure 2, the two-hybrid comparison and controls. | supports | The authors fused Thi3 to the Gal4 DNA-binding domain and Pdc2 to the activation domain. The pair gave a stronger signal at low thiamine. The Thi3 fusion with the empty partner gave little signal. Intrinsic activation by Pdc2 can contribute to the readout. |
| pdc2-assay-pull | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; Section 3.2 and Figure 3, Ni-NTA control and the wild-type and N488D lanes. | supports | Tagged Thi3 retained labeled Pdc2 residues 407–925. Recovery with wild-type Thi3 fell when thiamine diphosphate and magnesium were added together. The N488D comparison did not show this loss. The assay tests an isolated fragment and does not separate the two additions. |
| pdc2-assay-distinguish | PMID:37285346 https://doi.org/10.1371/journal.pone.0286744; Figure 2A and interpretation immediately below the panel. | supports | Both PDC promoters retained activity after THI3 deletion. The authors suggest competition between complexes that contain Pdc2. The reporter comparison does not establish the composition of a promoter-bound complex. |
| pdc2-assay-t2 | UniProtKB:P38141 https://www.uniprot.org/uniprotkb/P38141/entry; Reviewed S288C entry, results[0], genes, organism and GeneID cross-reference. | supports | THI2 maps to YBR240C and GeneID 852542 in the S288C reference. This identifies the regulator separately from the strain-specific deletions and fusion proteins. |
| pdc2-assay-t3 | UniProtKB:Q07471 https://www.uniprot.org/uniprotkb/Q07471/entry; Reviewed S288C entry, results[0], genes, organism and GeneID cross-reference. | supports | THI3 maps to YDL080C and GeneID 851479 in the S288C reference. This identifies the regulator separately from the strain-specific deletions and fusion proteins. |
| pdc2-assay-p2 | UniProtKB:P32896 https://www.uniprot.org/uniprotkb/P32896/entry; Reviewed S288C entry, results[0], genes, organism and GeneID cross-reference. | supports | PDC2 maps to YDR081C and GeneID 851654 in the S288C reference. This identifies the regulator separately from the strain-specific deletions and fusion proteins. |
| pdc2-assay-p1 | Entrez:850733 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=850733&amp;rettype=xml; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag and SGD cross-reference. | supports | The S288C PDC1 gene is YLR044C, GeneID 850733. Its reference identity does not specify the length or context of an upstream reporter. |
| pdc2-assay-p5 | Entrez:850825 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=850825&amp;rettype=xml; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag and SGD cross-reference. | supports | The S288C PDC5 gene is YLR134W, GeneID 850825. Its reference identity does not specify the length or context of an upstream reporter. |
| pdc2-assay-kubota | PMID:42388010 https://pubmed.ncbi.nlm.nih.gov/42388010/; Europe PMC MED record, abstract, PDC1 deletion, additional PDC2 and the C-terminal truncation. | context_only | The authors report sensitivity to 2-deoxyglucose after PDC1 deletion. Additional PDC2 suppressed the growth phenotype and truncating a C-terminal region removed the suppression. The abstract reports a change in overall decarboxylase activity. It gives no measurement of acetoin formation by a particular isozyme. |
| pdc2-assay-wine | PMID:28324615 https://pubmed.ncbi.nlm.nih.gov/28324615/; PMC5360750, Tables 1–3 and discussion of possible secondary products. | context_only | The study measured fermentation endpoints in yeast with partial PDC2 deletions. The authors discuss acetoin and 2,3-butanediol as possible products accounting for carbon. The fermentation tables do not report measured concentrations of acetoin. |
| bdh1-oxidation-identity | UniProtKB:P39714 https://rest.uniprot.org/uniprotkb/P39714.json; UniProtKB P39714, /genes/0, /organism and /comments/0/texts/0. | supports | The reviewed S288C entry identifies BDH1 as YAL060W. Its function statement assigns R-acetoin formation from the R,R-diol and S-acetoin formation from the meso-diol. Both assignments cite the same yeast study. |
| bdh1-oxidation-preparation | PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/; Europe PMC MED 10938079, abstract, expression, purification and gas-liquid chromatography. | supports | The authors overexpressed YAL060W and purified its homodimeric product. They used gas chromatography to identify the stereoisomers. The abstract does not establish identity of the complete assay sequence with the S288C reference. |
| bdh1-oxidation-rr | PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/; Europe PMC MED 10938079, abstract, first diol in the NAD-dependent oxidation comparison. | supports | The purified YAL060W enzyme converted (2R,3R)-2,3-butanediol to (3R)-acetoin with NAD⁺. The authors report a Michaelis constant of 14 mM and a turnover number of 78,000 per minute for this diol. |
| bdh1-oxidation-meso | PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/; Europe PMC MED 10938079, abstract, second diol in the NAD-dependent oxidation comparison. | supports | The purified YAL060W enzyme converted meso-2,3-butanediol to (3S)-acetoin with NAD⁺. The authors report a Michaelis constant of 65 mM and a turnover number of 46,000 per minute for the meso-diol. |
| bdh1-oxidation-stop | PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/; Europe PMC MED 10938079, abstract, coenzymes and further oxidation. | supports | The authors report oxidation with NAD⁺ and no substitution by NADP⁺. The enzyme did not further oxidize either acetoin to diacetyl in these assays. |
| bdh1-oxidation-growth | PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/; Europe PMC MED 10938079, abstract, growth on 2,3-butanediol and disruption of YAL060W. | context_only | The strain lacking YAL060W still grew on 2,3-butanediol but reached a lower cell density than wild type. The growth measurement does not distinguish the diol stereoisomers or trace their conversion to acetoin. |
| bdh1-oxidation-induction | PMID:11306064 https://pubmed.ncbi.nlm.nih.gov/11306064/; Europe PMC MED 11306064, abstract, substrate preference, activity and growth on individual carbon sources. | context_only | González et al. report the highest oxidation activity with the R,R-diol and a 3.6-fold rise in dehydrogenase activity in yeast grown on 2,3-butanediol. Disruption of YAL060W still allowed growth on either 2,3-butanediol or acetoin. |
| bdh1-oxidation-earlier | PMID:2222122 https://pubmed.ncbi.nlm.nih.gov/2222122/; Europe PMC MED 2222122, abstract, stereoselectivity, gas chromatography and molecular mass estimates. | context_only | Heidlas and Tressl found that a purified yeast enzyme oxidized the alcohol at an R center with either configuration at the other center. They describe four 35 kDa subunits. This preparation cannot be identified with the YAL060W dimer on stereochemistry alone. |
| bdh1-oxidation-separate | PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render; Calam et al., pp. 1708–1709, protein purification and diol oxidation, and p. 1714, oxidation of vicinal diols. | supports | The authors distinguish purified Bdh1p from a tagged enzyme and a fusion. With NAD⁺ regeneration they report R-acetoin from the R,R-diol. They do not show the chromatogram for this oxidation. Figure 1A instead follows reduction of diacetyl. |
| bdh1-oxidation-standards | PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render; Calam et al., p. 1711, identification of the stereoisomeric forms, opening comparison. | supports | The authors assigned stereoisomers by comparing retention times with pure diols and using the products of diol oxidation. They identify R-acetoin from the R,R-diol and S-acetoin from the meso-diol. The latter assignment appears in the text. |
| bdh1-oxidation-gel | DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render; González et al., pp. 671–672, enzyme staining, Figure 1A–B and Results on FY834 during growth. | context_only | The Bdh1 activity band was stronger at G4 and G5 than at G1. The Figure 1 legend names the R,R-diol and NAD⁺. The general staining method describes a mixture of diols. The gel shows the change in extract activity without resolving the acetoin product. |
| bdh1-oxidation-process | GO:0045151 https://amigo.geneontology.org/amigo/term/GO:0045151; GO:0045151, rdfs:label and IAO:0000115. | supports | The process covers reactions that form acetoin. Its definition does not specify the starting substrate or the direction of net metabolic flux in any strain. |
| bdh1-oxidation-stereo | CHEBI:15686 https://www.ebi.ac.uk/chebi/CHEBI%3A15686; ChEBI 255, CHEBI:15686 and CHEBI:15687, parent CHEBI:15688, and CHEBI:16982 and CHEBI:75460, definitions and InChIKeys. | supports | R- and S-acetoin have distinct stereochemical identifiers under the acetoin parent. The R,R and meso forms of 2,3-butanediol also have different identifiers. Each pair shares one molecular formula. |
| bdh1-oxidation-rr-equation | RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:24341, rh:equation, rh:status, rh:substrates, rh:products and rh:citation. | supports | The approved equation is (R,R)-butane-2,3-diol + NAD(+) =&gt; (R)-acetoin + NADH + H(+). Rhea cites PMID 10938079 for this direction. |
| bdh1-oxidation-rr-diol | RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:24341 rh:substrates rh:24340_L, rh:contains1 rh:Participant_24340_compound_4177, rh:compound rh:Compound_4177, rh:accession. | supports | The oxidation of (R,R)-butane-2,3-diol uses (R,R)-butane-2,3-diol (CHEBI:16982) with coefficient one. |
| bdh1-oxidation-rr-nad | RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:24341 rh:substrates rh:24340_L, rh:contains1 rh:Participant_24340_compound_3484, rh:compound rh:Compound_3484, rh:accession. | supports | The oxidation of (R,R)-butane-2,3-diol uses NAD(1-) (CHEBI:57540) with coefficient one. |
| bdh1-oxidation-rr-product | RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:24341 rh:products rh:24340_R, rh:contains1 rh:Participant_24340_compound_3960, rh:compound rh:Compound_3960, rh:accession. | supports | The oxidation of (R,R)-butane-2,3-diol releases (R)-acetoin (CHEBI:15686) with coefficient one. |
| bdh1-oxidation-rr-nadh | RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:24341 rh:products rh:24340_R, rh:contains1 rh:Participant_24340_compound_1650, rh:compound rh:Compound_1650, rh:accession. | supports | The oxidation of (R,R)-butane-2,3-diol releases NADH(2-) (CHEBI:57945) with coefficient one. |
| bdh1-oxidation-rr-proton | RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:24341 rh:products rh:24340_R, rh:contains1 rh:Participant_24340_compound_3249, rh:compound rh:Compound_3249, rh:accession. | supports | The oxidation of (R,R)-butane-2,3-diol releases a hydron (CHEBI:15378) with coefficient one. |
| bdh1-oxidation-meso-equation | RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:75420, rh:equation, rh:status, rh:substrates, rh:products and rh:citation. | supports | The approved equation is (R,S)-butane-2,3-diol + NAD(+) =&gt; (S)-acetoin + NADH + H(+). Rhea cites PMID 10938079 for this direction. |
| bdh1-oxidation-meso-diol | RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:75420 rh:substrates rh:75419_L, rh:contains1 rh:Participant_75419_compound_18517, rh:compound rh:Compound_18517, rh:accession. | supports | The oxidation of meso-butane-2,3-diol uses meso-butane-2,3-diol (CHEBI:75460) with coefficient one. |
| bdh1-oxidation-meso-nad | RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:75420 rh:substrates rh:75419_L, rh:contains1 rh:Participant_75419_compound_3484, rh:compound rh:Compound_3484, rh:accession. | supports | The oxidation of meso-butane-2,3-diol uses NAD(1-) (CHEBI:57540) with coefficient one. |
| bdh1-oxidation-meso-product | RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:75420 rh:products rh:75419_R, rh:contains1 rh:Participant_75419_compound_2074, rh:compound rh:Compound_2074, rh:accession. | supports | The oxidation of meso-butane-2,3-diol releases (S)-acetoin (CHEBI:15687) with coefficient one. |
| bdh1-oxidation-meso-nadh | RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:75420 rh:products rh:75419_R, rh:contains1 rh:Participant_75419_compound_1650, rh:compound rh:Compound_1650, rh:accession. | supports | The oxidation of meso-butane-2,3-diol releases NADH(2-) (CHEBI:57945) with coefficient one. |
| bdh1-oxidation-meso-proton | RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:75420 rh:products rh:75419_R, rh:contains1 rh:Participant_75419_compound_3249, rh:compound rh:Compound_3249, rh:accession. | supports | The oxidation of meso-butane-2,3-diol releases a hydron (CHEBI:15378) with coefficient one. |
| bdh1-stoichiometry-22902 | RHEA:22902 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:22902, substrates and products on 22900_R and 22900_L, rh:contains1, rh:compound and rh:accession for Compound_5157, Compound_1650, Compound_3249, Compound_3960, Compound_3484. | supports | One diacetyl, one NADH and one hydron yield one R-acetoin and one NAD⁺. The diacetyl reduction adds a source of the same enantiomer produced by oxidation of the R,R-diol. |
| bdh1-stoichiometry-24342 | RHEA:24342 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:24342, substrates and products on 24340_R and 24340_L, rh:contains1, rh:compound and rh:accession for Compound_3960, Compound_1650, Compound_3249, Compound_4177, Compound_3484. | supports | One R-acetoin, one NADH and one hydron yield one R,R-diol and one NAD⁺. Each coefficient matches the reverse role in RHEA:24341. |
| bdh1-stoichiometry-75421 | RHEA:75421 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:75421, substrates and products on 75419_R and 75419_L, rh:contains1, rh:compound and rh:accession for Compound_2074, Compound_1650, Compound_3249, Compound_18517, Compound_3484. | supports | One S-acetoin, one NADH and one hydron yield one meso-diol and one NAD⁺. The oxidizing direction in RHEA:75420 gives S-acetoin. |
| bdh1-stoichiometry-35609 | RHEA:35609 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, rh:35609, substrates and products on 35607_R and 35607_L, rh:contains1, rh:compound and rh:accession for Compound_5157, Compound_3438, Compound_3249, Compound_1221, Compound_5188. | supports | One diacetyl, one NADPH and one hydron yield one acetoin and one NADP⁺. The product is CHEBI:15688. The equation leaves its configuration unspecified. |
| acetoin-site-forms | PMID:1807827 https://doi.org/10.1007/bf00317064; Europe PMC MED abstract, duplication in the glucose-fermenting revertants and the requirement for PDC5. | supports | A second PDC6 copy came under the PDC1 promoter in spontaneous revertants of the double deletion. The fusion strains needed functional PDC5 for normal growth and high decarboxylase activity. The authors report higher PDC5 expression than in the PDC1 wild type. |
| acetoin-site-control | PMID:1807827 https://doi.org/10.1007/bf00317064; Europe PMC MED abstract, final comparison of explanations for PDC5 expression. | supports | The authors leave two explanations open. The fusion protein could differ functionally from Pdc1, or the fusion gene could simply give less protein. |
| acetoin-site-hybrid | PMID:8448127 https://doi.org/10.1021/bi00061a031; Truncated MED abstract, first three sentences on cysteine content and steady-state kinetics. | supports | The Pdc1 preparation had cysteines at positions 69, 152, 221 and 222. The PDC1–PDC6 fusion retained only Cys221. Activation by pyruvamide was similar for both proteins. This comparison used a fusion and a substrate analogue. |
| acetoin-site-p1 | UniProtKB:P06169 https://rest.uniprot.org/uniprotkb/P06169.json; P06169 version 247, sequence.value, residues 1–563 and features of type Binding site for pyruvate. | supports | Pdc1 has Asp28, Tyr157, Val158, Met187, Cys221, Cys222, Arg224, Asp226 and Glu477. The pyruvate features at 157 and 224 cite the study of the pyruvamide complex. Its four cysteines are at 69, 152, 221 and 222. |
| acetoin-site-p5 | UniProtKB:P16467 https://rest.uniprot.org/uniprotkb/P16467.json; P16467 version 218, sequence.value and pyruvate binding features. Global BLOSUM62 alignment to P06169 with gap costs 10 and 0.5. | supports | Pdc5 matches Pdc1 at 495 of 563 positions without gaps. It retains Tyr157 and Arg224 but has Thr158, Leu187 and Ala222. Its cysteines occur at 19, 69, 152 and 221. The pyruvate features at 157 and 224 cite P06169 by similarity. |
| acetoin-site-p6 | UniProtKB:P26263 https://rest.uniprot.org/uniprotkb/P26263.json; P26263 version 211, sequence.value and pyruvate binding features. Global BLOSUM62 alignment to P06169 with gap costs 10 and 0.5. | supports | Pdc6 matches Pdc1 at 473 of 563 positions without gaps. It has Phe157, Ile158, Leu187, Ala222, Arg224 and Asn226. Its only cysteine is Cys221. The pyruvate annotations cover positions 28, 115 and 477 by similarity to P06169. |
| acetoin-site-reference | UniProtKB:P06169 https://rest.uniprot.org/uniprotkb/P06169.json; P06169 version 247, sequence.value. Compare positions 27, 28, 73, 114, 115, 292, 388, 413, 415, 476, 477 and 480 to P16467 and P26263. | supports | All three yeast sequences agree at the 12 positions within 5 Å of catalytic pyruvate in at least one 2VK1 site. The reference proteins have Asp28, whereas 2VK1 has Ala28. The ligand in that comparison is pyruvate, so the result does not locate a second aldehyde. |
| acetoin-site-cat | DOI:10.2210/pdb2vk1/pdb https://doi.org/10.2210/pdb2vk1/pdb; 2VK1, _atom_site, chains A–D, PYR 602. Union of protein positions within 5 Å of any ligand heavy atom across both subunits of each site. | supports | Each catalytic pyruvate lies near residues from two subunits. Across all four sites the positions are 27, 28, 73, 114, 115, 292, 388, 413, 415, 476, 477 and 480. The count ranges from 11 to 12 per site. The model contains the D28A substitution. |
| acetoin-site-reg | DOI:10.2210/pdb2vk1/pdb https://doi.org/10.2210/pdb2vk1/pdb; 2VK1, _atom_site, chains A–D, PYR 603. Minimum heavy-atom distance to each protein position in the deposited coordinates. | supports | Each regulatory pyruvate has the same 11 protein positions within 5 Å. They are 92, 221, 225, 286–288, 309–312 and 326. The closest atom of Tyr157 is more than 11 Å from this ligand in each chain. |
| acetoin-site-alt | DOI:10.2210/pdb2vk8/pdb https://doi.org/10.2210/pdb2vk8/pdb; 2VK8, _atom_site and _entity, chains A–D, 2OP 1566. Same 5 Å heavy-atom comparison as for PYR 603 in 2VK1. | supports | The E477Q structure gives the same 11 nearby positions as the regulatory ligand in D28A. The deposit calls 2OP a hydroxy acid. The authors interpret the density as a pyruvate adduct. The agreement here concerns nearby residues. |
| acetoin-site-reg5 | UniProtKB:P16467 https://rest.uniprot.org/uniprotkb/P16467.json; P16467 version 218, sequence.value, positions 92, 221, 225, 286–288, 309–312 and 326 aligned to P06169. | supports | Pdc5 matches Pdc1 at all 11 positions around PYR 603 in 2VK1. A wider comparison includes a difference at position 285, where Pdc5 has isoleucine and Pdc1 has valine. |
| acetoin-site-reg6 | UniProtKB:P26263 https://rest.uniprot.org/uniprotkb/P26263.json; P26263 version 211, sequence.value, positions 92, 221, 225, 286–288, 309–312 and 326 aligned to P06169. | supports | Pdc6 matches Pdc1 at all 11 positions around PYR 603 in 2VK1, including Cys221 and His310. Phe157 in Pdc6 lacks the phenolic oxygen of the tyrosine at that position in the brewery model. |
| acetoin-site-analog | DOI:10.2210/pdb1qpb/pdb https://doi.org/10.2210/pdb1qpb/pdb; 1QPB, _atom_site, author chain A, PYM 602 O1 and N1, Tyr157 OH, Arg224 O and Cys221 SG. | supports | The oxygen of Tyr157 lies 2.78 Å from pyruvamide O1. The backbone oxygen of Arg224 lies 3.10 Å from N1. The nearest pyruvamide atom to the sulfur of Cys221 is 9.31 Å away. The model comes from S. pastorianus. |
| acetoin-site-sites | DOI:10.2210/pdb1qpb/pdb https://doi.org/10.2210/pdb1qpb/pdb; 1QPB, _atom_site, PYM 602 in author chains A and B, and chain A TPP 600. Distances use deposited heavy atoms. | supports | The chain A pyruvamide has eight nearby positions within 5 Å, including 157, 158, 187 and 226. The other pyruvamide, assigned to chain B, lies near the cofactor. Its methyl carbon is 3.87 Å from chain A ThDP C2. |
| acetoin-site-paper | PMID:10651824 https://doi.org/10.1046/j.1432-1327.2000.01070.x; Lu et al., p. 864, description of Figure 2b and the second pyruvamide site. | supports | The authors place the second pyruvamide between domains of the closed subunit. They assign contacts to the Tyr157 side chain and the Arg224 backbone and distinguish this pocket from Cys221. |
| acetoin-site-state | PMID:19246454 https://doi.org/10.1074/jbc.M806228200; Results, Regulatory Site, and Figure 4, comparison of the two Saccharomyces variants with the Kluyveromyces complex. | supports | The authors consider both covalent and noncovalent substrate binding near Cys221 in the yeast variants. The 5 Å residue list printed in that section describes the phosphonate complex of K. lactis. |
| acetoin-site-rates | PMID:28170226 https://pubmed.ncbi.nlm.nih.gov/28170226/; MED abstract, variant series including C221A/C222A and interpretation of the kinetic measurements. | supports | The substitutions changed the kinetics without eliminating activation in that study. The authors assign the covalent interaction a role in the speed of activation. |
| acetoin-site-assay | PMID:8257682 https://doi.org/10.1021/bi00212a012; Experimental Procedures and Figure 1, pp. 13473–13475, acetaldehyde series and effector comparison. | supports | The authors compared acetoin formation with and without pyruvamide in a brewery mixture and the separated α₄ fraction. Neither preparation identifies an S288C isozyme. |
| acetoin-site-omission | PMID:11412091 https://doi.org/10.1021/bi002856m; Printed p. 7372, Results on omission of pyruvate in the recombinant series. | supports | The authors report no measurable acetoin without pyruvate for the recombinant wild type, D28A and E477Q. A substrate site conserved across isozymes cannot replace this control. |
| acetoin-site-strains | PMID:22904058 https://doi.org/10.1128/AEM.01675-12; Tables 1 and 4 on pp. 7539 and 7543, then Table 5 and the Figure 4 legend on p. 7545. | supports | Table 1 assigns IMZ030 to PDC1 and IMZ031 to PDC6. The pyruvate rows in Table 4 and the strain labels in Table 5 agree. The Figure 4 legend reverses these labels for ketoisocaproate. I used the strain and pyruvate tables for the acetoin record. |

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
- The steady-state maps comprise three biological replicates measured twice. The Pdc5 pool varies substantially. Pdc6 has one unique peptide in these input data and two maps without signal. Soluble recovery does not imply exclusive localization in intact cells.
- Pdc1 served as a cytosolic marker. The classifier is not independent of that annotation. In the older survey, the subcellular and submitochondrial measurements each group Pdc1 with Pdc5. The purified versus crude comparison has separate groups.
- The Pdc6 mitochondrial prediction rests on a filtered mass spectrometry assignment without an individual import or topology measurement. The dispersion values in Table S2B match sample standard deviations despite the SEM heading. The word high-confidence describes membership in the authors’ set. It does not establish mitochondrial acetoin production.
- The untagged S288C genes were expressed separately in a CEN.PK derivative. The purified tagged series used BY4741 inserts and a different expression host. Their Hill coefficients describe rates across pyruvate concentrations and do not measure binding affinities.
- Only the Pdc1 variants have the structural comparison here. The 2VK8 file names 2OP as a hydroxy acid at the site the paper interprets as a pyruvate adduct. No equivalence between these ligand identifiers or obligatory covalent activation is assumed.
- The tagged reference preparation is assigned to Pdc1 through its published expression lineage. The donor strain and complete sequence remain uncertain. The two lower traces in Figure 8 include different activation conditions. The assignments follow the manuscript text and caption without remeasuring traces.
- The supplied ionic forms conserve atoms and charge. The net hydron does not locate an individual proton transfer. The model leaves lactyl-ThDP and enamine in the step description and assigns no free pool, compartment, stereochemical measurement or exchange between enzymes to the adduct.
- The acid-quench example comes from a different enzyme. The reverse acetaldehyde spectrum is attributed to unpublished data in a review. Neither observation assigns a forward acetoin reaction. The additional regulatory comparisons are limited to the available abstracts.
- The indexed Results text gives a qualitative negative result without pyruvate. It does not specify an acetoin detection limit or name D28N in that result. The publisher PDF was unavailable.
- The companion abstract covers D28A and E477Q. Sequence differences in related crystal structures preclude treating them as verified sequences of the assayed proteins. D28N remains a comparison.
- The 50% wild-type enantiomeric excess at pH 6 served as the calibration assumption. It cannot independently establish the stereochemistry or gene identity of a brewery preparation.
- The fitted inhibition constant applies to the decreasing part of the D28A response with acetaldehyde present. The residual activity remains above zero. This result cannot establish inhibition of wild-type Pdc1.
- Baykal et al. used different concentrations of D28A and E477Q, and only E477Q appears among the yeast chromatograms in Figure 6. The D28A result comes from Table 1 and the text. Product yields alone cannot establish relative catalytic rates.
- The chiral measurements of 88% and 94% R excess differ from the earlier optical estimates of 63.86% and 65.76%. The latter depend on a 50% assumption for wild type. The data do not establish the cause of the differences or the composition of a brewery preparation.
- The D28A proton NMR ratio compares acetolactate with acetoin. Thermal conversion of acetolactate could affect an acetoin measurement. The paper gives no correction that can be transferred across assays.
- H14-02 lacks Pdc1 and Pdc5 together. The abstract reports a 12.79-fold increase in acetoin and a 40.91% decrease in decarboxylase activity. It does not assign the residual activity to Pdc6, measure instantaneous flux or distinguish the two substrate pairs.
- Purified diacetyl reductases provide a separate source of both acetoin enantiomers. The BDH1 studies show that consumption can affect the observed concentration. These studies do not identify which reactions account for the H14-02 phenotype.
- The YSH 4.127-1A purification and both 1995 tritium studies were assessed from the primary abstracts. The indexed abstract for PMID 7577997 is truncated. The kinetic comparison cannot establish the gene identity of the brewery α₄ fraction.
- The intrinsic deuterium isotope effect of 4.1 was inferred from a concentration series. It is neither a rate constant nor a measurement of occupancy or binding order. The carbon discrimination experiment also contained pyruvate. An enamine produced by decarboxylation in the mixed reaction does not establish that a discrete enamine accumulates when acetaldehyde is the only carbon substrate.
- The 43% and 54% measurements compare specific radioactivities. They cannot apportion acetoin flux. The solvent isotope effects for cofactor reprotonation and acetaldehyde formation are distinct measurements in the release direction.
- Both proposed steps use formal dianions for atom and charge balance. The experiments do not resolve intermediate protonation states, the lifetime of an enamine or the stereochemistry of bound hydroxyethyl-ThDP.
- Table 2.8 in the Warwick thesis reports normalized initial rates. The low yeast result was detected by gas chromatography. It cannot be compared directly with the sensitivity of the recombinant coupled assay or attributed to a single gene.
- The S288C reference identifies BDH1. The untagged preparation from WV36-405, the FY834 deletion series and the H14 comparison do not establish identical alleles or expression.
- The 2000 evidence was available as a primary abstract. Its oxidation result concerns the direction from acetoin to diacetyl. The 2016 article reports the opposite reaction with NADH regeneration. Its supplementary filtrate chromatograms were not independently checked.
- The reported kinetic constants for acetoin concern a mixture. The diacetyl endpoint does not establish whether R-acetoin dissociates between reductions. Neither experiment traces a product from a particular Pdc enzyme to Bdh1 in yeast.
- Figure 3 reports a 71-hour profile. The additional ARA1 deletion comparison used a separate 70-hour measurement. The ratio of 3.1 in the Discussion is not a calculation from those means. None of these measurements tests Pdc6 in isolation.
- The D-422 tables were read from indexed primary text with imperfect OCR. The digest covers an attributed reading and selected values. The original PDF was unavailable. The older yeast juice study was accessible as an index entry only.
- Both yeast fragments contained label and their recoveries differed. The rotation control used bacterial acetoin. It cannot measure carbon redistribution during the yeast preparation. The reciprocal tracer experiment used pig heart.
- Both Table III conditions contained pyruvate. Carbon dioxide measured its consumption indirectly. The 40 minute percentage differs slightly from the value calculated with the displayed amounts.
- The preparations, assay volumes and readouts differ. Storage affected the activity ratio. Figure 6 gives no matched untreated time course through 60 minutes. Changes in activity alone cannot identify a protease, separate catalytic sites or the active PDC gene.
- The two steps encode a historical proposal. Acid quenching can protonate an enamine. A hydroxyethyl-ThDP signal after quenching cannot establish the reactive species before quenching. Neither proposed step establishes an isozyme or a cellular compartment.
- The 2006 chromatogram does not distinguish acetoin enantiomers. The authors give two values for the diacetyl Michaelis constant, 5.0 mM in the Results and 7.7 mM in the table. I retained the discrepancy and used neither value to infer flux.
- The 2006 caption assigns a small peak to butanediol, while the Results explicitly question that assignment. The 2010 chiral analysis separates the products in a different preparation. The mixed substrate experiment alone cannot identify the individual precursor of each diol.
- I assessed the Bae study from the indexed abstract. It identifies R-acetoin as a substrate for meso-diol formation in vitro. It does not give the cofactor for each protein or assign activity in the H14-02 or FY backgrounds.
- The 2VK1 sequence differs from the S288C Pdc1 sequence at five positions. This supports protein identity but cannot establish the complete sequence of the preparation used by Baykal and colleagues.
- A positive optical signal supports S enrichment under the authors’ calibration. It does not demonstrate a pure product. Heating acetolactate can produce racemic acetoin.
- The 68% acetoin yield would exceed the 7/13 limit if both numbers came from one mixture, only the two modeled reactions contributed and yield meant moles of acetoin per mole of initial pyruvate. The article discusses normalization in the bacterial E1 comparison. The data do not identify which assumption fails for yeast D28A.
- The 1999 study was available as an indexed abstract. The 2001 paper describes the tagged proteins and the indirect activity assay. Neither measurement determines the acetolactate enantiomeric ratio for Ilv2.
- The two Ilv2 forms in the strain with a truncated allele migrated together. The position of the band cannot distinguish the contribution of each allele. Fractionation does not determine the location of catalysis.
- The fermentation study reports total diacetyl after heating. It cannot quantify the free diacetyl available before heating or trace its transfer to a particular reductase.
- The thesis and the article describe overlapping experiments. Their kinetic estimates use different fits. Oye3 activity was undetectable at low micromolar diacetyl in the thesis, whereas the product assay used millimolar substrate.
- The article gives 5 mM NADPH in the chromatography methods and 10 mM in the Figure 4 legend. The kinetic methods extend to 128 mM diacetyl and the Figure 5 legend to 64 mM. I retained both descriptions. The printed specificity values also disagree with the text for Oye3.
- The omission control in Figure 4B used Oye1. The authors report prolonged incubations for Oye1 and Oye2 only. The chromatograms do not establish product configuration or exclude further reduction by Oye3.
- The S288C proteins supply reference identities. The spectra support oxidized FMN binding but cannot establish the ionic state of the bound cofactor. The FMN charge follows ChEBI.
- The double deletion retained diacetyl clearance. Its doubling time measures growth under exposure. Neither observation partitions cellular flux among the reductases. The second residual activity peak remains unidentified.
- The two probes distinguish the reference transcripts in a pairwise comparison. This comparison cannot rule out other hybridization targets or sequence differences in FY834.
- The RNA comparisons show the effects of deleting each locus. The short interval between the two genes leaves open local effects of the disruption. The study does not demonstrate a direct interaction between their protein products and the neighboring promoters.
- Figure 6 reports means and standard deviations. The approximate percentages follow the authors’ text. They do not give absolute transcript counts or a measure of enzyme abundance.
- The negative Bdh2 comparisons have no stated numerical detection limit. The tagged preparations have distinct stability and activity constraints. Testing a diol and acetoin does not resolve the separate UniProt annotation for diacetyl.
- The shared literature retrievals failed. I checked the retained article PDF and the public NCBI and UniProt records. The V5 full-text lookup returned a download page, so its comparison remains limited to the indexed abstract. CBORG tools were unavailable.
- The authors attributed the lower turnover to storage. Repeating the assay after a new purification also changes the preparation. The comparison cannot establish a molecular mechanism for the activity loss.
- The kinetic methods describe several tagging arrangements. I could not establish an exact tag and strain combination for each enzyme in the storage comparison. The Pdc6 row gives no standard error for either parameter.
- The six peptides distinguish the three reference isozymes in a pairwise check. I did not infer specificity against the whole yeast proteome. The earlier targeted assay detected neither Pdc5 peptide, and I could not determine which peptide measurements underlie the later Pdc5 estimate.
- The model sums three sources of acetaldehyde. It has no acetoin reaction, and the fitted rates cannot determine acetoin production by an individual enzyme.
- The shared catalog calls did not supply the articles. I checked the institutional resolver and inspected the open kinetic article and model supplement. I read the earlier proteomics paper through PMC. Its checksum covers the selected strain and Pdc paragraphs. I could not verify its supplementary tables or use CBORG.
- The commercial strain comparisons report endpoint concentrations with no strain-specific uncertainty intervals in Table 2. The sign of the diol change differs in K1M. No tracer quantifies the contribution of either acetoin pathway.
- The V5 deletion comparison does not resolve the acetoin enantiomers. Its combined active-diol column cannot supply a separate R,R value. The diacetyl measurements have different units from the acetoin measurements.
- The high-sugar time course represents one run. The summary table describes two experiments. The preliminary series does not predict a consistent advantage of the altered coenzyme specificity across all conditions.
- I verified the commercial strain values in the public article and retained a structured extract of the selected Table 2 columns. A separate request for the standalone table returned a browser check. The coenzyme paper and the cross-yeast Pdc comparison were available to me only at abstract scope.
- Shared retrieval was incomplete or failed. I checked the local and transferred catalogs, institutional resolver, public articles, reviewed protein records and retained proteome. CBORG was unavailable. The evidence remains local.
- The fluorescence estimates come from the printed axis and bar heights. The study reports three independently grown samples. A bar unresolved at this scale cannot establish zero expression. Differences in plotted means do not establish statistical significance.
- The THI2 and THI3 deletions test genetic dependence. The 59A allelic comparison uses a separate background and fermentation conditions. The measurements cannot establish direct repression by either protein.
- The short promoter comparison in S3 Fig. uses C. glabrata. Its direction cannot substitute for the S. cerevisiae response. S4 Fig. compares lengths under starvation only.
- The isolated Pdc2 binding experiment used a fragment and varied thiamine diphosphate and magnesium together. The tethered activation assay used a Gal4 construct. These experiments leave the composition and activity of the native promoter complex open.
- I could inspect only the abstract of the 2026 study of 2-deoxyglucose sensitivity. It cannot support assignment of a specific PDC5 assay, strain or C-terminal boundary. The partial PDC2 deletion study discusses acetoin without reporting it as a measured endpoint.
- The retained 2000 abstract reports product assignments and kinetics. I also checked the available article text for the figure and kinetic table. I did not independently read peak areas from the chromatograms. The later paper describes R-acetoin production from the R,R-diol without showing those data.
- The 1990 purification and the 2001 growth study were available as abstracts. Matching selectivity at one stereocenter cannot establish that the earlier four-subunit preparation was the YAL060W homodimer. Growth on a diol does not quantify its conversion to acetoin.
- The FY834 staining method mentions a mixture of diols while the legend specifies the R,R-diol. I used the band pattern only to compare activity across samples. Balanced equations and purified enzyme rates cannot establish the relative fluxes in a culture.
- The two fusion studies were available here as indexed abstracts. The 1993 abstract is truncated. I could not verify the complete fusion sequence or match the assay preparation to an individual revertant.
- The distance comparison uses the deposited coordinates. It does not refine the ligands against density, measure affinity or predict the effect of replacing Tyr157.
- The Figure 4 legend in the 2012 study reverses IMZ030 and IMZ031 relative to Tables 1, 4 and 5. That figure concerns ketoisocaproate. The pyruvate assignments rely on Tables 1 and 4.
- I checked all 14 ligand positions against the deposited atoms. The 5 Å comparison includes residues from both subunits at the catalytic site and excludes waters and cofactors.
- The three detailed mechanisms and the distinction between diol oxidation and carbon–carbon bond formation are unchanged. I checked the intervening identifier additions against the previous review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270101T234436Z-yeast-pdc-regulatory-site
kind: record
repository: CultureBotAI/PathwayMech
title: Can the pyruvate and pyruvamide structures identify which yeast enzymes form
  acetoin?
started_at: '2027-01-01T23:44:19.039314Z'
finished_at: '2027-01-01T23:44:36.666273Z'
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
summary: The three yeast decarboxylases share the residues around the two pyruvates
  in the Pdc1 D28A model. Pdc6 lacks the Tyr157 hydroxyl near pyruvamide in a separate
  brewery structure. These observations distinguish two ligand sites but leave five
  acetoin assignments unverified.
source:
  git_revision: 0c359d774d9c55ee8c89200e4b0f4c474f713e5d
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
  - path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    sha256: c822c94887c63e1cd82bbf553bbea6c9d512a66ce145f46ebacf004b07ed33a9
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
  - path: history/records/pyruvate-fermentation-to-acetoin-iii/2027-01-01T232238Z-codex-e7c0dc.yaml
    sha256: 85bf0619b39db5da7f47aded3b941101dce742623d726a12625ec26d427e7eea
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-pdc-regulatory-site-0101-application.json
    sha256: a5eddf47e85dd231e690f47e941b3bd8adc3e5d4112763b15f9a2f7faa9fdf74
    role: context
  - path: reviews/structured/20270101T152752Z-yeast-acetoin-stereochemistry/review.yaml
    sha256: 8edae5ed492de3a03fed03d61117ada8f278da72bbb1be3af08dc7df6d5f1e13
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
  selection: The complete yeast acetoin pathway, the three exact mappings, three detailed
    mechanisms and all rendered links. I compared the sequences with the structure
    files, checked the strain labels against the pyruvate table and assessed whether
    either fusion study identifies an acetoin catalyst.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-440
checks:
- check_id: render-pages
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Rendered all 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: sssom-export
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All source mappings agree with the earlier export.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: kgx-export
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-pdc-regulatory-site-0101/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-pdc-regulatory-site-0101/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The independently exported 21,126 edges and 6,877 nodes match the page
    downloads.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: lint
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Ruff checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: validate-strict
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The closed schema validated 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: check-identifiers
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: All identifier and label policies passed for 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: validate-history
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: History checks passed for all record events.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: check-pages
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 330 records agree with the generated pages.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: validate
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Project validation passed for all 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: test
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8527 passed, 3 skipped, 22 warnings.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: The curation commit passed whitespace checks.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
  locator: Complete maintained record including source mappings, enzyme qualifiers,
    reaction detail, and evidence for each link.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  support: supports
  snapshot_sha256: c822c94887c63e1cd82bbf553bbea6c9d512a66ce145f46ebacf004b07ed33a9
  summary: The record has 54 participants, 16 reactions, 199 edges including 38 predictions
    and 126 references. The PDC1, PDC5 and PDC6 mappings agree with their S288C protein
    records.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20270101T152752Z-yeast-acetoin-stereochemistry/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  support: context_only
  snapshot_sha256: 8edae5ed492de3a03fed03d61117ada8f278da72bbb1be3af08dc7df6d5f1e13
  summary: The preceding review retained five conditional decarboxylase assignments.
    It distinguished acetoin formation from the corresponding diols from the two proposed
    carbon–carbon bond forming reactions.
- evidence_id: projection
  kind: record_content
  reference: pages/records/gomodel_YeastPathways_PWY3O-440.html
  locator: Acetoin record page, 199 pathway links and 29 reaction detail links, browser,
    map, index and graph downloads.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  support: supports
  summary: All 199 pathway links and 29 detailed links resolve. The export preserves
    1,495 direct and 181 endpoint evidence entries. The three mechanisms retain 153
    evidence entries. All 20,927 edges outside this record are unchanged.
  snapshot_sha256: 25de514fd515e538840671978e1c327c791ac593102dac5fee8828595f399511
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-pdc-regulatory-site-0101-application.json
  locator: Application for the twenty reduction coefficients. The preceding application
    is research/causal_graphs/2026-12-10/yeast-bdh1-oxidation-0101-application.json.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  support: supports
  snapshot_sha256: a5eddf47e85dd231e690f47e941b3bd8adc3e5d4112763b15f9a2f7faa9fdf74
  summary: Ten existing edges gain evidence on the two pockets, the activation assays
    and the fusion strains. The five conditional assignments retain their prediction
    labels. The identities, coefficients and endpoint qualifiers are unchanged.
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
- evidence_id: acetoin-profile-pdc6-soluble
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A826–G826 and M826
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: For P26263 (PDC6), four maps provided a measurement. The estimated cytosolic
    fraction in each was 1.0. Two maps were unquantified. This result cannot exclude
    a minor pool elsewhere.
  accessed_at: '2026-12-28T08:46:06.330787Z'
- evidence_id: acetoin-profile-design
  kind: primary_source
  reference: PMID:41330938
  locator: Results, steady-state maps, Figure 1a–b and Methods, Yeast strains and
    Cytosolic pool analysis
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: Unperturbed W303-derived yeast was mapped in three biological replicates
    with two technical replicates each. The authors estimated the cytosolic fraction
    using intensities weighted by protein recovery across all seven fractions.
  accessed_at: '2026-12-28T08:46:06.330967Z'
- evidence_id: acetoin-profile-release
  kind: primary_source
  reference: PMID:41330938
  locator: Results, recovery in the cytosol fraction, Figure 1 and Supplementary Figure
    1 callout
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: Some organelle contents entered the supernatant. The authors specifically
    caution that damaged nuclei can release proteins into this fraction. Conversely,
    cytosolic complexes may sediment with organelles. A recovery estimate need not
    equal the fraction in the cytosol of intact cells.
  accessed_at: '2026-12-28T08:46:06.331079Z'
- evidence_id: acetoin-profile-supernatant
  kind: primary_source
  reference: PMID:28658629
  locator: Table S2A row 1352, A–M, O, Q, S, U and individual peptide counts V–BO
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  summary: The single-protein group 1403 identifies Pdc6 in three of four total lysates
    and all four postmitochondrial supernatants. Neither mitochondrial fraction yielded
    a quantified value in this experiment. The corresponding mean intensity cells
    L and M are blank.
  accessed_at: '2026-12-28T08:46:06.343155Z'
- evidence_id: acetoin-profile-ratio
  kind: primary_source
  reference: PMID:28658629
  locator: Table S2B row 676, A–Q, and Table S2C row 1329, A–K
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  summary: A separate mitochondrial comparison identified Pdc6 in group 1529 with
    12 unique peptides and 49.2% sequence coverage. The four log2 ratios of purified
    to crude fractions are 0.35428, −0.10090, 0.14086 and 0.04100. The mean is 0.10881.
    The authors retained this group in class 1.
  accessed_at: '2026-12-28T08:46:06.354977Z'
- evidence_id: acetoin-profile-classification
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, row 2638, A–B, F, L–M, AO–AX and
    BH. Compare Table S2A row 1352.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: Pdc6 appears in List A and in the high-confidence mitochondrial set. The
    two zero mitochondrial intensities summarize a survey with zero quantified replicates
    in those fractions. A different measurement supplies the class 1 assignment. Column
    BH gives no submitochondrial site.
  accessed_at: '2026-12-28T08:46:06.357356Z'
- evidence_id: acetoin-profile-pdc1-soluble
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A141–G141 and M141
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P06169 (PDC1) has a mean cytosolic fraction of 0.9317 with standard deviation
    0.0036 across six measurements. The complementary estimate of 0.0683 combines
    the sedimented fractions.
  accessed_at: '2026-12-28T08:46:06.357958Z'
- evidence_id: acetoin-profile-group
  kind: primary_source
  reference: PMID:28658629
  locator: Table S2A row 2293 (A–D, I), S2G row 820 (A–D, M) and S2H row 823 (A–D)
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  summary: Group 2344 of the subcellular survey and group 934 of the submitochondrial
    survey each include both YLR044C and YLR134W. The leading accession is P06169
    in both. Neither group assigns a mitochondrial signal to Pdc1 or Pdc5 individually.
  accessed_at: '2026-12-28T08:46:06.370067Z'
- evidence_id: acetoin-profile-depleted
  kind: primary_source
  reference: PMID:28658629
  locator: Table S2B rows 3072 and 3191, A–Q. Table S2C rows 2210 and 2259, A–K.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  summary: The mitochondrial comparison distinguishes Pdc1 and Pdc5, reporting 107
    and 6 unique peptides, respectively. Each of the four log2 ratios of purified
    to crude mitochondrial abundance is negative for both proteins. The means are
    −2.485 and −2.696. Neither protein entered the filtered class 1 set.
  accessed_at: '2026-12-28T08:46:06.381428Z'
- evidence_id: acetoin-profile-pdc5-soluble
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A456–G456 and M456
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P16467 (PDC5) has a mean cytosolic fraction of 0.7759 with standard deviation
    0.3850 across six measurements. The mean masks considerable variation among maps.
  accessed_at: '2026-12-28T08:46:06.382148Z'
- evidence_id: acetoin-profile-marker
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A59–F59. Compare Supplementary
    Data 2, (B) row 39 and Supplementary Data 3, SVM predictions row 59.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The classifier assigns Pdc1 to the cytosol with very high confidence. Pdc1
    itself was a cytosolic marker. The classification is not independent confirmation
    of the marker annotation. The recovery estimate comes from a separate calculation.
  accessed_at: '2026-12-28T08:46:06.382748Z'
- evidence_id: acetoin-profile-identity
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, A–B, F, H and AS, AX, BJ in rows
    4310, 4400 and 2638
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: The sequence for each of Pdc1, Pdc5 and Pdc6 matches its reviewed yeast
    reference. The group numbers change between experiments. Pdc1 and Pdc5 share groups
    2344 and 934 in two experiments but have separate groups 2419 and 2469 in the
    purified versus crude mitochondrial comparison.
  accessed_at: '2026-12-28T08:46:06.385097Z'
- evidence_id: acetoin-profile-dispersion
  kind: primary_source
  reference: PMID:28658629
  locator: Table S2B K676–L676 and L2, compared with Table S2C H1329–K1329
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  summary: Column L is headed SEM. For Pdc6 its value of 0.19136 matches the sample
    standard deviation of the four log2 ratios. The standard error calculated from
    those four values is 0.09568. Membership in the authors’ class does not demonstrate
    a specific intramitochondrial location.
  accessed_at: '2026-12-28T08:46:06.397398Z'
- evidence_id: acetoin-profile-marker-list
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx
  locator: Supplementary Data 2, (B) row 39 and (A) rows 729, 1099 and 1503.
  snapshot_sha256: d78659c95201f2e44f4ddf2003b78908d410e9c4c19519cedc799fa82c84bead
  support: supports
  summary: All three reference labels say cytosol. Among these isozymes only Pdc1
    is listed as a compartment marker. The labels for Pdc5 and Pdc6 in the reference
    table are not classifier outputs.
  accessed_at: '2026-12-28T08:46:06.397714Z'
- evidence_id: acetoin-profile-linked-pools
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx
  locator: Supplementary Data 3, MC split rows 981, 1543 and 1718, columns A–S. Check
    ReferenceMaps_normalized_data row 112 and SVM predictions row 59.
  snapshot_sha256: 95f0a55f7e759e5f0ab46c3e99b8eb2c1f72bf9081db6542177c54b139a2bc0b
  support: supports
  summary: The means, standard deviations and counts of measured maps agree with Supplementary
    Data 1. Only Pdc1 has a complete set of sedimented profiles and an SVM call among
    these three. Its classifier score of 0.9938 and cytosolic recovery of 0.9317 are
    distinct quantities.
  accessed_at: '2026-12-28T08:46:06.401013Z'
- evidence_id: acetoin-profile-raw-isozymes
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt
    lines 192, 538 and 925 with header counted. Check majority IDs, peptide counts
    and all six LFQ maps.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: supports
  summary: The Pdc1, Pdc5 and Pdc6 rows contain single accessions with 35, 5 and 1
    unique peptides, respectively. Pdc5 has zero cytosolic intensity in map 1 and
    zero sedimented intensities in map 5. For Pdc6 only maps 1, 2, 4 and 6 have signal,
    all in the cytosolic fraction. Zero intensity is not proof of absence.
  accessed_at: '2026-12-28T08:46:06.408985Z'
- evidence_id: acetoin-profile-six-profiles
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip
  locator: Supplementary Data 14, Steady State Maps, domqc_settings, YeastMarkers
    and AnalysedDatasets, 0/1 normalized data. Compare Supplementary Data 3 row 112.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: supports
  summary: The profile settings exclude the cytosol channel. The 36 Pdc1 normalized
    values agree with division by each map’s six-fraction total. The paper separately
    weights seven fractions by protein recovery for the cytosolic estimate. Raw intensity
    ratios alone cannot reproduce that estimate.
  accessed_at: '2026-12-28T08:46:06.414150Z'
- evidence_id: acetoin-profile-classification-method
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/PMC5494306.1.xml
  locator: Morgenstern et al., Figures 1 and 2, high-confidence set criteria and Table
    S2 legend, parts A–C.
  snapshot_sha256: ab2f9743a73c577a37e97da77ae21c372cd5b53414c489ea59706cc807c493f2
  support: supports
  summary: The filtered class 1 group required greater than 20% coverage and standard
    deviation below 0.75. Subcellular profiling and the four-replicate purified versus
    crude comparison have distinct depositions, PXD006128 and PXD006151. The experiments
    do not measure acetoin.
  accessed_at: '2026-12-28T08:46:06.414285Z'
- evidence_id: acetoin-profile-fraction-control
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc1.pdf
  locator: Document S1, Figure S5A, third ratio panel, pp. 12–13, and Table S4A, third
    block, p. 18.
  snapshot_sha256: df6965a750e713388342d3af9b948647ad22b6f56b9e39c4fd3b8746dd1ad7e3
  support: supports
  summary: Figure S5A includes a Pdc6 ratio point. The separate Pdc6 entry at YGR087C
    in Table S4A is in regular type. The caption reserves boldface for proteins selected
    for additional experimental validation. The point does not by itself demonstrate
    mitochondrial import.
  accessed_at: '2026-12-28T08:46:06.426821Z'
- evidence_id: acetoin-profile-third-table
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc4.xlsx
  locator: Table S3, Legend & Footnotes and High-confidence mito. proteome, A318–J318.
  snapshot_sha256: c2dc382128a4338e01153f530b0544b9d0e0e16b20bc02039f114a97a44e6f1a
  support: supports
  summary: The list includes P26263 at YGR087C without a submitochondrial assignment.
    Columns G through I give the same rounded whole-cell copy numbers as Table S2D
    row 1506. These numbers are not copies within mitochondria.
  accessed_at: '2026-12-28T08:46:06.426991Z'
- evidence_id: acetoin-profile-precision
  kind: primary_source
  reference: PMID:28658629
  locator: Table S2C H2210–K2210 and H2259–K2259, compared with Table S2B K3072–L3072
    and K3191–L3191.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  summary: For Pdc1 and Pdc5, column L also reproduces the sample standard deviation
    of the four ratios, 0.43907 and 0.14372. Dividing by two gives the standard errors.
    The site assignment does not depend on a significance test inferred from that
    heading.
  accessed_at: '2026-12-28T08:46:06.439111Z'
- evidence_id: acetoin-profile-whole-cell
  kind: primary_source
  reference: PMID:28658629
  locator: Table S2D row 1506, A–N and Table S2E row 1506, A–I. Compare Table S1 row
    2638, AZ–BD.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  summary: In the absolute quantification experiment Pdc6 has its own group 1588 with
    eight unique peptides. The estimates round to 101, 106 and 487 copies per cell
    on glucose, galactose and glycerol. The authors grade their accuracy as medium.
    No compartment was assigned by these counts.
  accessed_at: '2026-12-28T08:46:06.451481Z'
- evidence_id: pdc-cycle-prep
  kind: primary_source
  reference: PMID:22300533
  locator: Experimental procedures, overexpression and purification of YPDC variants.
    References 22 (DOI 10.1021/bi002855u) and 24.
  summary: The authors expressed yeast PDC in Escherichia coli BL21(DE3). The YPDC
    reference protein carried a C-terminal His6 tag. Their purification citation includes
    Liu et al. The article distinguishes this preparation from the substituted proteins.
  snapshot_sha256: de054efb5d7c6bb4171539f4d18c8b839027e6e26926cb5f42135b27a8690c0d
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-lineage
  kind: primary_source
  reference: PMID:17182735
  locator: Materials and Methods, bacterial strains and plasmids and purification
    of proteins. Reference 36 (DOI 10.1021/bi002855u).
  summary: This laboratory identifies pET22b(+)-pdcI as its source of C-terminal His6
    yeast PDC and cites the same Liu et al. preparation. This supports the Pdc1 assignment
    by provenance. The complete sequence of the later assay sample remains unverified.
  snapshot_sha256: 00923d610f76685f29842e20e9cb57ec96295e130ee2d48a56134c791daada85
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-assay
  kind: primary_source
  reference: PMID:22300533
  locator: Experimental procedures, determination of YPDC activity. Table 1, YPDC
    row.
  summary: The assay coupled acetaldehyde from pyruvate to alcohol dehydrogenase and
    followed NADH loss at 340 nm with ThDP and Mg²⁺ present. Table 1 reports a turnover
    number of 60 per second per subunit for YPDC.
  snapshot_sha256: de054efb5d7c6bb4171539f4d18c8b839027e6e26926cb5f42135b27a8690c0d
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-hill
  kind: primary_source
  reference: PMID:22300533
  locator: Table 1, YPDC row and footnote d. Results, steady-state kinetics.
  summary: The reference enzyme shows substrate activation with a Hill coefficient
    of 1.88 ± 0.06 and half-maximal rate at 1.1 ± 0.2 mM pyruvate. The C221E/C222A
    row is a prior double-mutant result.
  snapshot_sha256: de054efb5d7c6bb4171539f4d18c8b839027e6e26926cb5f42135b27a8690c0d
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-route
  kind: primary_source
  reference: PMID:22300533
  locator: Introduction, first paragraph and discussion of Scheme 1A. Compare Discussion
    on the 310 nm signal.
  summary: The authors describe pyruvate addition to bound ThDP to give lactyl-ThDP,
    decarboxylation to an enamine and formation of hydroxyethyl-ThDP before acetaldehyde
    release. The cofactor participates throughout the catalytic cycle.
  snapshot_sha256: de054efb5d7c6bb4171539f4d18c8b839027e6e26926cb5f42135b27a8690c0d
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-nmr
  kind: primary_source
  reference: PMID:22300533
  locator: Results, transient-state NMR paragraph for YPDC and Figure 8, bottom two
    traces and caption. Compare Figure 9.
  summary: The authors report lactyl-ThDP, hydroxyethyl-ThDP and ThDP after quenching
    YPDC with pyruvate at 35 ms. They group hydroxyethyl-ThDP and enamine in the steady-state
    interpretation. The 54.4% and 59% values in the upper traces belong to E51D and
    E477Q.
  snapshot_sha256: de054efb5d7c6bb4171539f4d18c8b839027e6e26926cb5f42135b27a8690c0d
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-quench
  kind: primary_source
  reference: PMID:15888311
  locator: Review, discussion of acid quenching and the E1 component of the Escherichia
    coli pyruvate dehydrogenase complex near Figure 6.
  summary: The review explains that acid quenching can convert enamine into hydroxyethyl-ThDP.
    This example supplies a methodological caution for the yeast spectra. It does
    not measure either intermediate in yeast.
  snapshot_sha256: 2d8a15f47b222d9905dd11714c46105702abaa5fb6204faf2b43c9f3cab597b7
  support: context_only
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-reverse
  kind: primary_source
  reference: PMID:19476485
  locator: Figure 9 and adjacent text on mixing yeast PDC with acetaldehyde.
  summary: The authors assign a signal near 310 nm after adding acetaldehyde to yeast
    PDC to the iminopyrimidine form of hydroxyethyl-ThDP. They credit unpublished
    observations. The reverse experiment gives neither a forward release rate nor
    an isozyme assignment.
  snapshot_sha256: be7b25fc3170bc49ee70697160f4d0b8f5d6a5dfeae66bc236d882f810abc08e
  support: context_only
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-identity
  kind: authority
  reference: CHEBI:58939
  locator: ChEBI 255, term CHEBI:58939, label, definition, chemrof:generalized_empirical_formula
    and chemrof:charge.
  summary: ChEBI defines the hydroxyethyl adduct as a dianion with formula C14H20N4O8P2S.
    The specified charge describes the chosen formal representation. The entry does
    not specify the configuration of the hydroxyethyl group.
  snapshot_sha256: 268a6d196e4b038d75f87885c9fc0aa91a749604a1181c6a2b064847e09b3318
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-balance
  kind: authority
  reference: CHEBI:58939
  locator: ChEBI 255, formula and charge fields for CHEBI:58937, CHEBI:58939 and CHEBI:15343.
  summary: The dianions of ThDP and hydroxyethyl-ThDP differ by C2H4O, the formula
    of acetaldehyde. Regeneration of one ThDP with release of one acetaldehyde conserves
    atoms and charge. This is a formal balance check.
  snapshot_sha256: 268a6d196e4b038d75f87885c9fc0aa91a749604a1181c6a2b064847e09b3318
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-site
  kind: primary_source
  reference: PMID:19246454
  locator: Results, comparison of PYR–ScPDC D28A and E477Q structures around Table
    1 and discussion of the regulatory site.
  summary: The paper assigns pyruvate near Cys221 in both variants and near thiamine
    diphosphate in D28A. It considers an equilibrium between covalent and noncovalent
    binding at the regulatory site. The Kluyveromyces lactis complex used a substrate
    analogue.
  snapshot_sha256: 06182d62588fcfae1d3c878b066c8b5772e5758b7152e157834af161e89f1586
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-d28
  kind: database
  reference: DOI:10.2210/pdb2vk1/pdb
  locator: 2VK1, _atom_site, author chains A–D, Cys221 SG, TPP 600 C2, PYR 602 and
    603 CA.
  summary: Across the four D28A chains the mean separation of PYR 603 from Cys221
    is 2.12 Å. A different ligand, PYR 602, lies a mean 1.69 Å from ThDP C2. The two
    positions distinguish regulatory and catalytic sites.
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-e477
  kind: database
  reference: DOI:10.2210/pdb2vk8/pdb
  locator: 2VK8, _chem_comp and _atom_site, chains A–D, Cys221 SG and 2OP 1566 CA.
  summary: The E477Q model places 2OP at distances of 1.955–2.107 Å from Cys221. The
    deposit names this component (2S)-2-hydroxypropanoic acid. The paper interprets
    a pyruvate adduct here. The component code alone cannot establish pyruvate identity.
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: context_only
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-early
  kind: primary_source
  reference: PMID:8180188
  locator: MED abstract, C221S, C222S and double-substitution comparison.
  summary: The authors report loss of substrate activation with C221S and retention
    with C222S in yeast PDC. These comparisons concern particular substitutions. The
    abstract does not establish the same response for every change at residue 221.
  snapshot_sha256: 26f3003e0f4de991785cab09e4cf5ebf5b20113f32a8c5782426df55938414ae
  support: context_only
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-late
  kind: primary_source
  reference: PMID:28170226
  locator: MED abstract, steady-state and transient measurements of six variants including
    C221A/C222A.
  summary: The later study reports residual activation in all tested variants and
    associates covalent binding with efficient activation. It distinguishes a faster
    transition from an absolute requirement for the covalent bond.
  snapshot_sha256: 87dc764509a165e7354d39558120a8f7366372ccffd6dd97e5e1808efa5a8107
  support: context_only
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-kin
  kind: primary_source
  reference: PMID:11412092
  locator: MED abstract, kinetic interpretation of D28 and E477 variants.
  summary: The authors interpret the variant data as compatible with catalysis by
    enzyme that has yet to undergo substrate activation. The proposed kinetic model
    allows more than one catalytic route.
  snapshot_sha256: 117fcc8f0b1553a825ea82ffcaf30d783398a4e9689d8ae8c45d4d2a836b39a0
  support: context_only
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-pur1
  kind: primary_source
  reference: PMID:23423327
  locator: pp. 9442–9445, purified proteins, Figure 2 and Table 2, ScPDC1.
  summary: Purified Pdc1 showed a sigmoidal response to pyruvate with a Hill coefficient
    of 1.9. The authors interpret the response as substrate activation during decarboxylation.
    The assay coupled acetaldehyde reduction to NADH loss.
  snapshot_sha256: 2a92135b12348d6d19d5202bf2275c1e66b7c3e71ab53662fda76f0c053c9b47
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-ext1
  kind: primary_source
  reference: PMID:22904058
  locator: pp. 7542–7543, pyruvate assay and Table 4, IMZ030, footnote a.
  summary: An independent extract expressing untagged Pdc1 gave a Hill coefficient
    of 1.9 ± 0.1 for pyruvate. The authors used a separate fit for the Michaelis constant
    and maximum rate. The extract measurement does not locate a regulatory site.
  snapshot_sha256: 5f7829f14a79f652d43ec10a4fd6ad1f8cf5c5a1367232276bc31c80de8c2247
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-pur5
  kind: primary_source
  reference: PMID:23423327
  locator: pp. 9442–9445, purified proteins, Figure 2 and Table 2, ScPDC5.
  summary: Purified Pdc5 showed a sigmoidal response to pyruvate with a Hill coefficient
    of 1.6. The authors interpret the response as substrate activation during decarboxylation.
    The assay coupled acetaldehyde reduction to NADH loss.
  snapshot_sha256: 2a92135b12348d6d19d5202bf2275c1e66b7c3e71ab53662fda76f0c053c9b47
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-ext5
  kind: primary_source
  reference: PMID:22904058
  locator: pp. 7542–7543, pyruvate assay and Table 4, IMZ024, footnote a.
  summary: An independent extract expressing untagged Pdc5 gave a Hill coefficient
    of 2.3 ± 0.2 for pyruvate. The authors used a separate fit for the Michaelis constant
    and maximum rate. The extract measurement does not locate a regulatory site.
  snapshot_sha256: 5f7829f14a79f652d43ec10a4fd6ad1f8cf5c5a1367232276bc31c80de8c2247
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-pur6
  kind: primary_source
  reference: PMID:23423327
  locator: pp. 9442–9445, purified proteins, Figure 2 and Table 2, ScPDC6.
  summary: Purified Pdc6 showed a sigmoidal response to pyruvate with a Hill coefficient
    of 1.7. The authors interpret the response as substrate activation during decarboxylation.
    The assay coupled acetaldehyde reduction to NADH loss.
  snapshot_sha256: 2a92135b12348d6d19d5202bf2275c1e66b7c3e71ab53662fda76f0c053c9b47
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-ext6
  kind: primary_source
  reference: PMID:22904058
  locator: pp. 7542–7543, pyruvate assay and Table 4, IMZ031, footnote a.
  summary: An independent extract expressing untagged Pdc6 gave a Hill coefficient
    of 2.2 ± 0.1 for pyruvate. The authors used a separate fit for the Michaelis constant
    and maximum rate. The extract measurement does not locate a regulatory site.
  snapshot_sha256: 5f7829f14a79f652d43ec10a4fd6ad1f8cf5c5a1367232276bc31c80de8c2247
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-pyr
  kind: authority
  reference: RHEA:45484
  locator: Rhea RDF, 45485/rh:substrates → 45484_L/rh:contains1 → Participant_45484_compound_3719/rh:compound
    → Compound_3719.
  summary: Rhea 45485 specifies pyruvate (CHEBI:15361) as a substrate with coefficient
    1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-hyd
  kind: authority
  reference: RHEA:45484
  locator: Rhea RDF, 45485/rh:substrates → 45484_L/rh:contains1 → Participant_45484_compound_3249/rh:compound
    → Compound_3249.
  summary: Rhea 45485 specifies H(+) (CHEBI:15378) as a substrate with coefficient
    1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-ald
  kind: authority
  reference: RHEA:45484
  locator: Rhea RDF, 45485/rh:products → 45484_R/rh:contains1 → Participant_45484_compound_3952/rh:compound
    → Compound_3952.
  summary: Rhea 45485 specifies acetaldehyde (CHEBI:15343) as a product with coefficient
    1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-gas
  kind: authority
  reference: RHEA:45484
  locator: Rhea RDF, 45485/rh:products → 45484_R/rh:contains1 → Participant_45484_compound_4391/rh:compound
    → Compound_4391.
  summary: Rhea 45485 specifies CO2 (CHEBI:16526) as a product with coefficient 1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-mixed-variants
  kind: primary_source
  reference: PMID:17083961
  locator: PMC1702321, author manuscript, sections 2.4 and 3.2, Figures 5–6 and Table
    1 discussion.
  summary: The E477Q and D28A acetoin assays included acetaldehyde and started with
    pyruvate. Product identification included GC-MS and proton NMR. A wild-type yield
    appears in the introductory discussion. The variant results leave the five native
    isozyme assignments open.
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: context_only
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-different-product
  kind: primary_source
  reference: PMID:26022970
  locator: MED abstract, stated objective and product in the pdc-null background.
  summary: The altered Pdc1 experiment measured phenylacetylcarbinol. Its outcome
    does not resolve acetoin production by an individual isozyme.
  snapshot_sha256: af997889119673f3e7d42e1cb404501ac8b0baecffec581d80061c87fb0b0716
  support: context_only
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-two-readouts
  kind: primary_source
  reference: PMID:11327837
  locator: MED abstract, C221A/C222A steady-state and progress-curve observations.
  summary: The authors describe loss of the steady-state activation signature in C221A/C222A
    and a lag in progress curves. The later variant study reports residual activation.
    These results caution against declaring activity or activation absolutely dependent
    on a single bond.
  snapshot_sha256: 16f2cd554f1acf83e3cec0059956482bbabfee8b83a2c5e4c214f2fec7a0ff88
  support: context_only
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-order
  kind: primary_source
  reference: PMID:11900538
  locator: MED abstract, transitions in wild-type yeast PDC and E477Q.
  summary: The authors distinguish two transitions and propose that regulatory and
    active-site binding can occur in either order. An effect of added acetaldehyde
    on conformation is insufficient to establish formation of acetoin from two acetaldehydes.
  snapshot_sha256: 34e6f02063a65ea6088a6f6cbff6f99ab7d5dbc079912fa06d45e1abd3291eb7
  support: context_only
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: pdc-cycle-histidine
  kind: primary_source
  reference: PMID:9477949
  locator: MED abstract, Hill coefficients in the H92 substitution series.
  summary: Substituting glycine, alanine or cysteine for H92 reduced the reported
    Hill coefficient from 2.0 to 1.2–1.3. These measurements support a change in the
    response to substrate and provide no assay of the two acetoin routes.
  snapshot_sha256: ada5d4497504a945eebb944a46e5200cbc1a655f9da715f894cfbf3ae1dd1444
  support: context_only
  accessed_at: '2026-12-28T13:20:11.300479Z'
- evidence_id: acetoin-control-construct
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: p. 7370, Enzyme Purification, WT and E477Q
  summary: The recombinant wild type and E477Q each carried a C-terminal His₆ tag.
    Both came from E. coli BL21 and underwent metal affinity purification. The article
    does not report complete sequences for the preparations used in the assays.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: supports
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-d28prep
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: p. 7370, Enzyme Purification, D28A and D28N
  summary: The authors expressed both Asp28 variants in E. coli BL21 and purified
    them by salt fractionation and anion exchange. They describe the C-terminal His₆
    tag specifically for wild type and E477Q.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: supports
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-assays
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: pp. 7370–7371, YPDC Assays and p. 7373, Studies of Acetolactate Production
  summary: Different coupled assays followed acetaldehyde and acetoin. For acetoin,
    butanediol dehydrogenase coupled product reduction to NADH loss. Adding acetolactate
    decarboxylase allowed the authors to estimate acetolactate by subtraction.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: context_only
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-omission
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: p. 7372, Results, final sentence on acetoin production before Figure 4
    on p. 7373
  summary: The authors report no measurable acetoin without pyruvate for wild-type
    yeast PDC, E477Q or D28A. They do not include D28N in that statement. The result
    concerns these preparations under the assay conditions and supplies no numerical
    upper bound.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: supports
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-sensitivity
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: p. 7373, Studies of Acetolactate Production, wild type at pH 5.1
  summary: The authors place a possible wild-type acetolactate rate of 0.01 unit/mg
    at the sensitivity limit. That estimate concerns the difference between two assays.
    It cannot set a detection threshold for acetoin when pyruvate was omitted.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: context_only
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-lag
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: p. 7375, Discussion, Acetoin Production by Wild-Type YPDC and Its Variants
  summary: With pyruvate present, more wild-type enzyme shortened the delay before
    acetoin appeared. Added acetaldehyde eliminated it. The authors describe these
    circular dichroism traces without showing them. They attribute the delay to accumulation
    of acetaldehyde.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: supports
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-wtKm
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: p. 7372, Table 2 notes a and b and pp. 7375–7376, Discussion of wild-type
    rates
  summary: Rapid acetaldehyde production prevented a direct determination of its apparent
    Km for wild-type acetoin formation. The estimate of about 5 mM assumes constant
    acetaldehyde accumulation. The authors caution that the actual value could be
    lower.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: supports
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-e477response
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: pp. 7371–7372, Results and Figure 2A–B, E477Q
  summary: Adding acetaldehyde during pyruvate turnover increased the E477Q acetoin
    rate about 54-fold. The authors report only about a 10% increase for wild type.
    The E477Q acetaldehyde series in Figure 2A retained pyruvate and the pyruvate
    series in Figure 2B retained acetaldehyde.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: supports
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-e477cd
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: p. 7373, Figure 4 and Results on circular dichroism
  summary: Adding pyruvate to E477Q and acetaldehyde produced a negative circular
    dichroism signal assigned to acetoin. The signal persisted after heating. The
    separate acetolactate signal from Asp28 variants changed on heating.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: supports
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-d28a
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: pp. 7372–7373, Results on D28A and Figure 3A–B
  summary: D28A formed acetoin as added acetaldehyde increased at fixed pyruvate.
    With acetaldehyde present, the pyruvate series showed a rising rate followed by
    a decline. The figure distinguishes acetoin, acetolactate and acetaldehyde formation.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: supports
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-inhibition
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: p. 7372, Table 2, pyruvate dependence of D28A acetoin formation and Results
    for Figure 3B
  summary: The D28A acetoin rate increased at low pyruvate and declined at higher
    pyruvate. The fit gives a half-saturation concentration of 0.96 mM and an inhibition
    constant near 12 mM. The residual rate stayed above zero. These values describe
    a kinetic fit to this variant.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: supports
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-d28n
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: p. 7372, Table 1 footnote c and Results on D28N
  summary: D28N also formed acetoin with both substrates. Its acetoin row used a different
    pyruvate concentration from the table heading. The reported substrate inhibition
    did not permit a reliable limiting rate at high pyruvate. D28N was a separate
    preparation from D28A.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: context_only
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-contrast
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: pp. 7373–7374, Studies of Acetolactate Production and Figure 5
  summary: D28A and D28N produced substantial acetolactate as well as acetoin. The
    authors report no detectable acetolactate with E477Q in the pH range tested. Heating
    the Asp28 products could convert acetolactate into racemic acetoin.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: context_only
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-standard
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: p. 7371, circular dichroism methods and p. 7374, Table 3
  summary: The authors calibrated acetoin ellipticity by assuming 50% enantiomeric
    excess for wild type at pH 6.0. The wild-type entry of 50.00% in Table 3 is therefore
    a calibration point. It cannot independently confirm the stereochemical composition
    of a brewery preparation.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: context_only
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-chiral
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: p. 7374, Table 3, acetoin column at pH 6.0 and abstract
  summary: The paper assigns the excess to the R enantiomer. Relative to the assumed
    wild-type value of 50%, the authors estimated 65.76% for E477Q, 63.86% for D28A
    and 53.52% for D28N at pH 6.0. All four values describe mixtures.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: context_only
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-partition
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: pp. 7375 and 7379, Discussion of acetoin formation and post-decarboxylation
    rates
  summary: The authors propose that the enamine formed after carbon dioxide loss can
    react with acetaldehyde to give acetoin. The E477Q rate comparison supports a
    slow step after decarboxylation on the acetaldehyde branch. The comparison does
    not time individual steps in wild type.
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: supports
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-companion
  kind: primary_source
  reference: PMID:11412090 https://pubmed.ncbi.nlm.nih.gov/11412090/
  locator: Abstract, substitutions and exchange at C2
  summary: The companion yeast decarboxylase study lists D28A and E477Q among four
    active-site substitutions. It reports altered kinetic constants without a detectable
    change in C2 hydrogen exchange for those two variants. It does not list D28N among
    the four.
  snapshot_sha256: 7adb589a4e02f96ad8d03e51967916dec29eb59be867faaf963165ef56242765
  support: context_only
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-control-abstract
  kind: primary_source
  reference: PMID:11412091 https://pubmed.ncbi.nlm.nih.gov/11412091/
  locator: Indexed abstract, carboligation products and variant rate comparison.
  summary: The abstract distinguishes acetoin from acetolactate and compares E477Q,
    D28A and D28N. It reports higher acetoin rates for E477Q and D28N than for wild
    type. The omission result comes from the Results section of this same paper.
  snapshot_sha256: fb73e548399f8abb6aa0bd689963a71dfc86bb898be840843f6c138a243deff7
  support: context_only
  accessed_at: '2026-12-28T23:53:14.682038Z'
- evidence_id: acetoin-pool-branch
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: Baykal et al., Figure 1, arrows from the enamine and labels beneath the
    products.
  summary: In the proposed mechanism the ThDP-bound enamine adds to acetaldehyde to
    give acetoin. Addition to a second pyruvate gives acetolactate. Protonation of
    the enamine instead leads toward acetaldehyde release.
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: context_only
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-start
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: Section 2.4, first and last sentences for the yeast variants and initiation
    of acetoin formation.
  summary: The D28A and E477Q yeast enzymes were supplied with 100 mM acetaldehyde,
    MgCl₂ and thiamine diphosphate at pH 6.0. Addition of 20 mM pyruvate started the
    assay. These measurements cannot establish condensation of acetaldehyde alone.
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-dprep
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: Sections 2.4 and 2.8, D28A concentration and preparation.
  summary: The yeast D28A preparation was present at 3.35 mg/mL. The authors refer
    to an earlier purification protocol for this variant. They explicitly describe
    a His₆ tag for E477Q only among the two yeast preparations.
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-eprep
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: Sections 2.4 and 2.8, E477Q concentration and purification.
  summary: The yeast E477Q preparation carried a C-terminal His₆ tag and was purified
    on Talon resin. Its assay concentration was 0.24 mg/mL. The D28A comparison used
    a different protein concentration.
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-ident
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: Section 3.2, opening paragraph and Figure 5, curves a–d.
  summary: The authors confirmed acetoin by GC-MS and proton NMR. The D28A and E477Q
    traces c and d show negative circular dichroism near 278 nm, assigned to an excess
    of R-acetoin. The two positive traces belong to bacterial E1 variants.
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-dgc
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: Section 3.2 and Table 1, YPDC-D28A row, Acetoin column and footnotes a
    and b.
  summary: The authors report 68% acetoin yield for D28A and 88% enantiomeric excess
    in favor of R-acetoin by chiral gas chromatography. Table 1 reports the yield
    in parentheses. The chromatograms in Figure 6 omit D28A.
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-egc
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: Section 3.2, Table 1, YPDC-E477Q Acetoin column, and Figure 6, middle trace.
  summary: The authors report 98% acetoin yield and 94% R enantiomeric excess for
    E477Q. In Figure 6 the yeast preparation gives a larger R peak than S peak. The
    racemic reference and the bacterial E636Q comparison occupy separate traces.
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-split
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: Section 3.2, paragraph after Table 1, D28A proton NMR comparison.
  summary: With both substrates present the authors found a 30 to 70 molar ratio of
    acetolactate to acetoin for D28A. They suggest diversion to acetolactate helps
    explain the lower acetoin yield. The ratio compares the amounts of two different
    products.
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-heat
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: Section 3.3, opening discussion of acetolactate stability and circular
    dichroism.
  summary: The authors report conversion of heated acetolactate to racemic acetoin.
    They estimated acetolactate enantiomeric excess from circular dichroism. Its thermal
    behavior limits interpretation of an acetoin signal without product controls.
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: context_only
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-loss
  kind: primary_source
  reference: PMID:33881948 https://pubmed.ncbi.nlm.nih.gov/33881948/
  locator: Europe PMC MED 33881948, resultList.result[0].abstractText, H14 and H14-02
    comparison.
  summary: In H14-02, lacking PDC1 and PDC5, Zhang et al. report a 40.91% drop in
    total pyruvate decarboxylase activity and a 12.79-fold increase in acetoin concentration
    relative to H14. The abstract reports similar trends in the second haploid background.
  snapshot_sha256: 6fd8794c3709ab97cc06165c26ad6e9de6f43e7c05742860709706e2247b5dd5
  support: context_only
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-diol
  kind: primary_source
  reference: PMID:33881948 https://pubmed.ncbi.nlm.nih.gov/33881948/
  locator: Europe PMC MED 33881948, resultList.result[0].abstractText, final product
    comparisons.
  summary: The H14 parent yielded very little 2,3-butanediol. The double deletion
    strain H14-02 contained 1.420 ± 0.063 g/L of this diol. The abstract does not
    separate acetoin formation from its subsequent conversion or report a Pdc6 product
    assay.
  snapshot_sha256: 6fd8794c3709ab97cc06165c26ad6e9de6f43e7c05742860709706e2247b5dd5
  support: context_only
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-drain
  kind: primary_source
  reference: PMID:19966022 https://pubmed.ncbi.nlm.nih.gov/19966022/
  locator: Europe PMC MED 19966022, resultList.result[0].abstractText, BDH1 and BDH2
    deletions.
  summary: Loss of BDH1 increased acetoin and decreased 2,3-butanediol in two yeast
    strains under two growth conditions. The authors found no significant change in
    either pool after loss of BDH2. Acetoin concentration therefore depends on the
    enzymes that consume it.
  snapshot_sha256: 83c4cc7ea6a913fb596cf9404e8d4a7cb4dfffddcb0402d11bfdf17002ac8340
  support: context_only
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-alternative
  kind: primary_source
  reference: PMID:2180695 https://pubmed.ncbi.nlm.nih.gov/2180695/
  locator: Europe PMC MED 2180695, resultList.result[0].abstractText, initial separation
    and product assignments.
  summary: Two NADPH-dependent enzymes purified from the cytosolic fraction of baker’s
    yeast reduced diacetyl to different acetoin enantiomers. One formed R-acetoin
    and the other S-acetoin. Neither activity was assigned to a PDC gene.
  snapshot_sha256: 2143305ebd0ce55421dc90d102523ef8c15e47e81374e88043a4dc18e5ca4cbc
  support: context_only
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-pool-wine
  kind: primary_source
  reference: PMID:19329666 https://pubmed.ncbi.nlm.nih.gov/19329666/
  locator: Europe PMC MED 19329666, resultList.result[0].abstractText, comparison
    of native and altered Bdh1.
  summary: In a glycerol-overproducing wine strain, Ehsani et al. attributed conversion
    of 85 to 90% of accumulated acetoin to 2,3-butanediol to increased levels of native
    or altered Bdh1. This separate background cannot quantify acetoin consumption
    in H14-02.
  snapshot_sha256: 212516f676ad7acdc5ef33bb09cf8f355e0b32b5e8f968a205e9ed5c7cc93681
  support: context_only
  accessed_at: '2026-12-29T08:02:49.278693Z'
- evidence_id: acetoin-aldehyde-single
  kind: primary_source
  reference: PMID:8828822 https://pubmed.ncbi.nlm.nih.gov/8828822/
  locator: Abstract, first two sentences, purification and subunit comparison
  summary: The haploid S. cerevisiae strain YSH 4.127-1A expressed only PDC1 among
    the three structural genes. Its purified enzyme was a homotetramer of about 240
    kDa. The brewer’s enzyme in this comparison had two sizes of subunit at a similar
    total mass.
  snapshot_sha256: 2f4b7fb68d33f4d40084aedadcbbbd4f6dfcd6b2a06be26888a89b8d10116e0f
  support: supports
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-aldehyde-kinetics
  kind: primary_source
  reference: PMID:8828822 https://pubmed.ncbi.nlm.nih.gov/8828822/
  locator: Abstract, kinetic comparison and substrate response in the haploid preparation
  summary: The haploid preparation gave a sigmoidal rate curve with increasing substrate.
    With pyruvamide the curve became hyperbolic. The authors report similar kinetic
    behavior for the two preparations. The abstract gives no measurement of acetoin
    formation.
  snapshot_sha256: 2f4b7fb68d33f4d40084aedadcbbbd4f6dfcd6b2a06be26888a89b8d10116e0f
  support: supports
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-aldehyde-forms
  kind: primary_source
  reference: PMID:8257682 https://doi.org/10.1021/bi00212a012
  locator: NLM abstract, first and second sentences. Compare the preparation and curves
    in Figure 1.
  summary: Stivers and Washabaugh measured acetoin formation from acetaldehyde labeled
    at C1 with hydrogen, deuterium or tritium. The S. carlsbergensis mixture and the
    separated α₄ fraction differed in kinetic parameters and isotope effects. The
    authors compared each with and without pyruvamide.
  snapshot_sha256: 93b748a37dff257c3aa4851ac1d9f5cd848aa16de09d7ca1d68b0599244e7dad
  support: supports
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-aldehyde-alpha
  kind: primary_source
  reference: PMID:8257682 https://doi.org/10.1021/bi00212a012
  locator: NLM abstract, third and fourth sentences, primary isotope effects in the
    α₄ fraction
  summary: From the dependence of the deuterium isotope effect on acetaldehyde concentration,
    the authors estimated an intrinsic isotope effect of 4.1 for removal of the proton
    from the α carbon of enzyme-bound hydroxyethyl-ThDP. This is a kinetic inference
    about the donor.
  snapshot_sha256: 93b748a37dff257c3aa4851ac1d9f5cd848aa16de09d7ca1d68b0599244e7dad
  support: supports
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-aldehyde-coupling
  kind: primary_source
  reference: PMID:8257682 https://doi.org/10.1021/bi00212a012
  locator: NLM abstract, last sentence, interpretation of carbon isotope discrimination.
    Compare the mixed-substrate method on p. 13475.
  summary: The authors favor coupling proton removal to carbon–carbon bond formation.
    They argue against rate-limiting formation of a discrete enamine before addition.
    The carbon isotope experiment included pyruvate and cannot by itself establish
    the mechanism with acetaldehyde alone.
  snapshot_sha256: 93b748a37dff257c3aa4851ac1d9f5cd848aa16de09d7ca1d68b0599244e7dad
  support: supports
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-aldehyde-label
  kind: primary_source
  reference: PMID:7577997 https://pubmed.ncbi.nlm.nih.gov/7577997/
  locator: Indexed abstract, first two sentences, single turnover with pyruvamide
  summary: With pyruvate and S. carlsbergensis decarboxylase, acetaldehyde and solvent
    reached 43 ± 4% and 54 ± 2% of the initial specific radioactivity of ThDP labeled
    with tritium at C2. These measurements concern acetaldehyde production.
  snapshot_sha256: d2e1672c714f901dae046c8b673d34ff9ef246619198278f015f3cf2c455a84c
  support: context_only
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-aldehyde-cleavage
  kind: primary_source
  reference: PMID:7577997 https://pubmed.ncbi.nlm.nih.gov/7577997/
  locator: Indexed abstract, sentences 3–4, fate of the ThDP C2 hydron
  summary: The authors report at most 3% return of the abstracted hydron to C2. They
    propose transfer to the α carbon of bound hydroxyethyl-ThDP followed by cleavage
    to acetaldehyde and bound ThDP. This experiment followed cleavage in the direction
    of aldehyde release.
  snapshot_sha256: d2e1672c714f901dae046c8b673d34ff9ef246619198278f015f3cf2c455a84c
  support: context_only
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-aldehyde-solvent
  kind: primary_source
  reference: PMID:7577998 https://pubmed.ncbi.nlm.nih.gov/7577998/
  locator: Abstract, single-turnover cofactor reprotonation and the one- to ten-turnover
    product comparison
  summary: The solvent tritium discrimination ratio for reprotonation of ThDP at C2
    was 1.0 in a single turnover. For acetaldehyde the ratio rose from 0.39 in one
    turnover to 0.86 in ten. The authors infer distinct protonation events for the
    cofactor and the adduct in the brewery preparation.
  snapshot_sha256: ef3b313dfe1e779d89eba412b8eb1a10f896ea308a81abfe06620248a314e74b
  support: context_only
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-aldehyde-sum
  kind: authority
  reference: CHEBI:58939 https://www.ebi.ac.uk/chebi/CHEBI%3A58939
  locator: ChEBI 255, CHEBI:58939 and CHEBI:58937, formulas and charges. Compare the
    formula of CHEBI:15343.
  summary: Hydroxyethyl-ThDP has formula C14H20N4O8P2S and charge −2. Addition of
    one neutral acetaldehyde to the ThDP dianion gives this composition. The formula
    cannot specify the proton transfers or the configuration of the adduct.
  snapshot_sha256: 268a6d196e4b038d75f87885c9fc0aa91a749604a1181c6a2b064847e09b3318
  support: supports
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-aldehyde-boundary
  kind: database
  reference: RHEA:54364 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, 54365 equation and RXN3O-470 cross-reference, 54364_L contains2
    and 54364_R contains1
  summary: Rhea 54365 links to RXN3O-470. Two molecules of acetaldehyde (CHEBI:15343)
    give one acetoin (CHEBI:15688). The equation leaves both the enzyme and the configuration
    of acetoin unspecified.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-aldehyde-abstract
  kind: primary_source
  reference: PMID:8257682 https://pubmed.ncbi.nlm.nih.gov/8257682/
  locator: NLM AbstractText, primary hydrogen isotope effects and final carbon isotope
    interpretation. Compare the printed method on p. 13475.
  summary: The NLM abstract linked by the original reading gives the estimate of 4.1
    for the intrinsic deuterium isotope effect. The estimate applies to removal of
    a proton from the adduct. The 1.10 ± 0.02 carbon discrimination comes from a distinct
    mixed-substrate assay. Neither number is a fraction of product derived from one
    substrate.
  snapshot_sha256: 2dc6c53012a0b85d8dac03c38eefa4ff4427f6b7b4c85c06ba91a1f3a80f41dc
  support: supports
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-aldehyde-thesis
  kind: primary_source
  reference: WRAP 110304 https://wrap.warwick.ac.uk/id/eprint/110304/
  locator: Bornemann, Warwick thesis (1992), pp. 91–93, Figures 2.61 and 2.62 and
    Table 2.8, YPDC column and footnotes b and c.
  summary: With acetaldehyde alone, proton NMR did not detect acetoin from commercial
    yeast enzyme. Gas chromatography gave a relative initial rate of 0.001% against
    the pyruvate decarboxylation reference of 100%. The mixed substrates gave 0.05%
    in the same column. These normalized rates cannot set a detection limit for the
    recombinant assay.
  snapshot_sha256: a11dd662302ea4d5e829b9707883de409306e400107ad98081181f8d28d0b5dd
  support: context_only
  accessed_at: '2026-12-29T15:28:10.617863Z'
- evidence_id: acetoin-bdh1-gene
  kind: database
  reference: UniProtKB:P39714 https://rest.uniprot.org/uniprotkb/P39714.json
  locator: Entry 195, genes[0], organism and uniProtKBCrossReferences[20].
  summary: The reviewed S288C BDH1 product maps to YAL060W and SGD S000000056. The
    reference sequence does not identify the allele in each assay strain.
  snapshot_sha256: 08cb20416587c37d81ffc1a2709c50fb680478dfc5c188017abdf106d56f8095
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-master
  kind: database
  reference: UniProtKB:P39714 https://rest.uniprot.org/uniprotkb/P39714.json
  locator: Entry 195, catalytic activity, RHEA:24340 and evidence PMID 10938079.
  summary: The entry links Bdh1 to the R,R-diol and R-acetoin pair. Its equation places
    the diol on the left. The graph follows the reduction measured with NADH in the
    cited study.
  snapshot_sha256: 08cb20416587c37d81ffc1a2709c50fb680478dfc5c188017abdf106d56f8095
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-enzyme
  kind: primary_source
  reference: PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/
  locator: Europe PMC MED 10938079, abstract, YAL060W expression and product analysis.
  summary: The authors purified the dimer after expressing YAL060W from an inducible
    multicopy plasmid. They resolved products by gas chromatography.
  snapshot_sha256: a94481ec252a0288b0207d4f3734ff5e5661552628eb73d88e489fffb7046303
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-pair
  kind: primary_source
  reference: PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/
  locator: Europe PMC MED 10938079, abstract, reduction of racemic acetoin.
  summary: With NADH, purified YAL060W product reduced R-acetoin to (2R,3R)-2,3-butanediol
    and S-acetoin to meso-2,3-butanediol. The reported kinetic constants apply to
    the mixture.
  snapshot_sha256: a94481ec252a0288b0207d4f3734ff5e5661552628eb73d88e489fffb7046303
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-reverse
  kind: primary_source
  reference: PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/
  locator: Europe PMC MED 10938079, abstract, oxidation of the two diols.
  summary: In reverse assays, the R,R and meso diols gave R- and S-acetoin, respectively,
    with NAD⁺. NADP did not substitute. The enzyme did not oxidize the resulting acetoins
    further to diacetyl in that assay.
  snapshot_sha256: a94481ec252a0288b0207d4f3734ff5e5661552628eb73d88e489fffb7046303
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-prep
  kind: primary_source
  reference: PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render
  locator: p. 1708, purification of Bdh1p and the two tagged preparations.
  summary: The authors purified untagged Bdh1p from WV36-405 lacking ARA1 and carrying
    pYES2-BDH1. They prepared the His-tagged protein and the Fdh1 fusion separately.
  snapshot_sha256: e968d320a0bfcaaefc686ec4feb8c9d0375871038f0b8f0fd5571e37a4e6d559
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-rates
  kind: primary_source
  reference: PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render
  locator: p. 1708, Table 2, R- and S-acetoin and diacetyl rows.
  summary: For yeast Bdh1p, the reported Michaelis constants were 3 ± 0.6 mM for the
    acetoin mixture and 60 ± 2 mM for diacetyl. Turnover numbers were 1,625 ± 83 and
    1,735 ± 165 per second, respectively. The table does not resolve the two acetoin
    rates.
  snapshot_sha256: e968d320a0bfcaaefc686ec4feb8c9d0375871038f0b8f0fd5571e37a4e6d559
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-product
  kind: primary_source
  reference: PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render
  locator: pp. 1709–1710, Results and Fig. 1A, diacetyl with purified Bdh1p.
  summary: With NADH and a formate dehydrogenase regeneration system, purified Bdh1p
    converted diacetyl to (2R,3R)-2,3-butanediol in 95% yield. The authors also detected
    a small amount of R-acetoin.
  snapshot_sha256: e968d320a0bfcaaefc686ec4feb8c9d0375871038f0b8f0fd5571e37a4e6d559
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-spike
  kind: primary_source
  reference: PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render
  locator: p. 1711, Fig. 2A and B and legend.
  summary: After the authors added the meso and S,S diols, their peaks separated from
    the R,R product of the purified enzyme reaction. This control distinguishes the
    diol stereoisomers.
  snapshot_sha256: e968d320a0bfcaaefc686ec4feb8c9d0375871038f0b8f0fd5571e37a4e6d559
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-filtrate
  kind: primary_source
  reference: PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render
  locator: p. 1710, Results, yeast alcohol dehydrogenase products and filtrate experiment.
  summary: The authors report that yeast alcohol dehydrogenase formed S-acetoin from
    diacetyl and that treating the filtrate with Bdh1p gave meso-2,3-butanediol. The
    main text describes the result. The supplementary traces were not checked separately.
  snapshot_sha256: e968d320a0bfcaaefc686ec4feb8c9d0375871038f0b8f0fd5571e37a4e6d559
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-profile
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: p. 674, Fig. 3A–D and legend, culture supernatants at 71 hours.
  summary: In the FY834 series, supernatants from cells lacking BDH1 showed two prominent
    acetoin peaks, with R larger than S. The strong R,R-diol peak in wild type persisted
    after loss of BDH2 alone but was absent from the corresponding position in both
    BDH1 deletion traces.
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-residual
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: p. 674, Results below Fig. 3, separate 70-hour comparison of FY derivatives.
  summary: With BDH1 deleted, additional loss of ARA1 lowered meso-diol from 0.18
    ± 0.03 to 0.120 ± 0.006 g/L. R,R-diol was barely detectable in both strains. Neither
    acetoin enantiomer differed significantly between them.
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-ratio
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: pp. 678–679, Discussion, acetoin ratios and reference 4.
  summary: The authors compare an R to S acetoin ratio of 3.1 in BDH1 deletion strains
    with 3.3 attributed to the brewery decarboxylase study of Chen and Jordan. Similar
    ratios cannot identify a specific PDC gene product.
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: context_only
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-stereo
  kind: database
  reference: CHEBI:15686 https://www.ebi.ac.uk/chebi/CHEBI%3A15686
  locator: ChEBI 255, CHEBI:15686 and CHEBI:15687, subclass relations, labels and
    InChIKeys.
  summary: R- and S-acetoin are distinct stereoisomers under the common acetoin term
    CHEBI:15688. An assignment to the parent term leaves the configuration unspecified.
  snapshot_sha256: 0ffdcf6d31ac8d0ab319af304bb36227f31b9910255ac1426a6978bf0d46f346
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-diols
  kind: database
  reference: CHEBI:15686 https://www.ebi.ac.uk/chebi/CHEBI%3A15686
  locator: ChEBI 255, CHEBI:16982 and CHEBI:75460, labels, synonyms and InChIKeys.
  summary: The two diols have the same formula and distinct stereochemical identifiers.
    CHEBI:75460 is the meso form, also named (2R,3S)-butane-2,3-diol. CHEBI:16982
    is the R,R form.
  snapshot_sha256: 0ffdcf6d31ac8d0ab319af304bb36227f31b9910255ac1426a6978bf0d46f346
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-formation
  kind: database
  reference: GO:0045151 https://amigo.geneontology.org/amigo/term/GO:0045151
  locator: GO:0045151, label and definition.
  summary: The process includes chemical reactions that form acetoin. It does not
    specify the source of the four carbons.
  snapshot_sha256: 91f94b78961154f9dffae5c7e074a6a16873401f94e7ecb1ab12b4cbddee0f14
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-disubstrates
  kind: database
  reference: RHEA:22902 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, RHEA:22902, equation and substrates for master 22900.
  summary: The directional reaction uses butane-2,3-dione (CHEBI:16583), NADH(2-)
    (CHEBI:57945), hydron (CHEBI:15378). Each participant has coefficient one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-diproducts
  kind: database
  reference: RHEA:22902 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, RHEA:22902, equation and products for master 22900.
  summary: The directional reaction releases (R)-acetoin (CHEBI:15686), NAD(1-) (CHEBI:57540).
    Each participant has coefficient one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-rrsubstrates
  kind: database
  reference: RHEA:24342 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, RHEA:24342, equation and substrates for master 24340.
  summary: The directional reaction uses (R)-acetoin (CHEBI:15686), NADH(2-) (CHEBI:57945),
    hydron (CHEBI:15378). Each participant has coefficient one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-rrproducts
  kind: database
  reference: RHEA:24342 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, RHEA:24342, equation and products for master 24340.
  summary: The directional reaction releases (R,R)-butane-2,3-diol (CHEBI:16982),
    NAD(1-) (CHEBI:57540). Each participant has coefficient one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-mesosubstrates
  kind: database
  reference: RHEA:75421 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, RHEA:75421, equation and substrates for master 75419.
  summary: The directional reaction uses (S)-acetoin (CHEBI:15687), NADH(2-) (CHEBI:57945),
    hydron (CHEBI:15378). Each participant has coefficient one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-bdh1-mesoproducts
  kind: database
  reference: RHEA:75421 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, RHEA:75421, equation and products for master 75419.
  summary: The directional reaction releases meso-butane-2,3-diol (CHEBI:75460), NAD(1-)
    (CHEBI:57540). Each participant has coefficient one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T12:25:49.080968Z'
- evidence_id: acetoin-tracer-lot
  kind: primary_source
  reference: PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3
  locator: Methods, pp. 727–728, yeast preparation and isolation of acetoin.
  summary: Juni fractionated an extract of dried brewery yeast D-422 with ethanol.
    After isolation, the acetoin tested negative for residual acetaldehyde and pyruvate.
    The study gives no PDC gene assignment.
  snapshot_sha256: a81dff9b1cf7527d1100d20910b5f66981b1bde5e031bb9b9fc107fd44329932
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-control
  kind: primary_source
  reference: PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3
  locator: Results, p. 728, tests for acetolactate in the yeast preparation.
  summary: Added α-acetolactate released carbon dioxide at the spontaneous rate. A
    β-keto acid test did not detect acetolactate after acetoin had accumulated from
    pyruvate and acetaldehyde. The tests cannot exclude a transient or low-abundance
    intermediate.
  snapshot_sha256: a81dff9b1cf7527d1100d20910b5f66981b1bde5e031bb9b9fc107fd44329932
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-fragments
  kind: primary_source
  reference: PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3
  locator: Table I and discussion of periodate cleavage, pp. 730–731.
  summary: With [2-¹⁴C]acetaldehyde and unlabeled pyruvate, periodate cleavage of
    acetoin yielded acetaldehyde from the alcohol carbon and its methyl group and
    acetic acid from the carbonyl carbon and its methyl group. The respective specific
    activities were 15,300 and 1,820 on the same scale.
  snapshot_sha256: a81dff9b1cf7527d1100d20910b5f66981b1bde5e031bb9b9fc107fd44329932
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-inference
  kind: primary_source
  reference: PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3
  locator: Equations 1 and 2 and discussion following Table II, pp. 729–731.
  summary: Juni interprets the stronger labeling of the alcohol side of acetoin as
    evidence for loss of carbon dioxide from pyruvate before condensation. The proposed
    alternative through acetolactate predicts stronger labeling on the carbonyl side.
  snapshot_sha256: a81dff9b1cf7527d1100d20910b5f66981b1bde5e031bb9b9fc107fd44329932
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-workup
  kind: primary_source
  reference: PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3
  locator: Results, p. 731, optical rotation control immediately before Table II.
  summary: Both fragments retained some label. Repeating an earlier alkaline isolation
    procedure with bacterial acetoin changed its specific rotation from −81° to −41°.
    This is a workup control. It does not quantify carbon redistribution in the yeast
    sample.
  snapshot_sha256: a81dff9b1cf7527d1100d20910b5f66981b1bde5e031bb9b9fc107fd44329932
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-yield
  kind: primary_source
  reference: PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3
  locator: Table III and accompanying text, pp. 732–733, paired 20 minute rows.
  summary: At 20 minutes the reported acetoin yield relative to pyruvate use was 10.3%
    with added acetaldehyde and 4.6% without it. Carbon dioxide evolution provided
    the estimate of pyruvate use and declined with added acetaldehyde. Both conditions
    contained pyruvate.
  snapshot_sha256: a81dff9b1cf7527d1100d20910b5f66981b1bde5e031bb9b9fc107fd44329932
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-series
  kind: primary_source
  reference: PMID:14946183 https://doi.org/10.1016/S0021-9258(18)55782-3
  locator: Acetoin Formation and Carboxylase Activity, pp. 732–733.
  summary: Five yeast extracts gave similar ratios of acetoin to estimated pyruvate
    consumption. Limited fractionation failed to separate acetoin formation from decarboxylase
    activity. This does not identify the active protein.
  snapshot_sha256: a81dff9b1cf7527d1100d20910b5f66981b1bde5e031bb9b9fc107fd44329932
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-bound
  kind: primary_source
  reference: DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233
  locator: Introduction, p. 79, equations 1–3.
  summary: The authors propose that enzyme-bound thiamine diphosphate accepts pyruvate
    and that decarboxylation yields bound hydroxyethyl-ThDP. Their second reaction
    releases acetaldehyde and regenerates the cofactor. These equations describe a
    model.
  snapshot_sha256: 9dcfd4e549cd634cfc1d00330f83a8600243bb3b5be88e3a8bad73556c6e244d
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-attack
  kind: primary_source
  reference: DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233
  locator: Introduction, p. 79, equation 4 and definition of AMC.
  summary: The authors propose a competing reaction of bound hydroxyethyl-ThDP with
    free acetaldehyde. Their equation returns thiamine diphosphate and forms acetylmethylcarbinol,
    their name for acetoin. It does not resolve the proton transfers.
  snapshot_sha256: 9dcfd4e549cd634cfc1d00330f83a8600243bb3b5be88e3a8bad73556c6e244d
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-purity
  kind: primary_source
  reference: DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233
  locator: Experimental procedure, p. 80, strain and Table I.
  summary: The parent strain was S. cerevisiae LK2G12. During partial purification,
    specific activity rose from 95.3 to 1,620 on the initial carbon dioxide assay
    scale. The 45.3% recovery in the last fraction refers to decarboxylation. The
    preparation was not assigned to an isozyme.
  snapshot_sha256: 9dcfd4e549cd634cfc1d00330f83a8600243bb3b5be88e3a8bad73556c6e244d
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-release
  kind: primary_source
  reference: DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233
  locator: Determination of Acetaldehyde, p. 81 and Figure 1.
  summary: In the pyruvate assay the authors trapped released acetaldehyde with semicarbazide
    and measured absorbance at 222.5 nm. An enzyme-free control corrected for acetaldehyde
    liberated on acidification.
  snapshot_sha256: 9dcfd4e549cd634cfc1d00330f83a8600243bb3b5be88e3a8bad73556c6e244d
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-assay
  kind: primary_source
  reference: DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233
  locator: Determination of AMC, p. 81 and Figure 1.
  summary: The acetoin assay supplied both pyruvate and acetaldehyde with thiamine
    diphosphate and magnesium. An enzyme-free blank corrected the Westerfeld signal.
    The two time courses used different amounts of fraction 2 and were normalized
    to a common volume.
  snapshot_sha256: 9dcfd4e549cd634cfc1d00330f83a8600243bb3b5be88e3a8bad73556c6e244d
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-ratio
  kind: primary_source
  reference: DOI:10.1016/0003-9861(68)90204-X https://hdl.handle.net/2027.42/33233
  locator: Calculation of activity ratio, p. 82.
  summary: The activity ratio divides the maximum rate of acetaldehyde formation by
    the maximum rate of acetoin synthesis measured in separate assays. It is not a
    partition of a single pyruvate flux.
  snapshot_sha256: 9dcfd4e549cd634cfc1d00330f83a8600243bb3b5be88e3a8bad73556c6e244d
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-aging
  kind: primary_source
  reference: PMID:5681431 https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/508e332a-a2c7-4fa0-8bf8-52a465f35ea1/content
  locator: Results, p. 91, comparison of stored samples in the discussion of Figure
    3.
  summary: Repeated freezing and thawing of a wild-type preparation over about three
    months accompanied a drop in the activity ratio from 56 to 10.4. The comparison
    used aliquots of the same batch.
  snapshot_sha256: 94ee803a8f2e29fcef33fd3d282ea1c7cd3e98cf557b747276a2c1352bc933fa
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-protease
  kind: primary_source
  reference: PMID:5681431 https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/508e332a-a2c7-4fa0-8bf8-52a465f35ea1/content
  locator: Results, p. 93 and Figure 6 on p. 94.
  summary: After one hour with a yeast protease preparation, the authors report about
    90% lower acetaldehyde formation and 60% higher acetoin formation by partially
    purified wild-type decarboxylase. The zero-time sample lacked added protease.
    The graph uses separate vertical scales.
  snapshot_sha256: 94ee803a8f2e29fcef33fd3d282ea1c7cd3e98cf557b747276a2c1352bc933fa
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-proxy
  kind: primary_source
  reference: PMID:5681431 https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/508e332a-a2c7-4fa0-8bf8-52a465f35ea1/content
  locator: Results, p. 94, text beside Figures 5 and 6.
  summary: The authors used acetoin formation as an indicator of the ability to form
    the bound intermediate. They inferred selective impairment of its cleavage. They
    did not directly measure the intermediate in the protease experiment.
  snapshot_sha256: 94ee803a8f2e29fcef33fd3d282ea1c7cd3e98cf557b747276a2c1352bc933fa
  support: supports
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-recovery
  kind: primary_source
  reference: PMID:14946183 https://www.researchgate.net/publication/8704827_Mechanisms_of_formation_of_acetoin_by_yeasts_and_mammalian_tissue
  locator: Tables I and II, pp. 730–731, origins and recoveries of the fragments.
  summary: The yeast experiment reports 0.449 and 0.624 recovered from 0.533 cleaved.
    Their specific activities give a ratio of 15,300 to 1,820, about 8.4. Unequal
    recovery precludes treating this ratio as total recovered label. Table II used
    labeled pyruvate in pig heart.
  snapshot_sha256: a81dff9b1cf7527d1100d20910b5f66981b1bde5e031bb9b9fc107fd44329932
  support: context_only
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-rounding
  kind: primary_source
  reference: PMID:14946183 https://www.researchgate.net/publication/8704827_Mechanisms_of_formation_of_acetoin_by_yeasts_and_mammalian_tissue
  locator: Table III, p. 732, 40 minute mixed-substrate row.
  summary: The displayed amounts give 100 × 1.57 / 17.0 = 9.235%, or 9.2% at one decimal
    place. The table reports 9.3%. Rounding of the underlying amounts could account
    for the difference. The paired comparison uses the two 20 minute rows.
  snapshot_sha256: a81dff9b1cf7527d1100d20910b5f66981b1bde5e031bb9b9fc107fd44329932
  support: context_only
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-volumes
  kind: primary_source
  reference: DOI:10.1016/0003-9861(68)90204-X https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/ebf616ac-de50-4ace-95d1-8d6a635e1d0b/content
  locator: Table I on p. 80 and Figure 1 on p. 81, activity and volume scales.
  summary: The roughly 17-fold enrichment and 45.3% recovery refer to the carbon dioxide
    assay. The separate time courses used 0.0033 and 0.075 mL of fraction 2 and were
    scaled to 0.05 mL. The activity ratio does not measure a partition of product
    in one incubation.
  snapshot_sha256: 9dcfd4e549cd634cfc1d00330f83a8600243bb3b5be88e3a8bad73556c6e244d
  support: context_only
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-axes
  kind: primary_source
  reference: PMID:5681431 https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/508e332a-a2c7-4fa0-8bf8-52a465f35ea1/content
  locator: Figure 6 and legend, p. 94, scales and control.
  summary: The acetoin curve levels off at about 45 minutes while the acetaldehyde
    signal continues to decrease. The curves have different vertical scales. The panel
    shows a zero-time sample without protease and lacks a matched untreated 60 minute
    time course.
  snapshot_sha256: 94ee803a8f2e29fcef33fd3d282ea1c7cd3e98cf557b747276a2c1352bc933fa
  support: context_only
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: acetoin-tracer-index
  kind: database
  reference: PMID:20266494 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A20266494+AND+SRC%3AMED&resultType=core&format=json
  locator: Europe PMC, MED 20266494, Gross and Werkman, Archives of Biochemistry 15
    (1947), pp. 125–131.
  summary: The index identifies the earlier yeast juice isotope study. Its bibliographic
    record cannot supply the quantitative experiment or independently confirm the
    explanation for a difference in label distribution.
  snapshot_sha256: 876e51956ab28a1680560538bbdfccde63e75df1bd250f51d160d8747c9e42db
  support: context_only
  accessed_at: '2026-12-30T16:15:19.025873Z'
- evidence_id: ara1-gene
  kind: authority
  reference: UniProtKB:P38115 https://rest.uniprot.org/uniprotkb/P38115.json
  locator: 'UniProtKB P38115, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21
    and #/sequence/length.'
  summary: The 344-residue S288C reference for ARA1 has locus YBR149W and SGD accession
    S000000353. This mapping identifies the protein. It does not equate the sequence
    of every experimental construct with S288C.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: 2a1b9d3a4a95bd1652886cea9f3bd5a4d28ff4326a049d04ce7a2d19ad120ad3
  support: supports
- evidence_id: ara1-prep
  kind: primary_source
  reference: PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf
  locator: Sections 2.5 and 3.3, pp. 1638–1640, and Figure 4A.
  summary: The authors cloned ARA1 from S. cerevisiae cDNA, checked the insert by
    sequencing and expressed a His-tagged protein from pET15b(+) in E. coli ER2566.
    The nickel affinity preparation gave a single band near 40 kDa. The growth experiment
    used BY4742 derivatives.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: d26a27689d926d0796b04ba7947b58e74ee372b60e0565f27187df1aac37421f
  support: supports
- evidence_id: ara1-gc
  kind: primary_source
  reference: PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf
  locator: Section 2.8 and Figure 6A–C, p. 1642, standards and comparison with and
    without NADPH.
  summary: The diacetyl peak persisted without NADPH. With NADPH the dominant product
    peak matched the acetoin standard. The authors analyzed the products by gas chromatography
    and did not distinguish R-acetoin from S-acetoin in this comparison.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: d26a27689d926d0796b04ba7947b58e74ee372b60e0565f27187df1aac37421f
  support: supports
- evidence_id: ara1-cofactor
  kind: primary_source
  reference: PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf
  locator: Sections 2.7 and 3.4 and Figure 5A, forward pH profile.
  summary: With diacetyl and NADPH, the highest plotted rate occurs near pH 5. The
    authors report no significant activity with NADH over the tested range. This comparison
    concerns the recombinant Ara1 preparation.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: d26a27689d926d0796b04ba7947b58e74ee372b60e0565f27187df1aac37421f
  support: supports
- evidence_id: ara1-reverse
  kind: primary_source
  reference: PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf
  locator: Section 3.4 and Figure 5B, acetoin with NADP(+).
  summary: Oxidation of acetoin with NADP(+) was below detection at pH values under
    8 and increased in the alkaline range. The reverse assay does not establish a
    net direction in living yeast.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: d26a27689d926d0796b04ba7947b58e74ee372b60e0565f27187df1aac37421f
  support: supports
- evidence_id: ara1-kinetics
  kind: primary_source
  reference: PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf
  locator: Section 3.5, pp. 1641–1642, and Table 1, diacetyl row.
  summary: The Results give a diacetyl Michaelis constant of 5.0 mM. Table 1 gives
    7.7 mM. Both report a turnover number of 6.9 per second. The two values for the
    Michaelis constant remain unreconciled.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: d26a27689d926d0796b04ba7947b58e74ee372b60e0565f27187df1aac37421f
  support: context_only
- evidence_id: ara1-uncertain
  kind: primary_source
  reference: PMID:17030441 https://www.mcgill.ca/files/parasitology/Jardim7.pdf
  locator: Section 3.4, p. 1641, and Figure 6D and its caption, p. 1642.
  summary: After incubation with acetoin and NADPH, the caption assigns a small amount
    of butanediol. The Results describe the peak near 13 minutes as poorly resolved
    and its identity as uncertain. This trace cannot assign a diol stereoisomer.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: d26a27689d926d0796b04ba7947b58e74ee372b60e0565f27187df1aac37421f
  support: context_only
- evidence_id: ara1-purified
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: González et al., p. 671, Ara1p purification, and p. 674, product analysis.
  summary: The researchers isolated His-tagged Ara1 from WV36-405 lacking BDH1 and
    carrying pYES2-ARA1-6His. The substrate was a mixture of R- and S-acetoin. They
    separated products by chiral gas chromatography coupled to mass spectrometry.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: ara1-control
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Figure 5A–B, p. 676, acetoin reduction and control chromatograms.
  summary: With NADPH regeneration, the 24-hour reaction containing tagged Ara1 gave
    peaks for (2S,3S)-2,3-butanediol and meso-2,3-butanediol. The control lacked Ara1
    and showed neither diol peak. Both traces still show both acetoin enantiomers.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: ara1-fy
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Results, p. 674, 70-hour comparison of FY834 derivatives.
  summary: The authors compared triplicate cultures lacking BDH1 with cultures lacking
    both BDH1 and ARA1 under respirofermentative conditions. They reported no significant
    difference between these strains for either acetoin enantiomer. The R,R-diol was
    barely detectable in both.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: ara1-meso
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Results, p. 674, 70-hour comparison and t test for the meso isomer.
  summary: In the FY strain lacking BDH1, the meso-diol concentration was 0.18 ± 0.03
    g/L. With ARA1 also deleted it was 0.120 ± 0.006 g/L. The authors report P = 0.027
    for the difference.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: ara1-ss
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Results, p. 674, 70-hour comparison and t test for the S,S isomer.
  summary: In the FY strain lacking BDH1, the S,S-diol concentration was 0.053 ± 0.005
    g/L. With ARA1 also deleted it was 0.038 ± 0.001 g/L. The authors report P = 0.036
    for the difference.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: ara1-other
  kind: primary_source
  reference: PMID:33845171 https://pubmed.ncbi.nlm.nih.gov/33845171/
  locator: Europe PMC MED 33845171, abstract, reductase comparison in vitro and in
    engineered yeast.
  summary: Bae and colleagues report that Ara1, Ypr1 and Ymr226c each reduced R-acetoin
    to meso-2,3-butanediol in vitro. Only Ara1 and Ypr1 contributed to that product
    in their engineered yeast. The abstract does not specify the cofactor for each
    isolated enzyme.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: cbb3765323f6cafac3a0abcb27ca207223b9e425128584b9f45a522706076bb0
  support: supports
- evidence_id: ara1-inp
  kind: database
  reference: RHEA:35609 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, RHEA:35609, equation and substrates, master 35607, compounds
    5157, 3438 and 3249.
  summary: The directed reduction consumes one butane-2,3-dione (CHEBI:16583), one
    NADPH(4-) (CHEBI:57783) and one hydron (CHEBI:15378). The database equation specifies
    the species independently of the catalyst.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ara1-out
  kind: database
  reference: RHEA:35609 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, RHEA:35609, equation and products, master 35607, compounds
    1221 and 5188.
  summary: One acetoin (CHEBI:15688) and one NADP(3-) (CHEBI:58349) appear on the
    product side. The acetoin identifier does not specify a configuration.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ara1-diols
  kind: authority
  reference: CHEBI:16812 https://www.ebi.ac.uk/chebi/CHEBI%3A16812
  locator: ChEBI 255, preferred labels, formulas and InChIKeys of CHEBI:16812, CHEBI:75460
    and CHEBI:16982.
  summary: The S,S, meso and R,R forms of butane-2,3-diol share the formula C4H10O2
    and have distinct InChIKeys. The S,S and meso peaks therefore refer to different
    compounds even though their formulas match.
  accessed_at: '2026-12-31T01:42:39.637942Z'
  snapshot_sha256: 3532603c29636c8e481f85308e3f8e0af8c3ee8017b0fa56919e9a7998326d99
  support: supports
- evidence_id: acetolactate-setup
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: PMC1702321, sections 2.3 and 2.8, P8 and P13.
  summary: The authors used purified yeast D28A at 3.35 mg/mL with magnesium and thiamine
    diphosphate at pH 6. They started the acetolactate assay with 20 mM pyruvate.
    They specify a His₆ tag for E477Q and cite the earlier purification method for
    D28A.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
- evidence_id: acetolactate-time
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: PMC1702321, Figure 4 and section 3.1, P21.
  summary: The D28A spectra develop a positive band near 300 nm over scans about four
    minutes apart. The authors assign it to acetolactate from two pyruvates. They
    report very slow formation at 4 mM pyruvate and no detectable acetolactate in
    their separate assay with 4 mM each of pyruvate and benzaldehyde.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
- evidence_id: acetolactate-sign
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: PMC1702321, Figure 7, trace c versus a and b, and section 3.3, P28–P29.
  summary: Trace c for yeast D28A has a positive band near 300 nm. The authors assign
    this sign to S-acetolactate using an earlier calibration. The two negative bands
    at that wavelength belong to bacterial E1 variants.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
- evidence_id: acetolactate-amount
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: PMC1702321, Table 1, YPDC-D28A row, acetolactate column and footnotes a
    and c. Section 3.3, P28–P30.
  summary: With pyruvate as sole substrate, acetolactate was the major D28A product.
    The authors report 92% yield and 40% enantiomeric excess in favor of S. They estimated
    the excess from circular dichroism after removing protein. Heating converts acetolactate
    to racemic acetoin.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
- evidence_id: acetolactate-other
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: PMC1702321, Table 1, YPDC-E477Q row and section 3.3, P29.
  summary: E477Q formed acetoin in the mixed assay. The authors report no acetolactate
    for E477Q. This comparison concerns two substituted yeast enzymes.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
- evidence_id: acetolactate-branch
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: PMC1702321, Figure 1, branches from the enamine, and section 3.3, P28.
  summary: The proposed mechanism releases carbon dioxide from the first pyruvate.
    Addition of the resulting enzyme-bound intermediate to another pyruvate gives
    acetolactate. Reaction with acetaldehyde instead gives acetoin.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
- evidence_id: acetolactate-comparison
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: PMC1702321, sections 2.3–2.4 and 3.2, P8–P9 and P24–P26. Table 1, YPDC-D28A
    row and footnotes a–c.
  summary: The acetoin assay included 100 mM acetaldehyde with 20 mM pyruvate. The
    authors report 68% acetoin yield and a 30 to 70 molar ratio of acetolactate to
    acetoin by proton NMR. The yield calculation referring to starting pyruvate appears
    in the discussion of bacterial E1. The acetolactate assay used pyruvate alone.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
- evidence_id: acetolactate-axis
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/
  locator: PMC1702321, sections 2.9 and 3.2–3.3, P14, P22 and P30. Table 1, footnotes
    b and c.
  summary: The authors used different optical path lengths for acetoin and acetolactate.
    The bands peak near 278 and 300 nm, respectively. They determined acetoin enantiomeric
    excess by chiral gas chromatography and acetolactate excess by circular dichroism.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 5ce89157b0b6957d5b33f6dc7ad463d33d9106957a1a9f629673115a2ea92fbb
  support: supports
- evidence_id: acetolactate-stoich
  kind: database
  reference: RHEA:25250 https://www.rhea-db.org/rhea/25250
  locator: Rhea 142, 25250 equation, status, substrates 25249_L and products 25249_R.
  summary: The approved forward equation uses two pyruvates and one hydron to form
    one (2S)-2-acetolactate and one carbon dioxide. It specifies the S product without
    identifying a particular enzyme.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: acetolactate-acetoin
  kind: database
  reference: RHEA:54368 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, 54368 equation and both sides 54368_L and 54368_R, contains1
    entries.
  summary: In the direction that forms acetoin, the balanced reaction consumes one
    pyruvate, one acetaldehyde and one hydron per acetoin and carbon dioxide.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: acetolactate-stereo
  kind: authority
  reference: CHEBI:58476 https://www.ebi.ac.uk/chebi/CHEBI%3A58476
  locator: ChEBI 255, CHEBI:58476, label, definition, formula, charge and InChI tetrahedral
    layer.
  summary: The anion of (2S)-2-hydroxy-2-methyl-3-oxobutanoic acid has formula C5H7O4
    and charge −1. The entry specifies the S configuration at C2.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 17ec802806558593ef9560a91f417f4baf63b4a982627fdb105f8f34d53b9d6a
  support: supports
- evidence_id: acetolactate-pyr
  kind: database
  reference: RHEA:25250 https://www.rhea-db.org/rhea/25250
  locator: Rhea 142, 25250 → 25249_L → contains2 → Participant_25249_compound_3719
    → Compound_3719 → CHEBI:15361.
  summary: The substrate side uses pyruvate with coefficient two.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: acetolactate-proton
  kind: database
  reference: RHEA:25250 https://www.rhea-db.org/rhea/25250
  locator: Rhea 142, 25250 → 25249_L → contains1 → Participant_25249_compound_3249
    → Compound_3249 → CHEBI:15378.
  summary: One hydron enters the forward reaction.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: acetolactate-product
  kind: database
  reference: RHEA:25250 https://www.rhea-db.org/rhea/25250
  locator: Rhea 142, 25250 → 25249_R → contains1 → Participant_25249_compound_5122
    → Compound_5122 → CHEBI:58476.
  summary: The product side contains one (2S)-2-acetolactate.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: acetolactate-co2
  kind: database
  reference: RHEA:25250 https://www.rhea-db.org/rhea/25250
  locator: Rhea 142, 25250 → 25249_R → contains1 → Participant_25249_compound_4391
    → Compound_4391 → CHEBI:16526.
  summary: The product side contains one carbon dioxide.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: acetolactate-f1
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/#F1
  locator: Figure 1, products branching from the enzyme-bound intermediate
  summary: The drawing shows separate arrows for addition of pyruvate and addition
    of an aldehyde. Only the first leads to acetolactate. The scheme proposes a mechanism.
    It does not give rates.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: bdae0327ca238b21da85ce5bdc7fc3f279bc286905709e06d67e5e867209e38e
  support: context_only
- evidence_id: acetolactate-f4
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/#F4
  locator: Figure 4, circular dichroism scans of the D28A reaction
  summary: The traces show an increasing positive band near 300 nm. They do not resolve
    the amounts of both enantiomers separately.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: c443d974a35df6017253a5e118ec82ec6f4438be3919be2673890b7594c9d9e3
  support: supports
- evidence_id: acetolactate-f7
  kind: primary_source
  reference: PMID:17083961 https://pmc.ncbi.nlm.nih.gov/articles/PMC1702321/#F7
  locator: Figure 7, labels a through c and structures beside the traces
  summary: Trace c rises from below zero at short wavelengths to a positive peak near
    300 nm. The two bacterial traces have negative bands near that wavelength. The
    drawing assigns S to the positive band.
  accessed_at: '2026-12-31T05:56:35.107872Z'
  snapshot_sha256: 41456af9188e7ad117c7a22eeda7dde537437797386047a875d57e70621f90e0
  support: supports
- evidence_id: ilv-cat
  kind: authority
  reference: UniProtKB:P07342 https://rest.uniprot.org/uniprotkb/P07342.json
  locator: 'UniProtKB P07342, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/5,
    /33 and /36.'
  summary: The S288C reference for Ilv2 is P07342. The reviewed entry connects ILV2
    at YMR108W to SGD S000004714, GeneID 855135 and RefSeq NP_013826.1.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 24a985a8cd15aa76709f8b1957932f7271799705b906c7de7651da6b80af2495
  support: supports
- evidence_id: ilv-rx
  kind: authority
  reference: UniProtKB:P07342 https://rest.uniprot.org/uniprotkb/P07342.json
  locator: 'UniProtKB P07342, #/comments/0 and #/comments/1, reaction and physiologicalReactions/0.'
  summary: The entry assigns Ilv2 to Rhea 25249 in the forward direction 25250. The
    second pyruvate supplies the acceptor for the S-acetolactate reaction. A different
    acceptor, 2-ketobutyrate, gives a different product. The entry cites PMID 10213630.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 24a985a8cd15aa76709f8b1957932f7271799705b906c7de7651da6b80af2495
  support: supports
- evidence_id: ilv-reg
  kind: authority
  reference: UniProtKB:P25605 https://rest.uniprot.org/uniprotkb/P25605.json
  locator: 'UniProtKB P25605, #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/21
    and #/comments/0.'
  summary: P25605 is the S288C product of ILV6 at YCL009C, SGD S000000515. The entry
    assigns it a regulatory role in the synthase and cites the yeast reconstitution
    experiment for stimulation of Ilv2.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 5c87dd8e84d20e29424046c6f1d83cdd2c9c0f74662714337f1337fd5c933cb7
  support: supports
- evidence_id: ilv-eq
  kind: database
  reference: RHEA:25250 https://www.rhea-db.org/rhea/25250
  locator: Rhea RDF 142, 25250, equation and participants of 25249_L and 25249_R.
  summary: Two pyruvates and one hydron give one (2S)-2-acetolactate and one carbon
    dioxide. This equation describes the chemistry shared by the two catalysts. It
    does not identify the source of an observed product.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ilv-prep
  kind: primary_source
  reference: PMID:10213630 https://pubmed.ncbi.nlm.nih.gov/10213630/
  locator: Europe PMC MED 10213630, abstract, expression and purification of the two
    subunits.
  summary: The authors identify the catalytic protein as Ilv2 and the small subunit
    encoded by YCL009c as Ilv6. They expressed the yeast proteins separately in Escherichia
    coli and purified each before combining them.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: b5436db5729d9631f65792401bfcf50da5fb8b503da76253ecfe8b2d39d82b9b
  support: supports
- evidence_id: ilv-stim
  kind: primary_source
  reference: PMID:10213630 https://pubmed.ncbi.nlm.nih.gov/10213630/
  locator: Europe PMC MED 10213630, abstract, reconstitution and valine inhibition.
  summary: Adding Ilv6 increased the reported specific activity from 6.8 ± 0.7 to
    49.0 ± 1.8 units per mg. Valine partly inhibited the reconstituted enzyme. ATP
    partly reversed that inhibition. Reconstitution favored high potassium phosphate
    concentrations near neutral pH.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: b5436db5729d9631f65792401bfcf50da5fb8b503da76253ecfe8b2d39d82b9b
  support: supports
- evidence_id: ilv-stoich
  kind: primary_source
  reference: PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf
  locator: p. 749, Introduction, first paragraph. Compare p. 750, AHAS activity assay.
  summary: The authors describe two pyruvates forming one acetolactate. The alternative
    condensation consumes pyruvate and 2-ketobutyrate. They supplied pyruvate alone
    as the carbon substrate in the activity assay.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 0daba71bc1f7c6c79368b366e792efba4baeade6f3fe5303531707e6a1827a02
  support: supports
- evidence_id: ilv-assay
  kind: primary_source
  reference: PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf
  locator: pp. 750–751, Experimental, E. coli growth and protein expression, AHAS
    activity assay and definition of activity.
  summary: The authors expressed both yeast subunits in E. coli. They assayed activity
    with 200 mM pyruvate, thiamine diphosphate, magnesium and FAD. They expressed
    specific activity per mg of catalytic subunit and defined one unit as one micromole
    of acetolactate per minute.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 0daba71bc1f7c6c79368b366e792efba4baeade6f3fe5303531707e6a1827a02
  support: supports
- evidence_id: ilv-color
  kind: primary_source
  reference: PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf
  locator: p. 750, AHAS activity assay, reaction termination, conversion and calibration.
  summary: After 20 minutes the authors added sulfuric acid and heated the mixture
    at 60 °C for 15 minutes to convert acetolactate to acetoin. They used acetoin
    to calibrate the color measurement at 525 nm. This procedure does not resolve
    the original acetolactate enantiomers.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 0daba71bc1f7c6c79368b366e792efba4baeade6f3fe5303531707e6a1827a02
  support: supports
- evidence_id: ilv-km
  kind: primary_source
  reference: PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf
  locator: p. 753, Table 1, rows without effectors and with 1 mM valine.
  summary: Without added effectors the apparent pyruvate Michaelis constants were
    2.1 ± 0.3 mM for the catalytic subunit and 13.3 ± 1.6 mM for the reconstituted
    enzyme. With 1 mM valine the corresponding values were 2.5 ± 0.1 and 18.6 ± 1.3
    mM.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 0daba71bc1f7c6c79368b366e792efba4baeade6f3fe5303531707e6a1827a02
  support: supports
- evidence_id: ilv-binding
  kind: primary_source
  reference: PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf
  locator: pp. 752–754, subunit association, Figure 2, Table 1 and discussion of valine
    inhibition.
  summary: High phosphate favored association of the subunits. With 1 mM valine, gel
    filtration still recovered both in one peak. The authors considered dissociation
    an inadequate explanation for inhibition. Elution alone could not distinguish
    changes in shape from changes in assembly size.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 0daba71bc1f7c6c79368b366e792efba4baeade6f3fe5303531707e6a1827a02
  support: supports
- evidence_id: ilv-method
  kind: primary_source
  reference: PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10
  locator: Materials and Methods, beer fermentation and headspace gas chromatography.
  summary: The authors heated sealed vials at 65 °C for 90 minutes before chromatography
    to convert α-acetolactate to diacetyl. Their total diacetyl measurement combines
    the diacetyl already present with that produced during heating.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 67d0f38cf74a1a27aed98385a91413b5c5ed2a48a1be05a929b7ec3037bc16db
  support: supports
- evidence_id: ilv-peak
  kind: primary_source
  reference: PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10
  locator: Results and Figure 1A caption, RKY2139 and RKY2315.
  summary: The reported peaks at eight hours were 0.126 mg/L for wild type and 0.847
    mg/L for the petite mutant. The authors describe a representative fermentation.
    These values concern total diacetyl after heating.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 67d0f38cf74a1a27aed98385a91413b5c5ed2a48a1be05a929b7ec3037bc16db
  support: supports
- evidence_id: ilv-slower
  kind: primary_source
  reference: PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10
  locator: Results and Figure 2A caption, lanes 1–3.
  summary: A second Ilv2 band in the petite strain RKY2315 migrated like the slower
    band in RKY2139 treated with an uncoupler. The authors identified this band as
    the precursor based on the effect of impaired mitochondrial import.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 67d0f38cf74a1a27aed98385a91413b5c5ed2a48a1be05a929b7ec3037bc16db
  support: supports
- evidence_id: ilv-part
  kind: primary_source
  reference: PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10
  locator: Results on Ilv2 precursor distribution and Figure 2B caption, lanes 1–6.
  summary: About 60% of the Ilv2 precursor in the petite mutant was in the supernatant.
    Mature Ilv2 sedimented mainly with the mitochondrial fraction, as did aconitase.
    About 5% of the aconitase signal was soluble. Mitochondrial breakage could contribute
    to that signal.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 67d0f38cf74a1a27aed98385a91413b5c5ed2a48a1be05a929b7ec3037bc16db
  support: supports
- evidence_id: ilv-trunc
  kind: primary_source
  reference: PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10
  locator: Results on the diploid heterozygote and Figure 2B caption, lanes 1–3 and
    7–9.
  summary: RKY2491 retained one wild-type ILV2 allele. The other lacked the first
    55 codons. About 60% of the combined mature and truncated signal was soluble,
    compared with 7% of mature Ilv2 in wild type. The two forms in RKY2491 migrated
    together.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 67d0f38cf74a1a27aed98385a91413b5c5ed2a48a1be05a929b7ec3037bc16db
  support: supports
- evidence_id: ilv-experiment
  kind: primary_source
  reference: PMID:21131528 https://journals.asm.org/doi/full/10.1128/aem.01579-10
  locator: Results on ILV2/ILV2-Δ55 and Figure 3 caption, RKY2139 and RKY2491.
  summary: The strain with one truncated allele gave total diacetyl levels comparable
    to the petite strain. Figure 3 compares the heterozygote with wild type. The study
    did not separate the contribution of each allele to acetolactate formation.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 67d0f38cf74a1a27aed98385a91413b5c5ed2a48a1be05a929b7ec3037bc16db
  support: supports
- evidence_id: ilv-tags
  kind: primary_source
  reference: PMID:11463345 https://www.ronduggleby.com/publications/Pub122.pdf
  locator: p. 750, Cell lysis and protein purification, first paragraph.
  summary: Both recombinant subunits carried hexahistidine tags in the 2001 study.
    The researchers used metal affinity chromatography to purify them. The measurements
    apply to these preparations.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: 0daba71bc1f7c6c79368b366e792efba4baeade6f3fe5303531707e6a1827a02
  support: supports
- evidence_id: ilv-locus
  kind: authority
  reference: GeneID 855135 https://www.ncbi.nlm.nih.gov/gene/855135
  locator: NCBI Gene summary for 855135, name, otheraliases and organism.taxid.
  summary: NCBI associates ILV2 and YMR108W with GeneID 855135 in S288C. The reviewed
    protein cross-reference points back to this locus. The shared locus does not establish
    the full sequence of a recombinant enzyme.
  accessed_at: '2026-12-31T06:32:37.430684Z'
  snapshot_sha256: c42847e99eb0cdce92096a2dcc14544eff579d8a15f162e550410d6d9c4429fd
  support: supports
- evidence_id: oye-diacetyl-oye2
  kind: authority
  reference: UniProtKB:Q03558 https://www.uniprot.org/uniprotkb/Q03558/entry
  locator: UniProtKB 2026_03, results[2515], primaryAccession, organism, proteinDescription
    and uniProtKBCrossReferences[0].
  summary: The reviewed S288C protein Q03558 belongs to taxon 559292. Its SGD cross-reference
    links OYE2 to SGD:S000001222. This gives a reference identity for the corresponding
    brewery yeast enzyme. The strain sequences may differ.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
- evidence_id: oye-diacetyl-oye2f
  kind: authority
  reference: UniProtKB:Q03558 https://www.uniprot.org/uniprotkb/Q03558/entry
  locator: UniProtKB 2026_03, results[2515].comments[0].cofactors[0].
  summary: The cofactor field for OYE2 identifies FMN as CHEBI:58210 and cites PMID:8454584
    with ECO:0000305. This is a curated assignment. The recombinant protein spectra
    supply separate experimental evidence.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
- evidence_id: oye-diacetyl-oye3
  kind: authority
  reference: UniProtKB:P41816 https://www.uniprot.org/uniprotkb/P41816/entry
  locator: UniProtKB 2026_03, results[1817], primaryAccession, organism, proteinDescription
    and uniProtKBCrossReferences[0].
  summary: The reviewed S288C protein P41816 belongs to taxon 559292. Its SGD cross-reference
    links OYE3 to SGD:S000006092. This gives a reference identity for the corresponding
    brewery yeast enzyme. The strain sequences may differ.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
- evidence_id: oye-diacetyl-oye3f
  kind: authority
  reference: UniProtKB:P41816 https://www.uniprot.org/uniprotkb/P41816/entry
  locator: UniProtKB 2026_03, results[1817].comments[0].cofactors[0].
  summary: The cofactor field for OYE3 identifies FMN as CHEBI:58210 and cites PMID:8454584
    with ECO:0000305. This is a curated assignment. The recombinant protein spectra
    supply separate experimental evidence.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
- evidence_id: oye-diacetyl-flavin
  kind: authority
  reference: CHEBI:58210 https://www.ebi.ac.uk/chebi/CHEBI:58210
  locator: CHEBI:58210, definition, charge and formula.
  summary: ChEBI assigns FMN(3-) a net charge of −3 and formula C17H18N4O9P. This
    identifier supplies a conventional ionic form. The protein spectra do not establish
    the protonation state of bound FMN.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 61d12221952ae380e8b90a17f1256ff498b75b8252bc387baf35325aec5a67d7
  support: supports
- evidence_id: oye-diacetyl-native
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Purification of diacetyl reductase activity, Figure 2 and identification
    of the two bands.
  summary: The active fraction from stationary-phase S. cerevisiae brewing yeast contained
    two prominent proteins. Mass spectrometry identified the 45 kDa species as Oye2.
    The authors also identified alanine racemase. The fraction alone cannot assign
    the entire activity to Oye2.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-strain
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Cloning OYE isoforms and Diacetyl reduction by OYE, source of each cDNA.
  summary: The investigators used S. cerevisiae brewing yeast cDNA for OYE2 and OYE3.
    The OYE1 comparator came from S. pastorianus. The authors confirmed the cloned
    sequences by sequencing. They give no S288C allele assignment for the two test
    proteins.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-preparation
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Purification of recombinant OYE enzymes and Figure 3A.
  summary: The researchers expressed the two pET30b(+) constructs for ScOYE2 and ScOYE3
    separately in Escherichia coli ER2566 and purified the proteins by nickel affinity
    chromatography. These were distinct preparations from the yeast fraction.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-spectra
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Diacetyl reduction by OYE, Figure 3B and legend.
  summary: The purified recombinant Oye proteins had absorption maxima near 375 and
    461 nm. The authors assign the spectrum to bound oxidized flavin mononucleotide
    (FMN).
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-oxygen
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Reductase activity and Diacetyl reduction by OYE, oxygen control and product
    assay.
  summary: Oxygen can also accept electrons from these enzymes. The researchers depleted
    residual oxygen in kinetic assays and separately used gas chromatography to establish
    formation of acetoin. A fall in absorbance at 340 nm alone would leave the product
    uncertain.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-protocol
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Gas chromatography methods and Figure 4A–E legend.
  summary: The methods specify 5 mM NADPH. The legend gives 10 mM for panels C–E.
    Both specify 10 mM diacetyl and 10 μM enzyme. Panel B omits NADPH from the Oye1
    reaction. It supplies no separate omission control for each S. cerevisiae isoform.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-gc2
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Diacetyl reduction by OYE, Figure 4A and D and legend.
  summary: The authors assigned the product from recombinant Oye2, diacetyl and NADPH
    to acetoin by gas chromatography against a mixture containing acetoin. This comparison
    gives no enantiomer assignment.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-gc3
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Diacetyl reduction by OYE, Figure 4A and E and legend.
  summary: The authors also report that recombinant Oye3 gave acetoin from diacetyl
    and NADPH. They compare the product with 3-hydroxy-2-butanone in the standard
    mixture and leave its configuration unspecified.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-end
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Diacetyl reduction by OYE, prolonged incubations after Figure 4.
  summary: The authors report no 2,3-butanediol from either acetoin or diacetyl on
    prolonged incubation with Oye1 or Oye2. They do not report this test for Oye3.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-kin2
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Table 1, OYE2 row, diacetyl columns and Figure 5A legend.
  summary: For diacetyl, the published Oye2 measurements give a Michaelis constant
    of 6.8 ± 1.2 mM and a turnover number of 7.4 ± 0.6 per minute. The authors measured
    steady-state rates separately from product identification.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-kin3
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Table 1, OYE3 row, diacetyl columns and Figure 5A legend.
  summary: For diacetyl, the published Oye3 measurements give a Michaelis constant
    of 11.1 ± 0.2 mM and a turnover number of 1.9 ± 0.3 per minute. The table reports
    a lower specificity constant for Oye3 than for Oye2.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-trace
  kind: primary_source
  reference: DOI:10.82308/40958 https://doi.org/10.82308/40958
  locator: Chapter 3, pp. 78–80, Figure 3.3A–E and caption.
  summary: The standard acetoin peak is near 15 minutes. The Oye2 trace in D and the
    Oye3 trace in E show small peaks in that region. The Oye1 trace without NADPH
    in B lacks a comparable peak. The early peak marked by an asterisk accompanies
    NADPH. The traces do not give absolute product amounts.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 1d69a04e26a2745f7880d2414e6b77d27242e04be9e1cea8d59788243841a692
  support: supports
- evidence_id: oye-diacetyl-regime
  kind: primary_source
  reference: DOI:10.82308/40958 https://doi.org/10.82308/40958
  locator: Chapter 3, pp. 82–85 and 91, Figures 3.5–3.6 and Table 3.1.
  summary: The thesis reports separate low and high concentration fits for Oye2. Oye3
    had no measurable activity at low micromolar diacetyl. Its activity at higher
    concentrations is consistent with product detection in the millimolar assay. The
    later paper gives one estimate per enzyme.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 1d69a04e26a2745f7880d2414e6b77d27242e04be9e1cea8d59788243841a692
  support: supports
- evidence_id: oye-diacetyl-loss
  kind: primary_source
  reference: DOI:10.82308/40958 https://doi.org/10.82308/40958
  locator: Connecting text after Chapter 3, pp. 97–98, Figure CT2.
  summary: BY4742 cells lacking both OYE2 and OYE3 removed added diacetyl with similar
    efficiency to the control. The author reports no significant difference in fermentation
    profiles. Figure CT2 measures doubling time under added diacetyl, a separate readout
    from substrate removal.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 1d69a04e26a2745f7880d2414e6b77d27242e04be9e1cea8d59788243841a692
  support: supports
- evidence_id: oye-diacetyl-residual
  kind: primary_source
  reference: DOI:10.82308/40958 https://doi.org/10.82308/40958
  locator: Connecting text after Chapter 4, pp. 124–125, Figures CT3 and CT4.
  summary: Fractionation of both wild type and the double deletion gave two activity
    peaks. The author assigned the first to D-arabinose dehydrogenase and left the
    second unidentified. The second peak cannot be attributed to either deleted enzyme.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 1d69a04e26a2745f7880d2414e6b77d27242e04be9e1cea8d59788243841a692
  support: supports
- evidence_id: oye-diacetyl-specificity
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Results, kinetic comparison immediately before Figure 5 and Table 1, first
    three numerical columns for diacetyl.
  summary: The three rows list specificity constants of 8.3, 1.0 and 0.2 for Oye1,
    Oye2 and Oye3. Oye1 has a reported Michaelis constant of 3.5 ± 0.6 mM and a turnover
    number of 29 ± 2.0 per minute. The stated eightfold to sixteenfold range conflicts
    with the Oye1 to Oye3 comparison.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: oye-diacetyl-range
  kind: primary_source
  reference: PMID:27400981 https://academic.oup.com/femsyr/article/16/5/fow059/2465955
  locator: Reductase activity, last sentence, and Figure 5A legend.
  summary: Both descriptions begin at 1 μM. The methods give an upper concentration
    of 128 mM for the kinetic experiments. The caption describes diacetyl concentrations
    up to 64 mM for the plotted experiment. The extent of overlap is unclear.
  accessed_at: '2026-12-31T14:50:42.468599Z'
  snapshot_sha256: 63d0d7bb9a7e6411cdecd81dfa77e30e9032f3c04ceba9fe16408aacfda99ad6
  support: supports
- evidence_id: bdh-balance-gene1
  kind: database
  reference: Entrez:851239 https://www.ncbi.nlm.nih.gov/gene/851239
  locator: Entrezgene_gene, Gene-ref locus, locus-tag and SGD Dbtag. Entrezgene_locus,
    chromosome I, Seq-interval.
  summary: Gene 851239 is BDH1 at YAL060W (SGD:S000000056) in S288C. It occupies bases
    35,155–36,303 on the plus strand of NC_001133.9.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: ed61da4fdea9cbd471b2ee652559eadcf11caca6ef2bd6536f3c0e2407840da4
  support: supports
- evidence_id: bdh-balance-gene2
  kind: database
  reference: Entrez:851238 https://www.ncbi.nlm.nih.gov/gene/851238
  locator: Entrezgene_gene, Gene-ref locus, locus-tag and SGD Dbtag. Entrezgene_locus,
    chromosome I, Seq-interval.
  summary: Gene 851238 is BDH2 at YAL061W (SGD:S000000057) in S288C. It occupies bases
    33,448–34,701 on the plus strand of NC_001133.9.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: a3002022f97f512d06e28b32d4f1e385822d09f2210f2d6d4429bc810bd05955
  support: supports
- evidence_id: bdh-balance-protein
  kind: database
  reference: UniProtKB:P39714 https://rest.uniprot.org/uniprotkb/P39714.json
  locator: Reviewed P39714, entry version 195, genes, organism and GeneID and SGD
    cross-references.
  summary: UniProtKB links the S288C (R,R)-butanediol dehydrogenase to BDH1, YAL060W,
    Gene 851239 and SGD S000000056.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 08cb20416587c37d81ffc1a2709c50fb680478dfc5c188017abdf106d56f8095
  support: supports
- evidence_id: bdh-balance-design
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Pages 671–672, microarray analysis, oligonucleotide probes and dye swaps.
    Figure 6, caption and key.
  summary: The authors measured BDH1 and BDH2 RNA with different 60-base probes after
    40 hours. They compared each FY834 single deletion with wild type in four biological
    replicates and the double deletion in two. Dye swaps gave 20 hybridizations in
    total.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: bdh-balance-rna1
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Page 675, expression of Bdh2p, and Figure 6 on page 676, black bars for
    FY834 and the BDH2 deletion.
  summary: BDH1 RNA in the strain lacking BDH2 was approximately 20% of the wild-type
    signal. The authors caution on page 677 that a lower RNA level need not imply
    a lower Bdh1 protein level.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: bdh-balance-rna2
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Page 675, expression of Bdh2p, and Figure 6 on page 676, gray bars for
    FY834 and the BDH1 deletion.
  summary: BDH2 RNA in the strain lacking BDH1 was approximately half the wild-type
    signal. The plot reports means and standard deviations in arbitrary units.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: bdh-balance-curve
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Pages 672–673, metabolite levels and Figure 2A–B, four FY834 genotypes
    and both time courses.
  summary: In both growth conditions the parent and the BDH2 deletion accumulated
    2,3-butanediol with little acetoin remaining. The BDH1 deletion and the double
    deletion retained acetoin with little diol. Growth and glucose use were similar
    within each comparison.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: bdh-balance-pair
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Pages 672 and 674, chiral analysis and Figure 3A–D. Compare the labeled
    acetoin peaks at 71 hours.
  summary: R-acetoin and S-acetoin accumulated in the medium after loss of BDH1 with
    or without BDH2. The R peak was larger. The authors report only traces of acetoin
    in FY834 and in the single BDH2 deletion.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: bdh-balance-rr
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Pages 672 and 674, Figure 3A–D, (2R,3R)-diol assignment.
  summary: The R,R-diol was the major diol in FY834 and in the single BDH2 deletion.
    The authors report loss of this product when BDH1 was deleted. The two strains
    lacking BDH1 still had a meso-diol peak.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: bdh-balance-meso
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Pages 672 and 674, Figure 3, meso-diol peaks in panels A and C versus B
    and D.
  summary: The parent and the BDH2 deletion accumulated both R,R- and meso-diol. The
    BDH1 deletion and the double deletion retained only a small meso-diol pool and
    traces of S,S-diol. These are extracellular measurements.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: bdh-balance-extract
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Page 675, Figure 4A, B and D, mixed acetoin, NADH and the stereoisomer
    standards.
  summary: The FY834 extract produced R,R- and meso-diol with NADH and mixed acetoin.
    In the corresponding extract lacking Bdh1 neither peak was detected with NADH.
    The assay supplied both acetoin enantiomers together.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: bdh-balance-alternate
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Page 675, Figure 4B–D, extract lacking Bdh1 and product standards.
  summary: Replacing NADH with NADPH in the assay of the BDH1 deletion extract revealed
    meso- and S,S-diol formation. The experiment does not assign all residual activity
    to one protein.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: bdh-balance-compare
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Page 675, results below Figure 4, WV36-405 extracts lacking chromosomal
    BDH1.
  summary: With BDH1 supplied on a plasmid, the extract had 14.4 U/mg NADH-dependent
    acetoin reductase activity. The corresponding BDH2 and empty-vector extracts lacked
    detectable activity. The study gives no numerical detection limit for this comparison.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: supports
- evidence_id: bdh-balance-probe-BDH1
  kind: database
  reference: RefSeq NM_001178202.2 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_001178202.2&rettype=gb&retmode=text
  locator: NM_001178202.2, ORIGIN positions 1090–1149. Compare both probes from González
    et al., page 672, against all contiguous 60-base windows in both orientations.
  summary: The published BDH1 probe has one exact match in this reference transcript,
    at the indicated coordinates. The closest match of the other probe to this transcript
    has 31 mismatches. The comparison covers the two S288C transcripts.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: b1f54ea11c0133d8e0000a84e5184d56f190eee022dfe7c02c987bfa48bf092e
  support: context_only
- evidence_id: bdh-balance-probe-BDH2
  kind: database
  reference: RefSeq NM_001178203.1 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_001178203.1&rettype=gb&retmode=text
  locator: NM_001178203.1, ORIGIN positions 1195–1254. Compare both probes from González
    et al., page 672, against all contiguous 60-base windows in both orientations.
  summary: The published BDH2 probe has one exact match in this reference transcript,
    at the indicated coordinates. The closest match of the other probe to this transcript
    has 20 mismatches. The comparison covers the two S288C transcripts.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 557b5017285a835ec56518fe642ceb6271a6eda41e94611d2fb765c7a7752c6b
  support: context_only
- evidence_id: bdh-balance-p39713
  kind: database
  reference: UniProtKB:P39713 https://rest.uniprot.org/uniprotkb/P39713.json
  locator: Reviewed entry 183, gene name and locus, GeneID, SGD, function comment
    and catalytic activity for RHEA:22900.
  summary: P39713 identifies BDH2 at YAL061W. The function comment pairs a diol with
    S-acetoin, while the reaction annotation pairs R-acetoin with diacetyl. The substrates
    and stereochemistry differ. No Bdh2 reaction was assigned from this entry.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 872adb21a7d71e4db38068f1de271402f480be88be79b812c696c80f8604fc23
  support: context_only
- evidence_id: bdh-balance-commercial
  kind: primary_source
  reference: PMID:16820460 https://pmc.ncbi.nlm.nih.gov/articles/PMC1489326/
  locator: Cambon et al., Tables 1 and 2, VL1, K1M and BC strain series, acetoin and
    butanediol columns.
  summary: In the three commercial yeast backgrounds, the authors report total acetoin
    and butanediol for each genotype. Acetoin was below detection in the three parental
    rows. The assay does not give separate enantiomer amounts or identify a specific
    pyruvate decarboxylase.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: e3ada28df1aedd2139ccc7aac2598f5655c59a38fd89329cdf6a6b2db1c13317
  support: context_only
- evidence_id: bdh-balance-v5
  kind: primary_source
  reference: PMID:19329666 https://pubmed.ncbi.nlm.nih.gov/19329666/
  locator: Ehsani et al., Europe PMC MED abstract, comparison of the two cofactor
    preferences in wine yeast.
  summary: The abstract reports that Bdh1 abundance and NADH availability limit conversion
    of acetoin to the diol in the tested background. This is the same study as the
    earlier wine comparison. It does not measure a particular Pdc reaction.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 929b1f8ff1eed2b2be4914d4f5c811e7e1bd24611cfd457b6a8b5a72e1f28cb5
  support: context_only
- evidence_id: bdh-balance-lanes
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: González et al., page 677, Figure 8A lanes 4 and 5 and Figure 8B lanes
    2–5. Read each panel with its own lane key.
  summary: Both carboxy-terminally His-tagged proteins appear on the immunoblot. The
    activity gel has bands for the untagged and tagged Bdh1 controls in lanes 2 and
    3. The corresponding Bdh2 samples in lanes 4 and 5 have no visible activity. The
    blot does not measure abundance of the untagged proteins.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: context_only
- evidence_id: bdh-balance-timing
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: Pages 672–676, Figure 3 and the Results on the separate comparison with
    the additional ARA1 deletion. Figure 6 gives the RNA sampling time.
  summary: RNA was sampled at 40 hours. The chiral traces in Figure 3 come from the
    71-hour comparison. The separate 70-hour experiment used an additional ARA1 deletion.
    The residual S,S- and meso-diol amounts in that experiment do not belong to the
    BDH1 and BDH2 double deletion.
  accessed_at: '2026-12-31T18:42:08.770652Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: context_only
- evidence_id: pdc-activity-prep
  kind: primary_source
  reference: PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/
  locator: Methods, sections s0015 and s0020. Results, section s0060, paragraph 7.
  summary: The authors purified tagged proteins from yeast expression collections.
    They assayed the pyruvate decarboxylases after storage and again immediately after
    a new purification. The methods describe several tag arrangements without assigning
    a specific one to each of the three Pdc preparations.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 03224a1e5e75f5d6cec2648bdc3227cdbb208d700a210ed0e53338c84cc639a6
  support: supports
- evidence_id: pdc-activity-storage
  kind: primary_source
  reference: PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/
  locator: Results, section s0060, paragraph 7 on EC 4.1.1.1.
  summary: After storage at −70 °C, Pdc1 and Pdc5 gave turnover numbers of 3 and 2
    per second, respectively. Pdc6 had no detectable activity. After a new purification
    the authors reported about 10 per second for each enzyme and attributed the loss
    of activity to storage.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 03224a1e5e75f5d6cec2648bdc3227cdbb208d700a210ed0e53338c84cc639a6
  support: supports
- evidence_id: pdc-activity-readout
  kind: primary_source
  reference: PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/
  locator: Methods, section s0020, paragraphs 1–3. Table 2, PDC rows.
  summary: The study used spectrophotometric assays of nicotinamide cofactors with
    coupling reactions where needed. It fitted initial rates over a range of substrate
    concentrations. The PDC rows report turnover and a pyruvate parameter. They give
    no rate of acetoin formation.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 03224a1e5e75f5d6cec2648bdc3227cdbb208d700a210ed0e53338c84cc639a6
  support: supports
- evidence_id: pdc-activity-cells
  kind: primary_source
  reference: PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/
  locator: Methods, sections s0025 and s0030. Table 3, column headings.
  summary: The protein estimates come from continuous cultures of Y23925, a diploid
    BY4743 derivative. The authors measured peptides in the soluble fraction against
    a labeled QconCAT standard. The last column in Table 3 gives values from an earlier
    study.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 03224a1e5e75f5d6cec2648bdc3227cdbb208d700a210ed0e53338c84cc639a6
  support: supports
- evidence_id: pdc-activity-strain
  kind: primary_source
  reference: PMID:21931151 https://pmc.ncbi.nlm.nih.gov/articles/PMC3237070/
  locator: Methods, Preparation of Yeast Cell Extract for QconCAT Quantification,
    first paragraph.
  summary: The authors used a diploid BY4743 derivative heterozygous for deletion
    of HO for the QconCAT measurements. They identify it by YDL227C.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 62970d066d4cdb865d387ef3d88e211f5e1e0ce28b4927b1f713c31ebcae1eed
  support: supports
- evidence_id: pdc-activity-rate1
  kind: primary_source
  reference: PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/
  locator: Table 2 (t0010), PDC, Pdc1p, kcat and Kpyr rows, Value and SEM (%) columns.
  summary: For Pdc1 the reported turnover number was 12.1 per second and the fitted
    pyruvate parameter was 8.5 mM. The respective standard errors were 3.5% and 10%.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 03224a1e5e75f5d6cec2648bdc3227cdbb208d700a210ed0e53338c84cc639a6
  support: supports
- evidence_id: pdc-activity-count1
  kind: primary_source
  reference: PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/
  locator: Table 3 (t0015), PDC, Pdc1p, UniProt id, Molecules/cell and SEM (%) columns.
  summary: The authors assigned Pdc1 to P06169 and reported 3,220,000 molecules per
    cell with a standard error of 0.8%. This is an abundance estimate for the sampled
    yeast cultures.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 03224a1e5e75f5d6cec2648bdc3227cdbb208d700a210ed0e53338c84cc639a6
  support: supports
- evidence_id: pdc-activity-match1
  kind: database
  reference: UniProtKB:P06169 https://rest.uniprot.org/uniprotkb/P06169.json
  locator: genes[0], organism, uniProtKBCrossReferences[33] and sequence.value, residues
    512–520 and 485–505.
  summary: The S288C entry links PDC1 (YLR044C) to SGD S000004034. The two peptide
    targets reported by Carroll and colleagues match residues 512–520 and 485–505.
    Each distinguishes Pdc1 from the other two reference isozymes even when leucine
    and isoleucine are treated as equivalent.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 6a765792cf66f2a77144dc6b626f1288713e34130b08cc9f37ae44abfe03711e
  support: supports
- evidence_id: pdc-activity-rate5
  kind: primary_source
  reference: PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/
  locator: Table 2 (t0010), PDC, Pdc5p, kcat and Kpyr rows, Value and SEM (%) columns.
  summary: For Pdc5 the reported turnover number was 10.3 per second and the fitted
    pyruvate parameter was 7.08 mM. The respective standard errors were 2.1% and 5.7%.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 03224a1e5e75f5d6cec2648bdc3227cdbb208d700a210ed0e53338c84cc639a6
  support: supports
- evidence_id: pdc-activity-count5
  kind: primary_source
  reference: PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/
  locator: Table 3 (t0015), PDC, Pdc5p, UniProt id, Molecules/cell and SEM (%) columns.
  summary: The authors assigned Pdc5 to P16467 and reported 37,200 molecules per cell
    with a standard error of 19.1%. This is an abundance estimate for the sampled
    yeast cultures.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 03224a1e5e75f5d6cec2648bdc3227cdbb208d700a210ed0e53338c84cc639a6
  support: supports
- evidence_id: pdc-activity-match5
  kind: database
  reference: UniProtKB:P16467 https://rest.uniprot.org/uniprotkb/P16467.json
  locator: genes[0], organism, uniProtKBCrossReferences[24] and sequence.value, residues
    180–202 and 512–520.
  summary: The S288C entry links PDC5 (YLR134W) to SGD S000004124. The two peptide
    targets reported by Carroll and colleagues match residues 180–202 and 512–520.
    Each distinguishes Pdc5 from the other two reference isozymes even when leucine
    and isoleucine are treated as equivalent.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: a085fb4745c107746a7656f3bbf6bee06e39d581674714dc6fb591510c8304d7
  support: supports
- evidence_id: pdc-activity-rate6
  kind: primary_source
  reference: PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/
  locator: Table 2 (t0010), PDC, Pdc6p, kcat and Kpyr rows, Value and SEM (%) columns.
  summary: For Pdc6 the reported turnover number was 9.21 per second and the fitted
    pyruvate parameter was 2.92 mM. Both standard error fields are blank.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 03224a1e5e75f5d6cec2648bdc3227cdbb208d700a210ed0e53338c84cc639a6
  support: supports
- evidence_id: pdc-activity-count6
  kind: primary_source
  reference: PMID:23831062 https://pmc.ncbi.nlm.nih.gov/articles/PMC3764422/
  locator: Table 3 (t0015), PDC, Pdc6p, UniProt id, Molecules/cell and SEM (%) columns.
  summary: The authors assigned Pdc6 to P26263 and reported 19,700 molecules per cell
    with a standard error of 1.7%. This is an abundance estimate for the sampled yeast
    cultures.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 03224a1e5e75f5d6cec2648bdc3227cdbb208d700a210ed0e53338c84cc639a6
  support: supports
- evidence_id: pdc-activity-match6
  kind: database
  reference: UniProtKB:P26263 https://rest.uniprot.org/uniprotkb/P26263.json
  locator: genes[0], organism, uniProtKBCrossReferences[23] and sequence.value, residues
    512–529 and 540–551.
  summary: The S288C entry links PDC6 (YGR087C) to SGD S000003319. The two peptide
    targets reported by Carroll and colleagues match residues 512–529 and 540–551.
    Each distinguishes Pdc6 from the other two reference isozymes even when leucine
    and isoleucine are treated as equivalent.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 1fefd05cceb2443f3712bd642fb9b704f3197af28473b5dd6769724cd1886963
  support: supports
- evidence_id: pdc-activity-signal1
  kind: primary_source
  reference: PMID:21931151 https://pmc.ncbi.nlm.nih.gov/articles/PMC3237070/
  locator: Results, pyruvate decarboxylase comparison, Pdc1p peptide paragraph.
  summary: The two Pdc1 peptides gave consistent results in batch cultures. The authors
    found a larger signal in batch than in continuous cultures and raised differences
    in growth conditions as a possible explanation.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 62970d066d4cdb865d387ef3d88e211f5e1e0ce28b4927b1f713c31ebcae1eed
  support: supports
- evidence_id: pdc-activity-signal5
  kind: primary_source
  reference: PMID:21931151 https://pmc.ncbi.nlm.nih.gov/articles/PMC3237070/
  locator: Results, pyruvate decarboxylase comparison, Pdc5p and Pdc6p peptide paragraph
    and following sentence.
  summary: Neither Pdc5 peptide yielded an analyte signal in the targeted comparison.
    A separate label-free analysis suggested low expression. The targeted result alone
    cannot establish absence of Pdc5.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 62970d066d4cdb865d387ef3d88e211f5e1e0ce28b4927b1f713c31ebcae1eed
  support: supports
- evidence_id: pdc-activity-signal6
  kind: primary_source
  reference: PMID:21931151 https://pmc.ncbi.nlm.nih.gov/articles/PMC3237070/
  locator: Results, pyruvate decarboxylase comparison, Pdc6p peptide paragraph.
  summary: Selected reaction monitoring detected the first of the two Pdc6 peptide
    targets. The authors report 23,400 molecules per cell for the extract with the
    strongest signal. The authors give no across-sample mean in this passage.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 62970d066d4cdb865d387ef3d88e211f5e1e0ce28b4927b1f713c31ebcae1eed
  support: supports
- evidence_id: pdc-activity-carroll
  kind: database
  reference: PMID:21931151 https://pubmed.ncbi.nlm.nih.gov/21931151/
  locator: Europe PMC, MED record, PMID, DOI, PMCID, authors and title.
  summary: The bibliographic record associates the Carroll et al. QconCAT study with
    PMC3237070 and DOI 10.1074/mcp.M111.007633. The peptide interpretation comes from
    the article text.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 003eb9a717dfaa1e6dd5760e1f3a82816497e67c1e8309727d56a791e07de78e
  support: context_only
- evidence_id: pdc-activity-smallbone
  kind: database
  reference: PMID:23831062 https://pubmed.ncbi.nlm.nih.gov/23831062/
  locator: Europe PMC, MED record, PMID, DOI, PMCID, authors and title.
  summary: The bibliographic record associates the Smallbone et al. kinetic study
    with PMC3764422 and DOI 10.1016/j.febslet.2013.06.043. The tables and model supplement
    supply the quantitative evidence.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: 8a79e301cce3ab614b8aada70687b36d1599a12e4c2d3858cb0fd7dc17da6d1a
  support: context_only
- evidence_id: pdc-activity-balance
  kind: primary_source
  reference: PMID:23831062 https://pmc-oa-opendata.s3.amazonaws.com/PMC3764422.1/mmc1.pdf
  locator: Supplementary data, mmc1.pdf, page 2, PDC1, PDC5 and PDC6 rate laws, and
    page 3, pyruvate and acetaldehyde balances.
  summary: The three rate expressions each use pyruvate. All three rates enter the
    pyruvate balance with negative signs and the acetaldehyde balance with positive
    signs. The model includes sinks for acetaldehyde in the acetate branch and alcohol
    dehydrogenase reactions. It gives no acetoin flux.
  accessed_at: '2026-12-31T23:14:19.067219Z'
  snapshot_sha256: ce6b9202a29d8897158ee47e1aafd2a2f69b68925c464821a6316c072b9bfde5
  support: context_only
- evidence_id: v5-acetoin-ald
  kind: database
  reference: UniProtKB:P54115 https://www.uniprot.org/uniprotkb/P54115/entry
  locator: P54115, gene, organism, function and SGD cross-reference 20, counting from
    zero.
  summary: The reviewed S288C entry links ALD6 at YPL061W to SGD S000005982. It describes
    a cytosolic enzyme that oxidizes acetaldehyde to acetate and preferentially uses
    NADP⁺.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: 96aa94b14687071dd6b583d954719fc85bd5208c7cf2de8641562424b59681c9
  support: supports
- evidence_id: v5-acetoin-gpd
  kind: database
  reference: UniProtKB:Q00055 https://www.uniprot.org/uniprotkb/Q00055/entry
  locator: Q00055, gene, organism and SGD cross-reference 30, counting from zero.
  summary: The reviewed S288C sequence identifies GPD1 at YDL022W and links SGD S000002180.
    This identifies the yeast glycerol-3-phosphate dehydrogenase independently of
    the expression plasmid.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: a87da4ce0188584719d216b3899bb491d398bd2c3ff11ff0462f72954c447834
  support: supports
- evidence_id: v5-acetoin-method
  kind: primary_source
  reference: PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/
  locator: Methods, fermentation products and volatile compounds. Results preceding
    Table 2.
  summary: The authors measured acetoin and 2,3-butanediol by gas chromatography and
    acetaldehyde enzymatically. Diacetyl had a separate mass spectrometric assay with
    a deuterated standard. The endpoint comparison used the wine yeast V5 and its
    BDH1 deletion derivative after glucose exhaustion.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: bfd4fdd58ce0162cce30729d1b2713d8f1b86bc2ee79b518df60f663231233bb
  support: supports
- evidence_id: v5-acetoin-loss
  kind: primary_source
  reference: PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/
  locator: Table 2, acetoin and diacetyl columns, V5 and V5 bdh1.
  summary: The authors report no detectable acetoin for V5 and 401 ± 11 mg/L for the
    deletion. Diacetyl increased from 7.9 ± 0.5 to 15.8 ± 0.3 µg/L. The acetoin column
    does not separate enantiomers.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: bfd4fdd58ce0162cce30729d1b2713d8f1b86bc2ee79b518df60f663231233bb
  support: supports
- evidence_id: v5-acetoin-diols
  kind: primary_source
  reference: PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/
  locator: Table 2, diol column headings, values and footnote. Results above the table.
  summary: V5 gave 428 ± 107 mg/L in the combined R,R and S,S column. The mutant had
    no detectable signal there. Meso-diol fell from 126 ± 25 to 84 ± 22 mg/L. The
    text assigns the active product to R,R, but the grouped column gives no separate
    R,R concentration.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: bfd4fdd58ce0162cce30729d1b2713d8f1b86bc2ee79b518df60f663231233bb
  support: supports
- evidence_id: v5-acetoin-context
  kind: primary_source
  reference: PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/
  locator: Table 1 and Results introducing Figure 2.
  summary: The comparison uses a V5 derivative lacking ALD6 with extra GPD1. The two
    additional strains express native Bdh1 or the 221,222,223 variant. The background
    with extra GPD1 alone supplies the comparator for both constructs.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: bfd4fdd58ce0162cce30729d1b2713d8f1b86bc2ee79b518df60f663231233bb
  support: supports
- evidence_id: v5-acetoin-prelim
  kind: primary_source
  reference: PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/
  locator: Table 3, acetoin and total diol columns. Figure 2, middle and lower panels.
  summary: In the preliminary series, acetoin means were 1,492, 935 and 361 mg/L for
    the comparator, extra native Bdh1 and the altered enzyme. The corresponding diol
    means were 193, 559 and 1,042 mg/L. The figure shows one time course. The three
    final cell densities were similar.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: bfd4fdd58ce0162cce30729d1b2713d8f1b86bc2ee79b518df60f663231233bb
  support: supports
- evidence_id: v5-acetoin-time
  kind: primary_source
  reference: PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/
  locator: Figure 3, acetoin and 2,3-butanediol panels and legend. Table 5, concentration
    columns.
  summary: In one run, acetoin peaked and then fell in both Bdh1 overexpression strains.
    The comparator ended at 5.9 g/L and the two strains at 0.5 and 0.6 g/L. The corresponding
    acetaldehyde endpoints were 0.14, 0.12 and 0.12 g/L. The later acetoin concentrations
    integrate formation and removal.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: bfd4fdd58ce0162cce30729d1b2713d8f1b86bc2ee79b518df60f663231233bb
  support: supports
- evidence_id: v5-acetoin-rep
  kind: primary_source
  reference: PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/
  locator: Table 4, acetoin and diol columns for the higher starting sugar level and
    table note.
  summary: Across two independent experiments, the comparator and the two Bdh1 strains
    gave mean acetoin concentrations of 7.6, 0.8 and 0.9 g/L. The corresponding total
    diol means were 2.4, 8.9 and 8.9 g/L. These are separate summaries from the single
    time course in Figure 3.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: bfd4fdd58ce0162cce30729d1b2713d8f1b86bc2ee79b518df60f663231233bb
  support: supports
- evidence_id: v5-acetoin-activity
  kind: primary_source
  reference: PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/
  locator: Methods on enzyme assays and Results accompanying Figure 3 and Table 5.
  summary: Extract assays followed cofactor absorbance with acetoin. With extra native
    Bdh1 the NADH-dependent activity was 2.0 ± 0.06 U/mg. The variant gave 1.8 ± 0.1
    U/mg with NADPH. These rates do not resolve acetoin enantiomers or directly measure
    cofactor concentrations in cells.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: bfd4fdd58ce0162cce30729d1b2713d8f1b86bc2ee79b518df60f663231233bb
  support: supports
- evidence_id: v5-acetoin-switch
  kind: primary_source
  reference: PMID:19507198 https://pubmed.ncbi.nlm.nih.gov/19507198/
  locator: Abstract, comparison of native Bdh1 and the triple variant.
  summary: The authors report a change in coenzyme preference. The triple variant
    with NADPH approached the performance of native Bdh1 with NADH. This comparison
    gives no basis for assigning the altered preference to wild-type Bdh1.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: 47a6357b1a707c5e745d9e79ab22e94f337c73e7b48a472175832ffcd9a31680
  support: supports
- evidence_id: v5-acetoin-diacetyl
  kind: primary_source
  reference: PMID:19329666 https://pmc.ncbi.nlm.nih.gov/articles/PMC2681661/
  locator: Table 6, diacetyl row, concentration footnote and associated Results. Compare
    Table 1.
  summary: The last three diacetyl means were 32.7, 14.3 and 16.0 µg/L. The headings
    print GDP1. Table 1 and the Results identify the series as extra GPD1 without
    and with extra native or variant Bdh1. These measurements are distinct from the
    simple BDH1 deletion in Table 2.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: bfd4fdd58ce0162cce30729d1b2713d8f1b86bc2ee79b518df60f663231233bb
  support: supports
- evidence_id: v5-acetoin-compare
  kind: primary_source
  reference: PMID:16820460 https://pmc.ncbi.nlm.nih.gov/articles/PMC1489326/
  locator: Table 2, rows for VL1, K1M and BC and their derivatives. Footnote a and
    Results introducing Table 2.
  summary: The three wine yeast groups each compare the parent, loss of Ald6, extra
    Gpd1 and the combination. Measurements followed sugar exhaustion. Acetoin was
    undetectable in all six samples without extra Gpd1. The table gives concentrations
    without uncertainty estimates for individual strains.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: 42a47f893878ac4c6a2d07b04e5bff4612eee7d81011eb97d1abf79fff38468a
  support: supports
- evidence_id: v5-acetoin-aldehyde
  kind: primary_source
  reference: PMID:16820460 https://pmc.ncbi.nlm.nih.gov/articles/PMC1489326/
  locator: Table 2, acetaldehyde in mg/L, ordered VL1, K1M and BC.
  summary: Acetaldehyde rose from 16, 39 and 9 mg/L in the parents to 105, 183 and
    95 mg/L with extra Gpd1. Removing Ald6 in those overexpression strains gave 182,
    228 and 320 mg/L. Without extra Gpd1, loss of Ald6 gave 8, 18 and 10 mg/L.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: 42a47f893878ac4c6a2d07b04e5bff4612eee7d81011eb97d1abf79fff38468a
  support: supports
- evidence_id: v5-acetoin-alcohol
  kind: primary_source
  reference: PMID:16820460 https://pmc.ncbi.nlm.nih.gov/articles/PMC1489326/
  locator: Table 2, acetoin and butanediol in g/L, GPD1 and GPD1 ald6 rows in each
    strain group.
  summary: Acetoin rose from 5.4 to 6.2 g/L in VL1, from 4.2 to 5.8 in K1M and from
    2.9 to 9.5 in BC when ALD6 was deleted in the GPD1 overexpression strains. The
    diol increased in VL1 and BC but decreased in K1M. The measurements cannot identify
    the acetoin-forming isozyme.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: 42a47f893878ac4c6a2d07b04e5bff4612eee7d81011eb97d1abf79fff38468a
  support: supports
- evidence_id: v5-acetoin-v5f2
  kind: primary_source
  reference: PMID:19329666 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c10d/2681661/b6680db978e3/zam0100999370002.jpg
  locator: Figure 2, growth and two product panels
  summary: The three strains finish with similar cell densities. At the last point
    the acetoin series ranks the comparator above native Bdh1 and the variant. The
    diol series gives the reverse order.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: 4523bd8dc8199da6be4b946ad5ddc7d9031003760f6ebaa369b10d283d2058d2
  support: context_only
- evidence_id: v5-acetoin-v5f3
  kind: primary_source
  reference: PMID:19329666 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c10d/2681661/63c046a9b5da/zam0100999370003.jpg
  locator: Figure 3, second row, paired product time courses
  summary: The squares rise toward 6 g/L acetoin. Both sets of triangles rise and
    then decline toward similar endpoints as diol concentrations increase. These are
    individual curves. They cannot replace the Table 4 means.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: 3e2f6853b1a6353f8415a3303483557a8bb2e19c8de990b9a4f04f34a8c772c5
  support: context_only
- evidence_id: v5-acetoin-wine-epmc
  kind: primary_source
  reference: PMID:19329666 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19329666+AND+SRC%3AMED&resultType=core&format=json
  locator: Europe PMC record and abstract compared with Tables 2–5
  summary: The abstract summarizes the effect of changing Bdh1 expression. The full
    article separates deletion, preliminary expression and later high-sugar comparisons.
    I kept the earlier abstract snapshot and used the article for each quantitative
    result.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: 6486121fd6bd31372ba8e46885629a25a45f10b990c071375c8ca4e80c897ece
  support: context_only
- evidence_id: v5-acetoin-compare-epmc
  kind: primary_source
  reference: PMID:16820460 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A16820460+AND+SRC%3AMED&resultType=core&format=json
  locator: Europe PMC abstract on the commercial strains
  summary: Three commercial strains were compared after removal of both ALD6 copies
    with GPD1 overexpression. The paired strain values come from the public full-text
    table, independently of this abstract.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: 86eaae39dfc0723e50e9a53de37c9e60b5ed80755d4c9423da0f5298a891991e
  support: context_only
- evidence_id: v5-acetoin-assay-epmc
  kind: primary_source
  reference: PMID:17311582 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17311582+AND+SRC%3AMED&resultType=core&format=json
  locator: Europe PMC abstract on a comparison of yeast pyruvate decarboxylase preparations
  summary: The abstract reports acetoin comparisons between yeast preparations. It
    does not assign acetoin formation to an individual Saccharomyces cerevisiae Pdc
    isozyme with a defined substrate pair. I did not use those comparisons as native
    catalytic evidence.
  accessed_at: '2027-01-01T04:27:51.808270Z'
  snapshot_sha256: 741b3b03013a40e3f0e0bf4724c8669d3627ca09716f164b19f4a541ec374859
  support: context_only
- evidence_id: pdc2-assay-conditions
  kind: primary_source
  reference: PMID:37285346 https://doi.org/10.1371/journal.pone.0286744
  locator: Methods, promoter assays and Results, Figure 2A and legend.
  summary: The authors compared 1 kb promoter fusions to YFP in S. cerevisiae. They
    measured fluorescence by flow cytometry with 0.4 mg/L thiamine or none added.
    Each bar summarizes three independently grown samples. The figure shows means
    and standard deviations.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: ff88e178d1b18fb26ff2db31423e4bcd63d21298967934bae2fe9d8e04aa0a06
  support: supports
- evidence_id: pdc2-assay-strains
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0286744.s001 https://doi.org/10.1371/journal.pone.0286744.s001
  locator: Sheet1, A6:B9 and A60:B60, A65:B66.
  summary: The authors list DC126 for the THI2 disruption and DC143 for the THI3 disruption.
    DC235 lacks PDC2 and carries PDC1 under the ADH1 promoter. DB397 and DB398 report
    the PDC1 and PDC5 promoters, respectively. The bypass in DC235 distinguishes it
    from the other disruptions.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 1c9ff5b155c1951b0c1dfaf304b68d1d546dff3b8b5d70fe1d06d8bd4e3b9a59
  support: supports
- evidence_id: pdc2-assay-p1thi2
  kind: primary_source
  reference: PMID:37285346 https://doi.org/10.1371/journal.pone.0286744
  locator: Figure 2A, ScPDC1pr, wild type and Scthi2Δ, left axis.
  summary: Without added thiamine the PDC1 reporter gave about 1.2 million fluorescence
    units after THI2 deletion and 0.46 million in wild type. With thiamine the two
    means were closer, both below 0.8 million. These are estimates from the plot.
    The experiment does not show direct repression by Thi2.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: ff88e178d1b18fb26ff2db31423e4bcd63d21298967934bae2fe9d8e04aa0a06
  support: supports
- evidence_id: pdc2-assay-p1thi3
  kind: primary_source
  reference: PMID:37285346 https://doi.org/10.1371/journal.pone.0286744
  locator: Figure 2A, ScPDC1pr, wild type and Scthi3Δ.
  summary: The THI3 deletion gave higher mean PDC1 reporter output in both conditions.
    With thiamine the plotted means were about 1.9 million units for the deletion
    and 0.65 million for wild type. Without added thiamine the means were about 1.0
    million and 0.46 million. The figure does not report a test of these differences.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: ff88e178d1b18fb26ff2db31423e4bcd63d21298967934bae2fe9d8e04aa0a06
  support: supports
- evidence_id: pdc2-assay-p5thi2
  kind: primary_source
  reference: PMID:37285346 https://doi.org/10.1371/journal.pone.0286744
  locator: Figure 2A, ScPDC5pr, wild type and Scthi2Δ.
  summary: Without added thiamine, the PDC5 reporter mean in the THI2 deletion was
    about 1.2 million fluorescence units compared with 0.3 million in wild type. With
    thiamine both signals were near the baseline of the plot. The deletion leaves
    induction intact.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: ff88e178d1b18fb26ff2db31423e4bcd63d21298967934bae2fe9d8e04aa0a06
  support: supports
- evidence_id: pdc2-assay-p5thi3
  kind: primary_source
  reference: PMID:37285346 https://doi.org/10.1371/journal.pone.0286744
  locator: Figure 2A, ScPDC5pr, wild type and Scthi3Δ.
  summary: In the THI3 deletion, the plotted PDC5 reporter mean rose from less than
    0.1 million fluorescence units with thiamine to about 1.1 million without added
    thiamine. The corresponding wild-type mean without added thiamine was about 0.3
    million. These comparisons concern promoter output.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: ff88e178d1b18fb26ff2db31423e4bcd63d21298967934bae2fe9d8e04aa0a06
  support: supports
- evidence_id: pdc2-assay-q5
  kind: primary_source
  reference: PMID:25494835 https://pubmed.ncbi.nlm.nih.gov/25494835/
  locator: Figure 5, lower panel, 59A allelic series at 24 and 20 °C.
  summary: Within the 59A background, the PDC5 transcript signal ranked lowest with
    the original THI3 allele, higher with the S288C allele and highest after deletion.
    The approximate log2 readings were 4, 4.5 and 5.5 at 24 °C and 2.5, 3.5 and 6
    at 20 °C. These are relative expression values during fermentation.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 0677e5128f742cf9d8c2dc0c2a00427121e0e489b073f8d76485b53d505835af
  support: supports
- evidence_id: pdc2-assay-caution
  kind: primary_source
  reference: PMID:25494835 https://pubmed.ncbi.nlm.nih.gov/25494835/
  locator: Figure 5, Methods on gene expression and discussion of the 59A deletion.
  summary: The study compared the native 59A strain with a THI3 replacement and a
    deletion in that background. The authors propose that a more severe shortage of
    thiamine could account for the increase in PDC5 RNA after deletion. The experiment
    leaves this explanation open.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 0677e5128f742cf9d8c2dc0c2a00427121e0e489b073f8d76485b53d505835af
  support: supports
- evidence_id: pdc2-assay-alleles
  kind: primary_source
  reference: PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x
  locator: Page 471, left column, thi2-1 and thi3-1 comparisons, Tables 1 and 2.
  summary: PDC5 remained inducible in the thi2-1 and thi3-1 backgrounds. The authors
    describe a missense change in Thi2 and a premature stop in Thi3. The mutant RT-PCR
    data are not shown. Induction in these strains does not imply equal expression
    in deletion strains.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
- evidence_id: pdc2-assay-chip
  kind: primary_source
  reference: PMID:22404710 https://doi.org/10.1111/j.1574-6968.2012.02543.x
  locator: Figure 1a–d, PDC5 position B, and Results on Pdc2 recruitment.
  summary: The authors report that Pdc2 association with PDC5 persisted without Thi2
    or Thi3. Thi2 gave no detectable signal at the assayed PDC5 segment, although
    several THI promoters gave positive signals. The assay measures promoter association
    separately from transcription.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 84c0fe453f4ad0b4033337afbb4f67744fe840c68b982d2856a21f6a67969903
  support: supports
- evidence_id: pdc2-assay-chipconstruct
  kind: primary_source
  reference: PMID:22404710 https://doi.org/10.1111/j.1574-6968.2012.02543.x
  locator: Table 1, Figure 1c–d and legend, strains YPH500, NKC19 and NKC18.
  summary: The chromatin assay compared tagged Pdc2 in wild type and separate thi2
    and thi3 deletion strains. A second set of samples tested tagged Thi2. The PDC5
    amplicon at position B spans −418 to −371 relative to the translation start.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 84c0fe453f4ad0b4033337afbb4f67744fe840c68b982d2856a21f6a67969903
  support: supports
- evidence_id: pdc2-assay-length
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0286744.s006 https://doi.org/10.1371/journal.pone.0286744.s006
  locator: S4 Fig. A, ScPDC5pr, black and gray bars, and the article legend.
  summary: Under thiamine starvation, the 2 kb and 1 kb PDC5 reporters gave mean fluorescence
    of about 330,000 and 250,000 units, respectively. Both lengths gave a signal in
    S. cerevisiae. This panel does not compare thiamine concentrations or establish
    equal output.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: e1fd029cdb3474d4c244e722d5b67eb158fe97b3a8d48d10442efe4ec418cc71
  support: supports
- evidence_id: pdc2-assay-map
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0286744.s002 https://doi.org/10.1371/journal.pone.0286744.s002
  locator: Sheet1, rows 48–51 and 89–94, compared with S1 Table row 88.
  summary: The PDC1 and PDC5 promoter fusions are separate from DB541. DB541 places
    the S. cerevisiae PDC5 interval labeled −405 to −315 in a C. glabrata PMU1 promoter
    driving YFP. The stated interval overlaps only part of the −410 to −379 probe
    tested with isolated Pdc2.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 1dac1fea811d4e1449c7f7fbdd57c98310df2aa5e0ef10b1fef18321583d6e61
  support: supports
- evidence_id: pdc2-assay-transplant
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0286744.s005 https://doi.org/10.1371/journal.pone.0286744.s005
  locator: S3 Fig., the CgPMU1pr and 90 bp ScPDC5pr groups and their strain labels.
  summary: The short PDC5 insert gave higher mean fluorescence without added thiamine
    in C. glabrata wild type and in the Cgthi3 deletion. The response was lost in
    the Cgpdc2 deletion. The recipient promoter alone lacked the increase. These are
    measurements in the heterologous host.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: e33170a40a82d43d6b25048d41c1ec2b08fd5b306e3ae93d8ffd09a80eaf5296
  support: context_only
- evidence_id: pdc2-assay-host
  kind: primary_source
  reference: PMID:37285346 https://doi.org/10.1371/journal.pone.0286744
  locator: Figures 6B and 8A–B, ScPDC5pr in C. glabrata, and S3 Fig. legend.
  summary: The 1 kb S. cerevisiae PDC5 reporter in C. glabrata still responded after
    loss of CgThi3. Its mean without thiamine was lower than in that host’s wild type.
    The short insert in S3 Fig. showed the opposite ordering. The reporters differ
    in both promoter length and surrounding DNA.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: ff88e178d1b18fb26ff2db31423e4bcd63d21298967934bae2fe9d8e04aa0a06
  support: context_only
- evidence_id: pdc2-assay-deletion
  kind: primary_source
  reference: PMID:22404710 https://doi.org/10.1111/j.1574-6968.2012.02543.x
  locator: Figure 2, low-thiamine column, integrated lacZ constructs at −418, −390
    and −345.
  summary: The reporter values dropped from 224 to 39 to 8 on the plotted scale as
    the upstream boundary moved from −418 to −390 to −345. The internal deletion of
    −397 to −346 gave 4 compared with 278 for the long promoter. These comparisons
    do not define a minimal binding sequence.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 84c0fe453f4ad0b4033337afbb4f67744fe840c68b982d2856a21f6a67969903
  support: supports
- evidence_id: pdc2-assay-tether
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: Table 1, section 3.1 and Figure 1, Y187 and NKC25.
  summary: The experiment tethered full-length Pdc2 through the Gal4 DNA-binding domain.
    The MEL1 reporter rose at low thiamine in Y187. In the THI3 deletion strain NKC25,
    output stayed close to the high-thiamine level in both conditions. The bars are
    means of two independent experiments.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
- evidence_id: pdc2-assay-twohybrid
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: Table 1 and Figure 2, the two-hybrid comparison and controls.
  summary: The authors fused Thi3 to the Gal4 DNA-binding domain and Pdc2 to the activation
    domain. The pair gave a stronger signal at low thiamine. The Thi3 fusion with
    the empty partner gave little signal. Intrinsic activation by Pdc2 can contribute
    to the readout.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
- evidence_id: pdc2-assay-pull
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: Section 3.2 and Figure 3, Ni-NTA control and the wild-type and N488D lanes.
  summary: Tagged Thi3 retained labeled Pdc2 residues 407–925. Recovery with wild-type
    Thi3 fell when thiamine diphosphate and magnesium were added together. The N488D
    comparison did not show this loss. The assay tests an isolated fragment and does
    not separate the two additions.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
- evidence_id: pdc2-assay-distinguish
  kind: primary_source
  reference: PMID:37285346 https://doi.org/10.1371/journal.pone.0286744
  locator: Figure 2A and interpretation immediately below the panel.
  summary: Both PDC promoters retained activity after THI3 deletion. The authors suggest
    competition between complexes that contain Pdc2. The reporter comparison does
    not establish the composition of a promoter-bound complex.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: ff88e178d1b18fb26ff2db31423e4bcd63d21298967934bae2fe9d8e04aa0a06
  support: supports
- evidence_id: pdc2-assay-t2
  kind: database
  reference: UniProtKB:P38141 https://www.uniprot.org/uniprotkb/P38141/entry
  locator: Reviewed S288C entry, results[0], genes, organism and GeneID cross-reference.
  summary: THI2 maps to YBR240C and GeneID 852542 in the S288C reference. This identifies
    the regulator separately from the strain-specific deletions and fusion proteins.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 4795d42da3221bcbec107912f83c5bd864fa7a28bb54b662485dc316579528d9
  support: supports
- evidence_id: pdc2-assay-t3
  kind: database
  reference: UniProtKB:Q07471 https://www.uniprot.org/uniprotkb/Q07471/entry
  locator: Reviewed S288C entry, results[0], genes, organism and GeneID cross-reference.
  summary: THI3 maps to YDL080C and GeneID 851479 in the S288C reference. This identifies
    the regulator separately from the strain-specific deletions and fusion proteins.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 2f6b0763cfdd3497862c82ba11049beaca2ebec9d4e4261389a27e2cdb07a3c2
  support: supports
- evidence_id: pdc2-assay-p2
  kind: database
  reference: UniProtKB:P32896 https://www.uniprot.org/uniprotkb/P32896/entry
  locator: Reviewed S288C entry, results[0], genes, organism and GeneID cross-reference.
  summary: PDC2 maps to YDR081C and GeneID 851654 in the S288C reference. This identifies
    the regulator separately from the strain-specific deletions and fusion proteins.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 0cd4dcd4a72049fc020f64697999470f53577afa69d7037ea3fed9950f4e866e
  support: supports
- evidence_id: pdc2-assay-p1
  kind: database
  reference: Entrez:850733 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=850733&rettype=xml
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag and SGD cross-reference.
  summary: The S288C PDC1 gene is YLR044C, GeneID 850733. Its reference identity does
    not specify the length or context of an upstream reporter.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 12d42fcc4a9ccad87fd85abe73457704849a8513d58238ec519b1432b26c1416
  support: supports
- evidence_id: pdc2-assay-p5
  kind: database
  reference: Entrez:850825 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=850825&rettype=xml
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag and SGD cross-reference.
  summary: The S288C PDC5 gene is YLR134W, GeneID 850825. Its reference identity does
    not specify the length or context of an upstream reporter.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 26ba0e9f04828c4d650df2c399f4ea9d9fc41685b1ff3a1339fb39db6f4cfcfb
  support: supports
- evidence_id: pdc2-assay-kubota
  kind: primary_source
  reference: PMID:42388010 https://pubmed.ncbi.nlm.nih.gov/42388010/
  locator: Europe PMC MED record, abstract, PDC1 deletion, additional PDC2 and the
    C-terminal truncation.
  summary: The authors report sensitivity to 2-deoxyglucose after PDC1 deletion. Additional
    PDC2 suppressed the growth phenotype and truncating a C-terminal region removed
    the suppression. The abstract reports a change in overall decarboxylase activity.
    It gives no measurement of acetoin formation by a particular isozyme.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: a4211552d0aed04cfed5d94118ddee8b33e287b4dc85824439d7cba6ebaf39c0
  support: context_only
- evidence_id: pdc2-assay-wine
  kind: primary_source
  reference: PMID:28324615 https://pubmed.ncbi.nlm.nih.gov/28324615/
  locator: PMC5360750, Tables 1–3 and discussion of possible secondary products.
  summary: The study measured fermentation endpoints in yeast with partial PDC2 deletions.
    The authors discuss acetoin and 2,3-butanediol as possible products accounting
    for carbon. The fermentation tables do not report measured concentrations of acetoin.
  accessed_at: '2027-01-01T12:01:17.168961Z'
  snapshot_sha256: 4a6553add7064a5a4abbf388292c9064ac25a3ffdb34af35d12cfc8098c71d03
  support: context_only
- evidence_id: bdh1-oxidation-identity
  kind: database
  reference: UniProtKB:P39714 https://rest.uniprot.org/uniprotkb/P39714.json
  locator: UniProtKB P39714, /genes/0, /organism and /comments/0/texts/0.
  summary: The reviewed S288C entry identifies BDH1 as YAL060W. Its function statement
    assigns R-acetoin formation from the R,R-diol and S-acetoin formation from the
    meso-diol. Both assignments cite the same yeast study.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 08cb20416587c37d81ffc1a2709c50fb680478dfc5c188017abdf106d56f8095
  support: supports
- evidence_id: bdh1-oxidation-preparation
  kind: primary_source
  reference: PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/
  locator: Europe PMC MED 10938079, abstract, expression, purification and gas-liquid
    chromatography.
  summary: The authors overexpressed YAL060W and purified its homodimeric product.
    They used gas chromatography to identify the stereoisomers. The abstract does
    not establish identity of the complete assay sequence with the S288C reference.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: a94481ec252a0288b0207d4f3734ff5e5661552628eb73d88e489fffb7046303
  support: supports
- evidence_id: bdh1-oxidation-rr
  kind: primary_source
  reference: PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/
  locator: Europe PMC MED 10938079, abstract, first diol in the NAD-dependent oxidation
    comparison.
  summary: The purified YAL060W enzyme converted (2R,3R)-2,3-butanediol to (3R)-acetoin
    with NAD⁺. The authors report a Michaelis constant of 14 mM and a turnover number
    of 78,000 per minute for this diol.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: a94481ec252a0288b0207d4f3734ff5e5661552628eb73d88e489fffb7046303
  support: supports
- evidence_id: bdh1-oxidation-meso
  kind: primary_source
  reference: PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/
  locator: Europe PMC MED 10938079, abstract, second diol in the NAD-dependent oxidation
    comparison.
  summary: The purified YAL060W enzyme converted meso-2,3-butanediol to (3S)-acetoin
    with NAD⁺. The authors report a Michaelis constant of 65 mM and a turnover number
    of 46,000 per minute for the meso-diol.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: a94481ec252a0288b0207d4f3734ff5e5661552628eb73d88e489fffb7046303
  support: supports
- evidence_id: bdh1-oxidation-stop
  kind: primary_source
  reference: PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/
  locator: Europe PMC MED 10938079, abstract, coenzymes and further oxidation.
  summary: The authors report oxidation with NAD⁺ and no substitution by NADP⁺. The
    enzyme did not further oxidize either acetoin to diacetyl in these assays.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: a94481ec252a0288b0207d4f3734ff5e5661552628eb73d88e489fffb7046303
  support: supports
- evidence_id: bdh1-oxidation-growth
  kind: primary_source
  reference: PMID:10938079 https://pubmed.ncbi.nlm.nih.gov/10938079/
  locator: Europe PMC MED 10938079, abstract, growth on 2,3-butanediol and disruption
    of YAL060W.
  summary: The strain lacking YAL060W still grew on 2,3-butanediol but reached a lower
    cell density than wild type. The growth measurement does not distinguish the diol
    stereoisomers or trace their conversion to acetoin.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: a94481ec252a0288b0207d4f3734ff5e5661552628eb73d88e489fffb7046303
  support: context_only
- evidence_id: bdh1-oxidation-induction
  kind: primary_source
  reference: PMID:11306064 https://pubmed.ncbi.nlm.nih.gov/11306064/
  locator: Europe PMC MED 11306064, abstract, substrate preference, activity and growth
    on individual carbon sources.
  summary: González et al. report the highest oxidation activity with the R,R-diol
    and a 3.6-fold rise in dehydrogenase activity in yeast grown on 2,3-butanediol.
    Disruption of YAL060W still allowed growth on either 2,3-butanediol or acetoin.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: f53b0a589e4abeca4203d89764877a1269dc7ca6bcb35c0fe95134be26cfac7a
  support: context_only
- evidence_id: bdh1-oxidation-earlier
  kind: primary_source
  reference: PMID:2222122 https://pubmed.ncbi.nlm.nih.gov/2222122/
  locator: Europe PMC MED 2222122, abstract, stereoselectivity, gas chromatography
    and molecular mass estimates.
  summary: Heidlas and Tressl found that a purified yeast enzyme oxidized the alcohol
    at an R center with either configuration at the other center. They describe four
    35 kDa subunits. This preparation cannot be identified with the YAL060W dimer
    on stereochemistry alone.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: fe3111a3cb3d1546d34e51608e9c3fa339797512e11c323de7ea1dd09f17eb2e
  support: context_only
- evidence_id: bdh1-oxidation-separate
  kind: primary_source
  reference: PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render
  locator: Calam et al., pp. 1708–1709, protein purification and diol oxidation, and
    p. 1714, oxidation of vicinal diols.
  summary: The authors distinguish purified Bdh1p from a tagged enzyme and a fusion.
    With NAD⁺ regeneration they report R-acetoin from the R,R-diol. They do not show
    the chromatogram for this oxidation. Figure 1A instead follows reduction of diacetyl.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: e968d320a0bfcaaefc686ec4feb8c9d0375871038f0b8f0fd5571e37a4e6d559
  support: supports
- evidence_id: bdh1-oxidation-standards
  kind: primary_source
  reference: PMID:26729717 https://europepmc.org/articles/PMC4784035?pdf=render
  locator: Calam et al., p. 1711, identification of the stereoisomeric forms, opening
    comparison.
  summary: The authors assigned stereoisomers by comparing retention times with pure
    diols and using the products of diol oxidation. They identify R-acetoin from the
    R,R-diol and S-acetoin from the meso-diol. The latter assignment appears in the
    text.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: e968d320a0bfcaaefc686ec4feb8c9d0375871038f0b8f0fd5571e37a4e6d559
  support: supports
- evidence_id: bdh1-oxidation-gel
  kind: primary_source
  reference: DOI:10.1128/aem.01521-09 https://europepmc.org/articles/PMC2813008?pdf=render
  locator: González et al., pp. 671–672, enzyme staining, Figure 1A–B and Results
    on FY834 during growth.
  summary: The Bdh1 activity band was stronger at G4 and G5 than at G1. The Figure
    1 legend names the R,R-diol and NAD⁺. The general staining method describes a
    mixture of diols. The gel shows the change in extract activity without resolving
    the acetoin product.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 2bf6b09a78a98ce1245896ca4bcc95f2097a8d81ce16b7d1f6cb50fdc8e08bf4
  support: context_only
- evidence_id: bdh1-oxidation-process
  kind: database
  reference: GO:0045151 https://amigo.geneontology.org/amigo/term/GO:0045151
  locator: GO:0045151, rdfs:label and IAO:0000115.
  summary: The process covers reactions that form acetoin. Its definition does not
    specify the starting substrate or the direction of net metabolic flux in any strain.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 91f94b78961154f9dffae5c7e074a6a16873401f94e7ecb1ab12b4cbddee0f14
  support: supports
- evidence_id: bdh1-oxidation-stereo
  kind: database
  reference: CHEBI:15686 https://www.ebi.ac.uk/chebi/CHEBI%3A15686
  locator: ChEBI 255, CHEBI:15686 and CHEBI:15687, parent CHEBI:15688, and CHEBI:16982
    and CHEBI:75460, definitions and InChIKeys.
  summary: R- and S-acetoin have distinct stereochemical identifiers under the acetoin
    parent. The R,R and meso forms of 2,3-butanediol also have different identifiers.
    Each pair shares one molecular formula.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 0ffdcf6d31ac8d0ab319af304bb36227f31b9910255ac1426a6978bf0d46f346
  support: supports
- evidence_id: bdh1-oxidation-rr-equation
  kind: database
  reference: RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:24341, rh:equation, rh:status, rh:substrates, rh:products
    and rh:citation.
  summary: The approved equation is (R,R)-butane-2,3-diol + NAD(+) => (R)-acetoin
    + NADH + H(+). Rhea cites PMID 10938079 for this direction.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-oxidation-rr-diol
  kind: database
  reference: RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:24341 rh:substrates rh:24340_L, rh:contains1 rh:Participant_24340_compound_4177,
    rh:compound rh:Compound_4177, rh:accession.
  summary: The oxidation of (R,R)-butane-2,3-diol uses (R,R)-butane-2,3-diol (CHEBI:16982)
    with coefficient one.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-oxidation-rr-nad
  kind: database
  reference: RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:24341 rh:substrates rh:24340_L, rh:contains1 rh:Participant_24340_compound_3484,
    rh:compound rh:Compound_3484, rh:accession.
  summary: The oxidation of (R,R)-butane-2,3-diol uses NAD(1-) (CHEBI:57540) with
    coefficient one.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-oxidation-rr-product
  kind: database
  reference: RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:24341 rh:products rh:24340_R, rh:contains1 rh:Participant_24340_compound_3960,
    rh:compound rh:Compound_3960, rh:accession.
  summary: The oxidation of (R,R)-butane-2,3-diol releases (R)-acetoin (CHEBI:15686)
    with coefficient one.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-oxidation-rr-nadh
  kind: database
  reference: RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:24341 rh:products rh:24340_R, rh:contains1 rh:Participant_24340_compound_1650,
    rh:compound rh:Compound_1650, rh:accession.
  summary: The oxidation of (R,R)-butane-2,3-diol releases NADH(2-) (CHEBI:57945)
    with coefficient one.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-oxidation-rr-proton
  kind: database
  reference: RHEA:24341 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:24341 rh:products rh:24340_R, rh:contains1 rh:Participant_24340_compound_3249,
    rh:compound rh:Compound_3249, rh:accession.
  summary: The oxidation of (R,R)-butane-2,3-diol releases a hydron (CHEBI:15378)
    with coefficient one.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-oxidation-meso-equation
  kind: database
  reference: RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:75420, rh:equation, rh:status, rh:substrates, rh:products
    and rh:citation.
  summary: The approved equation is (R,S)-butane-2,3-diol + NAD(+) => (S)-acetoin
    + NADH + H(+). Rhea cites PMID 10938079 for this direction.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-oxidation-meso-diol
  kind: database
  reference: RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:75420 rh:substrates rh:75419_L, rh:contains1 rh:Participant_75419_compound_18517,
    rh:compound rh:Compound_18517, rh:accession.
  summary: The oxidation of meso-butane-2,3-diol uses meso-butane-2,3-diol (CHEBI:75460)
    with coefficient one.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-oxidation-meso-nad
  kind: database
  reference: RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:75420 rh:substrates rh:75419_L, rh:contains1 rh:Participant_75419_compound_3484,
    rh:compound rh:Compound_3484, rh:accession.
  summary: The oxidation of meso-butane-2,3-diol uses NAD(1-) (CHEBI:57540) with coefficient
    one.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-oxidation-meso-product
  kind: database
  reference: RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:75420 rh:products rh:75419_R, rh:contains1 rh:Participant_75419_compound_2074,
    rh:compound rh:Compound_2074, rh:accession.
  summary: The oxidation of meso-butane-2,3-diol releases (S)-acetoin (CHEBI:15687)
    with coefficient one.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-oxidation-meso-nadh
  kind: database
  reference: RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:75420 rh:products rh:75419_R, rh:contains1 rh:Participant_75419_compound_1650,
    rh:compound rh:Compound_1650, rh:accession.
  summary: The oxidation of meso-butane-2,3-diol releases NADH(2-) (CHEBI:57945) with
    coefficient one.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-oxidation-meso-proton
  kind: database
  reference: RHEA:75420 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:75420 rh:products rh:75419_R, rh:contains1 rh:Participant_75419_compound_3249,
    rh:compound rh:Compound_3249, rh:accession.
  summary: The oxidation of meso-butane-2,3-diol releases a hydron (CHEBI:15378) with
    coefficient one.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-stoichiometry-22902
  kind: database
  reference: RHEA:22902 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:22902, substrates and products on 22900_R and 22900_L,
    rh:contains1, rh:compound and rh:accession for Compound_5157, Compound_1650, Compound_3249,
    Compound_3960, Compound_3484.
  summary: One diacetyl, one NADH and one hydron yield one R-acetoin and one NAD⁺.
    The diacetyl reduction adds a source of the same enantiomer produced by oxidation
    of the R,R-diol.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-stoichiometry-24342
  kind: database
  reference: RHEA:24342 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:24342, substrates and products on 24340_R and 24340_L,
    rh:contains1, rh:compound and rh:accession for Compound_3960, Compound_1650, Compound_3249,
    Compound_4177, Compound_3484.
  summary: One R-acetoin, one NADH and one hydron yield one R,R-diol and one NAD⁺.
    Each coefficient matches the reverse role in RHEA:24341.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-stoichiometry-75421
  kind: database
  reference: RHEA:75421 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:75421, substrates and products on 75419_R and 75419_L,
    rh:contains1, rh:compound and rh:accession for Compound_2074, Compound_1650, Compound_3249,
    Compound_18517, Compound_3484.
  summary: One S-acetoin, one NADH and one hydron yield one meso-diol and one NAD⁺.
    The oxidizing direction in RHEA:75420 gives S-acetoin.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: bdh1-stoichiometry-35609
  kind: database
  reference: RHEA:35609 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, rh:35609, substrates and products on 35607_R and 35607_L,
    rh:contains1, rh:compound and rh:accession for Compound_5157, Compound_3438, Compound_3249,
    Compound_1221, Compound_5188.
  summary: One diacetyl, one NADPH and one hydron yield one acetoin and one NADP⁺.
    The product is CHEBI:15688. The equation leaves its configuration unspecified.
  accessed_at: '2027-01-01T15:27:51.843787Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: acetoin-site-forms
  kind: primary_source
  reference: PMID:1807827 https://doi.org/10.1007/bf00317064
  locator: Europe PMC MED abstract, duplication in the glucose-fermenting revertants
    and the requirement for PDC5.
  summary: A second PDC6 copy came under the PDC1 promoter in spontaneous revertants
    of the double deletion. The fusion strains needed functional PDC5 for normal growth
    and high decarboxylase activity. The authors report higher PDC5 expression than
    in the PDC1 wild type.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: ddce66b1a41c410ea0037c17572c44ddeed5b1fe275fbf2e55e70f62ef27aab3
  support: supports
- evidence_id: acetoin-site-control
  kind: primary_source
  reference: PMID:1807827 https://doi.org/10.1007/bf00317064
  locator: Europe PMC MED abstract, final comparison of explanations for PDC5 expression.
  summary: The authors leave two explanations open. The fusion protein could differ
    functionally from Pdc1, or the fusion gene could simply give less protein.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: ddce66b1a41c410ea0037c17572c44ddeed5b1fe275fbf2e55e70f62ef27aab3
  support: supports
- evidence_id: acetoin-site-hybrid
  kind: primary_source
  reference: PMID:8448127 https://doi.org/10.1021/bi00061a031
  locator: Truncated MED abstract, first three sentences on cysteine content and steady-state
    kinetics.
  summary: The Pdc1 preparation had cysteines at positions 69, 152, 221 and 222. The
    PDC1–PDC6 fusion retained only Cys221. Activation by pyruvamide was similar for
    both proteins. This comparison used a fusion and a substrate analogue.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: ca5100dcad89f69883c81bbd9b9a6197a39150b17f6976d8ab03f3d869a78271
  support: supports
- evidence_id: acetoin-site-p1
  kind: database
  reference: UniProtKB:P06169 https://rest.uniprot.org/uniprotkb/P06169.json
  locator: P06169 version 247, sequence.value, residues 1–563 and features of type
    Binding site for pyruvate.
  summary: Pdc1 has Asp28, Tyr157, Val158, Met187, Cys221, Cys222, Arg224, Asp226
    and Glu477. The pyruvate features at 157 and 224 cite the study of the pyruvamide
    complex. Its four cysteines are at 69, 152, 221 and 222.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 6a765792cf66f2a77144dc6b626f1288713e34130b08cc9f37ae44abfe03711e
  support: supports
- evidence_id: acetoin-site-p5
  kind: database
  reference: UniProtKB:P16467 https://rest.uniprot.org/uniprotkb/P16467.json
  locator: P16467 version 218, sequence.value and pyruvate binding features. Global
    BLOSUM62 alignment to P06169 with gap costs 10 and 0.5.
  summary: Pdc5 matches Pdc1 at 495 of 563 positions without gaps. It retains Tyr157
    and Arg224 but has Thr158, Leu187 and Ala222. Its cysteines occur at 19, 69, 152
    and 221. The pyruvate features at 157 and 224 cite P06169 by similarity.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: a085fb4745c107746a7656f3bbf6bee06e39d581674714dc6fb591510c8304d7
  support: supports
- evidence_id: acetoin-site-p6
  kind: database
  reference: UniProtKB:P26263 https://rest.uniprot.org/uniprotkb/P26263.json
  locator: P26263 version 211, sequence.value and pyruvate binding features. Global
    BLOSUM62 alignment to P06169 with gap costs 10 and 0.5.
  summary: Pdc6 matches Pdc1 at 473 of 563 positions without gaps. It has Phe157,
    Ile158, Leu187, Ala222, Arg224 and Asn226. Its only cysteine is Cys221. The pyruvate
    annotations cover positions 28, 115 and 477 by similarity to P06169.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 1fefd05cceb2443f3712bd642fb9b704f3197af28473b5dd6769724cd1886963
  support: supports
- evidence_id: acetoin-site-reference
  kind: database
  reference: UniProtKB:P06169 https://rest.uniprot.org/uniprotkb/P06169.json
  locator: P06169 version 247, sequence.value. Compare positions 27, 28, 73, 114,
    115, 292, 388, 413, 415, 476, 477 and 480 to P16467 and P26263.
  summary: All three yeast sequences agree at the 12 positions within 5 Å of catalytic
    pyruvate in at least one 2VK1 site. The reference proteins have Asp28, whereas
    2VK1 has Ala28. The ligand in that comparison is pyruvate, so the result does
    not locate a second aldehyde.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 6a765792cf66f2a77144dc6b626f1288713e34130b08cc9f37ae44abfe03711e
  support: supports
- evidence_id: acetoin-site-cat
  kind: database
  reference: DOI:10.2210/pdb2vk1/pdb https://doi.org/10.2210/pdb2vk1/pdb
  locator: 2VK1, _atom_site, chains A–D, PYR 602. Union of protein positions within
    5 Å of any ligand heavy atom across both subunits of each site.
  summary: Each catalytic pyruvate lies near residues from two subunits. Across all
    four sites the positions are 27, 28, 73, 114, 115, 292, 388, 413, 415, 476, 477
    and 480. The count ranges from 11 to 12 per site. The model contains the D28A
    substitution.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
- evidence_id: acetoin-site-reg
  kind: database
  reference: DOI:10.2210/pdb2vk1/pdb https://doi.org/10.2210/pdb2vk1/pdb
  locator: 2VK1, _atom_site, chains A–D, PYR 603. Minimum heavy-atom distance to each
    protein position in the deposited coordinates.
  summary: Each regulatory pyruvate has the same 11 protein positions within 5 Å.
    They are 92, 221, 225, 286–288, 309–312 and 326. The closest atom of Tyr157 is
    more than 11 Å from this ligand in each chain.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
- evidence_id: acetoin-site-alt
  kind: database
  reference: DOI:10.2210/pdb2vk8/pdb https://doi.org/10.2210/pdb2vk8/pdb
  locator: 2VK8, _atom_site and _entity, chains A–D, 2OP 1566. Same 5 Å heavy-atom
    comparison as for PYR 603 in 2VK1.
  summary: The E477Q structure gives the same 11 nearby positions as the regulatory
    ligand in D28A. The deposit calls 2OP a hydroxy acid. The authors interpret the
    density as a pyruvate adduct. The agreement here concerns nearby residues.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: supports
- evidence_id: acetoin-site-reg5
  kind: database
  reference: UniProtKB:P16467 https://rest.uniprot.org/uniprotkb/P16467.json
  locator: P16467 version 218, sequence.value, positions 92, 221, 225, 286–288, 309–312
    and 326 aligned to P06169.
  summary: Pdc5 matches Pdc1 at all 11 positions around PYR 603 in 2VK1. A wider comparison
    includes a difference at position 285, where Pdc5 has isoleucine and Pdc1 has
    valine.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: a085fb4745c107746a7656f3bbf6bee06e39d581674714dc6fb591510c8304d7
  support: supports
- evidence_id: acetoin-site-reg6
  kind: database
  reference: UniProtKB:P26263 https://rest.uniprot.org/uniprotkb/P26263.json
  locator: P26263 version 211, sequence.value, positions 92, 221, 225, 286–288, 309–312
    and 326 aligned to P06169.
  summary: Pdc6 matches Pdc1 at all 11 positions around PYR 603 in 2VK1, including
    Cys221 and His310. Phe157 in Pdc6 lacks the phenolic oxygen of the tyrosine at
    that position in the brewery model.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 1fefd05cceb2443f3712bd642fb9b704f3197af28473b5dd6769724cd1886963
  support: supports
- evidence_id: acetoin-site-analog
  kind: database
  reference: DOI:10.2210/pdb1qpb/pdb https://doi.org/10.2210/pdb1qpb/pdb
  locator: 1QPB, _atom_site, author chain A, PYM 602 O1 and N1, Tyr157 OH, Arg224
    O and Cys221 SG.
  summary: The oxygen of Tyr157 lies 2.78 Å from pyruvamide O1. The backbone oxygen
    of Arg224 lies 3.10 Å from N1. The nearest pyruvamide atom to the sulfur of Cys221
    is 9.31 Å away. The model comes from S. pastorianus.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: a6039180bd0a7a3c60ad4b906b59bfa52454d58afc5d818792147368c0d8b101
  support: supports
- evidence_id: acetoin-site-sites
  kind: database
  reference: DOI:10.2210/pdb1qpb/pdb https://doi.org/10.2210/pdb1qpb/pdb
  locator: 1QPB, _atom_site, PYM 602 in author chains A and B, and chain A TPP 600.
    Distances use deposited heavy atoms.
  summary: The chain A pyruvamide has eight nearby positions within 5 Å, including
    157, 158, 187 and 226. The other pyruvamide, assigned to chain B, lies near the
    cofactor. Its methyl carbon is 3.87 Å from chain A ThDP C2.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: a6039180bd0a7a3c60ad4b906b59bfa52454d58afc5d818792147368c0d8b101
  support: supports
- evidence_id: acetoin-site-paper
  kind: primary_source
  reference: PMID:10651824 https://doi.org/10.1046/j.1432-1327.2000.01070.x
  locator: Lu et al., p. 864, description of Figure 2b and the second pyruvamide site.
  summary: The authors place the second pyruvamide between domains of the closed subunit.
    They assign contacts to the Tyr157 side chain and the Arg224 backbone and distinguish
    this pocket from Cys221.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 314207e7f508e3a27a00abb5922b9af2489adb786f5063b4cbcc94d0df8bba7f
  support: supports
- evidence_id: acetoin-site-state
  kind: primary_source
  reference: PMID:19246454 https://doi.org/10.1074/jbc.M806228200
  locator: Results, Regulatory Site, and Figure 4, comparison of the two Saccharomyces
    variants with the Kluyveromyces complex.
  summary: The authors consider both covalent and noncovalent substrate binding near
    Cys221 in the yeast variants. The 5 Å residue list printed in that section describes
    the phosphonate complex of K. lactis.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 06182d62588fcfae1d3c878b066c8b5772e5758b7152e157834af161e89f1586
  support: supports
- evidence_id: acetoin-site-rates
  kind: primary_source
  reference: PMID:28170226 https://pubmed.ncbi.nlm.nih.gov/28170226/
  locator: MED abstract, variant series including C221A/C222A and interpretation of
    the kinetic measurements.
  summary: The substitutions changed the kinetics without eliminating activation in
    that study. The authors assign the covalent interaction a role in the speed of
    activation.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 87dc764509a165e7354d39558120a8f7366372ccffd6dd97e5e1808efa5a8107
  support: supports
- evidence_id: acetoin-site-assay
  kind: primary_source
  reference: PMID:8257682 https://doi.org/10.1021/bi00212a012
  locator: Experimental Procedures and Figure 1, pp. 13473–13475, acetaldehyde series
    and effector comparison.
  summary: The authors compared acetoin formation with and without pyruvamide in a
    brewery mixture and the separated α₄ fraction. Neither preparation identifies
    an S288C isozyme.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 93b748a37dff257c3aa4851ac1d9f5cd848aa16de09d7ca1d68b0599244e7dad
  support: supports
- evidence_id: acetoin-site-omission
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: Printed p. 7372, Results on omission of pyruvate in the recombinant series.
  summary: The authors report no measurable acetoin without pyruvate for the recombinant
    wild type, D28A and E477Q. A substrate site conserved across isozymes cannot replace
    this control.
  accessed_at: '2027-01-01T23:44:34.103023Z'
  snapshot_sha256: 2678182e685e669ded8624acb4222489c2c7fe2eddc12205e954d1cd7bc3c210
  support: supports
- evidence_id: acetoin-site-strains
  kind: primary_source
  reference: PMID:22904058 https://doi.org/10.1128/AEM.01675-12
  locator: Tables 1 and 4 on pp. 7539 and 7543, then Table 5 and the Figure 4 legend
    on p. 7545.
  summary: Table 1 assigns IMZ030 to PDC1 and IMZ031 to PDC6. The pyruvate rows in
    Table 4 and the strain labels in Table 5 agree. The Figure 4 legend reverses these
    labels for ketoisocaproate. I used the strain and pyruvate tables for the acetoin
    record.
  snapshot_sha256: 5f7829f14a79f652d43ec10a4fd6ad1f8cf5c5a1367232276bc31c80de8c2247
  support: supports
  accessed_at: '2027-01-01T23:44:34.103023Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The record has 54 participants, 16 reactions, 199 edges including 38 predictions
    and 126 references. The PDC1, PDC5 and PDC6 mappings agree with their S288C protein
    records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - acetoin-profile-pdc6-soluble
  - acetoin-profile-design
  - acetoin-profile-release
  - acetoin-profile-supernatant
  - acetoin-profile-ratio
  - acetoin-profile-classification
  - acetoin-profile-pdc1-soluble
  - acetoin-profile-group
  - acetoin-profile-depleted
  - acetoin-profile-pdc5-soluble
  - acetoin-profile-marker
  - acetoin-profile-identity
  - acetoin-profile-dispersion
  - acetoin-profile-marker-list
  - acetoin-profile-linked-pools
  - acetoin-profile-raw-isozymes
  - acetoin-profile-six-profiles
  - acetoin-profile-classification-method
  - acetoin-profile-fraction-control
  - acetoin-profile-third-table
  - acetoin-profile-precision
  - acetoin-profile-whole-cell
  - pdc-cycle-prep
  - pdc-cycle-lineage
  - pdc-cycle-assay
  - pdc-cycle-hill
  - pdc-cycle-route
  - pdc-cycle-nmr
  - pdc-cycle-quench
  - pdc-cycle-reverse
  - pdc-cycle-identity
  - pdc-cycle-balance
  - pdc-cycle-site
  - pdc-cycle-d28
  - pdc-cycle-e477
  - pdc-cycle-early
  - pdc-cycle-late
  - pdc-cycle-kin
  - pdc-cycle-pur1
  - pdc-cycle-ext1
  - pdc-cycle-pur5
  - pdc-cycle-ext5
  - pdc-cycle-pur6
  - pdc-cycle-ext6
  - pdc-cycle-pyr
  - pdc-cycle-hyd
  - pdc-cycle-ald
  - pdc-cycle-gas
  - pdc-cycle-mixed-variants
  - pdc-cycle-different-product
  - pdc-cycle-two-readouts
  - pdc-cycle-order
  - pdc-cycle-histidine
  - acetoin-control-construct
  - acetoin-control-d28prep
  - acetoin-control-assays
  - acetoin-control-omission
  - acetoin-control-sensitivity
  - acetoin-control-lag
  - acetoin-control-wtKm
  - acetoin-control-e477response
  - acetoin-control-e477cd
  - acetoin-control-d28a
  - acetoin-control-inhibition
  - acetoin-control-d28n
  - acetoin-control-contrast
  - acetoin-control-standard
  - acetoin-control-chiral
  - acetoin-control-partition
  - acetoin-control-companion
  - acetoin-control-abstract
  - acetoin-pool-branch
  - acetoin-pool-start
  - acetoin-pool-dprep
  - acetoin-pool-eprep
  - acetoin-pool-ident
  - acetoin-pool-dgc
  - acetoin-pool-egc
  - acetoin-pool-split
  - acetoin-pool-heat
  - acetoin-pool-loss
  - acetoin-pool-diol
  - acetoin-pool-drain
  - acetoin-pool-alternative
  - acetoin-pool-wine
  - acetoin-aldehyde-single
  - acetoin-aldehyde-kinetics
  - acetoin-aldehyde-forms
  - acetoin-aldehyde-alpha
  - acetoin-aldehyde-coupling
  - acetoin-aldehyde-label
  - acetoin-aldehyde-cleavage
  - acetoin-aldehyde-solvent
  - acetoin-aldehyde-sum
  - acetoin-aldehyde-boundary
  - acetoin-aldehyde-abstract
  - acetoin-aldehyde-thesis
  - acetoin-bdh1-gene
  - acetoin-bdh1-master
  - acetoin-bdh1-enzyme
  - acetoin-bdh1-pair
  - acetoin-bdh1-reverse
  - acetoin-bdh1-prep
  - acetoin-bdh1-rates
  - acetoin-bdh1-product
  - acetoin-bdh1-spike
  - acetoin-bdh1-filtrate
  - acetoin-bdh1-profile
  - acetoin-bdh1-residual
  - acetoin-bdh1-ratio
  - acetoin-bdh1-stereo
  - acetoin-bdh1-diols
  - acetoin-bdh1-formation
  - acetoin-bdh1-disubstrates
  - acetoin-bdh1-diproducts
  - acetoin-bdh1-rrsubstrates
  - acetoin-bdh1-rrproducts
  - acetoin-bdh1-mesosubstrates
  - acetoin-bdh1-mesoproducts
  - acetoin-tracer-lot
  - acetoin-tracer-control
  - acetoin-tracer-fragments
  - acetoin-tracer-inference
  - acetoin-tracer-workup
  - acetoin-tracer-yield
  - acetoin-tracer-series
  - acetoin-tracer-bound
  - acetoin-tracer-attack
  - acetoin-tracer-purity
  - acetoin-tracer-release
  - acetoin-tracer-assay
  - acetoin-tracer-ratio
  - acetoin-tracer-aging
  - acetoin-tracer-protease
  - acetoin-tracer-proxy
  - acetoin-tracer-recovery
  - acetoin-tracer-rounding
  - acetoin-tracer-volumes
  - acetoin-tracer-axes
  - acetoin-tracer-index
  - ara1-gene
  - ara1-prep
  - ara1-gc
  - ara1-cofactor
  - ara1-reverse
  - ara1-kinetics
  - ara1-uncertain
  - ara1-purified
  - ara1-control
  - ara1-fy
  - ara1-meso
  - ara1-ss
  - ara1-other
  - ara1-inp
  - ara1-out
  - ara1-diols
  - acetolactate-setup
  - acetolactate-time
  - acetolactate-sign
  - acetolactate-amount
  - acetolactate-other
  - acetolactate-branch
  - acetolactate-comparison
  - acetolactate-axis
  - acetolactate-stoich
  - acetolactate-acetoin
  - acetolactate-stereo
  - acetolactate-pyr
  - acetolactate-proton
  - acetolactate-product
  - acetolactate-co2
  - acetolactate-f1
  - acetolactate-f4
  - acetolactate-f7
  - ilv-cat
  - ilv-reg
  - ilv-locus
  - oye-diacetyl-oye2
  - oye-diacetyl-oye3
  - oye-diacetyl-flavin
  - bdh-balance-gene1
  - bdh-balance-gene2
  - bdh-balance-protein
  - bdh-balance-curve
  - pdc-activity-match1
  - pdc-activity-match5
  - pdc-activity-match6
  - v5-acetoin-ald
  - v5-acetoin-gpd
  - v5-acetoin-context
  - v5-acetoin-compare
  - pdc2-assay-t2
  - pdc2-assay-t3
  - pdc2-assay-p2
  - pdc2-assay-p1
  - pdc2-assay-p5
  - pdc2-assay-conditions
  - pdc2-assay-strains
  - source-bindings
  - bdh1-oxidation-rr-equation
  - bdh1-oxidation-rr-diol
  - bdh1-oxidation-rr-nad
  - bdh1-oxidation-rr-product
  - bdh1-oxidation-rr-nadh
  - bdh1-oxidation-rr-proton
  - bdh1-oxidation-meso-equation
  - bdh1-oxidation-meso-diol
  - bdh1-oxidation-meso-nad
  - bdh1-oxidation-meso-product
  - bdh1-oxidation-meso-nadh
  - bdh1-oxidation-meso-proton
  - bdh1-stoichiometry-22902
  - bdh1-stoichiometry-24342
  - bdh1-stoichiometry-75421
  - bdh1-stoichiometry-35609
  - acetoin-site-forms
  - acetoin-site-control
  - acetoin-site-hybrid
  - acetoin-site-p1
  - acetoin-site-p5
  - acetoin-site-p6
  - acetoin-site-strains
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The Pdc1 models and the brewery structure show different ligand contacts.
    The pyruvamide pocket near Tyr157 differs among isozymes. The residues near the
    Cys221 ligand agree. The activation assays do not locate an incoming aldehyde.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - acetoin-profile-pdc6-soluble
  - acetoin-profile-design
  - acetoin-profile-release
  - acetoin-profile-supernatant
  - acetoin-profile-ratio
  - acetoin-profile-classification
  - acetoin-profile-pdc1-soluble
  - acetoin-profile-group
  - acetoin-profile-depleted
  - acetoin-profile-pdc5-soluble
  - acetoin-profile-marker
  - acetoin-profile-identity
  - acetoin-profile-dispersion
  - acetoin-profile-marker-list
  - acetoin-profile-linked-pools
  - acetoin-profile-raw-isozymes
  - acetoin-profile-six-profiles
  - acetoin-profile-classification-method
  - acetoin-profile-fraction-control
  - acetoin-profile-third-table
  - acetoin-profile-precision
  - acetoin-profile-whole-cell
  - pdc-cycle-prep
  - pdc-cycle-lineage
  - pdc-cycle-assay
  - pdc-cycle-hill
  - pdc-cycle-route
  - pdc-cycle-nmr
  - pdc-cycle-quench
  - pdc-cycle-reverse
  - pdc-cycle-identity
  - pdc-cycle-balance
  - pdc-cycle-site
  - pdc-cycle-d28
  - pdc-cycle-e477
  - pdc-cycle-early
  - pdc-cycle-late
  - pdc-cycle-kin
  - pdc-cycle-pur1
  - pdc-cycle-ext1
  - pdc-cycle-pur5
  - pdc-cycle-ext5
  - pdc-cycle-pur6
  - pdc-cycle-ext6
  - pdc-cycle-pyr
  - pdc-cycle-hyd
  - pdc-cycle-ald
  - pdc-cycle-gas
  - pdc-cycle-mixed-variants
  - pdc-cycle-different-product
  - pdc-cycle-two-readouts
  - pdc-cycle-order
  - pdc-cycle-histidine
  - acetoin-control-construct
  - acetoin-control-d28prep
  - acetoin-control-assays
  - acetoin-control-omission
  - acetoin-control-sensitivity
  - acetoin-control-lag
  - acetoin-control-wtKm
  - acetoin-control-e477response
  - acetoin-control-e477cd
  - acetoin-control-d28a
  - acetoin-control-inhibition
  - acetoin-control-d28n
  - acetoin-control-contrast
  - acetoin-control-standard
  - acetoin-control-chiral
  - acetoin-control-partition
  - acetoin-control-companion
  - acetoin-control-abstract
  - acetoin-pool-branch
  - acetoin-pool-start
  - acetoin-pool-dprep
  - acetoin-pool-eprep
  - acetoin-pool-ident
  - acetoin-pool-dgc
  - acetoin-pool-egc
  - acetoin-pool-split
  - acetoin-pool-heat
  - acetoin-pool-loss
  - acetoin-pool-diol
  - acetoin-pool-drain
  - acetoin-pool-alternative
  - acetoin-pool-wine
  - acetoin-aldehyde-single
  - acetoin-aldehyde-kinetics
  - acetoin-aldehyde-forms
  - acetoin-aldehyde-alpha
  - acetoin-aldehyde-coupling
  - acetoin-aldehyde-label
  - acetoin-aldehyde-cleavage
  - acetoin-aldehyde-solvent
  - acetoin-aldehyde-sum
  - acetoin-aldehyde-boundary
  - acetoin-aldehyde-abstract
  - acetoin-aldehyde-thesis
  - acetoin-bdh1-gene
  - acetoin-bdh1-master
  - acetoin-bdh1-enzyme
  - acetoin-bdh1-pair
  - acetoin-bdh1-reverse
  - acetoin-bdh1-prep
  - acetoin-bdh1-rates
  - acetoin-bdh1-product
  - acetoin-bdh1-spike
  - acetoin-bdh1-filtrate
  - acetoin-bdh1-profile
  - acetoin-bdh1-residual
  - acetoin-bdh1-ratio
  - acetoin-bdh1-stereo
  - acetoin-bdh1-diols
  - acetoin-bdh1-formation
  - acetoin-bdh1-disubstrates
  - acetoin-bdh1-diproducts
  - acetoin-bdh1-rrsubstrates
  - acetoin-bdh1-rrproducts
  - acetoin-bdh1-mesosubstrates
  - acetoin-bdh1-mesoproducts
  - acetoin-tracer-lot
  - acetoin-tracer-control
  - acetoin-tracer-fragments
  - acetoin-tracer-inference
  - acetoin-tracer-workup
  - acetoin-tracer-yield
  - acetoin-tracer-series
  - acetoin-tracer-bound
  - acetoin-tracer-attack
  - acetoin-tracer-purity
  - acetoin-tracer-release
  - acetoin-tracer-assay
  - acetoin-tracer-ratio
  - acetoin-tracer-aging
  - acetoin-tracer-protease
  - acetoin-tracer-proxy
  - acetoin-tracer-recovery
  - acetoin-tracer-rounding
  - acetoin-tracer-volumes
  - acetoin-tracer-axes
  - acetoin-tracer-index
  - ara1-gene
  - ara1-prep
  - ara1-gc
  - ara1-cofactor
  - ara1-reverse
  - ara1-kinetics
  - ara1-uncertain
  - ara1-purified
  - ara1-control
  - ara1-fy
  - ara1-meso
  - ara1-ss
  - ara1-other
  - ara1-inp
  - ara1-out
  - ara1-diols
  - acetolactate-setup
  - acetolactate-time
  - acetolactate-sign
  - acetolactate-amount
  - acetolactate-other
  - acetolactate-branch
  - acetolactate-comparison
  - acetolactate-axis
  - acetolactate-stoich
  - acetolactate-acetoin
  - acetolactate-stereo
  - acetolactate-pyr
  - acetolactate-proton
  - acetolactate-product
  - acetolactate-co2
  - acetolactate-f1
  - acetolactate-f4
  - acetolactate-f7
  - d28a-coordinates
  - ilv-cat
  - ilv-rx
  - ilv-reg
  - ilv-eq
  - ilv-prep
  - ilv-stim
  - ilv-stoich
  - ilv-assay
  - ilv-color
  - ilv-km
  - ilv-binding
  - ilv-method
  - ilv-peak
  - ilv-slower
  - ilv-part
  - ilv-trunc
  - ilv-experiment
  - ilv-tags
  - ilv-locus
  - oye-diacetyl-oye2
  - oye-diacetyl-oye2f
  - oye-diacetyl-oye3
  - oye-diacetyl-oye3f
  - oye-diacetyl-flavin
  - oye-diacetyl-native
  - oye-diacetyl-strain
  - oye-diacetyl-preparation
  - oye-diacetyl-spectra
  - oye-diacetyl-oxygen
  - oye-diacetyl-protocol
  - oye-diacetyl-gc2
  - oye-diacetyl-gc3
  - oye-diacetyl-end
  - oye-diacetyl-kin2
  - oye-diacetyl-kin3
  - oye-diacetyl-trace
  - oye-diacetyl-regime
  - oye-diacetyl-loss
  - oye-diacetyl-residual
  - oye-diacetyl-specificity
  - oye-diacetyl-range
  - brewery-fraction
  - individual-pyruvate-kinetics
  - bdh-balance-gene1
  - bdh-balance-gene2
  - bdh-balance-protein
  - bdh-balance-design
  - bdh-balance-rna1
  - bdh-balance-rna2
  - bdh-balance-curve
  - bdh-balance-pair
  - bdh-balance-rr
  - bdh-balance-meso
  - bdh-balance-extract
  - bdh-balance-alternate
  - bdh-balance-compare
  - bdh-balance-probe-BDH1
  - bdh-balance-probe-BDH2
  - bdh-balance-p39713
  - bdh-balance-commercial
  - bdh-balance-v5
  - bdh-balance-lanes
  - bdh-balance-timing
  - wt-carboligation
  - brewing-aldehyde
  - pdc5-thdp-extracts
  - pdc6-deletions
  - pdc-tagged-kinetics
  - pdc-activity-prep
  - pdc-activity-storage
  - pdc-activity-readout
  - pdc-activity-cells
  - pdc-activity-strain
  - pdc-activity-rate1
  - pdc-activity-count1
  - pdc-activity-match1
  - pdc-activity-rate5
  - pdc-activity-count5
  - pdc-activity-match5
  - pdc-activity-rate6
  - pdc-activity-count6
  - pdc-activity-match6
  - pdc-activity-signal1
  - pdc-activity-signal5
  - pdc-activity-signal6
  - pdc-activity-carroll
  - pdc-activity-smallbone
  - pdc-activity-balance
  - v5-acetoin-ald
  - v5-acetoin-gpd
  - v5-acetoin-method
  - v5-acetoin-loss
  - v5-acetoin-diols
  - v5-acetoin-context
  - v5-acetoin-prelim
  - v5-acetoin-time
  - v5-acetoin-rep
  - v5-acetoin-activity
  - v5-acetoin-switch
  - v5-acetoin-diacetyl
  - v5-acetoin-compare
  - v5-acetoin-aldehyde
  - v5-acetoin-alcohol
  - v5-acetoin-v5f2
  - v5-acetoin-v5f3
  - v5-acetoin-wine-epmc
  - v5-acetoin-compare-epmc
  - v5-acetoin-assay-epmc
  - pdc2-assay-t2
  - pdc2-assay-t3
  - pdc2-assay-p2
  - pdc2-assay-p1
  - pdc2-assay-p5
  - pdc2-assay-conditions
  - pdc2-assay-strains
  - pdc2-assay-p1thi2
  - pdc2-assay-p1thi3
  - pdc2-assay-p5thi2
  - pdc2-assay-p5thi3
  - pdc2-assay-q5
  - pdc2-assay-caution
  - pdc2-assay-alleles
  - pdc2-assay-length
  - pdc2-assay-map
  - pdc2-assay-transplant
  - pdc2-assay-host
  - pdc2-assay-deletion
  - pdc2-assay-tether
  - pdc2-assay-twohybrid
  - pdc2-assay-pull
  - pdc2-assay-distinguish
  - pdc2-assay-chip
  - pdc2-assay-chipconstruct
  - pdc2-assay-kubota
  - pdc2-assay-wine
  - individual-extracts
  - purified-rate-comparison
  - pdc-yfp-assay
  - thi3-pdc5-contrast
  - pdc5-promoter
  - bdh1-oxidation-identity
  - bdh1-oxidation-preparation
  - bdh1-oxidation-rr
  - bdh1-oxidation-meso
  - bdh1-oxidation-stop
  - bdh1-oxidation-earlier
  - bdh1-oxidation-separate
  - bdh1-oxidation-standards
  - bdh1-oxidation-stereo
  - bdh1-oxidation-process
  - bdh1-oxidation-induction
  - bdh1-oxidation-growth
  - bdh1-oxidation-gel
  - bdh1-oxidation-rr-equation
  - bdh1-oxidation-rr-diol
  - bdh1-oxidation-rr-nad
  - bdh1-oxidation-rr-product
  - bdh1-oxidation-rr-nadh
  - bdh1-oxidation-rr-proton
  - bdh1-oxidation-meso-equation
  - bdh1-oxidation-meso-diol
  - bdh1-oxidation-meso-nad
  - bdh1-oxidation-meso-product
  - bdh1-oxidation-meso-nadh
  - bdh1-oxidation-meso-proton
  - bdh1-stoichiometry-22902
  - bdh1-stoichiometry-24342
  - bdh1-stoichiometry-75421
  - bdh1-stoichiometry-35609
  - acetoin-site-forms
  - acetoin-site-control
  - acetoin-site-hybrid
  - acetoin-site-p1
  - acetoin-site-p5
  - acetoin-site-p6
  - acetoin-site-strains
  - acetoin-site-reference
  - acetoin-site-cat
  - acetoin-site-reg
  - acetoin-site-alt
  - acetoin-site-reg5
  - acetoin-site-reg6
  - acetoin-site-state
  - acetoin-site-rates
  - acetoin-site-analog
  - acetoin-site-sites
  - acetoin-site-paper
  - acetoin-site-assay
  - acetoin-site-omission
  - pdc5-acetoin-annotations
  - pdc6-acetoin-annotations
  - brewery-fraction-identity
  dimensions:
  - name: evidence_tier
    value: Product, activation and binding measurements
    definition: The omission experiment asked whether acetoin formed. The single-isozyme
      pyruvate series measured decarboxylation. The structure files locate ligands.
      Only the first comparison directly tests the two-aldehyde reaction.
    evidence_ids:
    - acetoin-site-analog
    - acetoin-site-sites
    - acetoin-site-paper
    - acetoin-site-assay
    - acetoin-site-omission
    - wt-carboligation
    - acetoin-control-omission
    - pdc5-acetoin-annotations
    - pdc6-acetoin-annotations
    - brewery-fraction-identity
    - individual-pyruvate-kinetics
  - name: taxon_condition
    value: Yeast strains and the spontaneous fusion
    definition: The brewery structure comes from S. pastorianus. A single cysteine
      at position 221 is shared by the fusion and the S. cerevisiae Pdc6 reference.
      That feature does not establish identical proteins or expression levels.
    evidence_ids:
    - acetoin-site-forms
    - acetoin-site-control
    - acetoin-site-hybrid
    - acetoin-site-p1
    - acetoin-site-p5
    - acetoin-site-p6
    - acetoin-site-strains
    - acetoin-site-analog
  - name: source_object
    value: Pyruvate and the two analogue sites
    definition: The 2VK1 model contains Ala28. The E477Q model 2VK8 names its ligand
      2OP. I compared nearby residues without equating the two chemical assignments.
      The Arg224 contact in 1QPB involves the peptide backbone.
    evidence_ids:
    - acetoin-site-reference
    - acetoin-site-cat
    - acetoin-site-reg
    - acetoin-site-alt
    - acetoin-site-reg5
    - acetoin-site-reg6
    - acetoin-site-state
    - acetoin-site-rates
    - acetoin-site-analog
    - acetoin-site-sites
    - acetoin-site-paper
  - name: component_role
    value: Catalytic and regulatory sites
    definition: The three reference sequences agree near the catalytic pyruvate and
      the Cys221 ligand. Pdc6 has Phe157 in place of the brewery tyrosine. The pyruvamide
      contact at that position cannot establish an effect on acetoin production.
    evidence_ids:
    - acetoin-site-forms
    - acetoin-site-control
    - acetoin-site-hybrid
    - acetoin-site-p1
    - acetoin-site-p5
    - acetoin-site-p6
    - acetoin-site-strains
    - acetoin-site-reference
    - acetoin-site-cat
    - acetoin-site-reg
    - acetoin-site-alt
    - acetoin-site-reg5
    - acetoin-site-reg6
    - acetoin-site-state
    - acetoin-site-rates
    - acetoin-site-analog
    - acetoin-site-sites
    - acetoin-site-paper
    - acetoin-site-assay
    - acetoin-site-omission
  details: I aligned the three 563-residue reference sequences with the three deposited
    polymers. Two scoring matrices gave the same numbering without gaps. I then measured
    distances between ligand and protein heavy atoms across all chains of each deposited
    model. At a cutoff of 5 Å the four catalytic pyruvates in 2VK1 give 12 distinct
    positions in total. Each regulatory pyruvate gives the same 11. The count depends
    on the cutoff. Position 285 differs in Pdc5 and lies just outside the regulatory
    set. The two pyruvamides in 1QPB occupy different sites. One contacts Tyr157 and
    the other lies near the cofactor. The structures show neither acetaldehyde condensation
    nor a binding pose for an incoming aldehyde.
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Conserved pyruvate contacts and the response to an analogue cannot establish
    acetoin formation by Pdc5 or Pdc6. The recombinant pyruvate omission experiment
    limits assignment of the two-aldehyde reaction to Pdc1.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - acetoin-profile-pdc6-soluble
  - acetoin-profile-design
  - acetoin-profile-release
  - acetoin-profile-supernatant
  - acetoin-profile-ratio
  - acetoin-profile-classification
  - acetoin-profile-pdc1-soluble
  - acetoin-profile-group
  - acetoin-profile-depleted
  - acetoin-profile-pdc5-soluble
  - acetoin-profile-marker
  - acetoin-profile-identity
  - acetoin-profile-dispersion
  - acetoin-profile-marker-list
  - acetoin-profile-linked-pools
  - acetoin-profile-raw-isozymes
  - acetoin-profile-six-profiles
  - acetoin-profile-classification-method
  - acetoin-profile-fraction-control
  - acetoin-profile-third-table
  - acetoin-profile-precision
  - acetoin-profile-whole-cell
  - predecessor
  - pdc-cycle-prep
  - pdc-cycle-lineage
  - pdc-cycle-assay
  - pdc-cycle-hill
  - pdc-cycle-route
  - pdc-cycle-nmr
  - pdc-cycle-reverse
  - pdc-cycle-pur1
  - pdc-cycle-ext1
  - pdc-cycle-pur5
  - pdc-cycle-ext5
  - pdc-cycle-pur6
  - pdc-cycle-ext6
  - pdc-cycle-mixed-variants
  - pdc-cycle-different-product
  - pdc-cycle-order
  - acetoin-control-construct
  - acetoin-control-d28prep
  - acetoin-control-assays
  - acetoin-control-omission
  - acetoin-control-sensitivity
  - acetoin-control-lag
  - acetoin-control-e477response
  - acetoin-control-d28a
  - acetoin-control-inhibition
  - acetoin-control-d28n
  - acetoin-control-standard
  - acetoin-control-companion
  - acetoin-pool-start
  - acetoin-pool-dprep
  - acetoin-pool-eprep
  - acetoin-pool-ident
  - acetoin-pool-dgc
  - acetoin-pool-egc
  - acetoin-pool-split
  - acetoin-pool-heat
  - acetoin-pool-loss
  - acetoin-pool-diol
  - acetoin-pool-drain
  - acetoin-pool-alternative
  - acetoin-pool-wine
  - acetoin-aldehyde-kinetics
  - acetoin-aldehyde-forms
  - acetoin-aldehyde-alpha
  - acetoin-aldehyde-coupling
  - acetoin-aldehyde-label
  - acetoin-aldehyde-cleavage
  - acetoin-aldehyde-solvent
  - acetoin-aldehyde-sum
  - acetoin-aldehyde-boundary
  - acetoin-aldehyde-abstract
  - acetoin-aldehyde-thesis
  - acetoin-bdh1-gene
  - acetoin-bdh1-master
  - acetoin-bdh1-enzyme
  - acetoin-bdh1-pair
  - acetoin-bdh1-reverse
  - acetoin-bdh1-prep
  - acetoin-bdh1-rates
  - acetoin-bdh1-product
  - acetoin-bdh1-spike
  - acetoin-bdh1-filtrate
  - acetoin-bdh1-profile
  - acetoin-bdh1-residual
  - acetoin-bdh1-ratio
  - acetoin-bdh1-stereo
  - acetoin-bdh1-diols
  - acetoin-bdh1-formation
  - acetoin-bdh1-disubstrates
  - acetoin-bdh1-diproducts
  - acetoin-bdh1-rrsubstrates
  - acetoin-bdh1-rrproducts
  - acetoin-bdh1-mesosubstrates
  - acetoin-bdh1-mesoproducts
  - acetoin-tracer-lot
  - acetoin-tracer-control
  - acetoin-tracer-fragments
  - acetoin-tracer-inference
  - acetoin-tracer-workup
  - acetoin-tracer-yield
  - acetoin-tracer-series
  - acetoin-tracer-bound
  - acetoin-tracer-attack
  - acetoin-tracer-purity
  - acetoin-tracer-release
  - acetoin-tracer-assay
  - acetoin-tracer-ratio
  - acetoin-tracer-aging
  - acetoin-tracer-protease
  - acetoin-tracer-proxy
  - acetoin-tracer-recovery
  - acetoin-tracer-rounding
  - acetoin-tracer-volumes
  - acetoin-tracer-axes
  - acetoin-tracer-index
  - ara1-gc
  - ara1-cofactor
  - ara1-control
  - ara1-fy
  - ara1-meso
  - ara1-ss
  - ara1-other
  - acetolactate-branch
  - acetolactate-time
  - acetolactate-setup
  - acetolactate-comparison
  - acetolactate-amount
  - acetolactate-stoich
  - acetolactate-acetoin
  - acetolactate-f1
  - acetolactate-f7
  - acetoin-control-contrast
  - d28a-coordinates
  - ilv-rx
  - ilv-eq
  - ilv-assay
  - ilv-color
  - ilv-part
  - ilv-trunc
  - ilv-method
  - ilv-peak
  - ilv-experiment
  - brewery-fraction
  - individual-pyruvate-kinetics
  - ara1-purified
  - ara1-inp
  - ara1-out
  - oye-diacetyl-native
  - oye-diacetyl-strain
  - oye-diacetyl-preparation
  - oye-diacetyl-oxygen
  - oye-diacetyl-gc2
  - oye-diacetyl-gc3
  - oye-diacetyl-trace
  - oye-diacetyl-regime
  - oye-diacetyl-loss
  - oye-diacetyl-residual
  - bdh-balance-pair
  - bdh-balance-rr
  - bdh-balance-meso
  - bdh-balance-extract
  - bdh-balance-alternate
  - bdh-balance-timing
  - wt-carboligation
  - brewing-aldehyde
  - pdc5-thdp-extracts
  - pdc6-deletions
  - pdc-tagged-kinetics
  - pdc-activity-readout
  - pdc-activity-storage
  - pdc-activity-rate1
  - pdc-activity-rate5
  - pdc-activity-rate6
  - pdc-activity-balance
  - v5-acetoin-loss
  - v5-acetoin-diols
  - v5-acetoin-time
  - v5-acetoin-rep
  - v5-acetoin-aldehyde
  - v5-acetoin-alcohol
  - v5-acetoin-assay-epmc
  - individual-extracts
  - purified-rate-comparison
  - pdc-yfp-assay
  - thi3-pdc5-contrast
  - pdc5-promoter
  - pdc2-assay-kubota
  - pdc2-assay-wine
  - pdc2-assay-conditions
  - pdc2-assay-p5thi2
  - pdc2-assay-p5thi3
  - pdc2-assay-tether
  - pdc2-assay-chip
  - bdh1-oxidation-induction
  - bdh1-oxidation-growth
  - bdh1-oxidation-gel
  - bdh1-oxidation-rr
  - bdh1-oxidation-meso
  - bdh1-stoichiometry-22902
  - acetoin-site-forms
  - acetoin-site-control
  - acetoin-site-hybrid
  - acetoin-site-p1
  - acetoin-site-p5
  - acetoin-site-p6
  - acetoin-site-strains
  - acetoin-site-reference
  - acetoin-site-cat
  - acetoin-site-reg
  - acetoin-site-alt
  - acetoin-site-reg5
  - acetoin-site-reg6
  - acetoin-site-state
  - acetoin-site-rates
  - acetoin-site-analog
  - acetoin-site-sites
  - acetoin-site-paper
  - acetoin-site-assay
  - acetoin-site-omission
  - pdc5-acetoin-annotations
  - pdc6-acetoin-annotations
  - brewery-fraction-identity
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: All 199 pathway links and 29 detailed links resolve. The export preserves
    1,495 direct and 181 endpoint evidence entries. The three mechanisms retain 153
    evidence entries. All 20,927 edges outside this record are unchanged.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - projection
  - source-bindings
findings:
- finding_id: isozyme-carboligation
  issue_key: acetoin-20261212-isozyme-carboligation
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve the five remaining isozyme-specific acetoin side reactions
  description: The six imported assignments share citations to unresolved yeast preparations.
    A brewery preparation formed acetoin from acetaldehyde. The recombinant study
    reported no measurable acetoin without pyruvate for wild type, D28A and E477Q.
    This control limits extrapolation from the mixed reaction to acetaldehyde-only
    condensation. The brewery result does not identify Pdc1. Neither study isolates
    Pdc5 or Pdc6 for either reaction.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  field_paths:
  - mechanistic_edges[id=edge-014]
  - mechanistic_edges[id=edge-034]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-056]
  - mechanistic_edges[id=edge-062]
  - mechanistic_edges[id=edge-069]
  - mechanistic_edges[id=pdc1-d28a-acetoin]
  - mechanistic_edges[id=pdc1-e477q-acetoin]
  - mechanistic_edges[id=pyruvate-inhibits-pdc1-d28a-acetoin]
  - mechanistic_edges[id=edge-037]
  - mechanistic_edges[id=edge-066]
  - mechanistic_edges[id=edge-068]
  - references[id=PMID:17083961]
  - references[id=PMID:33881948]
  - references[id=PMID:19966022]
  - references[id=PMID:2180695]
  - mechanistic_edges[id=edge-006]
  - mechanistic_edges[id=pyruvate-activates-pdc1]
  - mechanistic_edges[id=edge-032]
  - mechanistic_edges[id=edge-058]
  - mechanistic_edges[id=edge-048]
  - references[id=PMID:7577997]
  - references[id=PMID:7577998]
  - references[id=PMID:8828822]
  - reaction_mechanisms[key=acetaldehyde-condensation]
  - mechanistic_edges[id=bdh1-diacetyl-reduction]
  - mechanistic_edges[id=bdh1-r-acetoin-reduction]
  - mechanistic_edges[id=bdh1-s-acetoin-reduction]
  - references[id=PMID:26729717]
  - references[id=PMID:10938079]
  - references[id=DOI:10.1128/aem.01521-09]
  - reaction_mechanisms[key=mixed-acetoin-proposal]
  - mechanistic_edges[id=edge-005]
  - mechanistic_edges[id=edge-026]
  - mechanistic_edges[id=edge-033]
  - mechanistic_edges[id=edge-065]
  - mechanistic_edges[id=edge-064]
  - references[id=PMID:14946183]
  - references[id=DOI:10.1016/0003-9861(68)90204-X]
  - references[id=PMID:5681431]
  - mechanistic_edges[id=pdc1-d28a-acetolactate]
  - mechanistic_edges[id=d28a-pyruvate]
  - mechanistic_edges[id=ilv2-acetolactate]
  - mechanistic_edges[id=d28a-s-acetolactate]
  - mechanistic_edges[id=ilv2-precursor-petite-cytosol]
  - mechanistic_edges[id=oye2-diacetyl-reduction]
  - mechanistic_edges[id=oye3-diacetyl-reduction]
  - mechanistic_edges[id=ara1-acetoin]
  - mechanistic_edges[id=ara1-acetoin-formation]
  - references[id=PMID:27400981]
  - references[id=DOI:10.82308/40958]
  - mechanistic_edges[id=bdh1-r-acetoin-pool]
  - mechanistic_edges[id=bdh1-s-acetoin-pool]
  - mechanistic_edges[id=bdh1-rr-diol-pool]
  - mechanistic_edges[id=bdh1-meso-diol-pool]
  - mechanistic_edges[id=bdh1-rr-nadh]
  - mechanistic_edges[id=bdh1-meso-nadh]
  - mechanistic_edges[id=pdc1-encodes-isozyme]
  - mechanistic_edges[id=edge-059]
  - mechanistic_edges[id=pdc5-encodes-isozyme]
  - mechanistic_edges[id=edge-052]
  - mechanistic_edges[id=pdc6-encodes-isozyme]
  - mechanistic_edges[id=gpd1-acetaldehyde-pool]
  - mechanistic_edges[id=gpd1-acetoin-pool]
  - mechanistic_edges[id=ald6-acetaldehyde-pool]
  - mechanistic_edges[id=ald6-acetoin-pool]
  - mechanistic_edges[id=bdh1-total-acetoin-pool]
  - mechanistic_edges[id=bdh1-diacetyl-pool]
  - mechanistic_edges[id=bdh1-dosage-acetoin]
  - mechanistic_edges[id=bdh1-dosage-diacetyl]
  - references[id=PMID:19329666]
  - references[id=PMID:16820460]
  - references[id=PMID:19507198]
  - references[id=UniProtKB:P54115]
  - references[id=UniProtKB:Q00055]
  - mechanistic_edges[id=pdc2-regulates-pdc1]
  - mechanistic_edges[id=pdc2-regulates-pdc5]
  - mechanistic_edges[id=thiamine-regulates-pdc5]
  - mechanistic_edges[id=thi3-regulates-pdc1]
  - mechanistic_edges[id=thi2-regulates-pdc1]
  - mechanistic_edges[id=thi2-regulates-pdc5]
  - mechanistic_edges[id=thi3-regulates-pdc5]
  - mechanistic_edges[id=thi3-regulates-pdc2-activation]
  - references[id=PMID:19013460]
  - references[id=DOI:10.1371/journal.pone.0286744.s002]
  - references[id=DOI:10.1371/journal.pone.0286744.s005]
  - references[id=DOI:10.1371/journal.pone.0286744.s006]
  - mechanistic_edges[id=bdh1-rr-oxidation]
  - mechanistic_edges[id=bdh1-meso-oxidation]
  - mechanistic_edges[id=pyruvate-activates-pdc5]
  - mechanistic_edges[id=pyruvate-activates-pdc6]
  - mechanistic_edges[id=pdc1-regulates-pdc5]
  - references[id=DOI:10.2210/pdb1qpb/pdb]
  - references[id=DOI:10.2210/pdb2vk1/pdb]
  - references[id=DOI:10.2210/pdb2vk8/pdb]
  - references[id=PMID:10651824]
  - references[id=PMID:11412091]
  - references[id=PMID:1807827]
  - references[id=PMID:19246454]
  - references[id=PMID:28170226]
  - references[id=PMID:8257682]
  - references[id=PMID:8448127]
  - references[id=UniProtKB:P06169]
  - references[id=UniProtKB:P16467]
  - references[id=UniProtKB:P26263]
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
  - acetoin-profile-raw-isozymes
  - acetoin-profile-group
  - acetoin-profile-ratio
  - acetoin-profile-fraction-control
  - pdc-cycle-prep
  - pdc-cycle-lineage
  - pdc-cycle-assay
  - pdc-cycle-hill
  - pdc-cycle-route
  - pdc-cycle-nmr
  - pdc-cycle-reverse
  - pdc-cycle-pur1
  - pdc-cycle-ext1
  - pdc-cycle-pur5
  - pdc-cycle-ext5
  - pdc-cycle-pur6
  - pdc-cycle-ext6
  - pdc-cycle-mixed-variants
  - pdc-cycle-different-product
  - pdc-cycle-order
  - acetoin-control-construct
  - acetoin-control-d28prep
  - acetoin-control-assays
  - acetoin-control-omission
  - acetoin-control-sensitivity
  - acetoin-control-lag
  - acetoin-control-e477response
  - acetoin-control-d28a
  - acetoin-control-inhibition
  - acetoin-control-d28n
  - acetoin-control-standard
  - acetoin-control-companion
  - acetoin-pool-branch
  - acetoin-pool-start
  - acetoin-pool-dprep
  - acetoin-pool-eprep
  - acetoin-pool-ident
  - acetoin-pool-dgc
  - acetoin-pool-egc
  - acetoin-pool-split
  - acetoin-pool-heat
  - acetoin-pool-loss
  - acetoin-pool-diol
  - acetoin-pool-drain
  - acetoin-pool-alternative
  - acetoin-pool-wine
  - acetoin-aldehyde-single
  - acetoin-aldehyde-kinetics
  - acetoin-aldehyde-forms
  - acetoin-aldehyde-alpha
  - acetoin-aldehyde-coupling
  - acetoin-aldehyde-label
  - acetoin-aldehyde-cleavage
  - acetoin-aldehyde-solvent
  - acetoin-aldehyde-sum
  - acetoin-aldehyde-boundary
  - acetoin-aldehyde-abstract
  - acetoin-aldehyde-thesis
  - acetoin-bdh1-gene
  - acetoin-bdh1-master
  - acetoin-bdh1-enzyme
  - acetoin-bdh1-pair
  - acetoin-bdh1-reverse
  - acetoin-bdh1-prep
  - acetoin-bdh1-rates
  - acetoin-bdh1-product
  - acetoin-bdh1-spike
  - acetoin-bdh1-filtrate
  - acetoin-bdh1-profile
  - acetoin-bdh1-residual
  - acetoin-bdh1-ratio
  - acetoin-bdh1-stereo
  - acetoin-bdh1-diols
  - acetoin-bdh1-formation
  - acetoin-bdh1-disubstrates
  - acetoin-bdh1-diproducts
  - acetoin-bdh1-rrsubstrates
  - acetoin-bdh1-rrproducts
  - acetoin-bdh1-mesosubstrates
  - acetoin-bdh1-mesoproducts
  - acetoin-tracer-lot
  - acetoin-tracer-control
  - acetoin-tracer-fragments
  - acetoin-tracer-inference
  - acetoin-tracer-workup
  - acetoin-tracer-yield
  - acetoin-tracer-series
  - acetoin-tracer-bound
  - acetoin-tracer-attack
  - acetoin-tracer-purity
  - acetoin-tracer-release
  - acetoin-tracer-assay
  - acetoin-tracer-ratio
  - acetoin-tracer-aging
  - acetoin-tracer-protease
  - acetoin-tracer-proxy
  - ara1-gc
  - ara1-cofactor
  - ara1-control
  - ara1-fy
  - ara1-meso
  - ara1-ss
  - ara1-other
  - acetolactate-branch
  - acetolactate-time
  - acetolactate-setup
  - acetolactate-comparison
  - acetolactate-amount
  - acetolactate-stoich
  - acetolactate-acetoin
  - acetolactate-f1
  - acetolactate-f7
  - acetoin-control-contrast
  - d28a-coordinates
  - ilv-rx
  - ilv-eq
  - ilv-assay
  - ilv-color
  - ilv-part
  - ilv-trunc
  - ilv-method
  - ilv-peak
  - ilv-experiment
  - ara1-purified
  - ara1-inp
  - ara1-out
  - oye-diacetyl-native
  - oye-diacetyl-strain
  - oye-diacetyl-preparation
  - oye-diacetyl-oxygen
  - oye-diacetyl-gc2
  - oye-diacetyl-gc3
  - oye-diacetyl-trace
  - oye-diacetyl-regime
  - oye-diacetyl-loss
  - oye-diacetyl-residual
  - bdh-balance-curve
  - bdh-balance-pair
  - bdh-balance-rr
  - bdh-balance-meso
  - bdh-balance-extract
  - bdh-balance-alternate
  - bdh-balance-compare
  - bdh-balance-timing
  - pdc5-thdp-extracts
  - pdc-activity-prep
  - pdc-activity-storage
  - pdc-activity-readout
  - pdc-activity-rate1
  - pdc-activity-rate5
  - pdc-activity-rate6
  - pdc-activity-signal5
  - pdc-activity-signal6
  - pdc-activity-balance
  - v5-acetoin-ald
  - v5-acetoin-gpd
  - v5-acetoin-method
  - v5-acetoin-loss
  - v5-acetoin-diols
  - v5-acetoin-context
  - v5-acetoin-prelim
  - v5-acetoin-time
  - v5-acetoin-rep
  - v5-acetoin-activity
  - v5-acetoin-switch
  - v5-acetoin-diacetyl
  - v5-acetoin-compare
  - v5-acetoin-aldehyde
  - v5-acetoin-alcohol
  - v5-acetoin-v5f2
  - v5-acetoin-v5f3
  - v5-acetoin-wine-epmc
  - v5-acetoin-compare-epmc
  - v5-acetoin-assay-epmc
  - pdc2-assay-t2
  - pdc2-assay-t3
  - pdc2-assay-p2
  - pdc2-assay-p1
  - pdc2-assay-p5
  - pdc2-assay-conditions
  - pdc2-assay-strains
  - pdc2-assay-p1thi2
  - pdc2-assay-p1thi3
  - pdc2-assay-p5thi2
  - pdc2-assay-p5thi3
  - pdc2-assay-q5
  - pdc2-assay-caution
  - pdc2-assay-alleles
  - pdc2-assay-length
  - pdc2-assay-map
  - pdc2-assay-transplant
  - pdc2-assay-host
  - pdc2-assay-deletion
  - pdc2-assay-tether
  - pdc2-assay-twohybrid
  - pdc2-assay-pull
  - pdc2-assay-distinguish
  - pdc2-assay-chip
  - pdc2-assay-chipconstruct
  - pdc2-assay-kubota
  - pdc2-assay-wine
  - pdc-yfp-assay
  - thi3-pdc5-contrast
  - pdc5-promoter
  - bdh1-oxidation-induction
  - bdh1-oxidation-growth
  - bdh1-oxidation-gel
  - bdh1-oxidation-rr
  - bdh1-oxidation-meso
  - bdh1-stoichiometry-22902
  - bdh1-stoichiometry-24342
  - bdh1-stoichiometry-75421
  - acetoin-site-forms
  - acetoin-site-control
  - acetoin-site-hybrid
  - acetoin-site-p1
  - acetoin-site-p5
  - acetoin-site-p6
  - acetoin-site-strains
  - acetoin-site-reference
  - acetoin-site-cat
  - acetoin-site-reg
  - acetoin-site-alt
  - acetoin-site-reg5
  - acetoin-site-reg6
  - acetoin-site-state
  - acetoin-site-rates
  - acetoin-site-analog
  - acetoin-site-sites
  - acetoin-site-paper
  - acetoin-site-assay
  - acetoin-site-omission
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-pdc-regulation-and-acetoin-evidence
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T084606Z-yeast-acetoin-isozyme-fractionation
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T132011Z-yeast-pdc1-thdp
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T235314Z-yeast-pdc1-pyruvate-omission
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T080249Z-yeast-acetoin-pool
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T152826Z-yeast-acetoin-aldehyde
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T122549Z-yeast-acetoin-bdh1
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T161519Z-yeast-acetoin-tracer
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T014240Z-yeast-ara1-acetoin
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T055635Z-yeast-pdc1-acetolactate
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T063238Z-yeast-ilv2-acetolactate
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T145043Z-yeast-oye-diacetyl
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T184209Z-yeast-bdh1-acetoin
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T231419Z-yeast-pdc6-activity
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T042752Z-yeast-acetoin-v5
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T120118Z-yeast-pdc2-activation
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T152752Z-yeast-acetoin-stereochemistry
    finding_id: isozyme-carboligation
  disposition_reason: All three reference sequences agree near the two modeled pyruvates.
    The brewery analogue and the spontaneous fusion cannot identify which native isozyme
    makes acetoin. The recombinant omission control still limits the Pdc1 assignment
    with acetaldehyde alone. The four Pdc5 and Pdc6 assignments still need product
    measurements with each substrate pair.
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
- The steady-state maps comprise three biological replicates measured twice. The Pdc5
  pool varies substantially. Pdc6 has one unique peptide in these input data and two
  maps without signal. Soluble recovery does not imply exclusive localization in intact
  cells.
- Pdc1 served as a cytosolic marker. The classifier is not independent of that annotation.
  In the older survey, the subcellular and submitochondrial measurements each group
  Pdc1 with Pdc5. The purified versus crude comparison has separate groups.
- The Pdc6 mitochondrial prediction rests on a filtered mass spectrometry assignment
  without an individual import or topology measurement. The dispersion values in Table
  S2B match sample standard deviations despite the SEM heading. The word high-confidence
  describes membership in the authors’ set. It does not establish mitochondrial acetoin
  production.
- The untagged S288C genes were expressed separately in a CEN.PK derivative. The purified
  tagged series used BY4741 inserts and a different expression host. Their Hill coefficients
  describe rates across pyruvate concentrations and do not measure binding affinities.
- Only the Pdc1 variants have the structural comparison here. The 2VK8 file names
  2OP as a hydroxy acid at the site the paper interprets as a pyruvate adduct. No
  equivalence between these ligand identifiers or obligatory covalent activation is
  assumed.
- The tagged reference preparation is assigned to Pdc1 through its published expression
  lineage. The donor strain and complete sequence remain uncertain. The two lower
  traces in Figure 8 include different activation conditions. The assignments follow
  the manuscript text and caption without remeasuring traces.
- The supplied ionic forms conserve atoms and charge. The net hydron does not locate
  an individual proton transfer. The model leaves lactyl-ThDP and enamine in the step
  description and assigns no free pool, compartment, stereochemical measurement or
  exchange between enzymes to the adduct.
- The acid-quench example comes from a different enzyme. The reverse acetaldehyde
  spectrum is attributed to unpublished data in a review. Neither observation assigns
  a forward acetoin reaction. The additional regulatory comparisons are limited to
  the available abstracts.
- The indexed Results text gives a qualitative negative result without pyruvate. It
  does not specify an acetoin detection limit or name D28N in that result. The publisher
  PDF was unavailable.
- The companion abstract covers D28A and E477Q. Sequence differences in related crystal
  structures preclude treating them as verified sequences of the assayed proteins.
  D28N remains a comparison.
- The 50% wild-type enantiomeric excess at pH 6 served as the calibration assumption.
  It cannot independently establish the stereochemistry or gene identity of a brewery
  preparation.
- The fitted inhibition constant applies to the decreasing part of the D28A response
  with acetaldehyde present. The residual activity remains above zero. This result
  cannot establish inhibition of wild-type Pdc1.
- Baykal et al. used different concentrations of D28A and E477Q, and only E477Q appears
  among the yeast chromatograms in Figure 6. The D28A result comes from Table 1 and
  the text. Product yields alone cannot establish relative catalytic rates.
- The chiral measurements of 88% and 94% R excess differ from the earlier optical
  estimates of 63.86% and 65.76%. The latter depend on a 50% assumption for wild type.
  The data do not establish the cause of the differences or the composition of a brewery
  preparation.
- The D28A proton NMR ratio compares acetolactate with acetoin. Thermal conversion
  of acetolactate could affect an acetoin measurement. The paper gives no correction
  that can be transferred across assays.
- H14-02 lacks Pdc1 and Pdc5 together. The abstract reports a 12.79-fold increase
  in acetoin and a 40.91% decrease in decarboxylase activity. It does not assign the
  residual activity to Pdc6, measure instantaneous flux or distinguish the two substrate
  pairs.
- Purified diacetyl reductases provide a separate source of both acetoin enantiomers.
  The BDH1 studies show that consumption can affect the observed concentration. These
  studies do not identify which reactions account for the H14-02 phenotype.
- The YSH 4.127-1A purification and both 1995 tritium studies were assessed from the
  primary abstracts. The indexed abstract for PMID 7577997 is truncated. The kinetic
  comparison cannot establish the gene identity of the brewery α₄ fraction.
- The intrinsic deuterium isotope effect of 4.1 was inferred from a concentration
  series. It is neither a rate constant nor a measurement of occupancy or binding
  order. The carbon discrimination experiment also contained pyruvate. An enamine
  produced by decarboxylation in the mixed reaction does not establish that a discrete
  enamine accumulates when acetaldehyde is the only carbon substrate.
- The 43% and 54% measurements compare specific radioactivities. They cannot apportion
  acetoin flux. The solvent isotope effects for cofactor reprotonation and acetaldehyde
  formation are distinct measurements in the release direction.
- Both proposed steps use formal dianions for atom and charge balance. The experiments
  do not resolve intermediate protonation states, the lifetime of an enamine or the
  stereochemistry of bound hydroxyethyl-ThDP.
- Table 2.8 in the Warwick thesis reports normalized initial rates. The low yeast
  result was detected by gas chromatography. It cannot be compared directly with the
  sensitivity of the recombinant coupled assay or attributed to a single gene.
- The S288C reference identifies BDH1. The untagged preparation from WV36-405, the
  FY834 deletion series and the H14 comparison do not establish identical alleles
  or expression.
- The 2000 evidence was available as a primary abstract. Its oxidation result concerns
  the direction from acetoin to diacetyl. The 2016 article reports the opposite reaction
  with NADH regeneration. Its supplementary filtrate chromatograms were not independently
  checked.
- The reported kinetic constants for acetoin concern a mixture. The diacetyl endpoint
  does not establish whether R-acetoin dissociates between reductions. Neither experiment
  traces a product from a particular Pdc enzyme to Bdh1 in yeast.
- Figure 3 reports a 71-hour profile. The additional ARA1 deletion comparison used
  a separate 70-hour measurement. The ratio of 3.1 in the Discussion is not a calculation
  from those means. None of these measurements tests Pdc6 in isolation.
- The D-422 tables were read from indexed primary text with imperfect OCR. The digest
  covers an attributed reading and selected values. The original PDF was unavailable.
  The older yeast juice study was accessible as an index entry only.
- Both yeast fragments contained label and their recoveries differed. The rotation
  control used bacterial acetoin. It cannot measure carbon redistribution during the
  yeast preparation. The reciprocal tracer experiment used pig heart.
- Both Table III conditions contained pyruvate. Carbon dioxide measured its consumption
  indirectly. The 40 minute percentage differs slightly from the value calculated
  with the displayed amounts.
- The preparations, assay volumes and readouts differ. Storage affected the activity
  ratio. Figure 6 gives no matched untreated time course through 60 minutes. Changes
  in activity alone cannot identify a protease, separate catalytic sites or the active
  PDC gene.
- The two steps encode a historical proposal. Acid quenching can protonate an enamine.
  A hydroxyethyl-ThDP signal after quenching cannot establish the reactive species
  before quenching. Neither proposed step establishes an isozyme or a cellular compartment.
- The 2006 chromatogram does not distinguish acetoin enantiomers. The authors give
  two values for the diacetyl Michaelis constant, 5.0 mM in the Results and 7.7 mM
  in the table. I retained the discrepancy and used neither value to infer flux.
- The 2006 caption assigns a small peak to butanediol, while the Results explicitly
  question that assignment. The 2010 chiral analysis separates the products in a different
  preparation. The mixed substrate experiment alone cannot identify the individual
  precursor of each diol.
- I assessed the Bae study from the indexed abstract. It identifies R-acetoin as a
  substrate for meso-diol formation in vitro. It does not give the cofactor for each
  protein or assign activity in the H14-02 or FY backgrounds.
- The 2VK1 sequence differs from the S288C Pdc1 sequence at five positions. This supports
  protein identity but cannot establish the complete sequence of the preparation used
  by Baykal and colleagues.
- A positive optical signal supports S enrichment under the authors’ calibration.
  It does not demonstrate a pure product. Heating acetolactate can produce racemic
  acetoin.
- The 68% acetoin yield would exceed the 7/13 limit if both numbers came from one
  mixture, only the two modeled reactions contributed and yield meant moles of acetoin
  per mole of initial pyruvate. The article discusses normalization in the bacterial
  E1 comparison. The data do not identify which assumption fails for yeast D28A.
- The 1999 study was available as an indexed abstract. The 2001 paper describes the
  tagged proteins and the indirect activity assay. Neither measurement determines
  the acetolactate enantiomeric ratio for Ilv2.
- The two Ilv2 forms in the strain with a truncated allele migrated together. The
  position of the band cannot distinguish the contribution of each allele. Fractionation
  does not determine the location of catalysis.
- The fermentation study reports total diacetyl after heating. It cannot quantify
  the free diacetyl available before heating or trace its transfer to a particular
  reductase.
- The thesis and the article describe overlapping experiments. Their kinetic estimates
  use different fits. Oye3 activity was undetectable at low micromolar diacetyl in
  the thesis, whereas the product assay used millimolar substrate.
- The article gives 5 mM NADPH in the chromatography methods and 10 mM in the Figure
  4 legend. The kinetic methods extend to 128 mM diacetyl and the Figure 5 legend
  to 64 mM. I retained both descriptions. The printed specificity values also disagree
  with the text for Oye3.
- The omission control in Figure 4B used Oye1. The authors report prolonged incubations
  for Oye1 and Oye2 only. The chromatograms do not establish product configuration
  or exclude further reduction by Oye3.
- The S288C proteins supply reference identities. The spectra support oxidized FMN
  binding but cannot establish the ionic state of the bound cofactor. The FMN charge
  follows ChEBI.
- The double deletion retained diacetyl clearance. Its doubling time measures growth
  under exposure. Neither observation partitions cellular flux among the reductases.
  The second residual activity peak remains unidentified.
- The two probes distinguish the reference transcripts in a pairwise comparison. This
  comparison cannot rule out other hybridization targets or sequence differences in
  FY834.
- The RNA comparisons show the effects of deleting each locus. The short interval
  between the two genes leaves open local effects of the disruption. The study does
  not demonstrate a direct interaction between their protein products and the neighboring
  promoters.
- Figure 6 reports means and standard deviations. The approximate percentages follow
  the authors’ text. They do not give absolute transcript counts or a measure of enzyme
  abundance.
- The negative Bdh2 comparisons have no stated numerical detection limit. The tagged
  preparations have distinct stability and activity constraints. Testing a diol and
  acetoin does not resolve the separate UniProt annotation for diacetyl.
- The shared literature retrievals failed. I checked the retained article PDF and
  the public NCBI and UniProt records. The V5 full-text lookup returned a download
  page, so its comparison remains limited to the indexed abstract. CBORG tools were
  unavailable.
- The authors attributed the lower turnover to storage. Repeating the assay after
  a new purification also changes the preparation. The comparison cannot establish
  a molecular mechanism for the activity loss.
- The kinetic methods describe several tagging arrangements. I could not establish
  an exact tag and strain combination for each enzyme in the storage comparison. The
  Pdc6 row gives no standard error for either parameter.
- The six peptides distinguish the three reference isozymes in a pairwise check. I
  did not infer specificity against the whole yeast proteome. The earlier targeted
  assay detected neither Pdc5 peptide, and I could not determine which peptide measurements
  underlie the later Pdc5 estimate.
- The model sums three sources of acetaldehyde. It has no acetoin reaction, and the
  fitted rates cannot determine acetoin production by an individual enzyme.
- The shared catalog calls did not supply the articles. I checked the institutional
  resolver and inspected the open kinetic article and model supplement. I read the
  earlier proteomics paper through PMC. Its checksum covers the selected strain and
  Pdc paragraphs. I could not verify its supplementary tables or use CBORG.
- The commercial strain comparisons report endpoint concentrations with no strain-specific
  uncertainty intervals in Table 2. The sign of the diol change differs in K1M. No
  tracer quantifies the contribution of either acetoin pathway.
- The V5 deletion comparison does not resolve the acetoin enantiomers. Its combined
  active-diol column cannot supply a separate R,R value. The diacetyl measurements
  have different units from the acetoin measurements.
- The high-sugar time course represents one run. The summary table describes two experiments.
  The preliminary series does not predict a consistent advantage of the altered coenzyme
  specificity across all conditions.
- I verified the commercial strain values in the public article and retained a structured
  extract of the selected Table 2 columns. A separate request for the standalone table
  returned a browser check. The coenzyme paper and the cross-yeast Pdc comparison
  were available to me only at abstract scope.
- Shared retrieval was incomplete or failed. I checked the local and transferred catalogs,
  institutional resolver, public articles, reviewed protein records and retained proteome.
  CBORG was unavailable. The evidence remains local.
- The fluorescence estimates come from the printed axis and bar heights. The study
  reports three independently grown samples. A bar unresolved at this scale cannot
  establish zero expression. Differences in plotted means do not establish statistical
  significance.
- The THI2 and THI3 deletions test genetic dependence. The 59A allelic comparison
  uses a separate background and fermentation conditions. The measurements cannot
  establish direct repression by either protein.
- The short promoter comparison in S3 Fig. uses C. glabrata. Its direction cannot
  substitute for the S. cerevisiae response. S4 Fig. compares lengths under starvation
  only.
- The isolated Pdc2 binding experiment used a fragment and varied thiamine diphosphate
  and magnesium together. The tethered activation assay used a Gal4 construct. These
  experiments leave the composition and activity of the native promoter complex open.
- I could inspect only the abstract of the 2026 study of 2-deoxyglucose sensitivity.
  It cannot support assignment of a specific PDC5 assay, strain or C-terminal boundary.
  The partial PDC2 deletion study discusses acetoin without reporting it as a measured
  endpoint.
- The retained 2000 abstract reports product assignments and kinetics. I also checked
  the available article text for the figure and kinetic table. I did not independently
  read peak areas from the chromatograms. The later paper describes R-acetoin production
  from the R,R-diol without showing those data.
- The 1990 purification and the 2001 growth study were available as abstracts. Matching
  selectivity at one stereocenter cannot establish that the earlier four-subunit preparation
  was the YAL060W homodimer. Growth on a diol does not quantify its conversion to
  acetoin.
- The FY834 staining method mentions a mixture of diols while the legend specifies
  the R,R-diol. I used the band pattern only to compare activity across samples. Balanced
  equations and purified enzyme rates cannot establish the relative fluxes in a culture.
- The two fusion studies were available here as indexed abstracts. The 1993 abstract
  is truncated. I could not verify the complete fusion sequence or match the assay
  preparation to an individual revertant.
- The distance comparison uses the deposited coordinates. It does not refine the ligands
  against density, measure affinity or predict the effect of replacing Tyr157.
- The Figure 4 legend in the 2012 study reverses IMZ030 and IMZ031 relative to Tables
  1, 4 and 5. That figure concerns ketoisocaproate. The pyruvate assignments rely
  on Tables 1 and 4.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20270101T152752Z-yeast-acetoin-stereochemistry
  relationship: The previous review separated the two Bdh1 oxidation reactions from
    acetoin formation by decarboxylases. This review checks whether the decarboxylase
    structures distinguish the candidate isozymes.
notes:
- I checked all 14 ligand positions against the deposited atoms. The 5 Å comparison
  includes residues from both subunits at the catalytic site and excludes waters and
  cofactors.
- The three detailed mechanisms and the distinction between diol oxidation and carbon–carbon
  bond formation are unchanged. I checked the intervening identifier additions against
  the previous review.
```
