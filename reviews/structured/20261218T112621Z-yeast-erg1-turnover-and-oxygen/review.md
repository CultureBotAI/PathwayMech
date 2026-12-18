# Scientific successor review of epoxysqualene biosynthesis

- Review: 20261218T112621Z-yeast-erg1-turnover-and-oxygen
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T11:26:14.991885Z
- Finished UTC: 2026-12-18T11:26:21.790853Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast Erg9 connects FPP to squalene through presqualene diphosphate. Oxygen exposure altered recovered epoxidase activity. Doa10 and Ubc7 promoted Erg1 turnover in both cellular studies. The Ubc6 effect depended on the comparison. The immediate redox partner is unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 20a177d263f1bd5ffc66de9f7e24ea7ffd8b4f0c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5670-1 | data/pathways/epoxysqualene-biosynthesis.yaml | maintained | epoxysqualene biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/kgx | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5670-1 | 8448 passed, 3 skipped, 22 warnings in 7209.77s (2:00:09) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5670-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

Yeast Erg9 connects FPP to squalene through presqualene diphosphate. Oxygen exposure altered recovered epoxidase activity. Doa10 and Ubc7 promoted Erg1 turnover in both cellular studies. The Ubc6 effect depended on the comparison. The immediate redox partner is unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

The reaction series distinguishes condensation, reduction and epoxidation. Fraction mixing restored activity using particles from an Erg1 overproducer. The oxygen exposure and protein turnover experiments have separate readouts. The S288C accessions identify the E3 and two E2 proteins. The evidence distinguishes their locations and the endogenous protein chases from the tagged preparations. Sterol perturbations support a feedback model without establishing direct ligand binding.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY-5670-1.

Retain the electron-donor finding. The assays distinguish NADPH-supported microsomal activity, the response to added FAD and changes in the amount of Erg1. They do not identify the physiological donor.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### erg1-redox-partner: The immediate donor of electrons to yeast Erg1 remains unidentified

major / open / confirmed; issue key: epoxysqualene-yeast-20261212-erg1-donor.

The mixed-fraction assay restores epoxidation using W303 [pAF22] lipid particles and KLN microsomes. The nucleotide and FAD comparisons measure fraction activity. The oxygen and turnover studies demonstrate changes in activity or protein abundance. None establishes the molecular donor or the corresponding electron-transfer stoichiometry.

Disposition: Keep the immediate donor open. The new degradation and localization evidence does not determine which carrier supplies reducing equivalents during epoxidation.

## Recommended Actions And Acceptance Checks

### resolve-erg1-redox-partner

Retain generic donor and acceptor equivalents until matched evidence identifies a redox partner during direct yeast squalene epoxidation. Keep sterol pools and protein abundance distinct from catalytic turnover.

- Verify exact yeast protein, construct, donor redox states, coefficients and assay conditions against inspected primary evidence.
- Regenerate projections, pass required checks and save a successor scientific assessment preserving this review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/epoxysqualene-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 37 top-level edges and 27 references. Oxygen exposure affected measured epoxidase activity. Protein chases distinguish Doa10 and Ubc7 effects from the conditional Ubc6 result. The predicted lanosterol response does not identify the immediate electron donor. |
| predecessor | reviews/structured/20261215T214147Z-epoxysqualene-yeast-erg1-flavin-occupancy/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the electron-donor finding. The assays distinguish NADPH-supported microsomal activity, the response to added FAD and changes in the amount of Erg1. They do not identify the physiological donor. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-5670-1; .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-and-putida-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The reaction series distinguishes condensation, reduction and epoxidation. Fraction mixing restored activity using particles from an Erg1 overproducer. The oxygen exposure and protein turnover experiments have separate readouts. |
| lk2g12-particulate | PMID:6348021 https://pmc.ncbi.nlm.nih.gov/articles/PMC217714/; Printed pp. 488–492, especially Figs. 2 and 3 and Tables 1 and 2. All five original scan images visually inspected. | supports | LK2G12 total particulate converted endogenous labeled squalene to 2,3-oxidosqualene without added squalene. Fig. 3 gives an apparent oxygen Km of 0.38% by volume; competing particulate oxygen use limits attribution. Table 1 recovered activity in the operational 15,000 and 100,000 × g pellets under both conditions. No localized mitochondrial Erg1 protein or donor identity follows. |
| coupled-fpp | PMID:3307781 https://pubmed.ncbi.nlm.nih.gov/3307781/; Original NLM author abstract only, single-record E-utilities XML. | supports | The microsomal route starting with labeled farnesyl diphosphate yielded squalene, epoxide and lanosterol with NADPH preferred to NADH. This coupled readout has a different scope from a squalene-substrate assay. |
| cpr-complementation | PMID:9661017 https://pmc.ncbi.nlm.nih.gov/articles/PMC105679/; Original full article, Methods and Tables 2 and 4 and Fig. 4. | context_only | JL20 compared with JL20D and the CPR, CYP51 and fusion transformants. Whole-cell ergosterol and cell-free [2-14C]mevalonate incorporation into ergosterol cover several enzymes. The separate microsomal substrate assay isolates CYP51 demethylation. The authors infer complementation of several monooxygenases; the measurements leave the Erg1 donor assignment open. |
| purified-cyp51 | PMID:10622712 https://doi.org/10.1016/S0014-5793(99)01548-3; Original publisher PDF, pp. 284–287, §§2.4–2.6, 3.2 and Fig. 3. | context_only | Purified yeast redox proteins supported 14-demethylation of 24-methylene-24,25-dihydrolanosterol by Candida albicans CYP51. Erg1 and squalene lay outside the reconstitution. |
| cellular-pools | PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/; Original PMC full article, strains and media, neutral lipid analysis and Fig. 5B. | context_only | S. cerevisiae CYB5/NCR1 genetics changes squalene, lanosterol and ergosterol pools. The double mutant has less squalene than wild type or either single mutant. The cellular pool comparison cannot distinguish Erg9 synthesis, Erg1 utilization or compensatory sterol regulation. |
| erg1-fad-table | PMID:8358382; Printed p. 350, Table I, yeast microsomal activity by added cofactor, and p. 351, Discussion of the proposed tightly bound FAD. | supports | The washed yeast microsomes produced 2,3-oxidosqualene at 21.06 pmol/mg/min with NADPH alone and 27.64 with NADPH plus FAD (76.2% and 100% of the standard assay). FAD alone gave 0.54, and no added cofactor gave 0.23 pmol/mg/min. The authors proposed tight FAD binding to explain activity without added FAD. They assayed microsomal turnover and did not measure flavin occupancy on isolated Erg1. |
| erg1-fad-inference | UniProtKB:P32476; Reviewed COFACTOR comment, FAD, provenance ECO:0000250 and Q14534. | supports | The reviewed yeast entry assigns FAD (CHEBI:57692) by sequence similarity (ECO:0000250) to human Q14534. |
| erg9-label-accounting | PMID:8157649; p. 11202, Scheme 1 and both initial velocity assays. Table I and Discussion, p. 11207. | supports | Tritium release reports formation of presqualene diphosphate. Label in separated squalene reports the overall reaction. The assays have different NADPH responses and do not directly measure net proton uptake. |
| erg9-condensation | RHEA:22672; RHEA:22673, equation, 22672_L and 22672_R. | supports | Two farnesyl diphosphates supply presqualene diphosphate and diphosphate. The balanced ionic equation lacks a separate proton product. The radiochemical paper shows H+ release in its first step. |
| erg9-reduction | RHEA:22232; RHEA:22233, equation, 22232_L and 22232_R. | supports | The second step consumes the same presqualene diphosphate, NADPH and a proton. Both Rhea equations balance in the selected ionic forms. |
| oxygen-exposure | PMID:6348021; Printed pp. 488–491, LK2G12 preparation, Figs. 1–3 and Tables 1–2. | supports | The authors exposed cells to different gases and measured recovered activity. A different assay varied oxygen in the particulate preparation. The response of cells was sensitive to cycloheximide. |
| fpp-sterol-series | PMID:3307781; Indexed abstract, substrate, cofactor comparison, products and closing sentence. | supports | FPP yielded squalene, epoxide and lanosterol in microsomes. The authors report no direct inhibition of activity by lanosterol or ergosterol in that assay. The assay does not test regulated loss of Erg1 protein. |
| epoxide-nucleotides | PMID:8358382; pp. 349–351, standard assay, Figs. 1 and 4, Table I. | supports | The authors measured conversion of added squalene. The NADPH-alone row lists 1 mM, while the standard Methods list 3 mM. The combined rows do not repeat the concentrations. NADH with FAD gave very little activity. |
| fraction-rescue | PMID:9450962; Retained PMC text, Tables 2 and 3, Results following Table 3 and Discussion on reductase. | supports | Only the combined W303 [pAF22] particles and KLN microsomes restored activity in the complementation comparison. The Discussion calls the donor wild type. Table 3 and the corresponding Results identify an overproducer. No electron carrier was isolated. |
| erg1-endogenous-chase | PMID:23898401; Figs. 1B–C and 3, pp. 3–7, strain and SILAC methods on p. 13. | supports | The SILAC analysis measured steady-state abundance in BY4742 derivatives. The chase measured endogenous protein turnover. Deleting DOA10, UBC7 or UBC6 impaired the loss of Erg1. |
| erg1-feedback | PMID:23898401; Figs. 3B–H, legend and Results on pp. 5–7. | supports | Sterol synthesis perturbations altered turnover. The authors favor lanosterol as the signal. The graph labels this assignment as predicted and makes no assertion of direct binding. |
| erg1-lipid-response | PMID:36368908; Figs. 2A–D and 3C, F, pp. 4–6. Discussion on p. 11 and strain methods on p. 14. | supports | In W303-derived ole1-20 cells the accelerated loss of Erg1 depended on Doa10 and Ubc7. Loss of Ubc6 did not stabilize Erg1. The tagged proteins and the differential solubilization data address distinct questions. |
| reference-doa10 | UniProtKB:P40318; UniProtKB 2026_04, results[0], gene, locus, organism, SGD, function and comments[5]. | supports | SSM4 and DOA10 denote YIL030C. The reviewed reference assigns the E3 to the ER membrane. |
| reference-ubc7 | UniProtKB:Q02159; UniProtKB 2026_04, results[1], gene, locus, organism, SGD, function and comments[5]. | supports | The reviewed entry links Ubc7 to YMR022W. Its curated location note describes anchoring through Cue1. |
| reference-ubc6 | UniProtKB:P33296; UniProtKB 2026_04, results[2], gene, locus, organism, SGD, function and comments[4]. | supports | The reviewed entry links Ubc6 to YER100W and reports the ER membrane location with experimental evidence. |
| foresti-strains | DOI:10.7554/eLife.00953.013; Supplementary file 1A, A4:B7, A10:B11, A14:B15, A17:B17 and A19:B19. | supports | The table lists multiple backgrounds. The lys2Δ0 strains yPC5447, yPC5448 and yPC5928 carry the DOA10, UBC6 and UBC7 disruptions, respectively. Other rows list disruptions in different backgrounds. The table does not assign each strain to an immunoblot lane. |

## Limits And Additional Notes

- The curator performed this self-review. It carries no independent or human sign-off.
- The 1983 differential pellets do not establish mitochondrial Erg1 localization. Oxygen Km belongs to the crude particulate system, and its chromatography does not identify the product stereochemistry independently.
- The 1987 report was inspected as an author abstract. The full paper was not obtained and its coupled FPP assay cannot identify the immediate donor.
- The 1998 ER/lipid comparison and biochemical activity in a different LK2G12 preparation have distinct fractionation and strain contexts.
- The cited CPR and CYB5 experiments leave the identities and molecular stoichiometry behind the formal H2A/A pair unresolved.
- The washed microsomal activity response to FAD does not measure protein-bound flavin or the molecular identity and stoichiometry of the immediate electron donor.
- The 1998 evidence comes from retained article text, tables and figure captions. The figure images were not used for the new claims. Table 3 and the Results take precedence over conflicting wording in the Discussion.
- The yeast backgrounds and endpoints differ across studies. The Ubc6 results do not establish that a single variable caused the difference. Lanosterol as the feedback signal and individual FAD occupancy remain predictions.
- The complementation assay used W303 [pAF22] lipid particles and KLN microsomes. The wild-type description in the discussion does not match the strain label in Table 3.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T112621Z-yeast-erg1-turnover-and-oxygen
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of epoxysqualene biosynthesis
started_at: '2026-12-18T11:26:14.991885Z'
finished_at: '2026-12-18T11:26:21.790853Z'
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
summary: Yeast Erg9 connects FPP to squalene through presqualene diphosphate. Oxygen
  exposure altered recovered epoxidase activity. Doa10 and Ubc7 promoted Erg1 turnover
  in both cellular studies. The Ubc6 effect depended on the comparison. The immediate
  redox partner is unresolved.
source:
  git_revision: 20a177d263f1bd5ffc66de9f7e24ea7ffd8b4f0c
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1b6c475515b490d015093509f9ffa311fc52b427a0bfe7ddab5ac8705c9eaf69
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bd41ecbd195143d3960e11d95c8009ce35f54eba09aed7656cb0f85dd4764890
    role: context
  - path: data/pathways/epoxysqualene-biosynthesis.yaml
    sha256: 4d1a112b2c6f0aa9e05f2700a50e3822a20eecc122ef770063f7d4765673d13c
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-and-putida-application.json
    sha256: df425ceed74ac4509cb6a15bfda7fbc1ffad543f048a7fa94004bafb54257d5f
    role: context
  - path: reviews/structured/20261215T214147Z-epoxysqualene-yeast-erg1-flavin-occupancy/review.yaml
    sha256: 0583a0bd4416b213e6eafbfb22ee6f4954bab567a610d6a4e043af3a34984704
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
- target_id: gomodel:YeastPathways_PWY-5670-1
  path: data/pathways/epoxysqualene-biosynthesis.yaml
  label: epoxysqualene biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5670-1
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
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7209.77s (2:00:09)
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/epoxysqualene-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: supports
  snapshot_sha256: 4d1a112b2c6f0aa9e05f2700a50e3822a20eecc122ef770063f7d4765673d13c
  summary: The record has 37 top-level edges and 27 references. Oxygen exposure affected
    measured epoxidase activity. Protein chases distinguish Doa10 and Ubc7 effects
    from the conditional Ubc6 result. The predicted lanosterol response does not identify
    the immediate electron donor.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-epoxysqualene-yeast-erg1-flavin-occupancy/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: context_only
  snapshot_sha256: 0583a0bd4416b213e6eafbfb22ee6f4954bab567a610d6a4e043af3a34984704
  summary: Retain the electron-donor finding. The assays distinguish NADPH-supported
    microsomal activity, the response to added FAD and changes in the amount of Erg1.
    They do not identify the physiological donor.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-5670-1
  locator: .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-output-checks.json
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-and-putida-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: supports
  snapshot_sha256: df425ceed74ac4509cb6a15bfda7fbc1ffad543f048a7fa94004bafb54257d5f
  summary: The reaction series distinguishes condensation, reduction and epoxidation.
    Fraction mixing restored activity using particles from an Erg1 overproducer. The
    oxygen exposure and protein turnover experiments have separate readouts.
- evidence_id: lk2g12-particulate
  kind: primary_source
  reference: PMID:6348021 https://pmc.ncbi.nlm.nih.gov/articles/PMC217714/
  locator: Printed pp. 488–492, especially Figs. 2 and 3 and Tables 1 and 2. All five
    original scan images visually inspected.
  support: supports
  snapshot_sha256: d0a3f508f82d2f1b366cd86b43b82b8863e59a33f3e49e7a5c9be60e812b3d76
  summary: LK2G12 total particulate converted endogenous labeled squalene to 2,3-oxidosqualene
    without added squalene. Fig. 3 gives an apparent oxygen Km of 0.38% by volume;
    competing particulate oxygen use limits attribution. Table 1 recovered activity
    in the operational 15,000 and 100,000 × g pellets under both conditions. No localized
    mitochondrial Erg1 protein or donor identity follows.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: coupled-fpp
  kind: primary_source
  reference: PMID:3307781 https://pubmed.ncbi.nlm.nih.gov/3307781/
  locator: Original NLM author abstract only, single-record E-utilities XML.
  support: supports
  snapshot_sha256: 686a2ffca089de1e9bc7c025dc5e7da29f8e1c7c8577c3e92edce87c018ed92e
  summary: The microsomal route starting with labeled farnesyl diphosphate yielded
    squalene, epoxide and lanosterol with NADPH preferred to NADH. This coupled readout
    has a different scope from a squalene-substrate assay.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cpr-complementation
  kind: primary_source
  reference: PMID:9661017 https://pmc.ncbi.nlm.nih.gov/articles/PMC105679/
  locator: Original full article, Methods and Tables 2 and 4 and Fig. 4.
  support: context_only
  snapshot_sha256: 1b6d7c7647765fdf011c7773bcb84079c988a6e8152aced39dab25877ae94008
  summary: JL20 compared with JL20D and the CPR, CYP51 and fusion transformants. Whole-cell
    ergosterol and cell-free [2-14C]mevalonate incorporation into ergosterol cover
    several enzymes. The separate microsomal substrate assay isolates CYP51 demethylation.
    The authors infer complementation of several monooxygenases; the measurements
    leave the Erg1 donor assignment open.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-cyp51
  kind: primary_source
  reference: PMID:10622712 https://doi.org/10.1016/S0014-5793(99)01548-3
  locator: Original publisher PDF, pp. 284–287, §§2.4–2.6, 3.2 and Fig. 3.
  support: context_only
  snapshot_sha256: 5bc1c1af094d934d7db21d6afcfaa8108c19d4a063747330e8c89df999772a2b
  summary: Purified yeast redox proteins supported 14-demethylation of 24-methylene-24,25-dihydrolanosterol
    by Candida albicans CYP51. Erg1 and squalene lay outside the reconstitution.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cellular-pools
  kind: primary_source
  reference: PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/
  locator: Original PMC full article, strains and media, neutral lipid analysis and
    Fig. 5B.
  support: context_only
  snapshot_sha256: 16c3f44550473a286ac81537c078848f808ad1f4dcf4184f0a30d827b4744322
  summary: S. cerevisiae CYB5/NCR1 genetics changes squalene, lanosterol and ergosterol
    pools. The double mutant has less squalene than wild type or either single mutant.
    The cellular pool comparison cannot distinguish Erg9 synthesis, Erg1 utilization
    or compensatory sterol regulation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: erg1-fad-table
  kind: primary_source
  reference: PMID:8358382
  locator: Printed p. 350, Table I, yeast microsomal activity by added cofactor, and
    p. 351, Discussion of the proposed tightly bound FAD.
  support: supports
  snapshot_sha256: 490ba689cf321346be174df752147ec1839897dead380b4e0124b1c9d9bd2e4c
  summary: The washed yeast microsomes produced 2,3-oxidosqualene at 21.06 pmol/mg/min
    with NADPH alone and 27.64 with NADPH plus FAD (76.2% and 100% of the standard
    assay). FAD alone gave 0.54, and no added cofactor gave 0.23 pmol/mg/min. The
    authors proposed tight FAD binding to explain activity without added FAD. They
    assayed microsomal turnover and did not measure flavin occupancy on isolated Erg1.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: erg1-fad-inference
  kind: database
  reference: UniProtKB:P32476
  locator: Reviewed COFACTOR comment, FAD, provenance ECO:0000250 and Q14534.
  support: supports
  snapshot_sha256: d6d9440506d919bffbc3d029936b6176c02467cade355e7a2f63984e2ba3ba8f
  summary: The reviewed yeast entry assigns FAD (CHEBI:57692) by sequence similarity
    (ECO:0000250) to human Q14534.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: erg9-label-accounting
  kind: primary_source
  reference: PMID:8157649
  locator: p. 11202, Scheme 1 and both initial velocity assays. Table I and Discussion,
    p. 11207.
  snapshot_sha256: b057da22221eefb1aaed7d75b403bd02c85ac4cb8b405f7fdd0263943ff12db0
  support: supports
  summary: Tritium release reports formation of presqualene diphosphate. Label in
    separated squalene reports the overall reaction. The assays have different NADPH
    responses and do not directly measure net proton uptake.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: erg9-condensation
  kind: database
  reference: RHEA:22672
  locator: RHEA:22673, equation, 22672_L and 22672_R.
  snapshot_sha256: 913b84d7b7489f975e46b40c7c66f3cb9120718475b775eb647a2123c08ea1cb
  support: supports
  summary: Two farnesyl diphosphates supply presqualene diphosphate and diphosphate.
    The balanced ionic equation lacks a separate proton product. The radiochemical
    paper shows H+ release in its first step.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: erg9-reduction
  kind: database
  reference: RHEA:22232
  locator: RHEA:22233, equation, 22232_L and 22232_R.
  snapshot_sha256: 913b84d7b7489f975e46b40c7c66f3cb9120718475b775eb647a2123c08ea1cb
  support: supports
  summary: The second step consumes the same presqualene diphosphate, NADPH and a
    proton. Both Rhea equations balance in the selected ionic forms.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: oxygen-exposure
  kind: primary_source
  reference: PMID:6348021
  locator: Printed pp. 488–491, LK2G12 preparation, Figs. 1–3 and Tables 1–2.
  snapshot_sha256: d0a3f508f82d2f1b366cd86b43b82b8863e59a33f3e49e7a5c9be60e812b3d76
  support: supports
  summary: The authors exposed cells to different gases and measured recovered activity.
    A different assay varied oxygen in the particulate preparation. The response of
    cells was sensitive to cycloheximide.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: fpp-sterol-series
  kind: primary_source
  reference: PMID:3307781
  locator: Indexed abstract, substrate, cofactor comparison, products and closing
    sentence.
  snapshot_sha256: 686a2ffca089de1e9bc7c025dc5e7da29f8e1c7c8577c3e92edce87c018ed92e
  support: supports
  summary: FPP yielded squalene, epoxide and lanosterol in microsomes. The authors
    report no direct inhibition of activity by lanosterol or ergosterol in that assay.
    The assay does not test regulated loss of Erg1 protein.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: epoxide-nucleotides
  kind: primary_source
  reference: PMID:8358382
  locator: pp. 349–351, standard assay, Figs. 1 and 4, Table I.
  snapshot_sha256: 490ba689cf321346be174df752147ec1839897dead380b4e0124b1c9d9bd2e4c
  support: supports
  summary: The authors measured conversion of added squalene. The NADPH-alone row
    lists 1 mM, while the standard Methods list 3 mM. The combined rows do not repeat
    the concentrations. NADH with FAD gave very little activity.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: fraction-rescue
  kind: primary_source
  reference: PMID:9450962
  locator: Retained PMC text, Tables 2 and 3, Results following Table 3 and Discussion
    on reductase.
  snapshot_sha256: efa9ad9527c0ada6ae2825c7758bd25bf21c03fdb005359960cd2597e337c3c4
  support: supports
  summary: Only the combined W303 [pAF22] particles and KLN microsomes restored activity
    in the complementation comparison. The Discussion calls the donor wild type. Table
    3 and the corresponding Results identify an overproducer. No electron carrier
    was isolated.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: erg1-endogenous-chase
  kind: primary_source
  reference: PMID:23898401
  locator: Figs. 1B–C and 3, pp. 3–7, strain and SILAC methods on p. 13.
  snapshot_sha256: ba9cfe3a0efec559fff78cf73135822872ab8dccf8987393baad2ad792ed1195
  support: supports
  summary: The SILAC analysis measured steady-state abundance in BY4742 derivatives.
    The chase measured endogenous protein turnover. Deleting DOA10, UBC7 or UBC6 impaired
    the loss of Erg1.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: erg1-feedback
  kind: primary_source
  reference: PMID:23898401
  locator: Figs. 3B–H, legend and Results on pp. 5–7.
  snapshot_sha256: ba9cfe3a0efec559fff78cf73135822872ab8dccf8987393baad2ad792ed1195
  support: supports
  summary: Sterol synthesis perturbations altered turnover. The authors favor lanosterol
    as the signal. The graph labels this assignment as predicted and makes no assertion
    of direct binding.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: erg1-lipid-response
  kind: primary_source
  reference: PMID:36368908
  locator: Figs. 2A–D and 3C, F, pp. 4–6. Discussion on p. 11 and strain methods on
    p. 14.
  snapshot_sha256: 3fae03cf089de56f3472ef7e4ba26f74f6a31a2cb4393d7199f3c3a9ffb0bc2c
  support: supports
  summary: In W303-derived ole1-20 cells the accelerated loss of Erg1 depended on
    Doa10 and Ubc7. Loss of Ubc6 did not stabilize Erg1. The tagged proteins and the
    differential solubilization data address distinct questions.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: reference-doa10
  kind: database
  reference: UniProtKB:P40318
  locator: UniProtKB 2026_04, results[0], gene, locus, organism, SGD, function and
    comments[5].
  snapshot_sha256: c4906a5ce5df4891fa85569f588bd469091c4ebae2c7b72d513fda8932397e1f
  support: supports
  summary: SSM4 and DOA10 denote YIL030C. The reviewed reference assigns the E3 to
    the ER membrane.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: reference-ubc7
  kind: database
  reference: UniProtKB:Q02159
  locator: UniProtKB 2026_04, results[1], gene, locus, organism, SGD, function and
    comments[5].
  snapshot_sha256: c4906a5ce5df4891fa85569f588bd469091c4ebae2c7b72d513fda8932397e1f
  support: supports
  summary: The reviewed entry links Ubc7 to YMR022W. Its curated location note describes
    anchoring through Cue1.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: reference-ubc6
  kind: database
  reference: UniProtKB:P33296
  locator: UniProtKB 2026_04, results[2], gene, locus, organism, SGD, function and
    comments[4].
  snapshot_sha256: c4906a5ce5df4891fa85569f588bd469091c4ebae2c7b72d513fda8932397e1f
  support: supports
  summary: The reviewed entry links Ubc6 to YER100W and reports the ER membrane location
    with experimental evidence.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: foresti-strains
  kind: primary_source
  reference: DOI:10.7554/eLife.00953.013
  locator: Supplementary file 1A, A4:B7, A10:B11, A14:B15, A17:B17 and A19:B19.
  snapshot_sha256: 8b088fa4ddaf5821eb7f9b0b4e3c1c88bd0b678dc38adab18111604cd5a39800
  support: supports
  summary: The table lists multiple backgrounds. The lys2Δ0 strains yPC5447, yPC5448
    and yPC5928 carry the DOA10, UBC6 and UBC7 disruptions, respectively. Other rows
    list disruptions in different backgrounds. The table does not assign each strain
    to an immunoblot lane.
  accessed_at: '2026-12-18T11:26:21.790853Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast Erg9 connects FPP to squalene through presqualene diphosphate. Oxygen
    exposure altered recovered epoxidase activity. Doa10 and Ubc7 promoted Erg1 turnover
    in both cellular studies. The Ubc6 effect depended on the comparison. The immediate
    redox partner is unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - native
  - erg9-label-accounting
  - erg9-condensation
  - erg9-reduction
  - oxygen-exposure
  - fpp-sterol-series
  - epoxide-nucleotides
  - fraction-rescue
  - erg1-endogenous-chase
  - erg1-feedback
  - erg1-lipid-response
  - reference-doa10
  - reference-ubc7
  - reference-ubc6
  - foresti-strains
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The reaction series distinguishes condensation, reduction and epoxidation.
    Fraction mixing restored activity using particles from an Erg1 overproducer. The
    oxygen exposure and protein turnover experiments have separate readouts. The S288C
    accessions identify the E3 and two E2 proteins. The evidence distinguishes their
    locations and the endogenous protein chases from the tagged preparations. Sterol
    perturbations support a feedback model without establishing direct ligand binding.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - native
  - erg9-label-accounting
  - erg9-condensation
  - erg9-reduction
  - oxygen-exposure
  - fpp-sterol-series
  - epoxide-nucleotides
  - fraction-rescue
  - erg1-endogenous-chase
  - erg1-feedback
  - erg1-lipid-response
  - reference-doa10
  - reference-ubc7
  - reference-ubc6
  - foresti-strains
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the electron-donor finding. The assays distinguish NADPH-supported
    microsomal activity, the response to added FAD and changes in the amount of Erg1.
    They do not identify the physiological donor.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - native
  - erg9-label-accounting
  - erg9-condensation
  - erg9-reduction
  - oxygen-exposure
  - fpp-sterol-series
  - epoxide-nucleotides
  - fraction-rescue
  - erg1-endogenous-chase
  - erg1-feedback
  - erg1-lipid-response
  - reference-doa10
  - reference-ubc7
  - reference-ubc6
  - foresti-strains
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - projection
findings:
- finding_id: erg1-redox-partner
  issue_key: epoxysqualene-yeast-20261212-erg1-donor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The immediate donor of electrons to yeast Erg1 remains unidentified
  description: The mixed-fraction assay restores epoxidation using W303 [pAF22] lipid
    particles and KLN microsomes. The nucleotide and FAD comparisons measure fraction
    activity. The oxygen and turnover studies demonstrate changes in activity or protein
    abundance. None establishes the molecular donor or the corresponding electron-transfer
    stoichiometry.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  field_paths:
  - description
  - mechanistic_edges[id=edge-010]
  - mechanistic_edges[id=edge-022]
  - mechanistic_edges[id=edge-011]
  evidence_ids:
  - native
  - lk2g12-particulate
  - coupled-fpp
  - cpr-complementation
  - purified-cyp51
  - cellular-pools
  - erg1-fad-table
  - erg1-fad-inference
  - predecessor
  - source-bindings
  - epoxide-nucleotides
  - fraction-rescue
  - fpp-sterol-series
  - erg1-endogenous-chase
  - erg1-lipid-response
  - erg1-feedback
  normalization_reason: The activity and cofactor comparisons concern different assay
    substrates. The strong positive measurements of Erg1 activity and of CYP51 electron
    transfer in their respective preparations do not justify a new yeast donor protein
    edge.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101350Z-epoxysqualene-yeast-causal-graph
    finding_id: erg1-redox-partner
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-epoxysqualene-yeast-redox-genetics
    finding_id: erg1-redox-partner
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-epoxysqualene-yeast-erg1-flavin-occupancy
    finding_id: erg1-redox-partner
  disposition_reason: Keep the immediate donor open. The new degradation and localization
    evidence does not determine which carrier supplies reducing equivalents during
    epoxidation.
actions:
- action_id: resolve-erg1-redox-partner
  description: Retain generic donor and acceptor equivalents until matched evidence
    identifies a redox partner during direct yeast squalene epoxidation. Keep sterol
    pools and protein abundance distinct from catalytic turnover.
  finding_ids:
  - erg1-redox-partner
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, construct, donor redox states, coefficients and assay
    conditions against inspected primary evidence.
  - Regenerate projections, pass required checks and save a successor scientific assessment
    preserving this review.
limitations:
- The curator performed this self-review. It carries no independent or human sign-off.
- The 1983 differential pellets do not establish mitochondrial Erg1 localization.
  Oxygen Km belongs to the crude particulate system, and its chromatography does not
  identify the product stereochemistry independently.
- The 1987 report was inspected as an author abstract. The full paper was not obtained
  and its coupled FPP assay cannot identify the immediate donor.
- The 1998 ER/lipid comparison and biochemical activity in a different LK2G12 preparation
  have distinct fractionation and strain contexts.
- The cited CPR and CYB5 experiments leave the identities and molecular stoichiometry
  behind the formal H2A/A pair unresolved.
- The washed microsomal activity response to FAD does not measure protein-bound flavin
  or the molecular identity and stoichiometry of the immediate electron donor.
- The 1998 evidence comes from retained article text, tables and figure captions.
  The figure images were not used for the new claims. Table 3 and the Results take
  precedence over conflicting wording in the Discussion.
- The yeast backgrounds and endpoints differ across studies. The Ubc6 results do not
  establish that a single variable caused the difference. Lanosterol as the feedback
  signal and individual FAD occupancy remain predictions.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-epoxysqualene-yeast-erg1-flavin-occupancy
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The complementation assay used W303 [pAF22] lipid particles and KLN microsomes.
  The wild-type description in the discussion does not match the strain label in Table
  3.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
