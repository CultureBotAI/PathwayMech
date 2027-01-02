# Can the three forms of thiamine identify the yeast phosphatase that supplies Thi80?

- Review: 20270102T014305Z-yeast-thiamine-vitamer-pools-0101
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2027-01-02T01:42:58.275620Z
- Finished UTC: 2027-01-02T01:43:05.478224Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 72 hours without added thiamine, all 48 strains had detectable intracellular thiamine diphosphate. In 13 strains free thiamine was also detectable while the monophosphate was below detection. A separate deletion experiment found no significant rise in monophosphate after loss of Cto1. The pool measurements leave the rate and enzyme of intracellular hydrolysis unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: I reviewed the complete S. cerevisiae thiamine record, all three detailed mechanisms, all seven protein mappings and all three open findings. I compared intact thiamine forms in whole cells and medium with the Cto1 deletion study and checked four balanced reactions.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ed89438e754f58257f26ea9959200efd5882f2ae.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-17 | data/pathways/thiamine-biosynthesis.yaml | maintained | thiamine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | Rendered all 330 records. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-17 | All source mappings agree with the earlier export. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-thiamine-vitamer-pools-0101/kgx | passed | True | gomodel:YeastPathways_PWY3O-17 | The independently exported 21,132 edges and 6,877 nodes match the page downloads. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-17 | Ruff checks passed. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-17 | The closed schema validated 330 records. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-17 | All identifier and label policies passed for 330 records. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-17 | History checks passed for all record events. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | All 330 records agree with the generated pages. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-17 | Project validation passed for all 330 records. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-17 | 8527 passed, 3 skipped, 22 warnings. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-17 | The curation commit passed whitespace checks. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-17.

The pathway contains 84 participants, 18 reactions, 268 edges, 42 predictions, 155 references and seven protein mappings. Three detailed mechanisms retain 27 edges and 171 evidence entries.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-17.

Six strains had only detectable diphosphate. The remaining 42 contained free thiamine. Of those 42, 29 had measurable monophosphate and 13 lacked a detectable monophosphate signal. This pattern is compatible with rapid conversion or a small intermediate pool. It does not identify the reaction rate.

The survey separates three thiamine forms in both whole cells and the supernatant. The BY4741 experiment compares whole cells with and without Cto1. The two experiments differ in strain coverage and extraction method. Neither measures a cytosolic rate. In a common pool the three modeled conversions could return thiamine monophosphate, free thiamine and diphosphate to their initial amounts while consuming ATP. Periplasmic Pho3 would require transport to feed the intracellular kinase.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-17.

Purified Cto1 hydrolyzes thiamine monophosphate. A whole-cell measurement cannot assign a share of this hydrolysis to Cto1. The direct product of Thi13, the native enzyme that cleaves the adenylated thiazole and the timing of carbon loss remain unresolved.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-17.

All 268 pathway links and 27 detailed links reach the expected entries. The other 20,864 exported pathway edges, all 6,877 nodes and all seven protein mappings are unchanged.

## Findings

### thi13-net-chemistry: THI13 supports the aerobic HMP branch while its complete enzyme chemistry remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-thi13-net-chemistry.

The IFO 1234 spectra and earlier isotope studies identify precursors of the pyrimidine. The aerobic phenotype of RWY11 supports the contribution of THI13. The experiments do not measure atom transfer by isolated Thi13 or determine its products, metal occupancy and redox balance.

Disposition: The survey measures intact vitamin forms after ring coupling. It cannot tell whether Thi13 supplies free hydroxymethylpyrimidine or its phosphate. The aerobic growth comparison still leaves the direct products and redox stoichiometry unresolved.

### adt-conversion: The yeast enzyme and physiological steps connecting ADT to thiazole phosphate remain unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-adt-conversion.

Yeast Thi4 forms a carboxylated product. An added hydrolase can cleave isolated ADT. A separate assay used its tautomer. Neither identifies the native yeast enzyme or establishes whether carbon loss precedes Thi6 coupling.

Disposition: The net equation for coupling starts from thiazole phosphate. The survey did not measure the fate of the carboxyl group in the Thi4 product. Cleavage in a yeast preparation and the timing of decarboxylation remain unresolved.

### cytosolic-tmp-phosphatase: The physiological contribution of cytosolic Cto1 to de novo TMP hydrolysis remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase.

Cto1 hydrolyzes TMP in vitro. Both GFP imaging and fractionation support a cytosolic pool. The BY4741 deletion comparison did not show a significant increase in TMP. The contribution of Cto1 to de novo synthesis in living yeast remains unresolved.

Disposition: The 48-strain survey resolved monophosphate in 29 strains. The other 19 still contained diphosphate. The BY4741 deletion study found no significant monophosphate increase. Neither study measured flux through Cto1. A cytosolic cycle could consume ATP without changing any of the three vitamin pools.

## Recommended Actions And Acceptance Checks

### resolve-thi13-net-chemistry

Seek direct measurements on sequence-identified Thi13 for substrates, products and redox stoichiometry. Retain the established aerobic genetic phenotype and the separately measured Thi5 structures.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

### resolve-adt-conversion

Seek direct measurements of ADT cleavage and thiazole-phosphate formation with a defined yeast preparation. Establish which yeast proteins and products participate and where decarboxylation occurs.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

### resolve-cytosolic-tmp-phosphatase

Find direct organism-specific evidence linking Cto1 or another phosphatase to de novo TMP turnover in living yeast. Preserve the independently measured cytosolic distribution, the recombinant metal assay results and the separate Pho3 salvage reaction.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/thiamine-biosynthesis.yaml; Complete native record and the mechanisms under RXN3O-401, RXNQT-4301 and THI-P-SYN-RXN. | supports | The pathway contains 84 participants, 18 reactions, 268 edges, 42 predictions, 155 references and seven protein mappings. Three detailed mechanisms retain 27 edges and 171 evidence entries. |
| predecessor | reviews/structured/20270101T212229Z-yeast-thi13-product-0101/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The preceding review distinguished free hydroxymethylpyrimidine from its phosphate and examined the kinase requirements of both routes. All three major findings remained open. |
| projection | pages/records/gomodel_YeastPathways_PWY3O-17.html; Complete thiamine page and all three reaction diagrams, with the corresponding KGX node contexts and edge rows. | supports | All 268 pathway links and 27 detailed links reach the expected entries. The other 20,864 exported pathway edges, all 6,877 nodes and all seven protein mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-thiamine-vitamer-pools-0101-application.json; Thiamine record, predecessor, source readings and generated history. | supports | The edit adds the full strain survey and 24 evidence entries across eight edges. The record has 1,691 direct evidence entries and 184 on endpoint qualifiers. All endpoints, coefficients and prediction labels are unchanged. |
| thi6-history | PMID:7982968; Nosaka et al., p. 30510, Introduction, and p. 30511, Table I. | supports | The enzyme locus once called thi4 was renamed THI6. The authors identify ATR4 as thi6-1. This strain does not assign the coupled activities to the modern THI4 gene. |
| thi6-separation | PMID:7982968; Nosaka et al., Table I and Figures 3 and 4, pp. 30511–30514, and Discussion on p. 30515. | supports | Intact THI6 restored both enzyme activities in NKC4. ATR7 retained TMP synthase with undetectable thiazole kinase activity. It grew in the omission test with the free pyrimidine and thiazole. This constrains the need for salvage but does not identify the de novo source of thiazole phosphate. |
| thi6-native | PMID:8394314; Kawasaki, pp. 5155–5157, Table 3 and Figure 3, IFO 10483. | supports | The two activities copurified. Apparent native and subunit masses of 470 and 60 kDa suggested an octamer. The author notes a different earlier estimate of 337 kDa. |
| thi6-substrates | PMID:8394314; Kawasaki, Figure 5 on p. 5157 and the substrate comparison on p. 5156. | supports | Purified yeast enzyme formed TMP with HMP-PP and thiazole phosphate. HMP-P failed to replace HMP-PP. The arm using free hydroxyethylthiazole and ATP produced 35.7% as much TMP at two hours. |
| thi6-metal | PMID:8394314; Kawasaki, p. 5157, Table 4, metal substitutions in the thiazole kinase assay. | supports | Cobalt and manganese supported 103% and 42.7% of the kinase activity with magnesium. This panel does not test the metal specificity of the TMP coupling reaction. |
| thi6-occupancy | UniProtKB:P41835; Reviewed S288C protein, /comments/6, cofactor and note. | supports | The magnesium identity and one ion per subunit annotation each carry ECO:0000250. Activity with magnesium does not establish occupancy. |
| thi20-thi21-coupling | PMID:15614489; Kawasaki et al., pp. 157–159, protein preparation and coupled assay, and p. 160, Figure 4, closed diamonds and circles. | supports | In separate pairs with Thi6, full-length Thi20 and Thi21 gave 43% and 11% conversion from HMP-P at two hours. TMP is the measured product. The result supports both kinase alternatives downstream of pyrimidine synthesis. |
| thi80-extract | PMID:1849514; Nishimura et al., pp. 2716–2717, crude extract assay, and p. 2718, Table 1. | supports | With thiamine and ATP in the assay, NTR7 retained about 24% of the parental pyrophosphokinase activity. This is a comparison between extracts from thi80-1 and IFO 10482. |
| thi80-pools | PMID:1849514; Nishimura et al., p. 2718, Table 2, columns with supplemental thiamine. | supports | Means in the parent and NTR7 were 65.5 and 239.6 µM free thiamine, 8.0 and 5.4 µM TMP and 106.7 and 59.8 µM TPP. These are cellular pools. The source does not assign their change to a specific TMP phosphatase. |
| thi80-fusion | PMID:8394343; Nosaka et al. 1993, pp. 17441, 17443–17445, expression and assay text, Sequence 1 and Results on Figure 4B. | supports | Crude JM105 extracts expressing the extended THI80 product formed TPP with thiamine and ATP. The authors detected no activity in the uninduced control. The fusion contains three additional N-terminal residues. |
| thi80-substrate | PMID:8394343; Nosaka et al. 1993, p. 17444, Results following the Figure 4B comparison. | supports | The authors report that TMP failed to replace thiamine in the induced preparation. This result supports a free-thiamine intermediate. The text explicitly states that the control data are not shown. |
| thi80-dimer | PMID:11435118; Indexed abstract, Results and Conclusions, crystal structure of the yeast enzyme. | supports | The authors describe a homodimer with two active sites at the interface. The ATP site is proposed. |
| thi80-bound | DOI:10.2210/pdb1ig0/pdb; 1IG0, _entity_poly, _struct_ref_seq, _pdbx_struct_assembly, _atom_site, _pdbx_unobs_or_zero_occ_residues and both _struct_site_gen lists. | supports | The dimer contains VIB A 702 and VIB B 701, two thiamine molecules. Each annotated site includes both protein chains. ATP is absent from the model. The deposition describes a different preparation from the activity fusion. The model lacks coordinates for Met1 and Ser2 in chain A. |
| thi80-sequence | UniProtKB:P35202; S288C THI80, /sequence/value and cross-references to SGD:S000005669 and PDB 1IG0. | supports | The reviewed P35202 sequence has 319 residues and matches the deposited 1IG0 polymer. The entry maps both chains to positions 1–319 and links the yeast protein to SGD:S000005669. |
| cto1-tagged-location | PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/downloads; Proteome Summary workbook, Sheet1 header and row 2586, A/B and F/K/P/U/V/AA. | supports | The YCR015C fluorescence strain has a cytosol assignment in control medium, three environmental stresses and the two further genetic conditions. |
| cto1-microscopy-design | DOI:10.1093/nar/gkt933; Original atlas publication, p. D726, GFP collection and quantitative fluorescence. | supports | The atlas used C-terminal GFP fusions under natural promoters. Protein distribution can be interpreted independently of enzymatic activity. |
| cto1-metal-activation | DOI:10.1074/jbc.M115.657916 supplemental material; Publisher supplement, Tables 5–6, pp. 9, 12–13: row 9 YCR015C, column headings and footnotes. | supports | Substrate kinetics and separate Mg²⁺ and Mn²⁺ titrations establish recombinant TMP hydrolysis under each assay condition. Native occupancy and binding stoichiometry remain unresolved. |
| cto1-deletion-data | DOI:10.1074/jbc.M115.657916 supplemental material; Publisher supplement, figure legend p. 2 and Figure 2 p. 4. | supports | Three independent BY4741 and ycr015c deletion cultures were assessed by HPLC. The authors report no significant rise in TMP; the plotted whole-cell concentrations do not assign physiological flux. |
| cto1-cellular-assay | PMID:26071590; Methods: HPLC determination of thiamine and its phosphates; YCR015C Results and Fig. 2. | supports | The recombinant assays used an affinity-purified bacterial expression product. The separate identified yeast deletion comparison used defined medium without thiamine. |
| thi4-bound-adt | PMID:16734458; Original Figure 1a–d. Thi4-bound metabolites and purified peak A, NMR and negative-ion MS. | supports | Recombinant yeast Thi4 released four peaks on denaturation. Purified peak A gave the adenylated thiazole spectral assignment, with ions at m/z 595 and 297. |
| adt-assay-cleavage | PMID:16734458; Original Figure 2a–c. Compare the paired UV traces in 2b with the separate coupled fluorescence analysis in 2c. | supports | Added nucleotide pyrophosphatase consumed isolated ADT and produced peaks labeled AMP and compound 3, the carboxylated thiazole phosphate. The no-enzyme control retained ADT. ThiE, HMP-PP and oxidation yielded a thiochrome-phosphate readout with low background in the no-HMP-PP control. |
| adt-assay-preparations | DOI:10.1021/ja061413o.s001; Supporting information pp. S1–S2, sections A–H. The purified compound A assay in section G refers to the enzyme and control in section C. | supports | Full-length yeast Thi4 was expressed in E. coli BL21(DE3). The cleavage reaction used a commercial snake-venom nucleotide pyrophosphatase. The authors describe a magnesium-only control and a separate reagent-only analysis. |
| thi4-crystal-product | PMID:16734458; Original Figure 3a–b, bound compound 2 and composite omit density. | supports | The ligand is positioned beside Arg301. The density supports the carboxylated thiazole moiety of the intact Thi4-bound adenylated product. |
| thi4-2gjc-assembly | DOI:10.2210/pdb2gjc/pdb; 2GJC deposited mmCIF, gene-source strain, expression host, _struct_ref_seq, AHZ, AC1/AC2 binding sites and biological assembly 1. | supports | 2GJC identifies S288C Thi4 and E. coli expression. The two deposited protein chains match P32318. Both have a site for AHZ, and the author-defined biological assembly is an octamer. These are structural observations on the crystal preparation. |
| thi13-only-aerobic-phenotype | PMID:12777485; Table 1, p. 1448, BY4705 and RWY11–RWY16. Figure 7a–c, p. 1455, genotype key and aerobic growth on supplemented media. | supports | RWY11 retains THI13 as its sole intact family member. With pyridoxine and no thiamin, RWY11 grew comparably to BY4705. The quadruple mutant RWY15 grew minimally. Adding hydroxymethylpyrimidine restored RWY15 growth. |
| thi13-only-rna-response | PMID:12777485; Table 5, p. 1456, RWY11 column. Slot-blot hybridization and PhosphorImager normalization in the adjacent text. | supports | With only THI13 intact, the normalized hybridizing mRNA signal was 100 without thiamin, 7 with thiamin, 8 with HMP and 40 with HET. Percentages use the unsupplemented signal for the same strain; they do not compare absolute transcript levels between strains. |
| thi5-comparator-4h65 | DOI:10.2210/pdb4h65/pdb; PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn. Author residue and chain identifiers. | supports | The SeMet-labelled preparation has selenomethionine at residue 37 in chains A and B. Its polymer sequence contains K240S, E241G and Q317T relative to reviewed Thi5 and a C-terminal hexahistidine tag. |
| thi5-comparator-4h67 | DOI:10.2210/pdb4h67/pdb; PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn. Author residue and chain identifiers. | supports | All eight chains retain Met37 and the deposited polymer carries K240S, E241G and Q317T relative to Thi5, plus a C-terminal hexahistidine tag. PLP is modeled in author chain B. |
| thi5-comparator-4h6d | DOI:10.2210/pdb4h6d/pdb; PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn. Author residue and chain identifiers. | supports | The PLP-soaked crystal has Met37 in all eight chains, E101K, D102S and Q317T relative to Thi5, and a C-terminal hexahistidine tag. The deposit links PLP to Lys62 in author chains A, B, E and H. |
| thi13-gene | Entrez:851353; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon fields. | supports | The THI13 gene at YDL244W links to SGD S000002403. The reviewed Q07748 sequence entry links the same gene and SGD identifiers. |
| thi4-gene | Entrez:853047; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon fields. | supports | The THI4 gene at YGR144W links to SGD S000003376. The reviewed P32318 sequence entry links the same gene and SGD identifiers. |
| thi6-gene | Entrez:855887; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon fields. | supports | The THI6 gene at YPL214C links to SGD S000006135. The reviewed P41835 sequence entry links the same gene and SGD identifiers. |
| thi20-gene | Entrez:854099; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon fields. | supports | The THI20 gene at YOL055C links to SGD S000005416. The reviewed Q08224 sequence entry links the same gene and SGD identifiers. |
| thi80-gene | Entrez:854314; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon fields. | supports | The THI80 gene at YOR143C links to SGD S000005669. The reviewed P35202 sequence entry links the same gene and SGD identifiers. |
| thi21-gene | Entrez:855870; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon fields. | supports | The THI21 gene at YPL258C links to SGD S000006179. The reviewed Q08975 sequence entry links the same gene and SGD identifiers. |
| pho3-gene | Entrez:852389; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon fields. | supports | The PHO3 gene at YBR092C links to SGD S000000296. The reviewed P24031 sequence entry links the same gene and SGD identifiers. |
| hst1-sequence | UniProtKB:P53685; UniProtKB 2026_04, entry 211, organism, gene, sequence and SGD and GeneID links. | supports | HST1 at YOL068C identifies the 503-residue S288C reference protein, with SGD S000005429 and Entrez 854086. Tags, variants and experimental backgrounds are specified at the relevant edges. |
| thi3-sequence | UniProtKB:Q07471; UniProtKB 2026_04, entry 190, organism, gene, sequence and SGD and GeneID links. | supports | THI3 at YDL080C identifies the 609-residue S288C reference protein, with SGD S000002238 and Entrez 851479. Tags, variants and experimental backgrounds are specified at the relevant edges. |
| thi2-sequence | UniProtKB:P38141; UniProtKB 2026_04, entry 171, organism, gene, sequence and SGD and GeneID links. | supports | THI2 at YBR240C identifies the 450-residue S288C reference protein, with SGD S000000444 and Entrez 852542. Tags, variants and experimental backgrounds are specified at the relevant edges. |
| pdc2-sequence | UniProtKB:P32896; UniProtKB 2026_04, entry 193, organism, gene, sequence and SGD and GeneID links. | supports | PDC2 at YDR081C identifies the 925-residue S288C reference protein, with SGD S000002488 and Entrez 851654. Tags, variants and experimental backgrounds are specified at the relevant edges. |
| thi-rna-array | PMID:16194233; pp. 468–470 and 476–477, microarray analysis, Tables 1–2, footnotes and strain definitions. | supports | The X2180-1A signals for THI13, THI4, PHO3, THI20, THI6, THI21 and THI80 increased at low thiamine. THI4 saturated. The Results and general methods differ on the low concentration, 1 and 10 nM respectively. |
| thi3-tdp-comparison | PMID:16194233; pp. 472–477, Figs. 2–4 and 7, Tables 4 and 6, expression and purification methods. | supports | His-tagged Thi3 variants gave altered regulatory responses in NKC18. The amounts of TDP in INVSc1 preparations disagree with the printed molar ratios at the reported mass. The pull-down varied TDP and magnesium together. These observations motivate the sensing prediction but leave occupancy and the isolated TDP effect open. |
| thi-recruitment | PMID:22404710; pp. 141–144, strain and plasmid definitions, ChIP, Fig. 1a–d and associated Results. | supports | ChIP with V5-tagged Thi2 or Pdc2 detected THI4, PHO3 and THI20 upstream DNA. At THI4, the two proteins were tested with different amplicons. The Pdc2 comparison across thiamine levels at THI4 gave P = 0.076. The PDC5 binding assay does not establish base contacts at these THI loci. |
| thi-yfp-comparison | PMID:37285346; Methods and pp. 9–10, Fig. 4A, S. cerevisiae THI4 and THI20 promoter fusions. | supports | Loss of Thi2, Thi3 or Pdc2 greatly reduced starvation induction at THI20. THI4 retained substantial activity in the thi2 mutant. An ADH1-driven PDC1 copy supported the PDC2 disruption. The authors did not measure PHO3 in this comparison. |
| thi-yfp-inventory | DOI:10.1371/journal.pone.0286744.s001; S1 Table, Sheet1 A5:B10, A60:B60 and A68:B70. | supports | The inventory distinguishes DC235 and DC311 and identifies DB411 as the PDC1 bypass. DB266 and DB439 encode the THI4 and THI20 reporters. The list does not label individual bars or establish a PHO3 result for DB426. |
| hst1-repression | PMID:20439498; PMC2897578, strains, RT-PCR and ChIP methods and Results accompanying Figs. 4–6. | supports | The deletion measurements used the JB740 background. RNA values were normalized to ACT1. The chromosomal C-terminal 13Myc tag identifies the Hst1 preparation in the promoter assay. Paralog discrimination for the THI13 readout remains uncertain. |
| hst1-rna | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e94f/2897578/69642958105b/zmb9991086680004.jpg; PMC2897578, Fig. 4A and B, wild type and single hst1 deletion bars. | supports | The hst1 deletion increased the THI4 signal above five times wild type and the THI13 signal above twice wild type. The double mutants are separate comparisons. |
| hst1-association | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e94f/2897578/0464b5216cb6/zmb9991086680005.jpg; PMC2897578, Fig. 5A, B and F, THI4 regions and ATS1 control. | supports | THI4 region A, at −800 to −747, is enriched in the Hst1 pull-down. The other promoter studied here was THI71. There is no THI13 recruitment measurement in this figure. |
| hst1-histones | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e94f/2897578/f6a1635d0af3/zmb9991086680006.jpg; PMC2897578, Fig. 6A, H4 and H3 acetylation at THI4. | supports | HST1 deletion increased the histone H4 acetylation signal upstream of THI4. The H3 comparison showed no corresponding increase. |
| thi13-hmp-response | PMID:12777485; Tables 1 and 5, RWY11 genotype and THI5-family probe. | supports | In the strain retaining THI13 alone, the signals with HMP or thiamine were 8 and 7 relative to 100 without supplementation. Genotype narrows the assignment of the family probe. |
| thi6-growth-history | PMID:1849514; PMC207844, pp. 2717–2718, extract assay, Tables 1 and 2. | supports | Growth with thiamine reduced subsequent TMP synthesis activity from 37.2 to 0.9 in the parent and from 35.7 to 14.1 in the thi80-1 strain in the tabulated units. The comparison does not measure acute inhibition of purified Thi6. |
| thi20-both-steps | PMID:15967475; Indexed abstract, HMP and ATP incubation and kinase assignments. | supports | The authors assign both HMP and HMP phosphate kinase activities to yeast Thi20. The abstract does not resolve the preparation or the separate rates. |
| pho3-competition | PMID:2407294; Indexed abstract, results (a) and (b), thiamine phosphate substrates at pH 5. | supports | Free thiamine competitively inhibited TMP hydrolysis with a reported Ki of 2.2 µM. This observation concerns the periplasmic acid phosphatase and does not identify the physiological route for de novo TMP turnover. |
| kinase-pairs | PMID:15614489; Kawasaki et al., pp. 157–160, enzyme assay and Figs. 3–4. | supports | Myc/His-tagged Thi20 and Thi21 were tested separately with Thi6. The two-hour conversions from HMP and HMP-P were 26% and 43% for Thi20 and 1% and 11% for Thi21. Hydrolysis of TMP preceded fluorescence measurement. The assay did not measure physical transfer between paralogs. |
| kinase-rescue | PMID:15614489; Kawasaki et al., pp. 157 and 160–161, Table 2 and Figs. 5–6. | supports | The double deletion lost detectable activity from HMP. C-terminal V5 constructs of THI20 and THI21 restored 192.5 and 15.8 pmol/min/mg in separate yeast extract assays. Both single mutants grew without added thiamine. |
| tmp-separation | PMID:4289400; Lewin, pp. 39–42, assay methods and Table III, rows 3–4. | supports | Chromatography separated free thiamine and TMP in a baker’s yeast fraction. From HMP-PP and thiazole phosphate the preparation gave 12.4 and 3.8 nmol, respectively. With pyridoxal the products shifted to 3.3 and 11.5 nmol. |
| tmp-hydrolysis | PMID:4289400; Lewin, pp. 39–42, thiochrome assay and Table IV, experiment I and footnote. | supports | The ammonium sulfate fraction of yeast autolysate released 20.6 nmol thiamine per mL from TMP without pyridoxal and 8.2 with 10 mM pyridoxal. Experiment II concerns a calf preparation. The study establishes extract activity without assigning a catalyst. |
| tmp-first-product | PMID:13807175; Camiener and Brown, OpenAlex W1825071869, abstract_inverted_index, positions 0–92. | supports | The indexed article opening identifies TMP as the initial coupling product. Its conversion to free thiamine precedes diphosphate synthesis. The available text does not establish the identity or intracellular location of the phosphatase. |
| tpk-balanced | RHEA:11576; Rhea RDF, 11577/rh:substrates → 11576_L/rh:contains1 → Participant_11576_compound_4164/rh:compound → Compound_4164. / Rhea RDF, 11577/rh:products → 11576_R/rh:contains1 → Participant_11576_compound_5328/rh:compound → Compound_5328. | supports | Rhea 11577 assigns thiamine (CHEBI:18385) to the substrates with coefficient 1. Rhea 11577 assigns thiamine diphosphate (CHEBI:58937) to the products with coefficient 1. |
| hmpp-phosphorylation | RHEA:19893; Rhea RDF, 19894/rh:substrates → 19893_L/rh:contains1 → Participant_19893_compound_1332/rh:compound → Compound_1332. / Rhea RDF, 19894/rh:products → 19893_R/rh:contains1 → Participant_19893_compound_4541/rh:compound → Compound_4541. | supports | Rhea 19894 assigns 4-amino-2-methyl-5-(phosphooxymethyl)pyrimidine (CHEBI:58354) to the substrates with coefficient 1. Rhea 19894 assigns 4-amino-2-methyl-5-(diphosphooxymethyl)pyrimidine (CHEBI:57841) to the products with coefficient 1. |
| thi6-pairing | RHEA:22328; Rhea RDF, 22329/rh:substrates → 22328_L/rh:contains1 → Participant_22328_compound_5335/rh:compound → Compound_5335. / Rhea RDF, 22329/rh:substrates → 22328_L/rh:contains1 → Participant_22328_compound_4541/rh:compound → Compound_4541. / Rhea RDF, 22329/rh:products → 22328_R/rh:contains1 → Participant_22328_compound_5658/rh:compound → Compound_5658. | supports | Rhea 22329 assigns 4-methyl-5-(2-phosphooxyethyl)-thiazole (CHEBI:58296) to the substrates with coefficient 1. Rhea 22329 assigns 4-amino-2-methyl-5-(diphosphooxymethyl)pyrimidine (CHEBI:57841) to the substrates with coefficient 1. Rhea 22329 assigns thiamine phosphate (CHEBI:37575) to the products with coefficient 1. |
| hmp-phosphorylation | RHEA:23096; Rhea RDF, 23097/rh:substrates → 23096_L/rh:contains1 → Participant_23096_compound_2080/rh:compound → Compound_2080. / Rhea RDF, 23097/rh:products → 23096_R/rh:contains1 → Participant_23096_compound_1332/rh:compound → Compound_1332. | supports | Rhea 23097 assigns 4-amino-5-hydroxymethyl-2-methylpyrimidine (CHEBI:16892) to the substrates with coefficient 1. Rhea 23097 assigns 4-amino-2-methyl-5-(phosphooxymethyl)pyrimidine (CHEBI:58354) to the products with coefficient 1. |
| tmp-roles | RHEA:47948; Rhea RDF, 47949/rh:substrates → 47948_L/rh:contains1 → Participant_47948_compound_5658/rh:compound → Compound_5658. / Rhea RDF, 47949/rh:substrates → 47948_L/rh:contains1 → Participant_47948_compound_1283/rh:compound → Compound_1283. / Rhea RDF, 47949/rh:products → 47948_R/rh:contains1 → Participant_47948_compound_4164/rh:compound → Compound_4164. / Rhea RDF, 47949/rh:products → 47948_R/rh:contains1 → Participant_47948_compound_5518/rh:compound → Compound_5518. | supports | Rhea 47949 assigns thiamine phosphate (CHEBI:37575) to the substrates with coefficient 1. Rhea 47949 assigns H2O (CHEBI:15377) to the substrates with coefficient 1. Rhea 47949 assigns thiamine (CHEBI:18385) to the products with coefficient 1. Rhea 47949 assigns phosphate (CHEBI:43474) to the products with coefficient 1. |
| thi4-residue-states | RHEA:55708; Rhea RDF, 55709/rh:substrates → 55708_L/rh:contains1 → Participant_55708_compound_14264/rh:compound → Compound_14264. Compound_14264/rh:reactivePart → Compound_14264_rp1/rh:chebi. / Rhea RDF, 55709/rh:products → 55708_R/rh:contains1 → Participant_55708_compound_14265/rh:compound → Compound_14265. Compound_14265/rh:reactivePart → Compound_14265_rp1/rh:chebi. / Rhea RDF, 55709/rh:products → 55708_R/rh:contains1 → Participant_55708_compound_14262/rh:compound → Compound_14262. | supports | Rhea 55709 assigns [ADP-thiazole synthase]-L-cysteine (RHEA-COMP:14264) to the substrates with coefficient 1. The reactive residue is CHEBI:29950. The whole protein carries that residue. Rhea 55709 assigns [ADP-thiazole synthase]-dehydroalanine (RHEA-COMP:14265) to the products with coefficient 1. The reactive residue is CHEBI:90873. The whole protein carries that residue. Rhea 55709 assigns ADP-5-ethyl-4-methylthiazole-2-carboxylate (CHEBI:139151) to the products with coefficient 1. |
| thiazole-phosphorylation | RHEA:24212; Rhea RDF, 24213/rh:substrates → 24212_L/rh:contains1 → Participant_24212_compound_1006/rh:compound → Compound_1006. / Rhea RDF, 24213/rh:substrates → 24212_L/rh:contains1 → Participant_24212_compound_6372/rh:compound → Compound_6372. / Rhea RDF, 24213/rh:products → 24212_R/rh:contains1 → Participant_24212_compound_5335/rh:compound → Compound_5335. / Rhea RDF, 24213/rh:products → 24212_R/rh:contains1 → Participant_24212_compound_2710/rh:compound → Compound_2710. / Rhea RDF, 24213/rh:products → 24212_R/rh:contains1 → Participant_24212_compound_3249/rh:compound → Compound_3249. | supports | Rhea 24213 assigns 5-(2-hydroxyethyl)-4-methylthiazole (CHEBI:17957) to the substrates with coefficient 1. Rhea 24213 assigns ATP (CHEBI:30616) to the substrates with coefficient 1. Rhea 24213 assigns 4-methyl-5-(2-phosphooxyethyl)-thiazole (CHEBI:58296) to the products with coefficient 1. Rhea 24213 assigns ADP (CHEBI:456216) to the products with coefficient 1. Rhea 24213 assigns H(+) (CHEBI:15378) to the products with coefficient 1. |
| import-sidedness | RHEA:34919; Rhea RDF, 34921/rh:substrates → 34919_R/rh:contains1 → Participant_34919_compound_4164_out/rh:compound → Compound_4164. Participant_34919_compound_4164_out/rh:location. / Rhea RDF, 34921/rh:products → 34919_L/rh:contains1 → Participant_34919_compound_4164_in/rh:compound → Compound_4164. Participant_34919_compound_4164_in/rh:location. | supports | Rhea 34921 assigns coefficient 1 to thiamine (CHEBI:18385) as the extracellular substrate (Out). Rhea 34921 assigns coefficient 1 to thiamine (CHEBI:18385) as the intracellular product (In). |
| atlas-design | DOI:10.1093/nar/gkt933; Original article, first page (D726), Introduction, GFP library and scoring. See p. D727, localization categories. | supports | The atlas used C-terminal GFP fusions under the genes’ own promoters. The authors scored localization in 13 categories and reported a separate below-threshold designation. |
| atlas-filter | PMID:24150937; Sheet1 rows 2–5331, filter F for below threshold and compare columns K, P, U, V and AA. | supports | Among 2,429 rows below threshold in the control, 2,371 list cytosol in K, P and U and below threshold in V and AA. This recurrent pattern alone gives limited evidence for a specific protein location or a stress-induced shift. |
| thi13-thi80-locations | PMID:24150937; Sheet1 row 2803, columns A, B, D, F, K, P, U, V and AA. Compare the headings in row 1. / Sheet1 row 1961, columns A, B, D, F, K, P, U, V and AA. Compare the headings in row 1. | supports | The THI13 reporter was assigned to the cytosol in all six conditions. Its control median was 19.45. The THI5 reporter at YFL058W has a separate row (3667). The THI80 reporter was assigned to the cytosol in all six conditions. Its control median fluorescence was 26.55. |
| pho3-gfp-location | PMID:24150937; Sheet1 row 2380, columns A, B, D, F, K, P, U, V and AA. Compare the headings in row 1. | supports | All six localization columns for the PHO3 fusion list the vacuole. Column C describes the periplasmic function. The fluorescence screen does not test the integrity or catalytic activity of the imaged material. |
| regulator-atlas-locations | PMID:24150937; Sheet1 row 2034, columns A, B, D, F, K, P, U, V and AA. Compare the headings in row 1. / Sheet1 row 2222, columns A, B, D, F, K, P, U, V and AA. Compare the headings in row 1. | supports | All six assignments for the HST1 fusion are nuclear. Its control median was 22.44. PDC2 has a nuclear assignment in control medium, DTT, peroxide, nitrogen starvation and MA3. The Pup2-DAmP column instead lists the vacuole. |
| thi7-atlas-control | PMID:24150937; Sheet1 row 1003, columns A, B, D, F, K, P, U, V and AA. Compare the headings in row 1. | supports | In a separate collection the THI7 reporter was at the cell periphery under control conditions. Peroxide gave a punctate assignment. These categories do not distinguish all membrane compartments. |
| uptake-atlas-threshold | PMID:24150937; Sheet1 row 3634, columns A, B, D, F, K, P, U, V and AA. Compare the headings in row 1. / Sheet1 row 3056, columns A, B, D, F, K, P, U, V and AA. Compare the headings in row 1. | supports | YOR071C is below threshold in the control, Pup2-DAmP and MA3 columns. The DTT, peroxide and starvation columns list cytosol. These conditions differ from the targeted assays. YOR192C is below threshold in the control, Pup2-DAmP and MA3 columns. The DTT, peroxide and starvation columns list cytosol. These conditions differ from the targeted assays. |
| kinase-atlas-threshold | PMID:24150937; Sheet1 row 2404, columns A, B, D, F, K, P, U, V and AA. Compare the headings in row 1. / Sheet1 row 4894, columns A, B, D, F, K, P, U, V and AA. Compare the headings in row 1. | supports | YPL214C is below threshold in the control, Pup2-DAmP and MA3 columns. The DTT, peroxide and starvation columns list cytosol. These conditions differ from the targeted assays. YPL258C is below threshold in the control, Pup2-DAmP and MA3 columns. The DTT, peroxide and starvation columns list cytosol. These conditions differ from the targeted assays. |
| cleavage-product-detection | PMID:16734458; Figure 2a–b, substrate 2, AMP and compound 3, enzyme-treated and no-enzyme traces. / Figure 2a–c and paragraph beginning with the test of the thiazole moiety in compound 2. | supports | With nucleotide pyrophosphatase, the UV chromatogram contains peaks labeled AMP and compound 3. The no-enzyme trace retains intact compound 2. The scheme identifies compound 3 as the carboxylated thiazole phosphate. The cleavage mixture was tested with ThiE and HMP-PP. Detection of thiochrome phosphate followed coupling and oxidation. The authors propose loss of CO₂ after coupling. These traces do not show free decarboxylated Th-P before coupling. |
| thi6-coupling-order | PMID:20968298; Discussion, comparison of the THI6 product and substrate complexes and proposed mechanism. Compare the Results on the enzyme assays. | supports | The authors discuss a route in which the pyrimidine first reacts with a carboxylated thiazole phosphate and carbon dioxide is lost later. They leave the decarboxylation mechanism open. Their THI6 assays concern a different yeast species. |
| thi6-substrate-alternatives | UniProtKB:P41835; #/comments/4/reaction / #/comments/2/reaction, #/comments/3/reaction | supports | The reaction with Th-P and HMP-PP uses Rhea 22328. The thiazole substrate is CHEBI:58296. This entry assigns that reaction and the preceding thiazole kinase activity to the same protein. Two further EC 2.5.1.3 annotations join HMP-PP with a carboxylated thiazole phosphate, CHEBI:62899 or CHEBI:62890, and include CO₂ among the products. Neither entry identifies a yeast assay or an ADT hydrolase. |
| thi6-kinase-and-coupling | PMID:8394314; p. 5153, Enzyme assays, and p. 5154, Figure 1, step 3. See p. 5156, Table 3. / Kawasaki, IFO 10483, pp. 5156–5157, Figure 5 and comparison at two hours. / p. 5154, Figure 1, reactions 3 and 4. | supports | The kinase assay followed transfer of the radiolabeled thiazole into the chromatographic spot of hydroxyethylthiazole monophosphate, using an authentic standard. The assay contained ATP and Mg²⁺. Free hydroxyethylthiazole with ATP and Mg²⁺ gave 35.7% of the TMP obtained with Th-P and Mg²⁺ at two hours. Both arms received HMP-PP. The pathway drawing pairs ATP with ADP in reaction 3. The resulting thiazole phosphate joins the pyrimidine diphosphate in reaction 4. ADP was not the product quantified by the radiotracer assay. |
| thi6-substitutions | PMID:8394314; p. 5157, Table 4, Metals, and footnote a. See p. 5156, comparison with magnesium. / pp. 5156–5157, Table 4, nucleotides and footnote a. | supports | With ATP as donor, the purified kinase gave 14,064 with Mg²⁺, 14,459 with Co²⁺ and 6,002 with Mn²⁺ in nmol per mg in 30 minutes. Each ion replaced the others. The assay did not measure native metal occupancy. With the same magnesium concentration the thiazole kinase activity was greatest with ATP. UTP supported 75.1% of the ATP value. The screen compared phosphate donors without identifying the physiological donor by flux analysis. |
| thi6-complementation | PMID:7982968; p. 30511, Table I, NKC4 and ATR7. See p. 30514, Figure 4A–B, last two activity columns. / p. 30514, Figure 4A, thi6-3 versus wild type, and text below the figure. | supports | In the THI6 disruption background the vector gave no detectable activity in either assay. Intact THI6 restored hydroxyethylthiazole kinase and TMP synthase activities to 18.2 and 13.9 nmol per mg in 30 minutes, respectively. The thi6-3 sample had no detectable hydroxyethylthiazole kinase activity while TMP synthase retained 13.8 of the wild-type 18.4 nmol per mg in 30 minutes. The authors assign the free thiazole kinase to salvage. |
| pho3-kinetics | PMID:2407294; Indexed abstract, results (a) and (b), pH 5.0. | supports | The PHO3 acid phosphatase had reported Km values of 1.6 µM for thiamine monophosphate and 1.7 µM for thiamine diphosphate. Free thiamine competitively inhibited monophosphate hydrolysis with Ki 2.2 µM and had little effect with p-nitrophenyl phosphate. |
| pho3-uptake-defect | PMID:2676709; Indexed abstract, genetic identification and parent versus pho3 comparison. | supports | Genetic analysis links PHO3 to the soluble periplasmic thiamine-binding phosphatase. The pho3 mutant had much lower uptake of label supplied in thiamine phosphates than its parent. |
| phosphate-selectivity | PMID:2665373; Indexed abstract, the two phosphatase-defective isolates and final uptake comparison. | supports | The phosphatase-deficient cells showed sharply reduced uptake of label from thiamine mono- and diphosphate, with nearly unchanged free thiamine uptake. Both binding and phosphatase activities were associated with the purified glycoprotein. |
| wall-loss-control | PMID:7040346; p. 960, initial uptake rates and residual binding. See p. 961, Table 1, both rows and footnotes. / pp. 960–961, Table 3 and comparison across the page break. | supports | The baker’s yeast isolate gave thiamine uptake rates of 64.5 and 67.4 in protoplasts versus 60.5 and 70.2 in intact cells, in pmol per million cells per minute. Protoplasts retained only 2.4% of the soluble thiamine-binding activity. Relative to free thiamine at 100 in each preparation, uptake of label from thiamine monophosphate was 51.8 in whole cells and 7.1 in protoplasts. The corresponding diphosphate results were 36.3 and 0. The label tracked the thiamine moiety. |
| thiamine-in-medium | PMID:7040346; p. 960, final paragraph through p. 961 below Table 1 and Table 3. | supports | Free thiamine appeared in the medium during the whole-cell phosphate uptake experiment. The authors infer periplasmic hydrolysis before uptake, with less certainty for the monophosphate. This comparison predates identification of the responsible genes. |
| uptake-repression | PMID:791939; pp. 855–856, Table 1, thiamine column. See also Figure 1 and preceding interpretation. | supports | After growth without added thiamine or with 0.1 or 0.5 µM, subsequent thiamine uptake was 9.9, 3.4 and 0.70 nmol per mg dry weight in two minutes, respectively. Preloading after growth did not reproduce the full loss of uptake. |
| protoplast-repression | PMID:7040346; p. 961, Table 2, both preparations and both conditions. | supports | Prior thiamine exposure lowered subsequent uptake in protoplasts from 56.6 to 0.28 and in intact cells from 54.9 to 0.13 pmol per million cells per minute. Most soluble binding activity had been removed from the protoplasts. |
| uptake-retention | PMID:3060416; Indexed abstract, exit and counterflow comparisons. | supports | The authors detected neither efflux nor counterflow release of preloaded thiamine in the wild type or a mutant with slower phosphorylation. This is a retention result under the tested conditions. |
| carrier-sequence-identity | PMID:9235906; p. 19165, sequence deposition footnote and Experimental Procedures. See p. 19166, sequence comparison. / pp. 19165–19166, Experimental Procedures, and p. 19167, Table II, individual plasmid rows and footnotes. | supports | THI10 was deposited as D55634. The sequence matches L8083.2 (U19027). The other two yeast loci in the comparison are YOR071c (Z74979) and YOR192c (Z75100). Each of the three coding regions was expressed separately from the GAL1 promoter on pYES2 in the THI10 disruption strain NKC6. The vector control is distinct from NKC6 without a plasmid. |
| carrier-assay-control | PMID:9235906; p. 19166, Determination of Thiamin Transport and Thiamin-binding Activities. See p. 19167, Table II, NKC6. / p. 19166, Table I, and pp. 19167 and 19169, Table II footnotes and Fig. 5. | supports | With the vector alone, neither radiolabeled thiamine uptake nor specific membrane binding was detectable. With THI10 the reported rate was 82.5 pmol per million cells per minute and the binding value was 32.6 pmol per mg of membrane protein. NKC6 is the YPH500-derived disruption verified by Southern blot. Table II distinguishes uptake in cells from equilibrium dialysis of a membrane fraction. It marks undetected and untested values separately. |
| alternate-carriers | PMID:9235906; p. 19167, Table II and comparison of YOR071c and YOR192c. | supports | The separate NKC6 transformants expressing YOR071c and YOR192c took up 11.3 and 33.9 pmol of thiamine per million cells per minute, respectively. Membrane binding was not tested in these two rows. These rates do not measure affinity. |
| thi7-activity-and-rna | PMID:9358046; Indexed abstract, THI7 clone, predicted protein length and coding changes. / Indexed abstract, last sentence. | supports | An independent study identifies THI7 as the gene for a 598-residue thiamine transporter. Changes in its coding region greatly reduced transport. The abstract does not give the individual uptake rates. A separate cloning study reports rapid loss of transporter mRNA after addition of thiamine. Its abstract gives neither a numerical time course nor a specific fold change. |
| thi7-locus | Entrez:850938; NCBI Gene XML, Gene-track_geneid, Gene-ref locus, synonyms and SGD Dbtag. See Entrezgene_locus, nested RNA and protein Gene-commentary products. | supports | S288C gene 850938 is THI7 (also THI10) at YLR237W, with SGD identifier S000004227. The RNA NM_001182124.1 has protein product NP_013338.1. |
| nrt1-locus | Entrez:854237; NCBI Gene XML, Gene-track_geneid, Gene-ref locus, synonyms and SGD Dbtag. See Entrezgene_locus, nested RNA and protein Gene-commentary products. | supports | S288C gene 854237 is NRT1 (also THI71) at YOR071C, with SGD identifier S000005597. The RNA NM_001183490.1 has protein product NP_014714.1. |
| thi72-locus | Entrez:854364; NCBI Gene XML, Gene-track_geneid, Gene-ref locus, synonyms and SGD Dbtag. See Entrezgene_locus, nested RNA and protein Gene-commentary products. | supports | S288C gene 854364 is THI72 at YOR192C, with SGD identifier S000005718. The RNA NM_001183611.3 has protein product NP_014835.3. |
| art2-alias | Entrez:852173; NCBI Gene XML, Gene-track_geneid, Gene-ref locus, synonyms and SGD Dbtag. See Entrezgene_locus, nested RNA and protein Gene-commentary products. | supports | S288C gene 852173 is ECM21 (also ART2) at YBL101C, with SGD identifier S000000197. The RNA NM_001178341.1 has protein product NP_009449.1. |
| thi7-reference | UniProtKB:Q05998; #/genes/0, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4 / #/genes/0, #/uniProtKBCrossReferences/1 / #/genes/0/synonyms/0, #/uniProtKBCrossReferences/35 | supports | The reviewed THI7 entry for YLR237W links GeneID 850938 and SGD S000004227 to the same RefSeq pair, NM_001182124.1 and NP_013338.1. The YLR237W entry for THI7 cross-references D55634. The match identifies the locus. It does not verify the sequence of every experimental construct. THI10 is a synonym of THI7. The annotation for GO:0015234 cites the two yeast transporter studies. |
| nrt1-reference | UniProtKB:Q08485; #/genes/0, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4 / #/genes/0, #/uniProtKBCrossReferences/1 / #/comments/0 | supports | The reviewed NRT1 entry for YOR071C links GeneID 854237 and SGD S000005597 to the same RefSeq pair, NM_001183490.1 and NP_014714.1. The YOR071C entry for NRT1 cross-references Z74979. The match identifies the locus. It does not verify the sequence of every experimental construct. The reviewed entry distinguishes low-affinity thiamine transport from its high-affinity nicotinamide riboside transport. |
| thi72-reference | UniProtKB:Q08579; #/genes/0, #/uniProtKBCrossReferences/14, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/3 / #/genes/0, #/uniProtKBCrossReferences/0 / #/comments/0 | supports | The reviewed THI72 entry for YOR192C links GeneID 854364 and SGD S000005718 to the same RefSeq pair, NM_001183611.3 and NP_014835.3. The YOR192C entry for THI72 cross-references Z75100. The match identifies the locus. It does not verify the sequence of every experimental construct. The reviewed entry assigns thiamine uptake to Thi72 but leaves its principal physiological substrate open. |
| ecm21-reference | UniProtKB:P38167; #/genes/0, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22, #/uniProtKBCrossReferences/4 | supports | The reviewed ECM21 entry for YBL101C links GeneID 852173 and SGD S000000197 to the same RefSeq pair, NM_001178341.1 and NP_009449.1. |
| transport-strains | DOI:10.1371/journal.pbio.3000512.s011; S3 Table, rows 24 and 25, names and genotypes of CVY3 and CVY4. / S3 Table, rows 2, 4–5 and 20–21, counting the header as row 1. | supports | The transporter deletions in CVY3 and CVY4 correspond to YLR237w, YOR071c and YOR192c. CVY4 also lacks THI4 (YGR144w). Both are BY4742 derivatives. The table lists BY4742 as wild type and lists art2 strains in both BY4742 and BY4741. Both disruptions affect YBL101c. Separate genomic THI7-EYFP strains appear in the same table. The GFP plots do not specify one art2 background. |
| reporter-plasmids | DOI:10.1371/journal.pbio.3000512.s012; S4 Table, rows 10–12, especially row 11. / S4 Table, rows 13–15, especially row 14. / S4 Table, rows 16–18, especially row 17. | supports | The THI7-GFP entry specifies the THI7 promoter and a C-terminal yEGFP fusion in pRS316. Adjacent rows distinguish the untagged and N-terminally tagged forms. The NRT1-GFP entry specifies the THI7 promoter and a C-terminal yEGFP fusion in pRS416. Adjacent rows distinguish the untagged and N-terminally tagged forms. The THI72-GFP entry specifies the THI7 promoter and a C-terminal yEGFP fusion in pRS416. Adjacent rows distinguish the untagged and N-terminally tagged forms. |
| art2-rescue-plasmid | DOI:10.1371/journal.pbio.3000512.s012; S4 Table, row 8, name and plasmid description. | supports | The YCplac111 entry lists 3xHA-ART2 with the ART2 promoter and an N-terminal triple HA tag. |
| tagged-comparison | PMID:31658248; p. 6, Results, low-thiamine growth comparison with the quadruple deletion strain. / p. 29, microscopy and Fluorescence quantification. See Figures 1B and 2B on pp. 8–9. | supports | For each of the three transporters, cells expressing the C-terminal GFP fusion grew similarly to cells expressing the untagged form. The empty-vector strain grew only at the highest thiamine level. This test measures growth and does not establish equal uptake rates. Images were acquired at 0 and 180 minutes. The ratio compares internal fluorescence with plasma membrane fluorescence. The internal region includes nonvacuolar signal. Individual ratios are not fluxes or counts of transporters. |
| thi7-response | PMID:31658248; pp. 7–8, Figure 1B, thiamine and control images. / p. 8, Figure 1A, bottom panel, and p. 7, thiamine results. / pp. 7–8, last paragraph on Thi7 internalization and Figure 1C. | supports | Thi7-GFP was visible at the plasma membrane before thiamine addition. After exposure, the wild type showed increased internal signal. In the art2 deletion, more signal remained at the cell surface. The labeled Thi7-GFP band intensities after 120 minutes of thiamine were 24% in wild type and 53% in art2 cells, each relative to its water control. Pma1 was the loading control. These values describe the displayed blot. In art2 cells the amino-terminally HA-tagged Art2 construct restored thiamine-induced redistribution of Thi7-GFP relative to the empty vector. This rescue panel concerns Thi7. |
| nrt1-response | PMID:31658248; pp. 9–10, Figure 2B, Nrt1-GFP images and accompanying text. / p. 9, Figure 2A, upper panel. | supports | Nrt1-GFP was visible at the plasma membrane before thiamine addition. After exposure, the wild type showed increased internal signal. In the art2 deletion, more signal remained at the cell surface. The labeled Nrt1-GFP band intensities after 120 minutes of thiamine were 40% in wild type and 80% in art2 cells, each relative to its water control. Pma1 was the loading control. These values describe the displayed blot. |
| thi72-response | PMID:31658248; pp. 9–10, Figure 2B, Thi72-GFP images and accompanying text. / p. 9, Figure 2A, lower panel. | supports | Thi72-GFP was visible at the plasma membrane before thiamine addition. After exposure, the wild type showed increased internal signal. In the art2 deletion, more signal remained at the cell surface. The labeled Thi72-GFP band intensities after 120 minutes of thiamine were 46% in wild type and 81% in art2 cells, each relative to its water control. Pma1 was the loading control. These values describe the displayed blot. |
| thi7-intensity-ratios | DOI:10.1371/journal.pbio.3000512.s013; S1 Data, sheet “Figure 1B (Thi7 endocytosis)”, A2:A71, C2:C53, D2:D33, F2:F41. | supports | Recalculated medians of the internal to membrane fluorescence ratio for Thi7-GFP changed from 0.584 to 1.677 in wild type and 0.462 to 0.528 in art2 cells (0 h to 3 h with thiamine). The columns contain 70, 52, 32, 40 values, respectively. The initial group is labeled 0 h. |
| nrt1-intensity-ratios | DOI:10.1371/journal.pbio.3000512.s014; S2 Data, sheet “Figure 2B (Nrt1 endocytosis)”, A2:A27, B2:B41, C2:C32, D2:D51. | supports | Recalculated medians of the internal to membrane fluorescence ratio for Nrt1-GFP changed from 0.663 to 1.244 in wild type and 0.469 to 0.521 in art2 cells (0 h to 3 h with thiamine). The columns contain 26, 40, 31, 50 values, respectively. These counts differ from the caption’s n &gt; 50 and do not imply independent replicates. |
| thi72-intensity-ratios | DOI:10.1371/journal.pbio.3000512.s014; S2 Data, sheet “Figure 2B (Thi72 endocytosis)”, A2:A27, B2:B50, C2:C41, D2:D43. | supports | Recalculated medians of the internal to membrane fluorescence ratio for Thi72-GFP changed from 0.704 to 1.300 in wild type and 0.489 to 0.539 in art2 cells (0 h to 3 h with thiamine). The columns contain 26, 49, 40, 42 values, respectively. These counts differ from the caption’s n &gt; 50 and do not imply independent replicates. |
| thi7-northern | PMID:9235906; p. 19169, Figure 6, THI10 and URA3 panels, and Results on the 1.9 kb transcript. | supports | X2180-1A shows abundant THI10 RNA at low thiamine and very little at high thiamine (lanes 1–2). The thi80 and thi2 samples retain more signal at high thiamine (lanes 3–6). TRS3 (thi3) lacks a clear THI10 band in lanes 7–8. The URA3 signal is weaker in lane 8. |
| thi7-array | PMID:16194233; p. 469, Table 1, YLR237W (THI10), footnote b and p. 471, mutant comparisons. / pp. 468–470, transcript screen and Tables 1–2. Compare p. 476, strain and medium definitions. | supports | The THI10 array signal rose from 1,650 at high thiamine to 41,000 at low thiamine, a reported ratio of 24.8. Full induction was impaired in the thi3 comparison and retained in the thi2 comparison. The Agilent screen used X2180-1A and independent RNA preparations. The high condition was 1 µM thiamine. The Results give 1 nM for low thiamine and the general methods give 10 nM. The direction of the comparison is clear, while the exact low dose is uncertain. |
| thi72-array-and-rt-pcr | PMID:16194233; p. 469, Table 1, YOR192C, signal columns and footnote b. / pp. 469–471, Table 1, YOR192C, final two dependence columns and footnote b. See the RT-PCR and mutant discussion. | supports | For YOR192C the high and low thiamine signals were 130 and 2,000, respectively. The reported low to high ratio is 15.4. The tentative substrate annotation in this table was not the basis for identifying the transported compound. The authors score impaired induction in both the thi2 and thi3 comparisons. They identify YOR192c among the RT-PCR tests for which individual data are not shown. The array intensities come from the wild type. |
| thi7-promoter | PMID:37285346; pp. 3–4 and 8, S. cerevisiae reporters. See p. 10, Figure 4A, leftmost ScTHI10pr group. / pp. 3–4, strains and plasmids, and p. 10, Figure 4A. | supports | Wild-type S. cerevisiae showed higher THI10 promoter-driven YFP without added thiamine. In that condition the thi3 deletion gave much less signal and the pdc2 deletion nearly none. The thi2 deletion retained a strong signal. Panel B uses another host. The authors describe bypassing the PDC2 requirement with constitutively expressed PDC1. The S. cerevisiae reporter plot distinguishes the pdc2 deletion by genotype without specifying the marker. |
| thi7-reporter-strains | DOI:10.1371/journal.pone.0286744.s001; Sheet1, A67:B67, A7:B8. / Sheet1, A6:B6, A10:B10 and A67:B67. | supports | DB574 is the S. cerevisiae THI10 promoter–YFP construct in pRS313. The strain list includes DC143 with a THI3 disruption and DC126 with a THI2 disruption. The PDC2 disruption in DC235 is accompanied by a PDC1 plasmid driven by the ADH1 promoter. DC311 has a different disruption marker. DB574 carries the THI10 reporter. Figure 4A gives no strain number. |
| thi6-northern | PMID:7982968; p. 30514, Figure 5, THI6 and URA3 panels, lanes 1–8, and accompanying text. | supports | Thiamine sharply lowered THI6 RNA in X2180-1A. The authors report undetectable THI6 RNA in O58-M5 (thi2), little RNA in TRS3 (thi3) and less repression in T36-2A (thi80). The comparison concerns RNA abundance. |
| thi80-northern | PMID:8394343; Page-labeled text, Results L485–L503 and L537–L541, Figure 6 legend L557–L564 and Discussion L647–L654. / Page-labeled text, L500–L503 and L537–L541, account of Figure 6A, lanes 1 and 7, and 6B. | supports | The authors report reduced THI80 RNA after thiamine addition in the wild type and low levels in thi2 and thi3 mutants. Pyrophosphokinase activity tracked the expression pattern. Repression in wild type was incomplete. The original blot was unavailable for rescoring. The authors report comparable low-thiamine THI80 RNA in wild type and thi80-2 despite much lower kinase activity in the mutant. RNA alone is insufficient to infer active enzyme or thiamine diphosphate abundance. |
| thi20-kinase-transfer | PMID:15614489; Kawasaki et al., pp. 157–160, expression and assay methods, Results and Fig. 4, open and filled diamonds at 120 min. / Kawasaki et al., pp. 157–160, expression and assay methods, Results and Fig. 4, open and filled circles at 120 min. / Kawasaki et al., pp. 160–161, Table 2, untransformed strains, and Fig. 5. | supports | Partially purified myc/His-tagged Thi20 paired with similarly tagged Thi6 gave 26% conversion from HMP and 43% from HMP-P after two hours. The authors measured TMP after hydrolysis to thiamine. The coupled readout does not directly quantify HMP-P or HMP-PP. Partially purified myc/His-tagged Thi21 paired with similarly tagged Thi6 gave 1% conversion from HMP and 11% from HMP-P after two hours. The authors measured TMP after hydrolysis to thiamine. The coupled readout does not directly quantify HMP-P or HMP-PP. With HMP and thiazole, extract TMP synthesis was 19.0 pmol/min/mg in YPH500, 4.7 in NKC9 lacking Thi20 and 20.7 in NKC10 lacking Thi21. It was undetectable in the double deletion NKC11. Both single mutants grew without added thiamine. |
| rhea-direction-crosswalk | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; RHEA_ID_MASTER entries 11576, 19893, 22328, 23096, 24212, 34919, 47948 and 55708. Compare rows 47844 and 47848. | supports | Uptake follows the RL identifier 34921. The other seven chosen directions use the LR identifiers 11577, 19894, 22329, 23097, 24213, 47949 and 55709. Directions 47845 and 47849 describe alternative coupling chemistry. A direction identifier alone gives no evidence of yeast flux. |
| thi20-salvage-domains | PMID:21904031; Abstract and Results and discussion §3.1, first paragraph and description of Fig. 2. | supports | The crystal structure places the kinase domain at the N terminus and the thiaminase II domain at the C terminus. The authors describe a dimer of the fused protein. The fold assignment does not establish which substrate predominates in cells. |
| thi20-salvage-n-terminus | PMID:18028398; Onozuka et al., p. 268, Tables 1–2, NKC11 and NKC24, and p. 270, Results for Fig. 2 and Table 3. | supports | The N-terminal fragment supported growth without added thiamine in the double and quadruple deletions in the YPH500 background. The same fragment gave little thiamine hydrolysis in a separate BY4741-derived extract test. |
| thi20-salvage-his-tags | PMID:18028398; Onozuka et al., p. 268, Tables 1–2, BY4741 rows and THI20 constructs, and p. 270, Table 3. | supports | In the yeast extract comparison the thi20 deletion is in BY4741. Full-length Thi20 and its overlapping N-terminal (1–302) and C-terminal (300–551) fragments have N-terminal His6 tags. The table includes an empty-vector control. |
| thi20-salvage-kinase-identity | UniProtKB:Q08224; #/comments/1/reaction, #/comments/2/reaction | supports | The reviewed Thi20 entry places free HMP and HMP phosphate in successive ATP-dependent phosphorylations. The first reaction refers to Rhea 23096 and the second to Rhea 19893. |
| thi20-salvage-coupled-yields | PMID:18028398; Onozuka et al., p. 269, Enzyme assay, and p. 273, Fig. 6b caption and two-hour results. | supports | With Thi20, Thi6 and added HET, conversion to thiamine phosphate after two hours was 25% from aminomethylpyrimidine and 9.6% from thiamine. These are coupled endpoint yields. They cannot establish relative rates for the hydrolysis step alone. |
| thi20-salvage-protein-assays | PMID:18028398; Onozuka et al., p. 268, Table 2, THI20 and THI6 entries, p. 269, recombinant protein preparation and p. 271, catalytic properties. | supports | The product assays used recombinant yeast proteins. The THI20 and THI6 constructs carry C-terminal His6 tags. The authors describe partial purification and distinguish these preparations from yeast cell extracts. |
| thi20-salvage-free-hmp | PMID:18028398; Onozuka et al., p. 269, Enzyme assay, and p. 273, Fig. 6a caption and Results. | supports | The chromatographic comparison with and without Thi20 identifies aminomethylpyrimidine as peak 1 and HMP as peak 2. The authors report release of free HMP with Thi20. This experiment did not use thiamine phosphate as a proxy for HMP. |
| thi20-salvage-physiological-scope | PMID:18028398; Onozuka et al., pp. 273–274, Discussion of precursor salvage and the physiological substrate. | supports | The authors propose that released HMP feeds the kinase reactions. They leave open which precursors normally supply HMP in yeast. They distinguish salvage from the growth supported by the N-terminal portion of Thi20. |
| thi20-salvage-haas | PMID:15967475; Indexed abstract, Thi20 incubations with thiamine or with HMP and ATP. | supports | Haas et al. detected thiaminase II activity with thiamine. They also report two kinase activities with HMP and ATP. The abstract does not identify the preparation or provide individual product measurements. |
| thi20-salvage-identity | UniProtKB:Q08224; #/genes/0, #/uniProtKBCrossReferences/20 | supports | The reviewed S288C entry for YOL055C (THI20) identifies the yeast protein as SGD S000005416. This establishes the reference identity independently of strain and tag. |
| thi20-salvage-hydrolysis-annotation | UniProtKB:Q08224; #/comments/3/reaction, #/comments/3/physiologicalReactions/0 | supports | Q08224 lists thiamine and water as substrates and the thiazole alcohol, hydroxymethylpyrimidine and a proton as products. The direction is Rhea 17510, with evidence from Haas et al. |
| thi20-salvage-extracts | PMID:18028398; Onozuka et al., p. 270, Table 3, untransformed rows and footnotes, and Results on extract activity. | supports | Without thiamine supplementation, thiamine loss was 4.8 in BY4741, 0.46 in thi20Δ, 3.0 in thi21Δ, 4.4 in thi22Δ and 4.7 in pet18Δ. Values are means of two experiments in nmol per mg per hour. The thi20Δ extract retained a small signal. |
| thi20-salvage-c-terminal | PMID:18028398; Onozuka et al., p. 270, Table 3, last four rows and footnote. | supports | In thi20Δ extracts, thiamine disappearance averaged 0.61 with vector alone, 2.6 with full-length Thi20, 0.55 with residues 1–302 and 1.6 with residues 300–551, in nmol per mg per hour. These assays measured substrate loss. |
| thi20-salvage-thiazole | PMID:18028398; Onozuka et al., p. 269, Enzyme assay, and p. 271, catalytic properties, first two paragraphs. | supports | The partially purified Thi20 fraction released 78.3 nmol hydroxyethylthiazole (HET) per mg per minute from thiamine. The Thi21 fraction gave about one tenth of that signal. This comparison alone cannot assign residual extract activity to a particular protein. |
| thi20-salvage-time-course | PMID:18028398; Onozuka et al., p. 271, catalytic properties, paragraph on time dependence and Fig. 3 legend. | supports | HET formation was linear for at most the first minute. The authors caution that HMP produced during the five-minute assay could already inhibit thiamine hydrolysis. |
| thi20-salvage-conflicting-account | PMID:21904031; Introduction, paragraph on the distribution of TenA, sentence citing Haas and Onozuka. Compare §3.1. | supports | One introductory sentence assigns hydrolysis to the N terminus and names a formylamino compound. Those details conflict with the domain order in the structural results and with the fragment and substrate tests of Onozuka et al. |
| thi20-salvage-thiamine-in | RHEA:17509; Rhea RDF, 17510/rh:substrates → 17509_L/rh:contains1 → Participant_17509_compound_4164/rh:compound → Compound_4164. | supports | Rhea 17510 assigns thiamine(1+) (CHEBI:18385) to the substrates with coefficient 1. |
| thi20-salvage-het-out | RHEA:17509; Rhea RDF, 17510/rh:products → 17509_R/rh:contains1 → Participant_17509_compound_1006/rh:compound → Compound_1006. | supports | Rhea 17510 assigns 5-(2-hydroxyethyl)-4-methylthiazole (CHEBI:17957) to the products with coefficient 1. |
| thi20-salvage-hmp-out | RHEA:17509; Rhea RDF, 17510/rh:products → 17509_R/rh:contains1 → Participant_17509_compound_2080/rh:compound → Compound_2080. | supports | Rhea 17510 assigns 4-amino-5-hydroxymethyl-2-methylpyrimidine (CHEBI:16892) to the products with coefficient 1. |
| thi20-salvage-substrate-identity | PMID:18028398; Onozuka et al., p. 273, Results preceding the Fig. 6a comparison. | supports | The authors identify aminomethylpyrimidine as 5-aminomethyl-2-methyl-4-aminopyrimidine. The corresponding ammonium form supplies the substrate identity in the balanced reaction. |
| thi20-salvage-amino-charge | CHEBI:63416; ChEBI 255, #/entries/CHEBI:63416, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. | supports | ChEBI assigns CHEBI:63416 to 4-amino-5-ammoniomethyl-2-methylpyrimidine, formula C6H11N4 and charge 1. |
| thi20-salvage-amino-in | RHEA:31799; Rhea RDF, 31800/rh:substrates → 31799_L/rh:contains1 → Participant_31799_compound_6957/rh:compound → Compound_6957. | supports | Rhea 31800 assigns 4-amino-5-ammoniomethyl-2-methylpyrimidine (CHEBI:63416) to the substrates with coefficient 1. |
| thi20-salvage-amino-hmp-out | RHEA:31799; Rhea RDF, 31800/rh:products → 31799_R/rh:contains1 → Participant_31799_compound_2080/rh:compound → Compound_2080. | supports | Rhea 31800 assigns 4-amino-5-hydroxymethyl-2-methylpyrimidine (CHEBI:16892) to the products with coefficient 1. |
| thi20-salvage-thiamine-charge | CHEBI:18385; ChEBI 255, #/entries/CHEBI:18385, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. | supports | ChEBI assigns CHEBI:18385 to thiamine(1+), formula C12H17N4OS and charge 1. |
| thi20-salvage-water-in | RHEA:17509; Rhea RDF, 17510/rh:substrates → 17509_L/rh:contains1 → Participant_17509_compound_1283/rh:compound → Compound_1283. | supports | Rhea 17510 assigns water (CHEBI:15377) to the substrates with coefficient 1. |
| thi20-salvage-water-charge | CHEBI:15377; ChEBI 255, #/entries/CHEBI:15377, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. | supports | ChEBI assigns CHEBI:15377 to water, formula H2O and charge 0. |
| thi20-salvage-hmp-charge | CHEBI:16892; ChEBI 255, #/entries/CHEBI:16892, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. | supports | ChEBI assigns CHEBI:16892 to 4-amino-5-hydroxymethyl-2-methylpyrimidine, formula C6H9N3O and charge 0. |
| thi20-salvage-inhibition | PMID:18028398; Onozuka et al., p. 271, Fig. 3 caption and associated Results, HMP and HMP phosphate comparisons. | supports | The authors report 98% inhibition at equal HMP and thiamine concentrations and 44% inhibition at one HMP per 100 thiamine molecules. HMP phosphate showed no inhibitory effect. The assay followed HET release from thiamine. |
| thi20-salvage-het-charge | CHEBI:17957; ChEBI 255, #/entries/CHEBI:17957, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. | supports | ChEBI assigns CHEBI:17957 to 5-(2-hydroxyethyl)-4-methylthiazole, formula C6H9NOS and charge 0. |
| thi20-salvage-proton-out | RHEA:17509; Rhea RDF, 17510/rh:products → 17509_R/rh:contains1 → Participant_17509_compound_3249/rh:compound → Compound_3249. | supports | Rhea 17510 assigns hydron (CHEBI:15378) to the products with coefficient 1. |
| thi20-salvage-proton-charge | CHEBI:15378; ChEBI 255, #/entries/CHEBI:15378, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. | supports | ChEBI assigns CHEBI:15378 to hydron, formula H and charge 1. |
| thi20-salvage-amino-water-in | RHEA:31799; Rhea RDF, 31800/rh:substrates → 31799_L/rh:contains1 → Participant_31799_compound_1283/rh:compound → Compound_1283. | supports | Rhea 31800 assigns water (CHEBI:15377) to the substrates with coefficient 1. |
| thi20-salvage-ammonium-out | RHEA:31799; Rhea RDF, 31800/rh:products → 31799_R/rh:contains1 → Participant_31799_compound_1012/rh:compound → Compound_1012. | supports | Rhea 31800 assigns ammonium (CHEBI:28938) to the products with coefficient 1. |
| thi20-salvage-ammonium-charge | CHEBI:28938; ChEBI 255, #/entries/CHEBI:28938, rdfs:label, chemrof:generalized_empirical_formula and chemrof:charge. | supports | ChEBI assigns CHEBI:28938 to ammonium, formula H4N and charge 1. |
| thi20-salvage-mgatp | PMID:18028398; Onozuka et al., p. 271, Fig. 3 legend and accompanying Results, MgATP comparison. | supports | Adding ATP with magnesium increased the HET signal. The authors propose that phosphorylation removes inhibitory HMP. This assay did not track transfer of the released HMP between domains. |
| thi20-salvage-het-sources | PMID:18028398; Onozuka et al., p. 273, Fig. 6b legend and Results. | supports | The thiamine arm contained added HET even though hydrolysis can release this compound. The endpoint cannot distinguish supplied HET from HET newly released by Thi20. |
| thi20-salvage-alternative-substrate | PMID:18028398; Onozuka et al., p. 271, Fig. 3 caption and p. 273, final Results paragraph. | supports | Aminomethylpyrimidine also depressed HET release from thiamine to a similar extent as HMP. The comparison did not provide a binding constant or identify the kinetic mechanism. |
| thi20-salvage-extract-response | PMID:18028398; Onozuka et al., p. 270, Table 3, wild-type rows and footnotes. | supports | The BY4741 extract lost 4.8 nmol thiamine per mg per hour after growth without the vitamin and 0.52 after growth with it. Each mean represents two experiments. This comparison measures extract capacity after growth. |
| thi20-salvage-directions | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Rhea 142 directions, rows for 17509, 31799, 23096 and 24212. | supports | The left-to-right reactions are 17510, 31800, 23097 and 24213. The two product sets match the kinase inputs through the corresponding ChEBI identifiers. The direction file alone has no enzyme or organism assignment. |
| thi20-salvage-abstract | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18028398+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Europe PMC MED 18028398, #/resultList/result/0/abstractText. | supports | The abstract describes exclusive THI20 attribution and immediate HMP phosphorylation. The residual extract signal, lower Thi21 fraction activity and indirect MgATP comparison in the Results support a narrower reading. |
| thi5-family-limit | PMID:12777485; Figure 8a–d and accompanying text on p. 1457. Compare BY4705, S288C and RWY15 with the description of RWY11–RWY14. | supports | Without thiamine, growth was poor anaerobically even in strains with intact family genes. HMP restored growth and HET did not. The authors report that the triple mutants behaved like BY4705 under these conditions. The figure displays the parental strains and RWY15. |
| thi5-family-probe | PMID:12777485; Page 1456, regulation of THI5 family expression and Table 5 footnote. | supports | The THI5 probe hybridizes to transcripts from all four genes. The authors normalized the late exponential phase signal to ACT1 and compared each strain with its own unsupplemented control. BY4705 gives a pooled family signal. |
| thi5-family-rescue | PMID:23048037; Results, PLP recognition and complementation, Figure 3C–D. See Experimental Procedures for the pBG1805-ORF YFL058W plasmid. | supports | In RWY16, which lacks all four family genes, plasmid-borne wild-type THI5 restored growth without thiamine. Individual alanine substitutions at Asn11, Trp12, Lys62 or His66 abolished rescue. The Gln164 control variant retained rescue. |
| thi5-family-plp | PMID:23048037; Results, Figure 3A–D and discussion of PLP binding. Compare the tests of the crystallization variants reported after Figure 3D. | supports | The structures place PLP in covalent contact with Lys62. The authors report that the two variants used for crystallization supported growth in the complementation assay. They measured growth separately from the structural analysis. |
| thi5-family-crystal | DOI:10.2210/pdb4h6d/pdb; 4H6D mmCIF, _entity_src_gen.pdbx_gene_src_gene, _entity_poly and _struct_conn records covale1–covale4. Compare the polymer with UniProtKB P43534. | supports | The deposited THI5 construct from YFL058W has E101K, D102S and Q317T plus six C-terminal histidines. The model links Lys62 NZ to PLP C4A in author chains A, B, E and H. |
| thi5-family-seq | UniProtKB:P43534; Reviewed S288C sequence.value in P43534 version 159 compared with Q07748 version 136. Positions count from the initial methionine. | context_only | Thi5 and Thi13 both contain Lys62 and His66. Their 340-residue reference sequences differ at position 37, with methionine in Thi5 and isoleucine in Thi13. |
| thi5-family-atlas | DOI:10.1093/nar/gkt933; Pages D726–D727, Introduction and localization categories. Compare the GFP collection description and the below-threshold designation. | supports | The atlas tracked C-terminal GFP fusions expressed from the corresponding natural promoters. The authors distinguished signal below the scoring threshold from an assigned cellular location. |
| thi5-family-thi5gene | Entrez:850486; NCBI Gene XML, Gene-track_geneid and Gene-ref locus, locus-tag and SGD Dbtag. | supports | S288C Gene 850486 identifies THI5 at YFL058W and links to SGD S000001836. |
| thi5-family-thi5protein | UniProtKB:P43534; UniProtKB P43534 version 159, genes[0], uniProtKBCrossReferences[17, 20] and sequence.length. | supports | The reviewed 340-residue S288C Thi5 entry links THI5 at YFL058W to GeneID 850486 and SGD S000001836. |
| thi5-family-thi5growth | PMID:12777485; Table 1, p. 1448, and Figure 7a–c, p. 1455. Compare the RWY13, BY4705 and RWY15 rows. | supports | Only THI5 remains intact in the family in RWY13. With pyridoxine and no thiamine, RWY13 grew comparably to BY4705. RWY15, with all four genes disrupted, grew poorly. Adding HMP restored RWY15 growth. |
| thi5-family-thi5rna | PMID:12777485; Tables 1 and 5, pp. 1448 and 1456, RWY13 column. Compare single supplements and the HMP plus HET row. | supports | In RWY13, with only THI5 intact in this family, the relative RNA signal was 100 without supplementation, 5 with thiamine, 21 with HMP, 98 with HET and 4 with both precursors. |
| thi5-family-thi5gfp | PMID:24150937; Sheet1 row 3667, columns A, B, D, F, K, P, U, V and AA. Compare the column headings in row 1. | supports | The YFL058W reporter row names THI5 and gives a control median of 17.67. All six localization columns assign the fusion to the cytosol, including the untreated control. |
| thi5-family-thi11gene | Entrez:853621; NCBI Gene XML, Gene-track_geneid and Gene-ref locus, locus-tag and SGD Dbtag. | supports | S288C Gene 853621 identifies THI11 at YJR156C and links to SGD S000003917. |
| thi5-family-thi11protein | UniProtKB:P47183; UniProtKB P47183 version 150, genes[0], uniProtKBCrossReferences[12, 15] and sequence.length. | supports | The reviewed 340-residue S288C Thi11 entry links THI11 at YJR156C to GeneID 853621 and SGD S000003917. |
| thi5-family-thi11growth | PMID:12777485; Table 1, p. 1448, and Figure 7a–c, p. 1455. Compare the RWY12, BY4705 and RWY15 rows. | supports | Only THI11 remains intact in the family in RWY12. With pyridoxine and no thiamine, RWY12 grew comparably to BY4705. RWY15, with all four genes disrupted, grew poorly. Adding HMP restored RWY15 growth. |
| thi5-family-thi11rna | PMID:12777485; Tables 1 and 5, pp. 1448 and 1456, RWY12 column. Compare single supplements and the HMP plus HET row. | supports | In RWY12, with only THI11 intact in this family, the relative RNA signal was 100 without supplementation, 4 with thiamine, 8 with HMP, 82 with HET and 6 with both precursors. |
| thi5-family-thi11gfp | PMID:24150937; Sheet1 row 4174, columns A, B, D, F, K, P, U, V and AA. Compare the column headings in row 1. | context_only | The YJR156C reporter row names THI11 and gives a control median of 16.14. The control, Pup2-DAmP and MA3 columns read below threshold. DTT, hydrogen peroxide and starvation each gave a cytosolic assignment. |
| thi5-family-thi12gene | Entrez:855384; NCBI Gene XML, Gene-track_geneid and Gene-ref locus, locus-tag and SGD Dbtag. | supports | S288C Gene 855384 identifies THI12 at YNL332W and links to SGD S000005276. |
| thi5-family-thi12protein | UniProtKB:P42883; UniProtKB P42883 version 138, genes[0], uniProtKBCrossReferences[13, 16] and sequence.length. | supports | The reviewed 340-residue S288C Thi12 entry links THI12 at YNL332W to GeneID 855384 and SGD S000005276. |
| thi5-family-thi12growth | PMID:12777485; Table 1, p. 1448, and Figure 7a–c, p. 1455. Compare the RWY14, BY4705 and RWY15 rows. | supports | Only THI12 remains intact in the family in RWY14. With pyridoxine and no thiamine, RWY14 grew comparably to BY4705. RWY15, with all four genes disrupted, grew poorly. Adding HMP restored RWY15 growth. |
| thi5-family-thi12rna | PMID:12777485; Tables 1 and 5, pp. 1448 and 1456, RWY14 column. Compare single supplements and the HMP plus HET row. | supports | In RWY14, with only THI12 intact in this family, the relative RNA signal was 100 without supplementation, 4 with thiamine, 21 with HMP, 82 with HET and 2 with both precursors. |
| thi5-family-thi12gfp | PMID:24150937; Sheet1 row 3160, columns A, B, D, F, K, P, U, V and AA. Compare the column headings in row 1. | supports | The YNL332W reporter row names THI12 and gives a control median of 18.49. All six localization columns assign the fusion to the cytosol, including the untreated control. |
| thi5-family-strain-survey | PMID:37930115; Europe PMC MED record, abstractText. Compare DOI 10.1002/yea.3906, final paragraphs of the Introduction and section 2.1. The checksum covers the indexed record. | context_only | The authors compared intracellular and extracellular vitamin measurements in 48 yeast strains, then compared an ancestral strain with three evolved derivatives. These measurements concern vitamin production. They do not establish which phosphatase hydrolyzes TMP in living yeast. |
| thi-pool-method | PMID:41330938; Results, Figure 1a and the opening paragraph on steady-state maps. Methods, yeast strains, sample preparation and estimation of cytosolic pools. | supports | The authors fractionated unperturbed S. cerevisiae SSY122, a W303 strain. They collected six maps in pairs on three days. Cytosolic recovery is the share of the protein in the final supernatant after weighting all seven fractions by protein yield. |
| thi-pool-limits | PMID:41330938; Results, steady-state maps, paragraph introducing Supplementary Data 1b and Supplementary Figure 1. Methods, cytosolic pool calculations. | context_only | Soluble contents released from organelles and small vesicles can enter the cytosol fraction. Some nuclear proteins also appear there after disruption of nuclei. Recovery in a fraction does not identify the site of a reaction. |
| thi-pool-pair1 | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, sheet B, rows 2301 and 795, columns A–G and M. | context_only | Thi6 and Cto1 both partitioned predominantly into the cytosol fraction. The measurements track the proteins separately. They do not show that Cto1 receives the TMP formed by Thi6. |
| thi-pool-pair2 | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, sheet B, rows 795 and 1319, columns A–G and M. | context_only | The cytosol fraction contained most of both Cto1 and Thi80. The data do not distinguish thiamine released from TMP from thiamine taken up by the cells. |
| thi-pool-cto1id | UniProtKB:P25616; Reviewed S288C entry, genes[0], uniProtKBCrossReferences[17] and primaryAccession. | supports | P25616 identifies CTO1 (YCR015C) and links it to SGD:S000000608. This S288C entry anchors the identity used for the SSY122 comparison. |
| thi-pool-cto1pool | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, sheet B, row 795, A–G and M. Supplementary Data 3, MC split, row 4237, B–H, O–S and X. | supports | Across six SSY122 maps the mean cytosolic recovery of Cto1 (P25616) was 98.64% with SD 2.45 percentage points. The MC split sheet reports the same mean and distinguishes the standard deviation from the standard error. |
| thi-pool-cto1raw | DOI:10.1038/s41467-025-66946-8; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt, row 894 including the header. Compare Supplementary Data 3, MC split, row 4237. | supports | The group for P25616 contains one protein with 8 unique peptides. The cytosol fraction has a positive label-free intensity in all six maps. The gene field is blank. The FASTA header identifies CTO1_YEAST, and MC split links P25616 to YCR015C. |
| thi-pool-thi80id | UniProtKB:P35202; Reviewed S288C entry, genes[0] and uniProtKBCrossReferences, zero-based indices 22 and 39. | supports | P35202 identifies THI80 (YOR143C) and links it to SGD:S000005669. The cytosol annotation is inferred from ancestry. |
| thi-pool-thi80pool | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, sheet B, row 1319, A–G and M. Supplementary Data 3, MC split, row 1348, B–H, O–S and X. | supports | Across six SSY122 maps the mean cytosolic recovery of Thi80 (P35202) was 97.32% with SD 1.03 percentage points. The MC split sheet reports the same mean and distinguishes the standard deviation from the standard error. |
| thi-pool-thi80raw | DOI:10.1038/s41467-025-66946-8; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt, row 1426 including the header. Compare Supplementary Data 3, MC split, row 1348. | supports | The group for P35202 contains one protein with 18 unique peptides. The cytosol fraction has a positive label-free intensity in all six maps. |
| thi-pool-thi6id | UniProtKB:P41835; Reviewed S288C entry, genes[0] and uniProtKBCrossReferences, zero-based indices 18 and 34. | supports | P41835 identifies THI6 (YPL214C) and links it to SGD:S000006135. The cytosol annotation carries direct assay evidence from SGD. |
| thi-pool-thi6pool | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, sheet B, row 2301, A–G and M. Supplementary Data 3, MC split, row 1652, B–H, O–S and X. | supports | Across six SSY122 maps the mean cytosolic recovery of Thi6 (P41835) was 100% with SD 0 in this dataset. The MC split sheet reports the same mean and distinguishes the standard deviation from the standard error. |
| thi-pool-thi6raw | DOI:10.1038/s41467-025-66946-8; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt, row 2422 including the header. Compare Supplementary Data 3, MC split, row 1652. | supports | The group for P41835 contains one protein with 7 unique peptides. The cytosol fraction has a positive label-free intensity in all six maps. |
| thi-pool-thi20id | UniProtKB:Q08224; Reviewed S288C entry, genes[0] and uniProtKBCrossReferences, zero-based indices 20 and 39. | supports | Q08224 identifies THI20 (YOL055C) and links it to SGD:S000005416. The cytosol annotation carries direct assay evidence from SGD. |
| thi-pool-thi20pool | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, sheet B, row 3852, A–G and M. Supplementary Data 3, MC split, row 1660, B–H, O–S and X. | supports | Across six SSY122 maps the mean cytosolic recovery of Thi20 (Q08224) was 100% with SD 0 in this dataset. The MC split sheet reports the same mean and distinguishes the standard deviation from the standard error. |
| thi-pool-thi20raw | DOI:10.1038/s41467-025-66946-8; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt, row 4023 including the header. Compare Supplementary Data 3, MC split, row 1660. | supports | The group for Q08224 contains one protein with 12 unique peptides. The cytosol fraction has a positive label-free intensity in all six maps. |
| thi-pool-nuclear | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, sheet B, rows 3772 and 1172, columns A–G and M. Compare the warning about nuclear disruption in Results. | context_only | Thi3 and Pdc2 both have a nuclear reference label. The cytosolic estimates were 100% across five measured maps for Thi3 and 61.66% with SD 8.17 percentage points across six maps for Pdc2. The authors describe disruption of nuclei during preparation. These estimates cannot establish relocation in living cells. |
| thi-pool-groups | DOI:10.1038/s41467-025-66946-8; Supplementary Data 3, MC split, B–H and O–S, rows 1587–1590 and 3888. Compare Supplementary Data 1, sheet B, rows 695 and 3605. | context_only | Four separate phosphatase gene rows repeat the same protein group and recovery. Row 3888 lists THI7 and the unique ID Q05998. Its Protein IDs and Majority protein IDs columns both contain Q05998 and Q08579. The per-gene labels do not establish separate recoveries for these proteins. |
| thi-pool-raw-groups | DOI:10.1038/s41467-025-66946-8; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt, rows 791, 3769, 3940 and 1276 including the header. Protein IDs, Number of proteins and Peptide counts (unique). | context_only | The phosphatase group contains four accessions and the transporter group contains two. The single-accession groups for Thi3 and Pdc2 have one and 22 unique peptides respectively. Identification alone cannot resolve the compartment occupied before lysis. |
| thi-pool-tpc1 | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, sheet B, row 2835, columns A–G and M. Compare Supplementary Data 3, MC split, row 2748. | context_only | The mitochondrial reference protein Tpc1 has zero estimated cytosolic recovery across six maps. This comparison shows the range of the fraction estimates. It cannot identify the enzyme that supplies thiamine to Thi80. |
| thi-pool-signals | DOI:10.1038/s41467-025-66946-8; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt, rows 894, 1426, 2422 and 4023 including the header. All seven LFQ intensity columns for each of maps 1–6. | context_only | Thi6 and Thi20 had positive intensities only in the cytosol fraction. Cto1 also gave a 3k pellet signal in maps 1 and 6. Thi80 had a pellet signal in all six maps. The reported pool estimates weight the fractions by protein yield. Presence or absence of a signal alone does not quantify recovery. |
| tracer-b6 | CHEBI:16709; #/entries/CHEBI:16709, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula. | supports | Pyridoxine has formula C8H11NO3 and charge zero. The entry also lists Pyridoxol as a related synonym. This identifier describes the unlabeled parent of the vitamin B6 tracers. |
| tracer-his | CHEBI:57595; #/entries/CHEBI:57595, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula. | supports | The free L-histidine zwitterion has formula C6H9N3O2 and net charge zero. It represents the parent compound for the L-histidine feeding experiments. The spectra do not determine its protonation state. |
| tracer-gly | CHEBI:57305; #/entries/CHEBI:57305, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula. | supports | The glycine zwitterion has formula C2H5NO2 and contains one nitrogen atom. The isotope experiment traces nitrogen. The choice of ionic form follows the reaction model. |
| tracer-plp | CHEBI:143915; #/entries/CHEBI:143915, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula. | supports | The lysine residue linked to pyridoxal phosphate has formula C14H18N3O6P and charge −2. This entry represents the proposed protein site. Pyridoxine supplied to the cells has a separate identifier. |
| tracer-residue | CHEBI:29979; #/entries/CHEBI:29979, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula. | supports | The L-histidine residue has formula C6H7N3O. This is the protein constituent in the enzyme model. The histidine supplied in the culture medium is a separate chemical species. |
| tracer-product | CHEBI:58354; #/entries/CHEBI:58354, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula. | supports | The modeled HMP phosphate has formula C6H8N3O4P and charge −2. Its phosphate distinguishes this compound from the pyrimidine derivatives analyzed after isolation of thiamine. |
| tracer-competition | PMID:8220238; Europe PMC MED 8220238, #/resultList/result/0/abstractText. | supports | Pyridoxine reduced incorporation of nitrogen from ¹⁵N-labeled ammonium chloride into the thiamine pyrimidine. The amino acids, nucleic acid bases and glucosamine tested did not give this response. This is an isotope dilution experiment. |
| tracer-b6-n | PMID:7981664; Europe PMC MED 7981664, #/resultList/result/0/abstractText. | supports | The authors traced pyridoxine nitrogen to N1 of the thiamine pyrimidine and the carbon of its 2′-methyl group to C2′. They inferred the C2 assignment from the positional data and structural similarity. |
| tracer-b6-c | PMID:8528151; Europe PMC MED 8528151, #/resultList/result/0/abstractText. | supports | Labeled pyridoxine contributed carbon at C6 and hydrogen at the 5′ position to the corresponding positions of the thiamine pyrimidine. The authors combined these observations with earlier tracers to infer transfer of a six-atom unit. |
| tracer-his-n | PMID:2643995; Europe PMC MED 2643995, #/resultList/result/0/abstractText. | supports | The two ring nitrogens of DL-[1,3-¹⁵N₂]histidine entered the pyrimidine at N3 and the amino group on C4. The authors used a separate aspartate tracer to assign the individual positions. Label from the α-amino nitrogen of DL-histidine was absent. |
| tracer-his-c | PMID:2643995; Europe PMC MED 2643995, #/resultList/result/0/abstractText. | supports | Carbon from L-[2-¹⁴C]histidine entered the thiamine pyrimidine. The authors assigned histidine C2 to pyrimidine C4. This feeding experiment does not identify the chemical state of histidine at the catalytic step. |
| tracer-nmr | PMID:14570482; Europe PMC MED 14570482, #/resultList/result/0/abstractText. | context_only | The yeast NMR study attributes a five-carbon, one-nitrogen unit to pyridoxol and a nitrogen–carbon–nitrogen unit to L-histidine. The abstract proposes urocanic acid as an intermediate. It gives no strain-specific assignment for that proposed step. |
| tracer-aerobic | PMID:18388401; Page 8, Growth conditions and Isolation, degradation of thiamin and analysis of the pyrimidine moiety. | context_only | The aerobic study used S. cerevisiae IFO 1234. The authors dephosphorylated extracted thiamine phosphates with Taka-diastase, purified thiamine and analyzed a pyrimidine derivative by GC-MS. This measurement does not distinguish the original phosphate forms. |
| tracer-map | PMID:18388401; Figure 1, page 8, shading on the histidine, pyridoxine and eukaryotic pyrimidine structures. Compare page 7. | supports | The atom map assigns pyrimidine N3, C4 and the amino nitrogen on C4 to the histidine ring. The remaining five carbons and N1 trace to pyridoxine. The diagram summarizes earlier work and leaves the intervening reactions unspecified. |
| tracer-vitamers | PMID:18388401; Page 10, final paragraph before References. | context_only | The discussion leaves several vitamin B6 derivatives under consideration, including pyridoxine phosphate, pyridoxal and pyridoxal phosphate. The positional tracers alone do not distinguish the immediate donor. |
| tracer-ammonium | PMID:18388401; Figure 4a–c, page 9, labeled ammonium salts alone or with an unlabeled competitor. Compare the m/z 122 fragment in Figure 2. | supports | With ¹⁵N-ammonium the main pyrimidine fragment was at m/z 125 with or without urocanic acid. With unlabeled L-histidine it was at 123. The shift from three labeled nitrogens to one supports a contribution of two nitrogens from histidine. |
| tracer-carbon | PMID:18388401; Figures 2 and 5, pages 8–9, spectra and Figure 5 caption. See the accompanying fragment assignments on page 9. | supports | With uniformly ¹³C-labeled L-histidine and unlabeled urocanic acid the pyrimidine fragment peaked at m/z 123, one unit above the reference. The authors assigned the labeled carbon to C4. Figure 5 shows the mixture, without a separate histidine-only panel. |
| tracer-competitor | PMID:18388401; Figure 3a–c, page 9. Results on page 8 and Discussion on pages 9–10. | context_only | With ¹³C-formate the main fragment remained at m/z 123 after addition of urocanic acid. The authors contrast formate with the earlier formamide experiment. They assumed that urocanic acid could enter IFO 1234. Uptake was not measured here. |
| tracer-workup | PMID:10706422; Page 108, Growth Conditions and Isolation and Degradation of Thiamin. | context_only | The anaerobic experiment used S. cerevisiae IFO 1234. Taka-diastase converted extracted thiamine phosphates to free thiamine before purification and separate analyses of the pyrimidine and thiazole. The procedure does not measure the activity of an endogenous phosphatase. |
| tracer-oxygen | PMID:10706422; Figure 1b and caption, page 109, standard and paired formate and pyridoxine panels. Compare References 3 and 4 on page 111. | supports | The principal pyrimidine ion was at m/z 122 in the standard and both anaerobic panels. The aerobic comparisons show m/z 123 for ¹³C-formate and 124 for 5′-dideuterated pyridoxine. The caption credits earlier work for the aerobic pyridoxine spectrum. |
| tracer-nitrogen | PMID:10706422; Figure 2a–b, page 110. Compare the nitrogen-containing fragments and the aerobic data attribution in the caption. | supports | With ¹⁵N-glycine the thiazole derivative showed peaks at m/z 113 and 126 alongside 112 and 125 in both conditions. The authors attribute the extra mass to glycine nitrogen. The aerobic comparison comes from earlier work. |
| tracer-limit | PMID:10706422; Pages 110–111, Results on the thiazole and Discussion on the pyrimidine. | context_only | The authors propose a different anaerobic pyrimidine route and leave its precursors open. Detection of glycine nitrogen in the thiazole in both conditions cannot identify every step of thiazole processing. |
| tracer-check-derivative | PMID:18388401; Page 8, Methods, Figure 2 caption, structure and Results. Compare Figure 3a on page 9. | context_only | The caption of Figure 2 names a hydroxypyrimidine. The isolation method and Results describe an ethylthiomethyl derivative, consistent with the drawn sulfur-containing parent at m/z 183. The m/z 122 comparison concerns the fragment. This is not a measurement of intact HMP phosphate. |
| tracer-check-nitrogen-control | PMID:18388401; Page 9, Figure 4a–c and the continuation of the nitrogen discussion in the right column. | context_only | The three panels show the region around the m/z 122 ion. The assignments for the smaller nitrogen-containing fragments are described in the text without the corresponding spectra. The plotted ions support the number of nitrogen labels, while the positional attribution also relies on earlier work. |
| tracer-check-mixture | PMID:18388401; Page 9, Figure 5, axes, peak labels, legend and the accompanying results. | context_only | The mixture with uniformly labeled histidine shows ions at m/z 55, 82, 123 and 184. Each lies one unit above the corresponding ion in Figure 2. This supports carbon incorporation even in the presence of urocanic acid. The figure cannot quantify inhibition relative to histidine alone. |
| tracer-check-permeability | PMID:18388401; Pages 8–10, discussion of formate competition, incubation time, permeability and metabolism. | context_only | The authors report a similar result at a later time without displaying the data. They consider differences in metabolism and entry into cells. None of those explanations was isolated experimentally. The comparison with the NMR report involves distinct one-carbon tracers. |
| tracer-check-index | PMID:14570482; Europe PMC MED 14570482, #/resultList/result/0/meshHeadingList/meshHeading and abstractText. | context_only | The index lists both Saccharomyces cerevisiae and Candida. The abstract describes the precursor fragments collectively. The yeast NMR interpretation is useful for comparing hypotheses, but the index cannot assign a particular experiment to IFO 1234. |
| tracer-check-reuse | PMID:10706422; Figure 1b on page 109 and Figure 2b on page 110. Compare both captions with references 3–5 and 17 on page 111. | context_only | The aerobic pyridoxine and glycine spectra are credited to earlier reports. For pyridoxine, the caption cites reference 4 and the adjacent Results cite reference 3. Reference 4 describes the deuterium experiment. The reproduced comparisons are not independent replicates. |
| tracer-check-peak | PMID:10706422; Figure 2b, page 110, standard, aerobic and anaerobic spectra. Compare the ion structures in panel a. | context_only | Both labeled samples retain peaks at 112 and 125 as well as larger signals at 113 and 126 than those in the standard. The peak at 125 remains the base peak. Relative intensities in separately scaled spectra do not measure pathway flux. |
| tracer-check-alternative | PMID:10706422; Page 109, Figure 1b, and page 111, Discussion. | context_only | The anaerobic panels lack the dominant shifts seen in the aerobic comparison. The authors explicitly leave precursor identity under anaerobic conditions open. Neither the spectra nor the inferred route identify a protein that could replace Thi13. |
| tracer-check-growth-control | PMID:12777485; Methods, strain growth and anaerobic control. Figure 8a–d and accompanying text on page 1457. | context_only | The plate study checked anaerobiosis using failure of S288C to grow on glycerol. HMP restored anaerobic growth without thiamine, while HET did not. The authors describe the triple mutants separately from the displayed strains. This growth endpoint does not measure label incorporation in IFO 1234. |
| tracer-check-phosphates | PMID:26071590; Experimental Procedures, yeast deletion strain and chromatographic analysis of thiamine phosphates. Compare the supplementary plot. | context_only | The BY4741 experiment measured thiochrome derivatives by HPLC against separate thiamine, TMP and TPP standards. Both IFO 1234 tracer studies dephosphorylated the extracted material before analyzing ring fragments. Only the former comparison distinguishes the three pools. |
| thi4-step-nad | RHEA:55708; Rhea RDF, 55709/rh:substrates → 55708_L/rh:contains1 → Participant_55708_compound_3484/rh:compound → Compound_3484. | supports | Rhea 55709 assigns NAD(+) (CHEBI:57540) to the substrates with coefficient 1. |
| thi4-step-wat | RHEA:55708; Rhea RDF, 55709/rh:products → 55708_R/rh:contains3 → Participant_55708_compound_1283/rh:compound → Compound_1283. | supports | Rhea 55709 assigns H2O (CHEBI:15377) to the products with coefficient 3. |
| thi4-step-nic | RHEA:55708; Rhea RDF, 55709/rh:products → 55708_R/rh:contains1 → Participant_55708_compound_4906/rh:compound → Compound_4906. | supports | Rhea 55709 assigns nicotinamide (CHEBI:17154) to the products with coefficient 1. |
| thi4-step-hyd | RHEA:55708; Rhea RDF, 55709/rh:products → 55708_R/rh:contains2 → Participant_55708_compound_3249/rh:compound → Compound_3249. | supports | Rhea 55709 assigns H(+) (CHEBI:15378) to the products with coefficient 2. |
| thi4-step-gly | RHEA:55708; Rhea RDF, 55709/rh:substrates → 55708_L/rh:contains1 → Participant_55708_compound_4570/rh:compound → Compound_4570. | supports | Rhea 55709 assigns glycine (CHEBI:57305) to the substrates with coefficient 1. |
| thi4-step-adt | RHEA:55708; Rhea RDF, 55709/rh:products → 55708_R/rh:contains1 → Participant_55708_compound_14262/rh:compound → Compound_14262. | supports | Rhea 55709 assigns ADP-5-ethyl-4-methylthiazole-2-carboxylate (CHEBI:139151) to the products with coefficient 1. |
| thi4-step-cys | RHEA:55708; Rhea RDF, 55709/rh:substrates → 55708_L/rh:contains1 → Participant_55708_compound_14264/rh:compound → Compound_14264. Compound_14264/rh:reactivePart → Compound_14264_rp1/rh:chebi. | supports | Rhea 55709 assigns [ADP-thiazole synthase]-L-cysteine (RHEA-COMP:14264) to the substrates with coefficient 1. The reactive residue is CHEBI:29950. The whole protein carries that residue. |
| thi4-step-dha | RHEA:55708; Rhea RDF, 55709/rh:products → 55708_R/rh:contains1 → Participant_55708_compound_14265/rh:compound → Compound_14265. Compound_14265/rh:reactivePart → Compound_14265_rp1/rh:chebi. | supports | Rhea 55709 assigns [ADP-thiazole synthase]-dehydroalanine (RHEA-COMP:14265) to the products with coefficient 1. The reactive residue is CHEBI:90873. The whole protein carries that residue. |
| thi4-step-cleave | PMID:17309261; Figure 3, reaction 1 and both controls, peaks E, G and H. Table 1 and Discussion on NAD hydrolysis. | supports | With NAD, yeast Thi4 C204A gave larger ADP-ribose and nicotinamide peaks than the buffer control. Table 1 also reports both products for H200N. The authors report much weaker activity for D238A and C205S. |
| thi4-step-prep | PMID:17309261; Experimental procedures, THI4 mutant construction and overexpression. Table 1. | context_only | The study expressed full-length yeast THI4 and variants from pET28 in E. coli BL21(DE3). Figure 3 uses C204A. The H200N result is tabulated separately. |
| thi4-step-isomer | PMID:17309261; Figures 3–4, peak F, and Discussion on reduction of ADP-ribulose. | supports | C204A yielded peak F from NAD or ADP-ribose. It coeluted with an ADP-ribulose standard. The authors characterized a stable reduction product by NMR because the original material decomposed during isolation. |
| thi4-step-later | PMID:17309261; Figures 2 and 5, peaks A, D, E and F, and Discussion on glycine. | supports | For C204A with NAD, adding glycine increased peak A as the ADP-ribose and ADP-ribulose peaks fell. In this study peak A marks an unstable intermediate and peak D marks ADT. |
| thi4-step-imine | PMID:26919468; Results on ScThi4 C205S, Figure 5A–B legend and comparison with Figures 4 and 6. | supports | The authors assigned the ligand in yeast C205S treated with NAD and glycine to glycine imine 12. The ADP-ribulose structure used M. jannaschii Thi4. The complex with both iron and imine used M. igneus Thi4. |
| thi4-step-deposit | DOI:10.2210/pdb4y4l/pdb; 4Y4L mmCIF, _entity_src_gen, _struct_ref_seq_dif, _entity 2, _struct_site AC1–AC4 and _atom_site. | supports | S288C THI4 expressed in E. coli maps to P32318 with engineered Ser in place of Cys205 in all four chains. The 2.00 Å model contains the imine ligand 48N at residue 401 in each author chain A–D. |
| thi4-step-bypass | DOI:10.1021/acs.biochem.6b00030.s001; Figures S4 and S5, ADT peaks and omission controls on pp. 6–7, legends on p. 2. | context_only | The C205S comparison shows an ADT peak with added sulfide, absent without it. The wild-type trace also shows ADT. Figure S4 separates the imine peak in the iron omission assay from ADT in the complete reaction. |
| thi4-step-variants | DOI:10.1021/acs.biochem.6b00030.s001; Figures S6 and S7, panels A and B on pp. 8–9 and legends on p. 2. | context_only | The authors report no conversion of NAD or ADP-ribose by D207A. H237N was inactive with NAD. When given ADP-ribose, H237N still formed ADP-ribulose. |
| thi4-step-route | PMID:22031445; Figure 3C and accompanying wild-type reconstitution results, Methods summary. | supports | With glycine, unmodified wild-type Thi4 converted supplied ADP-ribose through ADP-ribulose to intermediate 12. Adding Fe(II) yielded ADT without an external sulfur donor. The preparation gave nearly one turnover. |
| thi4-step-sulfur | PMID:22031445; Figures 1–4, active-site density, mass spectrometry, ADT synthesis and analysis of Thi4 from yeast. | supports | The authors link ADT formation to sulfur loss from Thi4 Cys205 and formation of dehydroalanine at that site. Analysis of the yeast protein supports this modification in cells. |
| thi4-step-identity | CHEBI:57967; ChEBI 255, CHEBI:57967, name, formula, charge and definition. | supports | ADP-D-ribose(2-) has formula C15H21N5O14P2 and charge −2. This entry represents the phosphate dianion of the ribose compound. |
| thi4-step-account | CHEBI:57967; ChEBI 255, formula and charge rows for 57540, 15377, 57967, 17154, 15378, 57305, 139151, 29950 and 90873. | context_only | The formula and charge checks use NAD(1-), ADP-D-ribose(2-), neutral nicotinamide, glycine zwitterion and ADT(3-). The cysteine and dehydroalanine residues differ by H2S. The remaining protein cancels in the calculation. |
| thi4-check-f3 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b84a/2536526/ed59c61e11d8/nihms-62057-f0003.jpg; PMID 17309261, original Figure 3, HPLC traces and legend. | context_only | The reaction trace with C204A has larger E and H peaks than the NAD buffer control. Both features have some background. Peak F is distinct from the ADP-ribose peak E. |
| thi4-check-f4 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b84a/2536526/57aa28c6299d/nihms-62057-f0004.jpg; PMID 17309261, original Figure 4, HPLC traces and legend. | context_only | The C204A and isomerase traces have a second peak F at the same retention time. E is the ADP-ribose substrate. This supports the isomer assignment in combination with analysis of the reduction product. |
| thi4-check-f5 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b84a/2536526/11a5b7f83c2e/nihms-62057-f0005.jpg; PMID 17309261, original Figure 5, HPLC traces and legend. | context_only | The C204A comparison with and without glycine shows lower E and F and higher A on adding glycine. The peak marked D is separate. The labels in this chromatogram are specific to the 2007 study. |
| thi4-check-wt | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/709c/3205460/f0690d8c11c5/nihms320641f3.jpg; PMID 22031445, Figure 3C, traces i–v, and panels D–E. | context_only | The wild-type comparison begins with supplied ADP-ribose. Peak 8 appears with enzyme, peak 12 with glycine and a prominent ADT peak 5 with added Fe(II). Product formation tracks protein modification. These traces do not measure NAD cleavage in wild type. |
| thi4-check-allele | DOI:10.2210/pdb4y4l/pdb; 4Y4L, _entity_poly, _struct_ref_seq and _struct_ref_seq_dif, compare UniProtKB P32318. | context_only | After the 20-residue expression extension, the 326 aligned residues differ from P32318 only at Cys205, replaced by serine. Cys204 remains present in this construct. C204A refers to a separate experiment. |
| thi4-check-sites | UniProtKB:P32318; S288C, canonical sequence, residues 200, 204–205, 207 and 237–238, and SGD cross-reference. | context_only | The S288C sequence has His200, adjacent Cys204 and Cys205, Asp207, His237 and Asp238. The residue identities fit the variants. This comparison alone cannot identify the donor strain of every construct. |
| thi4-check-control | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f4fc/2996881/9ab5cc303041/nihms248103f4.jpg; PMID 20968298, original Figure 4A–C, plotted legends, UV axes and ADT traces. | context_only | Panel C labels the black trace ADT and the red trace ADT with Thi6. Both have a prominent peak near 12 minutes. Panel B shows the thiamine phosphate peak in the complete reaction and labels the axis 295 nm. |
| thi4-check-caption | PMID:20968298; Activity assay methods, Figure 4 caption, Results on CgTHI6 activity and Discussion. | context_only | The caption reverses the panel C color assignment and reports 261 nm for panel B. The authors observed no ADT turnover by C. glabrata Thi6. The traces support that qualitative reading. The suggested Nudix hydrolase remains unidentified. |
| thi4-check-reaction | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Rhea 142 directions file, master 55708, left-to-right column. | context_only | The left-to-right accession for 55708 is 55709. The material roles are read from that direction. The enzyme-bound residue formulas account for the changed part of each protein. |
| thiazole-tracer-positions | PMID:384994; Table 3, p. 322, experiments 1 and 2. The last paragraph on p. 323 identifies the carbon recovered as formaldehyde. | supports | After [2-¹⁴C]glycine labeling, formaldehyde from thiazole C-2 had 99 ± 1% of the specific activity of the isolated thiamine in ATCC 24903 and 101 ± 4% in H. J. Bunker 39916. The authors attribute the ring carbon between sulfur and nitrogen to the methylene carbon of glycine. |
| thiazole-tracer-control | PMID:384994; Table 3, p. 322, experiments 1 and 2, thiazole phenylurethane and Kuhn–Roth acetate. See the degradation analysis on p. 323. | supports | The thiazole derivative retained 98 ± 2% and 101 ± 4% of the relative specific activity in the two experiments. The acetate derived from C-4 and its methyl group had negligible activity. These percentages compare specific activities with thiamine set to 100%. |
| thiazole-tracer-methionine | PMID:384994; Table 3, experiments 3 and 4, pp. 322–324, discussion of the methyl-labeled methionine experiments. | context_only | The thiamine preparations from yeast given methyl-labeled methionine retained radioactivity after crystallization. The separated pyrimidine and thiazole derivatives failed to account for it. The authors suspected a contaminant and rejected the methyl group as the source of thiazole C-2. |
| thiazole-tracer-split | PMID:5679359; Yeast strain on p. 162 and Table 1 on p. 165, glycine rows. Compare Discussion on p. 167. | context_only | In NCYC 1062, [2-¹⁴C]glycine labeled both purified fragments. [1-¹⁴C]glycine also labeled the thiazole fraction. The measurements concern whole fragments and cannot place every labeled carbon or show that the glycine carboxyl carbon remained in the ring. |
| thiazole-tracer-nitrogen | PMID:5679359; Pages 162 and 165–166, measurement of ¹⁵N and Table 2, last column after correction for carrier dilution. | supports | With ¹⁵N-glycine and ordinary glycine, respectively, the authors obtained 0.34 and 0.05 atom % excess ¹⁵N in the thiazole of NCYC 1062. The corresponding pyrimidine values were 0.03 and 0.04. The enrichment places glycine nitrogen in the thiazole. |
| thiazole-tracer-separate | PMID:5679359; Page 167, final discussion paragraph on the source of C-2 and N-3. | context_only | Linnett and Walker distinguish transfer of one aminomethyl unit from supply of C-2 and N-3 by separate glycine molecules. Their independent carbon and nitrogen experiments could not distinguish these possibilities. |
| thiazole-tracer-species | PMID:3566774; MED abstract, first sentence, list of organisms incorporating glycine nitrogen. | supports | The authors include S. cerevisiae among the organisms that incorporated glycine nitrogen into the thiazole of thiamine. The abstract does not specify a yeast strain or locate the reaction in a compartment. |
| thiazole-tracer-carbon | DOI:10.2210/pdb2gjc/pdb; 2GJC mmCIF, _chem_comp.id AHZ and _atom_site, author residues A 1100 and B 1101. Compare C2T, S1T, N3T, C1R, O1R and O2R. | supports | In both models of bound ADT, ring carbon C2T lies between S1T and N3T. A distinct carbon, C1R, bears the two carboxylate oxygens. The C2T to C1R distances calculated from the deposited coordinates are 1.495 and 1.499 Å. The coordinates identify positions without tracing their origin. |
| thiazole-tracer-boundary | PMID:384994; Table 3, experiments 1 and 2, and p. 323, isolation of formaldehyde from the thiazole derivative. | context_only | The authors recovered the glycine C-2 label at ring C-2 of the final vitamin. Their chemical degradation of isolated thiamine did not assay carbon dioxide release from ADT or its timing relative to pyrimidine coupling. |
| thiazole-scan-strain | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1b23/1186770/be6059e7f156/biochemj00719-0005.png; Linnett and Walker, p. 162, Materials and Methods, Yeast and Measurement of ¹⁵N. | context_only | The study identifies NCYC 1062. The authors analyzed nitrogen from the isolated fragments separately and corrected for background. This experiment does not establish a strain-specific result for S288C. |
| thiazole-scan-fragments | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1b23/1186770/337930866fe1/biochemj00719-0008.png; Linnett and Walker, p. 165, Table 1, rows for the two position-specific glycine labels and footnotes. | context_only | Table 1 reports incorporation relative to the substrate, with low growth flagged for the 33.5% thiazole measurement. The reported 4.4% and 0.6% for glycine labeled at C-1 concern the thiazole fragment as a whole. |
| thiazole-scan-nitrogen | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1b23/1186770/309142b54eac/biochemj00719-0009.png; Linnett and Walker, p. 166, Table 2. Compare columns for measured abundance and corrected excess. | context_only | The measured thiazole abundances were 0.477 and 0.395 atom % ¹⁵N with labeled and ordinary glycine. Carrier correction gives the excess values used in the record. The three portions were analytical splits of each sample. |
| thiazole-scan-unit | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1b23/1186770/61bc1764b508/biochemj00719-0010.png; Linnett and Walker, p. 167, final paragraph of Discussion. | context_only | The authors mention the possibility of additional carbon destinations alongside ring C-2 and cite earlier work for that distribution. Their separate isotope experiments cannot demonstrate retention of a specific C–N bond. |
| thiazole-scan-recovery | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8adf/1186629/e44ab8b02838/biochemj00464-0075.png; White and Spenser, p. 322, Table 3, experiments 1 and 2, formaldehyde and intact thiamine rows. | context_only | Dividing formaldehyde specific activity by thiamine specific activity gives 3.94/3.99 and 2.06/2.05. Rounding yields 99% and 100%, respectively, from the printed central values. The authors give 99% and 101% from their measurements. Both estimates in the second strain are within its reported uncertainty. |
| thiazole-scan-site | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8adf/1186629/b0b46a604d42/biochemj00464-0076.png; White and Spenser, p. 323, Discussion, bottom of right column. | context_only | Chemical degradation assigned formaldehyde to C-2 and acetate to C-4 plus its methyl substituent. These are analytical products made after isolation. They do not define intermediate metabolites in the yeast pathway. |
| thiazole-scan-purity | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8adf/1186629/d7d6db245f1d/biochemj00464-0077.png; White and Spenser, p. 324, first paragraph and discussion of strain comparisons. | context_only | The authors attribute residual counts in the thiamine preparations from the methionine experiments to contamination. That explanation remains an interpretation. Their proposal of intact C–N transfer also goes beyond the positions measured here. |
| thi4-adt-replace | DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif; 3FPZ mmCIF, _pdbx_database_PDB_obs_spr and _pdbx_database_status. Compare 2GJC and _pdbx_audit_revision_history. | supports | The released structure 3FPZ superseded 2GJC on 19 January 2010. The earlier coordinates document the historical model. They do not constitute a second observation of the active site. |
| thi4-adt-refinement | PMID:22031445 https://pubmed.ncbi.nlm.nih.gov/22031445/; Methods summary on structure refinement and the atomic coordinates deposition statement. | supports | The authors refined the yeast structure against the deposited data for 2GJC. Their replacement entry 3FPZ uses the original structure factors. |
| thi4-adt-chains | DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif; 3FPZ, _entity_src_gen, _struct_ref_seq, _pdbx_struct_assembly and _pdbx_struct_assembly_gen. | supports | Chains A and B align to P32318 residues 1–326. The deposit identifies S. cerevisiae THI4 expressed in E. coli B834(DE3). It leaves the yeast strain unspecified. Four operations generate the octamer from the asymmetric unit. |
| thi4-adt-state | DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif; 3FPZ, _struct_ref_seq_dif, _pdbx_struct_mod_residue and _atom_site. Compare author positions 204 and 205 of chains A and B. | supports | Both chains retain Cys204 and model dehydroalanine (DHA) at the position of reference Cys205. The Cα–Cβ distance calculated for residue 205 is 1.319 Å in each chain. The former 2GJC model used cysteine at both positions. |
| thi4-adt-parent | DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif; 3FPZ, _pdbx_struct_mod_residue.parent_comp_id and _struct_ref_seq_dif.db_mon_id at position 205 in A and B. | context_only | The modified component has SER in the parent field. The alignment to P32318 records CYS at position 205 in both chains. The component parent field does not identify a C205S substitution in this preparation. |
| thi4-adt-ligand | DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif; 3FPZ, _chem_comp AHZ and _atom_site, author residues A 1100 and B 1101. Atoms C2T, S1T, N3T, C1R, O1R and O2R. | supports | Each bound ADT has a ring carbon C2T between sulfur and nitrogen. C1R is the separate carboxyl carbon. The C2T–C1R distances calculated from the replacement model are 1.520 Å in A and 1.524 Å in B. |
| thi4-adt-contacts | DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif; 3FPZ, _atom_site, author chains A and B, His237 NE2, Arg301 NH2 and AHZ atoms C2T and O2R. | supports | The His237 NE2 to ADT C2T distances are 4.137 and 4.135 Å. Arg301 NH2 lies 2.659 and 2.753 Å from carboxylate oxygen O2R. The deposited coordinates show the product, so they cannot locate the earlier tautomer or establish proton transfer. |
| thi4-adt-assembly | DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif; 3FPZ, assembly 1, _pdbx_struct_oper_list and _atom_site. Compare DHA205 CB with S1T of AHZ A 1100 and B 1101 in the identity copy. | supports | Of eight modeled copies of residue 205, the closest β-carbon to each thiazole sulfur belongs to a neighboring subunit. The distances are 5.290 Å for A under operation 3 and 5.535 Å for B under operation 4. This product geometry does not measure the sulfur transfer itself. |
| thi4-adt-convert | PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/; Figures 1b and 2a and Results on the late intermediate. Compare the fresh, incubated and denatured preparations. | supports | Peak B decreased as the ADT peak C increased during six hours with intact yeast Thi4. Heating the protein before incubation prevented this conversion. Peak letters refer to this separation. |
| thi4-adt-host | PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/; Experimental methods, overexpression and purification of THI4p, and Figure 2a. | supports | The study expressed yeast THI4 from pET28 in E. coli BL21(DE3). The enzyme preparation enriched in peak B supplied the bound intermediate for the conversion assay. |
| thi4-adt-identity | PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/; Figure 3a–c and Results on isolation and characterization of peak B. | supports | The precursor and ADT had the same mass. The ion near m/z 595 from peak B yielded a predominant ADP fragment near 426. NMR correlations and mass spectra supported assignment of the bound precursor as the adenylated thiazole tautomer 13. |
| thi4-adt-proposal | PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/; Figure 4a–b and the discussion of C2 stereochemistry. | context_only | The crystal shows ADT. The authors modeled an R configuration at C2 of compound 13 and proposed roles for His237 and the phosphate group during aromatization. Their spectra did not determine the configuration. |
| thi4-adt-earlier | PMID:26919468 https://pmc-oa-opendata.s3.amazonaws.com/PMC4811699.1/PMC4811699.1.xml; Results on yeast Thi4 variants and discussion of His237. Compare Figure S7 with Figure 10. | supports | H237N converted ADP-ribose to ADP-ribulose but failed to reach the glycine imine in that assay. This earlier defect prevents assigning a specific role in the final tautomer conversion from the variant result alone. |
| thi4-adt-ion | PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/; Results on characterization of peak B, paragraph comparing the fragmentation patterns of 13 and ADT. | supports | The authors report a decarboxylation fragment at m/z 551 for ADT. The ion arose during mass analysis and does not time the loss of carbon dioxide in yeast. |
| thi4-adt-cleave | PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/; Figure 2b–d and methods for cleavage of compound 13 by nucleotide pyrophosphatase. | supports | An added snake venom enzyme cleaved the isolated tautomer 13 to AMP and an early peak D. The diagram assigns a carboxylated phosphate to D. Compound 13 is distinct from the aromatic ADT product. |
| thi4-adt-vinyl | PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/; Figures 5–7, chemical reactivity of 13 and comparison with an authentic standard. | supports | Free compound 13 decomposed to ADP and a vinyl compound assigned as 16. The authors followed further loss of the carboxyl group in heavy water to give vinyl product 17. This degradation did not yield ADT. The vinyl side chain differs from the phosphorylated side chain of the Thi6 substrate. |
| thi4-adt-aggregate | PMID:39777162 https://pmc.ncbi.nlm.nih.gov/articles/PMC11704421/; Table 1, row r_temp2 for the THI4 group. Compare the discussion of changes to Yeast9. | context_only | The revised metabolic model combines hydrolysis and carbon loss in one equation from ADT and water to AMP, thiazole phosphate, carbon dioxide and a proton. The model does not distinguish a single reaction from a sequence of steps. |
| thi4-adt-sulfide | PMID:39777162 https://pmc.ncbi.nlm.nih.gov/articles/PMC11704421/; Table 1, row r_temp3 and discussion of the THI4 gene assignment. | context_only | The reconstruction supplies hydrogen sulfide to the ADT synthesis reaction. This is a modeling choice. It omits the change in the sulfur donor protein measured for wild-type yeast Thi4. |
| thi4-adt-growth | PMID:7941734 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7941734+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Indexed abstract, final sentence on thi4::URA3 and rescue with hydroxyethyl thiazole. | supports | A yeast THI4 disruption caused thiamine auxotrophy. Added hydroxyethylthiazole restored growth. The rescue places the defect upstream of the salvage route without establishing that free hydroxyethylthiazole normally leaves Thi4. |
| thi4-adt-reporter | PMID:7941734 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7941734+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Indexed abstract, THI4 promoter fusion during batch culture. | context_only | The authors observed high expression of a centromeric THI4 promoter–lacZ fusion without thiamine and repression at about 1 µM thiamine. The reporter measures promoter activity separately from native RNA abundance. |
| thi4-adt-protein | PMID:22031445 https://pubmed.ncbi.nlm.nih.gov/22031445/; Results on yeast Thi4, Figure 4A–D and Methods summary, BY4741. | supports | The C-terminal His6 protein from yeast contained a modified peptide spanning residues 194–216 with a 34 Da loss. The authors compared cellular Thi4 with thiamine in cells and medium. Across four experiments they reported a Thi4 to thiamine ratio of 1 to 1.1 ± 0.2. |
| thi4-adt-workup | PMID:22031445 https://pubmed.ncbi.nlm.nih.gov/22031445/; Figures 1–2 and 4C, discussion of residue 205 and the neighboring cysteine. | supports | The authors distinguish loss of sulfur from Cys205 from the subsequent cyclic thioether involving Cys204 seen during sample analysis. The peptide mass change alone cannot assign the modified residue. |
| thi4-adt-plants | PMID:17174261 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17174261+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Indexed abstract, Arabidopsis th1 mutant and enzyme complementation. Reference 59 in Han et al. | context_only | The study concerns a plant pyrimidine kinase and thiamine phosphate pyrophosphorylase. It cannot assign the enzyme responsible for yeast ADT turnover. |
| thi4-adt-decay | PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/; Figures 5, 6 and 7a–c, time course of decomposition of the free tautomer. | context_only | The plotted rate constant of 0.0746 per day gives a half-life of about 9.3 days. The time course follows chemical decay of free compound 13. It does not give the rate of the enzyme-bound reaction. |
| thi4-adt-letters | PMID:16734458 https://pmc.ncbi.nlm.nih.gov/articles/PMC2631426/; Figure 1, panels a–d, and analysis of isolated peak A. | context_only | The earlier study assigned its stable peak A to ADT. The later tautomer study labels ADT peak C. Match the products by chemical characterization across experiments. |
| thi4-adt-sites | DOI:10.2210/pdb2gjc/pdb https://www.rcsb.org/structure/2GJC; Archived 2GJC, _entity_src_gen and _atom_site, author residues A 205 and B 205. Compare 3FPZ. | context_only | The earlier entry named S288C and modeled cysteine at position 205. The replacement lacks a yeast strain assignment. Reference sequence alignment is insufficient to transfer the old strain annotation. |
| thdp-id | UniProtKB:P47173 https://rest.uniprot.org/uniprotkb/P47173.json; UniProtKB JSON, /genes/0/orderedLocusNames/0, /organism/taxonId, /sequence/length, /entryAudit, /uniProtKBCrossReferences/4, /14 and /17. | supports | The reviewed 342-residue S288C protein P47173 corresponds to YJR142W, SGD S000003903, GeneID 853607 and RefSeq NP_012676.3. Its recommended name still describes it as uncharacterized. |
| thdp-activity | PMID:23834287 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23834287+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Author abstract, comparison of recombinant Nudix homologues and thiamine phosphate substrates. | supports | The yeast homologue hydrolyzed thiamine diphosphate (ThDP). The authors found no activity on thiamine monophosphate (ThMP, also called TMP) in the recombinant protein panel. |
| thdp-stress | PMID:23834287 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23834287+AND+SRC%3AMED&amp;resultType=core&amp;format=json; Author abstract, S. cerevisiae YJR142W deletion and overexpression comparisons. | context_only | Deleting YJR142W increased sensitivity to oxythiamine. Overexpression increased resistance. The challenge tests protection from a thiamine analogue and leaves the rate of turnover of normal ThDP unknown. |
| thdp-construct | DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism; p. 535, expression constructs, yeast cDNA ScCD00100772 and the preceding Tnr3 cloning description. Reader lines 24–26. | supports | The authors cloned the S. cerevisiae YJR142W coding region from cDNA ScCD00100772 into pET-43.1a by the same method as Tnr3, with a C-terminal hexahistidine tag. They expressed the protein in Escherichia coli Rosetta 2. |
| thdp-rates | DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism; p. 537, Table 1, Yjr142w column, ThMP and ThDP rows and caption. Reader lines 49–51. | supports | At 0.4 mM substrate, pH 8 and 5 mM magnesium chloride, Yjr142w activity was 68 ± 2 nmol per minute per mg with ThDP and below 0.1 with TMP. The reported uncertainty is the standard error of the mean. |
| thdp-kcat | DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism; p. 538, Table 2, Yjr142w block, ThDP row. Reader line 64. | supports | The reported ThDP Km was 305 ± 33 µM and the turnover number was 0.085 ± 0.005 per second for recombinant Yjr142w. |
| thdp-damage | DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism; p. 537, Table 1, Yjr142w column, ThDP, oxyThDP and oxoThDP rows. Reader lines 49–51. | supports | Yjr142w activities in nmol per minute per mg were 284 ± 26 for oxythiamine diphosphate and 973 ± 100 for oxothiamine diphosphate, compared with 68 ± 2 for ThDP. The two damaged substrates gave different rates. |
| thdp-assay | DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism; Enzyme assays and results on ThDP and analogues, reader lines 29–31 and 59–62. | supports | Yjr142w released orthophosphate from ThDP. The chromatographic assays described for oxyThDP, oxoThDP and thiamine triphosphate do not directly identify the organic product of native ThDP hydrolysis. |
| thdp-adt | DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism; Results, comparison of the predicted biosynthetic roles with the enzyme assays, reader lines 55–57. | context_only | The authors explicitly state that they did not test adenylated thiazole diphosphatase activity. Their argument against this function is based on the distribution of the homologues. |
| thdp-cto | PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/; PMC4513125, YCR015C results, paragraph discussing supplemental Figure 2 and reference 51. | context_only | The authors found no significant rise in TMP after deleting YCR015C. They suggested a possible role for Cto1 in hydrolyzing damaged monophosphates by analogy with Yjr142w and explicitly left that hypothesis for testing. |
| thdp-pho | PMID:2407294 https://pubmed.ncbi.nlm.nih.gov/2407294/; Indexed author abstract, findings (a) and (b) on the PHO3 enzyme at pH 5.0. | supports | The yeast acid phosphatase had a Km of 1.7 µM for thiamine pyrophosphate (ThDP) and 1.6 µM for TMP at pH 5. The competitive inhibition by free thiamine was measured with TMP as substrate. |
| thdp-tag | DOI:10.1093/nar/gkt933 https://doi.org/10.1093/nar/gkt933; LoQAtE methods, GFP library and manual localization scoring. | supports | The library expresses C-terminal GFP fusions under native promoters. A below-threshold score means the screen could not assign a location from the signal in that condition. |
| thdp-yc | PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/sites/molgen.loqate/files/proteomesummarylatestversion.xlsx; LoQAtE, Sheet1, row 4679 (YJR142W), columns A, F, K, P, U, V and AA. | supports | The GFP screen scored Yjr142w in the cytosol after treatment with DTT or hydrogen peroxide and during starvation. The control, Pup2-DAmP and MA3 signals fell below threshold. |
| thdp-pv | PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/sites/molgen.loqate/files/proteomesummarylatestversion.xlsx; LoQAtE, Sheet1, row 2380 (PHO3), columns A–C, F, K, P, U, V and AA. | supports | The atlas assigned the PHO3 fusion to the vacuole under all six conditions. The annotation in the description column concerns periplasmic function. The images alone cannot establish the activity or integrity of the fusion. |
| thdp-yf | DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx; Supplementary Data 1, (B) Cytosolic pool estimates, row 2562, A–G and M. | supports | Across six maps, the mean fraction of P47173 (YJR142W) recovered in the cytosol was 99.07% with a standard deviation of 0.96 percentage points. Column C gives an ambiguous reference classification. |
| thdp-cf | DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx; Supplementary Data 1, (B) Cytosolic pool estimates, rows 795 and 2562, A–G and M. | context_only | The same six maps recovered a mean of 98.64% of Cto1 and 99.07% of Yjr142w in the cytosolic fraction. Recovery in the same fraction does not demonstrate transfer of TMP between the two proteins. |
| thdp-link | RHEA:27999 https://www.rhea-db.org/rhea/27999; Rhea RDF, 27998 citation for PMID 2407294 and 27999 substrates and products. | supports | Rhea associates the study of the yeast PHO3 phosphatase with this reaction family. The forward equation releases one phosphate and retains one on the thiamine moiety. |
| thdp-58937 | RHEA:27999 https://www.rhea-db.org/rhea/27999; Rhea RDF, 27999 rh:substrates, 27998_L rh:contains1, Participant_27998_compound_5328 rh:compound, Compound_5328 rh:chebi. | supports | Rhea 27999 assigns thiamine diphosphate (CHEBI:58937) to the substrates with coefficient one. |
| thdp-15377 | RHEA:27999 https://www.rhea-db.org/rhea/27999; Rhea RDF, 27999 rh:substrates, 27998_L rh:contains1, Participant_27998_compound_1283 rh:compound, Compound_1283 rh:chebi. | supports | Rhea 27999 assigns water (CHEBI:15377) to the substrates with coefficient one. |
| thdp-37575 | RHEA:27999 https://www.rhea-db.org/rhea/27999; Rhea RDF, 27999 rh:products, 27998_R rh:contains1, Participant_27998_compound_5658 rh:compound, Compound_5658 rh:chebi. | supports | Rhea 27999 assigns thiamine phosphate (CHEBI:37575) to the products with coefficient one. |
| thdp-43474 | RHEA:27999 https://www.rhea-db.org/rhea/27999; Rhea RDF, 27999 rh:products, 27998_R rh:contains1, Participant_27998_compound_5518 rh:compound, Compound_5518 rh:chebi. | supports | Rhea 27999 assigns phosphate (CHEBI:43474) to the products with coefficient one. |
| thdp-15378 | RHEA:27999 https://www.rhea-db.org/rhea/27999; Rhea RDF, 27999 rh:products, 27998_R rh:contains1, Participant_27998_compound_3249 rh:compound, Compound_3249 rh:chebi. | supports | Rhea 27999 assigns a proton (CHEBI:15378) to the products with coefficient one. |
| thdp-challenge | DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism; Figures 4 and 5, growth and metabolite comparisons, selected reader lines 76–81. | context_only | In the BY4741 oxythiamine challenge, overexpression of YJR142W maintained more ThDP and a higher ThDP to thiamine ratio than the empty vector. The fluorescence method measures thiochromes and cannot quantify oxythiamine or its phosphates. |
| thdp-replicates | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx; Supplementary Data 3, MC split, rows 333 and 4237, columns B, O, Q and S. | context_only | The detailed fractionation sheet reproduces the six-map recovery means and standard deviations for P47173 and P25616. These rows and Supplementary Data 1 summarize the same experiments. |
| thdp-group | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx; Supplementary Data 3, MC split, rows 1587–1590, columns B and F. | context_only | Four entries share the group P24031, P00635, P38693 and P35842. This measurement cannot locate Pho3 separately from Pho5, Pho12 and Pho11. |
| thi3-study-reg | UniProtKB:Q07471 https://www.uniprot.org/uniprotkb/Q07471/entry; results[0], genes[0], organism, uniProtKBCrossReferences[16,19] and sequence, position 488 | supports | S288C THI3 at YDL080C encodes a 609-residue protein with Asn488. The entry links GeneID 851479 and SGD S000002238. |
| thi3-study-pdc | UniProtKB:P32896 https://www.uniprot.org/uniprotkb/P32896/entry; results[0], genes[0], organism, uniProtKBCrossReferences[19,22] and sequence | supports | S288C PDC2 at YDR081C encodes a 925-residue protein. The entry links GeneID 851654 and SGD S000002488. |
| thi3-study-two | UniProtKB:P38141 https://www.uniprot.org/uniprotkb/P38141/entry; results[0], genes[0], organism, uniProtKBCrossReferences[14,17] and sequence | supports | S288C THI2 at YBR240C encodes a 450-residue protein. The entry links GeneID 852542 and SGD S000000444. |
| thi3-study-host | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; pp. 3992–3993, yeast strains and reporter methods, Table 1 and Figure 1 legend | supports | NKC25 carries a THI3 deletion in Y187. The one-hybrid assay measured the MEL1 reporter through secreted alpha-galactosidase activity, normalized to culture density. The plotted values average two experiments. |
| thi3-study-pad | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; p. 3993, Table 1, pAS2-PDC2 and pACT2-PDC2, and Figures 1–2 | supports | The one-hybrid assay tethered Pdc2 through the Gal4 DNA-binding domain. The two-hybrid assay paired Pdc2 fused to the activation domain with Thi3 fused to the DNA-binding domain. |
| thi3-study-tad | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; p. 3993, Table 1, pAS2-THI2 and pACT2-THI2, and Figures 1–2 | supports | The one-hybrid assay used Thi2 fused to the Gal4 DNA-binding domain. In the two-hybrid comparison Thi2 carried the activation domain and Thi3 the DNA-binding domain. |
| thi3-study-pact | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; p. 3993, Figure 1, pAS2-PDC2 in Y187 and NKC25 | supports | The Pdc2 reporter rose at low thiamine in Y187. In the thi3 deletion strain both bars remained near the high-thiamine value of Y187. The Thi3 fusion alone gave little activity in Y187. |
| thi3-study-tact | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; p. 3993, Figure 1, pAS2-THI2 in Y187 and NKC25 | supports | Low thiamine raised reporter activity with tethered Thi2 in Y187. The thi3 deletion retained similar activity at both thiamine levels, close to the lower Y187 value. |
| thi3-study-pbind | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; p. 3993, Figure 2, pACT2-PDC2 with empty, wild-type and N488D partners, and section 3.2 | supports | The Thi3 and Pdc2 pair gave much more reporter activity at low thiamine. The N488D pair gave high activity under both conditions. Pdc2 itself has activation activity, which limits interpretation of the signal as a measure of binding. |
| thi3-study-tbind | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; p. 3993, Figure 2, pACT2-THI2 with pAS2-1 or pAS2-THI3 | supports | The two-hybrid signal with Thi3 and Thi2 exceeded the empty binding-domain control and was higher at low thiamine. The response was smaller than for the Thi3 and Pdc2 pair. |
| thi3-study-pull | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; pp. 3992–3994, Table 1, pYES2/NT and pTNT constructs, and Figure 3, input and resin controls | supports | Radiolabeled Pdc2 residues 407–925 were retained with N-terminal His6–Thi3 and His6–Thi3 N488D. Adding thiamine diphosphate and magnesium together reduced recovery with wild type and had little effect with N488D. The experiment cannot separate the two additions. |
| thi3-study-fragment | PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051; p. 3995, Figure 4, rows 1–925 and 407–581 and growth caveat in the legend | supports | At low thiamine the full-length Pdc2 one-hybrid values were 0.57 in Y187 and 0.23 without THI3. The 407–581 fusion gave 4.1 and 3.7, with two-hybrid signal 0.01 versus 0.79 for full length. The authors extended growth for the short fusion in Y187. |
| thi3-study-allele | PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/; p. 3, THI3 sequence comparison, and pp. 4–5, allele replacement | supports | The 59A and S288C Thi3 proteins have 621 and 609 residues, respectively. The authors report three amino acid substitutions and a reading frame difference from residue 605. The replacement in 59A tests the allele as a whole. |
| thi3-study-group | PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/; pp. 2–3, chromosome IV expression locus and Table 1, THI11, THI12 and THI13 | supports | The study reports that 59A lacks THI5. Cross-hybridization prevented the authors from resolving THI11, THI12 and THI13 on the array. They treated these genes as one expression response. |
| thi3-study-loss | PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/; p. 5, comparison of 59A, the THI3 replacement and the deletion strain | supports | The authors report that 59A lacking THI3 required exogenous thiamine. They compared this strain with the parent and a 59A derivative carrying the S288C allele of THI3. |
| thi3-study-rna | PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/; pp. 5–6, Figure 5, top panel, 24 and 20 °C | supports | The relative RNA signal labeled THI11 fell by about 2.5 log units at 24 °C when the S288C allele replaced THI3 in 59A. Deletion lowered it further. At 20 °C both derivatives also gave lower signals than 59A. |
| thi3-study-scale | PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/; pp. 9–10, Table 2, THI11 assay, and quantitative PCR normalization | supports | The authors list one primer pair for the THI11 measurement and normalize to UBC6. They set the lowest THI11 replicate in the THI3 deletion to zero. The plotted scale cannot establish absolute transcript absence. |
| thi3-study-cis | PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/; pp. 4 and 6, Figures 3B and 4, THI7 expression in the segregants | supports | The S288C THI7 allele was associated with higher THI7 array signal. Within each THI7 allele group the average signal was higher with THI3 from 59A. Segregants varied within the groups. |
| thi3-study-THI13 | Entrez:851353 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=851353&amp;rettype=xml; NCBI Gene XML, Gene-ref locus, locus tag and Gene-commentary transcript accession and version | context_only | The S288C THI13 gene at YDL244W links to the reference transcript NM_001180304.1. |
| thi3-study-THI11 | Entrez:853621 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=853621&amp;rettype=xml; NCBI Gene XML, Gene-ref locus, locus tag and Gene-commentary transcript accession and version | context_only | The S288C THI11 gene at YJR156C links to the reference transcript NM_001181814.3. |
| thi3-study-THI12 | Entrez:855384 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=855384&amp;rettype=xml; NCBI Gene XML, Gene-ref locus, locus tag and Gene-commentary transcript accession and version | context_only | The S288C THI12 gene at YNL332W links to the reference transcript NM_001183170.1. |
| thi3-study-THI5 | Entrez:850486 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=850486&amp;rettype=xml; NCBI Gene XML, Gene-ref locus, locus tag and Gene-commentary transcript accession and version | context_only | The S288C THI5 gene at YFL058W links to the reference transcript NM_001179909.1. |
| thi3-study-chip4 | PMID:22404710 https://doi.org/10.1111/j.1574-6968.2012.02543.x; pp. 143–144, Fig. 1c–d, THI4 in YPH500 and NKC18. See Table 1 for the tagged proteins. | supports | Loss of THI3 reduced the recovery of THI4 promoter DNA with V5-tagged Thi2 and, separately, V5-tagged Pdc2. Neither assay immunoprecipitated Thi3. |
| thi3-study-chip20 | PMID:22404710 https://doi.org/10.1111/j.1574-6968.2012.02543.x; pp. 143–144, Fig. 1c–d, THI20 in YPH500 and NKC18. See Table 1 for the tagged proteins. | supports | Loss of THI3 reduced the recovery of THI20 promoter DNA with V5-tagged Thi2 and, separately, V5-tagged Pdc2. Neither assay immunoprecipitated Thi3. |
| thi3-study-tpull | PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x; pp. 473–475, Fig. 7, wild type, N488D, resin control and input. | supports | Radiolabeled Thi2 was recovered with His-tagged Thi3. With wild-type Thi3 the signal was weaker when TDP and magnesium were present together. The experiment varied both compounds together, so it cannot isolate a TDP effect. |
| thi3-study-ref-THI13 | https://www.ncbi.nlm.nih.gov/nuccore/NM_001180304.1; S288C THI13, YDL244W, RefSeq NM_001180304.1, ORIGIN positions 210–267, compared with Brion et al., Table 2. | context_only | THI13 has both exact assay sites in the reference mRNA. The entire 58-base interval matches between THI11 and THI13. The primer designations in the table run opposite to the reference transcript orientation. |
| thi3-study-ref-THI11 | https://www.ncbi.nlm.nih.gov/nuccore/NM_001181814.3; S288C THI11, YJR156C, RefSeq NM_001181814.3, ORIGIN positions 210–267, compared with Brion et al., Table 2. | context_only | THI11 has both exact assay sites in the reference mRNA. The entire 58-base interval matches between THI11 and THI13. The primer designations in the table run opposite to the reference transcript orientation. |
| thi3-study-ref-THI12 | https://www.ncbi.nlm.nih.gov/nuccore/NM_001183170.1; S288C THI12, YNL332W, RefSeq NM_001183170.1, ORIGIN positions 210–267, compared with Brion et al., Table 2. | context_only | THI12 has one difference at position 264 relative to one published assay site and an exact match at the other site. A single difference does not exclude a contribution to the measured signal. |
| thi3-study-ref-THI5 | https://www.ncbi.nlm.nih.gov/nuccore/NM_001179909.1; S288C THI5, YFL058W, RefSeq NM_001179909.1, ORIGIN positions 210–267, compared with Brion et al., Table 2. | context_only | THI5 has one difference at position 264 relative to one published assay site and an exact match at the other site. A single difference does not exclude a contribution to the measured signal. |
| snz-study-id3 | UniProtKB:P43545 https://www.uniprot.org/uniprotkb/P43545/entry; P43545, organism, genes[0], sequence and cross-references 3, 15 and 18, counting from zero. | supports | S288C SNZ3 at YFL059W encodes a 298-residue protein with Val266. The entry links to SGD S000001835, GeneID 850485 and RefSeq NP_116596.1. |
| snz-study-id2 | UniProtKB:P53824 https://www.uniprot.org/uniprotkb/P53824/entry; P53824, organism, genes[0], sequence and cross-references 4, 15 and 18, counting from zero. | supports | S288C SNZ2 at YNL333W encodes a 298-residue protein with Ile266. The entry links to SGD S000005277, GeneID 855383 and RefSeq NP_014066.1. |
| snz-study-glut3 | UniProtKB:P43545 https://www.uniprot.org/uniprotkb/P43545/entry; P43545, catalytic activity, reactionCrossReferences and reaction evidence. | context_only | UniProt assigns the glutamine reaction RHEA:31507 by similarity to Snz1 (Q03148, ECO:0000250). The equation includes glutamate and three waters among the products. |
| snz-study-glut2 | UniProtKB:P53824 https://www.uniprot.org/uniprotkb/P53824/entry; P53824, catalytic activity, reactionCrossReferences and reaction evidence. | context_only | UniProt assigns the glutamine reaction RHEA:31507 by similarity to Snz1 (Q03148, ECO:0000250). The equation includes glutamate and three waters among the products. |
| snz-study-reaction | RHEA:26406 https://www.rhea-db.org/rhea/26406; Rhea 142, reaction 26406, substrates 26405_L and products 26405_R, contains1 and contains4. | supports | The balanced reaction consumes one aldehydo-D-ribose 5-phosphate, one D-glyceraldehyde 3-phosphate and one ammonium. It yields one pyridoxal 5′-phosphate, one hydrogenphosphate, four waters and one hydron. |
| snz-study-chem | RHEA:26406 https://www.rhea-db.org/rhea/26406; Rhea 142, sides 26405_L and 26405_R, compound links 6214, 6062, 1012, 3641, 5518, 1283 and 3249. | supports | The three substrates map to CHEBI:58273, CHEBI:59776 and CHEBI:28938. The products map to CHEBI:597326, CHEBI:43474, CHEBI:15377 and CHEBI:15378. The PLP product is a discrete molecule. |
| snz-study-strain | PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/; PMC6385983.1, Strains, Media and Chemicals, Yeast, and first paragraph of Results and Discussion. | supports | YJF153 derives from YPS163 and has a functional THI3 allele. The authors distinguish its thiamine response from that of S288C. The gene deletion results concern the YJF153 background. |
| snz-study-loci | PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/; PMC6385983.1, Table 1, DMy51, DMy52, DMy54 and DMy56, and Genetic Techniques. | supports | Of the three SNZ genes, DMy51 retains SNZ2, DMy56 retains SNZ3 and DMy54 retains SNZ1. DMy52 lacks all three. The authors distinguished the SNZ2 and SNZ3 disruptions by PCR. |
| snz-study-sole3 | PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/; PMC6385983.1, Figure 3C, D and F and corresponding legend. | supports | In minimal vitamin dextrose medium without added thiamine or pyridoxine, the strain retaining SNZ3 alone grew, whereas the triple deletion showed little growth. The single snz3 deletion also grew. |
| snz-study-sole2 | PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/; PMC6385983.1, Figure 3B, D and G and corresponding legend. | supports | In minimal vitamin dextrose medium without added thiamine or pyridoxine, the strain retaining SNZ2 alone grew, whereas the triple deletion showed little growth. The single snz2 deletion also grew. |
| snz-study-bypass | PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/; PMC6385983.1, Figure 3H and paragraph after Figure 4 in Results and Discussion. | supports | With SNZ1 alone, growth was poor on minimal vitamin dextrose. Thiamine or pyridoxine restored growth. The HMP curve rose later than the vitamin controls. The text reports rescue by HMP and no rescue by the thiazole moiety. |
| snz-study-media | PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/; PMC6385983.1, Figure 2A, SD-PN-Thi, and Figure 3H, unsupplemented MVD. | context_only | The snz2 snz3 double mutant showed residual growth on the double dropout plate. Its liquid growth curve stayed near baseline on minimal vitamin dextrose. The assays differ in medium and readout. |
| snz-study-rna | PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/; PMC6385983.1, Reverse transcription-quantitative-PCR and Figures 3E–G and 4. | context_only | Added thiamine reduced the pooled SNZ2/3 RNA signal roughly tenfold. The assay combined both paralogs. Strains lacking SNZ1 grew poorly with thiamine alone and grew with both vitamins. |
| snz-study-tag | PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/; PMC6385983.1, Protein purification and Results and Discussion, section on Snz3p activity in vitro. | supports | The authors purified a hexahistidine-tagged protein assigned to SNZ3 and removed the tag before measuring activity. The paper does not establish a complete sequence match to S288C P43545. |
| snz-study-assay | PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/; PMC6385983.1, PLP synthase assay and Figure 7A–B legend. | supports | The assay followed PLP formation at 414 nm with ribose 5-phosphate, D/L-glyceraldehyde 3-phosphate and ammonium sulfate. The listed reaction mixture contained purified Snz3 without a glutaminase partner. |
| snz-study-rates | PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/; PMC6385983.1, Figure 7A–B, fitted curves and inset values. | supports | The fitted apparent Km values were 0.086 mM for ribose 5-phosphate and 0.29 mM for the D/L triose phosphate mixture. The corresponding turnover numbers were 0.044 and 0.042 per minute. |
| snz-study-scope | PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/; PMC6385983.1, Results and Discussion, interpretation of Figure 3H, and Conclusions. | supports | The authors propose that the additional PLP demand arises in synthesis of the pyrimidine moiety of thiamine. The yeast growth assays do not identify which Thi5 family member uses that PLP. |
| snz-study-figure-2 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6385983.1/335f2.jpg; Figure 2A, lower right, synthetic dextrose double dropout plate. | context_only | The snz2 snz3 row shows weak growth at the lower dilutions while the triple deletion shows no comparable spot. The plate assay has a different medium and readout from the liquid assay. |
| snz-study-figure-3 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6385983.1/335f3.jpg; Figure 3D, F, G and H, open circles and diamonds. | supports | In F and G the unsupplemented cultures grew, unlike the triple deletion in D. In H, HMP raised the endpoint above the unsupplemented culture. The HMP curve lagged behind the vitamin controls. |
| snz-study-figure-4 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6385983.1/335f4.jpg; Figure 4, pooled RNA axis and confidence intervals. | context_only | The intervals for thiamine alone and both vitamins fall below one. The interval for pyridoxine alone spans one. The plot cannot resolve separate responses of SNZ2 and SNZ3. |
| snz-study-figure-7 | https://pmc-oa-opendata.s3.amazonaws.com/PMC6385983.1/335f7.jpg; Figure 7A and B, substrate labels and fitted parameters. | supports | Both panels show PLP production rates that approach plateaus. Panel A gives 0.086 mM for ribose 5-phosphate. Panel B gives 0.29 mM for glyceraldehyde 3-phosphate. The legend identifies the triose as a D/L mixture. |
| snz-study-pho-report | https://pmc-oa-opendata.s3.amazonaws.com/PMC6027888.1/PMC6027888.1.xml; PMID 29748198, Figure 6 and caption, thiamine diphosphate readout. | context_only | The left panel measures growth on thiamine diphosphate in a heterologous host. It does not quantify thiamine monophosphate or establish cytosolic hydrolysis in Saccharomyces cerevisiae. |
| snz-study-pho-panel | https://pmc-oa-opendata.s3.amazonaws.com/PMC6027888.1/2333f6.jpg; PMID 29748198, Figure 6, S. cerevisiae PHO3 and PHO5 rows, left and right panels. | context_only | In Figure 6 the S. cerevisiae PHO3 and PHO5 rows differ for the thiamine diphosphate growth readout. The generic PNPP phosphatase comparison is marked NS. PHO8 and PHO11 are outside this comparison. |
| thi5-iron-iron | UniProtKB:P43534 https://rest.uniprot.org/uniprotkb/P43534.json; P43534, comments[2], cofactors[0], and sequence, residues 195–199. | supports | The reviewed Thi5 entry cites the yeast study PMID 23048037 for iron cation (CHEBI:24875) with experimental evidence code ECO:0000269. Its sequence has CCCFC at positions 195–199. |
| thi5-iron-inferred | UniProtKB:Q07748 https://rest.uniprot.org/uniprotkb/Q07748.json; Q07748, comments[2], cofactors[0], evidence and sequence, residues 195–199. | supports | Thi13 also has CCCFC at positions 195–199. The iron annotation cites P43534 with ECO:0000250, a transfer by sequence similarity. |
| thi5-iron-prep | PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/; Experimental Procedures, cloning and purification of THI5p and Ferrozine Assay. | supports | The investigators expressed full-length S. cerevisiae YFL058W in E. coli. They used untagged Thi5 for biochemistry and a C-terminal hexahistidine tag for crystallization. They released iron with acid and added ascorbate before the ferrozine measurement. |
| thi5-iron-standards | PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/; Table 2, ferrous ammonium sulfate, manganese, nickel and wild-type THI5p columns. | supports | The absorbance at 593 nm was 0.041 ± 0.001 for 100 nmol wild-type Thi5. The 2 and 5 nmol iron standards gave 0.032 ± 0.001 and 0.089 ± 0.001. Manganese and nickel each gave 0.000 at 100 nmol. |
| thi5-iron-cys | PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/; Table 2, rows N and A593, mutant THI5p columns C196A and C199A. | supports | At 100 nmol protein, C196A gave an absorbance of 0.009 ± 0.002 and C199A gave 0.012 ± 0.002 at 593 nm. Both readings fell below the lowest positive iron standard. The table gives no values for C195A or C197A. |
| thi5-iron-pocket | PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/; Table 2, mutant THI5p columns K62A and H66A, compared with wild type and the 2 nmol standard. | supports | The K62A and H66A variants also gave lower ferrozine signals than wild type. At 100 nmol protein the absorbances were 0.025 ± 0.001 and 0.015 ± 0.001, respectively. Both were below the 2 nmol iron standard. |
| thi5-iron-plate | PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/; Figure 5A–B and Results, Requirement of an Iron Atom for HMP-P Biosynthesis. | supports | In RWY16, wild-type THI5 supported growth without added thiamine. C195A, C196A, C197A and C199A each failed to restore comparable growth. Yeast carrying each of the four variants grew with added thiamine. |
| thi5-iron-rescue | PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/; Figure 3C–D, PLP pocket and RWY16 complementation. | supports | The structural panel places Lys62 and His66 near PLP. Without thiamine, the wild-type and Q164A controls rescued RWY16. Neither K62A nor H66A rescued growth. Both grew with added thiamine. |
| thi5-iron-plp | PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/; Figure 3A–B and Results, spectral analysis and comparison with B6 vitamer standards. | supports | Alkali shifted the absorption maximum from 425 to 400 nm. The released compound coeluted with the PLP standard. The authors found these features with both untagged and tagged Thi5. |
| thi5-iron-4h65 | DOI:10.2210/pdb4h65/pdb https://www.rcsb.org/structure/4H65; 4H65, _atom_site.type_symbol and auth_asym_id, SG atoms at author positions 195, 196, 197 and 199. | supports | Neither chain of the selenomethionine derivative models all four cysteine sulfur atoms together. The deposited coordinates contain no iron atom. |
| thi5-iron-4h67 | DOI:10.2210/pdb4h67/pdb https://www.rcsb.org/structure/4H67; 4H67, _atom_site.type_symbol and auth_asym_id, SG atoms at author positions 195, 196, 197 and 199. | supports | Chains C, D, E and F of the eight Thi5 chains each model all four cysteine sulfur atoms. The deposited coordinates contain no iron atom. |
| thi5-iron-4h6d | DOI:10.2210/pdb4h6d/pdb https://www.rcsb.org/structure/4H6D; 4H6D, _atom_site.type_symbol and auth_asym_id, SG atoms at author positions 195, 196, 197 and 199. | supports | All eight chains in the PLP-soaked crystal model the four cysteine sulfur atoms. The deposited coordinates contain no iron atom. |
| thi5-iron-plate3 | PMID:23048037 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/eedb/3516776/fd00517edf0f/zbc0501231820003.jpg; Original Figure 3B–D, chromatogram and rescue assay. | context_only | The extracted vitamer peak aligns with PLP. Growth without thiamine is evident for wild type and Q164A. N11A, W12A, K62A and H66A lack comparable rescue. |
| thi5-iron-plate5 | PMID:23048037 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/eedb/3516776/3a22d3435f41/zbc0501231820005.jpg; Original Figure 5A–B, side chains and rescue assay. | context_only | Panel A labels C195, C196, C197, F198 and C199. Panel B shows growth with thiamine. Without it, only the wild type clearly rescues RWY16 across dilutions. The four mutants are C195A, C196A, C197A and C199A. |
| thiamine-tpc1-id | UniProtKB:P53257 https://rest.uniprot.org/uniprotkb/P53257.json; P53257, organism, genes[0] and uniProtKBCrossReferences[18]. | supports | The reviewed S288C reference assigns TPC1 at YGR096W to SGD S000003328. This identifies the locus without establishing an exact sequence match to the experimental material. |
| thiamine-tpc1-goa | UniProtKB:P53257 https://rest.uniprot.org/uniprotkb/P53257.json; P53257, uniProtKBCrossReferences[32, 34, 35] and FUNCTION. | supports | The Tpc1 entry links the inner membrane, ThDP carrier function and mitochondrial transport process to direct assay annotations from SGD. The uptake annotation cites PMID 12411483, also examined here. |
| thiamine-tpc1-function | GO:0090422 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0090422; QuickGO GO:0090422, definition and exact synonym. | supports | This activity transfers thiamine pyrophosphate across a membrane. Thiamine diphosphate is an equivalent name for the cargo. |
| thiamine-tpc1-process | GO:1990545 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A1990545; QuickGO GO:1990545, definition and reference. | supports | The process covers either direction of ThDP movement across a mitochondrial membrane. Its definition cites PMID 12411483. |
| thiamine-tpc1-membrane | GO:0005743 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005743; QuickGO GO:0005743, name and definition. | supports | The term denotes the inner lipid bilayer of the mitochondrial envelope. |
| thiamine-tpc1-construct | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Methods, expression of Tpc1p, and Results, Figure 1A, lanes 2–5. | supports | The authors verified the yeast YGR096w coding insert in pMW7, expressed it in E. coli and confirmed the N terminus of the purified protein. They reconstituted this preparation in liposomes. |
| thiamine-tpc1-control | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Results, reconstitution and substrate selectivity, Figure 1A–B. | supports | Removing the Tpc1 expression vector eliminated detectable dATP exchange in the bacterial preparation. This control tests the tracer exchange assay. |
| thiamine-tpc1-exchange | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Figure 1B and F and Results, inhibition of dATP uptake. | supports | Internal ThDP or TMP supported the greatest labeled dATP uptake. Free thiamine gave little signal. The reported 0.23 and 0.27 mM values are inhibition constants for ThDP and TMP against dATP uptake. This assay did not measure the rate of TMP export from yeast mitochondria. |
| thiamine-tpc1-transport | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Table I, experiment 1 and table note, and Methods, ThPP assay. | supports | Vesicles containing recombinant Tpc1 and 20 mM ThDP at pH 6 released 0.08, 0.13, 0.26, 0.47 and 0.60 µmol ThDP per mg protein in 60 minutes at external pH 6, 6.5, 7, 7.5 and 8. The authors measured ThDP by reconstituting pyruvate decarboxylase activity. |
| thiamine-tpc1-counter | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Table I, experiment 2, external substrates at 10 mM and pH 7 on both sides. | supports | Release of ThDP in 60 minutes reached 0.61 µmol/mg with dATP and 0.65 with AMP, compared with 0.23 without added substrate. Values with adenosine, cAMP and NMN ranged from 0.19 to 0.24 µmol/mg. The table gives an example from three similar experiments. |
| thiamine-tpc1-strain | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Methods, yeast strains and deletion, and Figure 5A. | supports | The authors verified the TPC1 deletion in YPH499 by PCR and immunoblot. Wild-type mitochondria contained a band near 35 kDa that was absent from the mutant. Both samples retained the control ADP/ATP carrier. |
| thiamine-tpc1-loc | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Figure 5B–C and Results, submitochondrial fractionation. | supports | Tpc1 stayed in the membrane pellet after carbonate extraction. Digitonin released Tpc1 and the inner membrane marker Aac2 together at higher concentrations than the outer membrane marker Tom40. |
| thiamine-tpc1-pool | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Figure 3C–D and accompanying Results, galactose minimal medium without thiamine. | supports | Mitochondria from the TPC1 deletion strain contained about one eighth as much ThDP as wild type. The postmitochondrial supernatants showed no significant difference. The text reports near restoration of the mitochondrial pool by TPC1 complementation. |
| thiamine-tpc1-als | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Figure 3A and accompanying Results, mitochondrial extracts. | supports | On galactose without thiamine, mitochondrial acetolactate synthase activity in the mutant was about one fifth of wild type. Adding ThDP to the assay largely restored activity. |
| thiamine-tpc1-growth | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Figure 2A, glucose minimal medium. | supports | Thiamine or the combination of valine and isoleucine restored growth of the deletion strain. Neither amino acid alone nor either thiazole precursor restored growth. |
| thiamine-tpc1-ethanol | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Figure 3E–H and Figure 4, ethanol and galactose comparisons. | supports | In minimal medium with ethanol and no thiamine, the deletion had no significant effect on mitochondrial ThDP or acetolactate synthase activity. Tpc1 abundance was low on ethanol relative to galactose. |
| thiamine-tpc1-rich | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Figure 3I–J and accompanying Results, rich medium. | supports | On rich galactose medium the deletion reduced mitochondrial ThDP while raising the postmitochondrial level about 7.5-fold. The authors found no comparable differences with ethanol or lactate. |
| thiamine-tpc1-model | PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/; Discussion, paragraph proposing ThPP uptake and counterexchange. | supports | The authors propose import of cytosolic ThDP and possible exchange for matrix TMP. For matrix hydrolysis they cite rat liver work and an unpublished yeast observation. They did not trace newly synthesized ThDP from Thi80 or demonstrate the proposed TMP return in yeast. |
| thiamine-tpc1-figure1 | PMID:12411483 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77f5/131080/12ded6a7e33d/cdf583f1.jpg; Figure 1, A–B and F. | context_only | The purified band is visible in lane 5. Preloading with either vitamin phosphate gave a large dATP uptake signal. Free thiamine gave little signal in either comparison. |
| thiamine-tpc1-figure2 | PMID:12411483 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77f5/131080/bf77e02c1ada/cdf583f2.jpg; Figure 2, A. | context_only | The mutant grows with both branched-chain amino acids together. Neither alone supports comparable growth. HET and thiazole also fail to restore growth. |
| thiamine-tpc1-figure3 | PMID:12411483 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77f5/131080/1b4257990045/cdf583f3.jpg; Figure 3, A, C–E and G–J. | context_only | The mutant loses mitochondrial ThDP and enzyme activity on galactose without thiamine. The mitochondrial difference disappears on ethanol. On rich galactose medium the supernatant signal increases. |
| thiamine-tpc1-figure4 | PMID:12411483 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77f5/131080/878f4dc9ee10/cdf583f4.jpg; Figure 4, carbon source comparison. | context_only | The galactose signal is much larger than the ethanol signal. The plot compares protein abundance across growth conditions. |
| thiamine-tpc1-figure5 | PMID:12411483 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77f5/131080/65e01a6cbb51/cdf583f5.jpg; Figure 5, A–C. | context_only | The Tpc1 band disappears in the deletion lane. Tpc1 stays in the carbonate pellet and follows Aac2 during detergent extraction. Tom40 is extracted earlier. |
| thiamine-stress-het | PMID:1849514 https://pubmed.ncbi.nlm.nih.gov/1849514/; p. 2718, Table 1, hydroxyethylthiazole kinase row and footnote. See p. 2717 for the extracts. | supports | After growth without or with 0.2 µM thiamine, hydroxyethylthiazole kinase activity fell from 26.6 to 2.9 in IFO 10482 and from 28.6 to 25.1 in its thi80-1 derivative NTR7. These are means of two experiments in nmol per mg protein per 30 min. |
| thiamine-stress-contrast | PMID:1849514 https://pubmed.ncbi.nlm.nih.gov/1849514/; p. 2718, Table 1 and comparison in the first column. | supports | With added thiamine, NTR7 retained 87.8% of hydroxyethylthiazole kinase activity and 39.5% of thiamine-phosphate pyrophosphorylase activity relative to growth without added thiamine. The separate pyrophosphokinase row gives only one activity per strain. |
| thiamine-stress-contents | PMID:1849514 https://pubmed.ncbi.nlm.nih.gov/1849514/; p. 2718, Table 2, intracellular concentrations and footnote. | context_only | Mean intracellular TMP rose from 2.4 to 8.0 µM in the parent and from 2.4 to 5.4 µM in NTR7 when the growth medium contained 0.2 µM thiamine. Diphosphate rose from 41.1 to 106.7 µM and from 37.0 to 59.8 µM, respectively. Each value represents two experiments. |
| thiamine-stress-design | PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x; Table 1, growth conditions and stress treatments, and Figure 2 caption. | context_only | The wild type was BY4741. The authors distinguished early and late log phase at optical densities near 0.3 and 1.2. They used 1 mM peroxide or 1 M sorbitol for 30 minutes before RNA analysis and one hour before enzyme assays. RDN18 served as the RNA reference. |
| thiamine-stress-syn | PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x; Methods, extract preparation and enzyme activity assays, THI6 reaction. | supports | The authors incubated dialyzed yeast extract with 20 µM hydroxyethylthiazole phosphate, 25 µM HMP-PP and 10 mM MgCl₂ at pH 7.5 for 45 minutes. They measured TMP by reverse-phase HPLC. This assay starts with both precursors already activated. |
| thiamine-stress-kin | PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x; Methods, extract preparation and enzyme activity assays, THI80 reaction. | supports | In a separate reaction at pH 9, the authors supplied dialyzed yeast extract with 25 µM free thiamine, 20 mM ATP and 10 mM MgCl₂. They measured thiamine diphosphate by reverse-phase HPLC after 60 minutes. They did not supply TMP in this assay. |
| thiamine-stress-supp | PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x; Results, reference characteristics of thiamine metabolism, opening comparison. The authors describe these data without plotting them. | supports | The authors report that adding thiamine to the growth medium reduced THI4 RNA more than 1,000-fold, THI6 RNA 35-fold and TMP synthase activity 50-fold. |
| thiamine-stress-activity | PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x; Results, reference characteristics of thiamine metabolism, comparison before Figure 2. No underlying values shown. | supports | The authors report sixfold higher thiamine pyrophosphokinase activity in extracts from cells grown without added thiamine than in extracts from supplemented cells. They report little difference in THI80 RNA. |
| thiamine-stress-aging | PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x; Figure 2 and accompanying Results, growth without added thiamine. See Methods for extraction of cellular esters. | context_only | From early log to stationary phase, pyrophosphokinase activity declined while THI80 RNA changed little and cellular diphosphate rose slightly. TMP synthase activity held through late log phase. Cellular TMP fell only at stationary phase. The authors extracted the cellular pools separately with trichloroacetic acid. |
| thiamine-stress-stress | PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x; Results for Figure 4a–b, early log phase. | supports | After peroxide or sorbitol treatment, THI80 RNA increased in medium without thiamine and decreased slightly in supplemented medium. Under sorbitol in supplemented medium, THI6 RNA doubled and THI4 RNA rose sevenfold. |
| thiamine-stress-late | PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x; Results for Figure 5a–b, wild type in late log phase, and figure caption. | supports | In supplemented cells, sorbitol raised TMP synthase activity twofold and pyrophosphokinase activity 3.4-fold relative to the unstressed control. The authors found no significant activation in medium without thiamine. |
| thiamine-stress-dose | PMID:26284264 https://doi.org/10.18388/abp.2015_1044; pp. 446, 448–449, strain and concentration series, Figure 3. Approximate S. cerevisiae bar heights only. | context_only | After overnight growth and an hour in fresh medium, BY4741 contained about 2, 17 and 27 nmol of thiamine diphosphate per mg protein at 0, 1.4 and 200 µM external thiamine, respectively. Free thiamine also rose. The assay measured cellular contents by HPLC after acid extraction. |
| thiamine-stress-rna | PMID:26284264 https://doi.org/10.18388/abp.2015_1044; p. 449, Figure 4, THI80 panel and caption. Approximate S. cerevisiae bar heights on its own reference scale. | supports | At 0, 1.4 and 200 µM thiamine, the relative THI80 RNA signals were about 1, 0.55 and 0.5. The authors normalized S. cerevisiae separately from the Candida series. These estimates describe the plotted means. |
| thiamine-stress-perox | PMID:26284264 https://doi.org/10.18388/abp.2015_1044; pp. 446 and 451, growth conditions and Figures 6–7. Approximate S. cerevisiae bar heights relative to each untreated control. | context_only | After one hour with 1 mM peroxide, diphosphate was about 87% of control without thiamine and 92% with it. Free thiamine was undetectable without supplementation. THI80 RNA ratios were about 1.3 and 0.46. The authors used OD600 of 0.4–0.5 for RNA and 0.8–1 for other assays. |
| thiamine-stress-mutants | PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x; Results for Figures 6–7 and their captions, early log cultures with thiamine. | context_only | The text describing the control comparison says TMP synthase activity ceased in thi4Δ. The next comparison reports a twofold increase in the same mutant under peroxide or sorbitol. I did not use the first statement to assign a loss of synthase activity to thi4Δ. |
| thiamine-stress-kow | Ewa Kowalska, Jagiellonian University dissertation (2012) https://ruj.uj.edu.pl/server/api/core/bitstreams/a52bb7df-057b-4d90-a08c-71569f5c3ce0/content; pp. 115–117, Figures 46–47, control and stress comparisons. | context_only | Figure 46 shows reduced but measurable TMP synthase activity in thi4Δ and marks absent activity in thi6Δ. Figure 47 shows about twice the thi4Δ control activity after peroxide or sorbitol. The respective mutant controls differ from wild type. |
| thiamine-stress-wol | Natalia Wolak, Jagiellonian University dissertation (2015) https://ruj.uj.edu.pl/server/api/core/bitstreams/41091bdb-cabd-4ff6-be38-2a830558ea51/content; Figure 38, S. cerevisiae series and separate axes for the two analytes. | context_only | The S. cerevisiae series shows increasing cellular diphosphate with added thiamine. The large increase in free thiamine at the highest dose uses a broken scale. This comparison checks the reading of the article and supplies no independent replicate. |
| thiamine-recheck-plp | RHEA:26406 https://www.rhea-db.org/rhea/26406; Rhea 142 RDF, reaction 26406, substrates 26405_L and products 26405_R. Follow numbered contains predicates through participant and compound to ChEBI accession. | supports | The reaction uses one aldehydo-D-ribose 5-phosphate, one D-glyceraldehyde 3-phosphate and one ammonium. The products include four waters through Participant_26405_compound_1283. Pyridoxal phosphate, phosphate and a proton each have coefficient one. |
| thiamine-recheck-diphosphate | RHEA:27999 https://www.rhea-db.org/rhea/27999; Rhea 142 RDF, reaction 27999, sides 27998_L and 27998_R, contains1, compound and ChEBI accession for all five participants. | supports | One thiamine diphosphate and one water yield one thiamine phosphate, one phosphate and one proton. This hydrolysis leaves a phosphate on thiamine. It does not produce free thiamine. |
| thiamine-recheck-construct | PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/; Pages 157–158, strains, plasmids, preparation of recombinant proteins and assay of TMP synthesis. Figure 3 on page 159 identifies the preparations. | supports | The authors amplified the intact THI6 coding sequence from yeast genomic DNA. The bacterial expression vector added a C-terminal myc epitope and six histidines. They used E. coli DH5α and partially purified Thi6 in the coupled assay. |
| thiamine-recheck-measurement | PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/; Page 158, TMP synthesis assay, reaction termination and fluorometric determination. | context_only | The authors stopped the reaction and removed protein before adding diastase to convert TMP into free thiamine for detection. This analytical step cannot identify the endogenous enzyme that hydrolyzes TMP. |
| thiamine-recheck-species | PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/; Results for recombinant CgTHI6, Figure 4A–C and discussion of ADT as a substrate. | context_only | The Candida glabrata enzyme phosphorylated thiazole and formed thiamine phosphate in the coupling assay. The authors detected no reaction with ADT in the separate comparison. This does not establish the substrate range of the Saccharomyces construct. |
| thiamine-bypass-markers | PMID:12777485 https://pubmed.ncbi.nlm.nih.gov/12777485/; Wightman and Meacock, p. 1448, Table 1, strains RWY15 and RWY16. | context_only | Both BY4705 derivatives carry disruptions of THI11, THI12 and THI13. The THI5 disruption uses URA3 in RWY15 and KANMX4 in RWY16. |
| thiamine-bypass-pair | DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf; Table S1, p. 20, RWY16 and THI20/21 rows. Methods S1, p. 24. | context_only | RWY16 carries defects in THI5, THI11, THI12 and THI13 in the BY4705 background. The authors constructed the thi20/21 mutant in BY4741. Table S1 lists YOL055C and YPL258C for the latter pair. |
| thiamine-bypass-strains | DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf; Table S1, p. 20, THI4 and THI6 rows. | context_only | The thi4 strain is a homozygous diploid in the BY4743 background with a defect at YGR144W. The thi6 strain from EUROSCARF is a BY4741 derivative affected at YPL214C. |
| thiamine-bypass-design | DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf; Methods S2 and S5–S6, pp. 24–27, extraction, measurement and order of additions. | context_only | The authors added each compound to aliquots of pooled plant extract after extraction. They measured yeast optical density after 17 hours and used a thiamine standard curve to express the growth response in molar thiamine equivalents. |
| thiamine-bypass-grid | PMID:35037254 https://pmc.ncbi.nlm.nih.gov/articles/PMC9303440/; Results, yeast assays in spiked plant extracts, and Figure 3a–c. | supports | The four yeast assays distinguished 60 coded samples in four groups. Each spike and the mock control had ten samples. Free thiamine, TMP and thiamine diphosphate fell into one group. |
| thiamine-bypass-hmp | PMID:35037254 https://pmc.ncbi.nlm.nih.gov/articles/PMC9303440/; Figure 4a–d, HMP and mock bars, and Results on spiked extracts. | supports | The free HMP spike increased the growth response over mock only in RWY16. The thi20/21, thi4 and thi6 assays grouped HMP with mock. The study did not include an HMP diphosphate spike. |
| thiamine-bypass-het | PMID:35037254 https://pmc.ncbi.nlm.nih.gov/articles/PMC9303440/; Figure 4a–d, HET and mock bars, and Results on spiked extracts. | supports | Free hydroxyethylthiazole increased the growth response over mock in thi4. In RWY16, thi20/21 and thi6 the HET and mock bars share a significance group. |
| thiamine-bypass-vit | PMID:35037254 https://pmc.ncbi.nlm.nih.gov/articles/PMC9303440/; Figure 4a–d, mock, TMP, thiamin and TPP bars. Figure 4d, significance groups. | supports | All four strains responded to each of the three vitamins above mock. In thi6, TMP gave a higher response than free thiamine. The diphosphate shared a significance group with each of them. |
| thiamine-bypass-codedHMP | DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf; Table S2, pp. 21–23, samples 1, 5, 12, 16, 23, 27, 34, 38, 45 and 49. | supports | All ten rows scored as HMP have a high response for RWY16 and low responses for thi4, thi6 and thi20/21. The table reports classes assigned from growth. |
| thiamine-bypass-codedHET | DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf; Table S2, pp. 21–23, samples 2, 7, 13, 24, 35, 37, 46, 51, 54 and 58. | supports | All ten rows scored as HET have a high response for thi4 and low responses for RWY16, thi6 and thi20/21. |
| thiamine-bypass-repeat | DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf; Figure S4A–D, pp. 6–7, separate stock dilutions, five samples per condition. | supports | In the unblinded repeat, the response to free HMP exceeded mock only in RWY16 and the response to free HET exceeded mock only in thi4. In thi6 the three vitamin responses were distinguishable, with the diphosphate highest. |
| thiamine-bypass-diphos | DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf; Figure S8a and accompanying text, pp. 13–14, filter-sterilized plant extracts. | context_only | The authors could not attribute the difference between thi20/21 and thi6 responses to HMP diphosphate. The analytical method measured the pyrimidine after phosphatase treatment and could not distinguish the two phosphorylated forms. |
| thiamine-bypass-growth | PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/; Kawasaki et al., pp. 157, 160–161. Figure 5a–b and Results for the YPH500 derivatives. | supports | Without added thiamine, growth of NKC9 lacking THI20 and NKC10 lacking THI21 resembled that of YPH500. The double mutant NKC11 showed little change in optical density. With 20 nM thiamine its optical density rose. |
| thiamine-bypass-capacity | PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/; Kawasaki et al., p. 160, Table 2, no plasmid. Results on p. 161. | supports | With HMP and thiazole the extracts formed TMP at 19.0, 4.7 and 20.7 pmol per minute per mg for YPH500, NKC9 and NKC10, respectively. The authors detected no activity in NKC11. Cells for this comparison grew with 20 nM thiamine. |
| thiamine-bypass-restored | PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/; Kawasaki et al., pp. 160–161, Table 2, NKC11 transformants, and Figure 6, lanes 2–5. | supports | Separate GAL1 constructs encoding C-terminally V5-tagged Thi20 and Thi21 restored TMP synthesis from HMP and thiazole to NKC11 extracts. The reported rates were 192.5 and 15.8 pmol per minute per mg, respectively. The empty vector gave no detectable activity. |
| thiamine-bypass-allele | PMID:7982968 https://pubmed.ncbi.nlm.nih.gov/7982968/; Nosaka et al., p. 30514, Figure 4a, X2180-1A and ATR7, and growth test in the caption. | supports | ATR7 carries the Glu370 to Lys substitution in Thi6. Its extract retained TMP synthase activity with no detectable thiazole kinase. ATR7 grew on agar with both free precursors and no added thiamine. |
| thiamine-bypass-rescue | PMID:7982968 https://pubmed.ncbi.nlm.nih.gov/7982968/; Nosaka et al., pp. 30512 and 30514, THI6 disruption and Figure 4b, NKC4 with pRS315 or pL-PB4. | supports | NKC4 carries thi6::URA3. With the vector alone it lacked detectable activity in both assays and failed to grow without thiamine despite both free precursors. Intact THI6 on pL-PB4 restored both activities and growth. |
| thiamine-bypass-insert | PMID:7982968 https://pubmed.ncbi.nlm.nih.gov/7982968/; Nosaka et al., p. 30514, Figure 4b, NKC4 with pL-359, pL-452 and pL-497S. | supports | All three transformants grew with HMP and thiazole without added thiamine. Their extracts retained 0.30, 13.8 and 0.10 nmol of TMP synthase activity per mg in 30 minutes, respectively. Thiazole kinase activity was below detection in each. |
| thiamine-bypass-controls | PMID:7982968 https://pubmed.ncbi.nlm.nih.gov/7982968/; Nosaka et al., p. 30514, Figure 4b and caption, pL-67S, pL-282S, pL-497S and the insertion constructs. | supports | The pL-359 and pL-452 constructs carry four-residue insertions. The pL-497S construct introduces a stop codon. Two earlier stops in pL-67S and pL-282S gave no detectable activity in either assay and no growth on the test plate. |
| thiamine-bypass-e370k | UniProtKB:P41835 https://rest.uniprot.org/uniprotkb/P41835.json; Reviewed entry 194, #/features/17 and #/sequence/value, position 370. | context_only | The S288C reference has glutamate at residue 370. The THI6-3 annotation gives lysine at this position, consistent with ATR7 in the 1994 study. The 2022 strain table identifies the locus in the separate thi6 line without assigning that substitution. |
| adt-coupling-source | gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz; GO-CAM facts[0,4,7,19,24,36,52,54,72] for RXNQT-4301 and THI-P-SYN-RXN. | supports | The model supplies ADT and water to RXNQT-4301 and lists AMP, thiazole phosphate, carbon dioxide and a proton as outputs. The same thiazole phosphate instance enters the coupling activity. It lacks the carboxyl group. The model uses CHEBI:29888 for diphosphoric acid. |
| adt-coupling-old | RHEA:22328 https://www.rhea-db.org/rhea/22328; Rhea 142, direction 22329, 22328_L and 22328_R. Compare the ionic form in GO-CAM facts[24]. | supports | The normalized equation uses CHEBI:58296, HMP diphosphate and one hydron to make thiamine phosphate and CHEBI:33019. The latter is the diphosphate trianion used in the maintained record. |
| adt-coupling-reagent | DOI:10.1021/ja061413o.s001 https://doi.org/10.1021/ja061413o.s001; Supporting information, p. S1, section C and p. S2, sections G and H. | supports | The authors added a commercial snake venom nucleotide pyrophosphatase to material released from yeast Thi4. They tested the resulting filtrate with ThiE. This experiment does not establish ADT hydrolysis by a yeast protein. |
| adt-coupling-trace | DOI:10.1021/ja061413o https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ae5d/2631426/51f98c511cca/nihms-63146-f0002.jpg; Figure 2a–b, compounds 2 and 3, AMP and the trace without pyrophosphatase. | supports | The cleavage trace shows peaks labeled 3 and AMP. The no-enzyme control instead shows the late peak labeled 2. The scheme retains the ring carboxylate in 3 and shows a saturated two-carbon chain between the ring and the phosphate. |
| adt-coupling-readout | DOI:10.1021/ja061413o https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ae5d/2631426/51f98c511cca/nihms-63146-f0002.jpg; Figure 2a and 2c, compounds 3–6 and the control without HMP-PP. | supports | The drawing places carbon loss between 4 and 5. The fluorescence trace measures compound 6 after oxidation. Its peak is much larger with HMP-PP than without it. This readout does not directly detect either the proposed carboxylated product 4 or released CO₂. |
| adt-coupling-path | PMID:16734458 https://pmc.ncbi.nlm.nih.gov/articles/PMC2631426/; PMC2631426, P7 and Figure 2 caption, compounds 2–6. | supports | The authors infer that ThiE accepts the carboxylated phosphate released from ADT. They propose rapid decarboxylation after the rings join. The assay identified thiochrome phosphate after oxidation and did not resolve the timing of carbon loss in yeast. |
| adt-coupling-yeast | PMID:8394314 https://pubmed.ncbi.nlm.nih.gov/8394314/; Kawasaki, p. 5156, Results and p. 5157, Figure 5, open and filled circles. | supports | The purified Saccharomyces preparation made TMP from HMP diphosphate with either thiazole phosphate or free hydroxyethylthiazole plus ATP. Both tests supplied a thiazole lacking a carboxyl group. Neither tested the carboxylated phosphate. |
| adt-coupling-foreign | PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/; Results P35, Figure 4C and Discussion P49–P51. | supports | Candida glabrata Thi6 showed no detectable reaction with intact ADT. The proposed mechanism uses a free carboxylated thiazole phosphate and places decarboxylation after coupling. The ADT test does not establish specificity for the free phosphate in Saccharomyces. |
| adt-coupling-protein | UniProtKB:P41835 https://rest.uniprot.org/uniprotkb/P41835.json; Reviewed P41835, comments[2–4], EC 2.5.1.3 and RHEA:47844, RHEA:47848 and RHEA:22328. | supports | The Saccharomyces Thi6 entry lists three alternatives. Only the middle equation uses the aromatic carboxylated phosphate CHEBI:62890. The other carboxylated substrate, CHEBI:62899, has an exocyclic double bond. The annotation does not demonstrate turnover of either by yeast Thi6. |
| adt-coupling-structure | CHEBI:62890 https://www.ebi.ac.uk/chebi/CHEBI:62890; ChEBI 255, CHEBI:62890, CHEBI:62912, CHEBI:62899 and CHEBI:58895, structures, charges and formulas. | supports | CHEBI:62890 represents an aromatic thiazole with a carboxylate and a saturated side chain. It has the same formula and charge as CHEBI:62899 and CHEBI:58895, which have an exocyclic double bond. The graph uses the trianion for the connectivity drawn for compound 3. The figure depicts a different protonation state. |
| adt-coupling-balance | CHEBI:62890 https://www.ebi.ac.uk/chebi/CHEBI:62890; ChEBI 255, formulas and charges for CHEBI:139151, CHEBI:15377, CHEBI:456215, CHEBI:62890 and CHEBI:15378. | supports | One ADT trianion and water balance one AMP dianion, one carboxylated phosphate trianion and two hydrons. Both sides contain 17 carbons and two phosphorus atoms and carry a net charge of −3. This is formal ionic accounting. The assay did not measure proton release. |
| adt-coupling-contrast | CHEBI:62890 https://www.ebi.ac.uk/chebi/CHEBI:62890; ChEBI 255, CHEBI:62890, CHEBI:58296, CHEBI:15378 and CHEBI:16526, formulas and charges. | supports | The carboxylated phosphate has formula C7H7NO6PS and charge −3. The other phosphate has formula C6H8NO4PS and charge −2. Removing CO₂ from the former and adding one hydron gives the composition of the latter. The balance alone cannot place this change relative to coupling. |
| adt-coupling-left | RHEA:47848 https://www.rhea-db.org/rhea/47848; Rhea 142, 47849 substrates, 47848_L, compounds 6834, 4541 and 3249. | supports | The forward reaction uses one CHEBI:62890, one HMP diphosphate (CHEBI:57841) and two hydrons (CHEBI:15378). This differs from the one hydron consumed with the uncarboxylated thiazole phosphate in RHEA:22329. |
| adt-coupling-right | RHEA:47848 https://www.rhea-db.org/rhea/47848; Rhea 142, 47849 products, 47848_R, compounds 5658, 4391 and 2106. | supports | The forward reaction produces one thiamine phosphate (CHEBI:37575), one carbon dioxide (CHEBI:16526) and one diphosphate (CHEBI:33019). The net equation does not specify whether the enzyme or an uncatalyzed step releases CO₂. |
| thi13-precursor-background | PMID:12777485 https://pubmed.ncbi.nlm.nih.gov/12777485/; Table 1, RWY11 genotype, and p. 1456, regulation of the THI5 family, first two paragraphs. | supports | RWY11 carries disruptions of THI11, THI12 and THI5 in the BY4705 background. THI13 is its only intact member of the family. The THI5 probe recognizes all four transcripts, so BY4705 gives a pooled signal. |
| thi13-precursor-control | PMID:12777485 https://pubmed.ncbi.nlm.nih.gov/12777485/; Methods, slot-blot hybridization, and p. 1456, Table 5 caption and regulation section. | supports | In duplicate slot blots the authors compared late exponential cultures after normalizing RNA signals to ACT1. Each strain has its own unsupplemented reference of 100. The table gives percentages without errors or a test for interaction between supplements. |
| thi13-precursor-het | PMID:12777485 https://pubmed.ncbi.nlm.nih.gov/12777485/; Page 1456, Table 5, HET row and unsupplemented row, with the discussion of the THI13 response. | supports | With hydroxyethylthiazole (HET) alone, the signal fell from 100 to 40 in RWY11 and to 60 in the parent BY4705. The other triple mutants retained 82 (THI11), 98 (THI5) and 82 (THI12) on the same relative scale. |
| thi13-precursor-growth | PMID:12777485 https://pubmed.ncbi.nlm.nih.gov/12777485/; Figure 8, panels b–d, aerobic and anaerobic plates, RWY15 row and accompanying growth analysis. | supports | The strain lacking all four family members grew poorly without thiamine. HMP restored growth and HET alone failed to rescue it. The plate assay tests bypass of the pyrimidine defect independently of the RNA measurements in strains with one intact gene. |
| thi13-precursor-conditions | PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x; Pages 468–469, transcript screen and Table 1, and experimental procedures, yeast strains and microarray analysis. | supports | The X2180-1A experiment compared high and low thiamine with an Agilent yeast array of 6,256 reported 60-mer probes. Results give 1 nM for low thiamine and the general methods give 10 nM. The table identifies loci but does not establish probe specificity among paralogs. |
| thi13-precursor-THI11 | PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x; Page 469, Table 1, YJR156C (THI11), high, low and ratio columns. | supports | The array signal assigned to YJR156C was 1,110 at high thiamine and 61,100 at low thiamine, a reported ratio of 55.0. |
| thi13-precursor-THI5 | PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x; Page 469, Table 1, YFL058W (THI5), high, low and ratio columns and footnote c. | supports | The array signal assigned to YFL058W was 2,080 at high thiamine and above 155,000 at low thiamine. The low-thiamine signal saturated, so the reported ratio above 74.5 is a lower bound. |
| thi13-precursor-THI12 | PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x; Page 469, Table 1, YNL332W (THI12), high, low and ratio columns and footnote c. | supports | The array signal assigned to YNL332W was 2,120 at high thiamine and above 164,000 at low thiamine. The low-thiamine signal saturated, so the reported ratio above 77.4 is a lower bound. |
| thi13-precursor-geo | GEO GPL7259 https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL7nnn/GPL7259/soft/GPL7259_family.soft.gz; Agilent 011447, G4140A, SOFT table, rows 980, 1884, 3400 and 5104 counting data rows from one. Compare ID, GENE, GENE_SYMBOL, ORF and SEQUENCE. | context_only | This 2008 submission lists 6,256 non-control rows with 6,221 distinct sequence strings. Probes A_06_P1980, A_06_P2884, A_06_P4400 and A_06_P6104 carry the labels THI13, THI5, THI11 and THI12 respectively. The probe count alone cannot identify the platform used in 2005. |
| thi13-precursor-workbook | DOI:10.1007/s00018-019-03342-8 https://media.springernature.com/full/springer-static/esm/art%3A10.1007%2Fs00018-019-03342-8/MediaObjects/18_2019_3342_MOESM1_ESM.xlsx; Dataset 1, Foglio1, rows 1580, 3067, 565 and 2163 respectively. Compare B, L and N with the four GPL7259 probe names, genes and sequences. | context_only | The later workbook pairs the same four identifiers and gene symbols with the same 60-base sequences. This comparison checks how the probe names were used across designs. It supplies no measurements of the response to thiamine. |
| thi13-precursor-probe-THI5 | https://www.ncbi.nlm.nih.gov/nuccore/NM_001179909.1; THI5, NM_001179909.1, ORIGIN positions 442–501, 748–807 and 601–660 on the coding strand. Compare the four GPL7259 rows in the order THI13, THI5, THI11, THI12. | context_only | In a full-length ungapped comparison on both strands, the minimum mismatch counts against this THI5 transcript were 4, 0, 1 and 1, respectively. Only its own probe gave an exact match among these four. Each best match was unique within this transcript. |
| thi13-precursor-probe-THI13 | https://www.ncbi.nlm.nih.gov/nuccore/NM_001180304.1; THI13, NM_001180304.1, ORIGIN positions 442–501, 748–807 and 601–660 on the coding strand. Compare the four GPL7259 rows in the order THI13, THI5, THI11, THI12. | context_only | In a full-length ungapped comparison on both strands, the minimum mismatch counts against this THI13 transcript were 0, 1, 1 and 2, respectively. Only its own probe gave an exact match among these four. Each best match was unique within this transcript. |
| thi13-precursor-probe-THI11 | https://www.ncbi.nlm.nih.gov/nuccore/NM_001181814.3; THI11, NM_001181814.3, ORIGIN positions 442–501, 748–807 and 601–660 on the coding strand. Compare the four GPL7259 rows in the order THI13, THI5, THI11, THI12. | context_only | In a full-length ungapped comparison on both strands, the minimum mismatch counts against this THI11 transcript were 6, 1, 0 and 1, respectively. Only its own probe gave an exact match among these four. Each best match was unique within this transcript. |
| thi13-precursor-probe-THI12 | https://www.ncbi.nlm.nih.gov/nuccore/NM_001183170.1; THI12, NM_001183170.1, ORIGIN positions 442–501, 748–807 and 601–660 on the coding strand. Compare the four GPL7259 rows in the order THI13, THI5, THI11, THI12. | context_only | In a full-length ungapped comparison on both strands, the minimum mismatch counts against this THI12 transcript were 5, 1, 1 and 0, respectively. Only its own probe gave an exact match among these four. Each best match was unique within this transcript. |
| hst-thi71-series | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; Methods on microarray analysis and data access. GSE18488 series matrix lines 37–38, 44–48 and 75. Matrix SHA-256 148b412e3aa2cbca646ee92f8522b870f662eeea6fa5d616233434695073cffb | supports | I compared the two nicotinamide samples with the nearby ML8 wild types and the two npt1 deletions with the ML1 wild types. The article mentions ML1 as reference. Both wild-type pairs give the same direction for THI4, THI71 and the shared pyrimidine signal. These are descriptive comparisons of deposited GCRMA values. |
| hst-thi71-rna | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; Results on array validation, Figure 2A and legend. Quantitative RT-PCR methods. | supports | The authors normalized the RNA signals to ACT1 and set wild type to one. The two RNA samples for each condition also supplied the arrays. Agreement across the methods does not add independent cultures. |
| hst-thi71-nam4 | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; Figure 2A, THI4. Figure 3B–C and Results on medium dependence. | supports | The THI4 signal was about 3.7 times wild type with added nicotinamide in rich medium in Figure 2A. In the separate medium comparison, THI4 increased in rich medium and showed little change in synthetic complete medium. Figure 3C plots the wild-type value below one. |
| hst-thi71-nr4 | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; Figure 3D–E and Results on the npt1 deletion and nicotinamide riboside. | supports | In cells lacking Npt1, added nicotinamide riboside raised the relative NAD signal from roughly 0.3 to 0.7 and lowered the THI4 signal from roughly 3.1 to 1.5. These are estimates from separate panels. Nicotinamide riboside differs from the nicotinamide treatment. |
| hst-thi71-nam71 | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; Figure 2A, THI71 group. Discussion of Nrt1 and the two substrates. | supports | Nicotinamide increased the signal labeled THI71 to about 3.5 times wild type in rich medium. The npt1 deletion gave about 2.4 times wild type. The authors identify THI71 as NRT1. These bars report RNA abundance. |
| hst-thi71-nam13 | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; Figures 2A and 3A–C, THI13. Figure 4B and F and quantitative RT-PCR methods. | supports | The signal labeled THI13 rose with nicotinamide in rich medium and changed little in synthetic complete medium. Both HST1 and SIR2 deletion increased the reported signal in rich medium. The article assigns the primers to Table S2. Their specificity for THI13 remains unverified. |
| hst-thi71-array13 | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; GSE18488 matrix row 673, probe set 1769913_s_at. GPL2529 annotation line 627 lists YDL244W and Gene 851353. | supports | The array annotation names THI13. Mean processed signals were 5.539 for ML8 wild type and 8.555 with nicotinamide. The ML1 wild type and npt1 deletion means were 5.415 and 7.579. The shared probes prevent assignment of these increases to a single family member. |
| hst-thi71-array4 | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; GSE18488 matrix line 829, 1770071_at. GPL2529 annotation line 783 identifies YGR144W, Gene 853047. | supports | The THI4 mean rose from 6.842 in the ML8 wild type to 8.669 with added nicotinamide. The means for ML1 wild type and npt1 deletion were 6.715 and 8.256. Both samples in each comparison exceed both corresponding control values on the deposited scale. |
| hst-thi71-array71 | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; GSE18488 matrix line 10291, 1779747_at. GPL2529 annotation line 10245 identifies YOR071C, Gene 854237. | supports | The NRT1 mean rose from 8.096 in the ML8 wild type to 10.141 with nicotinamide. The means for ML1 wild type and npt1 deletion were 7.979 and 10.019. Each mean uses two array values. The values are on the deposited scale. |
| hst-thi71-shared | DOI:10.18129/B9.bioc.yeast2probe https://doi.org/10.18129/B9.bioc.yeast2probe; yeast2probe rows 5512–5522, 1769913_s_at. Compare RefSeq NM_001179909.1, NM_001180304.1, NM_001181814.3 and NM_001183170.1. | supports | Each of the eleven 25-base probes matches all four S288C transcripts exactly at corresponding positions in THI5, THI13, THI11 and THI12. An array signal from this set cannot establish THI13 specificity. This check does not test the separate PCR primers. |
| hst-thi71-specific | DOI:10.18129/B9.bioc.yeast2probe https://doi.org/10.18129/B9.bioc.yeast2probe; yeast2probe rows 8415–8425 and 113616–113626. Compare NM_001181273.1, NM_001183490.1, NM_001182124.1, NM_001183611.3 and the four THI5 family transcripts. | supports | All eleven THI4 probes match THI4 and all eleven NRT1 probes match NRT1. Each set has only its intended exact matches among the eight reference transcripts tested, including the related transporters THI7 and THI72. This comparison does not exclude partial hybridization. |
| hst-thi71-loss | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; Figure 4C, THI71. Figure 4A–B and Results on individual sirtuin and SUM1 deletions. | supports | Without Hst1, ACT1-normalized THI71 RNA rose to roughly 3.6 times wild type in rich medium. The sum1 deletion gave about six times wild type. The stronger effect of losing Sum1 leaves room for another mechanism at the same promoter. |
| hst-thi71-tag | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; Yeast strains and plasmids. Figure 5A and D–G, Myc constructs and upstream regions. | supports | The chromosomal Hst1 carried 13 Myc epitopes at its C terminus for the association assay. The authors measured RNA abundance and histone acetylation in separate deletion comparisons. |
| hst-thi71-occupancy | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; Figure 5A, D, E and G, THI71 positions A through D, ATS1 control and sum1 deletion. | supports | Tagged Hst1 and Sum1 were enriched upstream of THI71, particularly at position A. At A, the Hst1 signal fell from about 2.2 to about 0.2 in the sum1 deletion. The association depends on Sum1 in this assay. It does not establish direct DNA binding by Hst1. |
| hst-thi71-histone | PMID:20439498 https://doi.org/10.1128/mcb.01590-09; Figure 6A–B, promoter position A and Results on histone acetylation. | supports | Deleting HST1 raised both the acetylated H3 and acetylated H4 signals at THI71. At THI4 only the H4 signal rose appreciably. The authors detected no significant change of either signal at THI71 after deleting SIR2. |
| hst-thi71-substrate | PMID:18258590 https://doi.org/10.1074/jbc.c800021200; Indexed abstract, YOR071C deletion and complementation, sentences on uptake and utilization. | supports | Loss of YOR071C abolished nicotinamide riboside uptake while preserving import of nicotinic acid and nicotinamide. Reintroduction restored nicotinamide riboside uptake. An RNA response to nicotinamide therefore cannot establish uptake of that compound by Nrt1. |
| hst-thi71-gse18488 | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE18nnn/GSE18488/matrix/GSE18488_series_matrix.txt.gz; GSE18488 series matrix, lines 37–38, 44–48, 75, 673, 829 and 10291 | context_only | The 14 samples include two pairs of untreated wild types. I compared both pairs with the two samples given nicotinamide. THI4, NRT1 and the shared signal increased against either reference. The means in the record use ML8 for nicotinamide and ML1 for the deletion. |
| hst-thi71-f2 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e94f/2897578/b3c777c4fd40/zmb9991086680002.jpg; PMID:20439498, Figure 2A and legend | context_only | The THI4 and THI71 signals with added nicotinamide are about 3.7 and 3.5 times wild type. The bar labeled THI13 exceeds seven times wild type. These are visual estimates. The RNA also supplied the arrays. |
| hst-thi71-f3 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e94f/2897578/3c127f8fa719/zmb9991086680003.jpg; PMID:20439498, Figure 3A–E | context_only | The THI4 and reported THI13 signals changed little in synthetic complete medium with added nicotinamide. In rich medium the treated bars rose, and panel C places the control bars below one. Panels D and E show a partial response to nicotinamide riboside in the npt1 deletion. |
| hst-thi71-nm-001183490-1 | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=NM_001183490.1&amp;rettype=gb&amp;retmode=text; RefSeq NM_001183490.1, YOR071C, NRT1, deposited mRNA sequence | context_only | The eleven 1779747_at probes each have an exact match within this reference transcript. The chromatin study calls the same locus THI71. |
| hst-thi71-nm-001182124-1 | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=NM_001182124.1&amp;rettype=gb&amp;retmode=text; RefSeq NM_001182124.1, YLR237W, THI7, deposited mRNA sequence | context_only | None of the eleven NRT1 probes had an exact match in the checked THI7 sequence. |
| hst-thi71-nm-001183611-3 | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=NM_001183611.3&amp;rettype=gb&amp;retmode=text; RefSeq NM_001183611.3, YOR192C, THI72, deposited mRNA sequence | context_only | None of the eleven NRT1 probes had an exact match in the checked THI72 sequence. |
| hst-thi71-nm-001181273-1 | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=NM_001181273.1&amp;rettype=gb&amp;retmode=text; RefSeq NM_001181273.1, YGR144W, THI4, deposited mRNA sequence | context_only | The eleven probes in 1770071_at each match this THI4 reference sequence. |
| hst-thi71-gpl2529 | https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL2nnn/GPL2529/annot/GPL2529.annot.gz; GEO GPL2529 annotation table, lines 627, 783 and 10245 | context_only | The gene symbols, yeast loci and Gene IDs agree with THI13, THI4 and NRT1, respectively. The THI13 annotation alone would obscure the shared sequence of the probe set. |
| thi6-structure-assays | PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/; Enzyme assays, Figure 4A–C, Results on CgTHI6 activity and Discussion on substrate channeling. | context_only | The C. glabrata kinase assay supplied free hydroxyethylthiazole and ATP. Results identify thiazole phosphate, and adding HMP diphosphate yielded TMP. The channeling discussion calls the kinase product carboxylated. The assay started with a thiazole lacking that carboxyl group. The separate test with intact ADT showed no detectable turnover. |
| thi6-structure-soak | PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/; Preparation of ligand complexes, Figure 3B, Results on the synthase site and Discussion on decarboxylation. | context_only | The investigators supplied carboxylated thiazole phosphate and a fluorinated pyrimidine analog to C. glabrata Thi6 crystals. They describe density for the carboxylated phosphate in the synthase site and propose a role for Lys146. They leave the mechanism of carbon loss open. |
| thi6-structure-bound | DOI:10.2210/pdb3nm1/pdb https://www.rcsb.org/structure/3NM1; PDBx/mmCIF, chem_comp, chem_comp_bond and atom_site, chains A–F, residues 541–543. | context_only | Each of six C. glabrata chains has separate models for carboxylated thiazole phosphate (3NM), the pyrimidine analog (IFP) and pyrophosphate (POP). O1 and O2 attach to C4 in the ligand atom numbering. The thiazole retains its carboxyl group. The structure does not show its release. |
| thi6-structure-lys | DOI:10.2210/pdb3nm1/pdb https://www.rcsb.org/structure/3NM1; PDBx/mmCIF, atom_site, Lys146 and Lys151 NZ to the nearer 3NM O1 or O2 in the same chain, A–F. | context_only | In all six copies the Lys151 terminal nitrogen lies closer to a carboxyl oxygen than the Lys146 nitrogen. The ranges are 2.8–3.5 Å and 3.8–5.5 Å, respectively. These distances in a 3.21 Å model cannot assign which residue contributes to catalysis. |
| thi6-structure-sclys | UniProtKB:P41835 https://rest.uniprot.org/uniprotkb/P41835.json; P41835, sequence and features 1–2. Global alignment with the 3NM1 polymer, BLOSUM62 with gap opening 10 and extension 0.5. | context_only | Saccharomyces Thi6 has lysine at both positions corresponding to C. glabrata Lys146 and Lys151. Both lie in the annotated TMP synthase region, residues 1–238. This comparison supports a similar binding site without establishing which form of thiazole phosphate the yeast enzyme uses in vivo. |
| thi6-structure-proposed | PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/; Figure 3C, Results on the ThiM site, Table 5 and Discussion on phosphate transfer. | context_only | The authors propose Cys467 as the base for phosphorylation of free hydroxyethylthiazole. They describe two magnesium ions and place C. glabrata Asp340 and Glu372 near the second ion. These assignments require comparison with the deposited structures. |
| thi6-structure-thiol | DOI:10.2210/pdb3nl5/pdb https://www.rcsb.org/structure/3NL5; PDBx/mmCIF, entity_poly, pdbx_poly_seq_scheme, chem_comp_bond and atom_site. TZE B542, B543 and C542. | context_only | All three chains have Cys466 and Ser467 in both the polymer sequence and the coordinates. The nearest Cys466 sulfur to each modeled alcohol oxygen lies 3.6–3.9 Å away. The structure has 3.3 Å resolution. The distances do not demonstrate proton transfer. |
| thi6-structure-base | UniProtKB:P41835 https://rest.uniprot.org/uniprotkb/P41835.json; P41835, sequence residues 465–466 and features[3]. Compare the polymer sequences of 3NL5 and 3NL6. | context_only | The Cys466 and Ser467 pair in C. glabrata aligns with Cys465 and Ser466 in Saccharomyces. The annotation of Cys465 as a proton acceptor has evidence code ECO:0000250, indicating a transfer by similarity. |
| thi6-structure-metal5 | DOI:10.2210/pdb3nl5/pdb https://www.rcsb.org/structure/3NL5; PDBx/mmCIF, atom_site, MG 541 and Glu372 OE1 and OE2 in chains A–C. Compare ACP 799, 899 and 999. | context_only | The three C. glabrata chains each have one modeled magnesium ion and one ATP analog. The minimum distances from Glu372 side-chain oxygens to magnesium are 4.0, 4.3 and 4.0 Å for A, B and C. The model does not show a second metal at this site. |
| thi6-structure-metal6 | DOI:10.2210/pdb3nl6/pdb https://www.rcsb.org/structure/3NL6; PDBx/mmCIF, atom_site, chains A–C, MG 541 and Glu372 OE1 and OE2. | context_only | The second C. glabrata complex also contains one modeled magnesium per chain. The closest Glu372 side-chain oxygen lies 3.9, 4.6 and 4.2 Å from that ion in chains A, B and C. The metal count in a crystal model does not determine the stoichiometry during turnover. |
| thi6-structure-glutamate | UniProtKB:P41835 https://rest.uniprot.org/uniprotkb/P41835.json; P41835, sequence, features[17] and alignment with the 3NL5 and 3NL6 polymers. | context_only | The reference has Glu370 in the kinase region. The THI6-3 annotation specifies lysine in its place. The same positions align with C. glabrata Glu372 under three scoring matrices. Both proteins have 540 residues, but their residue numbering differs locally. |
| thi6-structure-atr | PMID:7982968 https://pubmed.ncbi.nlm.nih.gov/7982968/; Nosaka et al., p. 30514, Figure 4a and its legend, ATR7 and X2180-1A. | supports | ATR7 carries the Glu370 to Lys substitution. Its extract retained TMP synthase activity at 13.8 compared with 18.4 nmol per mg in 30 minutes for wild type. Hydroxyethylthiazole kinase activity was undetectable in ATR7. The comparison separates the two activities without measuring metal binding. |
| thi6-structure-sites | DOI:10.2210/pdb3nl6/pdb https://www.rcsb.org/structure/3NL6; PDBx/mmCIF, atom_site, shortest distance between modeled TPS and ACP atoms within each of chains A, B and C. | context_only | The closest modeled atoms of TMP and the ATP analog lie about 37, 37 and 36 Å apart in the three chains. The ligands occupy separate sites. This comparison does not measure passage of thiazole phosphate between them. |
| thi6-structure-channel | PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/; Discussion of substrate channeling and Figure 4A–B. | context_only | The authors report no apparent channel between the two C. glabrata sites. More free thiazole was consumed with the pyrimidine substrate present. Consumption of the kinase product by the synthase could account for this result. The assay does not distinguish diffusion from direct transfer. |
| thi6-structure-check-3nm1 | wwPDB validation https://files.rcsb.org/pub/pdb/validation_reports/nm/3nm1/3nm1_validation.xml.gz; 3NM1, ModelledSubgroup elements for 3NM 541 in chains A–F. | context_only | Real-space correlation coefficients for the six carboxylated thiazole phosphates range from 0.935 to 0.976. The model supports a bound ligand. The six copies belong to the same crystal structure. |
| thi6-structure-check-3nl5 | wwPDB validation https://files.rcsb.org/pub/pdb/validation_reports/nl/3nl5/3nl5_validation.xml.gz; 3NL5, ModelledSubgroup elements for TZE B542, B543 and C542 and MG 541 in A–C. | context_only | The three modeled alcohols have real-space correlation coefficients of 0.756, 0.730 and 0.784. The magnesium in chain B has a value of 0.610. These fits limit precise interpretation of the local geometry. |
| thi6-structure-check-3nl6 | wwPDB validation https://files.rcsb.org/pub/pdb/validation_reports/nl/3nl6/3nl6_validation.xml.gz; 3NL6, ModelledSubgroup elements for TPS, ACP and MG in A–C. | context_only | Real-space correlations for TMP range from 0.912 to 0.938. Those for the ATP analog range from 0.752 to 0.850. Each chain has one magnesium entry. The two ligands occupy separate sites. |
| cto1-assay-screen | DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf; Supplementary Table 2, p. 6, columns 1 and 3. | supports | The panel of 93 phosphorylated compounds lists thiamine monophosphate and thiamine pyrophosphate separately. It also lists the nucleotide dTMP as a distinct substrate. |
| cto1-assay-profile | PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/; PMC4513125, Figure 2A, panel I (YCR015C), Figure 2B, Thiamine-P row, and caption. | supports | The YCR015C profile shows one substrate, thiamine monophosphate. At 1 mM substrate the bar reaches about 8 µmol per minute per mg of purified protein. The figure gives no Cto1 rate for thiamine diphosphate. |
| cto1-assay-turnover | PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/; PMC4513125, Table 2 (HTML T2), kinetic parameters, caption, units and YCR015C row. | supports | At 5 mM Mg²⁺ the fitted values for thiamine monophosphate were Km 0.019 ± 0.002 mM and kcat 20.4 ± 0.4 s⁻¹. The substrate concentration varied in this experiment. |
| cto1-assay-kinetics | DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf; Supplementary Table 5, p. 9, row 9 and column headings. Compare Table 6, pp. 12–13, row 9. | supports | The substrate series gives a turnover number of 20.4 per second for YCR015C with thiamine monophosphate. The separate Mg²⁺ and Mn²⁺ series held the substrate constant and varied the metal concentration. |
| cto1-assay-phosphate | PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/; PMC4513125, Experimental Procedures, section 6, phosphatase screens and phosphate detection. Figure 2A, panel I. | supports | The authors used colorimetric phosphate detection to measure hydrolysis of phosphorylated metabolites. The YCR015C result measures phosphate release from thiamine monophosphate. The assay does not resolve the protonation state of the released phosphate. |
| cto1-assay-extracts | PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/; PMC4513125, Experimental Procedures, section 7, YCR015C deletion and HPLC analysis. | supports | The authors verified the deletion by PCR and compared the mutant with BY4741 in medium lacking thiamine. They analyzed whole-cell extracts by thiochrome HPLC with separate standards for thiamine, TMP and TPP. |
| cto1-assay-bars | DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf; Supplementary Figure 2, p. 4, paired bars and vertical axis. Caption on p. 2. Estimates from the plotted means. | supports | Approximate means in pmol per ml of culture at OD600 1, with BY4741 first and the deletion strain second, were 48 and 30 for free thiamine, 13 and 15 for TMP, and 340 and 280 for TPP. The error bars show SEM for three independent cultures. |
| cto1-assay-image | PMID:26071590 Figure 2 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7558/4513125/b2f83e469ae5/zbc0351522270002.jpg; Figure 2A, YCR015C panel I and vertical scale. Figure 2B, Thiamine-P row. | supports | I inspected the substrate labels and read the Cto1 bar against the scale from zero to nine. Thiamine monophosphate is the only substrate plotted for this enzyme. The two panels display the same screen. |
| thi13-product-conflict | gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz; #/individuals/33/type/0 and #/individuals/33/annotations/7, #/facts/76 and #/individuals/8/type/0. | supports | The name of GO:0106344 specifies a pyrimidine phosphate synthase. The equation on the same activity ends in pyrimidinemethanol, and its output individual has type CHEBI:16892, free HMP. The two descriptions differ by a phosphate group. |
| thi13-product-protein | UniProtKB:Q07748 https://rest.uniprot.org/uniprotkb/Q07748.json; Entry Q07748, genes[0], comments[0].texts[0] and comments[1].reaction, including evidences and reactionCrossReferences. | supports | The THI13 entry for YDL244W names HMP phosphate as the product and cites CHEBI:58354. Both the function and the reaction rely on similarity to Thi5 (P43534, ECO:0000250). This annotation does not establish the complete reaction experimentally. |
| thi13-product-first20 | gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz; #/facts/76, /77, /80, /74 and /63. Compare individuals 8, 30 and 33 and the controller of individual 30. | supports | The model links pyrimidine formation to the first Thi20 kinase activity. Its output and the kinase input point to the same free HMP individual. The first kinase activity makes the monophosphate. |
| thi13-product-first21 | gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz; #/facts/76, /25, /9, /3 and /51. Compare individuals 8, 26, 33 and 103. | supports | The model routes free HMP from pyrimidine synthesis into the Thi21 activity typed GO:0008902. Its HMP input and HMP phosphate output have distinct identifiers. The source supplies the roles without an equation label on this kinase instance. |
| thi13-product-second20 | gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz; #/individuals/31/annotations/1, #/facts/49, /22, /2, /67 and /8. Compare individual 26. | supports | The second Thi20 reaction takes HMP phosphate and ATP. It produces HMP diphosphate and ADP. The substrate is the monophosphate, so a source of that compound could enter directly at this step. |
| thi13-product-second21 | gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz; #/facts/79, /40, /6, /39 and /34. Compare individuals 26, 31 and 119 and their activity types. | supports | The second Thi21 instance lacks an equation label. Its GO:0008972 type and all four material roles agree with the Thi20 reaction. HMP phosphate and ATP enter and HMP diphosphate and ADP leave. |
| thi13-product-salvage | PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/; Kawasaki et al., pp. 160–161, Figure 5, Table 2 and Discussion, paragraph comparing growth of the thi20 deletion with HMP conversion. | supports | The authors propose that free HMP enters through salvage because loss of THI20 depressed TMP production from HMP in extracts without a corresponding growth defect. They also consider that the remaining kinase activity could suffice for growth. |
| thi13-product-readout | PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/; Kawasaki et al., pp. 158–160, TMP assay method, Results and Figure 4. Compare HMP with HMP phosphate. | supports | The assays paired partially purified tagged Thi20 or Thi21 with tagged Thi6, free thiazole and ATP. Both pyrimidine substrates supported TMP formation. The authors quantified TMP after hydrolysis to thiamine. They did not measure ATP use by each kinase. |
| thi13-product-extra | RHEA:23096 https://www.rhea-db.org/rhea/23096; Rhea 142, 23097, unit coefficients on 23096_L and 23096_R. | supports | Conversion of free HMP to HMP phosphate consumes one ATP and releases one ADP and one hydron. Starting the pyrimidine branch at HMP phosphate would remove this ATP requirement. |
| thi13-product-shared | RHEA:19893 https://www.rhea-db.org/rhea/19893; Rhea 142, 19894, unit coefficients on 19893_L and 19893_R. | supports | Conversion of one HMP phosphate to HMP diphosphate consumes one ATP and produces one ADP. This cost remains when the starting pyrimidine is already phosphorylated once. |
| thi13-product-thiazole | RHEA:24212 https://www.rhea-db.org/rhea/24212; Rhea 142, 24213, unit coefficients on 24212_L and 24212_R. | supports | Phosphorylating one free hydroxyethylthiazole consumes one ATP and yields one ADP and a hydron. This is a separate ATP requirement from either pyrimidine phosphorylation. |
| thi13-product-coupling | RHEA:22328 https://www.rhea-db.org/rhea/22328; Rhea 142, 22329, substrates 22328_L and products 22328_R, contains1. | supports | One HMP diphosphate combines with one uncarboxylated thiazole phosphate and a hydron to make one TMP and one diphosphate. The ring coupling itself has no ATP term. |
| vitamer-pools-sampling | PMID:37930115 https://doi.org/10.1002/yea.3906; End of Introduction, sections 2.1 and 2.4, and Figure 2 caption. | supports | Rocchi and colleagues compared 48 thiamine-prototrophic S. cerevisiae strains after 72 hours in a medium without added thiamine. They separated cells from the medium and extracted the pellets by bead beating in hydrochloric acid. The samples represent whole cells. |
| vitamer-pools-limits | PMID:37930115 https://doi.org/10.1002/yea.3906; Sections 2.5 and 2.8, chromatographic detection and glossary. | supports | The authors call the monophosphate TP. Their detection limits were 4.1 nmol/L for TP, 2.3 nmol/L for free thiamine and 3.3 nmol/L for TPP. These are analytical limits. They do not give cytosolic concentrations. |
| vitamer-pools-counts | PMID:37930115 https://doi.org/10.1002/yea.3906; Section 3.3, first paragraph, and Figure 2a,b. | supports | All 48 strains had detectable intracellular diphosphate. It was the only form detected in six. The authors detected free thiamine in 42 and did not detect monophosphate in 19. They reported no thiamine triphosphate in cells or supernatants. |
| vitamer-pools-partition | PMID:37930115 https://doi.org/10.1002/yea.3906; Section 3.3, intracellular detection counts. Calculation from the reported totals. | supports | The six strains with diphosphate alone account for all six without detectable free thiamine. Of the 19 without detectable monophosphate, the other 13 therefore had both free thiamine and diphosphate. The remaining 29 had all three forms. |
| vitamer-pools-inside | PMID:37930115 https://doi.org/10.1002/yea.3906; Figure 5a, labeled means, and section 3.3. | supports | The mean intracellular fractions were 83.5% diphosphate, 13.8% free thiamine and 2.7% monophosphate. In CBS 3012 the monophosphate fraction was about 18.9%. The strain comparison did not measure conversion between the three forms. |
| vitamer-pools-outside | PMID:37930115 https://doi.org/10.1002/yea.3906; Section 2.4, filtered medium. Figure 5b,c and section 3.3, extracellular fractions. | supports | In supernatants the mean shares were 66.1% diphosphate, 24.2% free thiamine and 9.7% monophosphate. These percentages describe the extracellular pool. The separate mean of 35.4% refers to the extracellular share of the combined pool. |
| vitamer-pools-damage | PMID:37930115 https://doi.org/10.1002/yea.3906; Section 3.2 and Figure 4. Compare the distributions in Figure 5. | supports | Across strains, the fraction of the vitamin outside cells correlated with the fraction of cells stained by propidium iodide (Spearman ρ = 0.85). Several strains showed substantial membrane damage with little extracellular vitamin. The association does not establish export or uptake. |
| vitamer-pools-sensitivity | PMID:37930115 https://doi.org/10.1002/yea.3906; Figure 2a,b, IMS0748 and CBS 3012, and section 3.3. | supports | The text reports intracellular monophosphate in IMS0748 at 0.3% of the vitamin pool. The thin component is difficult to distinguish in the stacked bars. The larger component in CBS 3012 is visible in both panels. The reported detection counts take precedence over counting visible segments. |
| vitamer-pools-whole | PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/; PMC4513125, Experimental Procedures, section on thiamine analysis (sec7). | supports | For BY4741 and its YCR015C deletion derivative the authors sonicated whole-cell pellets in perchloric acid and kept the sonicate on ice. They separated the thiochrome derivatives by HPLC. The procedure does not separate the cytosol from organelles. |
| vitamer-pools-test | PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/; PMC4513125, YCR015C results (sec21) and supplemental Figure 2. | supports | The authors found no significant increase in thiamine monophosphate in the deletion strain and raised the possibility that another phosphatase acts on this substrate. This result concerns the comparison with BY4741. It does not specify a turnover rate. |
| vitamer-pools-first | RHEA:22328 https://www.rhea-db.org/rhea/22328; Rhea RDF, directional reaction 22329, sides 22328_L and 22328_R, compound accessions and coefficients. | supports | Combining the activated pyrimidine and thiazole phosphate with one hydron yields one thiamine monophosphate and one diphosphate ion. This step adds a thiamine molecule to the pool of intact vitamers. |
| vitamer-pools-second | RHEA:47948 https://www.rhea-db.org/rhea/47948; Rhea RDF, 47949, substrates 47948_L and products 47948_R. | supports | Hydrolysis consumes one thiamine monophosphate and one water and releases free thiamine and hydrogenphosphate. The equation identifies neither the enzyme nor the side of the membrane. |
| vitamer-pools-third | RHEA:11576 https://www.rhea-db.org/rhea/11576; Rhea RDF, 11577, substrates 11576_L and products 11576_R. | supports | ATP and free thiamine yield thiamine diphosphate, AMP and a hydron. The nucleotide product is AMP. Counting ADP instead would give an incorrect phosphate balance. |
| vitamer-pools-fourth | RHEA:27999 https://www.rhea-db.org/rhea/27999; Rhea RDF, 27999, substrates 27998_L and products 27998_R. | supports | Hydrolysis of one thiamine diphosphate consumes one water and returns one thiamine monophosphate, one hydrogenphosphate and one hydron. It changes the distribution of the vitamers without changing their combined molar amount. |
| vitamer-pools-sum | RHEA:27999 https://www.rhea-db.org/rhea/27999; Sum of the signed coefficients in Rhea 27999, 47949 and 11577, using one shared pool for each vitamer. | supports | One turn of the three reactions would consume ATP and two waters and release AMP, two hydrogenphosphates and two hydrons. Each vitamer cancels. This is a conditional balance. It does not demonstrate cycling or identify a phosphatase. |

## Limits And Additional Notes

- The LoQAtE evidence is a protein-level localization call on the GFP fusion. Raw image fields for this exact strain were not inspected.
- The Cto1 construct donor allele, resting cellular metal occupancy and fractional contribution to in vivo pathway flux are unmeasured.
- The Cto1 deletion pool data concern one growth condition. Growth and transcript measurements on RWY11 establish the in vivo contribution and regulation of its single intact paralog. They leave the molecular turnover of purified Thi13 unmeasured.
- Neither the heterologous cleavage reaction nor the crystal ligand identifies an endogenous yeast ADT hydrolase or directly measures CO2 release. The second HPLC experiment measures thiochrome phosphate following coupling and oxidation.
- The THI80 cloning paper was available as page-labeled text from an author copy. Image-only details and ambiguous OCR were excluded. The structure paper is represented by the indexed abstract and the separate coordinate deposit. The 1991 extract and pool measurements were read in the original page scans. The assay interval in the text differs from the common normalization in Table 1. The comparison uses the reported ratio.
- The THI6 study separates the two activities in yeast. Its growth test supplied pyrimidine and thiazole. The yeast metal substitution panel addresses thiazole kinase only. The coupled reactions do not measure HMP-PP directly or demonstrate channeling.
- RNA signals, promoter fusions, chromatin association and extract activity use different yeast backgrounds. The low thiamine concentration and the molar TDP ratios in the 2005 paper have internal discrepancies. The Thi3 sensing model remains a prediction. The Pho3 inhibition result and one independent report on Thi20 are available here as indexed abstracts. The paired kinase measurements come from the full Kawasaki study. Only the indexed opening was inspected for the 1960 Camiener and Brown study. The 1967 baker’s yeast preparation lacks a strain designation and cannot localize TMP turnover.
- The thiazole metal substitutions measure activity in vitro. The balanced ionic equations do not locate catalysis, identify a coupling ion or show physical transfer between proteins. The two mixed Thi20 and Thi21 sequences remain predictions.
- The transporter comparison used GAL1-driven expression in NKC6. The Nrt1 and Thi72 rows did not measure membrane binding. The specific uptake rates do not give physiological shares or affinities. The separate studies of THI7 coding changes and thiamine retention were read as abstracts.
- THI7 promoter-driven GFP, genomic EYFP and the natural-promoter atlas are distinct. Two art2 backgrounds are listed. The plotted groups are not assigned to a specific deletion strain without an explicit label. The workbooks use 0 h baselines. The Nrt1 and Thi72 group sizes vary and do not match the figure caption. Internal signal includes multiple compartments.
- The atlas has a recurrent localization pattern in 2,371 of 2,429 rows below threshold in the control. Those rows alone do not justify assigning cytosolic catalysis. The vacuolar PHO3 reporter does not establish intact active enzyme in that compartment.
- Individual mutant RT-PCR results for YOR192C were not shown. The PDC2 reporter comparison has a possible PDC1 bypass. None of the new expression edges asserts direct DNA contact.
- For Onozuka et al. the review used the indexed publisher tables and selected text, including figure captions and numerical comparisons in the Results, plus the independent MED abstract record. The graphs and supplement were unavailable. The two-hour values measure coupled conversion to TMP. They do not establish separate initial velocities or affinities.
- The structural paper places the kinase first and thiaminase second. An introductory sentence reverses the hydrolysis assignment and names a formylamino compound. The fragment measurements and the chromatographic substrate identity in the cited study determine the scope here.
- Thiamine disappearance in BY4741-derived extracts and HET release by the recombinant fraction measure different endpoints. Residual activity and a smaller signal in the Thi21 preparation limit exclusive assignment. The S288C cross-reference identifies the protein. The YPH500 comparison tests growth.
- The HMP transfers describe the reconstituted route. They leave channeling, endogenous substrate availability and flux unmeasured. The presence of supplied HET prevents attribution of the thiazole entering TMP to Thi20. Water, ammonium and proton assignments use formal stoichiometry.
- The authors normalized the slot blot for each strain to its own unsupplemented control. The percentages cannot rank basal abundance across strains or distinguish a direct HMP response from feedback through a downstream metabolite.
- The Thi11-GFP observation is limited to three atlas assignments. The control is below threshold. A fresh count of the workbook confirms that 2,371 of 2,429 reporters below threshold in the control share the same five other calls. This pattern offers weak evidence for an endogenous location and cannot establish a shift under stress or a site of catalysis.
- The RWY16 growth assay tested plasmid-borne THI5 variants. The crystallographic construct carries substitutions and a tag. A loss of growth alone cannot distinguish an effect on catalysis from an effect on protein stability.
- For the candidate phosphatases in the strain survey, the review used the indexed abstract and publisher text from the Introduction and strain section. The indexed record supplies the checksum. The introductory attribution alone cannot establish an enzyme-specific flux.
- This is a self-review. CBORG services were unavailable. Public primary records and locally verified originals support the assessment.
- These are protein recoveries in fractions of W303 strain SSY122. The SGD and UniProtKB links identify reference proteins in S288C. The BY4741 deletion and earlier tagged protein assays have different strain or construct contexts.
- The workbook distinguishes the standard deviation from the standard error. The reported 100% recoveries do not exclude other pools. Small vesicles and soluble material released during disruption can contribute to the final supernatant.
- The shared Pho3 and Thi7 groups cannot support individual protein distributions. A search for Thi4 accession P32318 in the pool sheet and the steady-state protein group IDs yielded no estimate. This leaves the location of Thi4 undecided by these tables.
- The fractionation study provides no direct measurement of reaction location, substrate channeling or the contributions of imported and newly synthesized thiamine.
- The two sets of IFO 1234 spectra concern different experimental series. The aerobic pyridoxine and glycine comparisons in Tanaka et al. reuse earlier observations. A missing shift under anaerobic conditions provides no quantitative upper bound on synthesis.
- The growth comparison of S288C, BY4705 and the quadruple mutant tests whether the strains can grow without the supplement. These genotypes cannot be assigned to the IFO 1234 spectra.
- The Ishida study assumes entry of urocanic acid into the cells. It shows a spectrum for labeled histidine with urocanic acid. The paper does not show a parallel histidine-only spectrum. A mandatory intermediate cannot be established by the competition experiments.
- Five studies were available at abstract scope. They inform atom assignments and the historical urocanic acid proposal. Their full experimental conditions and data could not be checked. The two J-STAGE papers were read in full.
- ChEBI identifies the parent compounds for the labeled materials. The isotope positions and the distinction between L-histidine and a DL mixture are recorded on the evidence. The charge states do not come from the feeding experiments.
- The wild-type comparison in Figure 3C of PMID 22031445 begins with ADP-ribose. The resolved NAD cleavage traces in PMID 17309261 use C204A. These measurements leave open whether the intermediate dissociates during a native turnover.
- ADP-ribulose is a distinct intermediate. Evidence includes coelution and NMR of a reduction product. Peak A in PMID 17309261 is an unstable product of further conversion. That label denoted isolated ADT in PMID 16734458.
- The 2016 manuscript XML supplies text and captions. The 4Y4L coordinates and original supplementary traces were examined separately. The iron-bound imine structure is from M. igneus. Sulfide rescue of C205S cannot establish external sulfide use by wild-type yeast Thi4.
- Water and hydron assignments follow the selected ionization states and net reaction. Neither their individual transfers nor the full order of sulfur addition and cyclization was measured.
- For C. glabrata Thi6, the Figure 4 caption differs from the image on trace colors in panel C and wavelength in panel B. The qualitative negative result for ADT agrees with the main text. The figure cannot exclude low activity or a different result in S. cerevisiae.
- The 1968 incorporation percentages use the labeled substrate as the denominator. The 1979 relative specific activities use isolated thiamine as the denominator. The different experiments do not support a pooled estimate across strains.
- The carbon and nitrogen experiments locate positions separately. They do not establish that a particular glycine C–N bond survived every step. Label recovered from glycine C-1 in a whole fragment cannot be assigned to an individual carbon.
- The structural comparison uses distances from two modeled AHZ ligands in one deposition. Neither instance traces an isotope. The carboxylate position alone does not identify the enzyme or the time of carbon dioxide release.
- The 1987 multi-organism comparison is available here as an abstract. Only its explicit S. cerevisiae observation is used. The anaerobic evidence comes from the distinct IFO 1234 experiment.
- Historical observations from 2GJC retain their original provenance. The current structural interpretation uses 3FPZ. Both entries derive from the same diffraction data. The replacement identifies the yeast species but omits the strain. It uses a serine parent code for DHA while the sequence alignment identifies Cys205.
- The ring-to-carboxyl measurements from the earlier model concern 2GJC only. In the revised coordinates they are 1.520 and 1.524 Å. Coordinate precision does not represent experimental uncertainty. Distances in the product complex cannot establish the trajectory of sulfur donation or proton transfer.
- The tautomer study identifies a bound precursor through its conversion, spectra and controls. Its stereochemical assignment is modeled. The formula check in ChEBI 255 returned ADT and its conjugate acid, so the record describes the tautomer within the assembly stage without assigning it either product identifier.
- The AMP release assays used an added hydrolase with two different substrates. The nonenzymatic reaction of free compound 13 releases ADP and yields a vinyl side chain. The numbering and peak letters are local to each experiment.
- The Praekelt disruption and promoter comparisons are limited to the indexed abstract. Growth on supplied hydroxyethylthiazole does not establish its release during de novo synthesis. The reporter and native RNA measurements concern separate preparations.
- The Han reconstruction combines carbon loss and cleavage. The indexed abstract of its reference 59 concerns a plant enzyme. The two yeast sources concern the downstream phosphates and salvage reactions. None identifies the proposed native ADT hydrolase.
- The Goyer article was available as selected rendered text with interleaved columns. The Yjr142w measurements come from its own column and kinetic block. The largest fold preference in the paper spans multiple proteins and should not be assigned to the yeast enzyme.
- The organic product of hydrolysis of native ThDP follows the balanced Rhea equation. Chromatography of the damaged analogues and the uptake of label in the thiamine moiety do not establish that intermediate in cells.
- The challenged cells carried an overexpression plasmid. The resistance phenotype and the thiochrome measurements cannot determine turnover of normal ThDP under basal conditions.
- The GFP fusion places fluorescent material from Pho3 in the vacuole. The grouped proteomics result cannot assign a fraction to Pho3 alone. The separate evidence for periplasmic activity concerns hydrolysis of external substrates.
- The two proposed compartments for ThDP hydrolysis represent different enzyme pools. Neither transfer from Thi80 to Yjr142w nor subsequent delivery of TMP to Cto1 or Pho3 was traced.
- The Gal4 fusions test transcriptional activation in a reporter system. Promoter DNA recovered with V5-tagged Thi2 and Pdc2 cannot establish simultaneous occupancy by all three proteins.
- Pdc2 has intrinsic activation activity. The two-hybrid signal is an indirect measure of interaction. Different growth times complicate comparison of the 407–581 fusion with full length. The 407–736 one-hybrid construct failed to grow, so no activity can be assigned to it.
- The pull-downs changed thiamine diphosphate and magnesium together. Conformational release of an inhibitory region and the extent of ligand occupancy in vivo remain hypotheses.
- The 59A comparison replaced an entire allele with several sequence differences. The segregants also vary at THI7. Neither comparison attributes the response to an individual residue.
- The S288C reference comparison checks assay specificity. It cannot identify the products measured in 59A. The offset used for the plotted RNA scale also prevents an inference of absolute transcript absence. The separate Hst1 assay could not be checked against its supplementary primer table.
- The cell phenotypes concern YJF153, a YPS163 derivative with a functional THI3 allele. S288C supplies locus identities. Its thiamine response differs from that of YJF153.
- Growth was medium dependent. A weak double dropout phenotype and a liquid growth curve cannot establish absolute paralog requirements across yeast strains. The transcript measurement combines SNZ2 and SNZ3.
- The purified protein was assigned to Snz3 after tag removal. A complete match to the S288C sequence is unverified. SNZ2 supported growth in a separate yeast strain without a corresponding purified Snz2 assay in this study.
- The optical assay followed PLP with supplied ammonium and a D/L triose mixture. Rhea supplies stereochemistry and balancing species. The glutamine reaction in the two UniProt entries is a similarity assignment.
- HMP rescue does not trace PLP from a particular Snz enzyme to a particular Thi5 family member. A free PLP molecule and the covalent lysine adduct are chemically distinct.
- The comparison of the S. cerevisiae PHO3 and PHO5 products used a growth endpoint for thiamine diphosphate. It cannot resolve the intermediate or establish the route from newly synthesized intracellular TMP.
- The assay released iron with acid and included ascorbate. Its signal cannot establish the original oxidation state or a fixed number of iron ions per molecule of Thi5.
- C195A and C197A appear only in the growth comparison. The ferrozine signals for all four measured mutants fall below the lowest positive standard. Their exact iron contents cannot be read from that interval.
- All four cysteine sulfur atoms are modeled together in some chains. None of the three deposited structures places iron among them. Absence of a modeled atom cannot exclude iron in a different preparation.
- Thi5 carries Met37 and Thi13 carries Ile37. Their shared CCCFC sequence cannot substitute for a direct assay of Thi13. Neither iron recovery nor growth rescue measures the products of its reaction.
- The article describes a sequenced coding insert and verifies the protein N terminus. The S288C accession identifies the locus. The reconstituted preparation and YPH499 cells cannot be assumed to match the entire reference sequence.
- Release of ThDP from lipid vesicles does not establish orientation in yeast or specify how many protons move with the cofactor. The inhibition constants refer to the dATP assay.
- The postmitochondrial supernatant is a fraction. Its ThDP content does not quantify transport from Thi80. The cofactor deficit depended on carbon source and the supernatant response also depended on medium composition.
- The authors cite an unpublished yeast observation for matrix ThDP hydrolysis. Exchange assays with TMP do not establish a physiological counter-substrate or delivery of TMP to Cto1.
- The two capacities assigned to Thi6 retained different fractions of activity in NTR7. The assays cannot determine how much Thi6 protein was present or whether free thiamine, a phosphate ester or another signal mediated the response.
- Kowalska and colleagues reported the supplementation ratios without plotting the underlying values. Their comparison of the thi4Δ and thi6Δ controls conflicts with their stress results. The dissertation distinguishes the two deletions. I left the disputed control statement out of the graph.
- In the 2012 study, RNA and enzyme assays used different treatment durations. The 2015 study used different culture densities for RNA and cellular contents. I used only the S. cerevisiae panels and treated the plotted values as approximations. An undetectable signal gives no exact concentration.
- The phosphorylation assay began with free thiamine. It does not measure dephosphorylation, the source of the free substrate or the contributions of uptake and turnover to the cellular diphosphate pool.
- The Rhea equations specify molecular balances. They do not establish cellular flux, an enzyme assignment or the fate of the cofactor in a particular compartment.
- The negative ADT comparison is specific to the Candida glabrata preparation. The Saccharomyces assay supplied thiazole and measured a coupled product. Neither assay directly tracked the fate of native ADT in Saccharomyces.
- Strobbe et al. used a pooled extract divided into coded aliquots. The ten scores per spike describe those samples. The paper and its supplement are one study. Table S2 assigns each sample to a growth class and groups the three vitamins together.
- The Figure 4 caption mentions potential rescue by phosphorylated intermediates. The plotted labels, Results and Methods S6 identify free HMP and HET as the precursor spikes. The separate comparison in Figure S8a cannot establish HMP diphosphate uptake.
- The thi6 assay in Figure 4d places the diphosphate in a significance group shared with each of the other vitamins. The nonblinded repeat in Figure S4D distinguishes all three. The response is an estimate based on growth. Neither experiment measures intracellular vitamin concentrations.
- The NKC4 series and ATR7 used an omission plate with both free precursors. The BY4741 assay tested the spikes separately. An activity below detection in an extract does not prove zero activity in living cells.
- The drawn carboxylated phosphate has a protonated ring nitrogen and a different phosphate protonation state from the graph trianion. The structural match concerns connectivity. Neither chromatogram determines charge.
- The small fluorescence signal in the control without HMP diphosphate prevents treating the control as a measured zero. The product comparison cannot locate the release of CO₂.
- The alternative details describe a single paired hypothesis. The revised proton counts are formal consequences of the selected ionic states. The net identity does not establish an enzyme, a reaction rate or a compartment.
- The free carboxylated phosphate differs from intact ADT, its bound tautomer and the vinyl compound formed on degradation. The Candida glabrata test with ADT cannot determine how Saccharomyces Thi6 handles the free phosphate.
- Table 5 reports duplicate assays without dispersion estimates. The smaller HET contrasts in the other strains remain context for the HMP comparisons. There is no statistical test of the joint effect of the two precursors.
- Table 1 of the array study marks the THI5 and THI12 signals as saturated. Its experimental procedures and Results also differ on the lower thiamine concentration. The exact exposure and the sizes of these two responses remain uncertain.
- The array paper names a product family and probe count. I could not link this experiment to a specific design identifier. The sequence comparison uses four S288C references and a separate platform. It cannot measure hybridization in X2180-1A.
- The shared catalog retrieval attempts for the platform and the Hst1 supplement failed. I verified GPL7259 from NCBI and checked the retained publisher workbook. I could not inspect Hst1 Table S2 in this pass. CBORG was unavailable.
- The array probes match four transcripts. The primers listed in Table S2 were unavailable. The array comparison cannot identify the PCR products.
- I checked exact matches among eight S288C reference transcripts. This does not address every genomic feature, strain difference or partial interaction with a probe.
- The published array analysis mentions ML1 as the reference. I report both wild-type comparisons as descriptive checks. I did not refit the statistical model. Figure 2 and the arrays reuse the same RNA.
- The substrate comparison in the Nrt1 uptake study is limited to its abstract. Adding nicotinamide does not establish that nicotinamide released by Thi4 regulates the same genes in vivo.
- The crystal experiment supplied a carboxylated phosphate and a fluorinated pyrimidine analog. I found no direct evidence there for carbon loss by Saccharomyces Thi6.
- The article calls the kinase product carboxylated in the discussion of channeling. Its assay and Results describe free thiazole and thiazole phosphate. I used the stated inputs for that comparison.
- The deposits differ at residue 356. The 3NM1 polymer has leucine there and the other two have lysine. I retained each sequence separately. The aligned residues discussed here are unchanged.
- The distances are calculated from the deposited coordinates. I used the validation reports to check ligand fit and did not independently refine the structures. The metal entries do not rule out a second ion during catalysis.
- The proposed base in Saccharomyces has an annotation by similarity. The Glu370 to Lys change affects the kinase activity but does not directly test the role of Cys465.
- Figure 2 supplies no quantitative upper bound on Cto1 hydrolysis of TPP or damaged forms of TMP.
- The estimates for all three compounds are approximate readings from plotted means. The figure gives SEM for three independent cultures. I inferred no statistical difference for free thiamine or TPP.
- The HPLC analysis used whole-cell extracts. It cannot assign turnover to a cytosolic enzyme, establish compensation or resolve the origin of individual thiamine molecules.
- The kinase comparison began with supplied HMP or HMP phosphate. The retained Thi13 product remains an inference. Growth of the strain lacking Thi20 cannot exclude enough residual HMP phosphorylation to sustain growth.
- The ATP totals describe balanced reactions from specified substrates to thiamine monophosphate. They exclude the cost of making those substrates and downstream activation of thiamine. The experiments did not measure ATP flux or obligatory transfer between proteins.
- I used the reported detections in section 3.3. I could verify the large monophosphate segment in CBS 3012 but could not resolve the 0.3% share in IMS0748 as a separate band in Figure 2. The paper offers the underlying data on request. I did not obtain replicate values.
- The conditional balance assumes a shared intracellular pool for each of the three forms. A change in compartment, transport, binding or turnover can change the observed pools. The data cannot establish the proposed cycle or its rate.
- The earlier survey citation retains the digest of the indexed record. The new entries refer to the full publisher PDF. Both refer to the same 48 strains.
- The ontology table and Rhea update list gained an entry for RHEA:21137. That reaction is outside this record. All previous identifiers and source mappings still match.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270102T014305Z-yeast-thiamine-vitamer-pools-0101
kind: record
repository: CultureBotAI/PathwayMech
title: Can the three forms of thiamine identify the yeast phosphatase that supplies
  Thi80?
started_at: '2027-01-02T01:42:58.275620Z'
finished_at: '2027-01-02T01:43:05.478224Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I curated the yeast record and checked its complete graph and
    sources again after committing the changes. This is a self-review.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: After 72 hours without added thiamine, all 48 strains had detectable intracellular
  thiamine diphosphate. In 13 strains free thiamine was also detectable while the
  monophosphate was below detection. A separate deletion experiment found no significant
  rise in monophosphate after loss of Cto1. The pool measurements leave the rate and
  enzyme of intracellular hydrolysis unresolved.
source:
  git_revision: ed89438e754f58257f26ea9959200efd5882f2ae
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
  - path: data/pathways/thiamine-biosynthesis.yaml
    sha256: 82f53f855c9c3efe97dca822cb6a68a6c30421e2fda506b2e9b5dd380ba6ba6f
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
  - path: history/records/thiamine-biosynthesis/2027-01-02T012142Z-codex-3b6c2c.yaml
    sha256: bce0bfac693ae71d3a0903db04344d015bf7841dbf4534b7b08164a886355c44
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-thiamine-vitamer-pools-0101-application.json
    sha256: 602e370bf4c1c957381e66f0be6db3803adacb9189cfabd31f0343b95b3f98dd
    role: context
  - path: reviews/structured/20270101T212229Z-yeast-thi13-product-0101/review.yaml
    sha256: fc1113b7813eaa7ecd2532fec71ec4c7f05ffb68b67345ac7ecc5f0f4a8b8cf2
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
- target_id: gomodel:YeastPathways_PWY3O-17
  path: data/pathways/thiamine-biosynthesis.yaml
  label: thiamine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: I reviewed the complete S. cerevisiae thiamine record, all three detailed
    mechanisms, all seven protein mappings and all three open findings. I compared
    intact thiamine forms in whole cells and medium with the Cto1 deletion study and
    checked four balanced reactions.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-17
checks:
- check_id: render-pages
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Rendered all 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: sssom-export
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All source mappings agree with the earlier export.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: kgx-export
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-thiamine-vitamer-pools-0101/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-thiamine-vitamer-pools-0101/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The independently exported 21,132 edges and 6,877 nodes match the page
    downloads.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: lint
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Ruff checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: validate-strict
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The closed schema validated 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: check-identifiers
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: All identifier and label policies passed for 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: validate-history
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: History checks passed for all record events.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: check-pages
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 330 records agree with the generated pages.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: validate
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Project validation passed for all 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: test
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8527 passed, 3 skipped, 22 warnings.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: The curation commit passed whitespace checks.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/thiamine-biosynthesis.yaml
  locator: Complete native record and the mechanisms under RXN3O-401, RXNQT-4301 and
    THI-P-SYN-RXN.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  support: supports
  snapshot_sha256: 82f53f855c9c3efe97dca822cb6a68a6c30421e2fda506b2e9b5dd380ba6ba6f
  summary: The pathway contains 84 participants, 18 reactions, 268 edges, 42 predictions,
    155 references and seven protein mappings. Three detailed mechanisms retain 27
    edges and 171 evidence entries.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20270101T212229Z-yeast-thi13-product-0101/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  support: context_only
  snapshot_sha256: fc1113b7813eaa7ecd2532fec71ec4c7f05ffb68b67345ac7ecc5f0f4a8b8cf2
  summary: The preceding review distinguished free hydroxymethylpyrimidine from its
    phosphate and examined the kinase requirements of both routes. All three major
    findings remained open.
- evidence_id: projection
  kind: record_content
  reference: pages/records/gomodel_YeastPathways_PWY3O-17.html
  locator: Complete thiamine page and all three reaction diagrams, with the corresponding
    KGX node contexts and edge rows.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  support: supports
  summary: All 268 pathway links and 27 detailed links reach the expected entries.
    The other 20,864 exported pathway edges, all 6,877 nodes and all seven protein
    mappings are unchanged.
  snapshot_sha256: 1f3b29887ceb6a0a260a09fb9ec8f07f4586655f6652797812f05266db84edff
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-thiamine-vitamer-pools-0101-application.json
  locator: Thiamine record, predecessor, source readings and generated history.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  support: supports
  snapshot_sha256: 602e370bf4c1c957381e66f0be6db3803adacb9189cfabd31f0343b95b3f98dd
  summary: The edit adds the full strain survey and 24 evidence entries across eight
    edges. The record has 1,691 direct evidence entries and 184 on endpoint qualifiers.
    All endpoints, coefficients and prediction labels are unchanged.
- evidence_id: thi6-history
  kind: primary_source
  reference: PMID:7982968
  locator: Nosaka et al., p. 30510, Introduction, and p. 30511, Table I.
  snapshot_sha256: 8cc554b3df7ae8143b84f1ccada1ef0e87aad0df5def25ca1cb029fd90a92754
  support: supports
  summary: The enzyme locus once called thi4 was renamed THI6. The authors identify
    ATR4 as thi6-1. This strain does not assign the coupled activities to the modern
    THI4 gene.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi6-separation
  kind: primary_source
  reference: PMID:7982968
  locator: Nosaka et al., Table I and Figures 3 and 4, pp. 30511–30514, and Discussion
    on p. 30515.
  snapshot_sha256: 8cc554b3df7ae8143b84f1ccada1ef0e87aad0df5def25ca1cb029fd90a92754
  support: supports
  summary: Intact THI6 restored both enzyme activities in NKC4. ATR7 retained TMP
    synthase with undetectable thiazole kinase activity. It grew in the omission test
    with the free pyrimidine and thiazole. This constrains the need for salvage but
    does not identify the de novo source of thiazole phosphate.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi6-native
  kind: primary_source
  reference: PMID:8394314
  locator: Kawasaki, pp. 5155–5157, Table 3 and Figure 3, IFO 10483.
  snapshot_sha256: cdc3c0a45670585be66f40aca004bbe3e85f27331f65e2b1aa19559743429c69
  support: supports
  summary: The two activities copurified. Apparent native and subunit masses of 470
    and 60 kDa suggested an octamer. The author notes a different earlier estimate
    of 337 kDa.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi6-substrates
  kind: primary_source
  reference: PMID:8394314
  locator: Kawasaki, Figure 5 on p. 5157 and the substrate comparison on p. 5156.
  snapshot_sha256: cdc3c0a45670585be66f40aca004bbe3e85f27331f65e2b1aa19559743429c69
  support: supports
  summary: Purified yeast enzyme formed TMP with HMP-PP and thiazole phosphate. HMP-P
    failed to replace HMP-PP. The arm using free hydroxyethylthiazole and ATP produced
    35.7% as much TMP at two hours.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi6-metal
  kind: primary_source
  reference: PMID:8394314
  locator: Kawasaki, p. 5157, Table 4, metal substitutions in the thiazole kinase
    assay.
  snapshot_sha256: cdc3c0a45670585be66f40aca004bbe3e85f27331f65e2b1aa19559743429c69
  support: supports
  summary: Cobalt and manganese supported 103% and 42.7% of the kinase activity with
    magnesium. This panel does not test the metal specificity of the TMP coupling
    reaction.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi6-occupancy
  kind: database
  reference: UniProtKB:P41835
  locator: Reviewed S288C protein, /comments/6, cofactor and note.
  snapshot_sha256: 5dc678fa1c75c489a2d462f7e73ebad79b2281fe674a4303257f7c22a7a67d85
  support: supports
  summary: The magnesium identity and one ion per subunit annotation each carry ECO:0000250.
    Activity with magnesium does not establish occupancy.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi20-thi21-coupling
  kind: primary_source
  reference: PMID:15614489
  locator: Kawasaki et al., pp. 157–159, protein preparation and coupled assay, and
    p. 160, Figure 4, closed diamonds and circles.
  snapshot_sha256: a89aa701a1a1c48bc0a7668be9bdafeebed22d097ac83dc3a0f00eb25c142153
  support: supports
  summary: In separate pairs with Thi6, full-length Thi20 and Thi21 gave 43% and 11%
    conversion from HMP-P at two hours. TMP is the measured product. The result supports
    both kinase alternatives downstream of pyrimidine synthesis.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi80-extract
  kind: primary_source
  reference: PMID:1849514
  locator: Nishimura et al., pp. 2716–2717, crude extract assay, and p. 2718, Table
    1.
  snapshot_sha256: 1f8ba5dda3a8c68666158dd29fc213f1181f5316c30f2db324a089046a94071d
  support: supports
  summary: With thiamine and ATP in the assay, NTR7 retained about 24% of the parental
    pyrophosphokinase activity. This is a comparison between extracts from thi80-1
    and IFO 10482.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi80-pools
  kind: primary_source
  reference: PMID:1849514
  locator: Nishimura et al., p. 2718, Table 2, columns with supplemental thiamine.
  snapshot_sha256: 1f8ba5dda3a8c68666158dd29fc213f1181f5316c30f2db324a089046a94071d
  support: supports
  summary: Means in the parent and NTR7 were 65.5 and 239.6 µM free thiamine, 8.0
    and 5.4 µM TMP and 106.7 and 59.8 µM TPP. These are cellular pools. The source
    does not assign their change to a specific TMP phosphatase.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi80-fusion
  kind: primary_source
  reference: PMID:8394343
  locator: Nosaka et al. 1993, pp. 17441, 17443–17445, expression and assay text,
    Sequence 1 and Results on Figure 4B.
  snapshot_sha256: 047f54b3bb2dc3fa9fdbd8f8104ec36732a6f6749de5c1fb05d99c2ffa97de0a
  support: supports
  summary: Crude JM105 extracts expressing the extended THI80 product formed TPP with
    thiamine and ATP. The authors detected no activity in the uninduced control. The
    fusion contains three additional N-terminal residues.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi80-substrate
  kind: primary_source
  reference: PMID:8394343
  locator: Nosaka et al. 1993, p. 17444, Results following the Figure 4B comparison.
  snapshot_sha256: 047f54b3bb2dc3fa9fdbd8f8104ec36732a6f6749de5c1fb05d99c2ffa97de0a
  support: supports
  summary: The authors report that TMP failed to replace thiamine in the induced preparation.
    This result supports a free-thiamine intermediate. The text explicitly states
    that the control data are not shown.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi80-dimer
  kind: primary_source
  reference: PMID:11435118
  locator: Indexed abstract, Results and Conclusions, crystal structure of the yeast
    enzyme.
  snapshot_sha256: 4a52a5d880543c62e7bd3fb1d2e7223550682c31769c4f9e489b3621a08b2654
  support: supports
  summary: The authors describe a homodimer with two active sites at the interface.
    The ATP site is proposed.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi80-bound
  kind: primary_source
  reference: DOI:10.2210/pdb1ig0/pdb
  locator: 1IG0, _entity_poly, _struct_ref_seq, _pdbx_struct_assembly, _atom_site,
    _pdbx_unobs_or_zero_occ_residues and both _struct_site_gen lists.
  snapshot_sha256: 4dca54d59fd80ebf9d917fb33105cb27d2b429c2d5deb3f42242e39d5f331ed5
  support: supports
  summary: The dimer contains VIB A 702 and VIB B 701, two thiamine molecules. Each
    annotated site includes both protein chains. ATP is absent from the model. The
    deposition describes a different preparation from the activity fusion. The model
    lacks coordinates for Met1 and Ser2 in chain A.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: thi80-sequence
  kind: database
  reference: UniProtKB:P35202
  locator: S288C THI80, /sequence/value and cross-references to SGD:S000005669 and
    PDB 1IG0.
  snapshot_sha256: ffd98187b0eebf3b4e57c5430dd5057ea9e2350f48a747d128ec74fcb2895381
  support: supports
  summary: The reviewed P35202 sequence has 319 residues and matches the deposited
    1IG0 polymer. The entry maps both chains to positions 1–319 and links the yeast
    protein to SGD:S000005669.
  accessed_at: '2026-12-17T05:28:45.514506Z'
- evidence_id: cto1-tagged-location
  kind: database
  reference: PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/downloads
  locator: Proteome Summary workbook, Sheet1 header and row 2586, A/B and F/K/P/U/V/AA.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The YCR015C fluorescence strain has a cytosol assignment in control medium,
    three environmental stresses and the two further genetic conditions.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cto1-microscopy-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Original atlas publication, p. D726, GFP collection and quantitative fluorescence.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used C-terminal GFP fusions under natural promoters. Protein
    distribution can be interpreted independently of enzymatic activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cto1-metal-activation
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 supplemental material
  locator: 'Publisher supplement, Tables 5–6, pp. 9, 12–13: row 9 YCR015C, column
    headings and footnotes.'
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
  summary: Substrate kinetics and separate Mg²⁺ and Mn²⁺ titrations establish recombinant
    TMP hydrolysis under each assay condition. Native occupancy and binding stoichiometry
    remain unresolved.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cto1-deletion-data
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 supplemental material
  locator: Publisher supplement, figure legend p. 2 and Figure 2 p. 4.
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
  summary: Three independent BY4741 and ycr015c deletion cultures were assessed by
    HPLC. The authors report no significant rise in TMP; the plotted whole-cell concentrations
    do not assign physiological flux.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cto1-cellular-assay
  kind: primary_source
  reference: PMID:26071590
  locator: 'Methods: HPLC determination of thiamine and its phosphates; YCR015C Results
    and Fig. 2.'
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
  summary: The recombinant assays used an affinity-purified bacterial expression product.
    The separate identified yeast deletion comparison used defined medium without
    thiamine.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi4-bound-adt
  kind: primary_source
  reference: PMID:16734458
  locator: Original Figure 1a–d. Thi4-bound metabolites and purified peak A, NMR and
    negative-ion MS.
  snapshot_sha256: c7b5bdc0a6661691bd445a6e02e9b604925ed75ea2cc9e6f5c0280fafac9b40d
  support: supports
  summary: Recombinant yeast Thi4 released four peaks on denaturation. Purified peak
    A gave the adenylated thiazole spectral assignment, with ions at m/z 595 and 297.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adt-assay-cleavage
  kind: primary_source
  reference: PMID:16734458
  locator: Original Figure 2a–c. Compare the paired UV traces in 2b with the separate
    coupled fluorescence analysis in 2c.
  snapshot_sha256: 99fd5838554650dcbcb9cf132ce27279187993bbe013928dac2617cd7990dc1a
  support: supports
  summary: Added nucleotide pyrophosphatase consumed isolated ADT and produced peaks
    labeled AMP and compound 3, the carboxylated thiazole phosphate. The no-enzyme
    control retained ADT. ThiE, HMP-PP and oxidation yielded a thiochrome-phosphate
    readout with low background in the no-HMP-PP control.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adt-assay-preparations
  kind: primary_source
  reference: DOI:10.1021/ja061413o.s001
  locator: Supporting information pp. S1–S2, sections A–H. The purified compound A
    assay in section G refers to the enzyme and control in section C.
  snapshot_sha256: 81d2238e818bcf5479243f2ad2234e5804274b690b03a11cc22f135f78927f0b
  support: supports
  summary: Full-length yeast Thi4 was expressed in E. coli BL21(DE3). The cleavage
    reaction used a commercial snake-venom nucleotide pyrophosphatase. The authors
    describe a magnesium-only control and a separate reagent-only analysis.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi4-crystal-product
  kind: primary_source
  reference: PMID:16734458
  locator: Original Figure 3a–b, bound compound 2 and composite omit density.
  snapshot_sha256: b913efd26cdcff211567901de96627997ff974439759354d6e7312b3de29f2c5
  support: supports
  summary: The ligand is positioned beside Arg301. The density supports the carboxylated
    thiazole moiety of the intact Thi4-bound adenylated product.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi4-2gjc-assembly
  kind: primary_source
  reference: DOI:10.2210/pdb2gjc/pdb
  locator: 2GJC deposited mmCIF, gene-source strain, expression host, _struct_ref_seq,
    AHZ, AC1/AC2 binding sites and biological assembly 1.
  snapshot_sha256: e9ecd8716808c11d71c5a55345a1aa52b24146a6e66bfa1636efc55a47804078
  support: supports
  summary: 2GJC identifies S288C Thi4 and E. coli expression. The two deposited protein
    chains match P32318. Both have a site for AHZ, and the author-defined biological
    assembly is an octamer. These are structural observations on the crystal preparation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi13-only-aerobic-phenotype
  kind: primary_source
  reference: PMID:12777485
  locator: Table 1, p. 1448, BY4705 and RWY11–RWY16. Figure 7a–c, p. 1455, genotype
    key and aerobic growth on supplemented media.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  summary: RWY11 retains THI13 as its sole intact family member. With pyridoxine and
    no thiamin, RWY11 grew comparably to BY4705. The quadruple mutant RWY15 grew minimally.
    Adding hydroxymethylpyrimidine restored RWY15 growth.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi13-only-rna-response
  kind: primary_source
  reference: PMID:12777485
  locator: Table 5, p. 1456, RWY11 column. Slot-blot hybridization and PhosphorImager
    normalization in the adjacent text.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  summary: With only THI13 intact, the normalized hybridizing mRNA signal was 100
    without thiamin, 7 with thiamin, 8 with HMP and 40 with HET. Percentages use the
    unsupplemented signal for the same strain; they do not compare absolute transcript
    levels between strains.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi5-comparator-4h65
  kind: primary_source
  reference: DOI:10.2210/pdb4h65/pdb
  locator: PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn.
    Author residue and chain identifiers.
  snapshot_sha256: b6c5be5dc4cea9617a635ad4d5ce7939e1596eb5abd1c61673fe87e4089c99a5
  support: supports
  summary: The SeMet-labelled preparation has selenomethionine at residue 37 in chains
    A and B. Its polymer sequence contains K240S, E241G and Q317T relative to reviewed
    Thi5 and a C-terminal hexahistidine tag.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi5-comparator-4h67
  kind: primary_source
  reference: DOI:10.2210/pdb4h67/pdb
  locator: PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn.
    Author residue and chain identifiers.
  snapshot_sha256: 07d2794debb860b2292f4de35bcde56bb805771a21f8a4b46a0d7da09599bf60
  support: supports
  summary: All eight chains retain Met37 and the deposited polymer carries K240S,
    E241G and Q317T relative to Thi5, plus a C-terminal hexahistidine tag. PLP is
    modeled in author chain B.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi5-comparator-4h6d
  kind: primary_source
  reference: DOI:10.2210/pdb4h6d/pdb
  locator: PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn.
    Author residue and chain identifiers.
  snapshot_sha256: 96efe504823d067ef1e9b267ef5818baa68f1465cccdbd093b77f7c386f073f1
  support: supports
  summary: The PLP-soaked crystal has Met37 in all eight chains, E101K, D102S and
    Q317T relative to Thi5, and a C-terminal hexahistidine tag. The deposit links
    PLP to Lys62 in author chains A, B, E and H.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi13-gene
  kind: database
  reference: Entrez:851353
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon
    fields.
  snapshot_sha256: c87bd14a31fcaa59225e9bdef342ba5cddc3dfea6b4662204e67e930f96a9da3
  support: supports
  summary: The THI13 gene at YDL244W links to SGD S000002403. The reviewed Q07748
    sequence entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi4-gene
  kind: database
  reference: Entrez:853047
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon
    fields.
  snapshot_sha256: 2b42df4ee92e4b071e2055546fc06484bcbd2fb0b622acd2fee12b5f2abef83a
  support: supports
  summary: The THI4 gene at YGR144W links to SGD S000003376. The reviewed P32318 sequence
    entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi6-gene
  kind: database
  reference: Entrez:855887
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon
    fields.
  snapshot_sha256: 17870e993feca481b1351e6cd5695fa06b1b6e9a5c60a8895b583d42eadf3e73
  support: supports
  summary: The THI6 gene at YPL214C links to SGD S000006135. The reviewed P41835 sequence
    entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi20-gene
  kind: database
  reference: Entrez:854099
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon
    fields.
  snapshot_sha256: b4dd2c60dc5b2462488e7948cafe085a864f7c13ef20ed1b57f4c31765b6b751
  support: supports
  summary: The THI20 gene at YOL055C links to SGD S000005416. The reviewed Q08224
    sequence entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi80-gene
  kind: database
  reference: Entrez:854314
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon
    fields.
  snapshot_sha256: 96997b8efbf0c1e8870dec25f0e79985f5db73538548ceb6a327073a4e31006d
  support: supports
  summary: The THI80 gene at YOR143C links to SGD S000005669. The reviewed P35202
    sequence entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi21-gene
  kind: database
  reference: Entrez:855870
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon
    fields.
  snapshot_sha256: 7bd718f25a93a75b9494098801d8904137aab9d3475eb3d335c07e49b0bbab67
  support: supports
  summary: The THI21 gene at YPL258C links to SGD S000006179. The reviewed Q08975
    sequence entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pho3-gene
  kind: database
  reference: Entrez:852389
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and taxon
    fields.
  snapshot_sha256: 1ea6bef681710d3d1d752d2794a61dba67fef16843f27f61d81c076dc9104b27
  support: supports
  summary: The PHO3 gene at YBR092C links to SGD S000000296. The reviewed P24031 sequence
    entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: hst1-sequence
  kind: database
  reference: UniProtKB:P53685
  locator: UniProtKB 2026_04, entry 211, organism, gene, sequence and SGD and GeneID
    links.
  snapshot_sha256: 6313999fcae3b6460e97861fb4b60752f2f3ccfe1f66c34aad70bbcd02ab2bf2
  support: supports
  summary: HST1 at YOL068C identifies the 503-residue S288C reference protein, with
    SGD S000005429 and Entrez 854086. Tags, variants and experimental backgrounds
    are specified at the relevant edges.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi3-sequence
  kind: database
  reference: UniProtKB:Q07471
  locator: UniProtKB 2026_04, entry 190, organism, gene, sequence and SGD and GeneID
    links.
  snapshot_sha256: 2f6b0763cfdd3497862c82ba11049beaca2ebec9d4e4261389a27e2cdb07a3c2
  support: supports
  summary: THI3 at YDL080C identifies the 609-residue S288C reference protein, with
    SGD S000002238 and Entrez 851479. Tags, variants and experimental backgrounds
    are specified at the relevant edges.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi2-sequence
  kind: database
  reference: UniProtKB:P38141
  locator: UniProtKB 2026_04, entry 171, organism, gene, sequence and SGD and GeneID
    links.
  snapshot_sha256: 4795d42da3221bcbec107912f83c5bd864fa7a28bb54b662485dc316579528d9
  support: supports
  summary: THI2 at YBR240C identifies the 450-residue S288C reference protein, with
    SGD S000000444 and Entrez 852542. Tags, variants and experimental backgrounds
    are specified at the relevant edges.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc2-sequence
  kind: database
  reference: UniProtKB:P32896
  locator: UniProtKB 2026_04, entry 193, organism, gene, sequence and SGD and GeneID
    links.
  snapshot_sha256: 0cd4dcd4a72049fc020f64697999470f53577afa69d7037ea3fed9950f4e866e
  support: supports
  summary: PDC2 at YDR081C identifies the 925-residue S288C reference protein, with
    SGD S000002488 and Entrez 851654. Tags, variants and experimental backgrounds
    are specified at the relevant edges.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi-rna-array
  kind: primary_source
  reference: PMID:16194233
  locator: pp. 468–470 and 476–477, microarray analysis, Tables 1–2, footnotes and
    strain definitions.
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
  summary: The X2180-1A signals for THI13, THI4, PHO3, THI20, THI6, THI21 and THI80
    increased at low thiamine. THI4 saturated. The Results and general methods differ
    on the low concentration, 1 and 10 nM respectively.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi3-tdp-comparison
  kind: primary_source
  reference: PMID:16194233
  locator: pp. 472–477, Figs. 2–4 and 7, Tables 4 and 6, expression and purification
    methods.
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
  summary: His-tagged Thi3 variants gave altered regulatory responses in NKC18. The
    amounts of TDP in INVSc1 preparations disagree with the printed molar ratios at
    the reported mass. The pull-down varied TDP and magnesium together. These observations
    motivate the sensing prediction but leave occupancy and the isolated TDP effect
    open.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi-recruitment
  kind: primary_source
  reference: PMID:22404710
  locator: pp. 141–144, strain and plasmid definitions, ChIP, Fig. 1a–d and associated
    Results.
  snapshot_sha256: 84c0fe453f4ad0b4033337afbb4f67744fe840c68b982d2856a21f6a67969903
  support: supports
  summary: ChIP with V5-tagged Thi2 or Pdc2 detected THI4, PHO3 and THI20 upstream
    DNA. At THI4, the two proteins were tested with different amplicons. The Pdc2
    comparison across thiamine levels at THI4 gave P = 0.076. The PDC5 binding assay
    does not establish base contacts at these THI loci.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi-yfp-comparison
  kind: primary_source
  reference: PMID:37285346
  locator: Methods and pp. 9–10, Fig. 4A, S. cerevisiae THI4 and THI20 promoter fusions.
  snapshot_sha256: ff88e178d1b18fb26ff2db31423e4bcd63d21298967934bae2fe9d8e04aa0a06
  support: supports
  summary: Loss of Thi2, Thi3 or Pdc2 greatly reduced starvation induction at THI20.
    THI4 retained substantial activity in the thi2 mutant. An ADH1-driven PDC1 copy
    supported the PDC2 disruption. The authors did not measure PHO3 in this comparison.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi-yfp-inventory
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0286744.s001
  locator: S1 Table, Sheet1 A5:B10, A60:B60 and A68:B70.
  snapshot_sha256: 1c9ff5b155c1951b0c1dfaf304b68d1d546dff3b8b5d70fe1d06d8bd4e3b9a59
  support: supports
  summary: The inventory distinguishes DC235 and DC311 and identifies DB411 as the
    PDC1 bypass. DB266 and DB439 encode the THI4 and THI20 reporters. The list does
    not label individual bars or establish a PHO3 result for DB426.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: hst1-repression
  kind: primary_source
  reference: PMID:20439498
  locator: PMC2897578, strains, RT-PCR and ChIP methods and Results accompanying Figs.
    4–6.
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
  summary: The deletion measurements used the JB740 background. RNA values were normalized
    to ACT1. The chromosomal C-terminal 13Myc tag identifies the Hst1 preparation
    in the promoter assay. Paralog discrimination for the THI13 readout remains uncertain.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: hst1-rna
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e94f/2897578/69642958105b/zmb9991086680004.jpg
  locator: PMC2897578, Fig. 4A and B, wild type and single hst1 deletion bars.
  snapshot_sha256: 9c2f630331bd1db2ae02dea91e06e146ed43e3e953e91812ca8e45a0826037d1
  support: supports
  summary: The hst1 deletion increased the THI4 signal above five times wild type
    and the THI13 signal above twice wild type. The double mutants are separate comparisons.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: hst1-association
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e94f/2897578/0464b5216cb6/zmb9991086680005.jpg
  locator: PMC2897578, Fig. 5A, B and F, THI4 regions and ATS1 control.
  snapshot_sha256: b974011063ed906cb08fccf8419c677571f8fbc4e3fbfbb7602a1ed887c0add3
  support: supports
  summary: THI4 region A, at −800 to −747, is enriched in the Hst1 pull-down. The
    other promoter studied here was THI71. There is no THI13 recruitment measurement
    in this figure.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: hst1-histones
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e94f/2897578/f6a1635d0af3/zmb9991086680006.jpg
  locator: PMC2897578, Fig. 6A, H4 and H3 acetylation at THI4.
  snapshot_sha256: 2e1b5dd6eb27c2883ee15555c136cc8847196752fb582ffd0c830b81bba817b9
  support: supports
  summary: HST1 deletion increased the histone H4 acetylation signal upstream of THI4.
    The H3 comparison showed no corresponding increase.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi13-hmp-response
  kind: primary_source
  reference: PMID:12777485
  locator: Tables 1 and 5, RWY11 genotype and THI5-family probe.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  summary: In the strain retaining THI13 alone, the signals with HMP or thiamine were
    8 and 7 relative to 100 without supplementation. Genotype narrows the assignment
    of the family probe.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi6-growth-history
  kind: primary_source
  reference: PMID:1849514
  locator: PMC207844, pp. 2717–2718, extract assay, Tables 1 and 2.
  snapshot_sha256: 1f8ba5dda3a8c68666158dd29fc213f1181f5316c30f2db324a089046a94071d
  support: supports
  summary: Growth with thiamine reduced subsequent TMP synthesis activity from 37.2
    to 0.9 in the parent and from 35.7 to 14.1 in the thi80-1 strain in the tabulated
    units. The comparison does not measure acute inhibition of purified Thi6.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: thi20-both-steps
  kind: primary_source
  reference: PMID:15967475
  locator: Indexed abstract, HMP and ATP incubation and kinase assignments.
  snapshot_sha256: b48e6883a2d2aa8282e86ea15452aa652b6d564059468e70d956d904f6db3ae5
  support: supports
  summary: The authors assign both HMP and HMP phosphate kinase activities to yeast
    Thi20. The abstract does not resolve the preparation or the separate rates.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pho3-competition
  kind: primary_source
  reference: PMID:2407294
  locator: Indexed abstract, results (a) and (b), thiamine phosphate substrates at
    pH 5.
  snapshot_sha256: 395efa643bafe0d5ea9eab28f374ec6c7cd7b950f5415841b6a2b365229c9415
  support: supports
  summary: Free thiamine competitively inhibited TMP hydrolysis with a reported Ki
    of 2.2 µM. This observation concerns the periplasmic acid phosphatase and does
    not identify the physiological route for de novo TMP turnover.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: kinase-pairs
  kind: primary_source
  reference: PMID:15614489
  locator: Kawasaki et al., pp. 157–160, enzyme assay and Figs. 3–4.
  snapshot_sha256: a89aa701a1a1c48bc0a7668be9bdafeebed22d097ac83dc3a0f00eb25c142153
  support: supports
  summary: Myc/His-tagged Thi20 and Thi21 were tested separately with Thi6. The two-hour
    conversions from HMP and HMP-P were 26% and 43% for Thi20 and 1% and 11% for Thi21.
    Hydrolysis of TMP preceded fluorescence measurement. The assay did not measure
    physical transfer between paralogs.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: kinase-rescue
  kind: primary_source
  reference: PMID:15614489
  locator: Kawasaki et al., pp. 157 and 160–161, Table 2 and Figs. 5–6.
  snapshot_sha256: a89aa701a1a1c48bc0a7668be9bdafeebed22d097ac83dc3a0f00eb25c142153
  support: supports
  summary: The double deletion lost detectable activity from HMP. C-terminal V5 constructs
    of THI20 and THI21 restored 192.5 and 15.8 pmol/min/mg in separate yeast extract
    assays. Both single mutants grew without added thiamine.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: tmp-separation
  kind: primary_source
  reference: PMID:4289400
  locator: Lewin, pp. 39–42, assay methods and Table III, rows 3–4.
  snapshot_sha256: 7c897d42d2ec5121c1b6de626bb3d735accd4becbcedd7a5db61e0ec000b9519
  support: supports
  summary: Chromatography separated free thiamine and TMP in a baker’s yeast fraction.
    From HMP-PP and thiazole phosphate the preparation gave 12.4 and 3.8 nmol, respectively.
    With pyridoxal the products shifted to 3.3 and 11.5 nmol.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: tmp-hydrolysis
  kind: primary_source
  reference: PMID:4289400
  locator: Lewin, pp. 39–42, thiochrome assay and Table IV, experiment I and footnote.
  snapshot_sha256: 7c897d42d2ec5121c1b6de626bb3d735accd4becbcedd7a5db61e0ec000b9519
  support: supports
  summary: The ammonium sulfate fraction of yeast autolysate released 20.6 nmol thiamine
    per mL from TMP without pyridoxal and 8.2 with 10 mM pyridoxal. Experiment II
    concerns a calf preparation. The study establishes extract activity without assigning
    a catalyst.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: tmp-first-product
  kind: primary_source
  reference: PMID:13807175
  locator: Camiener and Brown, OpenAlex W1825071869, abstract_inverted_index, positions
    0–92.
  snapshot_sha256: 6bfed56810ff8ca8cbc485787bed5d65e060945262f4c4f33df95e603d8bda87
  support: supports
  summary: The indexed article opening identifies TMP as the initial coupling product.
    Its conversion to free thiamine precedes diphosphate synthesis. The available
    text does not establish the identity or intracellular location of the phosphatase.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: tpk-balanced
  kind: database
  reference: RHEA:11576
  locator: Rhea RDF, 11577/rh:substrates → 11576_L/rh:contains1 → Participant_11576_compound_4164/rh:compound
    → Compound_4164. / Rhea RDF, 11577/rh:products → 11576_R/rh:contains1 → Participant_11576_compound_5328/rh:compound
    → Compound_5328.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 11577 assigns thiamine (CHEBI:18385) to the substrates with coefficient
    1. Rhea 11577 assigns thiamine diphosphate (CHEBI:58937) to the products with
    coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hmpp-phosphorylation
  kind: database
  reference: RHEA:19893
  locator: Rhea RDF, 19894/rh:substrates → 19893_L/rh:contains1 → Participant_19893_compound_1332/rh:compound
    → Compound_1332. / Rhea RDF, 19894/rh:products → 19893_R/rh:contains1 → Participant_19893_compound_4541/rh:compound
    → Compound_4541.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 19894 assigns 4-amino-2-methyl-5-(phosphooxymethyl)pyrimidine (CHEBI:58354)
    to the substrates with coefficient 1. Rhea 19894 assigns 4-amino-2-methyl-5-(diphosphooxymethyl)pyrimidine
    (CHEBI:57841) to the products with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi6-pairing
  kind: database
  reference: RHEA:22328
  locator: Rhea RDF, 22329/rh:substrates → 22328_L/rh:contains1 → Participant_22328_compound_5335/rh:compound
    → Compound_5335. / Rhea RDF, 22329/rh:substrates → 22328_L/rh:contains1 → Participant_22328_compound_4541/rh:compound
    → Compound_4541. / Rhea RDF, 22329/rh:products → 22328_R/rh:contains1 → Participant_22328_compound_5658/rh:compound
    → Compound_5658.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 22329 assigns 4-methyl-5-(2-phosphooxyethyl)-thiazole (CHEBI:58296)
    to the substrates with coefficient 1. Rhea 22329 assigns 4-amino-2-methyl-5-(diphosphooxymethyl)pyrimidine
    (CHEBI:57841) to the substrates with coefficient 1. Rhea 22329 assigns thiamine
    phosphate (CHEBI:37575) to the products with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hmp-phosphorylation
  kind: database
  reference: RHEA:23096
  locator: Rhea RDF, 23097/rh:substrates → 23096_L/rh:contains1 → Participant_23096_compound_2080/rh:compound
    → Compound_2080. / Rhea RDF, 23097/rh:products → 23096_R/rh:contains1 → Participant_23096_compound_1332/rh:compound
    → Compound_1332.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 23097 assigns 4-amino-5-hydroxymethyl-2-methylpyrimidine (CHEBI:16892)
    to the substrates with coefficient 1. Rhea 23097 assigns 4-amino-2-methyl-5-(phosphooxymethyl)pyrimidine
    (CHEBI:58354) to the products with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tmp-roles
  kind: database
  reference: RHEA:47948
  locator: Rhea RDF, 47949/rh:substrates → 47948_L/rh:contains1 → Participant_47948_compound_5658/rh:compound
    → Compound_5658. / Rhea RDF, 47949/rh:substrates → 47948_L/rh:contains1 → Participant_47948_compound_1283/rh:compound
    → Compound_1283. / Rhea RDF, 47949/rh:products → 47948_R/rh:contains1 → Participant_47948_compound_4164/rh:compound
    → Compound_4164. / Rhea RDF, 47949/rh:products → 47948_R/rh:contains1 → Participant_47948_compound_5518/rh:compound
    → Compound_5518.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 47949 assigns thiamine phosphate (CHEBI:37575) to the substrates with
    coefficient 1. Rhea 47949 assigns H2O (CHEBI:15377) to the substrates with coefficient
    1. Rhea 47949 assigns thiamine (CHEBI:18385) to the products with coefficient
    1. Rhea 47949 assigns phosphate (CHEBI:43474) to the products with coefficient
    1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi4-residue-states
  kind: database
  reference: RHEA:55708
  locator: Rhea RDF, 55709/rh:substrates → 55708_L/rh:contains1 → Participant_55708_compound_14264/rh:compound
    → Compound_14264. Compound_14264/rh:reactivePart → Compound_14264_rp1/rh:chebi.
    / Rhea RDF, 55709/rh:products → 55708_R/rh:contains1 → Participant_55708_compound_14265/rh:compound
    → Compound_14265. Compound_14265/rh:reactivePart → Compound_14265_rp1/rh:chebi.
    / Rhea RDF, 55709/rh:products → 55708_R/rh:contains1 → Participant_55708_compound_14262/rh:compound
    → Compound_14262.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 55709 assigns [ADP-thiazole synthase]-L-cysteine (RHEA-COMP:14264)
    to the substrates with coefficient 1. The reactive residue is CHEBI:29950. The
    whole protein carries that residue. Rhea 55709 assigns [ADP-thiazole synthase]-dehydroalanine
    (RHEA-COMP:14265) to the products with coefficient 1. The reactive residue is
    CHEBI:90873. The whole protein carries that residue. Rhea 55709 assigns ADP-5-ethyl-4-methylthiazole-2-carboxylate
    (CHEBI:139151) to the products with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thiazole-phosphorylation
  kind: database
  reference: RHEA:24212
  locator: Rhea RDF, 24213/rh:substrates → 24212_L/rh:contains1 → Participant_24212_compound_1006/rh:compound
    → Compound_1006. / Rhea RDF, 24213/rh:substrates → 24212_L/rh:contains1 → Participant_24212_compound_6372/rh:compound
    → Compound_6372. / Rhea RDF, 24213/rh:products → 24212_R/rh:contains1 → Participant_24212_compound_5335/rh:compound
    → Compound_5335. / Rhea RDF, 24213/rh:products → 24212_R/rh:contains1 → Participant_24212_compound_2710/rh:compound
    → Compound_2710. / Rhea RDF, 24213/rh:products → 24212_R/rh:contains1 → Participant_24212_compound_3249/rh:compound
    → Compound_3249.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 24213 assigns 5-(2-hydroxyethyl)-4-methylthiazole (CHEBI:17957) to
    the substrates with coefficient 1. Rhea 24213 assigns ATP (CHEBI:30616) to the
    substrates with coefficient 1. Rhea 24213 assigns 4-methyl-5-(2-phosphooxyethyl)-thiazole
    (CHEBI:58296) to the products with coefficient 1. Rhea 24213 assigns ADP (CHEBI:456216)
    to the products with coefficient 1. Rhea 24213 assigns H(+) (CHEBI:15378) to the
    products with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: import-sidedness
  kind: database
  reference: RHEA:34919
  locator: Rhea RDF, 34921/rh:substrates → 34919_R/rh:contains1 → Participant_34919_compound_4164_out/rh:compound
    → Compound_4164. Participant_34919_compound_4164_out/rh:location. / Rhea RDF,
    34921/rh:products → 34919_L/rh:contains1 → Participant_34919_compound_4164_in/rh:compound
    → Compound_4164. Participant_34919_compound_4164_in/rh:location.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 34921 assigns coefficient 1 to thiamine (CHEBI:18385) as the extracellular
    substrate (Out). Rhea 34921 assigns coefficient 1 to thiamine (CHEBI:18385) as
    the intracellular product (In).
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: atlas-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Original article, first page (D726), Introduction, GFP library and scoring.
    See p. D727, localization categories.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used C-terminal GFP fusions under the genes’ own promoters. The
    authors scored localization in 13 categories and reported a separate below-threshold
    designation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: atlas-filter
  kind: database
  reference: PMID:24150937
  locator: Sheet1 rows 2–5331, filter F for below threshold and compare columns K,
    P, U, V and AA.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: Among 2,429 rows below threshold in the control, 2,371 list cytosol in
    K, P and U and below threshold in V and AA. This recurrent pattern alone gives
    limited evidence for a specific protein location or a stress-induced shift.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi13-thi80-locations
  kind: database
  reference: PMID:24150937
  locator: Sheet1 row 2803, columns A, B, D, F, K, P, U, V and AA. Compare the headings
    in row 1. / Sheet1 row 1961, columns A, B, D, F, K, P, U, V and AA. Compare the
    headings in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The THI13 reporter was assigned to the cytosol in all six conditions. Its
    control median was 19.45. The THI5 reporter at YFL058W has a separate row (3667).
    The THI80 reporter was assigned to the cytosol in all six conditions. Its control
    median fluorescence was 26.55.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pho3-gfp-location
  kind: database
  reference: PMID:24150937
  locator: Sheet1 row 2380, columns A, B, D, F, K, P, U, V and AA. Compare the headings
    in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: All six localization columns for the PHO3 fusion list the vacuole. Column
    C describes the periplasmic function. The fluorescence screen does not test the
    integrity or catalytic activity of the imaged material.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: regulator-atlas-locations
  kind: database
  reference: PMID:24150937
  locator: Sheet1 row 2034, columns A, B, D, F, K, P, U, V and AA. Compare the headings
    in row 1. / Sheet1 row 2222, columns A, B, D, F, K, P, U, V and AA. Compare the
    headings in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: All six assignments for the HST1 fusion are nuclear. Its control median
    was 22.44. PDC2 has a nuclear assignment in control medium, DTT, peroxide, nitrogen
    starvation and MA3. The Pup2-DAmP column instead lists the vacuole.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi7-atlas-control
  kind: database
  reference: PMID:24150937
  locator: Sheet1 row 1003, columns A, B, D, F, K, P, U, V and AA. Compare the headings
    in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: In a separate collection the THI7 reporter was at the cell periphery under
    control conditions. Peroxide gave a punctate assignment. These categories do not
    distinguish all membrane compartments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: uptake-atlas-threshold
  kind: database
  reference: PMID:24150937
  locator: Sheet1 row 3634, columns A, B, D, F, K, P, U, V and AA. Compare the headings
    in row 1. / Sheet1 row 3056, columns A, B, D, F, K, P, U, V and AA. Compare the
    headings in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YOR071C is below threshold in the control, Pup2-DAmP and MA3 columns. The
    DTT, peroxide and starvation columns list cytosol. These conditions differ from
    the targeted assays. YOR192C is below threshold in the control, Pup2-DAmP and
    MA3 columns. The DTT, peroxide and starvation columns list cytosol. These conditions
    differ from the targeted assays.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: kinase-atlas-threshold
  kind: database
  reference: PMID:24150937
  locator: Sheet1 row 2404, columns A, B, D, F, K, P, U, V and AA. Compare the headings
    in row 1. / Sheet1 row 4894, columns A, B, D, F, K, P, U, V and AA. Compare the
    headings in row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YPL214C is below threshold in the control, Pup2-DAmP and MA3 columns. The
    DTT, peroxide and starvation columns list cytosol. These conditions differ from
    the targeted assays. YPL258C is below threshold in the control, Pup2-DAmP and
    MA3 columns. The DTT, peroxide and starvation columns list cytosol. These conditions
    differ from the targeted assays.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cleavage-product-detection
  kind: primary_source
  reference: PMID:16734458
  locator: Figure 2a–b, substrate 2, AMP and compound 3, enzyme-treated and no-enzyme
    traces. / Figure 2a–c and paragraph beginning with the test of the thiazole moiety
    in compound 2.
  snapshot_sha256: b1dcd9f823b219797d35590ffe209809a1839292bff89483ba28f0928469809b
  support: supports
  summary: With nucleotide pyrophosphatase, the UV chromatogram contains peaks labeled
    AMP and compound 3. The no-enzyme trace retains intact compound 2. The scheme
    identifies compound 3 as the carboxylated thiazole phosphate. The cleavage mixture
    was tested with ThiE and HMP-PP. Detection of thiochrome phosphate followed coupling
    and oxidation. The authors propose loss of CO₂ after coupling. These traces do
    not show free decarboxylated Th-P before coupling.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi6-coupling-order
  kind: primary_source
  reference: PMID:20968298
  locator: Discussion, comparison of the THI6 product and substrate complexes and
    proposed mechanism. Compare the Results on the enzyme assays.
  snapshot_sha256: 7a5700dbdb1f0b397faf64fea5bc0fea2c3da8efa1615b717c00a972962026a7
  support: supports
  summary: The authors discuss a route in which the pyrimidine first reacts with a
    carboxylated thiazole phosphate and carbon dioxide is lost later. They leave the
    decarboxylation mechanism open. Their THI6 assays concern a different yeast species.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi6-substrate-alternatives
  kind: authority
  reference: UniProtKB:P41835
  locator: '#/comments/4/reaction / #/comments/2/reaction, #/comments/3/reaction'
  snapshot_sha256: 5dc678fa1c75c489a2d462f7e73ebad79b2281fe674a4303257f7c22a7a67d85
  support: supports
  summary: The reaction with Th-P and HMP-PP uses Rhea 22328. The thiazole substrate
    is CHEBI:58296. This entry assigns that reaction and the preceding thiazole kinase
    activity to the same protein. Two further EC 2.5.1.3 annotations join HMP-PP with
    a carboxylated thiazole phosphate, CHEBI:62899 or CHEBI:62890, and include CO₂
    among the products. Neither entry identifies a yeast assay or an ADT hydrolase.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi6-kinase-and-coupling
  kind: primary_source
  reference: PMID:8394314
  locator: p. 5153, Enzyme assays, and p. 5154, Figure 1, step 3. See p. 5156, Table
    3. / Kawasaki, IFO 10483, pp. 5156–5157, Figure 5 and comparison at two hours.
    / p. 5154, Figure 1, reactions 3 and 4.
  snapshot_sha256: cdc3c0a45670585be66f40aca004bbe3e85f27331f65e2b1aa19559743429c69
  support: supports
  summary: The kinase assay followed transfer of the radiolabeled thiazole into the
    chromatographic spot of hydroxyethylthiazole monophosphate, using an authentic
    standard. The assay contained ATP and Mg²⁺. Free hydroxyethylthiazole with ATP
    and Mg²⁺ gave 35.7% of the TMP obtained with Th-P and Mg²⁺ at two hours. Both
    arms received HMP-PP. The pathway drawing pairs ATP with ADP in reaction 3. The
    resulting thiazole phosphate joins the pyrimidine diphosphate in reaction 4. ADP
    was not the product quantified by the radiotracer assay.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi6-substitutions
  kind: primary_source
  reference: PMID:8394314
  locator: p. 5157, Table 4, Metals, and footnote a. See p. 5156, comparison with
    magnesium. / pp. 5156–5157, Table 4, nucleotides and footnote a.
  snapshot_sha256: cdc3c0a45670585be66f40aca004bbe3e85f27331f65e2b1aa19559743429c69
  support: supports
  summary: With ATP as donor, the purified kinase gave 14,064 with Mg²⁺, 14,459 with
    Co²⁺ and 6,002 with Mn²⁺ in nmol per mg in 30 minutes. Each ion replaced the others.
    The assay did not measure native metal occupancy. With the same magnesium concentration
    the thiazole kinase activity was greatest with ATP. UTP supported 75.1% of the
    ATP value. The screen compared phosphate donors without identifying the physiological
    donor by flux analysis.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi6-complementation
  kind: primary_source
  reference: PMID:7982968
  locator: p. 30511, Table I, NKC4 and ATR7. See p. 30514, Figure 4A–B, last two activity
    columns. / p. 30514, Figure 4A, thi6-3 versus wild type, and text below the figure.
  snapshot_sha256: 8cc554b3df7ae8143b84f1ccada1ef0e87aad0df5def25ca1cb029fd90a92754
  support: supports
  summary: In the THI6 disruption background the vector gave no detectable activity
    in either assay. Intact THI6 restored hydroxyethylthiazole kinase and TMP synthase
    activities to 18.2 and 13.9 nmol per mg in 30 minutes, respectively. The thi6-3
    sample had no detectable hydroxyethylthiazole kinase activity while TMP synthase
    retained 13.8 of the wild-type 18.4 nmol per mg in 30 minutes. The authors assign
    the free thiazole kinase to salvage.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pho3-kinetics
  kind: primary_source
  reference: PMID:2407294
  locator: Indexed abstract, results (a) and (b), pH 5.0.
  snapshot_sha256: 395efa643bafe0d5ea9eab28f374ec6c7cd7b950f5415841b6a2b365229c9415
  support: supports
  summary: The PHO3 acid phosphatase had reported Km values of 1.6 µM for thiamine
    monophosphate and 1.7 µM for thiamine diphosphate. Free thiamine competitively
    inhibited monophosphate hydrolysis with Ki 2.2 µM and had little effect with p-nitrophenyl
    phosphate.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pho3-uptake-defect
  kind: primary_source
  reference: PMID:2676709
  locator: Indexed abstract, genetic identification and parent versus pho3 comparison.
  snapshot_sha256: f0fadf0402cb0c57d1731bc93a1fe2046b289cc6bcb8ef8a8052f247263a236d
  support: supports
  summary: Genetic analysis links PHO3 to the soluble periplasmic thiamine-binding
    phosphatase. The pho3 mutant had much lower uptake of label supplied in thiamine
    phosphates than its parent.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: phosphate-selectivity
  kind: primary_source
  reference: PMID:2665373
  locator: Indexed abstract, the two phosphatase-defective isolates and final uptake
    comparison.
  snapshot_sha256: 84b41bfe7299a6e9e5be11e05daf57a62b2aaaf52c80da8fa08d913753ef6820
  support: supports
  summary: The phosphatase-deficient cells showed sharply reduced uptake of label
    from thiamine mono- and diphosphate, with nearly unchanged free thiamine uptake.
    Both binding and phosphatase activities were associated with the purified glycoprotein.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: wall-loss-control
  kind: primary_source
  reference: PMID:7040346
  locator: p. 960, initial uptake rates and residual binding. See p. 961, Table 1,
    both rows and footnotes. / pp. 960–961, Table 3 and comparison across the page
    break.
  snapshot_sha256: 2613fc45d1a1c4aede487955cf65ef4dfd4dfed4b2398cad4d699bb547f624d1
  support: supports
  summary: The baker’s yeast isolate gave thiamine uptake rates of 64.5 and 67.4 in
    protoplasts versus 60.5 and 70.2 in intact cells, in pmol per million cells per
    minute. Protoplasts retained only 2.4% of the soluble thiamine-binding activity.
    Relative to free thiamine at 100 in each preparation, uptake of label from thiamine
    monophosphate was 51.8 in whole cells and 7.1 in protoplasts. The corresponding
    diphosphate results were 36.3 and 0. The label tracked the thiamine moiety.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thiamine-in-medium
  kind: primary_source
  reference: PMID:7040346
  locator: p. 960, final paragraph through p. 961 below Table 1 and Table 3.
  snapshot_sha256: 2613fc45d1a1c4aede487955cf65ef4dfd4dfed4b2398cad4d699bb547f624d1
  support: supports
  summary: Free thiamine appeared in the medium during the whole-cell phosphate uptake
    experiment. The authors infer periplasmic hydrolysis before uptake, with less
    certainty for the monophosphate. This comparison predates identification of the
    responsible genes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: uptake-repression
  kind: primary_source
  reference: PMID:791939
  locator: pp. 855–856, Table 1, thiamine column. See also Figure 1 and preceding
    interpretation.
  snapshot_sha256: 774542b89c30058f2d621931d9fc65f85fad57107dda1c698637b5587b67421b
  support: supports
  summary: After growth without added thiamine or with 0.1 or 0.5 µM, subsequent thiamine
    uptake was 9.9, 3.4 and 0.70 nmol per mg dry weight in two minutes, respectively.
    Preloading after growth did not reproduce the full loss of uptake.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: protoplast-repression
  kind: primary_source
  reference: PMID:7040346
  locator: p. 961, Table 2, both preparations and both conditions.
  snapshot_sha256: 2613fc45d1a1c4aede487955cf65ef4dfd4dfed4b2398cad4d699bb547f624d1
  support: supports
  summary: Prior thiamine exposure lowered subsequent uptake in protoplasts from 56.6
    to 0.28 and in intact cells from 54.9 to 0.13 pmol per million cells per minute.
    Most soluble binding activity had been removed from the protoplasts.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: uptake-retention
  kind: primary_source
  reference: PMID:3060416
  locator: Indexed abstract, exit and counterflow comparisons.
  snapshot_sha256: 293f76944061688b15fb1dbdad7da0f8fb0563011fc4b87a385f7fbae5b4bb09
  support: supports
  summary: The authors detected neither efflux nor counterflow release of preloaded
    thiamine in the wild type or a mutant with slower phosphorylation. This is a retention
    result under the tested conditions.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: carrier-sequence-identity
  kind: primary_source
  reference: PMID:9235906
  locator: p. 19165, sequence deposition footnote and Experimental Procedures. See
    p. 19166, sequence comparison. / pp. 19165–19166, Experimental Procedures, and
    p. 19167, Table II, individual plasmid rows and footnotes.
  snapshot_sha256: 7c23883a09fa5852d3270579cce01e3e898eef87ee4b54fa1cc13ecd9b611fff
  support: supports
  summary: THI10 was deposited as D55634. The sequence matches L8083.2 (U19027). The
    other two yeast loci in the comparison are YOR071c (Z74979) and YOR192c (Z75100).
    Each of the three coding regions was expressed separately from the GAL1 promoter
    on pYES2 in the THI10 disruption strain NKC6. The vector control is distinct from
    NKC6 without a plasmid.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: carrier-assay-control
  kind: primary_source
  reference: PMID:9235906
  locator: p. 19166, Determination of Thiamin Transport and Thiamin-binding Activities.
    See p. 19167, Table II, NKC6. / p. 19166, Table I, and pp. 19167 and 19169, Table
    II footnotes and Fig. 5.
  snapshot_sha256: 7c23883a09fa5852d3270579cce01e3e898eef87ee4b54fa1cc13ecd9b611fff
  support: supports
  summary: With the vector alone, neither radiolabeled thiamine uptake nor specific
    membrane binding was detectable. With THI10 the reported rate was 82.5 pmol per
    million cells per minute and the binding value was 32.6 pmol per mg of membrane
    protein. NKC6 is the YPH500-derived disruption verified by Southern blot. Table
    II distinguishes uptake in cells from equilibrium dialysis of a membrane fraction.
    It marks undetected and untested values separately.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: alternate-carriers
  kind: primary_source
  reference: PMID:9235906
  locator: p. 19167, Table II and comparison of YOR071c and YOR192c.
  snapshot_sha256: 7c23883a09fa5852d3270579cce01e3e898eef87ee4b54fa1cc13ecd9b611fff
  support: supports
  summary: The separate NKC6 transformants expressing YOR071c and YOR192c took up
    11.3 and 33.9 pmol of thiamine per million cells per minute, respectively. Membrane
    binding was not tested in these two rows. These rates do not measure affinity.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi7-activity-and-rna
  kind: primary_source
  reference: PMID:9358046
  locator: Indexed abstract, THI7 clone, predicted protein length and coding changes.
    / Indexed abstract, last sentence.
  snapshot_sha256: e93fbb254ac1e5238b1c592d8f6149029301fee63081c90dc44707e561d92875
  support: supports
  summary: An independent study identifies THI7 as the gene for a 598-residue thiamine
    transporter. Changes in its coding region greatly reduced transport. The abstract
    does not give the individual uptake rates. A separate cloning study reports rapid
    loss of transporter mRNA after addition of thiamine. Its abstract gives neither
    a numerical time course nor a specific fold change.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi7-locus
  kind: authority
  reference: Entrez:850938
  locator: NCBI Gene XML, Gene-track_geneid, Gene-ref locus, synonyms and SGD Dbtag.
    See Entrezgene_locus, nested RNA and protein Gene-commentary products.
  snapshot_sha256: 3b91f7374b85e6163a52be8e2ee494d7056d93b7b79962266d9a8876c7291698
  support: supports
  summary: S288C gene 850938 is THI7 (also THI10) at YLR237W, with SGD identifier
    S000004227. The RNA NM_001182124.1 has protein product NP_013338.1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: nrt1-locus
  kind: authority
  reference: Entrez:854237
  locator: NCBI Gene XML, Gene-track_geneid, Gene-ref locus, synonyms and SGD Dbtag.
    See Entrezgene_locus, nested RNA and protein Gene-commentary products.
  snapshot_sha256: 0c3e4fbf186c35212f973abbe8c3d25af4cb098bc8dc8c5d4af0e64799f21585
  support: supports
  summary: S288C gene 854237 is NRT1 (also THI71) at YOR071C, with SGD identifier
    S000005597. The RNA NM_001183490.1 has protein product NP_014714.1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi72-locus
  kind: authority
  reference: Entrez:854364
  locator: NCBI Gene XML, Gene-track_geneid, Gene-ref locus, synonyms and SGD Dbtag.
    See Entrezgene_locus, nested RNA and protein Gene-commentary products.
  snapshot_sha256: 87878c93584cca0f1f3707cee96c2eba567aa3187705e07521e8503508fc612b
  support: supports
  summary: S288C gene 854364 is THI72 at YOR192C, with SGD identifier S000005718.
    The RNA NM_001183611.3 has protein product NP_014835.3.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: art2-alias
  kind: authority
  reference: Entrez:852173
  locator: NCBI Gene XML, Gene-track_geneid, Gene-ref locus, synonyms and SGD Dbtag.
    See Entrezgene_locus, nested RNA and protein Gene-commentary products.
  snapshot_sha256: 6a8df68a02a04928444e913e2da539e4c020e64c91393fed1bb3a4fd619a481e
  support: supports
  summary: S288C gene 852173 is ECM21 (also ART2) at YBL101C, with SGD identifier
    S000000197. The RNA NM_001178341.1 has protein product NP_009449.1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi7-reference
  kind: authority
  reference: UniProtKB:Q05998
  locator: '#/genes/0, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20,
    #/uniProtKBCrossReferences/4 / #/genes/0, #/uniProtKBCrossReferences/1 / #/genes/0/synonyms/0,
    #/uniProtKBCrossReferences/35'
  snapshot_sha256: f95fab27769000a66aa76c0f0b10075ca1cdfac6fd084367360dd3a2dec317d7
  support: supports
  summary: The reviewed THI7 entry for YLR237W links GeneID 850938 and SGD S000004227
    to the same RefSeq pair, NM_001182124.1 and NP_013338.1. The YLR237W entry for
    THI7 cross-references D55634. The match identifies the locus. It does not verify
    the sequence of every experimental construct. THI10 is a synonym of THI7. The
    annotation for GO:0015234 cites the two yeast transporter studies.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: nrt1-reference
  kind: authority
  reference: UniProtKB:Q08485
  locator: '#/genes/0, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21,
    #/uniProtKBCrossReferences/4 / #/genes/0, #/uniProtKBCrossReferences/1 / #/comments/0'
  snapshot_sha256: 61e36dbb5bdb65c1c2e07a67855353a28a59576278e47b53f1b805aa9b013d48
  support: supports
  summary: The reviewed NRT1 entry for YOR071C links GeneID 854237 and SGD S000005597
    to the same RefSeq pair, NM_001183490.1 and NP_014714.1. The YOR071C entry for
    NRT1 cross-references Z74979. The match identifies the locus. It does not verify
    the sequence of every experimental construct. The reviewed entry distinguishes
    low-affinity thiamine transport from its high-affinity nicotinamide riboside transport.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi72-reference
  kind: authority
  reference: UniProtKB:Q08579
  locator: '#/genes/0, #/uniProtKBCrossReferences/14, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/3 / #/genes/0, #/uniProtKBCrossReferences/0 / #/comments/0'
  snapshot_sha256: 4f5957aeabde6589f42f14dd4f72aa351ec0a8649f7823de78633f9da141ee56
  support: supports
  summary: The reviewed THI72 entry for YOR192C links GeneID 854364 and SGD S000005718
    to the same RefSeq pair, NM_001183611.3 and NP_014835.3. The YOR192C entry for
    THI72 cross-references Z75100. The match identifies the locus. It does not verify
    the sequence of every experimental construct. The reviewed entry assigns thiamine
    uptake to Thi72 but leaves its principal physiological substrate open.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ecm21-reference
  kind: authority
  reference: UniProtKB:P38167
  locator: '#/genes/0, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22,
    #/uniProtKBCrossReferences/4'
  snapshot_sha256: 9020aeb88ab8808a130a02ad1a425e0288329d81ae0be797626855ee49bc45c1
  support: supports
  summary: The reviewed ECM21 entry for YBL101C links GeneID 852173 and SGD S000000197
    to the same RefSeq pair, NM_001178341.1 and NP_009449.1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: transport-strains
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3000512.s011
  locator: S3 Table, rows 24 and 25, names and genotypes of CVY3 and CVY4. / S3 Table,
    rows 2, 4–5 and 20–21, counting the header as row 1.
  snapshot_sha256: 4729265361e39a7b303e426ee39e275477356a2bea833c5fb968645e4d389260
  support: supports
  summary: The transporter deletions in CVY3 and CVY4 correspond to YLR237w, YOR071c
    and YOR192c. CVY4 also lacks THI4 (YGR144w). Both are BY4742 derivatives. The
    table lists BY4742 as wild type and lists art2 strains in both BY4742 and BY4741.
    Both disruptions affect YBL101c. Separate genomic THI7-EYFP strains appear in
    the same table. The GFP plots do not specify one art2 background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: reporter-plasmids
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3000512.s012
  locator: S4 Table, rows 10–12, especially row 11. / S4 Table, rows 13–15, especially
    row 14. / S4 Table, rows 16–18, especially row 17.
  snapshot_sha256: 0ba1585e3e77c36f3a3f751656d7c36a6f06d4b761055489f72651250fc31e67
  support: supports
  summary: The THI7-GFP entry specifies the THI7 promoter and a C-terminal yEGFP fusion
    in pRS316. Adjacent rows distinguish the untagged and N-terminally tagged forms.
    The NRT1-GFP entry specifies the THI7 promoter and a C-terminal yEGFP fusion in
    pRS416. Adjacent rows distinguish the untagged and N-terminally tagged forms.
    The THI72-GFP entry specifies the THI7 promoter and a C-terminal yEGFP fusion
    in pRS416. Adjacent rows distinguish the untagged and N-terminally tagged forms.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: art2-rescue-plasmid
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3000512.s012
  locator: S4 Table, row 8, name and plasmid description.
  snapshot_sha256: 0ba1585e3e77c36f3a3f751656d7c36a6f06d4b761055489f72651250fc31e67
  support: supports
  summary: The YCplac111 entry lists 3xHA-ART2 with the ART2 promoter and an N-terminal
    triple HA tag.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tagged-comparison
  kind: primary_source
  reference: PMID:31658248
  locator: p. 6, Results, low-thiamine growth comparison with the quadruple deletion
    strain. / p. 29, microscopy and Fluorescence quantification. See Figures 1B and
    2B on pp. 8–9.
  snapshot_sha256: 2dc4adda9791b5e7d0579ea17baf0722e56cdc472f8a1f9bebcb5c8f3e8d977b
  support: supports
  summary: For each of the three transporters, cells expressing the C-terminal GFP
    fusion grew similarly to cells expressing the untagged form. The empty-vector
    strain grew only at the highest thiamine level. This test measures growth and
    does not establish equal uptake rates. Images were acquired at 0 and 180 minutes.
    The ratio compares internal fluorescence with plasma membrane fluorescence. The
    internal region includes nonvacuolar signal. Individual ratios are not fluxes
    or counts of transporters.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi7-response
  kind: primary_source
  reference: PMID:31658248
  locator: pp. 7–8, Figure 1B, thiamine and control images. / p. 8, Figure 1A, bottom
    panel, and p. 7, thiamine results. / pp. 7–8, last paragraph on Thi7 internalization
    and Figure 1C.
  snapshot_sha256: 2dc4adda9791b5e7d0579ea17baf0722e56cdc472f8a1f9bebcb5c8f3e8d977b
  support: supports
  summary: Thi7-GFP was visible at the plasma membrane before thiamine addition. After
    exposure, the wild type showed increased internal signal. In the art2 deletion,
    more signal remained at the cell surface. The labeled Thi7-GFP band intensities
    after 120 minutes of thiamine were 24% in wild type and 53% in art2 cells, each
    relative to its water control. Pma1 was the loading control. These values describe
    the displayed blot. In art2 cells the amino-terminally HA-tagged Art2 construct
    restored thiamine-induced redistribution of Thi7-GFP relative to the empty vector.
    This rescue panel concerns Thi7.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: nrt1-response
  kind: primary_source
  reference: PMID:31658248
  locator: pp. 9–10, Figure 2B, Nrt1-GFP images and accompanying text. / p. 9, Figure
    2A, upper panel.
  snapshot_sha256: 2dc4adda9791b5e7d0579ea17baf0722e56cdc472f8a1f9bebcb5c8f3e8d977b
  support: supports
  summary: Nrt1-GFP was visible at the plasma membrane before thiamine addition. After
    exposure, the wild type showed increased internal signal. In the art2 deletion,
    more signal remained at the cell surface. The labeled Nrt1-GFP band intensities
    after 120 minutes of thiamine were 40% in wild type and 80% in art2 cells, each
    relative to its water control. Pma1 was the loading control. These values describe
    the displayed blot.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi72-response
  kind: primary_source
  reference: PMID:31658248
  locator: pp. 9–10, Figure 2B, Thi72-GFP images and accompanying text. / p. 9, Figure
    2A, lower panel.
  snapshot_sha256: 2dc4adda9791b5e7d0579ea17baf0722e56cdc472f8a1f9bebcb5c8f3e8d977b
  support: supports
  summary: Thi72-GFP was visible at the plasma membrane before thiamine addition.
    After exposure, the wild type showed increased internal signal. In the art2 deletion,
    more signal remained at the cell surface. The labeled Thi72-GFP band intensities
    after 120 minutes of thiamine were 46% in wild type and 81% in art2 cells, each
    relative to its water control. Pma1 was the loading control. These values describe
    the displayed blot.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi7-intensity-ratios
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3000512.s013
  locator: S1 Data, sheet “Figure 1B (Thi7 endocytosis)”, A2:A71, C2:C53, D2:D33,
    F2:F41.
  snapshot_sha256: 75620b0c84c2b112f87d02783aac5ead19fcb45e45e2995c799697ab2ed03af3
  support: supports
  summary: Recalculated medians of the internal to membrane fluorescence ratio for
    Thi7-GFP changed from 0.584 to 1.677 in wild type and 0.462 to 0.528 in art2 cells
    (0 h to 3 h with thiamine). The columns contain 70, 52, 32, 40 values, respectively.
    The initial group is labeled 0 h.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: nrt1-intensity-ratios
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3000512.s014
  locator: S2 Data, sheet “Figure 2B (Nrt1 endocytosis)”, A2:A27, B2:B41, C2:C32,
    D2:D51.
  snapshot_sha256: 1ed07a66d1f8e5a3027a7aebe344f9b5bed7211b47e47ba96daabd89e9eb9796
  support: supports
  summary: Recalculated medians of the internal to membrane fluorescence ratio for
    Nrt1-GFP changed from 0.663 to 1.244 in wild type and 0.469 to 0.521 in art2 cells
    (0 h to 3 h with thiamine). The columns contain 26, 40, 31, 50 values, respectively.
    These counts differ from the caption’s n > 50 and do not imply independent replicates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi72-intensity-ratios
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3000512.s014
  locator: S2 Data, sheet “Figure 2B (Thi72 endocytosis)”, A2:A27, B2:B50, C2:C41,
    D2:D43.
  snapshot_sha256: 1ed07a66d1f8e5a3027a7aebe344f9b5bed7211b47e47ba96daabd89e9eb9796
  support: supports
  summary: Recalculated medians of the internal to membrane fluorescence ratio for
    Thi72-GFP changed from 0.704 to 1.300 in wild type and 0.489 to 0.539 in art2
    cells (0 h to 3 h with thiamine). The columns contain 26, 49, 40, 42 values, respectively.
    These counts differ from the caption’s n > 50 and do not imply independent replicates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi7-northern
  kind: primary_source
  reference: PMID:9235906
  locator: p. 19169, Figure 6, THI10 and URA3 panels, and Results on the 1.9 kb transcript.
  snapshot_sha256: 7c23883a09fa5852d3270579cce01e3e898eef87ee4b54fa1cc13ecd9b611fff
  support: supports
  summary: X2180-1A shows abundant THI10 RNA at low thiamine and very little at high
    thiamine (lanes 1–2). The thi80 and thi2 samples retain more signal at high thiamine
    (lanes 3–6). TRS3 (thi3) lacks a clear THI10 band in lanes 7–8. The URA3 signal
    is weaker in lane 8.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi7-array
  kind: primary_source
  reference: PMID:16194233
  locator: p. 469, Table 1, YLR237W (THI10), footnote b and p. 471, mutant comparisons.
    / pp. 468–470, transcript screen and Tables 1–2. Compare p. 476, strain and medium
    definitions.
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
  summary: The THI10 array signal rose from 1,650 at high thiamine to 41,000 at low
    thiamine, a reported ratio of 24.8. Full induction was impaired in the thi3 comparison
    and retained in the thi2 comparison. The Agilent screen used X2180-1A and independent
    RNA preparations. The high condition was 1 µM thiamine. The Results give 1 nM
    for low thiamine and the general methods give 10 nM. The direction of the comparison
    is clear, while the exact low dose is uncertain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi72-array-and-rt-pcr
  kind: primary_source
  reference: PMID:16194233
  locator: p. 469, Table 1, YOR192C, signal columns and footnote b. / pp. 469–471,
    Table 1, YOR192C, final two dependence columns and footnote b. See the RT-PCR
    and mutant discussion.
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
  summary: For YOR192C the high and low thiamine signals were 130 and 2,000, respectively.
    The reported low to high ratio is 15.4. The tentative substrate annotation in
    this table was not the basis for identifying the transported compound. The authors
    score impaired induction in both the thi2 and thi3 comparisons. They identify
    YOR192c among the RT-PCR tests for which individual data are not shown. The array
    intensities come from the wild type.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi7-promoter
  kind: primary_source
  reference: PMID:37285346
  locator: pp. 3–4 and 8, S. cerevisiae reporters. See p. 10, Figure 4A, leftmost
    ScTHI10pr group. / pp. 3–4, strains and plasmids, and p. 10, Figure 4A.
  snapshot_sha256: ff88e178d1b18fb26ff2db31423e4bcd63d21298967934bae2fe9d8e04aa0a06
  support: supports
  summary: Wild-type S. cerevisiae showed higher THI10 promoter-driven YFP without
    added thiamine. In that condition the thi3 deletion gave much less signal and
    the pdc2 deletion nearly none. The thi2 deletion retained a strong signal. Panel
    B uses another host. The authors describe bypassing the PDC2 requirement with
    constitutively expressed PDC1. The S. cerevisiae reporter plot distinguishes the
    pdc2 deletion by genotype without specifying the marker.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi7-reporter-strains
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0286744.s001
  locator: Sheet1, A67:B67, A7:B8. / Sheet1, A6:B6, A10:B10 and A67:B67.
  snapshot_sha256: 1c9ff5b155c1951b0c1dfaf304b68d1d546dff3b8b5d70fe1d06d8bd4e3b9a59
  support: supports
  summary: DB574 is the S. cerevisiae THI10 promoter–YFP construct in pRS313. The
    strain list includes DC143 with a THI3 disruption and DC126 with a THI2 disruption.
    The PDC2 disruption in DC235 is accompanied by a PDC1 plasmid driven by the ADH1
    promoter. DC311 has a different disruption marker. DB574 carries the THI10 reporter.
    Figure 4A gives no strain number.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi6-northern
  kind: primary_source
  reference: PMID:7982968
  locator: p. 30514, Figure 5, THI6 and URA3 panels, lanes 1–8, and accompanying text.
  snapshot_sha256: 8cc554b3df7ae8143b84f1ccada1ef0e87aad0df5def25ca1cb029fd90a92754
  support: supports
  summary: Thiamine sharply lowered THI6 RNA in X2180-1A. The authors report undetectable
    THI6 RNA in O58-M5 (thi2), little RNA in TRS3 (thi3) and less repression in T36-2A
    (thi80). The comparison concerns RNA abundance.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi80-northern
  kind: primary_source
  reference: PMID:8394343
  locator: Page-labeled text, Results L485–L503 and L537–L541, Figure 6 legend L557–L564
    and Discussion L647–L654. / Page-labeled text, L500–L503 and L537–L541, account
    of Figure 6A, lanes 1 and 7, and 6B.
  snapshot_sha256: 047f54b3bb2dc3fa9fdbd8f8104ec36732a6f6749de5c1fb05d99c2ffa97de0a
  support: supports
  summary: The authors report reduced THI80 RNA after thiamine addition in the wild
    type and low levels in thi2 and thi3 mutants. Pyrophosphokinase activity tracked
    the expression pattern. Repression in wild type was incomplete. The original blot
    was unavailable for rescoring. The authors report comparable low-thiamine THI80
    RNA in wild type and thi80-2 despite much lower kinase activity in the mutant.
    RNA alone is insufficient to infer active enzyme or thiamine diphosphate abundance.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi20-kinase-transfer
  kind: primary_source
  reference: PMID:15614489
  locator: Kawasaki et al., pp. 157–160, expression and assay methods, Results and
    Fig. 4, open and filled diamonds at 120 min. / Kawasaki et al., pp. 157–160, expression
    and assay methods, Results and Fig. 4, open and filled circles at 120 min. / Kawasaki
    et al., pp. 160–161, Table 2, untransformed strains, and Fig. 5.
  snapshot_sha256: a89aa701a1a1c48bc0a7668be9bdafeebed22d097ac83dc3a0f00eb25c142153
  support: supports
  summary: Partially purified myc/His-tagged Thi20 paired with similarly tagged Thi6
    gave 26% conversion from HMP and 43% from HMP-P after two hours. The authors measured
    TMP after hydrolysis to thiamine. The coupled readout does not directly quantify
    HMP-P or HMP-PP. Partially purified myc/His-tagged Thi21 paired with similarly
    tagged Thi6 gave 1% conversion from HMP and 11% from HMP-P after two hours. The
    authors measured TMP after hydrolysis to thiamine. The coupled readout does not
    directly quantify HMP-P or HMP-PP. With HMP and thiazole, extract TMP synthesis
    was 19.0 pmol/min/mg in YPH500, 4.7 in NKC9 lacking Thi20 and 20.7 in NKC10 lacking
    Thi21. It was undetectable in the double deletion NKC11. Both single mutants grew
    without added thiamine.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: rhea-direction-crosswalk
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: RHEA_ID_MASTER entries 11576, 19893, 22328, 23096, 24212, 34919, 47948
    and 55708. Compare rows 47844 and 47848.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: Uptake follows the RL identifier 34921. The other seven chosen directions
    use the LR identifiers 11577, 19894, 22329, 23097, 24213, 47949 and 55709. Directions
    47845 and 47849 describe alternative coupling chemistry. A direction identifier
    alone gives no evidence of yeast flux.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thi20-salvage-domains
  kind: primary_source
  reference: PMID:21904031
  locator: Abstract and Results and discussion §3.1, first paragraph and description
    of Fig. 2.
  snapshot_sha256: af834fc5c756770967b186cf495449dae4a4089174602ed3a8a84204afb98970
  support: supports
  summary: The crystal structure places the kinase domain at the N terminus and the
    thiaminase II domain at the C terminus. The authors describe a dimer of the fused
    protein. The fold assignment does not establish which substrate predominates in
    cells.
  accessed_at: '2026-12-28T08:23:46.810107Z'
- evidence_id: thi20-salvage-n-terminus
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 268, Tables 1–2, NKC11 and NKC24, and p. 270, Results
    for Fig. 2 and Table 3.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: The N-terminal fragment supported growth without added thiamine in the
    double and quadruple deletions in the YPH500 background. The same fragment gave
    little thiamine hydrolysis in a separate BY4741-derived extract test.
  accessed_at: '2026-12-28T08:23:46.810261Z'
- evidence_id: thi20-salvage-his-tags
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 268, Tables 1–2, BY4741 rows and THI20 constructs, and
    p. 270, Table 3.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: In the yeast extract comparison the thi20 deletion is in BY4741. Full-length
    Thi20 and its overlapping N-terminal (1–302) and C-terminal (300–551) fragments
    have N-terminal His6 tags. The table includes an empty-vector control.
  accessed_at: '2026-12-28T08:23:46.810293Z'
- evidence_id: thi20-salvage-kinase-identity
  kind: authority
  reference: UniProtKB:Q08224
  locator: '#/comments/1/reaction, #/comments/2/reaction'
  snapshot_sha256: 3178d3d4f89cbee492731eafe75838e425531e564628a9210a6e1643e41b91ca
  support: supports
  summary: The reviewed Thi20 entry places free HMP and HMP phosphate in successive
    ATP-dependent phosphorylations. The first reaction refers to Rhea 23096 and the
    second to Rhea 19893.
  accessed_at: '2026-12-28T08:23:46.810605Z'
- evidence_id: thi20-salvage-coupled-yields
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 269, Enzyme assay, and p. 273, Fig. 6b caption and two-hour
    results.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: With Thi20, Thi6 and added HET, conversion to thiamine phosphate after
    two hours was 25% from aminomethylpyrimidine and 9.6% from thiamine. These are
    coupled endpoint yields. They cannot establish relative rates for the hydrolysis
    step alone.
  accessed_at: '2026-12-28T08:23:46.810630Z'
- evidence_id: thi20-salvage-protein-assays
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 268, Table 2, THI20 and THI6 entries, p. 269, recombinant
    protein preparation and p. 271, catalytic properties.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: The product assays used recombinant yeast proteins. The THI20 and THI6
    constructs carry C-terminal His6 tags. The authors describe partial purification
    and distinguish these preparations from yeast cell extracts.
  accessed_at: '2026-12-28T08:23:46.810653Z'
- evidence_id: thi20-salvage-free-hmp
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 269, Enzyme assay, and p. 273, Fig. 6a caption and Results.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: The chromatographic comparison with and without Thi20 identifies aminomethylpyrimidine
    as peak 1 and HMP as peak 2. The authors report release of free HMP with Thi20.
    This experiment did not use thiamine phosphate as a proxy for HMP.
  accessed_at: '2026-12-28T08:23:46.810675Z'
- evidence_id: thi20-salvage-physiological-scope
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., pp. 273–274, Discussion of precursor salvage and the physiological
    substrate.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: The authors propose that released HMP feeds the kinase reactions. They
    leave open which precursors normally supply HMP in yeast. They distinguish salvage
    from the growth supported by the N-terminal portion of Thi20.
  accessed_at: '2026-12-28T08:23:46.810701Z'
- evidence_id: thi20-salvage-haas
  kind: primary_source
  reference: PMID:15967475
  locator: Indexed abstract, Thi20 incubations with thiamine or with HMP and ATP.
  snapshot_sha256: b48e6883a2d2aa8282e86ea15452aa652b6d564059468e70d956d904f6db3ae5
  support: supports
  summary: Haas et al. detected thiaminase II activity with thiamine. They also report
    two kinase activities with HMP and ATP. The abstract does not identify the preparation
    or provide individual product measurements.
  accessed_at: '2026-12-28T08:23:46.810980Z'
- evidence_id: thi20-salvage-identity
  kind: authority
  reference: UniProtKB:Q08224
  locator: '#/genes/0, #/uniProtKBCrossReferences/20'
  snapshot_sha256: 3178d3d4f89cbee492731eafe75838e425531e564628a9210a6e1643e41b91ca
  support: supports
  summary: The reviewed S288C entry for YOL055C (THI20) identifies the yeast protein
    as SGD S000005416. This establishes the reference identity independently of strain
    and tag.
  accessed_at: '2026-12-28T08:23:46.811087Z'
- evidence_id: thi20-salvage-hydrolysis-annotation
  kind: authority
  reference: UniProtKB:Q08224
  locator: '#/comments/3/reaction, #/comments/3/physiologicalReactions/0'
  snapshot_sha256: 3178d3d4f89cbee492731eafe75838e425531e564628a9210a6e1643e41b91ca
  support: supports
  summary: Q08224 lists thiamine and water as substrates and the thiazole alcohol,
    hydroxymethylpyrimidine and a proton as products. The direction is Rhea 17510,
    with evidence from Haas et al.
  accessed_at: '2026-12-28T08:23:46.811118Z'
- evidence_id: thi20-salvage-extracts
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 270, Table 3, untransformed rows and footnotes, and
    Results on extract activity.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: Without thiamine supplementation, thiamine loss was 4.8 in BY4741, 0.46
    in thi20Δ, 3.0 in thi21Δ, 4.4 in thi22Δ and 4.7 in pet18Δ. Values are means of
    two experiments in nmol per mg per hour. The thi20Δ extract retained a small signal.
  accessed_at: '2026-12-28T08:23:46.811140Z'
- evidence_id: thi20-salvage-c-terminal
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 270, Table 3, last four rows and footnote.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: In thi20Δ extracts, thiamine disappearance averaged 0.61 with vector alone,
    2.6 with full-length Thi20, 0.55 with residues 1–302 and 1.6 with residues 300–551,
    in nmol per mg per hour. These assays measured substrate loss.
  accessed_at: '2026-12-28T08:23:46.811164Z'
- evidence_id: thi20-salvage-thiazole
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 269, Enzyme assay, and p. 271, catalytic properties,
    first two paragraphs.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: The partially purified Thi20 fraction released 78.3 nmol hydroxyethylthiazole
    (HET) per mg per minute from thiamine. The Thi21 fraction gave about one tenth
    of that signal. This comparison alone cannot assign residual extract activity
    to a particular protein.
  accessed_at: '2026-12-28T08:23:46.811185Z'
- evidence_id: thi20-salvage-time-course
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 271, catalytic properties, paragraph on time dependence
    and Fig. 3 legend.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: HET formation was linear for at most the first minute. The authors caution
    that HMP produced during the five-minute assay could already inhibit thiamine
    hydrolysis.
  accessed_at: '2026-12-28T08:23:46.811210Z'
- evidence_id: thi20-salvage-conflicting-account
  kind: primary_source
  reference: PMID:21904031
  locator: Introduction, paragraph on the distribution of TenA, sentence citing Haas
    and Onozuka. Compare §3.1.
  snapshot_sha256: af834fc5c756770967b186cf495449dae4a4089174602ed3a8a84204afb98970
  support: supports
  summary: One introductory sentence assigns hydrolysis to the N terminus and names
    a formylamino compound. Those details conflict with the domain order in the structural
    results and with the fragment and substrate tests of Onozuka et al.
  accessed_at: '2026-12-28T08:23:46.811286Z'
- evidence_id: thi20-salvage-thiamine-in
  kind: database
  reference: RHEA:17509
  locator: Rhea RDF, 17510/rh:substrates → 17509_L/rh:contains1 → Participant_17509_compound_4164/rh:compound
    → Compound_4164.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 17510 assigns thiamine(1+) (CHEBI:18385) to the substrates with coefficient
    1.
  accessed_at: '2026-12-28T08:23:46.815021Z'
- evidence_id: thi20-salvage-het-out
  kind: database
  reference: RHEA:17509
  locator: Rhea RDF, 17510/rh:products → 17509_R/rh:contains1 → Participant_17509_compound_1006/rh:compound
    → Compound_1006.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 17510 assigns 5-(2-hydroxyethyl)-4-methylthiazole (CHEBI:17957) to
    the products with coefficient 1.
  accessed_at: '2026-12-28T08:23:46.818257Z'
- evidence_id: thi20-salvage-hmp-out
  kind: database
  reference: RHEA:17509
  locator: Rhea RDF, 17510/rh:products → 17509_R/rh:contains1 → Participant_17509_compound_2080/rh:compound
    → Compound_2080.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 17510 assigns 4-amino-5-hydroxymethyl-2-methylpyrimidine (CHEBI:16892)
    to the products with coefficient 1.
  accessed_at: '2026-12-28T08:23:46.821463Z'
- evidence_id: thi20-salvage-substrate-identity
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 273, Results preceding the Fig. 6a comparison.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: The authors identify aminomethylpyrimidine as 5-aminomethyl-2-methyl-4-aminopyrimidine.
    The corresponding ammonium form supplies the substrate identity in the balanced
    reaction.
  accessed_at: '2026-12-28T08:23:46.821513Z'
- evidence_id: thi20-salvage-amino-charge
  kind: database
  reference: CHEBI:63416
  locator: 'ChEBI 255, #/entries/CHEBI:63416, rdfs:label, chemrof:generalized_empirical_formula
    and chemrof:charge.'
  snapshot_sha256: b1e5345b90ae4437de16b0f46c51a1c66f90a1da4e9453b64839b44e6592770d
  support: supports
  summary: ChEBI assigns CHEBI:63416 to 4-amino-5-ammoniomethyl-2-methylpyrimidine,
    formula C6H11N4 and charge 1.
  accessed_at: '2026-12-28T08:23:46.821947Z'
- evidence_id: thi20-salvage-amino-in
  kind: database
  reference: RHEA:31799
  locator: Rhea RDF, 31800/rh:substrates → 31799_L/rh:contains1 → Participant_31799_compound_6957/rh:compound
    → Compound_6957.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 31800 assigns 4-amino-5-ammoniomethyl-2-methylpyrimidine (CHEBI:63416)
    to the substrates with coefficient 1.
  accessed_at: '2026-12-28T08:23:46.825169Z'
- evidence_id: thi20-salvage-amino-hmp-out
  kind: database
  reference: RHEA:31799
  locator: Rhea RDF, 31800/rh:products → 31799_R/rh:contains1 → Participant_31799_compound_2080/rh:compound
    → Compound_2080.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 31800 assigns 4-amino-5-hydroxymethyl-2-methylpyrimidine (CHEBI:16892)
    to the products with coefficient 1.
  accessed_at: '2026-12-28T08:23:46.828413Z'
- evidence_id: thi20-salvage-thiamine-charge
  kind: database
  reference: CHEBI:18385
  locator: 'ChEBI 255, #/entries/CHEBI:18385, rdfs:label, chemrof:generalized_empirical_formula
    and chemrof:charge.'
  snapshot_sha256: b1e5345b90ae4437de16b0f46c51a1c66f90a1da4e9453b64839b44e6592770d
  support: supports
  summary: ChEBI assigns CHEBI:18385 to thiamine(1+), formula C12H17N4OS and charge
    1.
  accessed_at: '2026-12-28T08:23:46.828480Z'
- evidence_id: thi20-salvage-water-in
  kind: database
  reference: RHEA:17509
  locator: Rhea RDF, 17510/rh:substrates → 17509_L/rh:contains1 → Participant_17509_compound_1283/rh:compound
    → Compound_1283.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 17510 assigns water (CHEBI:15377) to the substrates with coefficient
    1.
  accessed_at: '2026-12-28T08:23:46.831682Z'
- evidence_id: thi20-salvage-water-charge
  kind: database
  reference: CHEBI:15377
  locator: 'ChEBI 255, #/entries/CHEBI:15377, rdfs:label, chemrof:generalized_empirical_formula
    and chemrof:charge.'
  snapshot_sha256: b1e5345b90ae4437de16b0f46c51a1c66f90a1da4e9453b64839b44e6592770d
  support: supports
  summary: ChEBI assigns CHEBI:15377 to water, formula H2O and charge 0.
  accessed_at: '2026-12-28T08:23:46.831748Z'
- evidence_id: thi20-salvage-hmp-charge
  kind: database
  reference: CHEBI:16892
  locator: 'ChEBI 255, #/entries/CHEBI:16892, rdfs:label, chemrof:generalized_empirical_formula
    and chemrof:charge.'
  snapshot_sha256: b1e5345b90ae4437de16b0f46c51a1c66f90a1da4e9453b64839b44e6592770d
  support: supports
  summary: ChEBI assigns CHEBI:16892 to 4-amino-5-hydroxymethyl-2-methylpyrimidine,
    formula C6H9N3O and charge 0.
  accessed_at: '2026-12-28T08:23:46.831789Z'
- evidence_id: thi20-salvage-inhibition
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 271, Fig. 3 caption and associated Results, HMP and
    HMP phosphate comparisons.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: The authors report 98% inhibition at equal HMP and thiamine concentrations
    and 44% inhibition at one HMP per 100 thiamine molecules. HMP phosphate showed
    no inhibitory effect. The assay followed HET release from thiamine.
  accessed_at: '2026-12-28T08:23:46.831818Z'
- evidence_id: thi20-salvage-het-charge
  kind: database
  reference: CHEBI:17957
  locator: 'ChEBI 255, #/entries/CHEBI:17957, rdfs:label, chemrof:generalized_empirical_formula
    and chemrof:charge.'
  snapshot_sha256: b1e5345b90ae4437de16b0f46c51a1c66f90a1da4e9453b64839b44e6592770d
  support: supports
  summary: ChEBI assigns CHEBI:17957 to 5-(2-hydroxyethyl)-4-methylthiazole, formula
    C6H9NOS and charge 0.
  accessed_at: '2026-12-28T08:23:46.831856Z'
- evidence_id: thi20-salvage-proton-out
  kind: database
  reference: RHEA:17509
  locator: Rhea RDF, 17510/rh:products → 17509_R/rh:contains1 → Participant_17509_compound_3249/rh:compound
    → Compound_3249.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 17510 assigns hydron (CHEBI:15378) to the products with coefficient
    1.
  accessed_at: '2026-12-28T08:23:46.835061Z'
- evidence_id: thi20-salvage-proton-charge
  kind: database
  reference: CHEBI:15378
  locator: 'ChEBI 255, #/entries/CHEBI:15378, rdfs:label, chemrof:generalized_empirical_formula
    and chemrof:charge.'
  snapshot_sha256: b1e5345b90ae4437de16b0f46c51a1c66f90a1da4e9453b64839b44e6592770d
  support: supports
  summary: ChEBI assigns CHEBI:15378 to hydron, formula H and charge 1.
  accessed_at: '2026-12-28T08:23:46.835123Z'
- evidence_id: thi20-salvage-amino-water-in
  kind: database
  reference: RHEA:31799
  locator: Rhea RDF, 31800/rh:substrates → 31799_L/rh:contains1 → Participant_31799_compound_1283/rh:compound
    → Compound_1283.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 31800 assigns water (CHEBI:15377) to the substrates with coefficient
    1.
  accessed_at: '2026-12-28T08:23:46.838435Z'
- evidence_id: thi20-salvage-ammonium-out
  kind: database
  reference: RHEA:31799
  locator: Rhea RDF, 31800/rh:products → 31799_R/rh:contains1 → Participant_31799_compound_1012/rh:compound
    → Compound_1012.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 31800 assigns ammonium (CHEBI:28938) to the products with coefficient
    1.
  accessed_at: '2026-12-28T08:23:46.841747Z'
- evidence_id: thi20-salvage-ammonium-charge
  kind: database
  reference: CHEBI:28938
  locator: 'ChEBI 255, #/entries/CHEBI:28938, rdfs:label, chemrof:generalized_empirical_formula
    and chemrof:charge.'
  snapshot_sha256: b1e5345b90ae4437de16b0f46c51a1c66f90a1da4e9453b64839b44e6592770d
  support: supports
  summary: ChEBI assigns CHEBI:28938 to ammonium, formula H4N and charge 1.
  accessed_at: '2026-12-28T08:23:46.841805Z'
- evidence_id: thi20-salvage-mgatp
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 271, Fig. 3 legend and accompanying Results, MgATP comparison.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: Adding ATP with magnesium increased the HET signal. The authors propose
    that phosphorylation removes inhibitory HMP. This assay did not track transfer
    of the released HMP between domains.
  accessed_at: '2026-12-28T08:23:46.841833Z'
- evidence_id: thi20-salvage-het-sources
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 273, Fig. 6b legend and Results.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: The thiamine arm contained added HET even though hydrolysis can release
    this compound. The endpoint cannot distinguish supplied HET from HET newly released
    by Thi20.
  accessed_at: '2026-12-28T08:23:46.841857Z'
- evidence_id: thi20-salvage-alternative-substrate
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 271, Fig. 3 caption and p. 273, final Results paragraph.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: Aminomethylpyrimidine also depressed HET release from thiamine to a similar
    extent as HMP. The comparison did not provide a binding constant or identify the
    kinetic mechanism.
  accessed_at: '2026-12-28T08:23:46.841880Z'
- evidence_id: thi20-salvage-extract-response
  kind: primary_source
  reference: PMID:18028398
  locator: Onozuka et al., p. 270, Table 3, wild-type rows and footnotes.
  snapshot_sha256: e4aa37ff2ce7fb2cd9c609b77224c103f4c0a66a0a2dde5beeb8218a466cdc2d
  support: supports
  summary: The BY4741 extract lost 4.8 nmol thiamine per mg per hour after growth
    without the vitamin and 0.52 after growth with it. Each mean represents two experiments.
    This comparison measures extract capacity after growth.
  accessed_at: '2026-12-28T08:23:46.841906Z'
- evidence_id: thi20-salvage-directions
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: Rhea 142 directions, rows for 17509, 31799, 23096 and 24212.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: The left-to-right reactions are 17510, 31800, 23097 and 24213. The two
    product sets match the kinase inputs through the corresponding ChEBI identifiers.
    The direction file alone has no enzyme or organism assignment.
  accessed_at: '2026-12-28T08:23:46.842510Z'
- evidence_id: thi20-salvage-abstract
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18028398+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: 'Europe PMC MED 18028398, #/resultList/result/0/abstractText.'
  snapshot_sha256: bee42928283318585de49c421de19ef1b0351730da9d91e24f78ad951649b587
  support: supports
  summary: The abstract describes exclusive THI20 attribution and immediate HMP phosphorylation.
    The residual extract signal, lower Thi21 fraction activity and indirect MgATP
    comparison in the Results support a narrower reading.
  accessed_at: '2026-12-28T08:23:46.842699Z'
- evidence_id: thi5-family-limit
  kind: primary_source
  reference: PMID:12777485
  locator: Figure 8a–d and accompanying text on p. 1457. Compare BY4705, S288C and
    RWY15 with the description of RWY11–RWY14.
  summary: Without thiamine, growth was poor anaerobically even in strains with intact
    family genes. HMP restored growth and HET did not. The authors report that the
    triple mutants behaved like BY4705 under these conditions. The figure displays
    the parental strains and RWY15.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-probe
  kind: primary_source
  reference: PMID:12777485
  locator: Page 1456, regulation of THI5 family expression and Table 5 footnote.
  summary: The THI5 probe hybridizes to transcripts from all four genes. The authors
    normalized the late exponential phase signal to ACT1 and compared each strain
    with its own unsupplemented control. BY4705 gives a pooled family signal.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-rescue
  kind: primary_source
  reference: PMID:23048037
  locator: Results, PLP recognition and complementation, Figure 3C–D. See Experimental
    Procedures for the pBG1805-ORF YFL058W plasmid.
  summary: In RWY16, which lacks all four family genes, plasmid-borne wild-type THI5
    restored growth without thiamine. Individual alanine substitutions at Asn11, Trp12,
    Lys62 or His66 abolished rescue. The Gln164 control variant retained rescue.
  snapshot_sha256: b94787824aaa7f8062d7ca208721cd3bef374442cc019f36a3c8d74371db0950
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-plp
  kind: primary_source
  reference: PMID:23048037
  locator: Results, Figure 3A–D and discussion of PLP binding. Compare the tests of
    the crystallization variants reported after Figure 3D.
  summary: The structures place PLP in covalent contact with Lys62. The authors report
    that the two variants used for crystallization supported growth in the complementation
    assay. They measured growth separately from the structural analysis.
  snapshot_sha256: b94787824aaa7f8062d7ca208721cd3bef374442cc019f36a3c8d74371db0950
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-crystal
  kind: database
  reference: DOI:10.2210/pdb4h6d/pdb
  locator: 4H6D mmCIF, _entity_src_gen.pdbx_gene_src_gene, _entity_poly and _struct_conn
    records covale1–covale4. Compare the polymer with UniProtKB P43534.
  summary: The deposited THI5 construct from YFL058W has E101K, D102S and Q317T plus
    six C-terminal histidines. The model links Lys62 NZ to PLP C4A in author chains
    A, B, E and H.
  snapshot_sha256: 96efe504823d067ef1e9b267ef5818baa68f1465cccdbd093b77f7c386f073f1
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-seq
  kind: database
  reference: UniProtKB:P43534
  locator: Reviewed S288C sequence.value in P43534 version 159 compared with Q07748
    version 136. Positions count from the initial methionine.
  summary: Thi5 and Thi13 both contain Lys62 and His66. Their 340-residue reference
    sequences differ at position 37, with methionine in Thi5 and isoleucine in Thi13.
  snapshot_sha256: 554d4d60fac2edd2df0d307c900413df8a71b0b332bbff977f46277310b9df8b
  support: context_only
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-atlas
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Pages D726–D727, Introduction and localization categories. Compare the
    GFP collection description and the below-threshold designation.
  summary: The atlas tracked C-terminal GFP fusions expressed from the corresponding
    natural promoters. The authors distinguished signal below the scoring threshold
    from an assigned cellular location.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi5gene
  kind: database
  reference: Entrez:850486
  locator: NCBI Gene XML, Gene-track_geneid and Gene-ref locus, locus-tag and SGD
    Dbtag.
  summary: S288C Gene 850486 identifies THI5 at YFL058W and links to SGD S000001836.
  snapshot_sha256: 40b9b98aabf6f061b6ec55f48763b8b7e3195aa9e472e37c9eaa0421005008bf
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi5protein
  kind: database
  reference: UniProtKB:P43534
  locator: UniProtKB P43534 version 159, genes[0], uniProtKBCrossReferences[17, 20]
    and sequence.length.
  summary: The reviewed 340-residue S288C Thi5 entry links THI5 at YFL058W to GeneID
    850486 and SGD S000001836.
  snapshot_sha256: 554d4d60fac2edd2df0d307c900413df8a71b0b332bbff977f46277310b9df8b
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi5growth
  kind: primary_source
  reference: PMID:12777485
  locator: Table 1, p. 1448, and Figure 7a–c, p. 1455. Compare the RWY13, BY4705 and
    RWY15 rows.
  summary: Only THI5 remains intact in the family in RWY13. With pyridoxine and no
    thiamine, RWY13 grew comparably to BY4705. RWY15, with all four genes disrupted,
    grew poorly. Adding HMP restored RWY15 growth.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi5rna
  kind: primary_source
  reference: PMID:12777485
  locator: Tables 1 and 5, pp. 1448 and 1456, RWY13 column. Compare single supplements
    and the HMP plus HET row.
  summary: In RWY13, with only THI5 intact in this family, the relative RNA signal
    was 100 without supplementation, 5 with thiamine, 21 with HMP, 98 with HET and
    4 with both precursors.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi5gfp
  kind: database
  reference: PMID:24150937
  locator: Sheet1 row 3667, columns A, B, D, F, K, P, U, V and AA. Compare the column
    headings in row 1.
  summary: The YFL058W reporter row names THI5 and gives a control median of 17.67.
    All six localization columns assign the fusion to the cytosol, including the untreated
    control.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi11gene
  kind: database
  reference: Entrez:853621
  locator: NCBI Gene XML, Gene-track_geneid and Gene-ref locus, locus-tag and SGD
    Dbtag.
  summary: S288C Gene 853621 identifies THI11 at YJR156C and links to SGD S000003917.
  snapshot_sha256: 85c9b4064821e0db4559eab4b3de59f360827282056802652aad4b6e66c47623
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi11protein
  kind: database
  reference: UniProtKB:P47183
  locator: UniProtKB P47183 version 150, genes[0], uniProtKBCrossReferences[12, 15]
    and sequence.length.
  summary: The reviewed 340-residue S288C Thi11 entry links THI11 at YJR156C to GeneID
    853621 and SGD S000003917.
  snapshot_sha256: 967cad714cd796b408763a313946c112833bc5d76edb625d87fbda91c08dbc9c
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi11growth
  kind: primary_source
  reference: PMID:12777485
  locator: Table 1, p. 1448, and Figure 7a–c, p. 1455. Compare the RWY12, BY4705 and
    RWY15 rows.
  summary: Only THI11 remains intact in the family in RWY12. With pyridoxine and no
    thiamine, RWY12 grew comparably to BY4705. RWY15, with all four genes disrupted,
    grew poorly. Adding HMP restored RWY15 growth.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi11rna
  kind: primary_source
  reference: PMID:12777485
  locator: Tables 1 and 5, pp. 1448 and 1456, RWY12 column. Compare single supplements
    and the HMP plus HET row.
  summary: In RWY12, with only THI11 intact in this family, the relative RNA signal
    was 100 without supplementation, 4 with thiamine, 8 with HMP, 82 with HET and
    6 with both precursors.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi11gfp
  kind: database
  reference: PMID:24150937
  locator: Sheet1 row 4174, columns A, B, D, F, K, P, U, V and AA. Compare the column
    headings in row 1.
  summary: The YJR156C reporter row names THI11 and gives a control median of 16.14.
    The control, Pup2-DAmP and MA3 columns read below threshold. DTT, hydrogen peroxide
    and starvation each gave a cytosolic assignment.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: context_only
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi12gene
  kind: database
  reference: Entrez:855384
  locator: NCBI Gene XML, Gene-track_geneid and Gene-ref locus, locus-tag and SGD
    Dbtag.
  summary: S288C Gene 855384 identifies THI12 at YNL332W and links to SGD S000005276.
  snapshot_sha256: 1288b3c38df3e1a521db6f5f6d9c45d4787a349a695aeb7081ae5bab69d8c673
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi12protein
  kind: database
  reference: UniProtKB:P42883
  locator: UniProtKB P42883 version 138, genes[0], uniProtKBCrossReferences[13, 16]
    and sequence.length.
  summary: The reviewed 340-residue S288C Thi12 entry links THI12 at YNL332W to GeneID
    855384 and SGD S000005276.
  snapshot_sha256: 5ea06504600f31191a33b159016f96e1fec0792baa412d0072a580fd7a46491b
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi12growth
  kind: primary_source
  reference: PMID:12777485
  locator: Table 1, p. 1448, and Figure 7a–c, p. 1455. Compare the RWY14, BY4705 and
    RWY15 rows.
  summary: Only THI12 remains intact in the family in RWY14. With pyridoxine and no
    thiamine, RWY14 grew comparably to BY4705. RWY15, with all four genes disrupted,
    grew poorly. Adding HMP restored RWY15 growth.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi12rna
  kind: primary_source
  reference: PMID:12777485
  locator: Tables 1 and 5, pp. 1448 and 1456, RWY14 column. Compare single supplements
    and the HMP plus HET row.
  summary: In RWY14, with only THI12 intact in this family, the relative RNA signal
    was 100 without supplementation, 4 with thiamine, 21 with HMP, 82 with HET and
    2 with both precursors.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-thi12gfp
  kind: database
  reference: PMID:24150937
  locator: Sheet1 row 3160, columns A, B, D, F, K, P, U, V and AA. Compare the column
    headings in row 1.
  summary: The YNL332W reporter row names THI12 and gives a control median of 18.49.
    All six localization columns assign the fusion to the cytosol, including the untreated
    control.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi5-family-strain-survey
  kind: primary_source
  reference: PMID:37930115
  locator: Europe PMC MED record, abstractText. Compare DOI 10.1002/yea.3906, final
    paragraphs of the Introduction and section 2.1. The checksum covers the indexed
    record.
  summary: The authors compared intracellular and extracellular vitamin measurements
    in 48 yeast strains, then compared an ancestral strain with three evolved derivatives.
    These measurements concern vitamin production. They do not establish which phosphatase
    hydrolyzes TMP in living yeast.
  snapshot_sha256: a7d3d55f80db518f93dcc1763237abf85b4d8907842dafb63e0672a555765a90
  support: context_only
  accessed_at: '2026-12-28T11:31:33.031235Z'
- evidence_id: thi-pool-method
  kind: primary_source
  reference: PMID:41330938
  locator: Results, Figure 1a and the opening paragraph on steady-state maps. Methods,
    yeast strains, sample preparation and estimation of cytosolic pools.
  summary: The authors fractionated unperturbed S. cerevisiae SSY122, a W303 strain.
    They collected six maps in pairs on three days. Cytosolic recovery is the share
    of the protein in the final supernatant after weighting all seven fractions by
    protein yield.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-limits
  kind: primary_source
  reference: PMID:41330938
  locator: Results, steady-state maps, paragraph introducing Supplementary Data 1b
    and Supplementary Figure 1. Methods, cytosolic pool calculations.
  summary: Soluble contents released from organelles and small vesicles can enter
    the cytosol fraction. Some nuclear proteins also appear there after disruption
    of nuclei. Recovery in a fraction does not identify the site of a reaction.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: context_only
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-pair1
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, sheet B, rows 2301 and 795, columns A–G and M.
  summary: Thi6 and Cto1 both partitioned predominantly into the cytosol fraction.
    The measurements track the proteins separately. They do not show that Cto1 receives
    the TMP formed by Thi6.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: context_only
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-pair2
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, sheet B, rows 795 and 1319, columns A–G and M.
  summary: The cytosol fraction contained most of both Cto1 and Thi80. The data do
    not distinguish thiamine released from TMP from thiamine taken up by the cells.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: context_only
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-cto1id
  kind: database
  reference: UniProtKB:P25616
  locator: Reviewed S288C entry, genes[0], uniProtKBCrossReferences[17] and primaryAccession.
  summary: P25616 identifies CTO1 (YCR015C) and links it to SGD:S000000608. This S288C
    entry anchors the identity used for the SSY122 comparison.
  snapshot_sha256: 366b0c009f2054efea7bf909452b9d54b5191eab982548390046d306b68ce092
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-cto1pool
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, sheet B, row 795, A–G and M. Supplementary Data 3,
    MC split, row 4237, B–H, O–S and X.
  summary: Across six SSY122 maps the mean cytosolic recovery of Cto1 (P25616) was
    98.64% with SD 2.45 percentage points. The MC split sheet reports the same mean
    and distinguishes the standard deviation from the standard error.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-cto1raw
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt,
    row 894 including the header. Compare Supplementary Data 3, MC split, row 4237.
  summary: The group for P25616 contains one protein with 8 unique peptides. The cytosol
    fraction has a positive label-free intensity in all six maps. The gene field is
    blank. The FASTA header identifies CTO1_YEAST, and MC split links P25616 to YCR015C.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-thi80id
  kind: database
  reference: UniProtKB:P35202
  locator: Reviewed S288C entry, genes[0] and uniProtKBCrossReferences, zero-based
    indices 22 and 39.
  summary: P35202 identifies THI80 (YOR143C) and links it to SGD:S000005669. The cytosol
    annotation is inferred from ancestry.
  snapshot_sha256: ffd98187b0eebf3b4e57c5430dd5057ea9e2350f48a747d128ec74fcb2895381
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-thi80pool
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, sheet B, row 1319, A–G and M. Supplementary Data
    3, MC split, row 1348, B–H, O–S and X.
  summary: Across six SSY122 maps the mean cytosolic recovery of Thi80 (P35202) was
    97.32% with SD 1.03 percentage points. The MC split sheet reports the same mean
    and distinguishes the standard deviation from the standard error.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-thi80raw
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt,
    row 1426 including the header. Compare Supplementary Data 3, MC split, row 1348.
  summary: The group for P35202 contains one protein with 18 unique peptides. The
    cytosol fraction has a positive label-free intensity in all six maps.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-thi6id
  kind: database
  reference: UniProtKB:P41835
  locator: Reviewed S288C entry, genes[0] and uniProtKBCrossReferences, zero-based
    indices 18 and 34.
  summary: P41835 identifies THI6 (YPL214C) and links it to SGD:S000006135. The cytosol
    annotation carries direct assay evidence from SGD.
  snapshot_sha256: 5dc678fa1c75c489a2d462f7e73ebad79b2281fe674a4303257f7c22a7a67d85
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-thi6pool
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, sheet B, row 2301, A–G and M. Supplementary Data
    3, MC split, row 1652, B–H, O–S and X.
  summary: Across six SSY122 maps the mean cytosolic recovery of Thi6 (P41835) was
    100% with SD 0 in this dataset. The MC split sheet reports the same mean and distinguishes
    the standard deviation from the standard error.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-thi6raw
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt,
    row 2422 including the header. Compare Supplementary Data 3, MC split, row 1652.
  summary: The group for P41835 contains one protein with 7 unique peptides. The cytosol
    fraction has a positive label-free intensity in all six maps.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-thi20id
  kind: database
  reference: UniProtKB:Q08224
  locator: Reviewed S288C entry, genes[0] and uniProtKBCrossReferences, zero-based
    indices 20 and 39.
  summary: Q08224 identifies THI20 (YOL055C) and links it to SGD:S000005416. The cytosol
    annotation carries direct assay evidence from SGD.
  snapshot_sha256: 3178d3d4f89cbee492731eafe75838e425531e564628a9210a6e1643e41b91ca
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-thi20pool
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, sheet B, row 3852, A–G and M. Supplementary Data
    3, MC split, row 1660, B–H, O–S and X.
  summary: Across six SSY122 maps the mean cytosolic recovery of Thi20 (Q08224) was
    100% with SD 0 in this dataset. The MC split sheet reports the same mean and distinguishes
    the standard deviation from the standard error.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-thi20raw
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt,
    row 4023 including the header. Compare Supplementary Data 3, MC split, row 1660.
  summary: The group for Q08224 contains one protein with 12 unique peptides. The
    cytosol fraction has a positive label-free intensity in all six maps.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: supports
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-nuclear
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, sheet B, rows 3772 and 1172, columns A–G and M. Compare
    the warning about nuclear disruption in Results.
  summary: Thi3 and Pdc2 both have a nuclear reference label. The cytosolic estimates
    were 100% across five measured maps for Thi3 and 61.66% with SD 8.17 percentage
    points across six maps for Pdc2. The authors describe disruption of nuclei during
    preparation. These estimates cannot establish relocation in living cells.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: context_only
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-groups
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 3, MC split, B–H and O–S, rows 1587–1590 and 3888. Compare
    Supplementary Data 1, sheet B, rows 695 and 3605.
  summary: Four separate phosphatase gene rows repeat the same protein group and recovery.
    Row 3888 lists THI7 and the unique ID Q05998. Its Protein IDs and Majority protein
    IDs columns both contain Q05998 and Q08579. The per-gene labels do not establish
    separate recoveries for these proteins.
  snapshot_sha256: 95f0a55f7e759e5f0ab46c3e99b8eb2c1f72bf9081db6542177c54b139a2bc0b
  support: context_only
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-raw-groups
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt,
    rows 791, 3769, 3940 and 1276 including the header. Protein IDs, Number of proteins
    and Peptide counts (unique).
  summary: The phosphatase group contains four accessions and the transporter group
    contains two. The single-accession groups for Thi3 and Pdc2 have one and 22 unique
    peptides respectively. Identification alone cannot resolve the compartment occupied
    before lysis.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: context_only
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-tpc1
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, sheet B, row 2835, columns A–G and M. Compare Supplementary
    Data 3, MC split, row 2748.
  summary: The mitochondrial reference protein Tpc1 has zero estimated cytosolic recovery
    across six maps. This comparison shows the range of the fraction estimates. It
    cannot identify the enzyme that supplies thiamine to Thi80.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: context_only
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: thi-pool-signals
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt,
    rows 894, 1426, 2422 and 4023 including the header. All seven LFQ intensity columns
    for each of maps 1–6.
  summary: Thi6 and Thi20 had positive intensities only in the cytosol fraction. Cto1
    also gave a 3k pellet signal in maps 1 and 6. Thi80 had a pellet signal in all
    six maps. The reported pool estimates weight the fractions by protein yield. Presence
    or absence of a signal alone does not quantify recovery.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: context_only
  accessed_at: '2026-12-28T14:34:11.807518Z'
- evidence_id: tracer-b6
  reference: CHEBI:16709
  kind: database
  locator: '#/entries/CHEBI:16709, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula.'
  summary: Pyridoxine has formula C8H11NO3 and charge zero. The entry also lists Pyridoxol
    as a related synonym. This identifier describes the unlabeled parent of the vitamin
    B6 tracers.
  snapshot_sha256: bb35d6bbe5f75604d2278a988a6ff2987b514014b3f908a00e236adc6de1fb4b
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-his
  reference: CHEBI:57595
  kind: database
  locator: '#/entries/CHEBI:57595, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula.'
  summary: The free L-histidine zwitterion has formula C6H9N3O2 and net charge zero.
    It represents the parent compound for the L-histidine feeding experiments. The
    spectra do not determine its protonation state.
  snapshot_sha256: bb35d6bbe5f75604d2278a988a6ff2987b514014b3f908a00e236adc6de1fb4b
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-gly
  reference: CHEBI:57305
  kind: database
  locator: '#/entries/CHEBI:57305, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula.'
  summary: The glycine zwitterion has formula C2H5NO2 and contains one nitrogen atom.
    The isotope experiment traces nitrogen. The choice of ionic form follows the reaction
    model.
  snapshot_sha256: bb35d6bbe5f75604d2278a988a6ff2987b514014b3f908a00e236adc6de1fb4b
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-plp
  reference: CHEBI:143915
  kind: database
  locator: '#/entries/CHEBI:143915, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula.'
  summary: The lysine residue linked to pyridoxal phosphate has formula C14H18N3O6P
    and charge −2. This entry represents the proposed protein site. Pyridoxine supplied
    to the cells has a separate identifier.
  snapshot_sha256: bb35d6bbe5f75604d2278a988a6ff2987b514014b3f908a00e236adc6de1fb4b
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-residue
  reference: CHEBI:29979
  kind: database
  locator: '#/entries/CHEBI:29979, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula.'
  summary: The L-histidine residue has formula C6H7N3O. This is the protein constituent
    in the enzyme model. The histidine supplied in the culture medium is a separate
    chemical species.
  snapshot_sha256: bb35d6bbe5f75604d2278a988a6ff2987b514014b3f908a00e236adc6de1fb4b
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-product
  reference: CHEBI:58354
  kind: database
  locator: '#/entries/CHEBI:58354, rdfs:label, chemrof:charge and chemrof:generalized_empirical_formula.'
  summary: The modeled HMP phosphate has formula C6H8N3O4P and charge −2. Its phosphate
    distinguishes this compound from the pyrimidine derivatives analyzed after isolation
    of thiamine.
  snapshot_sha256: bb35d6bbe5f75604d2278a988a6ff2987b514014b3f908a00e236adc6de1fb4b
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-competition
  reference: PMID:8220238
  kind: primary_source
  locator: 'Europe PMC MED 8220238, #/resultList/result/0/abstractText.'
  summary: Pyridoxine reduced incorporation of nitrogen from ¹⁵N-labeled ammonium
    chloride into the thiamine pyrimidine. The amino acids, nucleic acid bases and
    glucosamine tested did not give this response. This is an isotope dilution experiment.
  snapshot_sha256: 3535576b57cb9ee9b588c3eb552d7f476e93c15325f81ed3b55605f411e3dc83
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-b6-n
  reference: PMID:7981664
  kind: primary_source
  locator: 'Europe PMC MED 7981664, #/resultList/result/0/abstractText.'
  summary: The authors traced pyridoxine nitrogen to N1 of the thiamine pyrimidine
    and the carbon of its 2′-methyl group to C2′. They inferred the C2 assignment
    from the positional data and structural similarity.
  snapshot_sha256: 89f2fbc5004f7fb6a5ac41b12338ad0fcb9677dda0b76a5bb4bd51513474cbc9
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-b6-c
  reference: PMID:8528151
  kind: primary_source
  locator: 'Europe PMC MED 8528151, #/resultList/result/0/abstractText.'
  summary: Labeled pyridoxine contributed carbon at C6 and hydrogen at the 5′ position
    to the corresponding positions of the thiamine pyrimidine. The authors combined
    these observations with earlier tracers to infer transfer of a six-atom unit.
  snapshot_sha256: d2a44576093d68c646c1558899c32a37eeda96e2ef888ea399ef7d04c43065bf
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-his-n
  reference: PMID:2643995
  kind: primary_source
  locator: 'Europe PMC MED 2643995, #/resultList/result/0/abstractText.'
  summary: The two ring nitrogens of DL-[1,3-¹⁵N₂]histidine entered the pyrimidine
    at N3 and the amino group on C4. The authors used a separate aspartate tracer
    to assign the individual positions. Label from the α-amino nitrogen of DL-histidine
    was absent.
  snapshot_sha256: 9d9be8af9af3b0cbb2b151f3d6986aaaad7a5c60c1330825bb68abcbae00eb3b
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-his-c
  reference: PMID:2643995
  kind: primary_source
  locator: 'Europe PMC MED 2643995, #/resultList/result/0/abstractText.'
  summary: Carbon from L-[2-¹⁴C]histidine entered the thiamine pyrimidine. The authors
    assigned histidine C2 to pyrimidine C4. This feeding experiment does not identify
    the chemical state of histidine at the catalytic step.
  snapshot_sha256: 9d9be8af9af3b0cbb2b151f3d6986aaaad7a5c60c1330825bb68abcbae00eb3b
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-nmr
  reference: PMID:14570482
  kind: primary_source
  locator: 'Europe PMC MED 14570482, #/resultList/result/0/abstractText.'
  summary: The yeast NMR study attributes a five-carbon, one-nitrogen unit to pyridoxol
    and a nitrogen–carbon–nitrogen unit to L-histidine. The abstract proposes urocanic
    acid as an intermediate. It gives no strain-specific assignment for that proposed
    step.
  snapshot_sha256: 9413b7aaa9e7f947b0880c0e3ced9ed6bfa399fbd7f33655fc764c9b8be1892a
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: context_only
- evidence_id: tracer-aerobic
  reference: PMID:18388401
  kind: primary_source
  locator: Page 8, Growth conditions and Isolation, degradation of thiamin and analysis
    of the pyrimidine moiety.
  summary: The aerobic study used S. cerevisiae IFO 1234. The authors dephosphorylated
    extracted thiamine phosphates with Taka-diastase, purified thiamine and analyzed
    a pyrimidine derivative by GC-MS. This measurement does not distinguish the original
    phosphate forms.
  snapshot_sha256: 5a1f80a5f06784051fd2fa7b9f0d64e988df52628887f954025a3fd36032eafd
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: context_only
- evidence_id: tracer-map
  reference: PMID:18388401
  kind: primary_source
  locator: Figure 1, page 8, shading on the histidine, pyridoxine and eukaryotic pyrimidine
    structures. Compare page 7.
  summary: The atom map assigns pyrimidine N3, C4 and the amino nitrogen on C4 to
    the histidine ring. The remaining five carbons and N1 trace to pyridoxine. The
    diagram summarizes earlier work and leaves the intervening reactions unspecified.
  snapshot_sha256: 5a1f80a5f06784051fd2fa7b9f0d64e988df52628887f954025a3fd36032eafd
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-vitamers
  reference: PMID:18388401
  kind: primary_source
  locator: Page 10, final paragraph before References.
  summary: The discussion leaves several vitamin B6 derivatives under consideration,
    including pyridoxine phosphate, pyridoxal and pyridoxal phosphate. The positional
    tracers alone do not distinguish the immediate donor.
  snapshot_sha256: 5a1f80a5f06784051fd2fa7b9f0d64e988df52628887f954025a3fd36032eafd
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: context_only
- evidence_id: tracer-ammonium
  reference: PMID:18388401
  kind: primary_source
  locator: Figure 4a–c, page 9, labeled ammonium salts alone or with an unlabeled
    competitor. Compare the m/z 122 fragment in Figure 2.
  summary: With ¹⁵N-ammonium the main pyrimidine fragment was at m/z 125 with or without
    urocanic acid. With unlabeled L-histidine it was at 123. The shift from three
    labeled nitrogens to one supports a contribution of two nitrogens from histidine.
  snapshot_sha256: 5a1f80a5f06784051fd2fa7b9f0d64e988df52628887f954025a3fd36032eafd
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-carbon
  reference: PMID:18388401
  kind: primary_source
  locator: Figures 2 and 5, pages 8–9, spectra and Figure 5 caption. See the accompanying
    fragment assignments on page 9.
  summary: With uniformly ¹³C-labeled L-histidine and unlabeled urocanic acid the
    pyrimidine fragment peaked at m/z 123, one unit above the reference. The authors
    assigned the labeled carbon to C4. Figure 5 shows the mixture, without a separate
    histidine-only panel.
  snapshot_sha256: 5a1f80a5f06784051fd2fa7b9f0d64e988df52628887f954025a3fd36032eafd
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-competitor
  reference: PMID:18388401
  kind: primary_source
  locator: Figure 3a–c, page 9. Results on page 8 and Discussion on pages 9–10.
  summary: With ¹³C-formate the main fragment remained at m/z 123 after addition of
    urocanic acid. The authors contrast formate with the earlier formamide experiment.
    They assumed that urocanic acid could enter IFO 1234. Uptake was not measured
    here.
  snapshot_sha256: 5a1f80a5f06784051fd2fa7b9f0d64e988df52628887f954025a3fd36032eafd
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: context_only
- evidence_id: tracer-workup
  reference: PMID:10706422
  kind: primary_source
  locator: Page 108, Growth Conditions and Isolation and Degradation of Thiamin.
  summary: The anaerobic experiment used S. cerevisiae IFO 1234. Taka-diastase converted
    extracted thiamine phosphates to free thiamine before purification and separate
    analyses of the pyrimidine and thiazole. The procedure does not measure the activity
    of an endogenous phosphatase.
  snapshot_sha256: fd9308b24d9cb2e6d0ea615f53d148c1cfe1507f3b9aef1eda7fa83dc281e2e0
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: context_only
- evidence_id: tracer-oxygen
  reference: PMID:10706422
  kind: primary_source
  locator: Figure 1b and caption, page 109, standard and paired formate and pyridoxine
    panels. Compare References 3 and 4 on page 111.
  summary: The principal pyrimidine ion was at m/z 122 in the standard and both anaerobic
    panels. The aerobic comparisons show m/z 123 for ¹³C-formate and 124 for 5′-dideuterated
    pyridoxine. The caption credits earlier work for the aerobic pyridoxine spectrum.
  snapshot_sha256: fd9308b24d9cb2e6d0ea615f53d148c1cfe1507f3b9aef1eda7fa83dc281e2e0
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-nitrogen
  reference: PMID:10706422
  kind: primary_source
  locator: Figure 2a–b, page 110. Compare the nitrogen-containing fragments and the
    aerobic data attribution in the caption.
  summary: With ¹⁵N-glycine the thiazole derivative showed peaks at m/z 113 and 126
    alongside 112 and 125 in both conditions. The authors attribute the extra mass
    to glycine nitrogen. The aerobic comparison comes from earlier work.
  snapshot_sha256: fd9308b24d9cb2e6d0ea615f53d148c1cfe1507f3b9aef1eda7fa83dc281e2e0
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: supports
- evidence_id: tracer-limit
  reference: PMID:10706422
  kind: primary_source
  locator: Pages 110–111, Results on the thiazole and Discussion on the pyrimidine.
  summary: The authors propose a different anaerobic pyrimidine route and leave its
    precursors open. Detection of glycine nitrogen in the thiazole in both conditions
    cannot identify every step of thiazole processing.
  snapshot_sha256: fd9308b24d9cb2e6d0ea615f53d148c1cfe1507f3b9aef1eda7fa83dc281e2e0
  accessed_at: '2026-12-28T18:09:23.802964Z'
  support: context_only
- reference: PMID:18388401
  kind: primary_source
  locator: Page 8, Methods, Figure 2 caption, structure and Results. Compare Figure
    3a on page 9.
  summary: The caption of Figure 2 names a hydroxypyrimidine. The isolation method
    and Results describe an ethylthiomethyl derivative, consistent with the drawn
    sulfur-containing parent at m/z 183. The m/z 122 comparison concerns the fragment.
    This is not a measurement of intact HMP phosphate.
  snapshot_sha256: 5a1f80a5f06784051fd2fa7b9f0d64e988df52628887f954025a3fd36032eafd
  evidence_id: tracer-check-derivative
  support: context_only
  accessed_at: '2026-12-28T18:09:23.802964Z'
- reference: PMID:18388401
  kind: primary_source
  locator: Page 9, Figure 4a–c and the continuation of the nitrogen discussion in
    the right column.
  summary: The three panels show the region around the m/z 122 ion. The assignments
    for the smaller nitrogen-containing fragments are described in the text without
    the corresponding spectra. The plotted ions support the number of nitrogen labels,
    while the positional attribution also relies on earlier work.
  snapshot_sha256: 5a1f80a5f06784051fd2fa7b9f0d64e988df52628887f954025a3fd36032eafd
  evidence_id: tracer-check-nitrogen-control
  support: context_only
  accessed_at: '2026-12-28T18:09:23.802964Z'
- reference: PMID:18388401
  kind: primary_source
  locator: Page 9, Figure 5, axes, peak labels, legend and the accompanying results.
  summary: The mixture with uniformly labeled histidine shows ions at m/z 55, 82,
    123 and 184. Each lies one unit above the corresponding ion in Figure 2. This
    supports carbon incorporation even in the presence of urocanic acid. The figure
    cannot quantify inhibition relative to histidine alone.
  snapshot_sha256: 5a1f80a5f06784051fd2fa7b9f0d64e988df52628887f954025a3fd36032eafd
  evidence_id: tracer-check-mixture
  support: context_only
  accessed_at: '2026-12-28T18:09:23.802964Z'
- reference: PMID:18388401
  kind: primary_source
  locator: Pages 8–10, discussion of formate competition, incubation time, permeability
    and metabolism.
  summary: The authors report a similar result at a later time without displaying
    the data. They consider differences in metabolism and entry into cells. None of
    those explanations was isolated experimentally. The comparison with the NMR report
    involves distinct one-carbon tracers.
  snapshot_sha256: 5a1f80a5f06784051fd2fa7b9f0d64e988df52628887f954025a3fd36032eafd
  evidence_id: tracer-check-permeability
  support: context_only
  accessed_at: '2026-12-28T18:09:23.802964Z'
- reference: PMID:14570482
  kind: database
  locator: 'Europe PMC MED 14570482, #/resultList/result/0/meshHeadingList/meshHeading
    and abstractText.'
  summary: The index lists both Saccharomyces cerevisiae and Candida. The abstract
    describes the precursor fragments collectively. The yeast NMR interpretation is
    useful for comparing hypotheses, but the index cannot assign a particular experiment
    to IFO 1234.
  snapshot_sha256: 9413b7aaa9e7f947b0880c0e3ced9ed6bfa399fbd7f33655fc764c9b8be1892a
  evidence_id: tracer-check-index
  support: context_only
  accessed_at: '2026-12-28T18:09:23.802964Z'
- reference: PMID:10706422
  kind: primary_source
  locator: Figure 1b on page 109 and Figure 2b on page 110. Compare both captions
    with references 3–5 and 17 on page 111.
  summary: The aerobic pyridoxine and glycine spectra are credited to earlier reports.
    For pyridoxine, the caption cites reference 4 and the adjacent Results cite reference
    3. Reference 4 describes the deuterium experiment. The reproduced comparisons
    are not independent replicates.
  snapshot_sha256: fd9308b24d9cb2e6d0ea615f53d148c1cfe1507f3b9aef1eda7fa83dc281e2e0
  evidence_id: tracer-check-reuse
  support: context_only
  accessed_at: '2026-12-28T18:09:23.802964Z'
- reference: PMID:10706422
  kind: primary_source
  locator: Figure 2b, page 110, standard, aerobic and anaerobic spectra. Compare the
    ion structures in panel a.
  summary: Both labeled samples retain peaks at 112 and 125 as well as larger signals
    at 113 and 126 than those in the standard. The peak at 125 remains the base peak.
    Relative intensities in separately scaled spectra do not measure pathway flux.
  snapshot_sha256: fd9308b24d9cb2e6d0ea615f53d148c1cfe1507f3b9aef1eda7fa83dc281e2e0
  evidence_id: tracer-check-peak
  support: context_only
  accessed_at: '2026-12-28T18:09:23.802964Z'
- reference: PMID:10706422
  kind: primary_source
  locator: Page 109, Figure 1b, and page 111, Discussion.
  summary: The anaerobic panels lack the dominant shifts seen in the aerobic comparison.
    The authors explicitly leave precursor identity under anaerobic conditions open.
    Neither the spectra nor the inferred route identify a protein that could replace
    Thi13.
  snapshot_sha256: fd9308b24d9cb2e6d0ea615f53d148c1cfe1507f3b9aef1eda7fa83dc281e2e0
  evidence_id: tracer-check-alternative
  support: context_only
  accessed_at: '2026-12-28T18:09:23.802964Z'
- reference: PMID:12777485
  kind: primary_source
  locator: Methods, strain growth and anaerobic control. Figure 8a–d and accompanying
    text on page 1457.
  summary: The plate study checked anaerobiosis using failure of S288C to grow on
    glycerol. HMP restored anaerobic growth without thiamine, while HET did not. The
    authors describe the triple mutants separately from the displayed strains. This
    growth endpoint does not measure label incorporation in IFO 1234.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  evidence_id: tracer-check-growth-control
  support: context_only
  accessed_at: '2026-12-28T18:09:23.802964Z'
- reference: PMID:26071590
  kind: primary_source
  locator: Experimental Procedures, yeast deletion strain and chromatographic analysis
    of thiamine phosphates. Compare the supplementary plot.
  summary: The BY4741 experiment measured thiochrome derivatives by HPLC against separate
    thiamine, TMP and TPP standards. Both IFO 1234 tracer studies dephosphorylated
    the extracted material before analyzing ring fragments. Only the former comparison
    distinguishes the three pools.
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  evidence_id: tracer-check-phosphates
  support: context_only
  accessed_at: '2026-12-28T18:09:23.802964Z'
- evidence_id: thi4-step-nad
  reference: RHEA:55708
  kind: database
  locator: Rhea RDF, 55709/rh:substrates → 55708_L/rh:contains1 → Participant_55708_compound_3484/rh:compound
    → Compound_3484.
  summary: Rhea 55709 assigns NAD(+) (CHEBI:57540) to the substrates with coefficient
    1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-wat
  reference: RHEA:55708
  kind: database
  locator: Rhea RDF, 55709/rh:products → 55708_R/rh:contains3 → Participant_55708_compound_1283/rh:compound
    → Compound_1283.
  summary: Rhea 55709 assigns H2O (CHEBI:15377) to the products with coefficient 3.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-nic
  reference: RHEA:55708
  kind: database
  locator: Rhea RDF, 55709/rh:products → 55708_R/rh:contains1 → Participant_55708_compound_4906/rh:compound
    → Compound_4906.
  summary: Rhea 55709 assigns nicotinamide (CHEBI:17154) to the products with coefficient
    1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-hyd
  reference: RHEA:55708
  kind: database
  locator: Rhea RDF, 55709/rh:products → 55708_R/rh:contains2 → Participant_55708_compound_3249/rh:compound
    → Compound_3249.
  summary: Rhea 55709 assigns H(+) (CHEBI:15378) to the products with coefficient
    2.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-gly
  reference: RHEA:55708
  kind: database
  locator: Rhea RDF, 55709/rh:substrates → 55708_L/rh:contains1 → Participant_55708_compound_4570/rh:compound
    → Compound_4570.
  summary: Rhea 55709 assigns glycine (CHEBI:57305) to the substrates with coefficient
    1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-adt
  reference: RHEA:55708
  kind: database
  locator: Rhea RDF, 55709/rh:products → 55708_R/rh:contains1 → Participant_55708_compound_14262/rh:compound
    → Compound_14262.
  summary: Rhea 55709 assigns ADP-5-ethyl-4-methylthiazole-2-carboxylate (CHEBI:139151)
    to the products with coefficient 1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-cys
  reference: RHEA:55708
  kind: database
  locator: Rhea RDF, 55709/rh:substrates → 55708_L/rh:contains1 → Participant_55708_compound_14264/rh:compound
    → Compound_14264. Compound_14264/rh:reactivePart → Compound_14264_rp1/rh:chebi.
  summary: Rhea 55709 assigns [ADP-thiazole synthase]-L-cysteine (RHEA-COMP:14264)
    to the substrates with coefficient 1. The reactive residue is CHEBI:29950. The
    whole protein carries that residue.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-dha
  reference: RHEA:55708
  kind: database
  locator: Rhea RDF, 55709/rh:products → 55708_R/rh:contains1 → Participant_55708_compound_14265/rh:compound
    → Compound_14265. Compound_14265/rh:reactivePart → Compound_14265_rp1/rh:chebi.
  summary: Rhea 55709 assigns [ADP-thiazole synthase]-dehydroalanine (RHEA-COMP:14265)
    to the products with coefficient 1. The reactive residue is CHEBI:90873. The whole
    protein carries that residue.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-cleave
  reference: PMID:17309261
  kind: primary_source
  locator: Figure 3, reaction 1 and both controls, peaks E, G and H. Table 1 and Discussion
    on NAD hydrolysis.
  summary: With NAD, yeast Thi4 C204A gave larger ADP-ribose and nicotinamide peaks
    than the buffer control. Table 1 also reports both products for H200N. The authors
    report much weaker activity for D238A and C205S.
  snapshot_sha256: d647005d614fb2a23f801f7dd53c9244d49a1af341cbf68e5ed8d6bedc4fcd5f
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-prep
  reference: PMID:17309261
  kind: primary_source
  locator: Experimental procedures, THI4 mutant construction and overexpression. Table
    1.
  summary: The study expressed full-length yeast THI4 and variants from pET28 in E.
    coli BL21(DE3). Figure 3 uses C204A. The H200N result is tabulated separately.
  snapshot_sha256: d647005d614fb2a23f801f7dd53c9244d49a1af341cbf68e5ed8d6bedc4fcd5f
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: context_only
- evidence_id: thi4-step-isomer
  reference: PMID:17309261
  kind: primary_source
  locator: Figures 3–4, peak F, and Discussion on reduction of ADP-ribulose.
  summary: C204A yielded peak F from NAD or ADP-ribose. It coeluted with an ADP-ribulose
    standard. The authors characterized a stable reduction product by NMR because
    the original material decomposed during isolation.
  snapshot_sha256: d647005d614fb2a23f801f7dd53c9244d49a1af341cbf68e5ed8d6bedc4fcd5f
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-later
  reference: PMID:17309261
  kind: primary_source
  locator: Figures 2 and 5, peaks A, D, E and F, and Discussion on glycine.
  summary: For C204A with NAD, adding glycine increased peak A as the ADP-ribose and
    ADP-ribulose peaks fell. In this study peak A marks an unstable intermediate and
    peak D marks ADT.
  snapshot_sha256: d647005d614fb2a23f801f7dd53c9244d49a1af341cbf68e5ed8d6bedc4fcd5f
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-imine
  reference: PMID:26919468
  kind: primary_source
  locator: Results on ScThi4 C205S, Figure 5A–B legend and comparison with Figures
    4 and 6.
  summary: The authors assigned the ligand in yeast C205S treated with NAD and glycine
    to glycine imine 12. The ADP-ribulose structure used M. jannaschii Thi4. The complex
    with both iron and imine used M. igneus Thi4.
  snapshot_sha256: 11a17d52a2eccd01cab9f333d3c88d8045ae12a04f1f703d2155d56e66920d7e
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-deposit
  reference: DOI:10.2210/pdb4y4l/pdb
  kind: primary_source
  locator: 4Y4L mmCIF, _entity_src_gen, _struct_ref_seq_dif, _entity 2, _struct_site
    AC1–AC4 and _atom_site.
  summary: S288C THI4 expressed in E. coli maps to P32318 with engineered Ser in place
    of Cys205 in all four chains. The 2.00 Å model contains the imine ligand 48N at
    residue 401 in each author chain A–D.
  snapshot_sha256: d47f44b21203cf3976c88d5e0fa5b591c678c71b6dbf7a827ce7a301f819384a
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-bypass
  reference: DOI:10.1021/acs.biochem.6b00030.s001
  kind: primary_source
  locator: Figures S4 and S5, ADT peaks and omission controls on pp. 6–7, legends
    on p. 2.
  summary: The C205S comparison shows an ADT peak with added sulfide, absent without
    it. The wild-type trace also shows ADT. Figure S4 separates the imine peak in
    the iron omission assay from ADT in the complete reaction.
  snapshot_sha256: 075d703ca72f5441af2b7a305eb27454c8d61fd613d7bc5f7844b66972128774
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: context_only
- evidence_id: thi4-step-variants
  reference: DOI:10.1021/acs.biochem.6b00030.s001
  kind: primary_source
  locator: Figures S6 and S7, panels A and B on pp. 8–9 and legends on p. 2.
  summary: The authors report no conversion of NAD or ADP-ribose by D207A. H237N was
    inactive with NAD. When given ADP-ribose, H237N still formed ADP-ribulose.
  snapshot_sha256: 075d703ca72f5441af2b7a305eb27454c8d61fd613d7bc5f7844b66972128774
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: context_only
- evidence_id: thi4-step-route
  reference: PMID:22031445
  kind: primary_source
  locator: Figure 3C and accompanying wild-type reconstitution results, Methods summary.
  summary: With glycine, unmodified wild-type Thi4 converted supplied ADP-ribose through
    ADP-ribulose to intermediate 12. Adding Fe(II) yielded ADT without an external
    sulfur donor. The preparation gave nearly one turnover.
  snapshot_sha256: c40f011a003128a8f1c3d4402d1a878e79bff104fb4e3f90f346215b0e081ea9
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-sulfur
  reference: PMID:22031445
  kind: primary_source
  locator: Figures 1–4, active-site density, mass spectrometry, ADT synthesis and
    analysis of Thi4 from yeast.
  summary: The authors link ADT formation to sulfur loss from Thi4 Cys205 and formation
    of dehydroalanine at that site. Analysis of the yeast protein supports this modification
    in cells.
  snapshot_sha256: c40f011a003128a8f1c3d4402d1a878e79bff104fb4e3f90f346215b0e081ea9
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-identity
  reference: CHEBI:57967
  kind: database
  locator: ChEBI 255, CHEBI:57967, name, formula, charge and definition.
  summary: ADP-D-ribose(2-) has formula C15H21N5O14P2 and charge −2. This entry represents
    the phosphate dianion of the ribose compound.
  snapshot_sha256: 49d581f569b0ad3acfc29d006c2ebaa5ae08a13abec5be12a62557ae48844201
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: supports
- evidence_id: thi4-step-account
  reference: CHEBI:57967
  kind: database
  locator: ChEBI 255, formula and charge rows for 57540, 15377, 57967, 17154, 15378,
    57305, 139151, 29950 and 90873.
  summary: The formula and charge checks use NAD(1-), ADP-D-ribose(2-), neutral nicotinamide,
    glycine zwitterion and ADT(3-). The cysteine and dehydroalanine residues differ
    by H2S. The remaining protein cancels in the calculation.
  snapshot_sha256: 49d581f569b0ad3acfc29d006c2ebaa5ae08a13abec5be12a62557ae48844201
  accessed_at: '2026-12-28T20:01:05.562578Z'
  support: context_only
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b84a/2536526/ed59c61e11d8/nihms-62057-f0003.jpg
  kind: primary_source
  locator: PMID 17309261, original Figure 3, HPLC traces and legend.
  summary: The reaction trace with C204A has larger E and H peaks than the NAD buffer
    control. Both features have some background. Peak F is distinct from the ADP-ribose
    peak E.
  snapshot_sha256: 42124ddfdde014f51136dc7407c4191437e0e25111252697298d4d3ac5fa2f2e
  evidence_id: thi4-check-f3
  support: context_only
  accessed_at: '2026-12-28T20:01:05.562578Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b84a/2536526/57aa28c6299d/nihms-62057-f0004.jpg
  kind: primary_source
  locator: PMID 17309261, original Figure 4, HPLC traces and legend.
  summary: The C204A and isomerase traces have a second peak F at the same retention
    time. E is the ADP-ribose substrate. This supports the isomer assignment in combination
    with analysis of the reduction product.
  snapshot_sha256: 1af86340ce73a2a26b83a9421c214b50d495dda04da7f9200fb36b4ff8734fc8
  evidence_id: thi4-check-f4
  support: context_only
  accessed_at: '2026-12-28T20:01:05.562578Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b84a/2536526/11a5b7f83c2e/nihms-62057-f0005.jpg
  kind: primary_source
  locator: PMID 17309261, original Figure 5, HPLC traces and legend.
  summary: The C204A comparison with and without glycine shows lower E and F and higher
    A on adding glycine. The peak marked D is separate. The labels in this chromatogram
    are specific to the 2007 study.
  snapshot_sha256: 6b79dd65dd25493ac879becbc0ab5f83ef7c4ed83276d221cdd99d5562191027
  evidence_id: thi4-check-f5
  support: context_only
  accessed_at: '2026-12-28T20:01:05.562578Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/709c/3205460/f0690d8c11c5/nihms320641f3.jpg
  kind: primary_source
  locator: PMID 22031445, Figure 3C, traces i–v, and panels D–E.
  summary: The wild-type comparison begins with supplied ADP-ribose. Peak 8 appears
    with enzyme, peak 12 with glycine and a prominent ADT peak 5 with added Fe(II).
    Product formation tracks protein modification. These traces do not measure NAD
    cleavage in wild type.
  snapshot_sha256: 2c50e27aa046b545fa09309f16003925e4bad5b2fa420d312d28e1f6444b1177
  evidence_id: thi4-check-wt
  support: context_only
  accessed_at: '2026-12-28T20:01:05.562578Z'
- reference: DOI:10.2210/pdb4y4l/pdb
  kind: primary_source
  locator: 4Y4L, _entity_poly, _struct_ref_seq and _struct_ref_seq_dif, compare UniProtKB
    P32318.
  summary: After the 20-residue expression extension, the 326 aligned residues differ
    from P32318 only at Cys205, replaced by serine. Cys204 remains present in this
    construct. C204A refers to a separate experiment.
  snapshot_sha256: d47f44b21203cf3976c88d5e0fa5b591c678c71b6dbf7a827ce7a301f819384a
  evidence_id: thi4-check-allele
  support: context_only
  accessed_at: '2026-12-28T20:01:05.562578Z'
- reference: UniProtKB:P32318
  kind: database
  locator: S288C, canonical sequence, residues 200, 204–205, 207 and 237–238, and
    SGD cross-reference.
  summary: The S288C sequence has His200, adjacent Cys204 and Cys205, Asp207, His237
    and Asp238. The residue identities fit the variants. This comparison alone cannot
    identify the donor strain of every construct.
  snapshot_sha256: a391807fe1ea32bf3bf40a38cf487ba877641aaf3b93fe5d925f83be4f1fca2c
  evidence_id: thi4-check-sites
  support: context_only
  accessed_at: '2026-12-28T20:01:05.562578Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f4fc/2996881/9ab5cc303041/nihms248103f4.jpg
  kind: primary_source
  locator: PMID 20968298, original Figure 4A–C, plotted legends, UV axes and ADT traces.
  summary: Panel C labels the black trace ADT and the red trace ADT with Thi6. Both
    have a prominent peak near 12 minutes. Panel B shows the thiamine phosphate peak
    in the complete reaction and labels the axis 295 nm.
  snapshot_sha256: f2dece25a301ff28ee829da4cb37776e956eeec555e49926575bd207d8c7d33c
  evidence_id: thi4-check-control
  support: context_only
  accessed_at: '2026-12-28T20:01:05.562578Z'
- reference: PMID:20968298
  kind: primary_source
  locator: Activity assay methods, Figure 4 caption, Results on CgTHI6 activity and
    Discussion.
  summary: The caption reverses the panel C color assignment and reports 261 nm for
    panel B. The authors observed no ADT turnover by C. glabrata Thi6. The traces
    support that qualitative reading. The suggested Nudix hydrolase remains unidentified.
  snapshot_sha256: 7a5700dbdb1f0b397faf64fea5bc0fea2c3da8efa1615b717c00a972962026a7
  evidence_id: thi4-check-caption
  support: context_only
  accessed_at: '2026-12-28T20:01:05.562578Z'
- reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  kind: database
  locator: Rhea 142 directions file, master 55708, left-to-right column.
  summary: The left-to-right accession for 55708 is 55709. The material roles are
    read from that direction. The enzyme-bound residue formulas account for the changed
    part of each protein.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  evidence_id: thi4-check-reaction
  support: context_only
  accessed_at: '2026-12-28T20:01:05.562578Z'
- evidence_id: thiazole-tracer-positions
  reference: PMID:384994
  kind: primary_source
  locator: Table 3, p. 322, experiments 1 and 2. The last paragraph on p. 323 identifies
    the carbon recovered as formaldehyde.
  summary: After [2-¹⁴C]glycine labeling, formaldehyde from thiazole C-2 had 99 ±
    1% of the specific activity of the isolated thiamine in ATCC 24903 and 101 ± 4%
    in H. J. Bunker 39916. The authors attribute the ring carbon between sulfur and
    nitrogen to the methylene carbon of glycine.
  snapshot_sha256: 55ed006e117f942b13b4c59357d1492e2bfd63fef24c9095834a9c8d8098ab5f
  accessed_at: '2026-12-29T00:47:23.248711Z'
  support: supports
- evidence_id: thiazole-tracer-control
  reference: PMID:384994
  kind: primary_source
  locator: Table 3, p. 322, experiments 1 and 2, thiazole phenylurethane and Kuhn–Roth
    acetate. See the degradation analysis on p. 323.
  summary: The thiazole derivative retained 98 ± 2% and 101 ± 4% of the relative specific
    activity in the two experiments. The acetate derived from C-4 and its methyl group
    had negligible activity. These percentages compare specific activities with thiamine
    set to 100%.
  snapshot_sha256: 55ed006e117f942b13b4c59357d1492e2bfd63fef24c9095834a9c8d8098ab5f
  accessed_at: '2026-12-29T00:47:23.248711Z'
  support: supports
- evidence_id: thiazole-tracer-methionine
  reference: PMID:384994
  kind: primary_source
  locator: Table 3, experiments 3 and 4, pp. 322–324, discussion of the methyl-labeled
    methionine experiments.
  summary: The thiamine preparations from yeast given methyl-labeled methionine retained
    radioactivity after crystallization. The separated pyrimidine and thiazole derivatives
    failed to account for it. The authors suspected a contaminant and rejected the
    methyl group as the source of thiazole C-2.
  snapshot_sha256: 55ed006e117f942b13b4c59357d1492e2bfd63fef24c9095834a9c8d8098ab5f
  accessed_at: '2026-12-29T00:47:23.248711Z'
  support: context_only
- evidence_id: thiazole-tracer-split
  reference: PMID:5679359
  kind: primary_source
  locator: Yeast strain on p. 162 and Table 1 on p. 165, glycine rows. Compare Discussion
    on p. 167.
  summary: In NCYC 1062, [2-¹⁴C]glycine labeled both purified fragments. [1-¹⁴C]glycine
    also labeled the thiazole fraction. The measurements concern whole fragments and
    cannot place every labeled carbon or show that the glycine carboxyl carbon remained
    in the ring.
  snapshot_sha256: 72436d46c08447ce6831badd3448971b371ae16e5fe497e94ad18f8bf8722136
  accessed_at: '2026-12-29T00:47:23.248711Z'
  support: context_only
- evidence_id: thiazole-tracer-nitrogen
  reference: PMID:5679359
  kind: primary_source
  locator: Pages 162 and 165–166, measurement of ¹⁵N and Table 2, last column after
    correction for carrier dilution.
  summary: With ¹⁵N-glycine and ordinary glycine, respectively, the authors obtained
    0.34 and 0.05 atom % excess ¹⁵N in the thiazole of NCYC 1062. The corresponding
    pyrimidine values were 0.03 and 0.04. The enrichment places glycine nitrogen in
    the thiazole.
  snapshot_sha256: 72436d46c08447ce6831badd3448971b371ae16e5fe497e94ad18f8bf8722136
  accessed_at: '2026-12-29T00:47:23.248711Z'
  support: supports
- evidence_id: thiazole-tracer-separate
  reference: PMID:5679359
  kind: primary_source
  locator: Page 167, final discussion paragraph on the source of C-2 and N-3.
  summary: Linnett and Walker distinguish transfer of one aminomethyl unit from supply
    of C-2 and N-3 by separate glycine molecules. Their independent carbon and nitrogen
    experiments could not distinguish these possibilities.
  snapshot_sha256: 72436d46c08447ce6831badd3448971b371ae16e5fe497e94ad18f8bf8722136
  accessed_at: '2026-12-29T00:47:23.248711Z'
  support: context_only
- evidence_id: thiazole-tracer-species
  reference: PMID:3566774
  kind: primary_source
  locator: MED abstract, first sentence, list of organisms incorporating glycine nitrogen.
  summary: The authors include S. cerevisiae among the organisms that incorporated
    glycine nitrogen into the thiazole of thiamine. The abstract does not specify
    a yeast strain or locate the reaction in a compartment.
  snapshot_sha256: 1d8d89a743c9f87081af8b32b399a71e444ca36da6fc717dc9b48e192ecceda5
  accessed_at: '2026-12-29T00:47:23.248711Z'
  support: supports
- evidence_id: thiazole-tracer-carbon
  reference: DOI:10.2210/pdb2gjc/pdb
  kind: primary_source
  locator: 2GJC mmCIF, _chem_comp.id AHZ and _atom_site, author residues A 1100 and
    B 1101. Compare C2T, S1T, N3T, C1R, O1R and O2R.
  summary: In both models of bound ADT, ring carbon C2T lies between S1T and N3T.
    A distinct carbon, C1R, bears the two carboxylate oxygens. The C2T to C1R distances
    calculated from the deposited coordinates are 1.495 and 1.499 Å. The coordinates
    identify positions without tracing their origin.
  snapshot_sha256: e9ecd8716808c11d71c5a55345a1aa52b24146a6e66bfa1636efc55a47804078
  accessed_at: '2026-12-29T00:47:23.248711Z'
  support: supports
- evidence_id: thiazole-tracer-boundary
  reference: PMID:384994
  kind: primary_source
  locator: Table 3, experiments 1 and 2, and p. 323, isolation of formaldehyde from
    the thiazole derivative.
  summary: The authors recovered the glycine C-2 label at ring C-2 of the final vitamin.
    Their chemical degradation of isolated thiamine did not assay carbon dioxide release
    from ADT or its timing relative to pyrimidine coupling.
  snapshot_sha256: 55ed006e117f942b13b4c59357d1492e2bfd63fef24c9095834a9c8d8098ab5f
  accessed_at: '2026-12-29T00:47:23.248711Z'
  support: context_only
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1b23/1186770/be6059e7f156/biochemj00719-0005.png
  kind: primary_source
  locator: Linnett and Walker, p. 162, Materials and Methods, Yeast and Measurement
    of ¹⁵N.
  summary: The study identifies NCYC 1062. The authors analyzed nitrogen from the
    isolated fragments separately and corrected for background. This experiment does
    not establish a strain-specific result for S288C.
  snapshot_sha256: b0220ce463109d0e6bf66e31d85799561d3407a28775e83474c4d7791273f42a
  evidence_id: thiazole-scan-strain
  support: context_only
  accessed_at: '2026-12-29T00:47:23.248711Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1b23/1186770/337930866fe1/biochemj00719-0008.png
  kind: primary_source
  locator: Linnett and Walker, p. 165, Table 1, rows for the two position-specific
    glycine labels and footnotes.
  summary: Table 1 reports incorporation relative to the substrate, with low growth
    flagged for the 33.5% thiazole measurement. The reported 4.4% and 0.6% for glycine
    labeled at C-1 concern the thiazole fragment as a whole.
  snapshot_sha256: a2a0481c20a5e901ed053b07ffe16b8f264d307cf3dc77b04dbfa2da62f69e2c
  evidence_id: thiazole-scan-fragments
  support: context_only
  accessed_at: '2026-12-29T00:47:23.248711Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1b23/1186770/309142b54eac/biochemj00719-0009.png
  kind: primary_source
  locator: Linnett and Walker, p. 166, Table 2. Compare columns for measured abundance
    and corrected excess.
  summary: The measured thiazole abundances were 0.477 and 0.395 atom % ¹⁵N with labeled
    and ordinary glycine. Carrier correction gives the excess values used in the record.
    The three portions were analytical splits of each sample.
  snapshot_sha256: f72aaec85e4bcb9161e0427b673c55449a5e7f6ffa4c95ba638fc3458f0e72bc
  evidence_id: thiazole-scan-nitrogen
  support: context_only
  accessed_at: '2026-12-29T00:47:23.248711Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1b23/1186770/61bc1764b508/biochemj00719-0010.png
  kind: primary_source
  locator: Linnett and Walker, p. 167, final paragraph of Discussion.
  summary: The authors mention the possibility of additional carbon destinations alongside
    ring C-2 and cite earlier work for that distribution. Their separate isotope experiments
    cannot demonstrate retention of a specific C–N bond.
  snapshot_sha256: 45dd7350319c76dc9d8156bfe60fd884bcfada019c91431f6ff8d6ecee555547
  evidence_id: thiazole-scan-unit
  support: context_only
  accessed_at: '2026-12-29T00:47:23.248711Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8adf/1186629/e44ab8b02838/biochemj00464-0075.png
  kind: primary_source
  locator: White and Spenser, p. 322, Table 3, experiments 1 and 2, formaldehyde and
    intact thiamine rows.
  summary: Dividing formaldehyde specific activity by thiamine specific activity gives
    3.94/3.99 and 2.06/2.05. Rounding yields 99% and 100%, respectively, from the
    printed central values. The authors give 99% and 101% from their measurements.
    Both estimates in the second strain are within its reported uncertainty.
  snapshot_sha256: d25fe27ce5d4be870009710a58ae4f55873198151b0ac4da5cc1588c068c5658
  evidence_id: thiazole-scan-recovery
  support: context_only
  accessed_at: '2026-12-29T00:47:23.248711Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8adf/1186629/b0b46a604d42/biochemj00464-0076.png
  kind: primary_source
  locator: White and Spenser, p. 323, Discussion, bottom of right column.
  summary: Chemical degradation assigned formaldehyde to C-2 and acetate to C-4 plus
    its methyl substituent. These are analytical products made after isolation. They
    do not define intermediate metabolites in the yeast pathway.
  snapshot_sha256: 536e349fd78368d5aa52f78eb7d0054ea1d29d54bcc77c3d6ef7b9971874a738
  evidence_id: thiazole-scan-site
  support: context_only
  accessed_at: '2026-12-29T00:47:23.248711Z'
- reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8adf/1186629/d7d6db245f1d/biochemj00464-0077.png
  kind: primary_source
  locator: White and Spenser, p. 324, first paragraph and discussion of strain comparisons.
  summary: The authors attribute residual counts in the thiamine preparations from
    the methionine experiments to contamination. That explanation remains an interpretation.
    Their proposal of intact C–N transfer also goes beyond the positions measured
    here.
  snapshot_sha256: 0282e8986d7111d4e445c279ed449aba9c712209eb20d4b9b53cc6392ddd54f9
  evidence_id: thiazole-scan-purity
  support: context_only
  accessed_at: '2026-12-29T00:47:23.248711Z'
- evidence_id: thi4-adt-replace
  kind: database
  reference: DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif
  locator: 3FPZ mmCIF, _pdbx_database_PDB_obs_spr and _pdbx_database_status. Compare
    2GJC and _pdbx_audit_revision_history.
  summary: The released structure 3FPZ superseded 2GJC on 19 January 2010. The earlier
    coordinates document the historical model. They do not constitute a second observation
    of the active site.
  snapshot_sha256: baf0c4fc25e05f936d8780c6952dfc9363232d316865e24e40c952ed399da52e
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-refinement
  kind: primary_source
  reference: PMID:22031445 https://pubmed.ncbi.nlm.nih.gov/22031445/
  locator: Methods summary on structure refinement and the atomic coordinates deposition
    statement.
  summary: The authors refined the yeast structure against the deposited data for
    2GJC. Their replacement entry 3FPZ uses the original structure factors.
  snapshot_sha256: c40f011a003128a8f1c3d4402d1a878e79bff104fb4e3f90f346215b0e081ea9
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-chains
  kind: database
  reference: DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif
  locator: 3FPZ, _entity_src_gen, _struct_ref_seq, _pdbx_struct_assembly and _pdbx_struct_assembly_gen.
  summary: Chains A and B align to P32318 residues 1–326. The deposit identifies S.
    cerevisiae THI4 expressed in E. coli B834(DE3). It leaves the yeast strain unspecified.
    Four operations generate the octamer from the asymmetric unit.
  snapshot_sha256: baf0c4fc25e05f936d8780c6952dfc9363232d316865e24e40c952ed399da52e
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-state
  kind: database
  reference: DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif
  locator: 3FPZ, _struct_ref_seq_dif, _pdbx_struct_mod_residue and _atom_site. Compare
    author positions 204 and 205 of chains A and B.
  summary: Both chains retain Cys204 and model dehydroalanine (DHA) at the position
    of reference Cys205. The Cα–Cβ distance calculated for residue 205 is 1.319 Å
    in each chain. The former 2GJC model used cysteine at both positions.
  snapshot_sha256: baf0c4fc25e05f936d8780c6952dfc9363232d316865e24e40c952ed399da52e
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-parent
  kind: database
  reference: DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif
  locator: 3FPZ, _pdbx_struct_mod_residue.parent_comp_id and _struct_ref_seq_dif.db_mon_id
    at position 205 in A and B.
  summary: The modified component has SER in the parent field. The alignment to P32318
    records CYS at position 205 in both chains. The component parent field does not
    identify a C205S substitution in this preparation.
  snapshot_sha256: baf0c4fc25e05f936d8780c6952dfc9363232d316865e24e40c952ed399da52e
  support: context_only
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-ligand
  kind: database
  reference: DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif
  locator: 3FPZ, _chem_comp AHZ and _atom_site, author residues A 1100 and B 1101.
    Atoms C2T, S1T, N3T, C1R, O1R and O2R.
  summary: Each bound ADT has a ring carbon C2T between sulfur and nitrogen. C1R is
    the separate carboxyl carbon. The C2T–C1R distances calculated from the replacement
    model are 1.520 Å in A and 1.524 Å in B.
  snapshot_sha256: baf0c4fc25e05f936d8780c6952dfc9363232d316865e24e40c952ed399da52e
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-contacts
  kind: database
  reference: DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif
  locator: 3FPZ, _atom_site, author chains A and B, His237 NE2, Arg301 NH2 and AHZ
    atoms C2T and O2R.
  summary: The His237 NE2 to ADT C2T distances are 4.137 and 4.135 Å. Arg301 NH2 lies
    2.659 and 2.753 Å from carboxylate oxygen O2R. The deposited coordinates show
    the product, so they cannot locate the earlier tautomer or establish proton transfer.
  snapshot_sha256: baf0c4fc25e05f936d8780c6952dfc9363232d316865e24e40c952ed399da52e
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-assembly
  kind: database
  reference: DOI:10.2210/pdb3fpz/pdb https://files.rcsb.org/download/3FPZ.cif
  locator: 3FPZ, assembly 1, _pdbx_struct_oper_list and _atom_site. Compare DHA205
    CB with S1T of AHZ A 1100 and B 1101 in the identity copy.
  summary: Of eight modeled copies of residue 205, the closest β-carbon to each thiazole
    sulfur belongs to a neighboring subunit. The distances are 5.290 Å for A under
    operation 3 and 5.535 Å for B under operation 4. This product geometry does not
    measure the sulfur transfer itself.
  snapshot_sha256: baf0c4fc25e05f936d8780c6952dfc9363232d316865e24e40c952ed399da52e
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-convert
  kind: primary_source
  reference: PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/
  locator: Figures 1b and 2a and Results on the late intermediate. Compare the fresh,
    incubated and denatured preparations.
  summary: Peak B decreased as the ADT peak C increased during six hours with intact
    yeast Thi4. Heating the protein before incubation prevented this conversion. Peak
    letters refer to this separation.
  snapshot_sha256: d0ce6899a8f0da339cb8a279066c71f5dfb6fb3f47f8c7e2ded303b776724f39
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-host
  kind: primary_source
  reference: PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/
  locator: Experimental methods, overexpression and purification of THI4p, and Figure
    2a.
  summary: The study expressed yeast THI4 from pET28 in E. coli BL21(DE3). The enzyme
    preparation enriched in peak B supplied the bound intermediate for the conversion
    assay.
  snapshot_sha256: d0ce6899a8f0da339cb8a279066c71f5dfb6fb3f47f8c7e2ded303b776724f39
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-identity
  kind: primary_source
  reference: PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/
  locator: Figure 3a–c and Results on isolation and characterization of peak B.
  summary: The precursor and ADT had the same mass. The ion near m/z 595 from peak
    B yielded a predominant ADP fragment near 426. NMR correlations and mass spectra
    supported assignment of the bound precursor as the adenylated thiazole tautomer
    13.
  snapshot_sha256: d0ce6899a8f0da339cb8a279066c71f5dfb6fb3f47f8c7e2ded303b776724f39
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-proposal
  kind: primary_source
  reference: PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/
  locator: Figure 4a–b and the discussion of C2 stereochemistry.
  summary: The crystal shows ADT. The authors modeled an R configuration at C2 of
    compound 13 and proposed roles for His237 and the phosphate group during aromatization.
    Their spectra did not determine the configuration.
  snapshot_sha256: d0ce6899a8f0da339cb8a279066c71f5dfb6fb3f47f8c7e2ded303b776724f39
  support: context_only
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-earlier
  kind: primary_source
  reference: PMID:26919468 https://pmc-oa-opendata.s3.amazonaws.com/PMC4811699.1/PMC4811699.1.xml
  locator: Results on yeast Thi4 variants and discussion of His237. Compare Figure
    S7 with Figure 10.
  summary: H237N converted ADP-ribose to ADP-ribulose but failed to reach the glycine
    imine in that assay. This earlier defect prevents assigning a specific role in
    the final tautomer conversion from the variant result alone.
  snapshot_sha256: 11a17d52a2eccd01cab9f333d3c88d8045ae12a04f1f703d2155d56e66920d7e
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-ion
  kind: primary_source
  reference: PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/
  locator: Results on characterization of peak B, paragraph comparing the fragmentation
    patterns of 13 and ADT.
  summary: The authors report a decarboxylation fragment at m/z 551 for ADT. The ion
    arose during mass analysis and does not time the loss of carbon dioxide in yeast.
  snapshot_sha256: d0ce6899a8f0da339cb8a279066c71f5dfb6fb3f47f8c7e2ded303b776724f39
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-cleave
  kind: primary_source
  reference: PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/
  locator: Figure 2b–d and methods for cleavage of compound 13 by nucleotide pyrophosphatase.
  summary: An added snake venom enzyme cleaved the isolated tautomer 13 to AMP and
    an early peak D. The diagram assigns a carboxylated phosphate to D. Compound 13
    is distinct from the aromatic ADT product.
  snapshot_sha256: d0ce6899a8f0da339cb8a279066c71f5dfb6fb3f47f8c7e2ded303b776724f39
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-vinyl
  kind: primary_source
  reference: PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/
  locator: Figures 5–7, chemical reactivity of 13 and comparison with an authentic
    standard.
  summary: Free compound 13 decomposed to ADP and a vinyl compound assigned as 16.
    The authors followed further loss of the carboxyl group in heavy water to give
    vinyl product 17. This degradation did not yield ADT. The vinyl side chain differs
    from the phosphorylated side chain of the Thi6 substrate.
  snapshot_sha256: d0ce6899a8f0da339cb8a279066c71f5dfb6fb3f47f8c7e2ded303b776724f39
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-aggregate
  kind: primary_source
  reference: PMID:39777162 https://pmc.ncbi.nlm.nih.gov/articles/PMC11704421/
  locator: Table 1, row r_temp2 for the THI4 group. Compare the discussion of changes
    to Yeast9.
  summary: The revised metabolic model combines hydrolysis and carbon loss in one
    equation from ADT and water to AMP, thiazole phosphate, carbon dioxide and a proton.
    The model does not distinguish a single reaction from a sequence of steps.
  snapshot_sha256: d7fe7f1b04f9592827c25c75ff08c6de2709d87a44c791792ffe62c5e317df81
  support: context_only
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-sulfide
  kind: primary_source
  reference: PMID:39777162 https://pmc.ncbi.nlm.nih.gov/articles/PMC11704421/
  locator: Table 1, row r_temp3 and discussion of the THI4 gene assignment.
  summary: The reconstruction supplies hydrogen sulfide to the ADT synthesis reaction.
    This is a modeling choice. It omits the change in the sulfur donor protein measured
    for wild-type yeast Thi4.
  snapshot_sha256: d7fe7f1b04f9592827c25c75ff08c6de2709d87a44c791792ffe62c5e317df81
  support: context_only
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-growth
  kind: primary_source
  reference: PMID:7941734 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7941734+AND+SRC%3AMED&format=json&resultType=core
  locator: Indexed abstract, final sentence on thi4::URA3 and rescue with hydroxyethyl
    thiazole.
  summary: A yeast THI4 disruption caused thiamine auxotrophy. Added hydroxyethylthiazole
    restored growth. The rescue places the defect upstream of the salvage route without
    establishing that free hydroxyethylthiazole normally leaves Thi4.
  snapshot_sha256: 91c3b485c52d381f24064b50ed39b35b4be76b414ede5bf22e2bb934e9b0a735
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-reporter
  kind: primary_source
  reference: PMID:7941734 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7941734+AND+SRC%3AMED&format=json&resultType=core
  locator: Indexed abstract, THI4 promoter fusion during batch culture.
  summary: The authors observed high expression of a centromeric THI4 promoter–lacZ
    fusion without thiamine and repression at about 1 µM thiamine. The reporter measures
    promoter activity separately from native RNA abundance.
  snapshot_sha256: 91c3b485c52d381f24064b50ed39b35b4be76b414ede5bf22e2bb934e9b0a735
  support: context_only
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-protein
  kind: primary_source
  reference: PMID:22031445 https://pubmed.ncbi.nlm.nih.gov/22031445/
  locator: Results on yeast Thi4, Figure 4A–D and Methods summary, BY4741.
  summary: The C-terminal His6 protein from yeast contained a modified peptide spanning
    residues 194–216 with a 34 Da loss. The authors compared cellular Thi4 with thiamine
    in cells and medium. Across four experiments they reported a Thi4 to thiamine
    ratio of 1 to 1.1 ± 0.2.
  snapshot_sha256: c40f011a003128a8f1c3d4402d1a878e79bff104fb4e3f90f346215b0e081ea9
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-workup
  kind: primary_source
  reference: PMID:22031445 https://pubmed.ncbi.nlm.nih.gov/22031445/
  locator: Figures 1–2 and 4C, discussion of residue 205 and the neighboring cysteine.
  summary: The authors distinguish loss of sulfur from Cys205 from the subsequent
    cyclic thioether involving Cys204 seen during sample analysis. The peptide mass
    change alone cannot assign the modified residue.
  snapshot_sha256: c40f011a003128a8f1c3d4402d1a878e79bff104fb4e3f90f346215b0e081ea9
  support: supports
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-plants
  kind: primary_source
  reference: PMID:17174261 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17174261+AND+SRC%3AMED&format=json&resultType=core
  locator: Indexed abstract, Arabidopsis th1 mutant and enzyme complementation. Reference
    59 in Han et al.
  summary: The study concerns a plant pyrimidine kinase and thiamine phosphate pyrophosphorylase.
    It cannot assign the enzyme responsible for yeast ADT turnover.
  snapshot_sha256: a36fcb1da5a6a64a7f7691c900e21c3829550e2e46f94732bbe895a6eee632cc
  support: context_only
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-decay
  kind: primary_source
  reference: PMID:18652458 https://pmc.ncbi.nlm.nih.gov/articles/PMC6040654/
  locator: Figures 5, 6 and 7a–c, time course of decomposition of the free tautomer.
  summary: The plotted rate constant of 0.0746 per day gives a half-life of about
    9.3 days. The time course follows chemical decay of free compound 13. It does
    not give the rate of the enzyme-bound reaction.
  snapshot_sha256: d0ce6899a8f0da339cb8a279066c71f5dfb6fb3f47f8c7e2ded303b776724f39
  support: context_only
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-letters
  kind: primary_source
  reference: PMID:16734458 https://pmc.ncbi.nlm.nih.gov/articles/PMC2631426/
  locator: Figure 1, panels a–d, and analysis of isolated peak A.
  summary: The earlier study assigned its stable peak A to ADT. The later tautomer
    study labels ADT peak C. Match the products by chemical characterization across
    experiments.
  snapshot_sha256: b1dcd9f823b219797d35590ffe209809a1839292bff89483ba28f0928469809b
  support: context_only
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thi4-adt-sites
  kind: database
  reference: DOI:10.2210/pdb2gjc/pdb https://www.rcsb.org/structure/2GJC
  locator: Archived 2GJC, _entity_src_gen and _atom_site, author residues A 205 and
    B 205. Compare 3FPZ.
  summary: The earlier entry named S288C and modeled cysteine at position 205. The
    replacement lacks a yeast strain assignment. Reference sequence alignment is insufficient
    to transfer the old strain annotation.
  snapshot_sha256: e9ecd8716808c11d71c5a55345a1aa52b24146a6e66bfa1636efc55a47804078
  support: context_only
  accessed_at: '2026-12-29T05:49:45.992159Z'
- evidence_id: thdp-id
  kind: database
  reference: UniProtKB:P47173 https://rest.uniprot.org/uniprotkb/P47173.json
  locator: UniProtKB JSON, /genes/0/orderedLocusNames/0, /organism/taxonId, /sequence/length,
    /entryAudit, /uniProtKBCrossReferences/4, /14 and /17.
  summary: The reviewed 342-residue S288C protein P47173 corresponds to YJR142W, SGD
    S000003903, GeneID 853607 and RefSeq NP_012676.3. Its recommended name still describes
    it as uncharacterized.
  snapshot_sha256: f64c2cbcd817004d95dc67f3f036b3e9e7986875fddf1f5b28d6cd26bf069a36
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-activity
  kind: primary_source
  reference: PMID:23834287 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23834287+AND+SRC%3AMED&resultType=core&format=json
  locator: Author abstract, comparison of recombinant Nudix homologues and thiamine
    phosphate substrates.
  summary: The yeast homologue hydrolyzed thiamine diphosphate (ThDP). The authors
    found no activity on thiamine monophosphate (ThMP, also called TMP) in the recombinant
    protein panel.
  snapshot_sha256: 65a82d29b8af285e56d6fdebc76f19f1e4385b9d2ba6a01b55b7475cf281e962
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-stress
  kind: primary_source
  reference: PMID:23834287 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23834287+AND+SRC%3AMED&resultType=core&format=json
  locator: Author abstract, S. cerevisiae YJR142W deletion and overexpression comparisons.
  summary: Deleting YJR142W increased sensitivity to oxythiamine. Overexpression increased
    resistance. The challenge tests protection from a thiamine analogue and leaves
    the rate of turnover of normal ThDP unknown.
  snapshot_sha256: 65a82d29b8af285e56d6fdebc76f19f1e4385b9d2ba6a01b55b7475cf281e962
  support: context_only
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-construct
  kind: primary_source
  reference: DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism
  locator: p. 535, expression constructs, yeast cDNA ScCD00100772 and the preceding
    Tnr3 cloning description. Reader lines 24–26.
  summary: The authors cloned the S. cerevisiae YJR142W coding region from cDNA ScCD00100772
    into pET-43.1a by the same method as Tnr3, with a C-terminal hexahistidine tag.
    They expressed the protein in Escherichia coli Rosetta 2.
  snapshot_sha256: 2c9dcf13fc6337295b78a01e3f0a3375b8fec332e10e5546981b5a20e288a591
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-rates
  kind: primary_source
  reference: DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism
  locator: p. 537, Table 1, Yjr142w column, ThMP and ThDP rows and caption. Reader
    lines 49–51.
  summary: At 0.4 mM substrate, pH 8 and 5 mM magnesium chloride, Yjr142w activity
    was 68 ± 2 nmol per minute per mg with ThDP and below 0.1 with TMP. The reported
    uncertainty is the standard error of the mean.
  snapshot_sha256: 2c9dcf13fc6337295b78a01e3f0a3375b8fec332e10e5546981b5a20e288a591
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-kcat
  kind: primary_source
  reference: DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism
  locator: p. 538, Table 2, Yjr142w block, ThDP row. Reader line 64.
  summary: The reported ThDP Km was 305 ± 33 µM and the turnover number was 0.085
    ± 0.005 per second for recombinant Yjr142w.
  snapshot_sha256: 2c9dcf13fc6337295b78a01e3f0a3375b8fec332e10e5546981b5a20e288a591
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-damage
  kind: primary_source
  reference: DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism
  locator: p. 537, Table 1, Yjr142w column, ThDP, oxyThDP and oxoThDP rows. Reader
    lines 49–51.
  summary: Yjr142w activities in nmol per minute per mg were 284 ± 26 for oxythiamine
    diphosphate and 973 ± 100 for oxothiamine diphosphate, compared with 68 ± 2 for
    ThDP. The two damaged substrates gave different rates.
  snapshot_sha256: 2c9dcf13fc6337295b78a01e3f0a3375b8fec332e10e5546981b5a20e288a591
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-assay
  kind: primary_source
  reference: DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism
  locator: Enzyme assays and results on ThDP and analogues, reader lines 29–31 and
    59–62.
  summary: Yjr142w released orthophosphate from ThDP. The chromatographic assays described
    for oxyThDP, oxoThDP and thiamine triphosphate do not directly identify the organic
    product of native ThDP hydrolysis.
  snapshot_sha256: 2c9dcf13fc6337295b78a01e3f0a3375b8fec332e10e5546981b5a20e288a591
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-adt
  kind: primary_source
  reference: DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism
  locator: Results, comparison of the predicted biosynthetic roles with the enzyme
    assays, reader lines 55–57.
  summary: The authors explicitly state that they did not test adenylated thiazole
    diphosphatase activity. Their argument against this function is based on the distribution
    of the homologues.
  snapshot_sha256: 2c9dcf13fc6337295b78a01e3f0a3375b8fec332e10e5546981b5a20e288a591
  support: context_only
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-cto
  kind: primary_source
  reference: PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/
  locator: PMC4513125, YCR015C results, paragraph discussing supplemental Figure 2
    and reference 51.
  summary: The authors found no significant rise in TMP after deleting YCR015C. They
    suggested a possible role for Cto1 in hydrolyzing damaged monophosphates by analogy
    with Yjr142w and explicitly left that hypothesis for testing.
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: context_only
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-pho
  kind: primary_source
  reference: PMID:2407294 https://pubmed.ncbi.nlm.nih.gov/2407294/
  locator: Indexed author abstract, findings (a) and (b) on the PHO3 enzyme at pH
    5.0.
  summary: The yeast acid phosphatase had a Km of 1.7 µM for thiamine pyrophosphate
    (ThDP) and 1.6 µM for TMP at pH 5. The competitive inhibition by free thiamine
    was measured with TMP as substrate.
  snapshot_sha256: 395efa643bafe0d5ea9eab28f374ec6c7cd7b950f5415841b6a2b365229c9415
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-tag
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933 https://doi.org/10.1093/nar/gkt933
  locator: LoQAtE methods, GFP library and manual localization scoring.
  summary: The library expresses C-terminal GFP fusions under native promoters. A
    below-threshold score means the screen could not assign a location from the signal
    in that condition.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-yc
  kind: primary_source
  reference: PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/sites/molgen.loqate/files/proteomesummarylatestversion.xlsx
  locator: LoQAtE, Sheet1, row 4679 (YJR142W), columns A, F, K, P, U, V and AA.
  summary: The GFP screen scored Yjr142w in the cytosol after treatment with DTT or
    hydrogen peroxide and during starvation. The control, Pup2-DAmP and MA3 signals
    fell below threshold.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-pv
  kind: primary_source
  reference: PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/sites/molgen.loqate/files/proteomesummarylatestversion.xlsx
  locator: LoQAtE, Sheet1, row 2380 (PHO3), columns A–C, F, K, P, U, V and AA.
  summary: The atlas assigned the PHO3 fusion to the vacuole under all six conditions.
    The annotation in the description column concerns periplasmic function. The images
    alone cannot establish the activity or integrity of the fusion.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-yf
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 2562, A–G and M.
  summary: Across six maps, the mean fraction of P47173 (YJR142W) recovered in the
    cytosol was 99.07% with a standard deviation of 0.96 percentage points. Column
    C gives an ambiguous reference classification.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-cf
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, rows 795 and 2562,
    A–G and M.
  summary: The same six maps recovered a mean of 98.64% of Cto1 and 99.07% of Yjr142w
    in the cytosolic fraction. Recovery in the same fraction does not demonstrate
    transfer of TMP between the two proteins.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: context_only
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-link
  kind: database
  reference: RHEA:27999 https://www.rhea-db.org/rhea/27999
  locator: Rhea RDF, 27998 citation for PMID 2407294 and 27999 substrates and products.
  summary: Rhea associates the study of the yeast PHO3 phosphatase with this reaction
    family. The forward equation releases one phosphate and retains one on the thiamine
    moiety.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-58937
  kind: database
  reference: RHEA:27999 https://www.rhea-db.org/rhea/27999
  locator: Rhea RDF, 27999 rh:substrates, 27998_L rh:contains1, Participant_27998_compound_5328
    rh:compound, Compound_5328 rh:chebi.
  summary: Rhea 27999 assigns thiamine diphosphate (CHEBI:58937) to the substrates
    with coefficient one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-15377
  kind: database
  reference: RHEA:27999 https://www.rhea-db.org/rhea/27999
  locator: Rhea RDF, 27999 rh:substrates, 27998_L rh:contains1, Participant_27998_compound_1283
    rh:compound, Compound_1283 rh:chebi.
  summary: Rhea 27999 assigns water (CHEBI:15377) to the substrates with coefficient
    one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-37575
  kind: database
  reference: RHEA:27999 https://www.rhea-db.org/rhea/27999
  locator: Rhea RDF, 27999 rh:products, 27998_R rh:contains1, Participant_27998_compound_5658
    rh:compound, Compound_5658 rh:chebi.
  summary: Rhea 27999 assigns thiamine phosphate (CHEBI:37575) to the products with
    coefficient one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-43474
  kind: database
  reference: RHEA:27999 https://www.rhea-db.org/rhea/27999
  locator: Rhea RDF, 27999 rh:products, 27998_R rh:contains1, Participant_27998_compound_5518
    rh:compound, Compound_5518 rh:chebi.
  summary: Rhea 27999 assigns phosphate (CHEBI:43474) to the products with coefficient
    one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-15378
  kind: database
  reference: RHEA:27999 https://www.rhea-db.org/rhea/27999
  locator: Rhea RDF, 27999 rh:products, 27998_R rh:contains1, Participant_27998_compound_3249
    rh:compound, Compound_3249 rh:chebi.
  summary: Rhea 27999 assigns a proton (CHEBI:15378) to the products with coefficient
    one.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-challenge
  kind: primary_source
  reference: DOI:10.1042/BJ20130516 https://www.academia.edu/14831774/A_cross_kingdom_Nudix_enzyme_that_pre_empts_damage_in_thiamin_metabolism
  locator: Figures 4 and 5, growth and metabolite comparisons, selected reader lines
    76–81.
  summary: In the BY4741 oxythiamine challenge, overexpression of YJR142W maintained
    more ThDP and a higher ThDP to thiamine ratio than the empty vector. The fluorescence
    method measures thiochromes and cannot quantify oxythiamine or its phosphates.
  snapshot_sha256: 96f9b894ff6595cfc6053614a86c1769b1a293cbc9d613aa369807d5130123a1
  support: context_only
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-replicates
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx
  locator: Supplementary Data 3, MC split, rows 333 and 4237, columns B, O, Q and
    S.
  summary: The detailed fractionation sheet reproduces the six-map recovery means
    and standard deviations for P47173 and P25616. These rows and Supplementary Data
    1 summarize the same experiments.
  snapshot_sha256: 95f0a55f7e759e5f0ab46c3e99b8eb2c1f72bf9081db6542177c54b139a2bc0b
  support: context_only
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thdp-group
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx
  locator: Supplementary Data 3, MC split, rows 1587–1590, columns B and F.
  summary: Four entries share the group P24031, P00635, P38693 and P35842. This measurement
    cannot locate Pho3 separately from Pho5, Pho12 and Pho11.
  snapshot_sha256: 95f0a55f7e759e5f0ab46c3e99b8eb2c1f72bf9081db6542177c54b139a2bc0b
  support: context_only
  accessed_at: '2026-12-29T11:01:02.207314Z'
- evidence_id: thi3-study-reg
  kind: database
  reference: UniProtKB:Q07471 https://www.uniprot.org/uniprotkb/Q07471/entry
  locator: results[0], genes[0], organism, uniProtKBCrossReferences[16,19] and sequence,
    position 488
  summary: S288C THI3 at YDL080C encodes a 609-residue protein with Asn488. The entry
    links GeneID 851479 and SGD S000002238.
  snapshot_sha256: 2f6b0763cfdd3497862c82ba11049beaca2ebec9d4e4261389a27e2cdb07a3c2
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-pdc
  kind: database
  reference: UniProtKB:P32896 https://www.uniprot.org/uniprotkb/P32896/entry
  locator: results[0], genes[0], organism, uniProtKBCrossReferences[19,22] and sequence
  summary: S288C PDC2 at YDR081C encodes a 925-residue protein. The entry links GeneID
    851654 and SGD S000002488.
  snapshot_sha256: 0cd4dcd4a72049fc020f64697999470f53577afa69d7037ea3fed9950f4e866e
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-two
  kind: database
  reference: UniProtKB:P38141 https://www.uniprot.org/uniprotkb/P38141/entry
  locator: results[0], genes[0], organism, uniProtKBCrossReferences[14,17] and sequence
  summary: S288C THI2 at YBR240C encodes a 450-residue protein. The entry links GeneID
    852542 and SGD S000000444.
  snapshot_sha256: 4795d42da3221bcbec107912f83c5bd864fa7a28bb54b662485dc316579528d9
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-host
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: pp. 3992–3993, yeast strains and reporter methods, Table 1 and Figure 1
    legend
  summary: NKC25 carries a THI3 deletion in Y187. The one-hybrid assay measured the
    MEL1 reporter through secreted alpha-galactosidase activity, normalized to culture
    density. The plotted values average two experiments.
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-pad
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: p. 3993, Table 1, pAS2-PDC2 and pACT2-PDC2, and Figures 1–2
  summary: The one-hybrid assay tethered Pdc2 through the Gal4 DNA-binding domain.
    The two-hybrid assay paired Pdc2 fused to the activation domain with Thi3 fused
    to the DNA-binding domain.
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-tad
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: p. 3993, Table 1, pAS2-THI2 and pACT2-THI2, and Figures 1–2
  summary: The one-hybrid assay used Thi2 fused to the Gal4 DNA-binding domain. In
    the two-hybrid comparison Thi2 carried the activation domain and Thi3 the DNA-binding
    domain.
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-pact
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: p. 3993, Figure 1, pAS2-PDC2 in Y187 and NKC25
  summary: The Pdc2 reporter rose at low thiamine in Y187. In the thi3 deletion strain
    both bars remained near the high-thiamine value of Y187. The Thi3 fusion alone
    gave little activity in Y187.
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-tact
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: p. 3993, Figure 1, pAS2-THI2 in Y187 and NKC25
  summary: Low thiamine raised reporter activity with tethered Thi2 in Y187. The thi3
    deletion retained similar activity at both thiamine levels, close to the lower
    Y187 value.
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-pbind
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: p. 3993, Figure 2, pACT2-PDC2 with empty, wild-type and N488D partners,
    and section 3.2
  summary: The Thi3 and Pdc2 pair gave much more reporter activity at low thiamine.
    The N488D pair gave high activity under both conditions. Pdc2 itself has activation
    activity, which limits interpretation of the signal as a measure of binding.
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-tbind
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: p. 3993, Figure 2, pACT2-THI2 with pAS2-1 or pAS2-THI3
  summary: The two-hybrid signal with Thi3 and Thi2 exceeded the empty binding-domain
    control and was higher at low thiamine. The response was smaller than for the
    Thi3 and Pdc2 pair.
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-pull
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: pp. 3992–3994, Table 1, pYES2/NT and pTNT constructs, and Figure 3, input
    and resin controls
  summary: Radiolabeled Pdc2 residues 407–925 were retained with N-terminal His6–Thi3
    and His6–Thi3 N488D. Adding thiamine diphosphate and magnesium together reduced
    recovery with wild type and had little effect with N488D. The experiment cannot
    separate the two additions.
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-fragment
  kind: primary_source
  reference: PMID:19013460 https://doi.org/10.1016/j.febslet.2008.10.051
  locator: p. 3995, Figure 4, rows 1–925 and 407–581 and growth caveat in the legend
  summary: At low thiamine the full-length Pdc2 one-hybrid values were 0.57 in Y187
    and 0.23 without THI3. The 407–581 fusion gave 4.1 and 3.7, with two-hybrid signal
    0.01 versus 0.79 for full length. The authors extended growth for the short fusion
    in Y187.
  snapshot_sha256: 84f3bfe56e2e2aed3f04d01d537b6e23f6d8fbb10d6d8d82d292260aaf27f27c
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-allele
  kind: primary_source
  reference: PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/
  locator: p. 3, THI3 sequence comparison, and pp. 4–5, allele replacement
  summary: The 59A and S288C Thi3 proteins have 621 and 609 residues, respectively.
    The authors report three amino acid substitutions and a reading frame difference
    from residue 605. The replacement in 59A tests the allele as a whole.
  snapshot_sha256: 0677e5128f742cf9d8c2dc0c2a00427121e0e489b073f8d76485b53d505835af
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-group
  kind: primary_source
  reference: PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/
  locator: pp. 2–3, chromosome IV expression locus and Table 1, THI11, THI12 and THI13
  summary: The study reports that 59A lacks THI5. Cross-hybridization prevented the
    authors from resolving THI11, THI12 and THI13 on the array. They treated these
    genes as one expression response.
  snapshot_sha256: 0677e5128f742cf9d8c2dc0c2a00427121e0e489b073f8d76485b53d505835af
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-loss
  kind: primary_source
  reference: PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/
  locator: p. 5, comparison of 59A, the THI3 replacement and the deletion strain
  summary: The authors report that 59A lacking THI3 required exogenous thiamine. They
    compared this strain with the parent and a 59A derivative carrying the S288C allele
    of THI3.
  snapshot_sha256: 0677e5128f742cf9d8c2dc0c2a00427121e0e489b073f8d76485b53d505835af
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-rna
  kind: primary_source
  reference: PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/
  locator: pp. 5–6, Figure 5, top panel, 24 and 20 °C
  summary: The relative RNA signal labeled THI11 fell by about 2.5 log units at 24
    °C when the S288C allele replaced THI3 in 59A. Deletion lowered it further. At
    20 °C both derivatives also gave lower signals than 59A.
  snapshot_sha256: 0677e5128f742cf9d8c2dc0c2a00427121e0e489b073f8d76485b53d505835af
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-scale
  kind: primary_source
  reference: PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/
  locator: pp. 9–10, Table 2, THI11 assay, and quantitative PCR normalization
  summary: The authors list one primer pair for the THI11 measurement and normalize
    to UBC6. They set the lowest THI11 replicate in the THI3 deletion to zero. The
    plotted scale cannot establish absolute transcript absence.
  snapshot_sha256: 0677e5128f742cf9d8c2dc0c2a00427121e0e489b073f8d76485b53d505835af
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-cis
  kind: primary_source
  reference: PMID:25494835 https://pmc.ncbi.nlm.nih.gov/articles/PMC4299793/
  locator: pp. 4 and 6, Figures 3B and 4, THI7 expression in the segregants
  summary: The S288C THI7 allele was associated with higher THI7 array signal. Within
    each THI7 allele group the average signal was higher with THI3 from 59A. Segregants
    varied within the groups.
  snapshot_sha256: 0677e5128f742cf9d8c2dc0c2a00427121e0e489b073f8d76485b53d505835af
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-THI13
  kind: database
  reference: Entrez:851353 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=851353&rettype=xml
  locator: NCBI Gene XML, Gene-ref locus, locus tag and Gene-commentary transcript
    accession and version
  summary: The S288C THI13 gene at YDL244W links to the reference transcript NM_001180304.1.
  snapshot_sha256: c87bd14a31fcaa59225e9bdef342ba5cddc3dfea6b4662204e67e930f96a9da3
  support: context_only
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-THI11
  kind: database
  reference: Entrez:853621 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=853621&rettype=xml
  locator: NCBI Gene XML, Gene-ref locus, locus tag and Gene-commentary transcript
    accession and version
  summary: The S288C THI11 gene at YJR156C links to the reference transcript NM_001181814.3.
  snapshot_sha256: 85c9b4064821e0db4559eab4b3de59f360827282056802652aad4b6e66c47623
  support: context_only
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-THI12
  kind: database
  reference: Entrez:855384 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=855384&rettype=xml
  locator: NCBI Gene XML, Gene-ref locus, locus tag and Gene-commentary transcript
    accession and version
  summary: The S288C THI12 gene at YNL332W links to the reference transcript NM_001183170.1.
  snapshot_sha256: 1288b3c38df3e1a521db6f5f6d9c45d4787a349a695aeb7081ae5bab69d8c673
  support: context_only
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-THI5
  kind: database
  reference: Entrez:850486 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=850486&rettype=xml
  locator: NCBI Gene XML, Gene-ref locus, locus tag and Gene-commentary transcript
    accession and version
  summary: The S288C THI5 gene at YFL058W links to the reference transcript NM_001179909.1.
  snapshot_sha256: 40b9b98aabf6f061b6ec55f48763b8b7e3195aa9e472e37c9eaa0421005008bf
  support: context_only
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-chip4
  kind: primary_source
  reference: PMID:22404710 https://doi.org/10.1111/j.1574-6968.2012.02543.x
  locator: pp. 143–144, Fig. 1c–d, THI4 in YPH500 and NKC18. See Table 1 for the tagged
    proteins.
  summary: Loss of THI3 reduced the recovery of THI4 promoter DNA with V5-tagged Thi2
    and, separately, V5-tagged Pdc2. Neither assay immunoprecipitated Thi3.
  snapshot_sha256: 84c0fe453f4ad0b4033337afbb4f67744fe840c68b982d2856a21f6a67969903
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-chip20
  kind: primary_source
  reference: PMID:22404710 https://doi.org/10.1111/j.1574-6968.2012.02543.x
  locator: pp. 143–144, Fig. 1c–d, THI20 in YPH500 and NKC18. See Table 1 for the
    tagged proteins.
  summary: Loss of THI3 reduced the recovery of THI20 promoter DNA with V5-tagged
    Thi2 and, separately, V5-tagged Pdc2. Neither assay immunoprecipitated Thi3.
  snapshot_sha256: 84c0fe453f4ad0b4033337afbb4f67744fe840c68b982d2856a21f6a67969903
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-tpull
  kind: primary_source
  reference: PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x
  locator: pp. 473–475, Fig. 7, wild type, N488D, resin control and input.
  summary: Radiolabeled Thi2 was recovered with His-tagged Thi3. With wild-type Thi3
    the signal was weaker when TDP and magnesium were present together. The experiment
    varied both compounds together, so it cannot isolate a TDP effect.
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-ref-THI13
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/NM_001180304.1
  locator: S288C THI13, YDL244W, RefSeq NM_001180304.1, ORIGIN positions 210–267,
    compared with Brion et al., Table 2.
  summary: THI13 has both exact assay sites in the reference mRNA. The entire 58-base
    interval matches between THI11 and THI13. The primer designations in the table
    run opposite to the reference transcript orientation.
  snapshot_sha256: e651e2c7b7a9eba628c9292aaa6660a3f8bd805c8e8fad55bdad156d3d3da999
  support: context_only
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-ref-THI11
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/NM_001181814.3
  locator: S288C THI11, YJR156C, RefSeq NM_001181814.3, ORIGIN positions 210–267,
    compared with Brion et al., Table 2.
  summary: THI11 has both exact assay sites in the reference mRNA. The entire 58-base
    interval matches between THI11 and THI13. The primer designations in the table
    run opposite to the reference transcript orientation.
  snapshot_sha256: 1c52b8801f123673e243fee02f37cf1097bf73baa1b39735c39e9bd06c55c41b
  support: context_only
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-ref-THI12
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/NM_001183170.1
  locator: S288C THI12, YNL332W, RefSeq NM_001183170.1, ORIGIN positions 210–267,
    compared with Brion et al., Table 2.
  summary: THI12 has one difference at position 264 relative to one published assay
    site and an exact match at the other site. A single difference does not exclude
    a contribution to the measured signal.
  snapshot_sha256: e5a2fe9fe3dbe7f022db18343f5c38733f04fc53b29cccc2b49695788e9302de
  support: context_only
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: thi3-study-ref-THI5
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/NM_001179909.1
  locator: S288C THI5, YFL058W, RefSeq NM_001179909.1, ORIGIN positions 210–267, compared
    with Brion et al., Table 2.
  summary: THI5 has one difference at position 264 relative to one published assay
    site and an exact match at the other site. A single difference does not exclude
    a contribution to the measured signal.
  snapshot_sha256: 7012aa64de704b1670920b729d3875fab306a94e7c8011b192247c7c059099ac
  support: context_only
  accessed_at: '2026-12-29T14:02:00.172309Z'
- evidence_id: snz-study-id3
  kind: database
  reference: UniProtKB:P43545 https://www.uniprot.org/uniprotkb/P43545/entry
  locator: P43545, organism, genes[0], sequence and cross-references 3, 15 and 18,
    counting from zero.
  summary: S288C SNZ3 at YFL059W encodes a 298-residue protein with Val266. The entry
    links to SGD S000001835, GeneID 850485 and RefSeq NP_116596.1.
  snapshot_sha256: 58d3e709fa75f99f6702ed6e53e7b4bb5b54bec16e8821e10b97233c1ce3595f
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-id2
  kind: database
  reference: UniProtKB:P53824 https://www.uniprot.org/uniprotkb/P53824/entry
  locator: P53824, organism, genes[0], sequence and cross-references 4, 15 and 18,
    counting from zero.
  summary: S288C SNZ2 at YNL333W encodes a 298-residue protein with Ile266. The entry
    links to SGD S000005277, GeneID 855383 and RefSeq NP_014066.1.
  snapshot_sha256: 5837b0aa28808ea46894cc02e38ddc7c0e97e6ddd6bc43178e7aaf10e3dc1e3b
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-glut3
  kind: database
  reference: UniProtKB:P43545 https://www.uniprot.org/uniprotkb/P43545/entry
  locator: P43545, catalytic activity, reactionCrossReferences and reaction evidence.
  summary: UniProt assigns the glutamine reaction RHEA:31507 by similarity to Snz1
    (Q03148, ECO:0000250). The equation includes glutamate and three waters among
    the products.
  snapshot_sha256: 58d3e709fa75f99f6702ed6e53e7b4bb5b54bec16e8821e10b97233c1ce3595f
  support: context_only
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-glut2
  kind: database
  reference: UniProtKB:P53824 https://www.uniprot.org/uniprotkb/P53824/entry
  locator: P53824, catalytic activity, reactionCrossReferences and reaction evidence.
  summary: UniProt assigns the glutamine reaction RHEA:31507 by similarity to Snz1
    (Q03148, ECO:0000250). The equation includes glutamate and three waters among
    the products.
  snapshot_sha256: 5837b0aa28808ea46894cc02e38ddc7c0e97e6ddd6bc43178e7aaf10e3dc1e3b
  support: context_only
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-reaction
  kind: database
  reference: RHEA:26406 https://www.rhea-db.org/rhea/26406
  locator: Rhea 142, reaction 26406, substrates 26405_L and products 26405_R, contains1
    and contains4.
  summary: The balanced reaction consumes one aldehydo-D-ribose 5-phosphate, one D-glyceraldehyde
    3-phosphate and one ammonium. It yields one pyridoxal 5′-phosphate, one hydrogenphosphate,
    four waters and one hydron.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-chem
  kind: database
  reference: RHEA:26406 https://www.rhea-db.org/rhea/26406
  locator: Rhea 142, sides 26405_L and 26405_R, compound links 6214, 6062, 1012, 3641,
    5518, 1283 and 3249.
  summary: The three substrates map to CHEBI:58273, CHEBI:59776 and CHEBI:28938. The
    products map to CHEBI:597326, CHEBI:43474, CHEBI:15377 and CHEBI:15378. The PLP
    product is a discrete molecule.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-strain
  kind: primary_source
  reference: PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/
  locator: PMC6385983.1, Strains, Media and Chemicals, Yeast, and first paragraph
    of Results and Discussion.
  summary: YJF153 derives from YPS163 and has a functional THI3 allele. The authors
    distinguish its thiamine response from that of S288C. The gene deletion results
    concern the YJF153 background.
  snapshot_sha256: f8489842026ddcbdb7a6d7d4ed598bee6da0bb882bcfd83d4a930ce82eb805d1
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-loci
  kind: primary_source
  reference: PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/
  locator: PMC6385983.1, Table 1, DMy51, DMy52, DMy54 and DMy56, and Genetic Techniques.
  summary: Of the three SNZ genes, DMy51 retains SNZ2, DMy56 retains SNZ3 and DMy54
    retains SNZ1. DMy52 lacks all three. The authors distinguished the SNZ2 and SNZ3
    disruptions by PCR.
  snapshot_sha256: f8489842026ddcbdb7a6d7d4ed598bee6da0bb882bcfd83d4a930ce82eb805d1
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-sole3
  kind: primary_source
  reference: PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/
  locator: PMC6385983.1, Figure 3C, D and F and corresponding legend.
  summary: In minimal vitamin dextrose medium without added thiamine or pyridoxine,
    the strain retaining SNZ3 alone grew, whereas the triple deletion showed little
    growth. The single snz3 deletion also grew.
  snapshot_sha256: f8489842026ddcbdb7a6d7d4ed598bee6da0bb882bcfd83d4a930ce82eb805d1
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-sole2
  kind: primary_source
  reference: PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/
  locator: PMC6385983.1, Figure 3B, D and G and corresponding legend.
  summary: In minimal vitamin dextrose medium without added thiamine or pyridoxine,
    the strain retaining SNZ2 alone grew, whereas the triple deletion showed little
    growth. The single snz2 deletion also grew.
  snapshot_sha256: f8489842026ddcbdb7a6d7d4ed598bee6da0bb882bcfd83d4a930ce82eb805d1
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-bypass
  kind: primary_source
  reference: PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/
  locator: PMC6385983.1, Figure 3H and paragraph after Figure 4 in Results and Discussion.
  summary: With SNZ1 alone, growth was poor on minimal vitamin dextrose. Thiamine
    or pyridoxine restored growth. The HMP curve rose later than the vitamin controls.
    The text reports rescue by HMP and no rescue by the thiazole moiety.
  snapshot_sha256: f8489842026ddcbdb7a6d7d4ed598bee6da0bb882bcfd83d4a930ce82eb805d1
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-media
  kind: primary_source
  reference: PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/
  locator: PMC6385983.1, Figure 2A, SD-PN-Thi, and Figure 3H, unsupplemented MVD.
  summary: The snz2 snz3 double mutant showed residual growth on the double dropout
    plate. Its liquid growth curve stayed near baseline on minimal vitamin dextrose.
    The assays differ in medium and readout.
  snapshot_sha256: f8489842026ddcbdb7a6d7d4ed598bee6da0bb882bcfd83d4a930ce82eb805d1
  support: context_only
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-rna
  kind: primary_source
  reference: PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/
  locator: PMC6385983.1, Reverse transcription-quantitative-PCR and Figures 3E–G and
    4.
  summary: Added thiamine reduced the pooled SNZ2/3 RNA signal roughly tenfold. The
    assay combined both paralogs. Strains lacking SNZ1 grew poorly with thiamine alone
    and grew with both vitamins.
  snapshot_sha256: f8489842026ddcbdb7a6d7d4ed598bee6da0bb882bcfd83d4a930ce82eb805d1
  support: context_only
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-tag
  kind: primary_source
  reference: PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/
  locator: PMC6385983.1, Protein purification and Results and Discussion, section
    on Snz3p activity in vitro.
  summary: The authors purified a hexahistidine-tagged protein assigned to SNZ3 and
    removed the tag before measuring activity. The paper does not establish a complete
    sequence match to S288C P43545.
  snapshot_sha256: f8489842026ddcbdb7a6d7d4ed598bee6da0bb882bcfd83d4a930ce82eb805d1
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-assay
  kind: primary_source
  reference: PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/
  locator: PMC6385983.1, PLP synthase assay and Figure 7A–B legend.
  summary: The assay followed PLP formation at 414 nm with ribose 5-phosphate, D/L-glyceraldehyde
    3-phosphate and ammonium sulfate. The listed reaction mixture contained purified
    Snz3 without a glutaminase partner.
  snapshot_sha256: f8489842026ddcbdb7a6d7d4ed598bee6da0bb882bcfd83d4a930ce82eb805d1
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-rates
  kind: primary_source
  reference: PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/
  locator: PMC6385983.1, Figure 7A–B, fitted curves and inset values.
  summary: The fitted apparent Km values were 0.086 mM for ribose 5-phosphate and
    0.29 mM for the D/L triose phosphate mixture. The corresponding turnover numbers
    were 0.044 and 0.042 per minute.
  snapshot_sha256: f8489842026ddcbdb7a6d7d4ed598bee6da0bb882bcfd83d4a930ce82eb805d1
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-scope
  kind: primary_source
  reference: PMID:30498136 https://pmc.ncbi.nlm.nih.gov/articles/PMC6385983/
  locator: PMC6385983.1, Results and Discussion, interpretation of Figure 3H, and
    Conclusions.
  summary: The authors propose that the additional PLP demand arises in synthesis
    of the pyrimidine moiety of thiamine. The yeast growth assays do not identify
    which Thi5 family member uses that PLP.
  snapshot_sha256: f8489842026ddcbdb7a6d7d4ed598bee6da0bb882bcfd83d4a930ce82eb805d1
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-figure-2
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6385983.1/335f2.jpg
  locator: Figure 2A, lower right, synthetic dextrose double dropout plate.
  summary: The snz2 snz3 row shows weak growth at the lower dilutions while the triple
    deletion shows no comparable spot. The plate assay has a different medium and
    readout from the liquid assay.
  snapshot_sha256: 786c70900c00834756ad7648804141d928afa80b57d965b116693005fddd7dcb
  support: context_only
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-figure-3
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6385983.1/335f3.jpg
  locator: Figure 3D, F, G and H, open circles and diamonds.
  summary: In F and G the unsupplemented cultures grew, unlike the triple deletion
    in D. In H, HMP raised the endpoint above the unsupplemented culture. The HMP
    curve lagged behind the vitamin controls.
  snapshot_sha256: 417de6a4e19d559125f422da3b1de04108e4584b9d7fc80e560392449070e417
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-figure-4
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6385983.1/335f4.jpg
  locator: Figure 4, pooled RNA axis and confidence intervals.
  summary: The intervals for thiamine alone and both vitamins fall below one. The
    interval for pyridoxine alone spans one. The plot cannot resolve separate responses
    of SNZ2 and SNZ3.
  snapshot_sha256: b1850cc3a1f9480f76d2004b26c2eace0c5e49d2eb604b586abe300752768ea2
  support: context_only
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-figure-7
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6385983.1/335f7.jpg
  locator: Figure 7A and B, substrate labels and fitted parameters.
  summary: Both panels show PLP production rates that approach plateaus. Panel A gives
    0.086 mM for ribose 5-phosphate. Panel B gives 0.29 mM for glyceraldehyde 3-phosphate.
    The legend identifies the triose as a D/L mixture.
  snapshot_sha256: 53208b38c83f0420f19c63d9313eca1c85c8b5553a9bcb6e12886be8ecf034bc
  support: supports
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-pho-report
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6027888.1/PMC6027888.1.xml
  locator: PMID 29748198, Figure 6 and caption, thiamine diphosphate readout.
  summary: The left panel measures growth on thiamine diphosphate in a heterologous
    host. It does not quantify thiamine monophosphate or establish cytosolic hydrolysis
    in Saccharomyces cerevisiae.
  snapshot_sha256: b25a0b93d5faf3258f7ce655d4c81b8fe3ec528cc6f2de64dbf06993f0edb32a
  support: context_only
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: snz-study-pho-panel
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6027888.1/2333f6.jpg
  locator: PMID 29748198, Figure 6, S. cerevisiae PHO3 and PHO5 rows, left and right
    panels.
  summary: In Figure 6 the S. cerevisiae PHO3 and PHO5 rows differ for the thiamine
    diphosphate growth readout. The generic PNPP phosphatase comparison is marked
    NS. PHO8 and PHO11 are outside this comparison.
  snapshot_sha256: 3e2ffac694319f88d71d0028e8a5cedcbdfa16c67f3b2dd95c9437d071a14538
  support: context_only
  accessed_at: '2026-12-29T22:12:17.035371Z'
- evidence_id: thi5-iron-iron
  kind: database
  reference: UniProtKB:P43534 https://rest.uniprot.org/uniprotkb/P43534.json
  locator: P43534, comments[2], cofactors[0], and sequence, residues 195–199.
  summary: The reviewed Thi5 entry cites the yeast study PMID 23048037 for iron cation
    (CHEBI:24875) with experimental evidence code ECO:0000269. Its sequence has CCCFC
    at positions 195–199.
  snapshot_sha256: 554d4d60fac2edd2df0d307c900413df8a71b0b332bbff977f46277310b9df8b
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-inferred
  kind: database
  reference: UniProtKB:Q07748 https://rest.uniprot.org/uniprotkb/Q07748.json
  locator: Q07748, comments[2], cofactors[0], evidence and sequence, residues 195–199.
  summary: Thi13 also has CCCFC at positions 195–199. The iron annotation cites P43534
    with ECO:0000250, a transfer by sequence similarity.
  snapshot_sha256: 083b990fa7e6b7a098c86b7d09c6b432e6af93a987c29db7176faf94ab3e6bc8
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-prep
  kind: primary_source
  reference: PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/
  locator: Experimental Procedures, cloning and purification of THI5p and Ferrozine
    Assay.
  summary: The investigators expressed full-length S. cerevisiae YFL058W in E. coli.
    They used untagged Thi5 for biochemistry and a C-terminal hexahistidine tag for
    crystallization. They released iron with acid and added ascorbate before the ferrozine
    measurement.
  snapshot_sha256: b94787824aaa7f8062d7ca208721cd3bef374442cc019f36a3c8d74371db0950
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-standards
  kind: primary_source
  reference: PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/
  locator: Table 2, ferrous ammonium sulfate, manganese, nickel and wild-type THI5p
    columns.
  summary: The absorbance at 593 nm was 0.041 ± 0.001 for 100 nmol wild-type Thi5.
    The 2 and 5 nmol iron standards gave 0.032 ± 0.001 and 0.089 ± 0.001. Manganese
    and nickel each gave 0.000 at 100 nmol.
  snapshot_sha256: b94787824aaa7f8062d7ca208721cd3bef374442cc019f36a3c8d74371db0950
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-cys
  kind: primary_source
  reference: PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/
  locator: Table 2, rows N and A593, mutant THI5p columns C196A and C199A.
  summary: At 100 nmol protein, C196A gave an absorbance of 0.009 ± 0.002 and C199A
    gave 0.012 ± 0.002 at 593 nm. Both readings fell below the lowest positive iron
    standard. The table gives no values for C195A or C197A.
  snapshot_sha256: b94787824aaa7f8062d7ca208721cd3bef374442cc019f36a3c8d74371db0950
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-pocket
  kind: primary_source
  reference: PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/
  locator: Table 2, mutant THI5p columns K62A and H66A, compared with wild type and
    the 2 nmol standard.
  summary: The K62A and H66A variants also gave lower ferrozine signals than wild
    type. At 100 nmol protein the absorbances were 0.025 ± 0.001 and 0.015 ± 0.001,
    respectively. Both were below the 2 nmol iron standard.
  snapshot_sha256: b94787824aaa7f8062d7ca208721cd3bef374442cc019f36a3c8d74371db0950
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-plate
  kind: primary_source
  reference: PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/
  locator: Figure 5A–B and Results, Requirement of an Iron Atom for HMP-P Biosynthesis.
  summary: In RWY16, wild-type THI5 supported growth without added thiamine. C195A,
    C196A, C197A and C199A each failed to restore comparable growth. Yeast carrying
    each of the four variants grew with added thiamine.
  snapshot_sha256: b94787824aaa7f8062d7ca208721cd3bef374442cc019f36a3c8d74371db0950
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-rescue
  kind: primary_source
  reference: PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/
  locator: Figure 3C–D, PLP pocket and RWY16 complementation.
  summary: The structural panel places Lys62 and His66 near PLP. Without thiamine,
    the wild-type and Q164A controls rescued RWY16. Neither K62A nor H66A rescued
    growth. Both grew with added thiamine.
  snapshot_sha256: b94787824aaa7f8062d7ca208721cd3bef374442cc019f36a3c8d74371db0950
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-plp
  kind: primary_source
  reference: PMID:23048037 https://pubmed.ncbi.nlm.nih.gov/23048037/
  locator: Figure 3A–B and Results, spectral analysis and comparison with B6 vitamer
    standards.
  summary: Alkali shifted the absorption maximum from 425 to 400 nm. The released
    compound coeluted with the PLP standard. The authors found these features with
    both untagged and tagged Thi5.
  snapshot_sha256: b94787824aaa7f8062d7ca208721cd3bef374442cc019f36a3c8d74371db0950
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-4h65
  kind: database
  reference: DOI:10.2210/pdb4h65/pdb https://www.rcsb.org/structure/4H65
  locator: 4H65, _atom_site.type_symbol and auth_asym_id, SG atoms at author positions
    195, 196, 197 and 199.
  summary: Neither chain of the selenomethionine derivative models all four cysteine
    sulfur atoms together. The deposited coordinates contain no iron atom.
  snapshot_sha256: b6c5be5dc4cea9617a635ad4d5ce7939e1596eb5abd1c61673fe87e4089c99a5
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-4h67
  kind: database
  reference: DOI:10.2210/pdb4h67/pdb https://www.rcsb.org/structure/4H67
  locator: 4H67, _atom_site.type_symbol and auth_asym_id, SG atoms at author positions
    195, 196, 197 and 199.
  summary: Chains C, D, E and F of the eight Thi5 chains each model all four cysteine
    sulfur atoms. The deposited coordinates contain no iron atom.
  snapshot_sha256: 07d2794debb860b2292f4de35bcde56bb805771a21f8a4b46a0d7da09599bf60
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-4h6d
  kind: database
  reference: DOI:10.2210/pdb4h6d/pdb https://www.rcsb.org/structure/4H6D
  locator: 4H6D, _atom_site.type_symbol and auth_asym_id, SG atoms at author positions
    195, 196, 197 and 199.
  summary: All eight chains in the PLP-soaked crystal model the four cysteine sulfur
    atoms. The deposited coordinates contain no iron atom.
  snapshot_sha256: 96efe504823d067ef1e9b267ef5818baa68f1465cccdbd093b77f7c386f073f1
  support: supports
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-plate3
  kind: primary_source
  reference: PMID:23048037 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/eedb/3516776/fd00517edf0f/zbc0501231820003.jpg
  locator: Original Figure 3B–D, chromatogram and rescue assay.
  summary: The extracted vitamer peak aligns with PLP. Growth without thiamine is
    evident for wild type and Q164A. N11A, W12A, K62A and H66A lack comparable rescue.
  snapshot_sha256: 102f78e2f1a64e21fbf3a841d9ed7c88124d08145209fefdeb7d45c72772c020
  support: context_only
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thi5-iron-plate5
  kind: primary_source
  reference: PMID:23048037 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/eedb/3516776/3a22d3435f41/zbc0501231820005.jpg
  locator: Original Figure 5A–B, side chains and rescue assay.
  summary: Panel A labels C195, C196, C197, F198 and C199. Panel B shows growth with
    thiamine. Without it, only the wild type clearly rescues RWY16 across dilutions.
    The four mutants are C195A, C196A, C197A and C199A.
  snapshot_sha256: 24a3a2f2436ea83502358fb920ddc10db516d82f8d35a4e7623046237805159e
  support: context_only
  accessed_at: '2026-12-30T06:01:03.405711Z'
- evidence_id: thiamine-tpc1-id
  kind: database
  reference: UniProtKB:P53257 https://rest.uniprot.org/uniprotkb/P53257.json
  locator: P53257, organism, genes[0] and uniProtKBCrossReferences[18].
  summary: The reviewed S288C reference assigns TPC1 at YGR096W to SGD S000003328.
    This identifies the locus without establishing an exact sequence match to the
    experimental material.
  snapshot_sha256: 93c83bcf378ec87d74d70fd9d79daac3cf35a7e423b8a0b0c1ebf2b8727e7ca0
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-goa
  kind: database
  reference: UniProtKB:P53257 https://rest.uniprot.org/uniprotkb/P53257.json
  locator: P53257, uniProtKBCrossReferences[32, 34, 35] and FUNCTION.
  summary: The Tpc1 entry links the inner membrane, ThDP carrier function and mitochondrial
    transport process to direct assay annotations from SGD. The uptake annotation
    cites PMID 12411483, also examined here.
  snapshot_sha256: 93c83bcf378ec87d74d70fd9d79daac3cf35a7e423b8a0b0c1ebf2b8727e7ca0
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-function
  kind: database
  reference: GO:0090422 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0090422
  locator: QuickGO GO:0090422, definition and exact synonym.
  summary: This activity transfers thiamine pyrophosphate across a membrane. Thiamine
    diphosphate is an equivalent name for the cargo.
  snapshot_sha256: eebef48d3ad3154df140ba1b4dd5227cd64dfd97c3a741a7fb24b69c864a5ce1
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-process
  kind: database
  reference: GO:1990545 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A1990545
  locator: QuickGO GO:1990545, definition and reference.
  summary: The process covers either direction of ThDP movement across a mitochondrial
    membrane. Its definition cites PMID 12411483.
  snapshot_sha256: b4450e635cebc8f389ea9e000f1ca5e91fa8e25844ee38a33ee358d9fbceb99e
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-membrane
  kind: database
  reference: GO:0005743 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005743
  locator: QuickGO GO:0005743, name and definition.
  summary: The term denotes the inner lipid bilayer of the mitochondrial envelope.
  snapshot_sha256: a6f821c3ea53854e750a8603e38aed6f1c7e024c15e85c4b22ffbd9aa789fed7
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-construct
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Methods, expression of Tpc1p, and Results, Figure 1A, lanes 2–5.
  summary: The authors verified the yeast YGR096w coding insert in pMW7, expressed
    it in E. coli and confirmed the N terminus of the purified protein. They reconstituted
    this preparation in liposomes.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-control
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Results, reconstitution and substrate selectivity, Figure 1A–B.
  summary: Removing the Tpc1 expression vector eliminated detectable dATP exchange
    in the bacterial preparation. This control tests the tracer exchange assay.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-exchange
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Figure 1B and F and Results, inhibition of dATP uptake.
  summary: Internal ThDP or TMP supported the greatest labeled dATP uptake. Free thiamine
    gave little signal. The reported 0.23 and 0.27 mM values are inhibition constants
    for ThDP and TMP against dATP uptake. This assay did not measure the rate of TMP
    export from yeast mitochondria.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-transport
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Table I, experiment 1 and table note, and Methods, ThPP assay.
  summary: Vesicles containing recombinant Tpc1 and 20 mM ThDP at pH 6 released 0.08,
    0.13, 0.26, 0.47 and 0.60 µmol ThDP per mg protein in 60 minutes at external pH
    6, 6.5, 7, 7.5 and 8. The authors measured ThDP by reconstituting pyruvate decarboxylase
    activity.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-counter
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Table I, experiment 2, external substrates at 10 mM and pH 7 on both sides.
  summary: Release of ThDP in 60 minutes reached 0.61 µmol/mg with dATP and 0.65 with
    AMP, compared with 0.23 without added substrate. Values with adenosine, cAMP and
    NMN ranged from 0.19 to 0.24 µmol/mg. The table gives an example from three similar
    experiments.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-strain
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Methods, yeast strains and deletion, and Figure 5A.
  summary: The authors verified the TPC1 deletion in YPH499 by PCR and immunoblot.
    Wild-type mitochondria contained a band near 35 kDa that was absent from the mutant.
    Both samples retained the control ADP/ATP carrier.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-loc
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Figure 5B–C and Results, submitochondrial fractionation.
  summary: Tpc1 stayed in the membrane pellet after carbonate extraction. Digitonin
    released Tpc1 and the inner membrane marker Aac2 together at higher concentrations
    than the outer membrane marker Tom40.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-pool
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Figure 3C–D and accompanying Results, galactose minimal medium without
    thiamine.
  summary: Mitochondria from the TPC1 deletion strain contained about one eighth as
    much ThDP as wild type. The postmitochondrial supernatants showed no significant
    difference. The text reports near restoration of the mitochondrial pool by TPC1
    complementation.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-als
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Figure 3A and accompanying Results, mitochondrial extracts.
  summary: On galactose without thiamine, mitochondrial acetolactate synthase activity
    in the mutant was about one fifth of wild type. Adding ThDP to the assay largely
    restored activity.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-growth
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Figure 2A, glucose minimal medium.
  summary: Thiamine or the combination of valine and isoleucine restored growth of
    the deletion strain. Neither amino acid alone nor either thiazole precursor restored
    growth.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-ethanol
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Figure 3E–H and Figure 4, ethanol and galactose comparisons.
  summary: In minimal medium with ethanol and no thiamine, the deletion had no significant
    effect on mitochondrial ThDP or acetolactate synthase activity. Tpc1 abundance
    was low on ethanol relative to galactose.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-rich
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Figure 3I–J and accompanying Results, rich medium.
  summary: On rich galactose medium the deletion reduced mitochondrial ThDP while
    raising the postmitochondrial level about 7.5-fold. The authors found no comparable
    differences with ethanol or lactate.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-model
  kind: primary_source
  reference: PMID:12411483 https://pmc.ncbi.nlm.nih.gov/articles/PMC131080/
  locator: Discussion, paragraph proposing ThPP uptake and counterexchange.
  summary: The authors propose import of cytosolic ThDP and possible exchange for
    matrix TMP. For matrix hydrolysis they cite rat liver work and an unpublished
    yeast observation. They did not trace newly synthesized ThDP from Thi80 or demonstrate
    the proposed TMP return in yeast.
  snapshot_sha256: 307005b96acae23450ad7b25f0ad71ec08ec5e3b9335dba8131799fcd8eeeb2b
  support: supports
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-figure1
  kind: primary_source
  reference: PMID:12411483 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77f5/131080/12ded6a7e33d/cdf583f1.jpg
  locator: Figure 1, A–B and F.
  summary: The purified band is visible in lane 5. Preloading with either vitamin
    phosphate gave a large dATP uptake signal. Free thiamine gave little signal in
    either comparison.
  snapshot_sha256: 6ae4e089b0d764e3322d61e61a110489d00c6d7f8b4d44b06c50ec1a2541f70a
  support: context_only
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-figure2
  kind: primary_source
  reference: PMID:12411483 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77f5/131080/bf77e02c1ada/cdf583f2.jpg
  locator: Figure 2, A.
  summary: The mutant grows with both branched-chain amino acids together. Neither
    alone supports comparable growth. HET and thiazole also fail to restore growth.
  snapshot_sha256: c489c6930760284997eb8e9755bc6319b4a425203ec8e81e7a161e3df362398d
  support: context_only
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-figure3
  kind: primary_source
  reference: PMID:12411483 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77f5/131080/1b4257990045/cdf583f3.jpg
  locator: Figure 3, A, C–E and G–J.
  summary: The mutant loses mitochondrial ThDP and enzyme activity on galactose without
    thiamine. The mitochondrial difference disappears on ethanol. On rich galactose
    medium the supernatant signal increases.
  snapshot_sha256: b9710c1e2f92d9b87d327e5e4510728ecd06a4f2b255d516482cee405d069fce
  support: context_only
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-figure4
  kind: primary_source
  reference: PMID:12411483 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77f5/131080/878f4dc9ee10/cdf583f4.jpg
  locator: Figure 4, carbon source comparison.
  summary: The galactose signal is much larger than the ethanol signal. The plot compares
    protein abundance across growth conditions.
  snapshot_sha256: 60f31ead0071daa6c15e6333103844996df185fafb175b4371fe1c333ee42499
  support: context_only
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-tpc1-figure5
  kind: primary_source
  reference: PMID:12411483 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77f5/131080/65e01a6cbb51/cdf583f5.jpg
  locator: Figure 5, A–C.
  summary: The Tpc1 band disappears in the deletion lane. Tpc1 stays in the carbonate
    pellet and follows Aac2 during detergent extraction. Tom40 is extracted earlier.
  snapshot_sha256: d2c810d265c047bac59cad8946d98b12428a523fd57265c902c1f6193323a043
  support: context_only
  accessed_at: '2026-12-30T12:59:07.413917Z'
- evidence_id: thiamine-stress-het
  kind: primary_source
  reference: PMID:1849514 https://pubmed.ncbi.nlm.nih.gov/1849514/
  locator: p. 2718, Table 1, hydroxyethylthiazole kinase row and footnote. See p.
    2717 for the extracts.
  summary: After growth without or with 0.2 µM thiamine, hydroxyethylthiazole kinase
    activity fell from 26.6 to 2.9 in IFO 10482 and from 28.6 to 25.1 in its thi80-1
    derivative NTR7. These are means of two experiments in nmol per mg protein per
    30 min.
  snapshot_sha256: 1f8ba5dda3a8c68666158dd29fc213f1181f5316c30f2db324a089046a94071d
  support: supports
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-contrast
  kind: primary_source
  reference: PMID:1849514 https://pubmed.ncbi.nlm.nih.gov/1849514/
  locator: p. 2718, Table 1 and comparison in the first column.
  summary: With added thiamine, NTR7 retained 87.8% of hydroxyethylthiazole kinase
    activity and 39.5% of thiamine-phosphate pyrophosphorylase activity relative to
    growth without added thiamine. The separate pyrophosphokinase row gives only one
    activity per strain.
  snapshot_sha256: 1f8ba5dda3a8c68666158dd29fc213f1181f5316c30f2db324a089046a94071d
  support: supports
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-contents
  kind: primary_source
  reference: PMID:1849514 https://pubmed.ncbi.nlm.nih.gov/1849514/
  locator: p. 2718, Table 2, intracellular concentrations and footnote.
  summary: Mean intracellular TMP rose from 2.4 to 8.0 µM in the parent and from 2.4
    to 5.4 µM in NTR7 when the growth medium contained 0.2 µM thiamine. Diphosphate
    rose from 41.1 to 106.7 µM and from 37.0 to 59.8 µM, respectively. Each value
    represents two experiments.
  snapshot_sha256: 1f8ba5dda3a8c68666158dd29fc213f1181f5316c30f2db324a089046a94071d
  support: context_only
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-design
  kind: primary_source
  reference: PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x
  locator: Table 1, growth conditions and stress treatments, and Figure 2 caption.
  summary: The wild type was BY4741. The authors distinguished early and late log
    phase at optical densities near 0.3 and 1.2. They used 1 mM peroxide or 1 M sorbitol
    for 30 minutes before RNA analysis and one hour before enzyme assays. RDN18 served
    as the RNA reference.
  snapshot_sha256: 13e56f85d73c7d52e1071cb84b73dd4049ded2ddab3d690e556e76eb97c7e4bc
  support: context_only
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-syn
  kind: primary_source
  reference: PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x
  locator: Methods, extract preparation and enzyme activity assays, THI6 reaction.
  summary: The authors incubated dialyzed yeast extract with 20 µM hydroxyethylthiazole
    phosphate, 25 µM HMP-PP and 10 mM MgCl₂ at pH 7.5 for 45 minutes. They measured
    TMP by reverse-phase HPLC. This assay starts with both precursors already activated.
  snapshot_sha256: 13e56f85d73c7d52e1071cb84b73dd4049ded2ddab3d690e556e76eb97c7e4bc
  support: supports
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-kin
  kind: primary_source
  reference: PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x
  locator: Methods, extract preparation and enzyme activity assays, THI80 reaction.
  summary: In a separate reaction at pH 9, the authors supplied dialyzed yeast extract
    with 25 µM free thiamine, 20 mM ATP and 10 mM MgCl₂. They measured thiamine diphosphate
    by reverse-phase HPLC after 60 minutes. They did not supply TMP in this assay.
  snapshot_sha256: 13e56f85d73c7d52e1071cb84b73dd4049ded2ddab3d690e556e76eb97c7e4bc
  support: supports
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-supp
  kind: primary_source
  reference: PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x
  locator: Results, reference characteristics of thiamine metabolism, opening comparison.
    The authors describe these data without plotting them.
  summary: The authors report that adding thiamine to the growth medium reduced THI4
    RNA more than 1,000-fold, THI6 RNA 35-fold and TMP synthase activity 50-fold.
  snapshot_sha256: 13e56f85d73c7d52e1071cb84b73dd4049ded2ddab3d690e556e76eb97c7e4bc
  support: supports
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-activity
  kind: primary_source
  reference: PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x
  locator: Results, reference characteristics of thiamine metabolism, comparison before
    Figure 2. No underlying values shown.
  summary: The authors report sixfold higher thiamine pyrophosphokinase activity in
    extracts from cells grown without added thiamine than in extracts from supplemented
    cells. They report little difference in THI80 RNA.
  snapshot_sha256: 13e56f85d73c7d52e1071cb84b73dd4049ded2ddab3d690e556e76eb97c7e4bc
  support: supports
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-aging
  kind: primary_source
  reference: PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x
  locator: Figure 2 and accompanying Results, growth without added thiamine. See Methods
    for extraction of cellular esters.
  summary: From early log to stationary phase, pyrophosphokinase activity declined
    while THI80 RNA changed little and cellular diphosphate rose slightly. TMP synthase
    activity held through late log phase. Cellular TMP fell only at stationary phase.
    The authors extracted the cellular pools separately with trichloroacetic acid.
  snapshot_sha256: 13e56f85d73c7d52e1071cb84b73dd4049ded2ddab3d690e556e76eb97c7e4bc
  support: context_only
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-stress
  kind: primary_source
  reference: PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x
  locator: Results for Figure 4a–b, early log phase.
  summary: After peroxide or sorbitol treatment, THI80 RNA increased in medium without
    thiamine and decreased slightly in supplemented medium. Under sorbitol in supplemented
    medium, THI6 RNA doubled and THI4 RNA rose sevenfold.
  snapshot_sha256: 13e56f85d73c7d52e1071cb84b73dd4049ded2ddab3d690e556e76eb97c7e4bc
  support: supports
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-late
  kind: primary_source
  reference: PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x
  locator: Results for Figure 5a–b, wild type in late log phase, and figure caption.
  summary: In supplemented cells, sorbitol raised TMP synthase activity twofold and
    pyrophosphokinase activity 3.4-fold relative to the unstressed control. The authors
    found no significant activation in medium without thiamine.
  snapshot_sha256: 13e56f85d73c7d52e1071cb84b73dd4049ded2ddab3d690e556e76eb97c7e4bc
  support: supports
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-dose
  kind: primary_source
  reference: PMID:26284264 https://doi.org/10.18388/abp.2015_1044
  locator: pp. 446, 448–449, strain and concentration series, Figure 3. Approximate
    S. cerevisiae bar heights only.
  summary: After overnight growth and an hour in fresh medium, BY4741 contained about
    2, 17 and 27 nmol of thiamine diphosphate per mg protein at 0, 1.4 and 200 µM
    external thiamine, respectively. Free thiamine also rose. The assay measured cellular
    contents by HPLC after acid extraction.
  snapshot_sha256: f908bb03306f8691b5bc4b0ad558eaf74de9e853a65294f120fa90e498471e14
  support: context_only
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-rna
  kind: primary_source
  reference: PMID:26284264 https://doi.org/10.18388/abp.2015_1044
  locator: p. 449, Figure 4, THI80 panel and caption. Approximate S. cerevisiae bar
    heights on its own reference scale.
  summary: At 0, 1.4 and 200 µM thiamine, the relative THI80 RNA signals were about
    1, 0.55 and 0.5. The authors normalized S. cerevisiae separately from the Candida
    series. These estimates describe the plotted means.
  snapshot_sha256: f908bb03306f8691b5bc4b0ad558eaf74de9e853a65294f120fa90e498471e14
  support: supports
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-perox
  kind: primary_source
  reference: PMID:26284264 https://doi.org/10.18388/abp.2015_1044
  locator: pp. 446 and 451, growth conditions and Figures 6–7. Approximate S. cerevisiae
    bar heights relative to each untreated control.
  summary: After one hour with 1 mM peroxide, diphosphate was about 87% of control
    without thiamine and 92% with it. Free thiamine was undetectable without supplementation.
    THI80 RNA ratios were about 1.3 and 0.46. The authors used OD600 of 0.4–0.5 for
    RNA and 0.8–1 for other assays.
  snapshot_sha256: f908bb03306f8691b5bc4b0ad558eaf74de9e853a65294f120fa90e498471e14
  support: context_only
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-mutants
  kind: primary_source
  reference: PMID:22449018 https://doi.org/10.1111/j.1567-1364.2012.00804.x
  locator: Results for Figures 6–7 and their captions, early log cultures with thiamine.
  summary: The text describing the control comparison says TMP synthase activity ceased
    in thi4Δ. The next comparison reports a twofold increase in the same mutant under
    peroxide or sorbitol. I did not use the first statement to assign a loss of synthase
    activity to thi4Δ.
  snapshot_sha256: 13e56f85d73c7d52e1071cb84b73dd4049ded2ddab3d690e556e76eb97c7e4bc
  support: context_only
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-kow
  kind: primary_source
  reference: Ewa Kowalska, Jagiellonian University dissertation (2012) https://ruj.uj.edu.pl/server/api/core/bitstreams/a52bb7df-057b-4d90-a08c-71569f5c3ce0/content
  locator: pp. 115–117, Figures 46–47, control and stress comparisons.
  summary: Figure 46 shows reduced but measurable TMP synthase activity in thi4Δ and
    marks absent activity in thi6Δ. Figure 47 shows about twice the thi4Δ control
    activity after peroxide or sorbitol. The respective mutant controls differ from
    wild type.
  snapshot_sha256: 39dd290c362a6ff269a21b9ac0cb3da8fcfe20a4cb913e9111d37ffa35622fb4
  support: context_only
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-stress-wol
  kind: primary_source
  reference: Natalia Wolak, Jagiellonian University dissertation (2015) https://ruj.uj.edu.pl/server/api/core/bitstreams/41091bdb-cabd-4ff6-be38-2a830558ea51/content
  locator: Figure 38, S. cerevisiae series and separate axes for the two analytes.
  summary: The S. cerevisiae series shows increasing cellular diphosphate with added
    thiamine. The large increase in free thiamine at the highest dose uses a broken
    scale. This comparison checks the reading of the article and supplies no independent
    replicate.
  snapshot_sha256: e8b1194f70298fcd7fcedbd3d20a4c1b9012acd0e91acbf795a0c48018b1d61e
  support: context_only
  accessed_at: '2026-12-30T18:20:40.800211Z'
- evidence_id: thiamine-recheck-plp
  kind: database
  reference: RHEA:26406 https://www.rhea-db.org/rhea/26406
  locator: Rhea 142 RDF, reaction 26406, substrates 26405_L and products 26405_R.
    Follow numbered contains predicates through participant and compound to ChEBI
    accession.
  summary: The reaction uses one aldehydo-D-ribose 5-phosphate, one D-glyceraldehyde
    3-phosphate and one ammonium. The products include four waters through Participant_26405_compound_1283.
    Pyridoxal phosphate, phosphate and a proton each have coefficient one.
  accessed_at: '2026-12-30T21:40:50.290403Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: thiamine-recheck-diphosphate
  kind: database
  reference: RHEA:27999 https://www.rhea-db.org/rhea/27999
  locator: Rhea 142 RDF, reaction 27999, sides 27998_L and 27998_R, contains1, compound
    and ChEBI accession for all five participants.
  summary: One thiamine diphosphate and one water yield one thiamine phosphate, one
    phosphate and one proton. This hydrolysis leaves a phosphate on thiamine. It does
    not produce free thiamine.
  accessed_at: '2026-12-30T21:40:50.290403Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: thiamine-recheck-construct
  kind: primary_source
  reference: PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/
  locator: Pages 157–158, strains, plasmids, preparation of recombinant proteins and
    assay of TMP synthesis. Figure 3 on page 159 identifies the preparations.
  summary: The authors amplified the intact THI6 coding sequence from yeast genomic
    DNA. The bacterial expression vector added a C-terminal myc epitope and six histidines.
    They used E. coli DH5α and partially purified Thi6 in the coupled assay.
  accessed_at: '2026-12-30T21:40:50.290403Z'
  snapshot_sha256: a89aa701a1a1c48bc0a7668be9bdafeebed22d097ac83dc3a0f00eb25c142153
  support: supports
- evidence_id: thiamine-recheck-measurement
  kind: primary_source
  reference: PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/
  locator: Page 158, TMP synthesis assay, reaction termination and fluorometric determination.
  summary: The authors stopped the reaction and removed protein before adding diastase
    to convert TMP into free thiamine for detection. This analytical step cannot identify
    the endogenous enzyme that hydrolyzes TMP.
  accessed_at: '2026-12-30T21:40:50.290403Z'
  snapshot_sha256: a89aa701a1a1c48bc0a7668be9bdafeebed22d097ac83dc3a0f00eb25c142153
  support: context_only
- evidence_id: thiamine-recheck-species
  kind: primary_source
  reference: PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/
  locator: Results for recombinant CgTHI6, Figure 4A–C and discussion of ADT as a
    substrate.
  summary: The Candida glabrata enzyme phosphorylated thiazole and formed thiamine
    phosphate in the coupling assay. The authors detected no reaction with ADT in
    the separate comparison. This does not establish the substrate range of the Saccharomyces
    construct.
  accessed_at: '2026-12-30T21:40:50.290403Z'
  snapshot_sha256: 7a5700dbdb1f0b397faf64fea5bc0fea2c3da8efa1615b717c00a972962026a7
  support: context_only
- evidence_id: thiamine-bypass-markers
  kind: primary_source
  reference: PMID:12777485 https://pubmed.ncbi.nlm.nih.gov/12777485/
  locator: Wightman and Meacock, p. 1448, Table 1, strains RWY15 and RWY16.
  summary: Both BY4705 derivatives carry disruptions of THI11, THI12 and THI13. The
    THI5 disruption uses URA3 in RWY15 and KANMX4 in RWY16.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: context_only
- evidence_id: thiamine-bypass-pair
  kind: primary_source
  reference: DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf
  locator: Table S1, p. 20, RWY16 and THI20/21 rows. Methods S1, p. 24.
  summary: RWY16 carries defects in THI5, THI11, THI12 and THI13 in the BY4705 background.
    The authors constructed the thi20/21 mutant in BY4741. Table S1 lists YOL055C
    and YPL258C for the latter pair.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 43769bb6de7e7e3221104a58a1a066e2a94149c2e3aab3a9c21ef3c030058382
  support: context_only
- evidence_id: thiamine-bypass-strains
  kind: primary_source
  reference: DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf
  locator: Table S1, p. 20, THI4 and THI6 rows.
  summary: The thi4 strain is a homozygous diploid in the BY4743 background with a
    defect at YGR144W. The thi6 strain from EUROSCARF is a BY4741 derivative affected
    at YPL214C.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 43769bb6de7e7e3221104a58a1a066e2a94149c2e3aab3a9c21ef3c030058382
  support: context_only
- evidence_id: thiamine-bypass-design
  kind: primary_source
  reference: DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf
  locator: Methods S2 and S5–S6, pp. 24–27, extraction, measurement and order of additions.
  summary: The authors added each compound to aliquots of pooled plant extract after
    extraction. They measured yeast optical density after 17 hours and used a thiamine
    standard curve to express the growth response in molar thiamine equivalents.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 43769bb6de7e7e3221104a58a1a066e2a94149c2e3aab3a9c21ef3c030058382
  support: context_only
- evidence_id: thiamine-bypass-grid
  kind: primary_source
  reference: PMID:35037254 https://pmc.ncbi.nlm.nih.gov/articles/PMC9303440/
  locator: Results, yeast assays in spiked plant extracts, and Figure 3a–c.
  summary: The four yeast assays distinguished 60 coded samples in four groups. Each
    spike and the mock control had ten samples. Free thiamine, TMP and thiamine diphosphate
    fell into one group.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 5c2bbea2bb57898800f2e3d12af1877cde2d2d08a6f254efdd0426e5566f8baa
  support: supports
- evidence_id: thiamine-bypass-hmp
  kind: primary_source
  reference: PMID:35037254 https://pmc.ncbi.nlm.nih.gov/articles/PMC9303440/
  locator: Figure 4a–d, HMP and mock bars, and Results on spiked extracts.
  summary: The free HMP spike increased the growth response over mock only in RWY16.
    The thi20/21, thi4 and thi6 assays grouped HMP with mock. The study did not include
    an HMP diphosphate spike.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 5c2bbea2bb57898800f2e3d12af1877cde2d2d08a6f254efdd0426e5566f8baa
  support: supports
- evidence_id: thiamine-bypass-het
  kind: primary_source
  reference: PMID:35037254 https://pmc.ncbi.nlm.nih.gov/articles/PMC9303440/
  locator: Figure 4a–d, HET and mock bars, and Results on spiked extracts.
  summary: Free hydroxyethylthiazole increased the growth response over mock in thi4.
    In RWY16, thi20/21 and thi6 the HET and mock bars share a significance group.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 5c2bbea2bb57898800f2e3d12af1877cde2d2d08a6f254efdd0426e5566f8baa
  support: supports
- evidence_id: thiamine-bypass-vit
  kind: primary_source
  reference: PMID:35037254 https://pmc.ncbi.nlm.nih.gov/articles/PMC9303440/
  locator: Figure 4a–d, mock, TMP, thiamin and TPP bars. Figure 4d, significance groups.
  summary: All four strains responded to each of the three vitamins above mock. In
    thi6, TMP gave a higher response than free thiamine. The diphosphate shared a
    significance group with each of them.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 5c2bbea2bb57898800f2e3d12af1877cde2d2d08a6f254efdd0426e5566f8baa
  support: supports
- evidence_id: thiamine-bypass-codedHMP
  kind: primary_source
  reference: DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf
  locator: Table S2, pp. 21–23, samples 1, 5, 12, 16, 23, 27, 34, 38, 45 and 49.
  summary: All ten rows scored as HMP have a high response for RWY16 and low responses
    for thi4, thi6 and thi20/21. The table reports classes assigned from growth.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 43769bb6de7e7e3221104a58a1a066e2a94149c2e3aab3a9c21ef3c030058382
  support: supports
- evidence_id: thiamine-bypass-codedHET
  kind: primary_source
  reference: DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf
  locator: Table S2, pp. 21–23, samples 2, 7, 13, 24, 35, 37, 46, 51, 54 and 58.
  summary: All ten rows scored as HET have a high response for thi4 and low responses
    for RWY16, thi6 and thi20/21.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 43769bb6de7e7e3221104a58a1a066e2a94149c2e3aab3a9c21ef3c030058382
  support: supports
- evidence_id: thiamine-bypass-repeat
  kind: primary_source
  reference: DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf
  locator: Figure S4A–D, pp. 6–7, separate stock dilutions, five samples per condition.
  summary: In the unblinded repeat, the response to free HMP exceeded mock only in
    RWY16 and the response to free HET exceeded mock only in thi4. In thi6 the three
    vitamin responses were distinguishable, with the diphosphate highest.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 43769bb6de7e7e3221104a58a1a066e2a94149c2e3aab3a9c21ef3c030058382
  support: supports
- evidence_id: thiamine-bypass-diphos
  kind: primary_source
  reference: DOI:10.1111/nph.17974 https://pmc-oa-opendata.s3.amazonaws.com/PMC9303440.1/NPH-234-748-s001.pdf
  locator: Figure S8a and accompanying text, pp. 13–14, filter-sterilized plant extracts.
  summary: The authors could not attribute the difference between thi20/21 and thi6
    responses to HMP diphosphate. The analytical method measured the pyrimidine after
    phosphatase treatment and could not distinguish the two phosphorylated forms.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 43769bb6de7e7e3221104a58a1a066e2a94149c2e3aab3a9c21ef3c030058382
  support: context_only
- evidence_id: thiamine-bypass-growth
  kind: primary_source
  reference: PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/
  locator: Kawasaki et al., pp. 157, 160–161. Figure 5a–b and Results for the YPH500
    derivatives.
  summary: Without added thiamine, growth of NKC9 lacking THI20 and NKC10 lacking
    THI21 resembled that of YPH500. The double mutant NKC11 showed little change in
    optical density. With 20 nM thiamine its optical density rose.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: a89aa701a1a1c48bc0a7668be9bdafeebed22d097ac83dc3a0f00eb25c142153
  support: supports
- evidence_id: thiamine-bypass-capacity
  kind: primary_source
  reference: PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/
  locator: Kawasaki et al., p. 160, Table 2, no plasmid. Results on p. 161.
  summary: With HMP and thiazole the extracts formed TMP at 19.0, 4.7 and 20.7 pmol
    per minute per mg for YPH500, NKC9 and NKC10, respectively. The authors detected
    no activity in NKC11. Cells for this comparison grew with 20 nM thiamine.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: a89aa701a1a1c48bc0a7668be9bdafeebed22d097ac83dc3a0f00eb25c142153
  support: supports
- evidence_id: thiamine-bypass-restored
  kind: primary_source
  reference: PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/
  locator: Kawasaki et al., pp. 160–161, Table 2, NKC11 transformants, and Figure
    6, lanes 2–5.
  summary: Separate GAL1 constructs encoding C-terminally V5-tagged Thi20 and Thi21
    restored TMP synthesis from HMP and thiazole to NKC11 extracts. The reported rates
    were 192.5 and 15.8 pmol per minute per mg, respectively. The empty vector gave
    no detectable activity.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: a89aa701a1a1c48bc0a7668be9bdafeebed22d097ac83dc3a0f00eb25c142153
  support: supports
- evidence_id: thiamine-bypass-allele
  kind: primary_source
  reference: PMID:7982968 https://pubmed.ncbi.nlm.nih.gov/7982968/
  locator: Nosaka et al., p. 30514, Figure 4a, X2180-1A and ATR7, and growth test
    in the caption.
  summary: ATR7 carries the Glu370 to Lys substitution in Thi6. Its extract retained
    TMP synthase activity with no detectable thiazole kinase. ATR7 grew on agar with
    both free precursors and no added thiamine.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 8cc554b3df7ae8143b84f1ccada1ef0e87aad0df5def25ca1cb029fd90a92754
  support: supports
- evidence_id: thiamine-bypass-rescue
  kind: primary_source
  reference: PMID:7982968 https://pubmed.ncbi.nlm.nih.gov/7982968/
  locator: Nosaka et al., pp. 30512 and 30514, THI6 disruption and Figure 4b, NKC4
    with pRS315 or pL-PB4.
  summary: NKC4 carries thi6::URA3. With the vector alone it lacked detectable activity
    in both assays and failed to grow without thiamine despite both free precursors.
    Intact THI6 on pL-PB4 restored both activities and growth.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 8cc554b3df7ae8143b84f1ccada1ef0e87aad0df5def25ca1cb029fd90a92754
  support: supports
- evidence_id: thiamine-bypass-insert
  kind: primary_source
  reference: PMID:7982968 https://pubmed.ncbi.nlm.nih.gov/7982968/
  locator: Nosaka et al., p. 30514, Figure 4b, NKC4 with pL-359, pL-452 and pL-497S.
  summary: All three transformants grew with HMP and thiazole without added thiamine.
    Their extracts retained 0.30, 13.8 and 0.10 nmol of TMP synthase activity per
    mg in 30 minutes, respectively. Thiazole kinase activity was below detection in
    each.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 8cc554b3df7ae8143b84f1ccada1ef0e87aad0df5def25ca1cb029fd90a92754
  support: supports
- evidence_id: thiamine-bypass-controls
  kind: primary_source
  reference: PMID:7982968 https://pubmed.ncbi.nlm.nih.gov/7982968/
  locator: Nosaka et al., p. 30514, Figure 4b and caption, pL-67S, pL-282S, pL-497S
    and the insertion constructs.
  summary: The pL-359 and pL-452 constructs carry four-residue insertions. The pL-497S
    construct introduces a stop codon. Two earlier stops in pL-67S and pL-282S gave
    no detectable activity in either assay and no growth on the test plate.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 8cc554b3df7ae8143b84f1ccada1ef0e87aad0df5def25ca1cb029fd90a92754
  support: supports
- evidence_id: thiamine-bypass-e370k
  kind: authority
  reference: UniProtKB:P41835 https://rest.uniprot.org/uniprotkb/P41835.json
  locator: 'Reviewed entry 194, #/features/17 and #/sequence/value, position 370.'
  summary: The S288C reference has glutamate at residue 370. The THI6-3 annotation
    gives lysine at this position, consistent with ATR7 in the 1994 study. The 2022
    strain table identifies the locus in the separate thi6 line without assigning
    that substitution.
  accessed_at: '2026-12-31T05:04:13.914475Z'
  snapshot_sha256: 5dc678fa1c75c489a2d462f7e73ebad79b2281fe674a4303257f7c22a7a67d85
  support: context_only
- evidence_id: adt-coupling-source
  kind: database
  reference: gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: GO-CAM facts[0,4,7,19,24,36,52,54,72] for RXNQT-4301 and THI-P-SYN-RXN.
  summary: The model supplies ADT and water to RXNQT-4301 and lists AMP, thiazole
    phosphate, carbon dioxide and a proton as outputs. The same thiazole phosphate
    instance enters the coupling activity. It lacks the carboxyl group. The model
    uses CHEBI:29888 for diphosphoric acid.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 583a9c73850c3cf7d80c2dfb261917c4b0d3f0d7b2ad6699ed67ce7e4adca213
  support: supports
- evidence_id: adt-coupling-old
  kind: database
  reference: RHEA:22328 https://www.rhea-db.org/rhea/22328
  locator: Rhea 142, direction 22329, 22328_L and 22328_R. Compare the ionic form
    in GO-CAM facts[24].
  summary: The normalized equation uses CHEBI:58296, HMP diphosphate and one hydron
    to make thiamine phosphate and CHEBI:33019. The latter is the diphosphate trianion
    used in the maintained record.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: adt-coupling-reagent
  kind: primary_source
  reference: DOI:10.1021/ja061413o.s001 https://doi.org/10.1021/ja061413o.s001
  locator: Supporting information, p. S1, section C and p. S2, sections G and H.
  summary: The authors added a commercial snake venom nucleotide pyrophosphatase to
    material released from yeast Thi4. They tested the resulting filtrate with ThiE.
    This experiment does not establish ADT hydrolysis by a yeast protein.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 81d2238e818bcf5479243f2ad2234e5804274b690b03a11cc22f135f78927f0b
  support: supports
- evidence_id: adt-coupling-trace
  kind: primary_source
  reference: DOI:10.1021/ja061413o https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ae5d/2631426/51f98c511cca/nihms-63146-f0002.jpg
  locator: Figure 2a–b, compounds 2 and 3, AMP and the trace without pyrophosphatase.
  summary: The cleavage trace shows peaks labeled 3 and AMP. The no-enzyme control
    instead shows the late peak labeled 2. The scheme retains the ring carboxylate
    in 3 and shows a saturated two-carbon chain between the ring and the phosphate.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 99fd5838554650dcbcb9cf132ce27279187993bbe013928dac2617cd7990dc1a
  support: supports
- evidence_id: adt-coupling-readout
  kind: primary_source
  reference: DOI:10.1021/ja061413o https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ae5d/2631426/51f98c511cca/nihms-63146-f0002.jpg
  locator: Figure 2a and 2c, compounds 3–6 and the control without HMP-PP.
  summary: The drawing places carbon loss between 4 and 5. The fluorescence trace
    measures compound 6 after oxidation. Its peak is much larger with HMP-PP than
    without it. This readout does not directly detect either the proposed carboxylated
    product 4 or released CO₂.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 99fd5838554650dcbcb9cf132ce27279187993bbe013928dac2617cd7990dc1a
  support: supports
- evidence_id: adt-coupling-path
  kind: primary_source
  reference: PMID:16734458 https://pmc.ncbi.nlm.nih.gov/articles/PMC2631426/
  locator: PMC2631426, P7 and Figure 2 caption, compounds 2–6.
  summary: The authors infer that ThiE accepts the carboxylated phosphate released
    from ADT. They propose rapid decarboxylation after the rings join. The assay identified
    thiochrome phosphate after oxidation and did not resolve the timing of carbon
    loss in yeast.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: b1dcd9f823b219797d35590ffe209809a1839292bff89483ba28f0928469809b
  support: supports
- evidence_id: adt-coupling-yeast
  kind: primary_source
  reference: PMID:8394314 https://pubmed.ncbi.nlm.nih.gov/8394314/
  locator: Kawasaki, p. 5156, Results and p. 5157, Figure 5, open and filled circles.
  summary: The purified Saccharomyces preparation made TMP from HMP diphosphate with
    either thiazole phosphate or free hydroxyethylthiazole plus ATP. Both tests supplied
    a thiazole lacking a carboxyl group. Neither tested the carboxylated phosphate.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: cdc3c0a45670585be66f40aca004bbe3e85f27331f65e2b1aa19559743429c69
  support: supports
- evidence_id: adt-coupling-foreign
  kind: primary_source
  reference: PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/
  locator: Results P35, Figure 4C and Discussion P49–P51.
  summary: Candida glabrata Thi6 showed no detectable reaction with intact ADT. The
    proposed mechanism uses a free carboxylated thiazole phosphate and places decarboxylation
    after coupling. The ADT test does not establish specificity for the free phosphate
    in Saccharomyces.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 7a5700dbdb1f0b397faf64fea5bc0fea2c3da8efa1615b717c00a972962026a7
  support: supports
- evidence_id: adt-coupling-protein
  kind: database
  reference: UniProtKB:P41835 https://rest.uniprot.org/uniprotkb/P41835.json
  locator: Reviewed P41835, comments[2–4], EC 2.5.1.3 and RHEA:47844, RHEA:47848 and
    RHEA:22328.
  summary: The Saccharomyces Thi6 entry lists three alternatives. Only the middle
    equation uses the aromatic carboxylated phosphate CHEBI:62890. The other carboxylated
    substrate, CHEBI:62899, has an exocyclic double bond. The annotation does not
    demonstrate turnover of either by yeast Thi6.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 5dc678fa1c75c489a2d462f7e73ebad79b2281fe674a4303257f7c22a7a67d85
  support: supports
- evidence_id: adt-coupling-structure
  kind: authority
  reference: CHEBI:62890 https://www.ebi.ac.uk/chebi/CHEBI:62890
  locator: ChEBI 255, CHEBI:62890, CHEBI:62912, CHEBI:62899 and CHEBI:58895, structures,
    charges and formulas.
  summary: CHEBI:62890 represents an aromatic thiazole with a carboxylate and a saturated
    side chain. It has the same formula and charge as CHEBI:62899 and CHEBI:58895,
    which have an exocyclic double bond. The graph uses the trianion for the connectivity
    drawn for compound 3. The figure depicts a different protonation state.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 9140f1bda87cc40e855d72c3f7781d83caeb8c9fb053345f88493e0539b385e2
  support: supports
- evidence_id: adt-coupling-balance
  kind: authority
  reference: CHEBI:62890 https://www.ebi.ac.uk/chebi/CHEBI:62890
  locator: ChEBI 255, formulas and charges for CHEBI:139151, CHEBI:15377, CHEBI:456215,
    CHEBI:62890 and CHEBI:15378.
  summary: One ADT trianion and water balance one AMP dianion, one carboxylated phosphate
    trianion and two hydrons. Both sides contain 17 carbons and two phosphorus atoms
    and carry a net charge of −3. This is formal ionic accounting. The assay did not
    measure proton release.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 9140f1bda87cc40e855d72c3f7781d83caeb8c9fb053345f88493e0539b385e2
  support: supports
- evidence_id: adt-coupling-contrast
  kind: authority
  reference: CHEBI:62890 https://www.ebi.ac.uk/chebi/CHEBI:62890
  locator: ChEBI 255, CHEBI:62890, CHEBI:58296, CHEBI:15378 and CHEBI:16526, formulas
    and charges.
  summary: The carboxylated phosphate has formula C7H7NO6PS and charge −3. The other
    phosphate has formula C6H8NO4PS and charge −2. Removing CO₂ from the former and
    adding one hydron gives the composition of the latter. The balance alone cannot
    place this change relative to coupling.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 9140f1bda87cc40e855d72c3f7781d83caeb8c9fb053345f88493e0539b385e2
  support: supports
- evidence_id: adt-coupling-left
  kind: database
  reference: RHEA:47848 https://www.rhea-db.org/rhea/47848
  locator: Rhea 142, 47849 substrates, 47848_L, compounds 6834, 4541 and 3249.
  summary: The forward reaction uses one CHEBI:62890, one HMP diphosphate (CHEBI:57841)
    and two hydrons (CHEBI:15378). This differs from the one hydron consumed with
    the uncarboxylated thiazole phosphate in RHEA:22329.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: adt-coupling-right
  kind: database
  reference: RHEA:47848 https://www.rhea-db.org/rhea/47848
  locator: Rhea 142, 47849 products, 47848_R, compounds 5658, 4391 and 2106.
  summary: The forward reaction produces one thiamine phosphate (CHEBI:37575), one
    carbon dioxide (CHEBI:16526) and one diphosphate (CHEBI:33019). The net equation
    does not specify whether the enzyme or an uncatalyzed step releases CO₂.
  accessed_at: '2026-12-31T11:49:28.550166Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: thi13-precursor-background
  kind: primary_source
  reference: PMID:12777485 https://pubmed.ncbi.nlm.nih.gov/12777485/
  locator: Table 1, RWY11 genotype, and p. 1456, regulation of the THI5 family, first
    two paragraphs.
  summary: RWY11 carries disruptions of THI11, THI12 and THI5 in the BY4705 background.
    THI13 is its only intact member of the family. The THI5 probe recognizes all four
    transcripts, so BY4705 gives a pooled signal.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
- evidence_id: thi13-precursor-control
  kind: primary_source
  reference: PMID:12777485 https://pubmed.ncbi.nlm.nih.gov/12777485/
  locator: Methods, slot-blot hybridization, and p. 1456, Table 5 caption and regulation
    section.
  summary: In duplicate slot blots the authors compared late exponential cultures
    after normalizing RNA signals to ACT1. Each strain has its own unsupplemented
    reference of 100. The table gives percentages without errors or a test for interaction
    between supplements.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
- evidence_id: thi13-precursor-het
  kind: primary_source
  reference: PMID:12777485 https://pubmed.ncbi.nlm.nih.gov/12777485/
  locator: Page 1456, Table 5, HET row and unsupplemented row, with the discussion
    of the THI13 response.
  summary: With hydroxyethylthiazole (HET) alone, the signal fell from 100 to 40 in
    RWY11 and to 60 in the parent BY4705. The other triple mutants retained 82 (THI11),
    98 (THI5) and 82 (THI12) on the same relative scale.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
- evidence_id: thi13-precursor-growth
  kind: primary_source
  reference: PMID:12777485 https://pubmed.ncbi.nlm.nih.gov/12777485/
  locator: Figure 8, panels b–d, aerobic and anaerobic plates, RWY15 row and accompanying
    growth analysis.
  summary: The strain lacking all four family members grew poorly without thiamine.
    HMP restored growth and HET alone failed to rescue it. The plate assay tests bypass
    of the pyrimidine defect independently of the RNA measurements in strains with
    one intact gene.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
- evidence_id: thi13-precursor-conditions
  kind: primary_source
  reference: PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x
  locator: Pages 468–469, transcript screen and Table 1, and experimental procedures,
    yeast strains and microarray analysis.
  summary: The X2180-1A experiment compared high and low thiamine with an Agilent
    yeast array of 6,256 reported 60-mer probes. Results give 1 nM for low thiamine
    and the general methods give 10 nM. The table identifies loci but does not establish
    probe specificity among paralogs.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
- evidence_id: thi13-precursor-THI11
  kind: primary_source
  reference: PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x
  locator: Page 469, Table 1, YJR156C (THI11), high, low and ratio columns.
  summary: The array signal assigned to YJR156C was 1,110 at high thiamine and 61,100
    at low thiamine, a reported ratio of 55.0.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
- evidence_id: thi13-precursor-THI5
  kind: primary_source
  reference: PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x
  locator: Page 469, Table 1, YFL058W (THI5), high, low and ratio columns and footnote
    c.
  summary: The array signal assigned to YFL058W was 2,080 at high thiamine and above
    155,000 at low thiamine. The low-thiamine signal saturated, so the reported ratio
    above 74.5 is a lower bound.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
- evidence_id: thi13-precursor-THI12
  kind: primary_source
  reference: PMID:16194233 https://doi.org/10.1111/j.1365-2958.2005.04835.x
  locator: Page 469, Table 1, YNL332W (THI12), high, low and ratio columns and footnote
    c.
  summary: The array signal assigned to YNL332W was 2,120 at high thiamine and above
    164,000 at low thiamine. The low-thiamine signal saturated, so the reported ratio
    above 77.4 is a lower bound.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
- evidence_id: thi13-precursor-geo
  kind: database
  reference: GEO GPL7259 https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL7nnn/GPL7259/soft/GPL7259_family.soft.gz
  locator: Agilent 011447, G4140A, SOFT table, rows 980, 1884, 3400 and 5104 counting
    data rows from one. Compare ID, GENE, GENE_SYMBOL, ORF and SEQUENCE.
  summary: This 2008 submission lists 6,256 non-control rows with 6,221 distinct sequence
    strings. Probes A_06_P1980, A_06_P2884, A_06_P4400 and A_06_P6104 carry the labels
    THI13, THI5, THI11 and THI12 respectively. The probe count alone cannot identify
    the platform used in 2005.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: c77bc67fba2215ac747fb4d47c4b3df798e9f174a4b2f6fa898440075cbdfea9
  support: context_only
- evidence_id: thi13-precursor-workbook
  kind: primary_source
  reference: DOI:10.1007/s00018-019-03342-8 https://media.springernature.com/full/springer-static/esm/art%3A10.1007%2Fs00018-019-03342-8/MediaObjects/18_2019_3342_MOESM1_ESM.xlsx
  locator: Dataset 1, Foglio1, rows 1580, 3067, 565 and 2163 respectively. Compare
    B, L and N with the four GPL7259 probe names, genes and sequences.
  summary: The later workbook pairs the same four identifiers and gene symbols with
    the same 60-base sequences. This comparison checks how the probe names were used
    across designs. It supplies no measurements of the response to thiamine.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: 912d59168c6eaaddaf75403661a98d9fed71a844dbd7f7644fdb2e465e06e8b9
  support: context_only
- evidence_id: thi13-precursor-probe-THI5
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/NM_001179909.1
  locator: THI5, NM_001179909.1, ORIGIN positions 442–501, 748–807 and 601–660 on
    the coding strand. Compare the four GPL7259 rows in the order THI13, THI5, THI11,
    THI12.
  summary: In a full-length ungapped comparison on both strands, the minimum mismatch
    counts against this THI5 transcript were 4, 0, 1 and 1, respectively. Only its
    own probe gave an exact match among these four. Each best match was unique within
    this transcript.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: 7012aa64de704b1670920b729d3875fab306a94e7c8011b192247c7c059099ac
  support: context_only
- evidence_id: thi13-precursor-probe-THI13
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/NM_001180304.1
  locator: THI13, NM_001180304.1, ORIGIN positions 442–501, 748–807 and 601–660 on
    the coding strand. Compare the four GPL7259 rows in the order THI13, THI5, THI11,
    THI12.
  summary: In a full-length ungapped comparison on both strands, the minimum mismatch
    counts against this THI13 transcript were 0, 1, 1 and 2, respectively. Only its
    own probe gave an exact match among these four. Each best match was unique within
    this transcript.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: e651e2c7b7a9eba628c9292aaa6660a3f8bd805c8e8fad55bdad156d3d3da999
  support: context_only
- evidence_id: thi13-precursor-probe-THI11
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/NM_001181814.3
  locator: THI11, NM_001181814.3, ORIGIN positions 442–501, 748–807 and 601–660 on
    the coding strand. Compare the four GPL7259 rows in the order THI13, THI5, THI11,
    THI12.
  summary: In a full-length ungapped comparison on both strands, the minimum mismatch
    counts against this THI11 transcript were 6, 1, 0 and 1, respectively. Only its
    own probe gave an exact match among these four. Each best match was unique within
    this transcript.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: 1c52b8801f123673e243fee02f37cf1097bf73baa1b39735c39e9bd06c55c41b
  support: context_only
- evidence_id: thi13-precursor-probe-THI12
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/NM_001183170.1
  locator: THI12, NM_001183170.1, ORIGIN positions 442–501, 748–807 and 601–660 on
    the coding strand. Compare the four GPL7259 rows in the order THI13, THI5, THI11,
    THI12.
  summary: In a full-length ungapped comparison on both strands, the minimum mismatch
    counts against this THI12 transcript were 5, 1, 1 and 0, respectively. Only its
    own probe gave an exact match among these four. Each best match was unique within
    this transcript.
  accessed_at: '2026-12-31T18:08:12.528658Z'
  snapshot_sha256: e5a2fe9fe3dbe7f022db18343f5c38733f04fc53b29cccc2b49695788e9302de
  support: context_only
- evidence_id: hst-thi71-series
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: Methods on microarray analysis and data access. GSE18488 series matrix
    lines 37–38, 44–48 and 75. Matrix SHA-256 148b412e3aa2cbca646ee92f8522b870f662eeea6fa5d616233434695073cffb
  summary: I compared the two nicotinamide samples with the nearby ML8 wild types
    and the two npt1 deletions with the ML1 wild types. The article mentions ML1 as
    reference. Both wild-type pairs give the same direction for THI4, THI71 and the
    shared pyrimidine signal. These are descriptive comparisons of deposited GCRMA
    values.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-rna
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: Results on array validation, Figure 2A and legend. Quantitative RT-PCR
    methods.
  summary: The authors normalized the RNA signals to ACT1 and set wild type to one.
    The two RNA samples for each condition also supplied the arrays. Agreement across
    the methods does not add independent cultures.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-nam4
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: Figure 2A, THI4. Figure 3B–C and Results on medium dependence.
  summary: The THI4 signal was about 3.7 times wild type with added nicotinamide in
    rich medium in Figure 2A. In the separate medium comparison, THI4 increased in
    rich medium and showed little change in synthetic complete medium. Figure 3C plots
    the wild-type value below one.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-nr4
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: Figure 3D–E and Results on the npt1 deletion and nicotinamide riboside.
  summary: In cells lacking Npt1, added nicotinamide riboside raised the relative
    NAD signal from roughly 0.3 to 0.7 and lowered the THI4 signal from roughly 3.1
    to 1.5. These are estimates from separate panels. Nicotinamide riboside differs
    from the nicotinamide treatment.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-nam71
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: Figure 2A, THI71 group. Discussion of Nrt1 and the two substrates.
  summary: Nicotinamide increased the signal labeled THI71 to about 3.5 times wild
    type in rich medium. The npt1 deletion gave about 2.4 times wild type. The authors
    identify THI71 as NRT1. These bars report RNA abundance.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-nam13
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: Figures 2A and 3A–C, THI13. Figure 4B and F and quantitative RT-PCR methods.
  summary: The signal labeled THI13 rose with nicotinamide in rich medium and changed
    little in synthetic complete medium. Both HST1 and SIR2 deletion increased the
    reported signal in rich medium. The article assigns the primers to Table S2. Their
    specificity for THI13 remains unverified.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-array13
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: GSE18488 matrix row 673, probe set 1769913_s_at. GPL2529 annotation line
    627 lists YDL244W and Gene 851353.
  summary: The array annotation names THI13. Mean processed signals were 5.539 for
    ML8 wild type and 8.555 with nicotinamide. The ML1 wild type and npt1 deletion
    means were 5.415 and 7.579. The shared probes prevent assignment of these increases
    to a single family member.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-array4
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: GSE18488 matrix line 829, 1770071_at. GPL2529 annotation line 783 identifies
    YGR144W, Gene 853047.
  summary: The THI4 mean rose from 6.842 in the ML8 wild type to 8.669 with added
    nicotinamide. The means for ML1 wild type and npt1 deletion were 6.715 and 8.256.
    Both samples in each comparison exceed both corresponding control values on the
    deposited scale.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-array71
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: GSE18488 matrix line 10291, 1779747_at. GPL2529 annotation line 10245 identifies
    YOR071C, Gene 854237.
  summary: The NRT1 mean rose from 8.096 in the ML8 wild type to 10.141 with nicotinamide.
    The means for ML1 wild type and npt1 deletion were 7.979 and 10.019. Each mean
    uses two array values. The values are on the deposited scale.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-shared
  kind: database
  reference: DOI:10.18129/B9.bioc.yeast2probe https://doi.org/10.18129/B9.bioc.yeast2probe
  locator: yeast2probe rows 5512–5522, 1769913_s_at. Compare RefSeq NM_001179909.1,
    NM_001180304.1, NM_001181814.3 and NM_001183170.1.
  summary: Each of the eleven 25-base probes matches all four S288C transcripts exactly
    at corresponding positions in THI5, THI13, THI11 and THI12. An array signal from
    this set cannot establish THI13 specificity. This check does not test the separate
    PCR primers.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 67b57da850a4b08645df2ea7877263ef6d95dc09e95b6b01eb95e1918c8bb688
  support: supports
- evidence_id: hst-thi71-specific
  kind: database
  reference: DOI:10.18129/B9.bioc.yeast2probe https://doi.org/10.18129/B9.bioc.yeast2probe
  locator: yeast2probe rows 8415–8425 and 113616–113626. Compare NM_001181273.1, NM_001183490.1,
    NM_001182124.1, NM_001183611.3 and the four THI5 family transcripts.
  summary: All eleven THI4 probes match THI4 and all eleven NRT1 probes match NRT1.
    Each set has only its intended exact matches among the eight reference transcripts
    tested, including the related transporters THI7 and THI72. This comparison does
    not exclude partial hybridization.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 67b57da850a4b08645df2ea7877263ef6d95dc09e95b6b01eb95e1918c8bb688
  support: supports
- evidence_id: hst-thi71-loss
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: Figure 4C, THI71. Figure 4A–B and Results on individual sirtuin and SUM1
    deletions.
  summary: Without Hst1, ACT1-normalized THI71 RNA rose to roughly 3.6 times wild
    type in rich medium. The sum1 deletion gave about six times wild type. The stronger
    effect of losing Sum1 leaves room for another mechanism at the same promoter.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-tag
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: Yeast strains and plasmids. Figure 5A and D–G, Myc constructs and upstream
    regions.
  summary: The chromosomal Hst1 carried 13 Myc epitopes at its C terminus for the
    association assay. The authors measured RNA abundance and histone acetylation
    in separate deletion comparisons.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-occupancy
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: Figure 5A, D, E and G, THI71 positions A through D, ATS1 control and sum1
    deletion.
  summary: Tagged Hst1 and Sum1 were enriched upstream of THI71, particularly at position
    A. At A, the Hst1 signal fell from about 2.2 to about 0.2 in the sum1 deletion.
    The association depends on Sum1 in this assay. It does not establish direct DNA
    binding by Hst1.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-histone
  kind: primary_source
  reference: PMID:20439498 https://doi.org/10.1128/mcb.01590-09
  locator: Figure 6A–B, promoter position A and Results on histone acetylation.
  summary: Deleting HST1 raised both the acetylated H3 and acetylated H4 signals at
    THI71. At THI4 only the H4 signal rose appreciably. The authors detected no significant
    change of either signal at THI71 after deleting SIR2.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 55330773dbd8eab185f50d8627d210528b9de67cdeab3e5030ba4dc36d690761
  support: supports
- evidence_id: hst-thi71-substrate
  kind: primary_source
  reference: PMID:18258590 https://doi.org/10.1074/jbc.c800021200
  locator: Indexed abstract, YOR071C deletion and complementation, sentences on uptake
    and utilization.
  summary: Loss of YOR071C abolished nicotinamide riboside uptake while preserving
    import of nicotinic acid and nicotinamide. Reintroduction restored nicotinamide
    riboside uptake. An RNA response to nicotinamide therefore cannot establish uptake
    of that compound by Nrt1.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 3be556c557941b17c77c1ab9b8293f88d16e762398effb25445fe21cdf427f1e
  support: supports
- evidence_id: hst-thi71-gse18488
  kind: primary_source
  reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE18nnn/GSE18488/matrix/GSE18488_series_matrix.txt.gz
  locator: GSE18488 series matrix, lines 37–38, 44–48, 75, 673, 829 and 10291
  summary: The 14 samples include two pairs of untreated wild types. I compared both
    pairs with the two samples given nicotinamide. THI4, NRT1 and the shared signal
    increased against either reference. The means in the record use ML8 for nicotinamide
    and ML1 for the deletion.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 148b412e3aa2cbca646ee92f8522b870f662eeea6fa5d616233434695073cffb
  support: context_only
- evidence_id: hst-thi71-f2
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e94f/2897578/b3c777c4fd40/zmb9991086680002.jpg
  locator: PMID:20439498, Figure 2A and legend
  summary: The THI4 and THI71 signals with added nicotinamide are about 3.7 and 3.5
    times wild type. The bar labeled THI13 exceeds seven times wild type. These are
    visual estimates. The RNA also supplied the arrays.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 27b8806addcfc07675543d1890c7ce40bf4779fecfea7d2e657841957034bb60
  support: context_only
- evidence_id: hst-thi71-f3
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e94f/2897578/3c127f8fa719/zmb9991086680003.jpg
  locator: PMID:20439498, Figure 3A–E
  summary: The THI4 and reported THI13 signals changed little in synthetic complete
    medium with added nicotinamide. In rich medium the treated bars rose, and panel
    C places the control bars below one. Panels D and E show a partial response to
    nicotinamide riboside in the npt1 deletion.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 42cd6282e613328beb49b052951c0d61a97e7974638f0d471b168610b954ba74
  support: context_only
- evidence_id: hst-thi71-nm-001183490-1
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_001183490.1&rettype=gb&retmode=text
  locator: RefSeq NM_001183490.1, YOR071C, NRT1, deposited mRNA sequence
  summary: The eleven 1779747_at probes each have an exact match within this reference
    transcript. The chromatin study calls the same locus THI71.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 7a2cf665cf8789419f533b7b5c51eb26ced04060f03bdbd65bad443887bb2c44
  support: context_only
- evidence_id: hst-thi71-nm-001182124-1
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_001182124.1&rettype=gb&retmode=text
  locator: RefSeq NM_001182124.1, YLR237W, THI7, deposited mRNA sequence
  summary: None of the eleven NRT1 probes had an exact match in the checked THI7 sequence.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: cbc90d2aea09a833c56f902efebfb55ceb5e38ff24fe7f4395b17acf5e4f4d4f
  support: context_only
- evidence_id: hst-thi71-nm-001183611-3
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_001183611.3&rettype=gb&retmode=text
  locator: RefSeq NM_001183611.3, YOR192C, THI72, deposited mRNA sequence
  summary: None of the eleven NRT1 probes had an exact match in the checked THI72
    sequence.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 88b57d87de866753e7961ebf6f8c8ac5f41f5ca7f6f2f242fb938f5a24f2baf4
  support: context_only
- evidence_id: hst-thi71-nm-001181273-1
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_001181273.1&rettype=gb&retmode=text
  locator: RefSeq NM_001181273.1, YGR144W, THI4, deposited mRNA sequence
  summary: The eleven probes in 1770071_at each match this THI4 reference sequence.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 6b4f7b59875639903037340b098914279d47dcaafd2cf7765529208790c6d566
  support: context_only
- evidence_id: hst-thi71-gpl2529
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL2nnn/GPL2529/annot/GPL2529.annot.gz
  locator: GEO GPL2529 annotation table, lines 627, 783 and 10245
  summary: The gene symbols, yeast loci and Gene IDs agree with THI13, THI4 and NRT1,
    respectively. The THI13 annotation alone would obscure the shared sequence of
    the probe set.
  accessed_at: '2027-01-01T01:09:37.942565Z'
  snapshot_sha256: 2a7fc8d5afd093b094bd0051743a5a390d244463639fa17c6529da7d82f6079e
  support: context_only
- evidence_id: thi6-structure-assays
  kind: primary_source
  reference: PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/
  locator: Enzyme assays, Figure 4A–C, Results on CgTHI6 activity and Discussion on
    substrate channeling.
  summary: The C. glabrata kinase assay supplied free hydroxyethylthiazole and ATP.
    Results identify thiazole phosphate, and adding HMP diphosphate yielded TMP. The
    channeling discussion calls the kinase product carboxylated. The assay started
    with a thiazole lacking that carboxyl group. The separate test with intact ADT
    showed no detectable turnover.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 7a5700dbdb1f0b397faf64fea5bc0fea2c3da8efa1615b717c00a972962026a7
  support: context_only
- evidence_id: thi6-structure-soak
  kind: primary_source
  reference: PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/
  locator: Preparation of ligand complexes, Figure 3B, Results on the synthase site
    and Discussion on decarboxylation.
  summary: The investigators supplied carboxylated thiazole phosphate and a fluorinated
    pyrimidine analog to C. glabrata Thi6 crystals. They describe density for the
    carboxylated phosphate in the synthase site and propose a role for Lys146. They
    leave the mechanism of carbon loss open.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 7a5700dbdb1f0b397faf64fea5bc0fea2c3da8efa1615b717c00a972962026a7
  support: context_only
- evidence_id: thi6-structure-bound
  kind: primary_source
  reference: DOI:10.2210/pdb3nm1/pdb https://www.rcsb.org/structure/3NM1
  locator: PDBx/mmCIF, chem_comp, chem_comp_bond and atom_site, chains A–F, residues
    541–543.
  summary: Each of six C. glabrata chains has separate models for carboxylated thiazole
    phosphate (3NM), the pyrimidine analog (IFP) and pyrophosphate (POP). O1 and O2
    attach to C4 in the ligand atom numbering. The thiazole retains its carboxyl group.
    The structure does not show its release.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 0520058620b3f36630e16e6ae8b9b96d98f690c53ceee86dae1d59b34b4d91fb
  support: context_only
- evidence_id: thi6-structure-lys
  kind: primary_source
  reference: DOI:10.2210/pdb3nm1/pdb https://www.rcsb.org/structure/3NM1
  locator: PDBx/mmCIF, atom_site, Lys146 and Lys151 NZ to the nearer 3NM O1 or O2
    in the same chain, A–F.
  summary: In all six copies the Lys151 terminal nitrogen lies closer to a carboxyl
    oxygen than the Lys146 nitrogen. The ranges are 2.8–3.5 Å and 3.8–5.5 Å, respectively.
    These distances in a 3.21 Å model cannot assign which residue contributes to catalysis.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 0520058620b3f36630e16e6ae8b9b96d98f690c53ceee86dae1d59b34b4d91fb
  support: context_only
- evidence_id: thi6-structure-sclys
  kind: database
  reference: UniProtKB:P41835 https://rest.uniprot.org/uniprotkb/P41835.json
  locator: P41835, sequence and features 1–2. Global alignment with the 3NM1 polymer,
    BLOSUM62 with gap opening 10 and extension 0.5.
  summary: Saccharomyces Thi6 has lysine at both positions corresponding to C. glabrata
    Lys146 and Lys151. Both lie in the annotated TMP synthase region, residues 1–238.
    This comparison supports a similar binding site without establishing which form
    of thiazole phosphate the yeast enzyme uses in vivo.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 5dc678fa1c75c489a2d462f7e73ebad79b2281fe674a4303257f7c22a7a67d85
  support: context_only
- evidence_id: thi6-structure-proposed
  kind: primary_source
  reference: PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/
  locator: Figure 3C, Results on the ThiM site, Table 5 and Discussion on phosphate
    transfer.
  summary: The authors propose Cys467 as the base for phosphorylation of free hydroxyethylthiazole.
    They describe two magnesium ions and place C. glabrata Asp340 and Glu372 near
    the second ion. These assignments require comparison with the deposited structures.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 7a5700dbdb1f0b397faf64fea5bc0fea2c3da8efa1615b717c00a972962026a7
  support: context_only
- evidence_id: thi6-structure-thiol
  kind: primary_source
  reference: DOI:10.2210/pdb3nl5/pdb https://www.rcsb.org/structure/3NL5
  locator: PDBx/mmCIF, entity_poly, pdbx_poly_seq_scheme, chem_comp_bond and atom_site.
    TZE B542, B543 and C542.
  summary: All three chains have Cys466 and Ser467 in both the polymer sequence and
    the coordinates. The nearest Cys466 sulfur to each modeled alcohol oxygen lies
    3.6–3.9 Å away. The structure has 3.3 Å resolution. The distances do not demonstrate
    proton transfer.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 6509833e2a80954246aac6939380f8b0475cbdb12db78690b7983f61c81f361d
  support: context_only
- evidence_id: thi6-structure-base
  kind: database
  reference: UniProtKB:P41835 https://rest.uniprot.org/uniprotkb/P41835.json
  locator: P41835, sequence residues 465–466 and features[3]. Compare the polymer
    sequences of 3NL5 and 3NL6.
  summary: The Cys466 and Ser467 pair in C. glabrata aligns with Cys465 and Ser466
    in Saccharomyces. The annotation of Cys465 as a proton acceptor has evidence code
    ECO:0000250, indicating a transfer by similarity.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 5dc678fa1c75c489a2d462f7e73ebad79b2281fe674a4303257f7c22a7a67d85
  support: context_only
- evidence_id: thi6-structure-metal5
  kind: primary_source
  reference: DOI:10.2210/pdb3nl5/pdb https://www.rcsb.org/structure/3NL5
  locator: PDBx/mmCIF, atom_site, MG 541 and Glu372 OE1 and OE2 in chains A–C. Compare
    ACP 799, 899 and 999.
  summary: The three C. glabrata chains each have one modeled magnesium ion and one
    ATP analog. The minimum distances from Glu372 side-chain oxygens to magnesium
    are 4.0, 4.3 and 4.0 Å for A, B and C. The model does not show a second metal
    at this site.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 6509833e2a80954246aac6939380f8b0475cbdb12db78690b7983f61c81f361d
  support: context_only
- evidence_id: thi6-structure-metal6
  kind: primary_source
  reference: DOI:10.2210/pdb3nl6/pdb https://www.rcsb.org/structure/3NL6
  locator: PDBx/mmCIF, atom_site, chains A–C, MG 541 and Glu372 OE1 and OE2.
  summary: The second C. glabrata complex also contains one modeled magnesium per
    chain. The closest Glu372 side-chain oxygen lies 3.9, 4.6 and 4.2 Å from that
    ion in chains A, B and C. The metal count in a crystal model does not determine
    the stoichiometry during turnover.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: d8f655f6762e67deed06617d001eb7ed9ac9be39543e6fb076c76df011c80a7c
  support: context_only
- evidence_id: thi6-structure-glutamate
  kind: database
  reference: UniProtKB:P41835 https://rest.uniprot.org/uniprotkb/P41835.json
  locator: P41835, sequence, features[17] and alignment with the 3NL5 and 3NL6 polymers.
  summary: The reference has Glu370 in the kinase region. The THI6-3 annotation specifies
    lysine in its place. The same positions align with C. glabrata Glu372 under three
    scoring matrices. Both proteins have 540 residues, but their residue numbering
    differs locally.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 5dc678fa1c75c489a2d462f7e73ebad79b2281fe674a4303257f7c22a7a67d85
  support: context_only
- evidence_id: thi6-structure-atr
  kind: primary_source
  reference: PMID:7982968 https://pubmed.ncbi.nlm.nih.gov/7982968/
  locator: Nosaka et al., p. 30514, Figure 4a and its legend, ATR7 and X2180-1A.
  summary: ATR7 carries the Glu370 to Lys substitution. Its extract retained TMP synthase
    activity at 13.8 compared with 18.4 nmol per mg in 30 minutes for wild type. Hydroxyethylthiazole
    kinase activity was undetectable in ATR7. The comparison separates the two activities
    without measuring metal binding.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 8cc554b3df7ae8143b84f1ccada1ef0e87aad0df5def25ca1cb029fd90a92754
  support: supports
- evidence_id: thi6-structure-sites
  kind: primary_source
  reference: DOI:10.2210/pdb3nl6/pdb https://www.rcsb.org/structure/3NL6
  locator: PDBx/mmCIF, atom_site, shortest distance between modeled TPS and ACP atoms
    within each of chains A, B and C.
  summary: The closest modeled atoms of TMP and the ATP analog lie about 37, 37 and
    36 Å apart in the three chains. The ligands occupy separate sites. This comparison
    does not measure passage of thiazole phosphate between them.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: d8f655f6762e67deed06617d001eb7ed9ac9be39543e6fb076c76df011c80a7c
  support: context_only
- evidence_id: thi6-structure-channel
  kind: primary_source
  reference: PMID:20968298 https://pubmed.ncbi.nlm.nih.gov/20968298/
  locator: Discussion of substrate channeling and Figure 4A–B.
  summary: The authors report no apparent channel between the two C. glabrata sites.
    More free thiazole was consumed with the pyrimidine substrate present. Consumption
    of the kinase product by the synthase could account for this result. The assay
    does not distinguish diffusion from direct transfer.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 7a5700dbdb1f0b397faf64fea5bc0fea2c3da8efa1615b717c00a972962026a7
  support: context_only
- evidence_id: thi6-structure-check-3nm1
  kind: primary_source
  reference: wwPDB validation https://files.rcsb.org/pub/pdb/validation_reports/nm/3nm1/3nm1_validation.xml.gz
  locator: 3NM1, ModelledSubgroup elements for 3NM 541 in chains A–F.
  summary: Real-space correlation coefficients for the six carboxylated thiazole phosphates
    range from 0.935 to 0.976. The model supports a bound ligand. The six copies belong
    to the same crystal structure.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: b0060dc576db4ba11c71ac40e8650be4ac5294c79cb3446485aa0a61b436174f
  support: context_only
- evidence_id: thi6-structure-check-3nl5
  kind: primary_source
  reference: wwPDB validation https://files.rcsb.org/pub/pdb/validation_reports/nl/3nl5/3nl5_validation.xml.gz
  locator: 3NL5, ModelledSubgroup elements for TZE B542, B543 and C542 and MG 541
    in A–C.
  summary: The three modeled alcohols have real-space correlation coefficients of
    0.756, 0.730 and 0.784. The magnesium in chain B has a value of 0.610. These fits
    limit precise interpretation of the local geometry.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 783f97396ad859eda9dd2b1c1e56f7784d197ee76e9fb8faf6080e5cc2dc2281
  support: context_only
- evidence_id: thi6-structure-check-3nl6
  kind: primary_source
  reference: wwPDB validation https://files.rcsb.org/pub/pdb/validation_reports/nl/3nl6/3nl6_validation.xml.gz
  locator: 3NL6, ModelledSubgroup elements for TPS, ACP and MG in A–C.
  summary: Real-space correlations for TMP range from 0.912 to 0.938. Those for the
    ATP analog range from 0.752 to 0.850. Each chain has one magnesium entry. The
    two ligands occupy separate sites.
  accessed_at: '2027-01-01T10:41:39.869874Z'
  snapshot_sha256: 44298838454f7e0a925025aeb97384f36d9bd65a99017d54ed3da26b63203069
  support: context_only
- evidence_id: cto1-assay-screen
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf
  locator: Supplementary Table 2, p. 6, columns 1 and 3.
  summary: The panel of 93 phosphorylated compounds lists thiamine monophosphate and
    thiamine pyrophosphate separately. It also lists the nucleotide dTMP as a distinct
    substrate.
  accessed_at: '2027-01-01T16:40:55.508187Z'
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
- evidence_id: cto1-assay-profile
  kind: primary_source
  reference: PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/
  locator: PMC4513125, Figure 2A, panel I (YCR015C), Figure 2B, Thiamine-P row, and
    caption.
  summary: The YCR015C profile shows one substrate, thiamine monophosphate. At 1 mM
    substrate the bar reaches about 8 µmol per minute per mg of purified protein.
    The figure gives no Cto1 rate for thiamine diphosphate.
  accessed_at: '2027-01-01T16:40:55.508187Z'
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
- evidence_id: cto1-assay-turnover
  kind: primary_source
  reference: PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/
  locator: PMC4513125, Table 2 (HTML T2), kinetic parameters, caption, units and YCR015C
    row.
  summary: At 5 mM Mg²⁺ the fitted values for thiamine monophosphate were Km 0.019
    ± 0.002 mM and kcat 20.4 ± 0.4 s⁻¹. The substrate concentration varied in this
    experiment.
  accessed_at: '2027-01-01T16:40:55.508187Z'
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
- evidence_id: cto1-assay-kinetics
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf
  locator: Supplementary Table 5, p. 9, row 9 and column headings. Compare Table 6,
    pp. 12–13, row 9.
  summary: The substrate series gives a turnover number of 20.4 per second for YCR015C
    with thiamine monophosphate. The separate Mg²⁺ and Mn²⁺ series held the substrate
    constant and varied the metal concentration.
  accessed_at: '2027-01-01T16:40:55.508187Z'
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
- evidence_id: cto1-assay-phosphate
  kind: primary_source
  reference: PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/
  locator: PMC4513125, Experimental Procedures, section 6, phosphatase screens and
    phosphate detection. Figure 2A, panel I.
  summary: The authors used colorimetric phosphate detection to measure hydrolysis
    of phosphorylated metabolites. The YCR015C result measures phosphate release from
    thiamine monophosphate. The assay does not resolve the protonation state of the
    released phosphate.
  accessed_at: '2027-01-01T16:40:55.508187Z'
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
- evidence_id: cto1-assay-extracts
  kind: primary_source
  reference: PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/
  locator: PMC4513125, Experimental Procedures, section 7, YCR015C deletion and HPLC
    analysis.
  summary: The authors verified the deletion by PCR and compared the mutant with BY4741
    in medium lacking thiamine. They analyzed whole-cell extracts by thiochrome HPLC
    with separate standards for thiamine, TMP and TPP.
  accessed_at: '2027-01-01T16:40:55.508187Z'
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
- evidence_id: cto1-assay-bars
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf
  locator: Supplementary Figure 2, p. 4, paired bars and vertical axis. Caption on
    p. 2. Estimates from the plotted means.
  summary: Approximate means in pmol per ml of culture at OD600 1, with BY4741 first
    and the deletion strain second, were 48 and 30 for free thiamine, 13 and 15 for
    TMP, and 340 and 280 for TPP. The error bars show SEM for three independent cultures.
  accessed_at: '2027-01-01T16:40:55.508187Z'
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
- evidence_id: cto1-assay-image
  kind: primary_source
  reference: PMID:26071590 Figure 2 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7558/4513125/b2f83e469ae5/zbc0351522270002.jpg
  locator: Figure 2A, YCR015C panel I and vertical scale. Figure 2B, Thiamine-P row.
  summary: I inspected the substrate labels and read the Cto1 bar against the scale
    from zero to nine. Thiamine monophosphate is the only substrate plotted for this
    enzyme. The two panels display the same screen.
  accessed_at: '2027-01-01T16:40:55.508187Z'
  snapshot_sha256: 1d1f9d0af20af5e56e3597fdcc8d560074830c84e03e6400a19c5b9c69fdd18e
  support: supports
- evidence_id: thi13-product-conflict
  kind: database
  reference: gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: '#/individuals/33/type/0 and #/individuals/33/annotations/7, #/facts/76
    and #/individuals/8/type/0.'
  summary: The name of GO:0106344 specifies a pyrimidine phosphate synthase. The equation
    on the same activity ends in pyrimidinemethanol, and its output individual has
    type CHEBI:16892, free HMP. The two descriptions differ by a phosphate group.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: 583a9c73850c3cf7d80c2dfb261917c4b0d3f0d7b2ad6699ed67ce7e4adca213
  support: supports
- evidence_id: thi13-product-protein
  kind: database
  reference: UniProtKB:Q07748 https://rest.uniprot.org/uniprotkb/Q07748.json
  locator: Entry Q07748, genes[0], comments[0].texts[0] and comments[1].reaction,
    including evidences and reactionCrossReferences.
  summary: The THI13 entry for YDL244W names HMP phosphate as the product and cites
    CHEBI:58354. Both the function and the reaction rely on similarity to Thi5 (P43534,
    ECO:0000250). This annotation does not establish the complete reaction experimentally.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: 083b990fa7e6b7a098c86b7d09c6b432e6af93a987c29db7176faf94ab3e6bc8
  support: supports
- evidence_id: thi13-product-first20
  kind: database
  reference: gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: '#/facts/76, /77, /80, /74 and /63. Compare individuals 8, 30 and 33 and
    the controller of individual 30.'
  summary: The model links pyrimidine formation to the first Thi20 kinase activity.
    Its output and the kinase input point to the same free HMP individual. The first
    kinase activity makes the monophosphate.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: 583a9c73850c3cf7d80c2dfb261917c4b0d3f0d7b2ad6699ed67ce7e4adca213
  support: supports
- evidence_id: thi13-product-first21
  kind: database
  reference: gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: '#/facts/76, /25, /9, /3 and /51. Compare individuals 8, 26, 33 and 103.'
  summary: The model routes free HMP from pyrimidine synthesis into the Thi21 activity
    typed GO:0008902. Its HMP input and HMP phosphate output have distinct identifiers.
    The source supplies the roles without an equation label on this kinase instance.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: 583a9c73850c3cf7d80c2dfb261917c4b0d3f0d7b2ad6699ed67ce7e4adca213
  support: supports
- evidence_id: thi13-product-second20
  kind: database
  reference: gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: '#/individuals/31/annotations/1, #/facts/49, /22, /2, /67 and /8. Compare
    individual 26.'
  summary: The second Thi20 reaction takes HMP phosphate and ATP. It produces HMP
    diphosphate and ADP. The substrate is the monophosphate, so a source of that compound
    could enter directly at this step.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: 583a9c73850c3cf7d80c2dfb261917c4b0d3f0d7b2ad6699ed67ce7e4adca213
  support: supports
- evidence_id: thi13-product-second21
  kind: database
  reference: gomodel:YeastPathways_PWY3O-17 https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: '#/facts/79, /40, /6, /39 and /34. Compare individuals 26, 31 and 119 and
    their activity types.'
  summary: The second Thi21 instance lacks an equation label. Its GO:0008972 type
    and all four material roles agree with the Thi20 reaction. HMP phosphate and ATP
    enter and HMP diphosphate and ADP leave.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: 583a9c73850c3cf7d80c2dfb261917c4b0d3f0d7b2ad6699ed67ce7e4adca213
  support: supports
- evidence_id: thi13-product-salvage
  kind: primary_source
  reference: PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/
  locator: Kawasaki et al., pp. 160–161, Figure 5, Table 2 and Discussion, paragraph
    comparing growth of the thi20 deletion with HMP conversion.
  summary: The authors propose that free HMP enters through salvage because loss of
    THI20 depressed TMP production from HMP in extracts without a corresponding growth
    defect. They also consider that the remaining kinase activity could suffice for
    growth.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: a89aa701a1a1c48bc0a7668be9bdafeebed22d097ac83dc3a0f00eb25c142153
  support: supports
- evidence_id: thi13-product-readout
  kind: primary_source
  reference: PMID:15614489 https://pubmed.ncbi.nlm.nih.gov/15614489/
  locator: Kawasaki et al., pp. 158–160, TMP assay method, Results and Figure 4. Compare
    HMP with HMP phosphate.
  summary: The assays paired partially purified tagged Thi20 or Thi21 with tagged
    Thi6, free thiazole and ATP. Both pyrimidine substrates supported TMP formation.
    The authors quantified TMP after hydrolysis to thiamine. They did not measure
    ATP use by each kinase.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: a89aa701a1a1c48bc0a7668be9bdafeebed22d097ac83dc3a0f00eb25c142153
  support: supports
- evidence_id: thi13-product-extra
  kind: database
  reference: RHEA:23096 https://www.rhea-db.org/rhea/23096
  locator: Rhea 142, 23097, unit coefficients on 23096_L and 23096_R.
  summary: Conversion of free HMP to HMP phosphate consumes one ATP and releases one
    ADP and one hydron. Starting the pyrimidine branch at HMP phosphate would remove
    this ATP requirement.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: thi13-product-shared
  kind: database
  reference: RHEA:19893 https://www.rhea-db.org/rhea/19893
  locator: Rhea 142, 19894, unit coefficients on 19893_L and 19893_R.
  summary: Conversion of one HMP phosphate to HMP diphosphate consumes one ATP and
    produces one ADP. This cost remains when the starting pyrimidine is already phosphorylated
    once.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: thi13-product-thiazole
  kind: database
  reference: RHEA:24212 https://www.rhea-db.org/rhea/24212
  locator: Rhea 142, 24213, unit coefficients on 24212_L and 24212_R.
  summary: Phosphorylating one free hydroxyethylthiazole consumes one ATP and yields
    one ADP and a hydron. This is a separate ATP requirement from either pyrimidine
    phosphorylation.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: thi13-product-coupling
  kind: database
  reference: RHEA:22328 https://www.rhea-db.org/rhea/22328
  locator: Rhea 142, 22329, substrates 22328_L and products 22328_R, contains1.
  summary: One HMP diphosphate combines with one uncarboxylated thiazole phosphate
    and a hydron to make one TMP and one diphosphate. The ring coupling itself has
    no ATP term.
  accessed_at: '2027-01-01T21:22:28.714763Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: vitamer-pools-sampling
  kind: primary_source
  reference: PMID:37930115 https://doi.org/10.1002/yea.3906
  locator: End of Introduction, sections 2.1 and 2.4, and Figure 2 caption.
  summary: Rocchi and colleagues compared 48 thiamine-prototrophic S. cerevisiae strains
    after 72 hours in a medium without added thiamine. They separated cells from the
    medium and extracted the pellets by bead beating in hydrochloric acid. The samples
    represent whole cells.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: b3bd9684ccd2f614c502ddb1932ec3fc3e61e84fd30e5265c0f38afffe6842b6
  support: supports
- evidence_id: vitamer-pools-limits
  kind: primary_source
  reference: PMID:37930115 https://doi.org/10.1002/yea.3906
  locator: Sections 2.5 and 2.8, chromatographic detection and glossary.
  summary: The authors call the monophosphate TP. Their detection limits were 4.1
    nmol/L for TP, 2.3 nmol/L for free thiamine and 3.3 nmol/L for TPP. These are
    analytical limits. They do not give cytosolic concentrations.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: b3bd9684ccd2f614c502ddb1932ec3fc3e61e84fd30e5265c0f38afffe6842b6
  support: supports
- evidence_id: vitamer-pools-counts
  kind: primary_source
  reference: PMID:37930115 https://doi.org/10.1002/yea.3906
  locator: Section 3.3, first paragraph, and Figure 2a,b.
  summary: All 48 strains had detectable intracellular diphosphate. It was the only
    form detected in six. The authors detected free thiamine in 42 and did not detect
    monophosphate in 19. They reported no thiamine triphosphate in cells or supernatants.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: b3bd9684ccd2f614c502ddb1932ec3fc3e61e84fd30e5265c0f38afffe6842b6
  support: supports
- evidence_id: vitamer-pools-partition
  kind: primary_source
  reference: PMID:37930115 https://doi.org/10.1002/yea.3906
  locator: Section 3.3, intracellular detection counts. Calculation from the reported
    totals.
  summary: The six strains with diphosphate alone account for all six without detectable
    free thiamine. Of the 19 without detectable monophosphate, the other 13 therefore
    had both free thiamine and diphosphate. The remaining 29 had all three forms.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: b3bd9684ccd2f614c502ddb1932ec3fc3e61e84fd30e5265c0f38afffe6842b6
  support: supports
- evidence_id: vitamer-pools-inside
  kind: primary_source
  reference: PMID:37930115 https://doi.org/10.1002/yea.3906
  locator: Figure 5a, labeled means, and section 3.3.
  summary: The mean intracellular fractions were 83.5% diphosphate, 13.8% free thiamine
    and 2.7% monophosphate. In CBS 3012 the monophosphate fraction was about 18.9%.
    The strain comparison did not measure conversion between the three forms.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: b3bd9684ccd2f614c502ddb1932ec3fc3e61e84fd30e5265c0f38afffe6842b6
  support: supports
- evidence_id: vitamer-pools-outside
  kind: primary_source
  reference: PMID:37930115 https://doi.org/10.1002/yea.3906
  locator: Section 2.4, filtered medium. Figure 5b,c and section 3.3, extracellular
    fractions.
  summary: In supernatants the mean shares were 66.1% diphosphate, 24.2% free thiamine
    and 9.7% monophosphate. These percentages describe the extracellular pool. The
    separate mean of 35.4% refers to the extracellular share of the combined pool.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: b3bd9684ccd2f614c502ddb1932ec3fc3e61e84fd30e5265c0f38afffe6842b6
  support: supports
- evidence_id: vitamer-pools-damage
  kind: primary_source
  reference: PMID:37930115 https://doi.org/10.1002/yea.3906
  locator: Section 3.2 and Figure 4. Compare the distributions in Figure 5.
  summary: Across strains, the fraction of the vitamin outside cells correlated with
    the fraction of cells stained by propidium iodide (Spearman ρ = 0.85). Several
    strains showed substantial membrane damage with little extracellular vitamin.
    The association does not establish export or uptake.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: b3bd9684ccd2f614c502ddb1932ec3fc3e61e84fd30e5265c0f38afffe6842b6
  support: supports
- evidence_id: vitamer-pools-sensitivity
  kind: primary_source
  reference: PMID:37930115 https://doi.org/10.1002/yea.3906
  locator: Figure 2a,b, IMS0748 and CBS 3012, and section 3.3.
  summary: The text reports intracellular monophosphate in IMS0748 at 0.3% of the
    vitamin pool. The thin component is difficult to distinguish in the stacked bars.
    The larger component in CBS 3012 is visible in both panels. The reported detection
    counts take precedence over counting visible segments.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: b3bd9684ccd2f614c502ddb1932ec3fc3e61e84fd30e5265c0f38afffe6842b6
  support: supports
- evidence_id: vitamer-pools-whole
  kind: primary_source
  reference: PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/
  locator: PMC4513125, Experimental Procedures, section on thiamine analysis (sec7).
  summary: For BY4741 and its YCR015C deletion derivative the authors sonicated whole-cell
    pellets in perchloric acid and kept the sonicate on ice. They separated the thiochrome
    derivatives by HPLC. The procedure does not separate the cytosol from organelles.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
- evidence_id: vitamer-pools-test
  kind: primary_source
  reference: PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/
  locator: PMC4513125, YCR015C results (sec21) and supplemental Figure 2.
  summary: The authors found no significant increase in thiamine monophosphate in
    the deletion strain and raised the possibility that another phosphatase acts on
    this substrate. This result concerns the comparison with BY4741. It does not specify
    a turnover rate.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
- evidence_id: vitamer-pools-first
  kind: database
  reference: RHEA:22328 https://www.rhea-db.org/rhea/22328
  locator: Rhea RDF, directional reaction 22329, sides 22328_L and 22328_R, compound
    accessions and coefficients.
  summary: Combining the activated pyrimidine and thiazole phosphate with one hydron
    yields one thiamine monophosphate and one diphosphate ion. This step adds a thiamine
    molecule to the pool of intact vitamers.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: vitamer-pools-second
  kind: database
  reference: RHEA:47948 https://www.rhea-db.org/rhea/47948
  locator: Rhea RDF, 47949, substrates 47948_L and products 47948_R.
  summary: Hydrolysis consumes one thiamine monophosphate and one water and releases
    free thiamine and hydrogenphosphate. The equation identifies neither the enzyme
    nor the side of the membrane.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: vitamer-pools-third
  kind: database
  reference: RHEA:11576 https://www.rhea-db.org/rhea/11576
  locator: Rhea RDF, 11577, substrates 11576_L and products 11576_R.
  summary: ATP and free thiamine yield thiamine diphosphate, AMP and a hydron. The
    nucleotide product is AMP. Counting ADP instead would give an incorrect phosphate
    balance.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: vitamer-pools-fourth
  kind: database
  reference: RHEA:27999 https://www.rhea-db.org/rhea/27999
  locator: Rhea RDF, 27999, substrates 27998_L and products 27998_R.
  summary: Hydrolysis of one thiamine diphosphate consumes one water and returns one
    thiamine monophosphate, one hydrogenphosphate and one hydron. It changes the distribution
    of the vitamers without changing their combined molar amount.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: vitamer-pools-sum
  kind: database
  reference: RHEA:27999 https://www.rhea-db.org/rhea/27999
  locator: Sum of the signed coefficients in Rhea 27999, 47949 and 11577, using one
    shared pool for each vitamer.
  summary: One turn of the three reactions would consume ATP and two waters and release
    AMP, two hydrogenphosphates and two hydrons. Each vitamer cancels. This is a conditional
    balance. It does not demonstrate cycling or identify a phosphatase.
  accessed_at: '2027-01-02T01:43:04.451989Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The pathway contains 84 participants, 18 reactions, 268 edges, 42 predictions,
    155 references and seven protein mappings. Three detailed mechanisms retain 27
    edges and 171 evidence entries.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - thi20-salvage-domains
  - thi20-salvage-n-terminus
  - thi20-salvage-his-tags
  - thi20-salvage-kinase-identity
  - thi20-salvage-coupled-yields
  - thi20-salvage-protein-assays
  - thi20-salvage-free-hmp
  - thi20-salvage-physiological-scope
  - thi20-salvage-haas
  - thi20-salvage-identity
  - thi20-salvage-hydrolysis-annotation
  - thi20-salvage-extracts
  - thi20-salvage-c-terminal
  - thi20-salvage-thiazole
  - thi20-salvage-time-course
  - thi20-salvage-conflicting-account
  - thi20-salvage-thiamine-in
  - thi20-salvage-het-out
  - thi20-salvage-hmp-out
  - thi20-salvage-substrate-identity
  - thi20-salvage-amino-charge
  - thi20-salvage-amino-in
  - thi20-salvage-amino-hmp-out
  - thi20-salvage-thiamine-charge
  - thi20-salvage-water-in
  - thi20-salvage-water-charge
  - thi20-salvage-hmp-charge
  - thi20-salvage-inhibition
  - thi20-salvage-het-charge
  - thi20-salvage-proton-out
  - thi20-salvage-proton-charge
  - thi20-salvage-amino-water-in
  - thi20-salvage-ammonium-out
  - thi20-salvage-ammonium-charge
  - thi20-salvage-mgatp
  - thi20-salvage-het-sources
  - thi20-salvage-alternative-substrate
  - thi20-salvage-extract-response
  - thi20-salvage-directions
  - thi20-salvage-abstract
  - thi5-family-limit
  - thi5-family-probe
  - thi5-family-rescue
  - thi5-family-plp
  - thi5-family-crystal
  - thi5-family-seq
  - thi5-family-atlas
  - thi5-family-thi5gene
  - thi5-family-thi5protein
  - thi5-family-thi5growth
  - thi5-family-thi5rna
  - thi5-family-thi5gfp
  - thi5-family-thi11gene
  - thi5-family-thi11protein
  - thi5-family-thi11growth
  - thi5-family-thi11rna
  - thi5-family-thi11gfp
  - thi5-family-thi12gene
  - thi5-family-thi12protein
  - thi5-family-thi12growth
  - thi5-family-thi12rna
  - thi5-family-thi12gfp
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi13-hmp-response
  - thi5-comparator-4h6d
  - atlas-filter
  - thi-pool-method
  - thi-pool-limits
  - thi-pool-pair1
  - thi-pool-pair2
  - thi-pool-cto1id
  - thi-pool-cto1pool
  - thi-pool-cto1raw
  - thi-pool-thi80id
  - thi-pool-thi80pool
  - thi-pool-thi80raw
  - thi-pool-thi6id
  - thi-pool-thi6pool
  - thi-pool-thi6raw
  - thi-pool-thi20id
  - thi-pool-thi20pool
  - thi-pool-thi20raw
  - thi-pool-nuclear
  - thi-pool-groups
  - thi-pool-raw-groups
  - thi-pool-tpc1
  - thi-pool-signals
  - tracer-b6
  - tracer-his
  - tracer-gly
  - tracer-plp
  - tracer-residue
  - tracer-product
  - tracer-competition
  - tracer-b6-n
  - tracer-b6-c
  - tracer-his-n
  - tracer-his-c
  - tracer-nmr
  - tracer-aerobic
  - tracer-map
  - tracer-vitamers
  - tracer-ammonium
  - tracer-carbon
  - tracer-competitor
  - tracer-workup
  - tracer-oxygen
  - tracer-nitrogen
  - tracer-limit
  - tracer-check-derivative
  - tracer-check-nitrogen-control
  - tracer-check-mixture
  - tracer-check-permeability
  - tracer-check-index
  - tracer-check-reuse
  - tracer-check-peak
  - tracer-check-alternative
  - tracer-check-growth-control
  - tracer-check-phosphates
  - thi4-step-nad
  - thi4-step-wat
  - thi4-step-nic
  - thi4-step-hyd
  - thi4-step-gly
  - thi4-step-adt
  - thi4-step-cys
  - thi4-step-dha
  - thi4-step-cleave
  - thi4-step-prep
  - thi4-step-isomer
  - thi4-step-later
  - thi4-step-imine
  - thi4-step-deposit
  - thi4-step-bypass
  - thi4-step-variants
  - thi4-step-route
  - thi4-step-sulfur
  - thi4-step-identity
  - thi4-step-account
  - thi4-check-f3
  - thi4-check-f4
  - thi4-check-f5
  - thi4-check-wt
  - thi4-check-allele
  - thi4-check-sites
  - thi4-check-control
  - thi4-check-caption
  - thi4-check-reaction
  - thiazole-tracer-positions
  - thiazole-tracer-control
  - thiazole-tracer-methionine
  - thiazole-tracer-split
  - thiazole-tracer-nitrogen
  - thiazole-tracer-separate
  - thiazole-tracer-species
  - thiazole-tracer-carbon
  - thiazole-tracer-boundary
  - thiazole-scan-strain
  - thiazole-scan-fragments
  - thiazole-scan-nitrogen
  - thiazole-scan-unit
  - thiazole-scan-recovery
  - thiazole-scan-site
  - thiazole-scan-purity
  - thi4-adt-replace
  - thi4-adt-refinement
  - thi4-adt-chains
  - thi4-adt-state
  - thi4-adt-parent
  - thi4-adt-ligand
  - thi4-adt-contacts
  - thi4-adt-assembly
  - thi4-adt-convert
  - thi4-adt-host
  - thi4-adt-identity
  - thi4-adt-proposal
  - thi4-adt-earlier
  - thi4-adt-ion
  - thi4-adt-cleave
  - thi4-adt-vinyl
  - thi4-adt-aggregate
  - thi4-adt-sulfide
  - thi4-adt-growth
  - thi4-adt-reporter
  - thi4-adt-protein
  - thi4-adt-workup
  - thi4-adt-plants
  - thi4-adt-decay
  - thi4-adt-letters
  - thi4-adt-sites
  - thdp-id
  - thdp-activity
  - thdp-stress
  - thdp-construct
  - thdp-rates
  - thdp-kcat
  - thdp-damage
  - thdp-assay
  - thdp-adt
  - thdp-cto
  - thdp-pho
  - thdp-tag
  - thdp-yc
  - thdp-pv
  - thdp-yf
  - thdp-cf
  - thdp-link
  - thdp-58937
  - thdp-15377
  - thdp-37575
  - thdp-43474
  - thdp-15378
  - thdp-challenge
  - thdp-replicates
  - thdp-group
  - thi3-study-reg
  - thi3-study-pdc
  - thi3-study-two
  - thi3-study-host
  - thi3-study-pad
  - thi3-study-tad
  - thi3-study-pact
  - thi3-study-tact
  - thi3-study-pbind
  - thi3-study-tbind
  - thi3-study-pull
  - thi3-study-fragment
  - thi3-study-allele
  - thi3-study-group
  - thi3-study-loss
  - thi3-study-rna
  - thi3-study-scale
  - thi3-study-cis
  - thi3-study-THI13
  - thi3-study-THI11
  - thi3-study-THI12
  - thi3-study-THI5
  - thi3-study-chip4
  - thi3-study-chip20
  - thi3-study-tpull
  - thi3-study-ref-THI13
  - thi3-study-ref-THI11
  - thi3-study-ref-THI12
  - thi3-study-ref-THI5
  - snz-study-id3
  - snz-study-id2
  - snz-study-glut3
  - snz-study-glut2
  - snz-study-reaction
  - snz-study-chem
  - snz-study-strain
  - snz-study-loci
  - snz-study-sole3
  - snz-study-sole2
  - snz-study-bypass
  - snz-study-media
  - snz-study-rna
  - snz-study-tag
  - snz-study-assay
  - snz-study-rates
  - snz-study-scope
  - snz-study-figure-2
  - snz-study-figure-3
  - snz-study-figure-4
  - snz-study-figure-7
  - snz-study-pho-report
  - snz-study-pho-panel
  - thi5-iron-iron
  - thi5-iron-inferred
  - thi5-iron-prep
  - thi5-iron-standards
  - thi5-iron-cys
  - thi5-iron-pocket
  - thi5-iron-plate
  - thi5-iron-rescue
  - thi5-iron-plp
  - thi5-iron-4h65
  - thi5-iron-4h67
  - thi5-iron-4h6d
  - thi5-iron-plate3
  - thi5-iron-plate5
  - thiamine-tpc1-id
  - thiamine-tpc1-goa
  - thiamine-tpc1-function
  - thiamine-tpc1-process
  - thiamine-tpc1-membrane
  - thiamine-tpc1-construct
  - thiamine-tpc1-control
  - thiamine-tpc1-exchange
  - thiamine-tpc1-transport
  - thiamine-tpc1-counter
  - thiamine-tpc1-strain
  - thiamine-tpc1-loc
  - thiamine-tpc1-pool
  - thiamine-tpc1-als
  - thiamine-tpc1-growth
  - thiamine-tpc1-ethanol
  - thiamine-tpc1-rich
  - thiamine-tpc1-model
  - thiamine-tpc1-figure1
  - thiamine-tpc1-figure2
  - thiamine-tpc1-figure3
  - thiamine-tpc1-figure4
  - thiamine-tpc1-figure5
  - thiamine-stress-het
  - thiamine-stress-contrast
  - thiamine-stress-contents
  - thiamine-stress-design
  - thiamine-stress-syn
  - thiamine-stress-kin
  - thiamine-stress-supp
  - thiamine-stress-activity
  - thiamine-stress-aging
  - thiamine-stress-stress
  - thiamine-stress-late
  - thiamine-stress-dose
  - thiamine-stress-rna
  - thiamine-stress-perox
  - thiamine-stress-mutants
  - thiamine-stress-kow
  - thiamine-stress-wol
  - thiamine-recheck-plp
  - thiamine-recheck-diphosphate
  - thiamine-recheck-construct
  - thiamine-recheck-measurement
  - thiamine-recheck-species
  - thiamine-bypass-markers
  - thiamine-bypass-pair
  - thiamine-bypass-strains
  - thiamine-bypass-design
  - thiamine-bypass-grid
  - thiamine-bypass-hmp
  - thiamine-bypass-het
  - thiamine-bypass-vit
  - thiamine-bypass-codedHMP
  - thiamine-bypass-codedHET
  - thiamine-bypass-repeat
  - thiamine-bypass-diphos
  - thiamine-bypass-growth
  - thiamine-bypass-capacity
  - thiamine-bypass-restored
  - thiamine-bypass-allele
  - thiamine-bypass-rescue
  - thiamine-bypass-insert
  - thiamine-bypass-controls
  - thiamine-bypass-e370k
  - adt-coupling-source
  - adt-coupling-old
  - adt-coupling-structure
  - adt-coupling-protein
  - thi13-precursor-background
  - thi13-precursor-control
  - thi13-precursor-het
  - thi13-precursor-growth
  - hst-thi71-specific
  - hst-thi71-nm-001183490-1
  - hst-thi71-nm-001182124-1
  - hst-thi71-nm-001183611-3
  - hst-thi71-nm-001181273-1
  - hst-thi71-gpl2529
  - nrt1-locus
  - nrt1-reference
  - thi6-structure-sclys
  - thi6-structure-base
  - thi6-structure-glutamate
  - thi6-structure-atr
  - cto1-assay-screen
  - cto1-assay-profile
  - cto1-assay-turnover
  - cto1-assay-kinetics
  - cto1-assay-phosphate
  - cto1-assay-image
  - thi13-product-conflict
  - thi13-product-protein
  - vitamer-pools-first
  - vitamer-pools-second
  - vitamer-pools-third
  - vitamer-pools-fourth
  - vitamer-pools-sum
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Six strains had only detectable diphosphate. The remaining 42 contained
    free thiamine. Of those 42, 29 had measurable monophosphate and 13 lacked a detectable
    monophosphate signal. This pattern is compatible with rapid conversion or a small
    intermediate pool. It does not identify the reaction rate.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - thi20-salvage-domains
  - thi20-salvage-n-terminus
  - thi20-salvage-his-tags
  - thi20-salvage-kinase-identity
  - thi20-salvage-coupled-yields
  - thi20-salvage-protein-assays
  - thi20-salvage-free-hmp
  - thi20-salvage-physiological-scope
  - thi20-salvage-haas
  - thi20-salvage-identity
  - thi20-salvage-hydrolysis-annotation
  - thi20-salvage-extracts
  - thi20-salvage-c-terminal
  - thi20-salvage-thiazole
  - thi20-salvage-time-course
  - thi20-salvage-conflicting-account
  - thi20-salvage-thiamine-in
  - thi20-salvage-het-out
  - thi20-salvage-hmp-out
  - thi20-salvage-substrate-identity
  - thi20-salvage-amino-charge
  - thi20-salvage-amino-in
  - thi20-salvage-amino-hmp-out
  - thi20-salvage-thiamine-charge
  - thi20-salvage-water-in
  - thi20-salvage-water-charge
  - thi20-salvage-hmp-charge
  - thi20-salvage-inhibition
  - thi20-salvage-het-charge
  - thi20-salvage-proton-out
  - thi20-salvage-proton-charge
  - thi20-salvage-amino-water-in
  - thi20-salvage-ammonium-out
  - thi20-salvage-ammonium-charge
  - thi20-salvage-mgatp
  - thi20-salvage-het-sources
  - thi20-salvage-alternative-substrate
  - thi20-salvage-extract-response
  - thi20-salvage-directions
  - thi20-salvage-abstract
  - thi5-family-limit
  - thi5-family-probe
  - thi5-family-rescue
  - thi5-family-plp
  - thi5-family-crystal
  - thi5-family-seq
  - thi5-family-atlas
  - thi5-family-thi5gene
  - thi5-family-thi5protein
  - thi5-family-thi5growth
  - thi5-family-thi5rna
  - thi5-family-thi5gfp
  - thi5-family-thi11gene
  - thi5-family-thi11protein
  - thi5-family-thi11growth
  - thi5-family-thi11rna
  - thi5-family-thi11gfp
  - thi5-family-thi12gene
  - thi5-family-thi12protein
  - thi5-family-thi12growth
  - thi5-family-thi12rna
  - thi5-family-thi12gfp
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi13-hmp-response
  - thi5-comparator-4h6d
  - atlas-filter
  - thi-pool-method
  - thi-pool-limits
  - thi-pool-pair1
  - thi-pool-pair2
  - thi-pool-cto1id
  - thi-pool-cto1pool
  - thi-pool-cto1raw
  - thi-pool-thi80id
  - thi-pool-thi80pool
  - thi-pool-thi80raw
  - thi-pool-thi6id
  - thi-pool-thi6pool
  - thi-pool-thi6raw
  - thi-pool-thi20id
  - thi-pool-thi20pool
  - thi-pool-thi20raw
  - thi-pool-nuclear
  - thi-pool-groups
  - thi-pool-raw-groups
  - thi-pool-tpc1
  - thi-pool-signals
  - tracer-b6
  - tracer-his
  - tracer-gly
  - tracer-plp
  - tracer-residue
  - tracer-product
  - tracer-competition
  - tracer-b6-n
  - tracer-b6-c
  - tracer-his-n
  - tracer-his-c
  - tracer-nmr
  - tracer-aerobic
  - tracer-map
  - tracer-vitamers
  - tracer-ammonium
  - tracer-carbon
  - tracer-competitor
  - tracer-workup
  - tracer-oxygen
  - tracer-nitrogen
  - tracer-limit
  - tracer-check-derivative
  - tracer-check-nitrogen-control
  - tracer-check-mixture
  - tracer-check-permeability
  - tracer-check-index
  - tracer-check-reuse
  - tracer-check-peak
  - tracer-check-alternative
  - tracer-check-growth-control
  - tracer-check-phosphates
  - thi4-step-nad
  - thi4-step-wat
  - thi4-step-nic
  - thi4-step-hyd
  - thi4-step-gly
  - thi4-step-adt
  - thi4-step-cys
  - thi4-step-dha
  - thi4-step-cleave
  - thi4-step-prep
  - thi4-step-isomer
  - thi4-step-later
  - thi4-step-imine
  - thi4-step-deposit
  - thi4-step-bypass
  - thi4-step-variants
  - thi4-step-route
  - thi4-step-sulfur
  - thi4-step-identity
  - thi4-step-account
  - thi4-check-f3
  - thi4-check-f4
  - thi4-check-f5
  - thi4-check-wt
  - thi4-check-allele
  - thi4-check-sites
  - thi4-check-control
  - thi4-check-caption
  - thi4-check-reaction
  - thiazole-tracer-positions
  - thiazole-tracer-control
  - thiazole-tracer-methionine
  - thiazole-tracer-split
  - thiazole-tracer-nitrogen
  - thiazole-tracer-separate
  - thiazole-tracer-species
  - thiazole-tracer-carbon
  - thiazole-tracer-boundary
  - thiazole-scan-strain
  - thiazole-scan-fragments
  - thiazole-scan-nitrogen
  - thiazole-scan-unit
  - thiazole-scan-recovery
  - thiazole-scan-site
  - thiazole-scan-purity
  - thi4-adt-replace
  - thi4-adt-refinement
  - thi4-adt-chains
  - thi4-adt-state
  - thi4-adt-parent
  - thi4-adt-ligand
  - thi4-adt-contacts
  - thi4-adt-assembly
  - thi4-adt-convert
  - thi4-adt-host
  - thi4-adt-identity
  - thi4-adt-proposal
  - thi4-adt-earlier
  - thi4-adt-ion
  - thi4-adt-cleave
  - thi4-adt-vinyl
  - thi4-adt-aggregate
  - thi4-adt-sulfide
  - thi4-adt-growth
  - thi4-adt-reporter
  - thi4-adt-protein
  - thi4-adt-workup
  - thi4-adt-plants
  - thi4-adt-decay
  - thi4-adt-letters
  - thi4-adt-sites
  - thdp-id
  - thdp-activity
  - thdp-stress
  - thdp-construct
  - thdp-rates
  - thdp-kcat
  - thdp-damage
  - thdp-assay
  - thdp-adt
  - thdp-cto
  - thdp-pho
  - thdp-tag
  - thdp-yc
  - thdp-pv
  - thdp-yf
  - thdp-cf
  - thdp-link
  - thdp-58937
  - thdp-15377
  - thdp-37575
  - thdp-43474
  - thdp-15378
  - thdp-challenge
  - thdp-replicates
  - thdp-group
  - thi3-study-reg
  - thi3-study-pdc
  - thi3-study-two
  - thi3-study-host
  - thi3-study-pad
  - thi3-study-tad
  - thi3-study-pact
  - thi3-study-tact
  - thi3-study-pbind
  - thi3-study-tbind
  - thi3-study-pull
  - thi3-study-fragment
  - thi3-study-allele
  - thi3-study-group
  - thi3-study-loss
  - thi3-study-rna
  - thi3-study-scale
  - thi3-study-cis
  - thi3-study-THI13
  - thi3-study-THI11
  - thi3-study-THI12
  - thi3-study-THI5
  - thi3-study-chip4
  - thi3-study-chip20
  - thi3-study-tpull
  - thi3-study-ref-THI13
  - thi3-study-ref-THI11
  - thi3-study-ref-THI12
  - thi3-study-ref-THI5
  - snz-study-id3
  - snz-study-id2
  - snz-study-glut3
  - snz-study-glut2
  - snz-study-reaction
  - snz-study-chem
  - snz-study-strain
  - snz-study-loci
  - snz-study-sole3
  - snz-study-sole2
  - snz-study-bypass
  - snz-study-media
  - snz-study-rna
  - snz-study-tag
  - snz-study-assay
  - snz-study-rates
  - snz-study-scope
  - snz-study-figure-2
  - snz-study-figure-3
  - snz-study-figure-4
  - snz-study-figure-7
  - snz-study-pho-report
  - snz-study-pho-panel
  - thi5-iron-iron
  - thi5-iron-inferred
  - thi5-iron-prep
  - thi5-iron-standards
  - thi5-iron-cys
  - thi5-iron-pocket
  - thi5-iron-plate
  - thi5-iron-rescue
  - thi5-iron-plp
  - thi5-iron-4h65
  - thi5-iron-4h67
  - thi5-iron-4h6d
  - thi5-iron-plate3
  - thi5-iron-plate5
  - thiamine-tpc1-id
  - thiamine-tpc1-goa
  - thiamine-tpc1-function
  - thiamine-tpc1-process
  - thiamine-tpc1-membrane
  - thiamine-tpc1-construct
  - thiamine-tpc1-control
  - thiamine-tpc1-exchange
  - thiamine-tpc1-transport
  - thiamine-tpc1-counter
  - thiamine-tpc1-strain
  - thiamine-tpc1-loc
  - thiamine-tpc1-pool
  - thiamine-tpc1-als
  - thiamine-tpc1-growth
  - thiamine-tpc1-ethanol
  - thiamine-tpc1-rich
  - thiamine-tpc1-model
  - thiamine-tpc1-figure1
  - thiamine-tpc1-figure2
  - thiamine-tpc1-figure3
  - thiamine-tpc1-figure4
  - thiamine-tpc1-figure5
  - thiamine-stress-het
  - thiamine-stress-contrast
  - thiamine-stress-contents
  - thiamine-stress-design
  - thiamine-stress-syn
  - thiamine-stress-kin
  - thiamine-stress-supp
  - thiamine-stress-activity
  - thiamine-stress-aging
  - thiamine-stress-stress
  - thiamine-stress-late
  - thiamine-stress-dose
  - thiamine-stress-rna
  - thiamine-stress-perox
  - thiamine-stress-mutants
  - thiamine-stress-kow
  - thiamine-stress-wol
  - thiamine-recheck-plp
  - thiamine-recheck-diphosphate
  - thiamine-recheck-construct
  - thiamine-recheck-measurement
  - thiamine-recheck-species
  - thiamine-bypass-markers
  - thiamine-bypass-pair
  - thiamine-bypass-strains
  - thiamine-bypass-design
  - thiamine-bypass-grid
  - thiamine-bypass-hmp
  - thiamine-bypass-het
  - thiamine-bypass-vit
  - thiamine-bypass-codedHMP
  - thiamine-bypass-codedHET
  - thiamine-bypass-repeat
  - thiamine-bypass-diphos
  - thiamine-bypass-growth
  - thiamine-bypass-capacity
  - thiamine-bypass-restored
  - thiamine-bypass-allele
  - thiamine-bypass-rescue
  - thiamine-bypass-insert
  - thiamine-bypass-controls
  - thiamine-bypass-e370k
  - adt-coupling-source
  - adt-coupling-old
  - adt-coupling-structure
  - adt-coupling-protein
  - adt-coupling-reagent
  - adt-coupling-trace
  - adt-coupling-readout
  - adt-coupling-path
  - adt-coupling-yeast
  - adt-coupling-foreign
  - adt-coupling-balance
  - adt-coupling-contrast
  - adt-coupling-left
  - adt-coupling-right
  - thi6-native
  - thi6-substrates
  - thi6-coupling-order
  - thi6-substrate-alternatives
  - adt-assay-cleavage
  - adt-assay-preparations
  - thi13-gene
  - thi-rna-array
  - thi13-precursor-background
  - thi13-precursor-control
  - thi13-precursor-het
  - thi13-precursor-growth
  - thi13-precursor-conditions
  - thi13-precursor-THI11
  - thi13-precursor-THI5
  - thi13-precursor-THI12
  - thi13-precursor-geo
  - thi13-precursor-workbook
  - thi13-precursor-probe-THI5
  - thi13-precursor-probe-THI13
  - thi13-precursor-probe-THI11
  - thi13-precursor-probe-THI12
  - hst-thi71-nam13
  - hst-thi71-shared
  - hst-thi71-array13
  - hst-thi71-specific
  - hst-thi71-nm-001183490-1
  - hst-thi71-nm-001182124-1
  - hst-thi71-nm-001183611-3
  - hst-thi71-nm-001181273-1
  - hst-thi71-gpl2529
  - nrt1-locus
  - nrt1-reference
  - hst-thi71-series
  - hst-thi71-rna
  - hst-thi71-nam4
  - hst-thi71-nr4
  - hst-thi71-nam71
  - hst-thi71-array4
  - hst-thi71-array71
  - hst-thi71-gse18488
  - hst-thi71-f2
  - hst-thi71-f3
  - hst-thi71-tag
  - hst-thi71-loss
  - hst-thi71-occupancy
  - hst-thi71-histone
  - hst-thi71-substrate
  - hst1-sequence
  - hst1-repression
  - hst1-rna
  - hst1-association
  - hst1-histones
  - thi6-structure-assays
  - thi6-structure-soak
  - thi6-structure-bound
  - thi6-structure-lys
  - thi6-structure-sclys
  - thi6-structure-check-3nm1
  - thi6-structure-proposed
  - thi6-structure-thiol
  - thi6-structure-base
  - thi6-structure-metal5
  - thi6-structure-metal6
  - thi6-structure-glutamate
  - thi6-structure-atr
  - thi6-structure-check-3nl5
  - thi6-structure-channel
  - thi6-structure-sites
  - thi6-structure-check-3nl6
  - thi6-gene
  - thi6-separation
  - thi6-metal
  - thi6-occupancy
  - cto1-assay-screen
  - cto1-assay-profile
  - cto1-assay-turnover
  - cto1-assay-kinetics
  - cto1-assay-phosphate
  - cto1-assay-image
  - cto1-assay-extracts
  - cto1-assay-bars
  - cto1-cellular-assay
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-tagged-location
  - tmp-hydrolysis
  - thi80-substrate
  - thi13-product-conflict
  - thi13-product-protein
  - thi13-product-first20
  - thi13-product-first21
  - thi13-product-second20
  - thi13-product-second21
  - thi13-product-salvage
  - thi13-product-readout
  - thi13-product-extra
  - thi13-product-shared
  - thi13-product-thiazole
  - thi13-product-coupling
  - kinase-pairs
  - thi20-thi21-coupling
  - thi20-kinase-transfer
  - vitamer-pools-sampling
  - vitamer-pools-limits
  - vitamer-pools-counts
  - vitamer-pools-partition
  - vitamer-pools-inside
  - vitamer-pools-sensitivity
  - thi5-family-strain-survey
  - vitamer-pools-whole
  - vitamer-pools-test
  - vitamer-pools-first
  - vitamer-pools-second
  - vitamer-pools-third
  - vitamer-pools-fourth
  - vitamer-pools-sum
  - vitamer-pools-outside
  - vitamer-pools-damage
  details: The survey separates three thiamine forms in both whole cells and the supernatant.
    The BY4741 experiment compares whole cells with and without Cto1. The two experiments
    differ in strain coverage and extraction method. Neither measures a cytosolic
    rate. In a common pool the three modeled conversions could return thiamine monophosphate,
    free thiamine and diphosphate to their initial amounts while consuming ATP. Periplasmic
    Pho3 would require transport to feed the intracellular kinase.
  dimensions:
  - name: evidence_tier
    value: Chromatographic detection
    definition: I checked the reported counts against the stacked bars. Thin components
      can disappear within the outlines. The 19 samples below the monophosphate detection
      limit cannot be counted as having zero monophosphate.
    evidence_ids:
    - vitamer-pools-sampling
    - vitamer-pools-limits
    - vitamer-pools-counts
    - vitamer-pools-partition
    - vitamer-pools-inside
    - vitamer-pools-sensitivity
    - thi5-family-strain-survey
  - name: taxon_condition
    value: Different S. cerevisiae comparisons
    definition: The strain survey sampled 48 prototrophs. The separate BY4741 study
      tested the effect of deleting YCR015C. I did not treat strain-to-strain variation
      as a deletion phenotype.
    evidence_ids:
    - vitamer-pools-sampling
    - vitamer-pools-limits
    - vitamer-pools-counts
    - vitamer-pools-partition
    - vitamer-pools-inside
    - vitamer-pools-sensitivity
    - thi5-family-strain-survey
    - vitamer-pools-whole
    - vitamer-pools-test
    - cto1-assay-extracts
    - cto1-assay-kinetics
    - cto1-assay-bars
  - name: source_object
    value: Cell pellet and filtered medium
    definition: Figure 5a describes the forms inside cells. Figure 5b describes the
      extracellular forms. Figure 5c divides total vitamin between the two fractions.
      The correlation with membrane damage concerns that last division.
    evidence_ids:
    - vitamer-pools-sampling
    - vitamer-pools-outside
    - vitamer-pools-damage
    - vitamer-pools-limits
    - vitamer-pools-counts
    - vitamer-pools-partition
    - vitamer-pools-inside
    - vitamer-pools-sensitivity
    - thi5-family-strain-survey
  - name: component_role
    value: Possible turnover at constant vitamin content
    definition: I checked Rhea 22329, 47949, 11577 and 27999 against the native coefficients.
      Coupling supplies a new intact vitamin. The three subsequent reactions would
      conserve the vitamin while converting ATP to AMP and releasing two phosphates.
    evidence_ids:
    - vitamer-pools-first
    - vitamer-pools-second
    - vitamer-pools-third
    - vitamer-pools-fourth
    - vitamer-pools-sum
    - thdp-assay
    - thdp-rates
    - thdp-cto
    - thiamine-tpc1-transport
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Purified Cto1 hydrolyzes thiamine monophosphate. A whole-cell measurement
    cannot assign a share of this hydrolysis to Cto1. The direct product of Thi13,
    the native enzyme that cleaves the adenylated thiazole and the timing of carbon
    loss remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - thi20-salvage-domains
  - thi20-salvage-n-terminus
  - thi20-salvage-his-tags
  - thi20-salvage-kinase-identity
  - thi20-salvage-coupled-yields
  - thi20-salvage-protein-assays
  - thi20-salvage-free-hmp
  - thi20-salvage-physiological-scope
  - thi20-salvage-haas
  - thi20-salvage-identity
  - thi20-salvage-hydrolysis-annotation
  - thi20-salvage-extracts
  - thi20-salvage-c-terminal
  - thi20-salvage-thiazole
  - thi20-salvage-time-course
  - thi20-salvage-conflicting-account
  - thi20-salvage-thiamine-in
  - thi20-salvage-het-out
  - thi20-salvage-hmp-out
  - thi20-salvage-substrate-identity
  - thi20-salvage-amino-charge
  - thi20-salvage-amino-in
  - thi20-salvage-amino-hmp-out
  - thi20-salvage-thiamine-charge
  - thi20-salvage-water-in
  - thi20-salvage-water-charge
  - thi20-salvage-hmp-charge
  - thi20-salvage-inhibition
  - thi20-salvage-het-charge
  - thi20-salvage-proton-out
  - thi20-salvage-proton-charge
  - thi20-salvage-amino-water-in
  - thi20-salvage-ammonium-out
  - thi20-salvage-ammonium-charge
  - thi20-salvage-mgatp
  - thi20-salvage-het-sources
  - thi20-salvage-alternative-substrate
  - thi20-salvage-extract-response
  - thi20-salvage-directions
  - thi20-salvage-abstract
  - predecessor
  - thi5-family-limit
  - thi5-family-probe
  - thi5-family-rescue
  - thi5-family-plp
  - thi5-family-crystal
  - thi5-family-seq
  - thi5-family-atlas
  - thi5-family-thi5gene
  - thi5-family-thi5protein
  - thi5-family-thi5growth
  - thi5-family-thi5rna
  - thi5-family-thi5gfp
  - thi5-family-thi11gene
  - thi5-family-thi11protein
  - thi5-family-thi11growth
  - thi5-family-thi11rna
  - thi5-family-thi11gfp
  - thi5-family-thi12gene
  - thi5-family-thi12protein
  - thi5-family-thi12growth
  - thi5-family-thi12rna
  - thi5-family-thi12gfp
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi13-hmp-response
  - thi5-comparator-4h6d
  - atlas-filter
  - thi5-family-strain-survey
  - thi-pool-method
  - thi-pool-limits
  - thi-pool-thi20pool
  - thi-pool-thi20raw
  - thi-pool-thi6pool
  - thi-pool-thi6raw
  - thi-pool-cto1id
  - thi-pool-cto1pool
  - thi-pool-cto1raw
  - thi-pool-thi80pool
  - thi-pool-thi80raw
  - thi-pool-pair1
  - thi-pool-pair2
  - thi-pool-groups
  - thi-pool-raw-groups
  - thi-pool-signals
  - tracer-b6
  - tracer-his
  - tracer-gly
  - tracer-plp
  - tracer-residue
  - tracer-product
  - tracer-competition
  - tracer-b6-n
  - tracer-b6-c
  - tracer-his-n
  - tracer-his-c
  - tracer-nmr
  - tracer-aerobic
  - tracer-map
  - tracer-vitamers
  - tracer-ammonium
  - tracer-carbon
  - tracer-competitor
  - tracer-workup
  - tracer-oxygen
  - tracer-nitrogen
  - tracer-limit
  - tracer-check-derivative
  - tracer-check-nitrogen-control
  - tracer-check-mixture
  - tracer-check-permeability
  - tracer-check-index
  - tracer-check-reuse
  - tracer-check-peak
  - tracer-check-alternative
  - tracer-check-growth-control
  - tracer-check-phosphates
  - thi4-check-wt
  - thi4-check-control
  - thi4-check-caption
  - thiazole-tracer-boundary
  - thiazole-tracer-carbon
  - thiazole-scan-site
  - thiazole-scan-unit
  - thi4-adt-replace
  - thi4-adt-refinement
  - thi4-adt-chains
  - thi4-adt-state
  - thi4-adt-parent
  - thi4-adt-ligand
  - thi4-adt-contacts
  - thi4-adt-assembly
  - thi4-adt-convert
  - thi4-adt-host
  - thi4-adt-identity
  - thi4-adt-proposal
  - thi4-adt-earlier
  - thi4-adt-ion
  - thi4-adt-cleave
  - thi4-adt-vinyl
  - thi4-adt-aggregate
  - thi4-adt-sulfide
  - thi4-adt-growth
  - thi4-adt-reporter
  - thi4-adt-protein
  - thi4-adt-workup
  - thi4-adt-plants
  - thi4-adt-decay
  - thi4-adt-letters
  - thi4-adt-sites
  - thdp-id
  - thdp-activity
  - thdp-stress
  - thdp-construct
  - thdp-rates
  - thdp-kcat
  - thdp-damage
  - thdp-assay
  - thdp-cto
  - thdp-pho
  - thdp-tag
  - thdp-yc
  - thdp-pv
  - thdp-yf
  - thdp-cf
  - thdp-link
  - thdp-58937
  - thdp-15377
  - thdp-37575
  - thdp-43474
  - thdp-15378
  - thdp-challenge
  - thdp-replicates
  - thdp-group
  - thdp-adt
  - thi3-study-allele
  - thi3-study-group
  - thi3-study-loss
  - thi3-study-rna
  - thi3-study-scale
  - thi3-study-THI13
  - thi3-study-THI11
  - thi3-study-THI12
  - thi3-study-THI5
  - thi3-study-ref-THI13
  - thi3-study-ref-THI11
  - thi3-study-ref-THI12
  - thi3-study-ref-THI5
  - snz-study-reaction
  - snz-study-chem
  - snz-study-strain
  - snz-study-loci
  - snz-study-sole3
  - snz-study-sole2
  - snz-study-bypass
  - snz-study-tag
  - snz-study-assay
  - snz-study-rates
  - snz-study-scope
  - snz-study-figure-3
  - snz-study-figure-7
  - snz-study-pho-report
  - snz-study-pho-panel
  - thi5-iron-iron
  - thi5-iron-inferred
  - thi5-iron-prep
  - thi5-iron-standards
  - thi5-iron-cys
  - thi5-iron-pocket
  - thi5-iron-plate
  - thi5-iron-rescue
  - thi5-iron-plp
  - thi5-iron-4h65
  - thi5-iron-4h67
  - thi5-iron-4h6d
  - thi5-iron-plate3
  - thi5-iron-plate5
  - thiamine-tpc1-id
  - thiamine-tpc1-goa
  - thiamine-tpc1-function
  - thiamine-tpc1-process
  - thiamine-tpc1-membrane
  - thiamine-tpc1-construct
  - thiamine-tpc1-control
  - thiamine-tpc1-exchange
  - thiamine-tpc1-transport
  - thiamine-tpc1-counter
  - thiamine-tpc1-strain
  - thiamine-tpc1-loc
  - thiamine-tpc1-pool
  - thiamine-tpc1-als
  - thiamine-tpc1-growth
  - thiamine-tpc1-ethanol
  - thiamine-tpc1-rich
  - thiamine-tpc1-model
  - thiamine-tpc1-figure1
  - thiamine-tpc1-figure2
  - thiamine-tpc1-figure3
  - thiamine-tpc1-figure4
  - thiamine-tpc1-figure5
  - thiamine-stress-het
  - thiamine-stress-contrast
  - thiamine-stress-contents
  - thiamine-stress-design
  - thiamine-stress-syn
  - thiamine-stress-kin
  - thiamine-stress-supp
  - thiamine-stress-activity
  - thiamine-stress-aging
  - thiamine-stress-stress
  - thiamine-stress-late
  - thiamine-stress-dose
  - thiamine-stress-rna
  - thiamine-stress-perox
  - thiamine-stress-mutants
  - thiamine-stress-kow
  - thiamine-stress-wol
  - thiamine-recheck-plp
  - thiamine-recheck-diphosphate
  - thiamine-recheck-construct
  - thiamine-recheck-measurement
  - thiamine-recheck-species
  - thiamine-bypass-markers
  - thiamine-bypass-pair
  - thiamine-bypass-strains
  - thiamine-bypass-design
  - thiamine-bypass-grid
  - thiamine-bypass-hmp
  - thiamine-bypass-het
  - thiamine-bypass-vit
  - thiamine-bypass-codedHMP
  - thiamine-bypass-codedHET
  - thiamine-bypass-repeat
  - thiamine-bypass-diphos
  - thiamine-bypass-growth
  - thiamine-bypass-capacity
  - thiamine-bypass-restored
  - thiamine-bypass-allele
  - thiamine-bypass-rescue
  - thiamine-bypass-insert
  - thiamine-bypass-controls
  - thiamine-bypass-e370k
  - adt-coupling-source
  - adt-coupling-old
  - adt-coupling-structure
  - adt-coupling-protein
  - adt-coupling-reagent
  - adt-coupling-trace
  - adt-coupling-readout
  - adt-coupling-path
  - adt-coupling-yeast
  - adt-coupling-foreign
  - adt-coupling-balance
  - adt-coupling-contrast
  - adt-coupling-left
  - adt-coupling-right
  - thi6-native
  - thi6-substrates
  - thi6-coupling-order
  - thi6-substrate-alternatives
  - adt-assay-cleavage
  - adt-assay-preparations
  - thi13-gene
  - thi-rna-array
  - thi13-precursor-background
  - thi13-precursor-control
  - thi13-precursor-het
  - thi13-precursor-growth
  - thi13-precursor-conditions
  - thi13-precursor-THI11
  - thi13-precursor-THI5
  - thi13-precursor-THI12
  - thi13-precursor-geo
  - thi13-precursor-workbook
  - thi13-precursor-probe-THI5
  - thi13-precursor-probe-THI13
  - thi13-precursor-probe-THI11
  - thi13-precursor-probe-THI12
  - hst-thi71-nam13
  - hst-thi71-shared
  - hst-thi71-array13
  - hst-thi71-nr4
  - hst-thi71-nam4
  - hst-thi71-substrate
  - cto1-deletion-data
  - thi6-structure-assays
  - thi6-structure-soak
  - thi6-structure-bound
  - thi6-structure-lys
  - thi6-structure-sclys
  - thi6-structure-check-3nm1
  - thi6-structure-channel
  - thi6-structure-sites
  - thi6-structure-check-3nl6
  - cto1-assay-extracts
  - cto1-assay-bars
  - cto1-cellular-assay
  - cto1-metal-activation
  - cto1-tagged-location
  - tmp-hydrolysis
  - thi80-substrate
  - thi13-product-conflict
  - thi13-product-protein
  - thi13-product-first20
  - thi13-product-first21
  - thi13-product-second20
  - thi13-product-second21
  - thi13-product-salvage
  - thi13-product-readout
  - thi13-product-extra
  - thi13-product-shared
  - thi13-product-thiazole
  - thi13-product-coupling
  - kinase-pairs
  - thi20-thi21-coupling
  - thi20-kinase-transfer
  - cto1-assay-kinetics
  - vitamer-pools-sampling
  - vitamer-pools-limits
  - vitamer-pools-counts
  - vitamer-pools-partition
  - vitamer-pools-inside
  - vitamer-pools-sensitivity
  - vitamer-pools-whole
  - vitamer-pools-test
  - vitamer-pools-first
  - vitamer-pools-second
  - vitamer-pools-third
  - vitamer-pools-fourth
  - vitamer-pools-sum
  - vitamer-pools-outside
  - vitamer-pools-damage
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: All 268 pathway links and 27 detailed links reach the expected entries.
    The other 20,864 exported pathway edges, all 6,877 nodes and all seven protein
    mappings are unchanged.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - projection
  - thiamine-recheck-plp
  - thiamine-recheck-diphosphate
  - thiamine-recheck-construct
findings:
- finding_id: thi13-net-chemistry
  issue_key: thiamin-yeast-20261211-thi13-net-chemistry
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: THI13 supports the aerobic HMP branch while its complete enzyme chemistry
    remains unresolved
  description: The IFO 1234 spectra and earlier isotope studies identify precursors
    of the pyrimidine. The aerobic phenotype of RWY11 supports the contribution of
    THI13. The experiments do not measure atom transfer by isolated Thi13 or determine
    its products, metal occupancy and redox balance.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  - mechanistic_edges[id=edge-021]
  - mechanistic_edges[id=edge-086]
  - mechanistic_edges[id=function-65069bb6ff1e]
  - mechanistic_edges[id=function-c890fae71f8d]
  - mechanistic_edges[id=function-22e6814dd574]
  - mechanistic_edges[id=thi13-aerobic-hmp-genetic-contribution]
  - mechanistic_edges[id=thi13-gfp-cytosolic]
  - mechanistic_edges[id=edge-009]
  - mechanistic_edges[id=edge-075]
  - mechanistic_edges[id=thi20-aminomethylpyrimidine-hydrolysis]
  - mechanistic_edges[id=thi20-amino-hmp-to-kinase]
  - mechanistic_edges[id=thi5-encodes-thi5-protein]
  - mechanistic_edges[id=thi5-aerobic-hmp-genetic-contribution]
  - mechanistic_edges[id=thiamine-regulates-thi5-rna]
  - mechanistic_edges[id=hmp-regulates-thi5-rna]
  - mechanistic_edges[id=thi5-gfp-cytosolic]
  - mechanistic_edges[id=thi11-encodes-thi11-protein]
  - mechanistic_edges[id=thi11-aerobic-hmp-genetic-contribution]
  - mechanistic_edges[id=thiamine-regulates-thi11-rna]
  - mechanistic_edges[id=hmp-regulates-thi11-rna]
  - mechanistic_edges[id=thi11-gfp-cytosolic]
  - mechanistic_edges[id=thi12-encodes-thi12-protein]
  - mechanistic_edges[id=thi12-aerobic-hmp-genetic-contribution]
  - mechanistic_edges[id=thiamine-regulates-thi12-rna]
  - mechanistic_edges[id=hmp-regulates-thi12-rna]
  - mechanistic_edges[id=thi12-gfp-cytosolic]
  - mechanistic_edges[id=thi20-cytosol-fraction]
  - mechanistic_edges[id=edge-032]
  - mechanistic_edges[id=edge-047]
  - references[id=PMID:41330938]
  - references[id=DOI:10.1038/s41467-025-66946-8]
  - mechanistic_edges[id=pyridoxine-to-thiamine-pyrimidine]
  - mechanistic_edges[id=histidine-to-thiamine-pyrimidine]
  - mechanistic_edges[id=function-61fdd10aa59d]
  - mechanistic_edges[id=function-d06c8b080abf]
  - participants[id=CHEBI:16709]
  - participants[id=CHEBI:57595]
  - references[id=CHEBI:16709]
  - references[id=CHEBI:57595]
  - references[id=CHEBI:143915]
  - references[id=CHEBI:29979]
  - references[id=CHEBI:58354]
  - references[id=PMID:8220238]
  - references[id=PMID:7981664]
  - references[id=PMID:8528151]
  - references[id=PMID:2643995]
  - references[id=PMID:14570482]
  - references[id=PMID:18388401]
  - references[id=PMID:10706422]
  - references[id=PMID:12777485]
  - mechanistic_edges[id=thi3-regulates-thiamine-biosynthesis]
  - references[id=PMID:25494835]
  - mechanistic_edges[id=snz3-synthesizes-plp]
  - mechanistic_edges[id=snz3-has-output-597326]
  - mechanistic_edges[id=snz3-plp-upstream-of-hmp-synthesis]
  - references[id=PMID:30498136]
  - mechanistic_edges[id=cofactor-0a39df6c6817]
  - mechanistic_edges[id=thi5-iron-cofactor]
  - references[id=UniProtKB:P43534]
  - references[id=UniProtKB:Q07748]
  - references[id=PMID:23048037]
  - references[id=DOI:10.2210/pdb4h65/pdb]
  - references[id=DOI:10.2210/pdb4h67/pdb]
  - references[id=DOI:10.2210/pdb4h6d/pdb]
  - mechanistic_edges[id=snz3-has-input-58273]
  - mechanistic_edges[id=snz3-has-input-59776]
  - mechanistic_edges[id=snz3-has-input-28938]
  - mechanistic_edges[id=snz3-has-output-43474]
  - mechanistic_edges[id=snz3-has-output-15377]
  - mechanistic_edges[id=snz3-has-output-15378]
  - mechanistic_edges[id=edge-044]
  - mechanistic_edges[id=thi20-pyrimidine-branch-growth]
  - mechanistic_edges[id=thi21-pyrimidine-branch-growth]
  - references[id=PMID:35037254]
  - references[id=DOI:10.1111/nph.17974]
  - mechanistic_edges[id=het-regulates-thi13-rna]
  - mechanistic_edges[id=hmp-regulates-thi13-rna]
  - mechanistic_edges[id=thiamine-regulates-thi13-rna]
  - mechanistic_edges[id=hst1-regulates-thi13-expression]
  - mechanistic_edges[id=edge-081]
  - mechanistic_edges[id=edge-010]
  - mechanistic_edges[id=edge-017]
  - mechanistic_edges[id=edge-039]
  - mechanistic_edges[id=edge-050]
  - mechanistic_edges[id=edge-080]
  - mechanistic_edges[id=thiazole-kinase-in-30616]
  - mechanistic_edges[id=edge-079]
  - reactions[id=gomodel:OHMETPYRKIN-RXN]
  - reactions[id=gomodel:PYRIMSYN3-RXN]
  - reactions[id=gomodel:RXN3O-9804]
  - reactions[id=gomodel:YeastPathways_PWY3O-17/6a4c244800007660]
  - reactions[id=gomodel:YeastPathways_PWY3O-17/6a4c244800007677]
  evidence_ids:
  - native
  - thi20-thi21-coupling
  - thi6-substrates
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - thi4-bound-adt
  - adt-assay-cleavage
  - adt-assay-preparations
  - thi4-crystal-product
  - thi4-2gjc-assembly
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi5-comparator-4h65
  - thi5-comparator-4h67
  - thi5-comparator-4h6d
  - predecessor
  - source-bindings
  - thi13-gene
  - thi-rna-array
  - thi13-hmp-response
  - hst1-repression
  - hst1-rna
  - thi20-both-steps
  - kinase-pairs
  - kinase-rescue
  - thi13-thi80-locations
  - atlas-design
  - atlas-filter
  - thi20-kinase-transfer
  - hmpp-phosphorylation
  - thi20-salvage-domains
  - thi20-salvage-n-terminus
  - thi20-salvage-his-tags
  - thi20-salvage-free-hmp
  - thi20-salvage-coupled-yields
  - thi20-salvage-physiological-scope
  - thi5-family-limit
  - thi5-family-probe
  - thi5-family-rescue
  - thi5-family-plp
  - thi5-family-crystal
  - thi5-family-seq
  - thi5-family-atlas
  - thi5-family-thi5gene
  - thi5-family-thi5protein
  - thi5-family-thi5growth
  - thi5-family-thi5rna
  - thi5-family-thi5gfp
  - thi5-family-thi11gene
  - thi5-family-thi11protein
  - thi5-family-thi11growth
  - thi5-family-thi11rna
  - thi5-family-thi11gfp
  - thi5-family-thi12gene
  - thi5-family-thi12protein
  - thi5-family-thi12growth
  - thi5-family-thi12rna
  - thi5-family-thi12gfp
  - thi-pool-method
  - thi-pool-limits
  - thi-pool-thi20pool
  - thi-pool-thi20raw
  - tracer-b6
  - tracer-his
  - tracer-plp
  - tracer-residue
  - tracer-product
  - tracer-competition
  - tracer-b6-n
  - tracer-b6-c
  - tracer-his-n
  - tracer-his-c
  - tracer-nmr
  - tracer-aerobic
  - tracer-map
  - tracer-vitamers
  - tracer-ammonium
  - tracer-carbon
  - tracer-competitor
  - tracer-workup
  - tracer-oxygen
  - tracer-limit
  - tracer-check-derivative
  - tracer-check-nitrogen-control
  - tracer-check-mixture
  - tracer-check-permeability
  - tracer-check-index
  - tracer-check-reuse
  - tracer-check-alternative
  - tracer-check-growth-control
  - thi3-study-allele
  - thi3-study-group
  - thi3-study-loss
  - thi3-study-rna
  - thi3-study-scale
  - thi3-study-THI13
  - thi3-study-THI11
  - thi3-study-THI12
  - thi3-study-THI5
  - thi3-study-ref-THI13
  - thi3-study-ref-THI11
  - thi3-study-ref-THI12
  - thi3-study-ref-THI5
  - snz-study-reaction
  - snz-study-chem
  - snz-study-strain
  - snz-study-loci
  - snz-study-sole3
  - snz-study-sole2
  - snz-study-bypass
  - snz-study-tag
  - snz-study-assay
  - snz-study-rates
  - snz-study-scope
  - snz-study-figure-3
  - snz-study-figure-7
  - thi5-iron-iron
  - thi5-iron-inferred
  - thi5-iron-prep
  - thi5-iron-standards
  - thi5-iron-cys
  - thi5-iron-pocket
  - thi5-iron-plate
  - thi5-iron-rescue
  - thi5-iron-plp
  - thi5-iron-4h65
  - thi5-iron-4h67
  - thi5-iron-4h6d
  - thi5-iron-plate3
  - thi5-iron-plate5
  - thiamine-recheck-plp
  - thiamine-bypass-markers
  - thiamine-bypass-pair
  - thiamine-bypass-hmp
  - thiamine-bypass-codedHMP
  - thiamine-bypass-repeat
  - thiamine-bypass-growth
  - thiamine-bypass-capacity
  - thiamine-bypass-restored
  - thiamine-bypass-diphos
  - thi20-salvage-het-charge
  - thi13-precursor-background
  - thi13-precursor-control
  - thi13-precursor-het
  - thi13-precursor-growth
  - thi13-precursor-conditions
  - thi13-precursor-THI11
  - thi13-precursor-THI5
  - thi13-precursor-THI12
  - thi13-precursor-geo
  - thi13-precursor-workbook
  - thi13-precursor-probe-THI5
  - thi13-precursor-probe-THI13
  - thi13-precursor-probe-THI11
  - thi13-precursor-probe-THI12
  - hst-thi71-nam13
  - hst-thi71-shared
  - hst-thi71-array13
  - hst-thi71-tag
  - hst-thi71-loss
  - hst-thi71-occupancy
  - hst-thi71-histone
  - hst-thi71-substrate
  - hst1-sequence
  - hst1-association
  - hst1-histones
  - hst-thi71-series
  - hst-thi71-rna
  - hst-thi71-nam4
  - hst-thi71-nr4
  - hst-thi71-nam71
  - hst-thi71-array4
  - hst-thi71-array71
  - hst-thi71-gse18488
  - hst-thi71-f2
  - hst-thi71-f3
  - thi13-product-conflict
  - thi13-product-protein
  - thi13-product-first20
  - thi13-product-first21
  - thi13-product-second20
  - thi13-product-second21
  - thi13-product-salvage
  - thi13-product-readout
  - thi13-product-extra
  - thi13-product-shared
  - thi13-product-thiazole
  - thi13-product-coupling
  - vitamer-pools-first
  normalization_reason: The coupled assays start with a supplied pyrimidine and report
    downstream TMP. They do not test the formation of HMP-P by Thi13. The aerobic
    genetic phenotype and the Thi5 structures retain distinct scopes.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-thiamin-primary-followup
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-thiamine-cto1-localization
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-thiamine-biosynthesis-knowledge-level
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T052925Z-thiamin-thi6-thi80
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-thiamine-feedback-and-salvage
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-thiamine-uptake-and-thiazole-salvage
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-thi20-hydrolysis-and-pyrimidine-salvage
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T113133Z-yeast-thi5-family
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T143431Z-yeast-thiamine-pools
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T180923Z-yeast-thiamine-ring-tracers
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T200105Z-yeast-thi4-cleavage
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T004723Z-yeast-thiazole-carbon
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T054945Z-yeast-thi4-adt-tautomer
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T110102Z-yeast-thiamine-phosphates
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T140200Z-yeast-thiamine-alleles
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T221217Z-yeast-snz3-plp
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T060103Z-yeast-thi5-iron
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T125907Z-yeast-thiamine-tpc1
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T182040Z-yeast-thiamine-stress
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T214106Z-yeast-thiamine-quantities
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T050414Z-yeast-thiamine-bypass
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T114928Z-yeast-adt-coupling
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T180812Z-yeast-thi13-precursors
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T010938Z-yeast-hst1-thi71
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T104140Z-yeast-thi6-structures
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T164056Z-yeast-cto1-pools
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T212229Z-yeast-thi13-product-0101
    finding_id: thi13-net-chemistry
  disposition_reason: The survey measures intact vitamin forms after ring coupling.
    It cannot tell whether Thi13 supplies free hydroxymethylpyrimidine or its phosphate.
    The aerobic growth comparison still leaves the direct products and redox stoichiometry
    unresolved.
- finding_id: adt-conversion
  issue_key: thiamin-yeast-20261211-adt-conversion
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The yeast enzyme and physiological steps connecting ADT to thiazole phosphate
    remain unresolved
  description: Yeast Thi4 forms a carboxylated product. An added hydrolase can cleave
    isolated ADT. A separate assay used its tautomer. Neither identifies the native
    yeast enzyme or establishes whether carbon loss precedes Thi6 coupling.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  - mechanistic_edges[id=edge-005]
  - mechanistic_edges[id=edge-020]
  - mechanistic_edges[id=edge-046]
  - mechanistic_edges[id=edge-055]
  - mechanistic_edges[id=thi6-thiazole-kinase]
  - mechanistic_edges[id=thi6-salvage-to-coupling]
  - mechanistic_edges[id=thi20-thiamine-hydrolysis]
  - mechanistic_edges[id=thiamine-cleavage-out-17957]
  - mechanistic_edges[id=thi20-thiazole-to-thi6-kinase]
  - mechanistic_edges[id=thi6-cytosol-fraction]
  - mechanistic_edges[id=thi20-cytosol-fraction]
  - mechanistic_edges[id=edge-028]
  - references[id=PMID:41330938]
  - references[id=DOI:10.1038/s41467-025-66946-8]
  - mechanistic_edges[id=glycine-to-thiamine-thiazole]
  - mechanistic_edges[id=function-f38c0470cb66]
  - references[id=CHEBI:57305]
  - references[id=PMID:10706422]
  - reaction_mechanisms
  - participants[id=CHEBI:57967]
  - reactions[id=gomodel:RXN3O-401]
  - mechanistic_edges[id=edge-082]
  - mechanistic_edges[id=function-2019d705d002]
  - mechanistic_edges[id=function-c2b38483a732]
  - mechanistic_edges[id=function-08ab80fa07b2]
  - mechanistic_edges[id=function-d5550718ad32]
  - mechanistic_edges[id=function-aafc4502e0ce]
  - references[id=PMID:17309261]
  - references[id=PMID:26919468]
  - references[id=DOI:10.2210/pdb4y4l/pdb]
  - references[id=DOI:10.1021/acs.biochem.6b00030.s001]
  - references[id=CHEBI:57967]
  - references[id=PMID:20968298]
  - references[id=PMID:22031445]
  - references[id=RHEA:55708]
  - references[id=PMID:384994]
  - references[id=PMID:5679359]
  - references[id=PMID:3566774]
  - references[id=DOI:10.2210/pdb2gjc/pdb]
  - references[id=PMID:16734458]
  - mechanistic_edges[id=edge-008]
  - mechanistic_edges[id=edge-001]
  - mechanistic_edges[id=edge-073]
  - mechanistic_edges[id=edge-053]
  - mechanistic_edges[id=thiazole-kinase-in-17957]
  - mechanistic_edges[id=thiamine-regulates-thi4-rna]
  - mechanistic_edges[id=thi4-thiazole-branch-contribution]
  - references[id=DOI:10.2210/pdb3fpz/pdb]
  - references[id=PMID:18652458]
  - references[id=PMID:39777162]
  - references[id=PMID:7941734]
  - references[id=DOI:10.1042/BJ20130516]
  - mechanistic_edges[id=tpc1-thdp-import]
  - references[id=PMID:12411483]
  - mechanistic_edges[id=edge-067]
  - mechanistic_edges[id=thi6-coupling-growth]
  - references[id=PMID:35037254]
  - references[id=DOI:10.1111/nph.17974]
  - mechanistic_edges[id=edge-030]
  - mechanistic_edges[id=edge-037]
  - participants[id=CHEBI:62890]
  - reaction_mechanisms[key=adt-cleavage-with-carboxyl-retention]
  - reaction_mechanisms[key=coupling-with-carboxylated-thiazole]
  - references[id=CHEBI:62890]
  - references[id=RHEA:47848]
  - references[id=DOI:10.1021/ja061413o]
  - mechanistic_edges[id=cofactor-01d1e7e950e7]
  - references[id=DOI:10.2210/pdb3nm1/pdb]
  - references[id=DOI:10.2210/pdb3nl5/pdb]
  - references[id=DOI:10.2210/pdb3nl6/pdb]
  evidence_ids:
  - native
  - thi6-history
  - thi6-separation
  - thi6-native
  - thi6-substrates
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - thi4-bound-adt
  - adt-assay-cleavage
  - adt-assay-preparations
  - thi4-crystal-product
  - thi4-2gjc-assembly
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi5-comparator-4h65
  - thi5-comparator-4h67
  - thi5-comparator-4h6d
  - predecessor
  - source-bindings
  - thi4-gene
  - thi-rna-array
  - thi-recruitment
  - thi-yfp-comparison
  - thi-yfp-inventory
  - hst1-repression
  - hst1-rna
  - hst1-association
  - hst1-histones
  - cleavage-product-detection
  - thi6-coupling-order
  - thi6-substrate-alternatives
  - thi6-complementation
  - thi4-residue-states
  - thiazole-phosphorylation
  - thi6-pairing
  - thi20-salvage-thiazole
  - thi20-salvage-het-out
  - thi20-salvage-het-sources
  - thi20-salvage-coupled-yields
  - thi20-salvage-directions
  - thi20-salvage-protein-assays
  - thi5-family-thi5growth
  - thi5-family-limit
  - thi-pool-method
  - thi-pool-limits
  - thi-pool-thi6pool
  - thi-pool-thi6raw
  - thi-pool-thi20pool
  - thi-pool-thi20raw
  - tracer-gly
  - tracer-workup
  - tracer-nitrogen
  - tracer-limit
  - tracer-check-peak
  - tracer-check-reuse
  - thi4-step-nad
  - thi4-step-wat
  - thi4-step-nic
  - thi4-step-hyd
  - thi4-step-gly
  - thi4-step-adt
  - thi4-step-cys
  - thi4-step-dha
  - thi4-step-cleave
  - thi4-step-prep
  - thi4-step-isomer
  - thi4-step-later
  - thi4-step-imine
  - thi4-step-deposit
  - thi4-step-bypass
  - thi4-step-variants
  - thi4-step-route
  - thi4-step-sulfur
  - thi4-step-identity
  - thi4-step-account
  - thi4-check-f3
  - thi4-check-f4
  - thi4-check-f5
  - thi4-check-wt
  - thi4-check-allele
  - thi4-check-sites
  - thi4-check-control
  - thi4-check-caption
  - thi4-check-reaction
  - thiazole-tracer-positions
  - thiazole-tracer-control
  - thiazole-tracer-methionine
  - thiazole-tracer-split
  - thiazole-tracer-nitrogen
  - thiazole-tracer-separate
  - thiazole-tracer-species
  - thiazole-tracer-carbon
  - thiazole-tracer-boundary
  - thiazole-scan-strain
  - thiazole-scan-fragments
  - thiazole-scan-nitrogen
  - thiazole-scan-unit
  - thiazole-scan-recovery
  - thiazole-scan-site
  - thiazole-scan-purity
  - thi4-adt-replace
  - thi4-adt-refinement
  - thi4-adt-chains
  - thi4-adt-state
  - thi4-adt-parent
  - thi4-adt-ligand
  - thi4-adt-contacts
  - thi4-adt-assembly
  - thi4-adt-convert
  - thi4-adt-host
  - thi4-adt-identity
  - thi4-adt-proposal
  - thi4-adt-earlier
  - thi4-adt-ion
  - thi4-adt-cleave
  - thi4-adt-vinyl
  - thi4-adt-aggregate
  - thi4-adt-sulfide
  - thi4-adt-growth
  - thi4-adt-reporter
  - thi4-adt-protein
  - thi4-adt-workup
  - thi4-adt-plants
  - thi4-adt-decay
  - thi4-adt-letters
  - thi4-adt-sites
  - thdp-adt
  - thdp-construct
  - thiamine-tpc1-growth
  - thiamine-tpc1-figure2
  - thiamine-recheck-construct
  - thiamine-recheck-species
  - thiamine-bypass-strains
  - thiamine-bypass-design
  - thiamine-bypass-het
  - thiamine-bypass-codedHET
  - thiamine-bypass-repeat
  - thiamine-bypass-allele
  - thiamine-bypass-rescue
  - thiamine-bypass-insert
  - thiamine-bypass-controls
  - thiamine-bypass-e370k
  - adt-coupling-source
  - adt-coupling-old
  - adt-coupling-structure
  - adt-coupling-protein
  - adt-coupling-reagent
  - adt-coupling-trace
  - adt-coupling-readout
  - adt-coupling-path
  - adt-coupling-yeast
  - adt-coupling-foreign
  - adt-coupling-balance
  - adt-coupling-contrast
  - adt-coupling-left
  - adt-coupling-right
  - thi13-precursor-growth
  - thi13-precursor-control
  - hst-thi71-nr4
  - hst-thi71-nam4
  - hst-thi71-histone
  - thi6-structure-assays
  - thi6-structure-soak
  - thi6-structure-bound
  - thi6-structure-lys
  - thi6-structure-sclys
  - thi6-structure-check-3nm1
  - thi6-structure-proposed
  - thi6-structure-thiol
  - thi6-structure-base
  - thi6-structure-metal5
  - thi6-structure-metal6
  - thi6-structure-glutamate
  - thi6-structure-atr
  - thi6-structure-check-3nl5
  - thi6-structure-channel
  - thi6-structure-sites
  - thi6-structure-check-3nl6
  - thi6-gene
  - thi6-metal
  - thi6-occupancy
  - vitamer-pools-first
  normalization_reason: The active substrate of yeast Thi6 and the distinction between
    the historical locus names are supported directly. The thiazole kinase phenotype
    constrains the salvage alternative. Neither study identifies a physiological ADT-processing
    enzyme or demonstrates decarboxylation in yeast.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-thiamin-primary-followup
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-thiamine-cto1-localization
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-thiamine-biosynthesis-knowledge-level
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T052925Z-thiamin-thi6-thi80
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-thiamine-feedback-and-salvage
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-thiamine-uptake-and-thiazole-salvage
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-thi20-hydrolysis-and-pyrimidine-salvage
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T113133Z-yeast-thi5-family
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T143431Z-yeast-thiamine-pools
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T180923Z-yeast-thiamine-ring-tracers
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T200105Z-yeast-thi4-cleavage
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T004723Z-yeast-thiazole-carbon
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T054945Z-yeast-thi4-adt-tautomer
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T110102Z-yeast-thiamine-phosphates
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T140200Z-yeast-thiamine-alleles
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T221217Z-yeast-snz3-plp
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T060103Z-yeast-thi5-iron
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T125907Z-yeast-thiamine-tpc1
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T182040Z-yeast-thiamine-stress
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T214106Z-yeast-thiamine-quantities
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T050414Z-yeast-thiamine-bypass
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T114928Z-yeast-adt-coupling
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T180812Z-yeast-thi13-precursors
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T010938Z-yeast-hst1-thi71
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T104140Z-yeast-thi6-structures
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T164056Z-yeast-cto1-pools
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T212229Z-yeast-thi13-product-0101
    finding_id: adt-conversion
  disposition_reason: The net equation for coupling starts from thiazole phosphate.
    The survey did not measure the fate of the carboxyl group in the Thi4 product.
    Cleavage in a yeast preparation and the timing of decarboxylation remain unresolved.
- finding_id: cytosolic-tmp-phosphatase
  issue_key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The physiological contribution of cytosolic Cto1 to de novo TMP hydrolysis
    remains unresolved
  description: Cto1 hydrolyzes TMP in vitro. Both GFP imaging and fractionation support
    a cytosolic pool. The BY4741 deletion comparison did not show a significant increase
    in TMP. The contribution of Cto1 to de novo synthesis in living yeast remains
    unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  - mechanistic_edges[id=edge-062]
  - mechanistic_edges[id=edge-084]
  - mechanistic_edges[id=edge-087]
  - mechanistic_edges[id=thiamin-curated-001]
  - mechanistic_edges[id=cto1-tmp-phosphatase-in-vitro]
  - mechanistic_edges[id=cto1-gfp-cytosol]
  - mechanistic_edges[id=pho3-external-tmp]
  - mechanistic_edges[id=pho3-hydrolysis-periplasm]
  - mechanistic_edges[id=pho3-supplies-thiamine-import]
  - mechanistic_edges[id=import-supplies-thi80]
  - mechanistic_edges[id=thi80-gfp-cytosolic]
  - mechanistic_edges[id=thi20-thiamine-hydrolysis]
  - mechanistic_edges[id=edge-065]
  - mechanistic_edges[id=thiamine-cleavage-in-18385]
  - mechanistic_edges[id=cto1-cytosol-fraction]
  - mechanistic_edges[id=thi6-cytosol-fraction]
  - mechanistic_edges[id=thi80-cytosol-fraction]
  - mechanistic_edges[id=edge-024]
  - mechanistic_edges[id=edge-028]
  - references[id=PMID:41330938]
  - references[id=DOI:10.1038/s41467-025-66946-8]
  - references[id=PMID:18388401]
  - references[id=PMID:10706422]
  - references[id=PMID:26071590]
  - mechanistic_edges[id=thiamine-thdp-hydrolysis-58937]
  - mechanistic_edges[id=thiamine-thdp-hydrolysis-15377]
  - mechanistic_edges[id=thiamine-thdp-hydrolysis-37575]
  - mechanistic_edges[id=thiamine-thdp-hydrolysis-43474]
  - mechanistic_edges[id=thiamine-thdp-hydrolysis-15378]
  - mechanistic_edges[id=thiamine-yjr142w-thdp]
  - mechanistic_edges[id=thiamine-pho3-thdp]
  - mechanistic_edges[id=thiamine-yjr142w-fraction]
  - mechanistic_edges[id=thiamine-yjr142w-gfp]
  - mechanistic_edges[id=thiamine-pho3-gfp]
  - mechanistic_edges[id=thiamine-thdp-periplasm]
  - mechanistic_edges[id=thiamine-thdp-cytosol]
  - mechanistic_edges[id=thiamine-thi80-thdp-turnover]
  - mechanistic_edges[id=thiamine-thdp-to-external-tmp]
  - mechanistic_edges[id=thiamine-thdp-to-cytosolic-tmp]
  - reactions[id=RHEA:27999]
  - participants[id=UniProtKB:P47173]
  - participants[id=GO:0005773]
  - references[id=PMID:23834287]
  - references[id=DOI:10.1042/BJ20130516]
  - mechanistic_edges[id=tpc1-thdp-carrier]
  - mechanistic_edges[id=thi80-supplies-tpc1]
  - references[id=PMID:12411483]
  - mechanistic_edges[id=edge-071]
  - mechanistic_edges[id=edge-029]
  - mechanistic_edges[id=edge-033]
  - mechanistic_edges[id=thiamine-regulates-tmp-synthesis-capacity]
  - mechanistic_edges[id=thiamine-regulates-thi80-capacity]
  - references[id=PMID:1849514]
  - references[id=PMID:22449018]
  - references[id=PMID:26284264]
  - mechanistic_edges[id=thi6-coupling-growth]
  - references[id=PMID:35037254]
  - references[id=DOI:10.1111/nph.17974]
  - mechanistic_edges[id=edge-006]
  - mechanistic_edges[id=edge-011]
  - references[id=DOI:10.1074/jbc.M115.657916]
  - mechanistic_edges[id=pho3-external-in-37575]
  evidence_ids:
  - native
  - thi6-substrates
  - thi80-extract
  - thi80-pools
  - thi80-fusion
  - thi80-substrate
  - thi80-bound
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - thi4-bound-adt
  - adt-assay-cleavage
  - adt-assay-preparations
  - thi4-crystal-product
  - thi4-2gjc-assembly
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi5-comparator-4h65
  - thi5-comparator-4h67
  - thi5-comparator-4h6d
  - predecessor
  - source-bindings
  - pho3-gene
  - thi80-gene
  - pho3-competition
  - thi6-growth-history
  - thi3-tdp-comparison
  - tmp-separation
  - tmp-hydrolysis
  - tmp-first-product
  - tmp-roles
  - tpk-balanced
  - thi13-thi80-locations
  - pho3-kinetics
  - phosphate-selectivity
  - wall-loss-control
  - thiamine-in-medium
  - pho3-gfp-location
  - carrier-assay-control
  - import-sidedness
  - thi20-salvage-thiamine-in
  - thi20-salvage-extracts
  - thi20-salvage-coupled-yields
  - thi20-salvage-free-hmp
  - thi5-family-strain-survey
  - thi5-family-thi5growth
  - thi5-family-limit
  - thi-pool-method
  - thi-pool-limits
  - thi-pool-cto1id
  - thi-pool-cto1pool
  - thi-pool-cto1raw
  - thi-pool-thi6pool
  - thi-pool-thi6raw
  - thi-pool-thi80pool
  - thi-pool-thi80raw
  - thi-pool-pair1
  - thi-pool-pair2
  - thi-pool-groups
  - thi-pool-raw-groups
  - thi-pool-signals
  - tracer-aerobic
  - tracer-workup
  - tracer-check-derivative
  - tracer-check-phosphates
  - thdp-id
  - thdp-activity
  - thdp-stress
  - thdp-construct
  - thdp-rates
  - thdp-kcat
  - thdp-damage
  - thdp-assay
  - thdp-cto
  - thdp-pho
  - thdp-tag
  - thdp-yc
  - thdp-pv
  - thdp-yf
  - thdp-cf
  - thdp-link
  - thdp-58937
  - thdp-15377
  - thdp-37575
  - thdp-43474
  - thdp-15378
  - thdp-challenge
  - thdp-replicates
  - thdp-group
  - snz-study-pho-report
  - snz-study-pho-panel
  - thiamine-tpc1-exchange
  - thiamine-tpc1-transport
  - thiamine-tpc1-counter
  - thiamine-tpc1-model
  - thiamine-tpc1-pool
  - thiamine-tpc1-rich
  - thiamine-tpc1-figure1
  - thiamine-tpc1-figure3
  - thiamine-stress-contents
  - thiamine-stress-design
  - thiamine-stress-syn
  - thiamine-stress-kin
  - thiamine-stress-activity
  - thiamine-stress-aging
  - thiamine-stress-late
  - thiamine-stress-dose
  - thiamine-stress-perox
  - thiamine-recheck-diphosphate
  - thiamine-recheck-measurement
  - thiamine-bypass-grid
  - thiamine-bypass-strains
  - thiamine-bypass-design
  - thiamine-bypass-vit
  - thiamine-bypass-repeat
  - thiamine-bypass-rescue
  - thi13-precursor-growth
  - thi13-precursor-control
  - hst-thi71-loss
  - hst-thi71-substrate
  - hst-thi71-nam71
  - cto1-assay-screen
  - cto1-assay-profile
  - cto1-assay-turnover
  - cto1-assay-kinetics
  - cto1-assay-phosphate
  - cto1-assay-image
  - cto1-assay-extracts
  - cto1-assay-bars
  - vitamer-pools-sampling
  - vitamer-pools-limits
  - vitamer-pools-counts
  - vitamer-pools-partition
  - vitamer-pools-inside
  - vitamer-pools-sensitivity
  - vitamer-pools-whole
  - vitamer-pools-test
  - vitamer-pools-first
  - vitamer-pools-second
  - vitamer-pools-third
  - vitamer-pools-fourth
  - vitamer-pools-sum
  - vitamer-pools-outside
  - vitamer-pools-damage
  normalization_reason: The fusion assay discriminates between thiamine and TMP. The
    Thi80 structure shows thiamine at the dimer interface. Both observations support
    the need for dephosphorylation along this route. Neither the NTR7 concentrations
    nor the Cto1 deletion data identify the native flux through the intervening step.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-thiamin-primary-followup
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-thiamine-cto1-localization
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-thiamine-biosynthesis-knowledge-level
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T052925Z-thiamin-thi6-thi80
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-thiamine-feedback-and-salvage
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T064742Z-yeast-thiamine-uptake-and-thiazole-salvage
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-thi20-hydrolysis-and-pyrimidine-salvage
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T113133Z-yeast-thi5-family
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T143431Z-yeast-thiamine-pools
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T180923Z-yeast-thiamine-ring-tracers
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T200105Z-yeast-thi4-cleavage
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T004723Z-yeast-thiazole-carbon
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T054945Z-yeast-thi4-adt-tautomer
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T110102Z-yeast-thiamine-phosphates
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T140200Z-yeast-thiamine-alleles
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T221217Z-yeast-snz3-plp
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T060103Z-yeast-thi5-iron
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T125907Z-yeast-thiamine-tpc1
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T182040Z-yeast-thiamine-stress
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T214106Z-yeast-thiamine-quantities
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T050414Z-yeast-thiamine-bypass
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T114928Z-yeast-adt-coupling
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T180812Z-yeast-thi13-precursors
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T010938Z-yeast-hst1-thi71
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T104140Z-yeast-thi6-structures
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T164056Z-yeast-cto1-pools
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T212229Z-yeast-thi13-product-0101
    finding_id: cytosolic-tmp-phosphatase
  disposition_reason: The 48-strain survey resolved monophosphate in 29 strains. The
    other 19 still contained diphosphate. The BY4741 deletion study found no significant
    monophosphate increase. Neither study measured flux through Cto1. A cytosolic
    cycle could consume ATP without changing any of the three vitamin pools.
actions:
- action_id: resolve-thi13-net-chemistry
  description: Seek direct measurements on sequence-identified Thi13 for substrates,
    products and redox stoichiometry. Retain the established aerobic genetic phenotype
    and the separately measured Thi5 structures.
  finding_ids:
  - thi13-net-chemistry
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
- action_id: resolve-adt-conversion
  description: Seek direct measurements of ADT cleavage and thiazole-phosphate formation
    with a defined yeast preparation. Establish which yeast proteins and products
    participate and where decarboxylation occurs.
  finding_ids:
  - adt-conversion
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
- action_id: resolve-cytosolic-tmp-phosphatase
  description: Find direct organism-specific evidence linking Cto1 or another phosphatase
    to de novo TMP turnover in living yeast. Preserve the independently measured cytosolic
    distribution, the recombinant metal assay results and the separate Pho3 salvage
    reaction.
  finding_ids:
  - cytosolic-tmp-phosphatase
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
limitations:
- The LoQAtE evidence is a protein-level localization call on the GFP fusion. Raw
  image fields for this exact strain were not inspected.
- The Cto1 construct donor allele, resting cellular metal occupancy and fractional
  contribution to in vivo pathway flux are unmeasured.
- The Cto1 deletion pool data concern one growth condition. Growth and transcript
  measurements on RWY11 establish the in vivo contribution and regulation of its single
  intact paralog. They leave the molecular turnover of purified Thi13 unmeasured.
- Neither the heterologous cleavage reaction nor the crystal ligand identifies an
  endogenous yeast ADT hydrolase or directly measures CO2 release. The second HPLC
  experiment measures thiochrome phosphate following coupling and oxidation.
- The THI80 cloning paper was available as page-labeled text from an author copy.
  Image-only details and ambiguous OCR were excluded. The structure paper is represented
  by the indexed abstract and the separate coordinate deposit. The 1991 extract and
  pool measurements were read in the original page scans. The assay interval in the
  text differs from the common normalization in Table 1. The comparison uses the reported
  ratio.
- The THI6 study separates the two activities in yeast. Its growth test supplied pyrimidine
  and thiazole. The yeast metal substitution panel addresses thiazole kinase only.
  The coupled reactions do not measure HMP-PP directly or demonstrate channeling.
- RNA signals, promoter fusions, chromatin association and extract activity use different
  yeast backgrounds. The low thiamine concentration and the molar TDP ratios in the
  2005 paper have internal discrepancies. The Thi3 sensing model remains a prediction.
  The Pho3 inhibition result and one independent report on Thi20 are available here
  as indexed abstracts. The paired kinase measurements come from the full Kawasaki
  study. Only the indexed opening was inspected for the 1960 Camiener and Brown study.
  The 1967 baker’s yeast preparation lacks a strain designation and cannot localize
  TMP turnover.
- The thiazole metal substitutions measure activity in vitro. The balanced ionic equations
  do not locate catalysis, identify a coupling ion or show physical transfer between
  proteins. The two mixed Thi20 and Thi21 sequences remain predictions.
- The transporter comparison used GAL1-driven expression in NKC6. The Nrt1 and Thi72
  rows did not measure membrane binding. The specific uptake rates do not give physiological
  shares or affinities. The separate studies of THI7 coding changes and thiamine retention
  were read as abstracts.
- THI7 promoter-driven GFP, genomic EYFP and the natural-promoter atlas are distinct.
  Two art2 backgrounds are listed. The plotted groups are not assigned to a specific
  deletion strain without an explicit label. The workbooks use 0 h baselines. The
  Nrt1 and Thi72 group sizes vary and do not match the figure caption. Internal signal
  includes multiple compartments.
- The atlas has a recurrent localization pattern in 2,371 of 2,429 rows below threshold
  in the control. Those rows alone do not justify assigning cytosolic catalysis. The
  vacuolar PHO3 reporter does not establish intact active enzyme in that compartment.
- Individual mutant RT-PCR results for YOR192C were not shown. The PDC2 reporter comparison
  has a possible PDC1 bypass. None of the new expression edges asserts direct DNA
  contact.
- For Onozuka et al. the review used the indexed publisher tables and selected text,
  including figure captions and numerical comparisons in the Results, plus the independent
  MED abstract record. The graphs and supplement were unavailable. The two-hour values
  measure coupled conversion to TMP. They do not establish separate initial velocities
  or affinities.
- The structural paper places the kinase first and thiaminase second. An introductory
  sentence reverses the hydrolysis assignment and names a formylamino compound. The
  fragment measurements and the chromatographic substrate identity in the cited study
  determine the scope here.
- Thiamine disappearance in BY4741-derived extracts and HET release by the recombinant
  fraction measure different endpoints. Residual activity and a smaller signal in
  the Thi21 preparation limit exclusive assignment. The S288C cross-reference identifies
  the protein. The YPH500 comparison tests growth.
- The HMP transfers describe the reconstituted route. They leave channeling, endogenous
  substrate availability and flux unmeasured. The presence of supplied HET prevents
  attribution of the thiazole entering TMP to Thi20. Water, ammonium and proton assignments
  use formal stoichiometry.
- The authors normalized the slot blot for each strain to its own unsupplemented control.
  The percentages cannot rank basal abundance across strains or distinguish a direct
  HMP response from feedback through a downstream metabolite.
- The Thi11-GFP observation is limited to three atlas assignments. The control is
  below threshold. A fresh count of the workbook confirms that 2,371 of 2,429 reporters
  below threshold in the control share the same five other calls. This pattern offers
  weak evidence for an endogenous location and cannot establish a shift under stress
  or a site of catalysis.
- The RWY16 growth assay tested plasmid-borne THI5 variants. The crystallographic
  construct carries substitutions and a tag. A loss of growth alone cannot distinguish
  an effect on catalysis from an effect on protein stability.
- For the candidate phosphatases in the strain survey, the review used the indexed
  abstract and publisher text from the Introduction and strain section. The indexed
  record supplies the checksum. The introductory attribution alone cannot establish
  an enzyme-specific flux.
- This is a self-review. CBORG services were unavailable. Public primary records and
  locally verified originals support the assessment.
- These are protein recoveries in fractions of W303 strain SSY122. The SGD and UniProtKB
  links identify reference proteins in S288C. The BY4741 deletion and earlier tagged
  protein assays have different strain or construct contexts.
- The workbook distinguishes the standard deviation from the standard error. The reported
  100% recoveries do not exclude other pools. Small vesicles and soluble material
  released during disruption can contribute to the final supernatant.
- The shared Pho3 and Thi7 groups cannot support individual protein distributions.
  A search for Thi4 accession P32318 in the pool sheet and the steady-state protein
  group IDs yielded no estimate. This leaves the location of Thi4 undecided by these
  tables.
- The fractionation study provides no direct measurement of reaction location, substrate
  channeling or the contributions of imported and newly synthesized thiamine.
- The two sets of IFO 1234 spectra concern different experimental series. The aerobic
  pyridoxine and glycine comparisons in Tanaka et al. reuse earlier observations.
  A missing shift under anaerobic conditions provides no quantitative upper bound
  on synthesis.
- The growth comparison of S288C, BY4705 and the quadruple mutant tests whether the
  strains can grow without the supplement. These genotypes cannot be assigned to the
  IFO 1234 spectra.
- The Ishida study assumes entry of urocanic acid into the cells. It shows a spectrum
  for labeled histidine with urocanic acid. The paper does not show a parallel histidine-only
  spectrum. A mandatory intermediate cannot be established by the competition experiments.
- Five studies were available at abstract scope. They inform atom assignments and
  the historical urocanic acid proposal. Their full experimental conditions and data
  could not be checked. The two J-STAGE papers were read in full.
- ChEBI identifies the parent compounds for the labeled materials. The isotope positions
  and the distinction between L-histidine and a DL mixture are recorded on the evidence.
  The charge states do not come from the feeding experiments.
- The wild-type comparison in Figure 3C of PMID 22031445 begins with ADP-ribose. The
  resolved NAD cleavage traces in PMID 17309261 use C204A. These measurements leave
  open whether the intermediate dissociates during a native turnover.
- ADP-ribulose is a distinct intermediate. Evidence includes coelution and NMR of
  a reduction product. Peak A in PMID 17309261 is an unstable product of further conversion.
  That label denoted isolated ADT in PMID 16734458.
- The 2016 manuscript XML supplies text and captions. The 4Y4L coordinates and original
  supplementary traces were examined separately. The iron-bound imine structure is
  from M. igneus. Sulfide rescue of C205S cannot establish external sulfide use by
  wild-type yeast Thi4.
- Water and hydron assignments follow the selected ionization states and net reaction.
  Neither their individual transfers nor the full order of sulfur addition and cyclization
  was measured.
- For C. glabrata Thi6, the Figure 4 caption differs from the image on trace colors
  in panel C and wavelength in panel B. The qualitative negative result for ADT agrees
  with the main text. The figure cannot exclude low activity or a different result
  in S. cerevisiae.
- The 1968 incorporation percentages use the labeled substrate as the denominator.
  The 1979 relative specific activities use isolated thiamine as the denominator.
  The different experiments do not support a pooled estimate across strains.
- The carbon and nitrogen experiments locate positions separately. They do not establish
  that a particular glycine C–N bond survived every step. Label recovered from glycine
  C-1 in a whole fragment cannot be assigned to an individual carbon.
- The structural comparison uses distances from two modeled AHZ ligands in one deposition.
  Neither instance traces an isotope. The carboxylate position alone does not identify
  the enzyme or the time of carbon dioxide release.
- The 1987 multi-organism comparison is available here as an abstract. Only its explicit
  S. cerevisiae observation is used. The anaerobic evidence comes from the distinct
  IFO 1234 experiment.
- Historical observations from 2GJC retain their original provenance. The current
  structural interpretation uses 3FPZ. Both entries derive from the same diffraction
  data. The replacement identifies the yeast species but omits the strain. It uses
  a serine parent code for DHA while the sequence alignment identifies Cys205.
- The ring-to-carboxyl measurements from the earlier model concern 2GJC only. In the
  revised coordinates they are 1.520 and 1.524 Å. Coordinate precision does not represent
  experimental uncertainty. Distances in the product complex cannot establish the
  trajectory of sulfur donation or proton transfer.
- The tautomer study identifies a bound precursor through its conversion, spectra
  and controls. Its stereochemical assignment is modeled. The formula check in ChEBI
  255 returned ADT and its conjugate acid, so the record describes the tautomer within
  the assembly stage without assigning it either product identifier.
- The AMP release assays used an added hydrolase with two different substrates. The
  nonenzymatic reaction of free compound 13 releases ADP and yields a vinyl side chain.
  The numbering and peak letters are local to each experiment.
- The Praekelt disruption and promoter comparisons are limited to the indexed abstract.
  Growth on supplied hydroxyethylthiazole does not establish its release during de
  novo synthesis. The reporter and native RNA measurements concern separate preparations.
- The Han reconstruction combines carbon loss and cleavage. The indexed abstract of
  its reference 59 concerns a plant enzyme. The two yeast sources concern the downstream
  phosphates and salvage reactions. None identifies the proposed native ADT hydrolase.
- The Goyer article was available as selected rendered text with interleaved columns.
  The Yjr142w measurements come from its own column and kinetic block. The largest
  fold preference in the paper spans multiple proteins and should not be assigned
  to the yeast enzyme.
- The organic product of hydrolysis of native ThDP follows the balanced Rhea equation.
  Chromatography of the damaged analogues and the uptake of label in the thiamine
  moiety do not establish that intermediate in cells.
- The challenged cells carried an overexpression plasmid. The resistance phenotype
  and the thiochrome measurements cannot determine turnover of normal ThDP under basal
  conditions.
- The GFP fusion places fluorescent material from Pho3 in the vacuole. The grouped
  proteomics result cannot assign a fraction to Pho3 alone. The separate evidence
  for periplasmic activity concerns hydrolysis of external substrates.
- The two proposed compartments for ThDP hydrolysis represent different enzyme pools.
  Neither transfer from Thi80 to Yjr142w nor subsequent delivery of TMP to Cto1 or
  Pho3 was traced.
- The Gal4 fusions test transcriptional activation in a reporter system. Promoter
  DNA recovered with V5-tagged Thi2 and Pdc2 cannot establish simultaneous occupancy
  by all three proteins.
- Pdc2 has intrinsic activation activity. The two-hybrid signal is an indirect measure
  of interaction. Different growth times complicate comparison of the 407–581 fusion
  with full length. The 407–736 one-hybrid construct failed to grow, so no activity
  can be assigned to it.
- The pull-downs changed thiamine diphosphate and magnesium together. Conformational
  release of an inhibitory region and the extent of ligand occupancy in vivo remain
  hypotheses.
- The 59A comparison replaced an entire allele with several sequence differences.
  The segregants also vary at THI7. Neither comparison attributes the response to
  an individual residue.
- The S288C reference comparison checks assay specificity. It cannot identify the
  products measured in 59A. The offset used for the plotted RNA scale also prevents
  an inference of absolute transcript absence. The separate Hst1 assay could not be
  checked against its supplementary primer table.
- The cell phenotypes concern YJF153, a YPS163 derivative with a functional THI3 allele.
  S288C supplies locus identities. Its thiamine response differs from that of YJF153.
- Growth was medium dependent. A weak double dropout phenotype and a liquid growth
  curve cannot establish absolute paralog requirements across yeast strains. The transcript
  measurement combines SNZ2 and SNZ3.
- The purified protein was assigned to Snz3 after tag removal. A complete match to
  the S288C sequence is unverified. SNZ2 supported growth in a separate yeast strain
  without a corresponding purified Snz2 assay in this study.
- The optical assay followed PLP with supplied ammonium and a D/L triose mixture.
  Rhea supplies stereochemistry and balancing species. The glutamine reaction in the
  two UniProt entries is a similarity assignment.
- HMP rescue does not trace PLP from a particular Snz enzyme to a particular Thi5
  family member. A free PLP molecule and the covalent lysine adduct are chemically
  distinct.
- The comparison of the S. cerevisiae PHO3 and PHO5 products used a growth endpoint
  for thiamine diphosphate. It cannot resolve the intermediate or establish the route
  from newly synthesized intracellular TMP.
- The assay released iron with acid and included ascorbate. Its signal cannot establish
  the original oxidation state or a fixed number of iron ions per molecule of Thi5.
- C195A and C197A appear only in the growth comparison. The ferrozine signals for
  all four measured mutants fall below the lowest positive standard. Their exact iron
  contents cannot be read from that interval.
- All four cysteine sulfur atoms are modeled together in some chains. None of the
  three deposited structures places iron among them. Absence of a modeled atom cannot
  exclude iron in a different preparation.
- Thi5 carries Met37 and Thi13 carries Ile37. Their shared CCCFC sequence cannot substitute
  for a direct assay of Thi13. Neither iron recovery nor growth rescue measures the
  products of its reaction.
- The article describes a sequenced coding insert and verifies the protein N terminus.
  The S288C accession identifies the locus. The reconstituted preparation and YPH499
  cells cannot be assumed to match the entire reference sequence.
- Release of ThDP from lipid vesicles does not establish orientation in yeast or specify
  how many protons move with the cofactor. The inhibition constants refer to the dATP
  assay.
- The postmitochondrial supernatant is a fraction. Its ThDP content does not quantify
  transport from Thi80. The cofactor deficit depended on carbon source and the supernatant
  response also depended on medium composition.
- The authors cite an unpublished yeast observation for matrix ThDP hydrolysis. Exchange
  assays with TMP do not establish a physiological counter-substrate or delivery of
  TMP to Cto1.
- The two capacities assigned to Thi6 retained different fractions of activity in
  NTR7. The assays cannot determine how much Thi6 protein was present or whether free
  thiamine, a phosphate ester or another signal mediated the response.
- Kowalska and colleagues reported the supplementation ratios without plotting the
  underlying values. Their comparison of the thi4Δ and thi6Δ controls conflicts with
  their stress results. The dissertation distinguishes the two deletions. I left the
  disputed control statement out of the graph.
- In the 2012 study, RNA and enzyme assays used different treatment durations. The
  2015 study used different culture densities for RNA and cellular contents. I used
  only the S. cerevisiae panels and treated the plotted values as approximations.
  An undetectable signal gives no exact concentration.
- The phosphorylation assay began with free thiamine. It does not measure dephosphorylation,
  the source of the free substrate or the contributions of uptake and turnover to
  the cellular diphosphate pool.
- The Rhea equations specify molecular balances. They do not establish cellular flux,
  an enzyme assignment or the fate of the cofactor in a particular compartment.
- The negative ADT comparison is specific to the Candida glabrata preparation. The
  Saccharomyces assay supplied thiazole and measured a coupled product. Neither assay
  directly tracked the fate of native ADT in Saccharomyces.
- Strobbe et al. used a pooled extract divided into coded aliquots. The ten scores
  per spike describe those samples. The paper and its supplement are one study. Table
  S2 assigns each sample to a growth class and groups the three vitamins together.
- The Figure 4 caption mentions potential rescue by phosphorylated intermediates.
  The plotted labels, Results and Methods S6 identify free HMP and HET as the precursor
  spikes. The separate comparison in Figure S8a cannot establish HMP diphosphate uptake.
- The thi6 assay in Figure 4d places the diphosphate in a significance group shared
  with each of the other vitamins. The nonblinded repeat in Figure S4D distinguishes
  all three. The response is an estimate based on growth. Neither experiment measures
  intracellular vitamin concentrations.
- The NKC4 series and ATR7 used an omission plate with both free precursors. The BY4741
  assay tested the spikes separately. An activity below detection in an extract does
  not prove zero activity in living cells.
- The drawn carboxylated phosphate has a protonated ring nitrogen and a different
  phosphate protonation state from the graph trianion. The structural match concerns
  connectivity. Neither chromatogram determines charge.
- The small fluorescence signal in the control without HMP diphosphate prevents treating
  the control as a measured zero. The product comparison cannot locate the release
  of CO₂.
- The alternative details describe a single paired hypothesis. The revised proton
  counts are formal consequences of the selected ionic states. The net identity does
  not establish an enzyme, a reaction rate or a compartment.
- The free carboxylated phosphate differs from intact ADT, its bound tautomer and
  the vinyl compound formed on degradation. The Candida glabrata test with ADT cannot
  determine how Saccharomyces Thi6 handles the free phosphate.
- Table 5 reports duplicate assays without dispersion estimates. The smaller HET contrasts
  in the other strains remain context for the HMP comparisons. There is no statistical
  test of the joint effect of the two precursors.
- Table 1 of the array study marks the THI5 and THI12 signals as saturated. Its experimental
  procedures and Results also differ on the lower thiamine concentration. The exact
  exposure and the sizes of these two responses remain uncertain.
- The array paper names a product family and probe count. I could not link this experiment
  to a specific design identifier. The sequence comparison uses four S288C references
  and a separate platform. It cannot measure hybridization in X2180-1A.
- The shared catalog retrieval attempts for the platform and the Hst1 supplement failed.
  I verified GPL7259 from NCBI and checked the retained publisher workbook. I could
  not inspect Hst1 Table S2 in this pass. CBORG was unavailable.
- The array probes match four transcripts. The primers listed in Table S2 were unavailable.
  The array comparison cannot identify the PCR products.
- I checked exact matches among eight S288C reference transcripts. This does not address
  every genomic feature, strain difference or partial interaction with a probe.
- The published array analysis mentions ML1 as the reference. I report both wild-type
  comparisons as descriptive checks. I did not refit the statistical model. Figure
  2 and the arrays reuse the same RNA.
- The substrate comparison in the Nrt1 uptake study is limited to its abstract. Adding
  nicotinamide does not establish that nicotinamide released by Thi4 regulates the
  same genes in vivo.
- The crystal experiment supplied a carboxylated phosphate and a fluorinated pyrimidine
  analog. I found no direct evidence there for carbon loss by Saccharomyces Thi6.
- The article calls the kinase product carboxylated in the discussion of channeling.
  Its assay and Results describe free thiazole and thiazole phosphate. I used the
  stated inputs for that comparison.
- The deposits differ at residue 356. The 3NM1 polymer has leucine there and the other
  two have lysine. I retained each sequence separately. The aligned residues discussed
  here are unchanged.
- The distances are calculated from the deposited coordinates. I used the validation
  reports to check ligand fit and did not independently refine the structures. The
  metal entries do not rule out a second ion during catalysis.
- The proposed base in Saccharomyces has an annotation by similarity. The Glu370 to
  Lys change affects the kinase activity but does not directly test the role of Cys465.
- Figure 2 supplies no quantitative upper bound on Cto1 hydrolysis of TPP or damaged
  forms of TMP.
- The estimates for all three compounds are approximate readings from plotted means.
  The figure gives SEM for three independent cultures. I inferred no statistical difference
  for free thiamine or TPP.
- The HPLC analysis used whole-cell extracts. It cannot assign turnover to a cytosolic
  enzyme, establish compensation or resolve the origin of individual thiamine molecules.
- The kinase comparison began with supplied HMP or HMP phosphate. The retained Thi13
  product remains an inference. Growth of the strain lacking Thi20 cannot exclude
  enough residual HMP phosphorylation to sustain growth.
- The ATP totals describe balanced reactions from specified substrates to thiamine
  monophosphate. They exclude the cost of making those substrates and downstream activation
  of thiamine. The experiments did not measure ATP flux or obligatory transfer between
  proteins.
- I used the reported detections in section 3.3. I could verify the large monophosphate
  segment in CBS 3012 but could not resolve the 0.3% share in IMS0748 as a separate
  band in Figure 2. The paper offers the underlying data on request. I did not obtain
  replicate values.
- The conditional balance assumes a shared intracellular pool for each of the three
  forms. A change in compartment, transport, binding or turnover can change the observed
  pools. The data cannot establish the proposed cycle or its rate.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20270101T212229Z-yeast-thi13-product-0101
  relationship: The preceding review followed the pyrimidine through the kinases to
    thiamine monophosphate. This review compares that input with subsequent changes
    in the three forms of thiamine.
notes:
- The earlier survey citation retains the digest of the indexed record. The new entries
  refer to the full publisher PDF. Both refer to the same 48 strains.
- The ontology table and Rhea update list gained an entry for RHEA:21137. That reaction
  is outside this record. All previous identifiers and source mappings still match.
```
