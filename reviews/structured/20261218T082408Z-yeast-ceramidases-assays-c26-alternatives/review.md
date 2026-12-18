# Scientific successor review of sphingolipid biosynthesis (yeast)

- Review: 20261218T082408Z-yeast-ceramidases-assays-c26-alternatives
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T08:24:02.004669Z
- Finished UTC: 2026-12-18T08:24:08.871121Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast Ydc1 and Ypc1 hydrolyze C6 dihydroceramide in distinct preparations. Microsomal C16 dihydroceramide synthesis depends more strongly on YPC1. The two proposed hydroxy C26 assignments remain predictions.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1e4e3da4b3105638a2a782c6c137deed6d16a7d4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | data/pathways/sphingolipid-biosynthesis-yeast.yaml | maintained | sphingolipid biosynthesis (yeast) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | 8448 passed, 3 skipped, 22 warnings in 8262.50s (2:17:42) |
| git diff --check | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

Yeast Ydc1 and Ypc1 hydrolyze C6 dihydroceramide in distinct preparations. Microsomal C16 dihydroceramide synthesis depends more strongly on YPC1. The two proposed hydroxy C26 assignments remain predictions.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

Isotope placement, affinity eluates and deletion controls distinguish release of a sphingoid base from incorporation of free palmitate. The Rhea equations account for each complementary participant. The imported material links now identify their shared intermediates or overlapping lipid classes. The two GO-CAM assignments and the alternative enzymes in Fig. 8C support a model. Pool measurements and oxidation of a free acid leave direct stereospecific cleavage unresolved. Ydc1 ER localization and predicted topology carry separate evidence.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

The C26 hydrolysis question remains open for both paralogs. The Ysr3 finding stays resolved within the W303 membrane assay. The material links retain their model scope.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### ceramidase-alpha-hydroxy-substrates: Direct turnover of stereodefined 2′-hydroxy phytoceramide remains unmeasured for both paralogs

major / open / confirmed; issue key: sphingolipid-yeast-20261213-ceramidase-alpha-hydroxy-substrates.

Mori et al. propose either Ypc1 or Ydc1 for release of a 2-hydroxy C26 acid from phytoceramide. Both links are predictions. The cellular pools, the free-acid oxidation assay and the C6 and C16 ceramidase experiments do not resolve stereospecific C26 hydrolysis by either protein.

Disposition: The proposed alternatives now have explicit source support. The hydroxyacyl configuration derives from normalization. Neither candidate has a direct product measurement with that stereodefined substrate in the cited experiments.

### ysr3-phytosphingosine-phosphate: The Ysr3 source assignment now has a PHS-phosphate membrane assay with explicit gene and preparation scope

major / resolved / confirmed; issue key: sphingolipid-yeast-20261213-ysr3-phytosphingosine-phosphate.

A gene-specific W303 membrane assay now supports a YSR3-associated increase in PHS-phosphate hydrolysis. The record describes endogenous LCB3 and the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C deletion phenotype remains unestablished.

Disposition: A gene-specific W303 membrane assay now supports a YSR3-associated increase in PHS-phosphate hydrolysis. The record describes endogenous LCB3 and the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C deletion phenotype remains unestablished.

## Recommended Actions And Acceptance Checks

### resolve-ceramidase-alpha-hydroxy-substrates

Seek an isozyme-resolved forward product assay with a stereodefined 2′-hydroxyacyl phytoceramide. The observed C16 activities and C26 cellular pools have separate evidentiary scopes.

- Verify enzyme, substrate hydroxylation/base state, organism, construct and assay direction.
- Bind exact inspected source evidence, regenerate outputs and save a successor scientific assessment.

### resolve-ysr3-phytosphingosine-phosphate

The gene-specific W303 membrane assay, exact labeled substrate, Δlbp2 and LBP1 controls support the qualified assignment. Purified protein would be required for a broader isolated-catalyst claim.

- Verify enzyme, substrate hydroxylation/base state, organism, construct and assay direction.
- Bind exact inspected source evidence, regenerate outputs and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/sphingolipid-biosynthesis-yeast.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 240 top-level edges and 105 references. Two predicted C26 cleavage assignments are distinct from C6 hydrolysis and C16 synthesis. The 28 imported material links are chemically qualified. |
| predecessor | reviews/structured/20261215T214147Z-yeast-ceramidases-source-assignment-scope/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The C26 hydrolysis question remains open for both paralogs. The Ysr3 finding stays resolved within the W303 membrane assay. The material links retain their model scope. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1; .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-acyl-reactions-application.json; Record-specific candidate, primary and structured source bindings and separate evidence limitations. | supports | Isotope placement, affinity eluates and deletion controls distinguish release of a sphingoid base from incorporation of free palmitate. The Rhea equations account for each complementary participant. The imported material links now identify their shared intermediates or overlapping lipid classes. |
| mandala-fig3 | PMID:9419344; Original article, pp. 151–152 Methods and Results; p. 153 Figure 3A and p. 154 Figure 5C. | supports | Figure 3A uses labeled PHS-phosphate in log-phase membranes. YEpLBP2 increased activity above WT while Δlbp2 remained near WT. Figure 5C used sphingosine phosphate. |
| ysr3-identity | UniProtKB:P23501; $.genes[0] and $.comments[1].reaction.name, entry 174. | supports | LBP2 and YSR3 identify the same YKR053C gene product. The reviewed catalytic equation gives DHS-phosphate. |
| voynova-fig2 | PMID:26432633; Published PDF, p. 1205, Fig. 2B legend, YPC1-overexpressing cells and free 24:0;1 and 26:0;1 species; p. 1212 discussion of free-fatty-acid interpretation. | supports | Overexpressing cells accumulate free monohydroxylated C24 and C26 fatty acids. Free fatty acids are pool measurements and the authors discuss alternative fates. |
| voynova-figs2 | DOI:10.1128/EC.00117-15; BioStudies S-EPMC4664882, EC.00117-15_zek999094496so1.pdf, Table S1 p. 3 and Fig. S2A/B p. 8, vector lanes 1–2 and YPC1 lanes 7–8. | supports | In untreated cells the PHS-C26OH TLC band accounted for about 4.5% with vector and 1.4% with YPC1. These are plotted estimates of [14C]serine-labeled lipid fractions. Genotype-dependent mobility supported the band assignment. |
| aerts-table1 | PMID:18500447; Original paper, p. 1934 yeast strain and lipid analysis, p. 1935 Table 1, Phyto-C26-Cer column, pYES2 and pYES2-YDC1 rows. | supports | The membrane lipid concentration decreased from 13.74 ± 2.27 to 8.79 ± 0.65 pmol/µmol Pi with YDC1 overexpression. The column gives acyl length and base class but does not specify fatty-acyl 2-hydroxylation. |
| ypc1-record | UniProtKB:P38298; $.comments[3,5].reaction.name, reviewed entry 172. | supports | The explicit N-palmitoyl phytoceramide has an unsubstituted acyl chain. The generic N-acyl reaction is broader. |
| ydc1-record | UniProtKB:Q02896; $.comments[1,2,3].reaction.name, reviewed entry 181. | supports | The three catalytic fields use sphinganine class chemistry; none identifies the exact hydroxy-phytoceramide turnover. |
| source-model | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1; GO-CAM /facts/54, /facts/131, /facts/164 with their typed subject and object individuals. | supports | The three gene assignments derive from three separate source facts. Both original ceramidase material inputs were normalized more specifically in the preceding curation. |
| reverse-comparator | PMID:24866405; Voynova 2014 main PDF, Figs. 5a–c and accompanying text; Supplementary Fig. S4 discussed in the labeling results. | supports | The Ypc1 reverse reaction and double deletion labeling results do not establish direct forward cleavage by either single enzyme. |
| ypc1-c16-forward | PMID:10702247; Mao et al., pp. 6877–6878 and 6880–6881, Figs. 6A and 7A,C. | supports | Microsomes of YPC1-expressing yeast released labeled palmitic acid from N-palmitoylphytosphingosine. A metal-affinity eluate containing His- and Xpress-tagged yeast Ypc1 showed activity toward this substrate relative to empty-vector eluate. |
| ypc1-c16-reverse | PMID:10702247; Mao et al., pp. 6878 and 6881–6882, Fig. 8A,B. | supports | The increase in labeled C16 phytoceramide was measured after giving yeast microsomes free labeled palmitic acid and phytosphingosine. The product was identified by thin-layer chromatography against a standard. |
| ypc1-er-access | PMID:23445175; University of Fribourg author manuscript, Figs. 3A, 7I and 8A,B on PDF pp. 17, 21 and 22; Methods pp. 3–4 and legends pp. 12–13. | supports | The N-terminal epitope and Kar2 were protected from external protease in intact microsomes. The reporter at 292 was cytosol-accessible, whereas the 233 fusion behaved as lumenal. TNBS in detergent strongly reduced incorporation of labeled palmitate into N-palmitoyl-PHS. That activity assay measured condensation. |
| ypc1-c16-chemistry | RHEA:33756; Rhea release 142 master 33755. Directed IDs 33756 and 33757 and the contains1 roles on the 33755_L/R sides. | supports | The directed pair identifies the palmitoyl phytoceramide, water, phytosphingosine cation and hexadecanoate. The hydrolysis and condensation equations each balance atoms and charge with unit coefficients. |
| ypc1-cortical-er | PMID:24866405; Voynova et al., original manuscript pp. 9–10, Fig. 6b and adjacent localization results. | supports | Fluorescence microscopy compared surface and midsection views of stationary-phase diploid FY1679 cells expressing C-terminally tagged Ypc1. The paper reports a cortical ER distribution in over 90 of 100 cells. |
| ydc1-f2b-tableii | PMID:10900202; Original Methods pp. 31370–31371, Fig. 2B p. 31372, Fig. 3C p. 31373 and Table II p. 31377. | supports | Microsomal YDC1 overexpression had a small effect on C16 phytoceramide. The FLAG eluate was tested on a different substrate. Most WT phytoceramidase activity persisted with YDC1 deleted. |
| c26-alternatives | PMID:32350077; Mori et al., Fig. 8C and legend on p. 1112, with the pathway overview in Fig. 8E. | supports | The authors propose Ypc1 or Ydc1 as the ceramidase supplying a 2-hydroxy C26 fatty acid. The diagram leaves the choice between the proteins open and does not assign the configuration of the acyl center. |
| c26-pools | PMID:32350077; Fig. 8A–B, p. 1112. Results on pp. 1110–1111. | supports | The mpo1 deletion and wild type had comparable 2-hydroxy C26 phytoceramide pools. The authors report a roughly 38-fold decrease for the 2-hydroxy C25 lipid in the deletion. Neither comparison distinguishes the two hydrolases. |
| mpo1-substrate | PMID:32350077; Fig. 8D, p. 1112 and the α-oxidation assay on p. 1106. | supports | The direct Mpo1 experiment starts with a free 2-hydroxy C24 acid and measures the C23 product. It does not test ceramide hydrolysis. |
| model-alternatives | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1; YeastPathways_SPHINGOLIPID-SYN-PWY-1.json, facts 131, 164, 159, 91, 51 and 154. Evidence individuals 269 and 85. | supports | The integrated model assigns YPC1 and YDC1 to separate activities via ECO:0000245. The CHEBI:31998 input and CHEBI:10283 output there are broader than the stereochemically normalized pathway terms. |
| ydc1-c6 | PMID:10900202; Fig. 2A–B, Fig. 3A–C and Table II, pp. 31372, 31373 and 31377. Tagged protein results on p. 31373. | supports | The yeast FLAG eluate liberated dihydrosphingosine from C6 dihydroceramide. The separate bacterial His preparation was inactive. The microsomal C6 activity fell from 5.4 to 0.51 units/mg on deletion of YDC1. The C16 phytoceramide comparison changes both base and chain length. |
| ypc1-c6 | PMID:10702247; Fig. 4A–B, p. 6879, and Fig. 7A–C, p. 6881. | supports | Yeast YPC1 overexpression increased microsomal release of the labeled base. The bacterial metal-affinity eluate containing tagged Ypc1 also gave a dihydroceramidase signal above vector in Fig. 7B. Panel C tests a different substrate. |
| c16-acyl-label | PMID:10900202; Microsomal assays on p. 31371, Fig. 6B on p. 31375 and Table III on p. 31377. | supports | Free labeled palmitate entered dihydroceramide with dihydrosphingosine supplied. Wild type, the ypc1 deletion, the ydc1 deletion and the double deletion yielded 9.8, 1.1, 7.4 and 0.6 units/mg respectively. These rates refer to microsomes. |
| c6-direction | RHEA:38888; Rhea 142, reaction 38888 via 38887_L and 38887_R. Inspect the four contains1 nodes and their ChEBI links. | supports | One N-hexanoyl-sphinganine and water give one sphinganine cation and one hexanoate. The isotope assay measured the released base. The complementary fatty acid follows from the formal equation. |
| c16-direction | RHEA:43441; Rhea 142, reaction 43441 via 43440_L and 43440_R. Inspect the four contains1 nodes and their ChEBI links. | supports | One sphinganine cation and one hexadecanoate give N-hexadecanoylsphinganine and water. This balanced synthesis uses a different acyl chain from the C6 hydrolysis. |
| er-fusions | PMID:10900202; Localization methods on p. 31370 and Fig. 9A–B on p. 31377. | supports | GFPuv fusion fractionation and comparison to the Ysr2 signal support ER localization. The preparation used for FLAG affinity purification was separate. |
| ydc1-topology | UniProtKB:Q02896; Entry v181, comments[4].subcellularLocations[0].location and .topology. | supports | ECO:0000269 supports assignment to the ER membrane. The multipass annotation has the distinct code ECO:0000255. |
| transfer-scope | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1; YeastPathways_SPHINGOLIPID-SYN-PWY-1.json, all 28 RO:0002413 assertions and their endpoint types, with edge-019 and edge-076 in the local graph. | supports | The source connects activities. The two steps flanking Scs7 require lipid subclass comparisons. The serine palmitoyltransferase representations describe one common step. The links do not measure intracellular flux or physical channeling. |

## Limits And Additional Notes

- PHS-C26OH identity was assigned from TLC migration against hydroxylase-mutant lipid profiles. The measurements establish cellular labeling changes and do not resolve stereochemistry or direct single-enzyme flux.
- Ysr3 evidence comes from W303 preparations retaining LCB3. Figure 5C is a sphingosine phosphate assay. The 2015 Lcb3 membrane experiment remains scoped to Lcb3.
- The published Ydc1 table leaves fatty-acyl hydroxylation unspecified. The earlier 2014 study measured the reverse reaction or a double-deletion phenotype.
- The predecessor limitations concerning transport boundaries, Scs7 metal occupancy, complex stoichiometry and unavailable historical original sources remain applicable.
- The forward C16 substrate carried its label in palmitate. The complementary phytosphingosine and the water roles follow from the balanced equation. Membrane protection and TNBS sensitivity constrain orientation in the microsomal preparations. The data leave the leaflet of physiological C26 hydrolysis unresolved.
- C6 hydrolysis and C16 synthesis concern different substrates. The two tables use duplicate measurements from a representative experiment. The tagged preparations and genetic backgrounds remain distinct.
- The C26 alternatives are proposed in Fig. 8C. The Mpo1 assay in Fig. 8D tests a free C24 acid. The C25 comparison follows the Results and figure because the transition list on p. 1106 repeats the C24 label.
- The two class overlaps at Scs7 do not establish the chain distribution, flux or delivery from ER to Golgi. The GFPuv data leave catalytic sidedness unresolved.
- Ysr3 remains scoped to a membrane assay. The hydroxyacyl assignments are alternative predictions. The C6 substrate and the C16 synthetic product have different acyl chains.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T082408Z-yeast-ceramidases-assays-c26-alternatives
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of sphingolipid biosynthesis (yeast)
started_at: '2026-12-18T08:24:02.004669Z'
finished_at: '2026-12-18T08:24:08.871121Z'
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
summary: Yeast Ydc1 and Ypc1 hydrolyze C6 dihydroceramide in distinct preparations.
  Microsomal C16 dihydroceramide synthesis depends more strongly on YPC1. The two
  proposed hydroxy C26 assignments remain predictions.
source:
  git_revision: 1e4e3da4b3105638a2a782c6c137deed6d16a7d4
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 961aee85c6cf2362c90163feafab33ce4705e4f329b0b19d889bfdc9bfc0aee4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bd0b0f221c509e91258e6474ae28cabd2cac88e0d2420896c80c7565305098a0
    role: context
  - path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    sha256: 1647c86230410626ed8e864a7dee90d8f861148a4ca93555efcff74da907b5a4
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-acyl-reactions-application.json
    sha256: b4fdbae76ca5b1b8ccd26d2fcfb66223092b8371cecb73afeb364abf6aa63790
    role: context
  - path: reviews/structured/20261215T214147Z-yeast-ceramidases-source-assignment-scope/review.yaml
    sha256: 1955f9fdea84cc8d95bd193df7bcaa24855f5fe84cd8acb90f53519d801d0b87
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
- target_id: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
  label: sphingolipid biosynthesis (yeast)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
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
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8262.50s (2:17:42)
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/sphingolipid-biosynthesis-yeast.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: supports
  snapshot_sha256: 1647c86230410626ed8e864a7dee90d8f861148a4ca93555efcff74da907b5a4
  summary: The record has 240 top-level edges and 105 references. Two predicted C26
    cleavage assignments are distinct from C6 hydrolysis and C16 synthesis. The 28
    imported material links are chemically qualified.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-yeast-ceramidases-source-assignment-scope/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: context_only
  snapshot_sha256: 1955f9fdea84cc8d95bd193df7bcaa24855f5fe84cd8acb90f53519d801d0b87
  summary: The C26 hydrolysis question remains open for both paralogs. The Ysr3 finding
    stays resolved within the W303 membrane assay. The material links retain their
    model scope.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  locator: .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-output-checks.json
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-acyl-reactions-application.json
  locator: Record-specific candidate, primary and structured source bindings and separate
    evidence limitations.
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: supports
  snapshot_sha256: b4fdbae76ca5b1b8ccd26d2fcfb66223092b8371cecb73afeb364abf6aa63790
  summary: Isotope placement, affinity eluates and deletion controls distinguish release
    of a sphingoid base from incorporation of free palmitate. The Rhea equations account
    for each complementary participant. The imported material links now identify their
    shared intermediates or overlapping lipid classes.
- evidence_id: mandala-fig3
  kind: primary_source
  reference: PMID:9419344
  locator: Original article, pp. 151–152 Methods and Results; p. 153 Figure 3A and
    p. 154 Figure 5C.
  summary: Figure 3A uses labeled PHS-phosphate in log-phase membranes. YEpLBP2 increased
    activity above WT while Δlbp2 remained near WT. Figure 5C used sphingosine phosphate.
  snapshot_sha256: a39a795a72974f3a45f7ee2593d701cf2b7a53a440a8e4cce9ecef14cb3ac952
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ysr3-identity
  kind: primary_source
  reference: UniProtKB:P23501
  locator: $.genes[0] and $.comments[1].reaction.name, entry 174.
  summary: LBP2 and YSR3 identify the same YKR053C gene product. The reviewed catalytic
    equation gives DHS-phosphate.
  snapshot_sha256: fdaca8983447dd68131f9e249365cbbfa900cd4eefb7f31fca3503b074c31cc9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: voynova-fig2
  kind: primary_source
  reference: PMID:26432633
  locator: Published PDF, p. 1205, Fig. 2B legend, YPC1-overexpressing cells and free
    24:0;1 and 26:0;1 species; p. 1212 discussion of free-fatty-acid interpretation.
  summary: Overexpressing cells accumulate free monohydroxylated C24 and C26 fatty
    acids. Free fatty acids are pool measurements and the authors discuss alternative
    fates.
  snapshot_sha256: 63d03f213021f48e233ef4ca8494e8c4eee5903406facae075ff5c6c844e5c69
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: voynova-figs2
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15
  locator: BioStudies S-EPMC4664882, EC.00117-15_zek999094496so1.pdf, Table S1 p.
    3 and Fig. S2A/B p. 8, vector lanes 1–2 and YPC1 lanes 7–8.
  summary: In untreated cells the PHS-C26OH TLC band accounted for about 4.5% with
    vector and 1.4% with YPC1. These are plotted estimates of [14C]serine-labeled
    lipid fractions. Genotype-dependent mobility supported the band assignment.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: aerts-table1
  kind: primary_source
  reference: PMID:18500447
  locator: Original paper, p. 1934 yeast strain and lipid analysis, p. 1935 Table
    1, Phyto-C26-Cer column, pYES2 and pYES2-YDC1 rows.
  summary: The membrane lipid concentration decreased from 13.74 ± 2.27 to 8.79 ±
    0.65 pmol/µmol Pi with YDC1 overexpression. The column gives acyl length and base
    class but does not specify fatty-acyl 2-hydroxylation.
  snapshot_sha256: 46cd389ca11bd1f0566a3d76592cfab34add0039891808afc0e1ae6a34226e27
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-record
  kind: primary_source
  reference: UniProtKB:P38298
  locator: $.comments[3,5].reaction.name, reviewed entry 172.
  summary: The explicit N-palmitoyl phytoceramide has an unsubstituted acyl chain.
    The generic N-acyl reaction is broader.
  snapshot_sha256: 622aedda169c3a5e78c4241fa418eec8e236da83b165d3f258cd64e7045f1a22
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ydc1-record
  kind: primary_source
  reference: UniProtKB:Q02896
  locator: $.comments[1,2,3].reaction.name, reviewed entry 181.
  summary: The three catalytic fields use sphinganine class chemistry; none identifies
    the exact hydroxy-phytoceramide turnover.
  snapshot_sha256: 7ede7b4564c0cfae68db5ad2928232ccfbc7e8ac221bbe5a5aa6f0b5978158d9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: source-model
  kind: primary_source
  reference: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  locator: GO-CAM /facts/54, /facts/131, /facts/164 with their typed subject and object
    individuals.
  summary: The three gene assignments derive from three separate source facts. Both
    original ceramidase material inputs were normalized more specifically in the preceding
    curation.
  snapshot_sha256: 1227bd20f70b90a2d75617ad39e57aee97c0e916af70e54d801b096423686bc2
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: reverse-comparator
  kind: primary_source
  reference: PMID:24866405
  locator: Voynova 2014 main PDF, Figs. 5a–c and accompanying text; Supplementary
    Fig. S4 discussed in the labeling results.
  summary: The Ypc1 reverse reaction and double deletion labeling results do not establish
    direct forward cleavage by either single enzyme.
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-c16-forward
  kind: primary_source
  reference: PMID:10702247
  locator: Mao et al., pp. 6877–6878 and 6880–6881, Figs. 6A and 7A,C.
  summary: Microsomes of YPC1-expressing yeast released labeled palmitic acid from
    N-palmitoylphytosphingosine. A metal-affinity eluate containing His- and Xpress-tagged
    yeast Ypc1 showed activity toward this substrate relative to empty-vector eluate.
  snapshot_sha256: 35c17c90ec543439bdd79a0145290126da1468ce62796c2001cddbbce20b39d9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-c16-reverse
  kind: primary_source
  reference: PMID:10702247
  locator: Mao et al., pp. 6878 and 6881–6882, Fig. 8A,B.
  summary: The increase in labeled C16 phytoceramide was measured after giving yeast
    microsomes free labeled palmitic acid and phytosphingosine. The product was identified
    by thin-layer chromatography against a standard.
  snapshot_sha256: 35c17c90ec543439bdd79a0145290126da1468ce62796c2001cddbbce20b39d9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-er-access
  kind: primary_source
  reference: PMID:23445175
  locator: University of Fribourg author manuscript, Figs. 3A, 7I and 8A,B on PDF
    pp. 17, 21 and 22; Methods pp. 3–4 and legends pp. 12–13.
  summary: The N-terminal epitope and Kar2 were protected from external protease in
    intact microsomes. The reporter at 292 was cytosol-accessible, whereas the 233
    fusion behaved as lumenal. TNBS in detergent strongly reduced incorporation of
    labeled palmitate into N-palmitoyl-PHS. That activity assay measured condensation.
  snapshot_sha256: 6d1bd14ce0bd5b498b3bc3ed3a62bfdc55432ed1f80197c690873e1d604f26cb
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-c16-chemistry
  kind: primary_source
  reference: RHEA:33756
  locator: Rhea release 142 master 33755. Directed IDs 33756 and 33757 and the contains1
    roles on the 33755_L/R sides.
  summary: The directed pair identifies the palmitoyl phytoceramide, water, phytosphingosine
    cation and hexadecanoate. The hydrolysis and condensation equations each balance
    atoms and charge with unit coefficients.
  snapshot_sha256: e6a95404ae484b8d347b45ac2d1b63924bfb7f9249820c861359e1c2a3386d9d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypc1-cortical-er
  kind: primary_source
  reference: PMID:24866405
  locator: Voynova et al., original manuscript pp. 9–10, Fig. 6b and adjacent localization
    results.
  summary: Fluorescence microscopy compared surface and midsection views of stationary-phase
    diploid FY1679 cells expressing C-terminally tagged Ypc1. The paper reports a
    cortical ER distribution in over 90 of 100 cells.
  support: supports
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ydc1-f2b-tableii
  kind: primary_source
  reference: PMID:10900202
  locator: Original Methods pp. 31370–31371, Fig. 2B p. 31372, Fig. 3C p. 31373 and
    Table II p. 31377.
  summary: Microsomal YDC1 overexpression had a small effect on C16 phytoceramide.
    The FLAG eluate was tested on a different substrate. Most WT phytoceramidase activity
    persisted with YDC1 deleted.
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: c26-alternatives
  kind: primary_source
  reference: PMID:32350077
  locator: Mori et al., Fig. 8C and legend on p. 1112, with the pathway overview in
    Fig. 8E.
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
  summary: The authors propose Ypc1 or Ydc1 as the ceramidase supplying a 2-hydroxy
    C26 fatty acid. The diagram leaves the choice between the proteins open and does
    not assign the configuration of the acyl center.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: c26-pools
  kind: primary_source
  reference: PMID:32350077
  locator: Fig. 8A–B, p. 1112. Results on pp. 1110–1111.
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
  summary: The mpo1 deletion and wild type had comparable 2-hydroxy C26 phytoceramide
    pools. The authors report a roughly 38-fold decrease for the 2-hydroxy C25 lipid
    in the deletion. Neither comparison distinguishes the two hydrolases.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: mpo1-substrate
  kind: primary_source
  reference: PMID:32350077
  locator: Fig. 8D, p. 1112 and the α-oxidation assay on p. 1106.
  snapshot_sha256: 6deb882d27a6af75b9520cf4cfcadb315faaff97d88526669d4bab7eabdff736
  support: supports
  summary: The direct Mpo1 experiment starts with a free 2-hydroxy C24 acid and measures
    the C23 product. It does not test ceramide hydrolysis.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: model-alternatives
  kind: database
  reference: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  locator: YeastPathways_SPHINGOLIPID-SYN-PWY-1.json, facts 131, 164, 159, 91, 51
    and 154. Evidence individuals 269 and 85.
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: The integrated model assigns YPC1 and YDC1 to separate activities via ECO:0000245.
    The CHEBI:31998 input and CHEBI:10283 output there are broader than the stereochemically
    normalized pathway terms.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: ydc1-c6
  kind: primary_source
  reference: PMID:10900202
  locator: Fig. 2A–B, Fig. 3A–C and Table II, pp. 31372, 31373 and 31377. Tagged protein
    results on p. 31373.
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
  summary: The yeast FLAG eluate liberated dihydrosphingosine from C6 dihydroceramide.
    The separate bacterial His preparation was inactive. The microsomal C6 activity
    fell from 5.4 to 0.51 units/mg on deletion of YDC1. The C16 phytoceramide comparison
    changes both base and chain length.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: ypc1-c6
  kind: primary_source
  reference: PMID:10702247
  locator: Fig. 4A–B, p. 6879, and Fig. 7A–C, p. 6881.
  snapshot_sha256: 35c17c90ec543439bdd79a0145290126da1468ce62796c2001cddbbce20b39d9
  support: supports
  summary: Yeast YPC1 overexpression increased microsomal release of the labeled base.
    The bacterial metal-affinity eluate containing tagged Ypc1 also gave a dihydroceramidase
    signal above vector in Fig. 7B. Panel C tests a different substrate.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: c16-acyl-label
  kind: primary_source
  reference: PMID:10900202
  locator: Microsomal assays on p. 31371, Fig. 6B on p. 31375 and Table III on p.
    31377.
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
  summary: Free labeled palmitate entered dihydroceramide with dihydrosphingosine
    supplied. Wild type, the ypc1 deletion, the ydc1 deletion and the double deletion
    yielded 9.8, 1.1, 7.4 and 0.6 units/mg respectively. These rates refer to microsomes.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: c6-direction
  kind: database
  reference: RHEA:38888
  locator: Rhea 142, reaction 38888 via 38887_L and 38887_R. Inspect the four contains1
    nodes and their ChEBI links.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: One N-hexanoyl-sphinganine and water give one sphinganine cation and one
    hexanoate. The isotope assay measured the released base. The complementary fatty
    acid follows from the formal equation.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: c16-direction
  kind: database
  reference: RHEA:43441
  locator: Rhea 142, reaction 43441 via 43440_L and 43440_R. Inspect the four contains1
    nodes and their ChEBI links.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: One sphinganine cation and one hexadecanoate give N-hexadecanoylsphinganine
    and water. This balanced synthesis uses a different acyl chain from the C6 hydrolysis.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: er-fusions
  kind: primary_source
  reference: PMID:10900202
  locator: Localization methods on p. 31370 and Fig. 9A–B on p. 31377.
  snapshot_sha256: b1160d72f9cadf5ada8ecfae9fcef76308ed9a57d3b0f65c28dbc1f2c944518d
  support: supports
  summary: GFPuv fusion fractionation and comparison to the Ysr2 signal support ER
    localization. The preparation used for FLAG affinity purification was separate.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: ydc1-topology
  kind: database
  reference: UniProtKB:Q02896
  locator: Entry v181, comments[4].subcellularLocations[0].location and .topology.
  snapshot_sha256: 7ede7b4564c0cfae68db5ad2928232ccfbc7e8ac221bbe5a5aa6f0b5978158d9
  support: supports
  summary: ECO:0000269 supports assignment to the ER membrane. The multipass annotation
    has the distinct code ECO:0000255.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: transfer-scope
  kind: database
  reference: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  locator: YeastPathways_SPHINGOLIPID-SYN-PWY-1.json, all 28 RO:0002413 assertions
    and their endpoint types, with edge-019 and edge-076 in the local graph.
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: The source connects activities. The two steps flanking Scs7 require lipid
    subclass comparisons. The serine palmitoyltransferase representations describe
    one common step. The links do not measure intracellular flux or physical channeling.
  accessed_at: '2026-12-18T08:24:08.871121Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast Ydc1 and Ypc1 hydrolyze C6 dihydroceramide in distinct preparations.
    Microsomal C16 dihydroceramide synthesis depends more strongly on YPC1. The two
    proposed hydroxy C26 assignments remain predictions.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - c26-alternatives
  - c26-pools
  - mpo1-substrate
  - model-alternatives
  - ydc1-c6
  - ypc1-c6
  - c16-acyl-label
  - c6-direction
  - c16-direction
  - er-fusions
  - ydc1-topology
  - transfer-scope
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Isotope placement, affinity eluates and deletion controls distinguish release
    of a sphingoid base from incorporation of free palmitate. The Rhea equations account
    for each complementary participant. The imported material links now identify their
    shared intermediates or overlapping lipid classes. The two GO-CAM assignments
    and the alternative enzymes in Fig. 8C support a model. Pool measurements and
    oxidation of a free acid leave direct stereospecific cleavage unresolved. Ydc1
    ER localization and predicted topology carry separate evidence.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - c26-alternatives
  - c26-pools
  - mpo1-substrate
  - model-alternatives
  - ydc1-c6
  - ypc1-c6
  - c16-acyl-label
  - c6-direction
  - c16-direction
  - er-fusions
  - ydc1-topology
  - transfer-scope
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The C26 hydrolysis question remains open for both paralogs. The Ysr3 finding
    stays resolved within the W303 membrane assay. The material links retain their
    model scope.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - c26-alternatives
  - c26-pools
  - mpo1-substrate
  - model-alternatives
  - ydc1-c6
  - ypc1-c6
  - c16-acyl-label
  - c6-direction
  - c16-direction
  - er-fusions
  - ydc1-topology
  - transfer-scope
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - projection
findings:
- finding_id: ceramidase-alpha-hydroxy-substrates
  issue_key: sphingolipid-yeast-20261213-ceramidase-alpha-hydroxy-substrates
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Direct turnover of stereodefined 2′-hydroxy phytoceramide remains unmeasured
    for both paralogs
  description: Mori et al. propose either Ypc1 or Ydc1 for release of a 2-hydroxy
    C26 acid from phytoceramide. Both links are predictions. The cellular pools, the
    free-acid oxidation assay and the C6 and C16 ceramidase experiments do not resolve
    stereospecific C26 hydrolysis by either protein.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  field_paths:
  - mechanistic_edges[id=ypc1-c16-hydrolysis]
  - mechanistic_edges[id=ydc1-c16-microsome-hydrolysis]
  - references[id=gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1]
  - references[id=PMID:18500447]
  - mechanistic_edges[id=ypc1-hydroxy-c26-proposal]
  - mechanistic_edges[id=ydc1-hydroxy-c26-proposal]
  - mechanistic_edges[id=ydc1-c6-dihydroceramide-hydrolysis]
  - mechanistic_edges[id=ypc1-c6-dihydroceramide-hydrolysis]
  - mechanistic_edges[id=ypc1-c16-dihydroceramide-synthesis]
  - mechanistic_edges[id=ydc1-c16-dihydroceramide-synthesis]
  evidence_ids:
  - native
  - predecessor
  - voynova-fig2
  - voynova-figs2
  - aerts-table1
  - ypc1-record
  - ydc1-record
  - source-model
  - reverse-comparator
  - ypc1-c16-forward
  - ypc1-c16-reverse
  - ypc1-er-access
  - ypc1-c16-chemistry
  - ydc1-f2b-tableii
  - c26-alternatives
  - c26-pools
  - mpo1-substrate
  - model-alternatives
  - ydc1-c6
  - ypc1-c6
  - c16-acyl-label
  - c6-direction
  - c16-direction
  normalization_reason: Retain the open experimental question while correcting the
    active gene-to-reaction scope.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T001050Z-sphingolipid-yeast-causal-graph
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-sphingolipid-yeast-gene-specific-lipid-assays
    finding_id: ceramidase-alpha-hydroxy-substrates
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-ceramidases-source-assignment-scope
    finding_id: ceramidase-alpha-hydroxy-substrates
  disposition_reason: The proposed alternatives now have explicit source support.
    The hydroxyacyl configuration derives from normalization. Neither candidate has
    a direct product measurement with that stereodefined substrate in the cited experiments.
- finding_id: ysr3-phytosphingosine-phosphate
  issue_key: sphingolipid-yeast-20261213-ysr3-phytosphingosine-phosphate
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The Ysr3 source assignment now has a PHS-phosphate membrane assay with explicit
    gene and preparation scope
  description: A gene-specific W303 membrane assay now supports a YSR3-associated
    increase in PHS-phosphate hydrolysis. The record describes endogenous LCB3 and
    the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C
    deletion phenotype remains unestablished.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  field_paths:
  - mechanistic_edges.edge-055
  evidence_ids:
  - native
  - predecessor
  - mandala-fig3
  - ysr3-identity
  - source-model
  - transfer-scope
  normalization_reason: Resolve the active native scope defect under gene-specific
    membrane evidence. Treat isolated-enzyme specificity as an experimental limitation
    outside the qualified assertion.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T001050Z-sphingolipid-yeast-causal-graph
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-sphingolipid-yeast-gene-specific-lipid-assays
    finding_id: ysr3-phytosphingosine-phosphate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-ceramidases-source-assignment-scope
    finding_id: ysr3-phytosphingosine-phosphate
  disposition_reason: A gene-specific W303 membrane assay now supports a YSR3-associated
    increase in PHS-phosphate hydrolysis. The record describes endogenous LCB3 and
    the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C
    deletion phenotype remains unestablished.
actions:
- action_id: resolve-ceramidase-alpha-hydroxy-substrates
  description: Seek an isozyme-resolved forward product assay with a stereodefined
    2′-hydroxyacyl phytoceramide. The observed C16 activities and C26 cellular pools
    have separate evidentiary scopes.
  finding_ids:
  - ceramidase-alpha-hydroxy-substrates
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme, substrate hydroxylation/base state, organism, construct and assay
    direction.
  - Bind exact inspected source evidence, regenerate outputs and save a successor
    scientific assessment.
- action_id: resolve-ysr3-phytosphingosine-phosphate
  description: The gene-specific W303 membrane assay, exact labeled substrate, Δlbp2
    and LBP1 controls support the qualified assignment. Purified protein would be
    required for a broader isolated-catalyst claim.
  finding_ids:
  - ysr3-phytosphingosine-phosphate
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme, substrate hydroxylation/base state, organism, construct and assay
    direction.
  - Bind exact inspected source evidence, regenerate outputs and save a successor
    scientific assessment.
limitations:
- PHS-C26OH identity was assigned from TLC migration against hydroxylase-mutant lipid
  profiles. The measurements establish cellular labeling changes and do not resolve
  stereochemistry or direct single-enzyme flux.
- Ysr3 evidence comes from W303 preparations retaining LCB3. Figure 5C is a sphingosine
  phosphate assay. The 2015 Lcb3 membrane experiment remains scoped to Lcb3.
- The published Ydc1 table leaves fatty-acyl hydroxylation unspecified. The earlier
  2014 study measured the reverse reaction or a double-deletion phenotype.
- The predecessor limitations concerning transport boundaries, Scs7 metal occupancy,
  complex stoichiometry and unavailable historical original sources remain applicable.
- The forward C16 substrate carried its label in palmitate. The complementary phytosphingosine
  and the water roles follow from the balanced equation. Membrane protection and TNBS
  sensitivity constrain orientation in the microsomal preparations. The data leave
  the leaflet of physiological C26 hydrolysis unresolved.
- C6 hydrolysis and C16 synthesis concern different substrates. The two tables use
  duplicate measurements from a representative experiment. The tagged preparations
  and genetic backgrounds remain distinct.
- The C26 alternatives are proposed in Fig. 8C. The Mpo1 assay in Fig. 8D tests a
  free C24 acid. The C25 comparison follows the Results and figure because the transition
  list on p. 1106 repeats the C24 label.
- The two class overlaps at Scs7 do not establish the chain distribution, flux or
  delivery from ER to Golgi. The GFPuv data leave catalytic sidedness unresolved.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-yeast-ceramidases-source-assignment-scope
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- Ysr3 remains scoped to a membrane assay. The hydroxyacyl assignments are alternative
  predictions. The C6 substrate and the C16 synthetic product have different acyl
  chains.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
