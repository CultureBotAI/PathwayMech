# Scientific successor review of salvage pathways of pyrimidine ribonucleotides

- Review: 20261218T044944Z-yeast-pyrimidine-hydrolysis-and-feedback
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T04:49:37.784742Z
- Finished UTC: 2026-12-18T04:49:44.207030Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Genetic and product comparisons support two routes from cytidine to uracil. In a yeast fraction, UMP inhibited its own synthesis from uracil and PRPP. Four more inhibitors of uridine cleavage are now recorded. Two questions about phosphate donors and their catalysts remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6d623bdd1b0edcdeac83433cda55ff5389624b1c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-RNT-SALV | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml | maintained | salvage pathways of pyrimidine ribonucleotides |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-pyrimidine-fol1-1217/kgx | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | 8422 passed, 3 skipped, 22 warnings in 7808.49s (2:10:08) |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Genetic and product comparisons support two routes from cytidine to uracil. In a yeast fraction, UMP inhibited its own synthesis from uracil and PRPP. Four more inhibitors of uridine cleavage are now recorded. Two questions about phosphate donors and their catalysts remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The extract series distinguishes cytidine deamination from cleavage to free cytosine. The 2002 kinetics classify cytidine inhibition as noncompetitive. The corrected recombinant uridine specificity constant agrees with the reported Km and turnover number. The yeast kinase acceptor ranking, gene dosage, recombinant ATP transfer and localization evidence have distinct experimental scopes. CDP acceptance by a yeast enzyme does not resolve which protein phosphorylates CMP with ATP.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The GTP-dependent cytidine kinase still lacks a demonstrated yeast catalyst. The native Ura6 ATP and CMP pairing remains disputed. The four corresponding predictions are unchanged.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### gtp-cytidine-catalyst: GTP-dependent cytidine kinase has no validated catalyst

major / open / confirmed; issue key: pyrimidine-salvage-20261212-gtp-cytidine-catalyst.

The model consumes GTP in CYTIDINEKIN-RXN. Urk1 supports a separate ATP-dependent conversion. Cytidine deamination and cleavage can both produce salvage intermediates without accounting for the modeled phosphate transfer. The catalyst for the GTP reaction remains unidentified.

### ura6-cmp-specificity: ATP-dependent CMP phosphorylation by molecularly identified native yeast Ura6 remains disputed

major / open / confirmed; issue key: pyrimidine-salvage-20261212-ura6-cmp-specificity.

Commercial yeast preparations showed ATP-dependent CMP phosphorylation without a verified sequence. The SOC8 assay and the 1992 study disagree on CMP acceptance. The recombinant GTP-dependent assay is a separate experiment. Measurements on Ynk1 address a downstream kinase with a diphosphate acceptor.

## Recommended Actions And Acceptance Checks

### resolve-gtp-cytidine-catalyst

Inspect direct donor-specific yeast cytidine kinase experiments or exact source correction history. Preserve issued reaction identities while resolving or retiring the unsupported pathway role through native history.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

### resolve-ura6-cmp-specificity

Recover the full 1992 and 1993 preparation identities, assay methods and product-specific measurements. Seek a numerical bound for the 1990 SOC8 CMP lane or a matched quantitative ATP/CMP result for molecularly identified S288C Ura6. Keep the commercial yeast fractions and recombinant GTP system separately attributed.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 105 top-level edges and 38 references. The corrected inhibition type and the separate yeast fraction assays are retained with four unchanged predictions. |
| predecessor | reviews/structured/20261215T214147Z-yeast-pyrimidine-donor-specific-model-claims/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The GTP-dependent cytidine kinase still lacks a demonstrated yeast catalyst. The native Ura6 ATP and CMP pairing remains disputed. The four corresponding predictions are unchanged. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_YEAST-RNT-SALV; .temp/causal-graphs-2026-12-10/yeast-pyrimidine-fol1-1217/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-pyrimidine-fol1-1217/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-pyrimidine-fol1-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The extract series distinguishes cytidine deamination from cleavage to free cytosine. The 2002 kinetics classify cytidine inhibition as noncompetitive. The corrected recombinant uridine specificity constant agrees with the reported Km and turnover number. |
| ura6-1990-figure5 | PMID:2172245; Original Figure 5 on printed p. 19124, CMP and dCMP lanes, internal ATP-only controls and UMP/dUMP positive lanes. The named journal article is the source of the independently preserved Semantic Scholar figure crop. | supports | Direct inspection of the original 1990 lane labels and diphosphate migration zone finds no visible CMP spot under those conditions. Identical raster bytes were returned by both the original figure object and its CDN. |
| ura6-1990-assay | PMID:2172245; Original printed pp. 19123–19125, Table I and Figure 3 purification, Figure 5 legend and Results, and Table III selected acceptors. Bound digest is for selected PDF page-text extraction from the public copy. | supports | The original article names strain G1906c/YEp352-SOC8, final fraction V, radiolabelled ATP, nucleotide concentrations and duration. Table III reports no CMP kinetics. |
| 1992-positive-abstract | PMID:1333436; Indexed authors’ abstract in Europe PMC, verified against the archived publisher abstract. The article Methods and quantitative rates were unavailable. | supports | The authors report significant CMP activity and no GMP activity. The abstract does not provide enough information to match the 1990 preparation and detection conditions. |
| kohno-native-yeast-atp-cmp | DOI:10.1271/bbb1961.47.19; Original pp. 19–22, Materials and Methods, Tables I and II (acceptor series and footnote a), Figures 1 and 4. | supports | The 280-fold purified Oriental Yeast Co. baker’s-yeast preparation is apparently homogeneous by the reported gel. With ATP, CMP gave 77% relative activity and apparent Km 0.071 mM. The separate UMP donor panel and dUDP chromatography were distinct assays. |
| haynie-mixed-yeast-atp-cmp | PMID:1693485; Original pp. 211, 213–215. General reagents, equations 15–17, UMP/CMP assay and Table 2, P-100 fraction. | supports | Adding CMP to the ATP-containing brewer’s-yeast fraction increased the PK/LDH-coupled indicator rate. ADP dominated the indicator and the final P-100 fraction contained 35 units in 10 mg of protein. No gene or strain identity was demonstrated. |
| recombinant-ura6-gtp-system | PMID:42177801; Main §§2.2–2.3 and Table 1. The supplementary Fig. S3a and the archived CMP reaction metadata specify the distinct preparation. | supports | The recombinant ScURA6 and acetate kinase coupled system used CMP with GTP as initial donor and produced CTP. |
| gtp-cmp-hplc-timecourse | DOI:10.48436/75wtx-m8t21; Original deposit, Enzyme_Characterization_Compiled_Timecourse_Report.csv, CMP/ScURA6Characterization block, five RP-HPLC time points. | supports | The net CTP signal increased from 0.1 to 6.9 mM. CDP was below detection at all sampled times. The assay gives no direct GDP result. |
| gtp-cmp-reference-equation | RHEA:79856; Rhea release 142 directed substrates/products for 79856, master 79855. RDF contains1 relations. | supports | GTP and CMP are formal substrates and CDP and GDP are formal products, with coefficient one for each nucleotide. |
| go-cam-four-donor-facts | gomodel:YeastPathways_YEAST-RNT-SALV; Yeast model dated 2024-07-15, facts 8 and 58 for RXN-11832, and facts 18 and 44 for CYTIDINEKIN-RXN. | supports | The deposited model assigns each of these two activities to the cytosol and to the salvage process. Both pairs carry imported model evidence. |
| kurtz-urk1-kinase-donor | PMID:10501935; Materials and methods, enzyme assays, uridine/cytidine kinase reaction mixture and crude extract. Results on cytidine phosphorylation in urk1 mutants. | supports | The yeast extract kinase assay used ATP with labeled cytidine or uridine. It supports ATP-dependent Urk1 activity. The authors did not test the matching GTP/cytidine reaction or determine its site in the cell. |
| cytidine-product-series | PMID:10501935; Kurtz et al. (1999), Table 1 on p. 131 and Figures 3–5 with the discussion of the chromatograms on pp. 133–134. | supports | FL100 produced labeled uridine and uracil from cytidine. Uracil persisted without Cdd1. Loss of cytosine deaminase trapped cytosine and additional loss of nucleosidase left cytidine alone. The products distinguish two paths to uracil. Neither path requires a GTP-dependent kinase. |
| urh1-rescue | PMID:12111094; Kurtz et al. (2002), pp. 134–136, Table 1, Figures 2–4 and accompanying text. | supports | Complementation restored labeled uracil formation from uridine. Phosphate and Tris gave similar rates. The H254A variant reduced Vmax approximately 30-fold with little change in Km. Cytidine cleavage is attributed to the earlier study. |
| uridine-inhibition-series | PMID:12111094; Kurtz et al. (2002), pp. 134 and 136, inhibition methods, substrate specificity and Table 2. | supports | The extract measurements classify cytidine and inosine as noncompetitive inhibitors of uridine hydrolysis, with apparent Ki values of 2 and 3 mM. Ribosylthymine and deoxycytidine were competitive inhibitors at 2 and 3 mM respectively. The assay does not establish turnover of every inhibitor. |
| commercial-nucleosidase | PMID:237897; Magni et al. (1975), pp. 9–10 and 12–13, Assays I and II, Specificity, Inhibitors and Figure 2. | supports | Phosphate removal and the ribose phosphate tracer control support hydrolysis. This preparation hydrolyzed uridine and ribosylthymine without detectable cytidine cleavage. Ribose and ribosylthymine inhibited uridine hydrolysis competitively with Ki values of 7.2 and 0.07 mM. No protein sequence was reported. |
| urh1-tag-cleavage | PMID:19001417; Belenky et al. (2009), pp. 159, 161 and 162, purification, kinetics and Table 1, and the supplement entry for pPAB003. | supports | Recombinant Urh1 was purified after removal of its fusion tag. The reported uridine Km of 1.6 mM and kcat of 20 per second give a specificity constant of 12,500 per molar per second. |
| urh1-kinetic-correction | DOI:10.1016/S0021-9258(20)32533-3; Journal of Biological Chemistry 284, p. 8208, correction to the uridine row of Table 1 on p. 162, PMC2658113. | supports | The correction gives a uridine specificity constant of 12,500 per molar per second, tenfold below the value in the original table. |
| uracil-assay-and-product | PMID:240734; Natalini et al. (1975), pp. 1008–1010, Tables I–II, Figures 1–2, the product inhibition paragraph and the pathway scheme. | supports | A commercial yeast fraction formed labeled UMP from uracil in a PRPP-dependent assay. Magnesium was required and 0.42 mM UMP decreased activity by 62%. The authors give two inconsistent ways to read the uracil concentration. The proposed sequence is supported by separate assays for its individual steps. |
| yeast-ynk1-identity | UniProtKB:P36010; Reviewed yeast entry P36010, genes/0, references/0 and uniProtKBCrossReferences/22. | supports | The historical YNK genomic sequence report is linked to YNK1 and to YKL067W, SGD S000001550. The sequence reference names strain SP1. |
| ynk1-genetics | PMID:8392963; Fukuchi et al. (1993), Europe PMC MED abstract, gene dosage and disruption. | supports | Overexpression raised yeast nucleoside diphosphate kinase activity. Disruption retained about 10% of the wild-type activity. The assay substrates are not identified in the abstract. |
| kinase-acceptor-series | PMID:1659321; Jong and Ma (1991), Europe PMC MED abstract, substrate specificity and kinetic studies. | supports | The yeast nucleoside diphosphate kinase accepted CDP, ranking it below dTDP and above UDP. ATP appeared in a separate donor series. These measurements concern phosphorylation of diphosphates. They do not establish phosphate transfer onto CMP by Ura6. |
| ynk1-phosphorylation | PMID:12472466; Amutha and Pain (2003), pp. 806–807, kinase assay and Figure 1B–D with the text on metal dependence. | supports | The His-tagged protein accepted label from ATP and lost it with GDP. The H119G variant lacked detectable autophosphorylation and coupled activity. The coupled assay used ATP and dTDP. The magnesium dependence is reported in the text. |
| ynk1-compartments | PMID:12472466; Amutha and Pain (2003), subcellular fractionation and protease protection, Figures 2C, 3A and 4A–F with their accompanying text. | supports | The authors detected a cytosolic pool and a smaller protected mitochondrial pool. The deletion control, fraction markers, release after opening the outer membrane and protease controls support intermembrane localization. The protection comparison used a C-terminal triple HA tag. |

## Limits And Additional Notes

- The commercial baker’s-yeast and brewer’s-yeast samples have no reported strain, sequence or gene identifier. The 1983 gel provides apparent homogeneity, and the 1990 brewer’s-yeast preparation contains several kinase activities.
- The 1983 kinetic comparison was spectrophotometric, and the 1990 brewer’s-yeast assay followed coupled ADP formation. Direct chromatographic identification of CDP in those two ATP/CMP assays remains unverified.
- The 1990 SOC8 panel has no quantified CMP detection limit. Full matched methods for the 1992 and 1993 enzyme studies, native S288C ATP/CMP flux and the independent GTP-specific cytidine kinase remain unresolved.
- The hydrolysis and UMP inhibition measurements are cell-free. The two historical baker’s yeast preparations lack gene assignments. The uracil concentration in Table II of Natalini et al. disagrees with the stated assay quantities.
- The 2002 inhibition methods and results are inconsistent about the strain. The measured ribothymidine inhibition constants differ across preparations. The sugar inhibitor retains generic ribose identity. The comparison with glucose 6-phosphate lacks a specified stereoisomer and the analogue screen is outside the endogenous pathway.
- The two early kinase reports were assessed from indexed abstracts. The 2003 localization study was assessed from indexed publisher text and legends without the original figure images. The uridine kinetic correction was inspected as PMC text.
- The historical product assays, crude extracts and recombinant preparations answer different questions. The donor assignments require separate tests.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T044944Z-yeast-pyrimidine-hydrolysis-and-feedback
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of salvage pathways of pyrimidine ribonucleotides
started_at: '2026-12-18T04:49:37.784742Z'
finished_at: '2026-12-18T04:49:44.207030Z'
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
summary: Genetic and product comparisons support two routes from cytidine to uracil.
  In a yeast fraction, UMP inhibited its own synthesis from uracil and PRPP. Four
  more inhibitors of uridine cleavage are now recorded. Two questions about phosphate
  donors and their catalysts remain open.
source:
  git_revision: 6d623bdd1b0edcdeac83433cda55ff5389624b1c
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 24d40b1bbdf1dfa040d89f2318541d48502c0229ae8c1393f8850ab980024f52
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9779d77749d863353a96a0da76996acb9a93bbced5ea6cb470d0d323348dc902
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 1f46d54313246fe060432f577f4f3cbfb13fa0497c1decdcc830fc8313f50ef6
    role: context
  - path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    sha256: 2d6be875516dbf47a578a43dc4b21d986f9519302c381d18aeedb4b6e279ac9d
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-pyrimidine-fol1-application.json
    sha256: 1f9bda9cfb1fc028da05c1642627c28f9109812afdcce2c7faaf7dc87d0dad03
    role: context
  - path: reviews/structured/20261215T214147Z-yeast-pyrimidine-donor-specific-model-claims/review.yaml
    sha256: 3b1a233d9e7e068b31b2b8c141723cfb1f2ac1d1ff4924b98ace765c5ee83bde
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
- target_id: gomodel:YeastPathways_YEAST-RNT-SALV
  path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
  label: salvage pathways of pyrimidine ribonucleotides
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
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
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-pyrimidine-fol1-1217/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-pyrimidine-fol1-1217/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8422 passed, 3 skipped, 22 warnings in 7808.49s (2:10:08)
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-18T04:49:44.207030Z'
  support: supports
  snapshot_sha256: 2d6be875516dbf47a578a43dc4b21d986f9519302c381d18aeedb4b6e279ac9d
  summary: The record has 105 top-level edges and 38 references. The corrected inhibition
    type and the separate yeast fraction assays are retained with four unchanged predictions.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-yeast-pyrimidine-donor-specific-model-claims/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T04:49:44.207030Z'
  support: context_only
  snapshot_sha256: 3b1a233d9e7e068b31b2b8c141723cfb1f2ac1d1ff4924b98ace765c5ee83bde
  summary: The GTP-dependent cytidine kinase still lacks a demonstrated yeast catalyst.
    The native Ura6 ATP and CMP pairing remains disputed. The four corresponding predictions
    are unchanged.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_YEAST-RNT-SALV
  locator: .temp/causal-graphs-2026-12-10/yeast-pyrimidine-fol1-1217/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-pyrimidine-fol1-1217/final-output-checks.json
  accessed_at: '2026-12-18T04:49:44.207030Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-pyrimidine-fol1-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-18T04:49:44.207030Z'
  support: supports
  snapshot_sha256: 1f9bda9cfb1fc028da05c1642627c28f9109812afdcce2c7faaf7dc87d0dad03
  summary: The extract series distinguishes cytidine deamination from cleavage to
    free cytosine. The 2002 kinetics classify cytidine inhibition as noncompetitive.
    The corrected recombinant uridine specificity constant agrees with the reported
    Km and turnover number.
- evidence_id: ura6-1990-figure5
  kind: primary_source
  reference: PMID:2172245
  locator: Original Figure 5 on printed p. 19124, CMP and dCMP lanes, internal ATP-only
    controls and UMP/dUMP positive lanes. The named journal article is the source
    of the independently preserved Semantic Scholar figure crop.
  support: supports
  snapshot_sha256: cf4afc5fa4dd77bb56491565c3d25e4fe5e16983dde294f33d3e2e53e39efe92
  summary: Direct inspection of the original 1990 lane labels and diphosphate migration
    zone finds no visible CMP spot under those conditions. Identical raster bytes
    were returned by both the original figure object and its CDN.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ura6-1990-assay
  kind: primary_source
  reference: PMID:2172245
  locator: Original printed pp. 19123–19125, Table I and Figure 3 purification, Figure
    5 legend and Results, and Table III selected acceptors. Bound digest is for selected
    PDF page-text extraction from the public copy.
  support: supports
  snapshot_sha256: 09c964e3cc249ec2f6fbc3ae437b085b81a1fa20ef662961f0333f90097f6f53
  summary: The original article names strain G1906c/YEp352-SOC8, final fraction V,
    radiolabelled ATP, nucleotide concentrations and duration. Table III reports no
    CMP kinetics.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1992-positive-abstract
  kind: primary_source
  reference: PMID:1333436
  locator: Indexed authors’ abstract in Europe PMC, verified against the archived
    publisher abstract. The article Methods and quantitative rates were unavailable.
  support: supports
  snapshot_sha256: 36f6a4f3a565ba81c4ccef60b9adddd0aef31528f1dea9e49b9e2722aeeeb097
  summary: The authors report significant CMP activity and no GMP activity. The abstract
    does not provide enough information to match the 1990 preparation and detection
    conditions.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: kohno-native-yeast-atp-cmp
  kind: primary_source
  reference: DOI:10.1271/bbb1961.47.19
  locator: Original pp. 19–22, Materials and Methods, Tables I and II (acceptor series
    and footnote a), Figures 1 and 4.
  summary: The 280-fold purified Oriental Yeast Co. baker’s-yeast preparation is apparently
    homogeneous by the reported gel. With ATP, CMP gave 77% relative activity and
    apparent Km 0.071 mM. The separate UMP donor panel and dUDP chromatography were
    distinct assays.
  support: supports
  snapshot_sha256: 2a35dfc725c01ebbc7710dc8ce433d2d8cbb1aabc987ac03192651abb834f356
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: haynie-mixed-yeast-atp-cmp
  kind: primary_source
  reference: PMID:1693485
  locator: Original pp. 211, 213–215. General reagents, equations 15–17, UMP/CMP assay
    and Table 2, P-100 fraction.
  summary: Adding CMP to the ATP-containing brewer’s-yeast fraction increased the
    PK/LDH-coupled indicator rate. ADP dominated the indicator and the final P-100
    fraction contained 35 units in 10 mg of protein. No gene or strain identity was
    demonstrated.
  support: supports
  snapshot_sha256: c8229eb8228f45f5c51b0023515e97c69b70c0f91c9da4518e98cb300187a8a5
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: recombinant-ura6-gtp-system
  kind: primary_source
  reference: PMID:42177801
  locator: Main §§2.2–2.3 and Table 1. The supplementary Fig. S3a and the archived
    CMP reaction metadata specify the distinct preparation.
  summary: The recombinant ScURA6 and acetate kinase coupled system used CMP with
    GTP as initial donor and produced CTP.
  snapshot_sha256: 37ff1148b1299c0fa60084cf23d30215d86865bcf91e9fe8b833e67756ed94aa
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gtp-cmp-hplc-timecourse
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: Original deposit, Enzyme_Characterization_Compiled_Timecourse_Report.csv,
    CMP/ScURA6Characterization block, five RP-HPLC time points.
  summary: The net CTP signal increased from 0.1 to 6.9 mM. CDP was below detection
    at all sampled times. The assay gives no direct GDP result.
  snapshot_sha256: 2fbb988fd63eba7e14c3ce5428525b4c6931c8b2c93abda85466534e957e84e7
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gtp-cmp-reference-equation
  kind: primary_source
  reference: RHEA:79856
  locator: Rhea release 142 directed substrates/products for 79856, master 79855.
    RDF contains1 relations.
  summary: GTP and CMP are formal substrates and CDP and GDP are formal products,
    with coefficient one for each nucleotide.
  snapshot_sha256: b1726f23983d9a76f7459e42b5b9efed4dca7798fb2183b3e6a384c68557bd13
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: go-cam-four-donor-facts
  kind: database
  reference: gomodel:YeastPathways_YEAST-RNT-SALV
  locator: Yeast model dated 2024-07-15, facts 8 and 58 for RXN-11832, and facts 18
    and 44 for CYTIDINEKIN-RXN.
  support: supports
  snapshot_sha256: a68c94e10d046c1047f9d8056f5f0bcbb8551f93c88980daf59173db036b46ab
  summary: The deposited model assigns each of these two activities to the cytosol
    and to the salvage process. Both pairs carry imported model evidence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: kurtz-urk1-kinase-donor
  kind: primary_source
  reference: PMID:10501935
  locator: Materials and methods, enzyme assays, uridine/cytidine kinase reaction
    mixture and crude extract. Results on cytidine phosphorylation in urk1 mutants.
  support: supports
  snapshot_sha256: e150ed5d19b2e0dd759f1673a47be85bdea14049f133b41f72900c71491de65f
  summary: The yeast extract kinase assay used ATP with labeled cytidine or uridine.
    It supports ATP-dependent Urk1 activity. The authors did not test the matching
    GTP/cytidine reaction or determine its site in the cell.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cytidine-product-series
  reference: PMID:10501935
  kind: primary_source
  locator: Kurtz et al. (1999), Table 1 on p. 131 and Figures 3–5 with the discussion
    of the chromatograms on pp. 133–134.
  snapshot_sha256: e150ed5d19b2e0dd759f1673a47be85bdea14049f133b41f72900c71491de65f
  support: supports
  summary: FL100 produced labeled uridine and uracil from cytidine. Uracil persisted
    without Cdd1. Loss of cytosine deaminase trapped cytosine and additional loss
    of nucleosidase left cytidine alone. The products distinguish two paths to uracil.
    Neither path requires a GTP-dependent kinase.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: urh1-rescue
  reference: PMID:12111094
  kind: primary_source
  locator: Kurtz et al. (2002), pp. 134–136, Table 1, Figures 2–4 and accompanying
    text.
  snapshot_sha256: 7c1b341a447ea8b3c4b78f565646d986f9b3213e576c9845a4ac0c075c05ec37
  support: supports
  summary: Complementation restored labeled uracil formation from uridine. Phosphate
    and Tris gave similar rates. The H254A variant reduced Vmax approximately 30-fold
    with little change in Km. Cytidine cleavage is attributed to the earlier study.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: uridine-inhibition-series
  reference: PMID:12111094
  kind: primary_source
  locator: Kurtz et al. (2002), pp. 134 and 136, inhibition methods, substrate specificity
    and Table 2.
  snapshot_sha256: 7c1b341a447ea8b3c4b78f565646d986f9b3213e576c9845a4ac0c075c05ec37
  support: supports
  summary: The extract measurements classify cytidine and inosine as noncompetitive
    inhibitors of uridine hydrolysis, with apparent Ki values of 2 and 3 mM. Ribosylthymine
    and deoxycytidine were competitive inhibitors at 2 and 3 mM respectively. The
    assay does not establish turnover of every inhibitor.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: commercial-nucleosidase
  reference: PMID:237897
  kind: primary_source
  locator: Magni et al. (1975), pp. 9–10 and 12–13, Assays I and II, Specificity,
    Inhibitors and Figure 2.
  snapshot_sha256: bd9316cf331fbf7127d4e8fa2a2df78cde5953ffec92bc070d3dc004cc14fb5b
  support: supports
  summary: Phosphate removal and the ribose phosphate tracer control support hydrolysis.
    This preparation hydrolyzed uridine and ribosylthymine without detectable cytidine
    cleavage. Ribose and ribosylthymine inhibited uridine hydrolysis competitively
    with Ki values of 7.2 and 0.07 mM. No protein sequence was reported.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: urh1-tag-cleavage
  reference: PMID:19001417
  kind: primary_source
  locator: Belenky et al. (2009), pp. 159, 161 and 162, purification, kinetics and
    Table 1, and the supplement entry for pPAB003.
  snapshot_sha256: 27656e5204c98e59aeb8a0b7eddd1237dd4ac430f8113344fac48808a5f8b369
  support: supports
  summary: Recombinant Urh1 was purified after removal of its fusion tag. The reported
    uridine Km of 1.6 mM and kcat of 20 per second give a specificity constant of
    12,500 per molar per second.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: urh1-kinetic-correction
  reference: DOI:10.1016/S0021-9258(20)32533-3
  kind: primary_source
  locator: Journal of Biological Chemistry 284, p. 8208, correction to the uridine
    row of Table 1 on p. 162, PMC2658113.
  snapshot_sha256: 147b74e14a81cdd791b936d70019d964f9a7a59e2a2ed4daab3d20ba8ac73339
  support: supports
  summary: The correction gives a uridine specificity constant of 12,500 per molar
    per second, tenfold below the value in the original table.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: uracil-assay-and-product
  reference: PMID:240734
  kind: primary_source
  locator: Natalini et al. (1975), pp. 1008–1010, Tables I–II, Figures 1–2, the product
    inhibition paragraph and the pathway scheme.
  snapshot_sha256: 3276cb575bac0e80bca301c948b0e00005bdbca7b78355a2cd334981e1009502
  support: supports
  summary: A commercial yeast fraction formed labeled UMP from uracil in a PRPP-dependent
    assay. Magnesium was required and 0.42 mM UMP decreased activity by 62%. The authors
    give two inconsistent ways to read the uracil concentration. The proposed sequence
    is supported by separate assays for its individual steps.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: yeast-ynk1-identity
  reference: UniProtKB:P36010
  kind: database
  locator: Reviewed yeast entry P36010, genes/0, references/0 and uniProtKBCrossReferences/22.
  snapshot_sha256: 3b6bee2bcdd6d60f83dbd1dc9ebc869e4a2d3768ff760e9fccdc01dd90464733
  support: supports
  summary: The historical YNK genomic sequence report is linked to YNK1 and to YKL067W,
    SGD S000001550. The sequence reference names strain SP1.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: ynk1-genetics
  reference: PMID:8392963
  kind: primary_source
  locator: Fukuchi et al. (1993), Europe PMC MED abstract, gene dosage and disruption.
  snapshot_sha256: 982904c74efb3f4ccdcab75ac4607a2c917fd8948c3fb6a4b35864ccc8b8f276
  support: supports
  summary: Overexpression raised yeast nucleoside diphosphate kinase activity. Disruption
    retained about 10% of the wild-type activity. The assay substrates are not identified
    in the abstract.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: kinase-acceptor-series
  reference: PMID:1659321
  kind: primary_source
  locator: Jong and Ma (1991), Europe PMC MED abstract, substrate specificity and
    kinetic studies.
  snapshot_sha256: e5accf9de8e4efbca119104365c15b90a7964ce9bb09e64ff2aab260369a3a0a
  support: supports
  summary: The yeast nucleoside diphosphate kinase accepted CDP, ranking it below
    dTDP and above UDP. ATP appeared in a separate donor series. These measurements
    concern phosphorylation of diphosphates. They do not establish phosphate transfer
    onto CMP by Ura6.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: ynk1-phosphorylation
  reference: PMID:12472466
  kind: primary_source
  locator: Amutha and Pain (2003), pp. 806–807, kinase assay and Figure 1B–D with
    the text on metal dependence.
  snapshot_sha256: 5335c2f5633b1bd8148cb4a26f7c2582a719d9e3526d4b134e1eec72eff9e862
  support: supports
  summary: The His-tagged protein accepted label from ATP and lost it with GDP. The
    H119G variant lacked detectable autophosphorylation and coupled activity. The
    coupled assay used ATP and dTDP. The magnesium dependence is reported in the text.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: ynk1-compartments
  reference: PMID:12472466
  kind: primary_source
  locator: Amutha and Pain (2003), subcellular fractionation and protease protection,
    Figures 2C, 3A and 4A–F with their accompanying text.
  snapshot_sha256: 5335c2f5633b1bd8148cb4a26f7c2582a719d9e3526d4b134e1eec72eff9e862
  support: supports
  summary: The authors detected a cytosolic pool and a smaller protected mitochondrial
    pool. The deletion control, fraction markers, release after opening the outer
    membrane and protease controls support intermembrane localization. The protection
    comparison used a C-terminal triple HA tag.
  accessed_at: '2026-12-18T04:49:44.207030Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Genetic and product comparisons support two routes from cytidine to uracil.
    In a yeast fraction, UMP inhibited its own synthesis from uracil and PRPP. Four
    more inhibitors of uridine cleavage are now recorded. Two questions about phosphate
    donors and their catalysts remain open.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - cytidine-product-series
  - urh1-rescue
  - uridine-inhibition-series
  - commercial-nucleosidase
  - urh1-tag-cleavage
  - urh1-kinetic-correction
  - uracil-assay-and-product
  - yeast-ynk1-identity
  - ynk1-genetics
  - kinase-acceptor-series
  - ynk1-phosphorylation
  - ynk1-compartments
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The extract series distinguishes cytidine deamination from cleavage to
    free cytosine. The 2002 kinetics classify cytidine inhibition as noncompetitive.
    The corrected recombinant uridine specificity constant agrees with the reported
    Km and turnover number. The yeast kinase acceptor ranking, gene dosage, recombinant
    ATP transfer and localization evidence have distinct experimental scopes. CDP
    acceptance by a yeast enzyme does not resolve which protein phosphorylates CMP
    with ATP.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - cytidine-product-series
  - urh1-rescue
  - uridine-inhibition-series
  - commercial-nucleosidase
  - urh1-tag-cleavage
  - urh1-kinetic-correction
  - uracil-assay-and-product
  - yeast-ynk1-identity
  - ynk1-genetics
  - kinase-acceptor-series
  - ynk1-phosphorylation
  - ynk1-compartments
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The GTP-dependent cytidine kinase still lacks a demonstrated yeast catalyst.
    The native Ura6 ATP and CMP pairing remains disputed. The four corresponding predictions
    are unchanged.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - cytidine-product-series
  - urh1-rescue
  - uridine-inhibition-series
  - commercial-nucleosidase
  - urh1-tag-cleavage
  - urh1-kinetic-correction
  - uracil-assay-and-product
  - yeast-ynk1-identity
  - ynk1-genetics
  - kinase-acceptor-series
  - ynk1-phosphorylation
  - ynk1-compartments
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - projection
findings:
- finding_id: gtp-cytidine-catalyst
  issue_key: pyrimidine-salvage-20261212-gtp-cytidine-catalyst
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: GTP-dependent cytidine kinase has no validated catalyst
  description: The model consumes GTP in CYTIDINEKIN-RXN. Urk1 supports a separate
    ATP-dependent conversion. Cytidine deamination and cleavage can both produce salvage
    intermediates without accounting for the modeled phosphate transfer. The catalyst
    for the GTP reaction remains unidentified.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  field_paths:
  - reactions[id=gomodel:CYTIDINEKIN-RXN]
  - references[id=gomodel:YeastPathways_YEAST-RNT-SALV]
  - mechanistic_edges[id=pyrimidine-curated-013]
  - mechanistic_edges[id=edge-019]
  - mechanistic_edges[id=edge-045]
  evidence_ids:
  - native
  - ura6-1990-figure5
  - ura6-1990-assay
  - 1992-positive-abstract
  - kohno-native-yeast-atp-cmp
  - haynie-mixed-yeast-atp-cmp
  - recombinant-ura6-gtp-system
  - gtp-cmp-hplc-timecourse
  - gtp-cmp-reference-equation
  - go-cam-four-donor-facts
  - kurtz-urk1-kinase-donor
  - predecessor
  - cytidine-product-series
  - urh1-rescue
  normalization_reason: The TLC product assignments concern nucleoside breakdown.
    They cannot identify the enzyme or donor for phosphorylation. The modeled location
    and process membership retain prediction status.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T144345Z-pyrimidine-salvage-yeast-causal-graph
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-pyrimidine-salvage-evidence-followup
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-yeast-ura6-1990-atp-acceptor-screen
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-pyrimidine-donor-specific-model-claims
    finding_id: gtp-cytidine-catalyst
- finding_id: ura6-cmp-specificity
  issue_key: pyrimidine-salvage-20261212-ura6-cmp-specificity
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: ATP-dependent CMP phosphorylation by molecularly identified native yeast
    Ura6 remains disputed
  description: Commercial yeast preparations showed ATP-dependent CMP phosphorylation
    without a verified sequence. The SOC8 assay and the 1992 study disagree on CMP
    acceptance. The recombinant GTP-dependent assay is a separate experiment. Measurements
    on Ynk1 address a downstream kinase with a diphosphate acceptor.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  field_paths:
  - mechanistic_edges[id=recombinant-ura6-gtp-cmp]
  - mechanistic_edges[id=edge-044]
  - references[id=PMID:1333436]
  - references[id=PMID:2172245]
  - mechanistic_edges[id=edge-009]
  - mechanistic_edges[id=edge-059]
  evidence_ids:
  - native
  - ura6-1990-figure5
  - ura6-1990-assay
  - 1992-positive-abstract
  - kohno-native-yeast-atp-cmp
  - haynie-mixed-yeast-atp-cmp
  - recombinant-ura6-gtp-system
  - gtp-cmp-hplc-timecourse
  - gtp-cmp-reference-equation
  - go-cam-four-donor-facts
  - kurtz-urk1-kinase-donor
  - predecessor
  - kinase-acceptor-series
  - ynk1-phosphorylation
  normalization_reason: The CDP acceptor series informs the next phosphorylation step.
    It cannot settle the donor or protein identity of the preceding CMP reaction.
    Native ATP-dependent CMP turnover by yeast Ura6 remains unresolved.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T144345Z-pyrimidine-salvage-yeast-causal-graph
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-pyrimidine-salvage-evidence-followup
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-yeast-ura6-1990-atp-acceptor-screen
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-pyrimidine-donor-specific-model-claims
    finding_id: ura6-cmp-specificity
actions:
- action_id: resolve-gtp-cytidine-catalyst
  description: Inspect direct donor-specific yeast cytidine kinase experiments or
    exact source correction history. Preserve issued reaction identities while resolving
    or retiring the unsupported pathway role through native history.
  finding_ids:
  - gtp-cytidine-catalyst
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, preparation, donor and substrate identity, product
    detection and controls.
  - Write only evidence-backed changes through native curation/history; regenerate,
    validate and save a successor scientific assessment.
- action_id: resolve-ura6-cmp-specificity
  description: Recover the full 1992 and 1993 preparation identities, assay methods
    and product-specific measurements. Seek a numerical bound for the 1990 SOC8 CMP
    lane or a matched quantitative ATP/CMP result for molecularly identified S288C
    Ura6. Keep the commercial yeast fractions and recombinant GTP system separately
    attributed.
  finding_ids:
  - ura6-cmp-specificity
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, preparation, donor and substrate identity, product
    detection and controls.
  - Write only evidence-backed changes through native curation/history; regenerate,
    validate and save a successor scientific assessment.
limitations:
- The commercial baker’s-yeast and brewer’s-yeast samples have no reported strain,
  sequence or gene identifier. The 1983 gel provides apparent homogeneity, and the
  1990 brewer’s-yeast preparation contains several kinase activities.
- The 1983 kinetic comparison was spectrophotometric, and the 1990 brewer’s-yeast
  assay followed coupled ADP formation. Direct chromatographic identification of CDP
  in those two ATP/CMP assays remains unverified.
- The 1990 SOC8 panel has no quantified CMP detection limit. Full matched methods
  for the 1992 and 1993 enzyme studies, native S288C ATP/CMP flux and the independent
  GTP-specific cytidine kinase remain unresolved.
- The hydrolysis and UMP inhibition measurements are cell-free. The two historical
  baker’s yeast preparations lack gene assignments. The uracil concentration in Table
  II of Natalini et al. disagrees with the stated assay quantities.
- The 2002 inhibition methods and results are inconsistent about the strain. The measured
  ribothymidine inhibition constants differ across preparations. The sugar inhibitor
  retains generic ribose identity. The comparison with glucose 6-phosphate lacks a
  specified stereoisomer and the analogue screen is outside the endogenous pathway.
- The two early kinase reports were assessed from indexed abstracts. The 2003 localization
  study was assessed from indexed publisher text and legends without the original
  figure images. The uridine kinetic correction was inspected as PMC text.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-yeast-pyrimidine-donor-specific-model-claims
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The historical product assays, crude extracts and recombinant preparations answer
  different questions. The donor assignments require separate tests.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
