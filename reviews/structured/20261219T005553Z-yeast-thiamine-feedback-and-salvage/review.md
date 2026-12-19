# Scientific successor review of thiamine biosynthesis

- Review: 20261219T005553Z-yeast-thiamine-feedback-and-salvage
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T00:55:49.772744Z
- Finished UTC: 2026-12-19T00:55:53.546063Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Thiamine limitation increased RNA signals for seven yeast genes. Thi2, Thi3 and Pdc2 contributed to THI20 and THI4 induction, with residual THI4 expression after THI2 loss. Hst1 contributed to repression in rich medium. The Thi13 chemistry, ADT conversion and cytosolic TMP turnover findings remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 3a744721606d16b79545505906bbc02028cd5c2a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-17 | data/pathways/thiamine-biosynthesis.yaml | maintained | thiamine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-17 | 8448 passed, 3 skipped, 22 warnings in 7441.92s (2:04:01) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-17 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-17.

Thiamine limitation increased RNA signals for seven yeast genes. Thi2, Thi3 and Pdc2 contributed to THI20 and THI4 induction, with residual THI4 expression after THI2 loss. Hst1 contributed to repression in rich medium. The Thi13 chemistry, ADT conversion and cytosolic TMP turnover findings remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-17.

Distinct gene and protein nodes connect the expression changes to the existing pathway. A strain retaining THI13 alone supports the HMP response. The Thi3 sensing model is marked as a prediction. The graph distinguishes hydrolysis in a yeast fraction from periplasmic Pho3 inhibition and from physiological synthesis in the cytosol. The original kinase assays, expression tables, matched reporter comparisons and strain inventory constrain regulator assignments. The Hst1 chromatin data support association at THI4. The THI13 edge records a transcript response with uncertainty about paralog discrimination. The His-tagged variant comparisons support a regulatory role without resolving absolute TDP occupancy.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-17.

Retain all three open findings. The expression and feedback experiments do not resolve net Thi13 chemistry, identify the native ADT conversion steps or establish cytosolic TMP flux through a specific phosphatase.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-17.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### thi13-net-chemistry: THI13 supports the aerobic HMP branch while its complete enzyme chemistry remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-thi13-net-chemistry.

The triple mutant retaining THI13 grew comparably to BY4705 without thiamin under the conditions of Figure 7. HMP rescued the quadruple mutant. The engineered Thi5 structural comparators retain Met37 or SeMet37 where Thi13 has Ile37. Purified Thi13 products, bound metal, oxygen and electron balance, and coefficients remain unresolved. The new RNA comparisons support regulation of the HMP branch. They cannot determine the products or electron balance of Thi13.

### adt-conversion: The yeast enzyme and physiological steps connecting ADT to thiazole phosphate remain unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-adt-conversion.

A snake-venom pyrophosphatase cleaved ADT isolated from recombinant yeast Thi4 to AMP and a carboxylated thiazole phosphate. The coupled assay detected thiochrome phosphate after oxidation. These measurements establish the chemical cleavage in vitro. The yeast enzyme, the physiological sequence leading to the decarboxylated product and any cellular CO2-release step remain unresolved. Expression and promoter association evidence for THI4 does not identify the catalyst that processes its ADT product in yeast.

### cytosolic-tmp-phosphatase: The physiological contribution of cytosolic Cto1 to de novo TMP hydrolysis remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase.

Tagged Cto1 localizes to the cytosol in six atlas conditions. Recombinant yeast Cto1 hydrolyzes TMP in separate Mg²⁺ and Mn²⁺ assays. BY4741 cells lacking Cto1 showed no significant TMP accumulation in the tested condition. The direct native contribution of Cto1 or another phosphatase to de novo flux still requires evidence. The baker’s yeast fraction released free thiamine from TMP and pyridoxal inhibited that conversion. The assay identifies neither its catalyst nor its compartment. The Pho3 result concerns external salvage, and the Thi3 result concerns feedback.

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
| native | data/pathways/thiamine-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 131 top-level edges and 65 references. Distinct gene and protein nodes connect the expression changes to the existing pathway. A strain retaining THI13 alone supports the HMP response. The Thi3 sensing model is marked as a prediction. The graph distinguishes hydrolysis in a yeast fraction from periplasmic Pho3 inhibition and from physiological synthesis in the cytosol. |
| predecessor | reviews/structured/20261217T052925Z-thiamin-thi6-thi80/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain all three open findings. The expression and feedback experiments do not resolve net Thi13 chemistry, identify the native ADT conversion steps or establish cytosolic TMP flux through a specific phosphatase. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-17; .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-and-s16-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Distinct gene and protein nodes connect the expression changes to the existing pathway. A strain retaining THI13 alone supports the HMP response. The Thi3 sensing model is marked as a prediction. The graph distinguishes hydrolysis in a yeast fraction from periplasmic Pho3 inhibition and from physiological synthesis in the cytosol. |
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

## Limits And Additional Notes

- The LoQAtE evidence is a protein-level localization call on the GFP fusion. Raw image fields for this exact strain were not inspected.
- The Cto1 construct donor allele, resting cellular metal occupancy and fractional contribution to in vivo pathway flux are unmeasured.
- The Cto1 deletion pool data concern one growth condition. Growth and transcript measurements on RWY11 establish the in vivo contribution and regulation of its single intact paralog. They leave the molecular turnover of purified Thi13 unmeasured.
- Neither the heterologous cleavage reaction nor the crystal ligand identifies an endogenous yeast ADT hydrolase or directly measures CO2 release. The second HPLC experiment measures thiochrome phosphate following coupling and oxidation.
- The THI80 cloning paper was available as page-labeled text from an author copy. Image-only details and ambiguous OCR were excluded. The structure paper is represented by the indexed abstract and the separate coordinate deposit. The 1991 extract and pool measurements were read in the original page scans. The assay interval in the text differs from the common normalization in Table 1. The comparison uses the reported ratio.
- The THI6 study separates the two activities in yeast. Its growth test supplied pyrimidine and thiazole. The yeast metal substitution panel addresses thiazole kinase only. The coupled reactions do not measure HMP-PP directly or demonstrate channeling.
- RNA signals, promoter fusions, chromatin association and extract activity use different yeast backgrounds. The low thiamine concentration and the molar TDP ratios in the 2005 paper have internal discrepancies. The Thi3 sensing model remains a prediction. The Pho3 inhibition result and one independent report on Thi20 are available here as indexed abstracts. The paired kinase measurements come from the full Kawasaki study. Only the indexed opening was inspected for the 1960 Camiener and Brown study. The 1967 baker’s yeast preparation lacks a strain designation and cannot localize TMP turnover.
- The yeast fraction supports TMP hydrolysis. Its molecular identity and contribution to the cytosolic pathway remain unresolved.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T005553Z-yeast-thiamine-feedback-and-salvage
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of thiamine biosynthesis
started_at: '2026-12-19T00:55:49.772744Z'
finished_at: '2026-12-19T00:55:53.546063Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record. Independent
    scientific review remains outstanding.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: Thiamine limitation increased RNA signals for seven yeast genes. Thi2, Thi3
  and Pdc2 contributed to THI20 and THI4 induction, with residual THI4 expression
  after THI2 loss. Hst1 contributed to repression in rich medium. The Thi13 chemistry,
  ADT conversion and cytosolic TMP turnover findings remain open.
source:
  git_revision: 3a744721606d16b79545505906bbc02028cd5c2a
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 037cc8027aab360a457d81f08e9d62d1f87c1d72b3bc7081e4332b640e74377f
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 44e9dbeb386ac7417e5e1bf998814f7beae8b4a759d1bf0d0e2ba8cd9adf08bd
    role: context
  - path: data/pathways/thiamine-biosynthesis.yaml
    sha256: 961f38b80da5bf63298d0f59d8eb7aecc94d59e22b71a292563b0789bf6e3aba
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-and-s16-application.json
    sha256: c744459cdd41f039d3f8d89d80066e6fda3091cd62f400bf33eae33f1bb0e82a
    role: context
  - path: reviews/structured/20261217T052925Z-thiamin-thi6-thi80/review.yaml
    sha256: 8a59b351c7084d9bc466bb0e7e73a253e547789e5cd7e924c59fe91ae7b83697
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
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-17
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
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7441.92s (2:04:01)
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/thiamine-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  snapshot_sha256: 961f38b80da5bf63298d0f59d8eb7aecc94d59e22b71a292563b0789bf6e3aba
  summary: The record has 131 top-level edges and 65 references. Distinct gene and
    protein nodes connect the expression changes to the existing pathway. A strain
    retaining THI13 alone supports the HMP response. The Thi3 sensing model is marked
    as a prediction. The graph distinguishes hydrolysis in a yeast fraction from periplasmic
    Pho3 inhibition and from physiological synthesis in the cytosol.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261217T052925Z-thiamin-thi6-thi80/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: context_only
  snapshot_sha256: 8a59b351c7084d9bc466bb0e7e73a253e547789e5cd7e924c59fe91ae7b83697
  summary: Retain all three open findings. The expression and feedback experiments
    do not resolve net Thi13 chemistry, identify the native ADT conversion steps or
    establish cytosolic TMP flux through a specific phosphatase.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-17
  locator: .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-output-checks.json
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-and-s16-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  snapshot_sha256: c744459cdd41f039d3f8d89d80066e6fda3091cd62f400bf33eae33f1bb0e82a
  summary: Distinct gene and protein nodes connect the expression changes to the existing
    pathway. A strain retaining THI13 alone supports the HMP response. The Thi3 sensing
    model is marked as a prediction. The graph distinguishes hydrolysis in a yeast
    fraction from periplasmic Pho3 inhibition and from physiological synthesis in
    the cytosol.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Thiamine limitation increased RNA signals for seven yeast genes. Thi2,
    Thi3 and Pdc2 contributed to THI20 and THI4 induction, with residual THI4 expression
    after THI2 loss. Hst1 contributed to repression in rich medium. The Thi13 chemistry,
    ADT conversion and cytosolic TMP turnover findings remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - thi13-gene
  - thi4-gene
  - thi6-gene
  - thi20-gene
  - thi80-gene
  - thi21-gene
  - pho3-gene
  - hst1-sequence
  - thi3-sequence
  - thi2-sequence
  - pdc2-sequence
  - thi-rna-array
  - thi3-tdp-comparison
  - thi-recruitment
  - thi-yfp-comparison
  - thi-yfp-inventory
  - hst1-repression
  - hst1-rna
  - hst1-association
  - hst1-histones
  - thi13-hmp-response
  - thi6-growth-history
  - thi20-both-steps
  - pho3-competition
  - kinase-pairs
  - kinase-rescue
  - tmp-separation
  - tmp-hydrolysis
  - tmp-first-product
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Distinct gene and protein nodes connect the expression changes to the existing
    pathway. A strain retaining THI13 alone supports the HMP response. The Thi3 sensing
    model is marked as a prediction. The graph distinguishes hydrolysis in a yeast
    fraction from periplasmic Pho3 inhibition and from physiological synthesis in
    the cytosol. The original kinase assays, expression tables, matched reporter comparisons
    and strain inventory constrain regulator assignments. The Hst1 chromatin data
    support association at THI4. The THI13 edge records a transcript response with
    uncertainty about paralog discrimination. The His-tagged variant comparisons support
    a regulatory role without resolving absolute TDP occupancy.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - thi13-gene
  - thi4-gene
  - thi6-gene
  - thi20-gene
  - thi80-gene
  - thi21-gene
  - pho3-gene
  - hst1-sequence
  - thi3-sequence
  - thi2-sequence
  - pdc2-sequence
  - thi-rna-array
  - thi3-tdp-comparison
  - thi-recruitment
  - thi-yfp-comparison
  - thi-yfp-inventory
  - hst1-repression
  - hst1-rna
  - hst1-association
  - hst1-histones
  - thi13-hmp-response
  - thi6-growth-history
  - thi20-both-steps
  - pho3-competition
  - kinase-pairs
  - kinase-rescue
  - tmp-separation
  - tmp-hydrolysis
  - tmp-first-product
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain all three open findings. The expression and feedback experiments
    do not resolve net Thi13 chemistry, identify the native ADT conversion steps or
    establish cytosolic TMP flux through a specific phosphatase.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - thi13-gene
  - thi4-gene
  - thi6-gene
  - thi20-gene
  - thi80-gene
  - thi21-gene
  - pho3-gene
  - hst1-sequence
  - thi3-sequence
  - thi2-sequence
  - pdc2-sequence
  - thi-rna-array
  - thi3-tdp-comparison
  - thi-recruitment
  - thi-yfp-comparison
  - thi-yfp-inventory
  - hst1-repression
  - hst1-rna
  - hst1-association
  - hst1-histones
  - thi13-hmp-response
  - thi6-growth-history
  - thi20-both-steps
  - pho3-competition
  - kinase-pairs
  - kinase-rescue
  - tmp-separation
  - tmp-hydrolysis
  - tmp-first-product
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - projection
findings:
- finding_id: thi13-net-chemistry
  issue_key: thiamin-yeast-20261211-thi13-net-chemistry
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: THI13 supports the aerobic HMP branch while its complete enzyme chemistry
    remains unresolved
  description: The triple mutant retaining THI13 grew comparably to BY4705 without
    thiamin under the conditions of Figure 7. HMP rescued the quadruple mutant. The
    engineered Thi5 structural comparators retain Met37 or SeMet37 where Thi13 has
    Ile37. Purified Thi13 products, bound metal, oxygen and electron balance, and
    coefficients remain unresolved. The new RNA comparisons support regulation of
    the HMP branch. They cannot determine the products or electron balance of Thi13.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  - mechanistic_edges[id=edge-057]
  - mechanistic_edges[id=edge-065]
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
- finding_id: adt-conversion
  issue_key: thiamin-yeast-20261211-adt-conversion
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The yeast enzyme and physiological steps connecting ADT to thiazole phosphate
    remain unresolved
  description: A snake-venom pyrophosphatase cleaved ADT isolated from recombinant
    yeast Thi4 to AMP and a carboxylated thiazole phosphate. The coupled assay detected
    thiochrome phosphate after oxidation. These measurements establish the chemical
    cleavage in vitro. The yeast enzyme, the physiological sequence leading to the
    decarboxylated product and any cellular CO2-release step remain unresolved. Expression
    and promoter association evidence for THI4 does not identify the catalyst that
    processes its ADT product in yeast.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  - mechanistic_edges[id=edge-055]
  - mechanistic_edges[id=edge-067]
  - mechanistic_edges[id=edge-037]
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
- finding_id: cytosolic-tmp-phosphatase
  issue_key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The physiological contribution of cytosolic Cto1 to de novo TMP hydrolysis
    remains unresolved
  description: Tagged Cto1 localizes to the cytosol in six atlas conditions. Recombinant
    yeast Cto1 hydrolyzes TMP in separate Mg²⁺ and Mn²⁺ assays. BY4741 cells lacking
    Cto1 showed no significant TMP accumulation in the tested condition. The direct
    native contribution of Cto1 or another phosphatase to de novo flux still requires
    evidence. The baker’s yeast fraction released free thiamine from TMP and pyridoxal
    inhibited that conversion. The assay identifies neither its catalyst nor its compartment.
    The Pho3 result concerns external salvage, and the Thi3 result concerns feedback.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  - mechanistic_edges[id=edge-087]
  - mechanistic_edges[id=edge-062]
  - mechanistic_edges[id=edge-042]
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261217T052925Z-thiamin-thi6-thi80
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The yeast fraction supports TMP hydrolysis. Its molecular identity and contribution
  to the cytosolic pathway remain unresolved.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
