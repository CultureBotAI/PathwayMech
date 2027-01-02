# Scientific successor review of thiamine biosynthesis

- Review: 20261217T052925Z-thiamin-thi6-thi80
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-17T05:28:43.568584Z
- Finished UTC: 2026-12-17T05:29:25.437062Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Purified yeast Thi6 accepts thiazole phosphate and HMP-PP. Separate reconstitutions support HMP-PP supply by either Thi20 or Thi21. The thi80-1 extract retains partial activity and supplemented cells accumulate free thiamine with less TPP than their parent.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d1ba5eee83ab1aa8c44e059315c71fd9e7a0a62b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-17 | data/pathways/thiamine-biosynthesis.yaml | maintained | thiamine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/thiamin-thi6-thi80-1216/kgx | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-17 | 8422 passed, 3 skipped, 22 warnings in 8855.37s (2:27:35) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-17 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-17.

Purified yeast Thi6 accepts thiazole phosphate and HMP-PP. Separate reconstitutions support HMP-PP supply by either Thi20 or Thi21. The thi80-1 extract retains partial activity and supplemented cells accumulate free thiamine with less TPP than their parent.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-17.

The two routes from HMP-P to Thi6 have separate experimental support. Both yield TMP in coupled assays. The original THI6 paper resolves the historical locus name and distinguishes kinase activity from coupling. Primary yeast fractionation, gene complementation, extract and pool data support specific steps while preserving the strain and preparation boundaries. Yeast Thi6 assembly estimates conflict. For Thi80, both deposited chains match the reference sequence and bind thiamine at their interface. The recombinant activity assay distinguishes free thiamine from TMP.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-17.

The Thi80 preparation accepted thiamine and failed to use TMP. The exact chemistry of Thi13, the yeast conversion of ADT to thiazole phosphate and the physiological contribution of Cto1 to TMP hydrolysis still need direct evidence.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-17.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### thi13-net-chemistry: THI13 supports the aerobic HMP branch while its complete enzyme chemistry remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-thi13-net-chemistry.

The triple mutant retaining THI13 grew comparably to BY4705 without thiamin under the conditions of Figure 7. HMP rescued the quadruple mutant. The engineered Thi5 structural comparators retain Met37 or SeMet37 where Thi13 has Ile37. Purified Thi13 products, bound metal, oxygen and electron balance, and coefficients remain unresolved.

### adt-conversion: The yeast enzyme and physiological steps connecting ADT to thiazole phosphate remain unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-adt-conversion.

A snake-venom pyrophosphatase cleaved ADT isolated from recombinant yeast Thi4 to AMP and a carboxylated thiazole phosphate. The coupled assay detected thiochrome phosphate after oxidation. These measurements establish the chemical cleavage in vitro. The yeast enzyme, the physiological sequence leading to the decarboxylated product and any cellular CO2-release step remain unresolved.

### cytosolic-tmp-phosphatase: The physiological contribution of cytosolic Cto1 to de novo TMP hydrolysis remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase.

Tagged Cto1 localizes to the cytosol in six atlas conditions. Recombinant yeast Cto1 hydrolyzes TMP in separate Mg²⁺ and Mn²⁺ assays. BY4741 cells lacking Cto1 showed no significant TMP accumulation in the tested condition. The direct native contribution of Cto1 or another phosphatase to de novo flux still requires evidence.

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
| native | data/pathways/thiamine-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 100 top-level edges and 47 references. The ten modeled activities retain their original direction and scope. Seven predictions concern Thi13. The additional evidence distinguishes Thi6 coupling, thiazole salvage and Thi80 activity. |
| predecessor | reviews/structured/20261215T214147Z-thiamine-biosynthesis-knowledge-level/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The Thi80 preparation accepted thiamine and failed to use TMP. The exact chemistry of Thi13, the yeast conversion of ADT to thiazole phosphate and the physiological contribution of Cto1 to TMP hydrolysis still need direct evidence. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-17; .temp/causal-graphs-2026-12-10/thiamin-thi6-thi80-1216/final-projection-reading.json and .temp/causal-graphs-2026-12-10/thiamin-thi6-thi80-1216/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/thiamin-thi6-thi80-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The two routes from HMP-P to Thi6 have separate experimental support. Both yield TMP in coupled assays. The original THI6 paper resolves the historical locus name and distinguishes kinase activity from coupling. |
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

## Limits And Additional Notes

- The LoQAtE evidence is a protein-level localization call on the GFP fusion. Raw image fields for this exact strain were not inspected.
- The Cto1 construct donor allele, resting cellular metal occupancy and fractional contribution to in vivo pathway flux are unmeasured.
- The Cto1 deletion pool data concern one growth condition. Growth and transcript measurements on RWY11 establish the in vivo contribution and regulation of its single intact paralog. They leave the molecular turnover of purified Thi13 unmeasured.
- Neither the heterologous cleavage reaction nor the crystal ligand identifies an endogenous yeast ADT hydrolase or directly measures CO2 release. The second HPLC experiment measures thiochrome phosphate following coupling and oxidation.
- The THI80 cloning paper was available as page-labeled text from an author copy. Image-only details and ambiguous OCR were excluded. The structure paper is represented by the indexed abstract and the separate coordinate deposit. The 1991 extract and pool measurements were read in the original page scans. The assay interval in the text differs from the common normalization in Table 1. The comparison uses the reported ratio.
- The THI6 study separates the two activities in yeast. Its growth test supplied pyrimidine and thiazole. The yeast metal substitution panel addresses thiazole kinase only. The coupled reactions do not measure HMP-PP directly or demonstrate channeling.
- IFO 10482, IFO 10483, the thi6 strains and the tagged proteins are distinct experimental sources. The model retains S288C as its reference taxon.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T052925Z-thiamin-thi6-thi80
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of thiamine biosynthesis
started_at: '2026-12-17T05:28:43.568584Z'
finished_at: '2026-12-17T05:29:25.437062Z'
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
summary: Purified yeast Thi6 accepts thiazole phosphate and HMP-PP. Separate reconstitutions
  support HMP-PP supply by either Thi20 or Thi21. The thi80-1 extract retains partial
  activity and supplemented cells accumulate free thiamine with less TPP than their
  parent.
source:
  git_revision: d1ba5eee83ab1aa8c44e059315c71fd9e7a0a62b
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 3a96651751b5a91e17efdc683c503bc1ad53333cfe2a80316a18f1793b01ce07
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: f0d47ab5ae043f0b73ed3e546ba6254938dd8c01ca84830c44f3dc8eedcd39df
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 15f7e5acedd2276d9fdccdc1b22b0734592c5284570bf02cb79da6fbab0e5306
    role: context
  - path: data/pathways/thiamine-biosynthesis.yaml
    sha256: 315cb5255a2f5421c067ae5c4e5c1c451e8149586ecf6aabb2eb25d1dfc654b0
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/thiamin-thi6-thi80-application.json
    sha256: bfeb510b503bfedd92f65bae580625a0497c71ae7ec241b98fa1ee4b12631cae
    role: context
  - path: reviews/structured/20261215T214147Z-thiamine-biosynthesis-knowledge-level/review.yaml
    sha256: 9eb883d89e9be2a100ac6fa95b7b43d6d02ba0cd09451b5379f775aca3552b87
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
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/thiamin-thi6-thi80-1216/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/thiamin-thi6-thi80-1216/kgx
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
  summary: 8422 passed, 3 skipped, 22 warnings in 8855.37s (2:27:35)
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
  accessed_at: '2026-12-17T05:28:45.514506Z'
  support: supports
  snapshot_sha256: 315cb5255a2f5421c067ae5c4e5c1c451e8149586ecf6aabb2eb25d1dfc654b0
  summary: The record has 100 top-level edges and 47 references. The ten modeled activities
    retain their original direction and scope. Seven predictions concern Thi13. The
    additional evidence distinguishes Thi6 coupling, thiazole salvage and Thi80 activity.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-thiamine-biosynthesis-knowledge-level/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-17T05:28:45.514506Z'
  support: context_only
  snapshot_sha256: 9eb883d89e9be2a100ac6fa95b7b43d6d02ba0cd09451b5379f775aca3552b87
  summary: The Thi80 preparation accepted thiamine and failed to use TMP. The exact
    chemistry of Thi13, the yeast conversion of ADT to thiazole phosphate and the
    physiological contribution of Cto1 to TMP hydrolysis still need direct evidence.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-17
  locator: .temp/causal-graphs-2026-12-10/thiamin-thi6-thi80-1216/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/thiamin-thi6-thi80-1216/final-output-checks.json
  accessed_at: '2026-12-17T05:28:45.514506Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/thiamin-thi6-thi80-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-17T05:28:45.514506Z'
  support: supports
  snapshot_sha256: bfeb510b503bfedd92f65bae580625a0497c71ae7ec241b98fa1ee4b12631cae
  summary: The two routes from HMP-P to Thi6 have separate experimental support. Both
    yield TMP in coupled assays. The original THI6 paper resolves the historical locus
    name and distinguishes kinase activity from coupling.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Purified yeast Thi6 accepts thiazole phosphate and HMP-PP. Separate reconstitutions
    support HMP-PP supply by either Thi20 or Thi21. The thi80-1 extract retains partial
    activity and supplemented cells accumulate free thiamine with less TPP than their
    parent.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - thi6-history
  - thi6-separation
  - thi6-native
  - thi6-substrates
  - thi6-metal
  - thi6-occupancy
  - thi20-thi21-coupling
  - thi80-extract
  - thi80-pools
  - thi80-fusion
  - thi80-substrate
  - thi80-dimer
  - thi80-bound
  - thi80-sequence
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
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The two routes from HMP-P to Thi6 have separate experimental support. Both
    yield TMP in coupled assays. The original THI6 paper resolves the historical locus
    name and distinguishes kinase activity from coupling. Primary yeast fractionation,
    gene complementation, extract and pool data support specific steps while preserving
    the strain and preparation boundaries. Yeast Thi6 assembly estimates conflict.
    For Thi80, both deposited chains match the reference sequence and bind thiamine
    at their interface. The recombinant activity assay distinguishes free thiamine
    from TMP.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - thi6-history
  - thi6-separation
  - thi6-native
  - thi6-substrates
  - thi6-metal
  - thi6-occupancy
  - thi20-thi21-coupling
  - thi80-extract
  - thi80-pools
  - thi80-fusion
  - thi80-substrate
  - thi80-dimer
  - thi80-bound
  - thi80-sequence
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
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The Thi80 preparation accepted thiamine and failed to use TMP. The exact
    chemistry of Thi13, the yeast conversion of ADT to thiazole phosphate and the
    physiological contribution of Cto1 to TMP hydrolysis still need direct evidence.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - thi6-history
  - thi6-separation
  - thi6-native
  - thi6-substrates
  - thi6-metal
  - thi6-occupancy
  - thi20-thi21-coupling
  - thi80-extract
  - thi80-pools
  - thi80-fusion
  - thi80-substrate
  - thi80-dimer
  - thi80-bound
  - thi80-sequence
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
    coefficients remain unresolved.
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
    decarboxylated product and any cellular CO2-release step remain unresolved.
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
    evidence.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-thiamine-biosynthesis-knowledge-level
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- IFO 10482, IFO 10483, the thi6 strains and the tagged proteins are distinct experimental
  sources. The model retains S288C as its reference taxon.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
