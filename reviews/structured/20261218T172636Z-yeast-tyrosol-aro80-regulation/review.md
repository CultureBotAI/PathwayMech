# Scientific successor review of L-tyrosine degradation III

- Review: 20261218T172636Z-yeast-tyrosol-aro80-regulation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T17:26:32.294836Z
- Finished UTC: 2026-12-18T17:26:36.076464Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast converted labeled tyrosine to tyrosol. Aro80 supports expression of ARO9 and ARO10 and extracellular tyrosol accumulation under ammonium limitation. The two amino acceptor assignments remain supported. The individual Pdc and reductase assignments remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 138db67ca04c95691eadfdd685bfb0d3f688265a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4108 | data/pathways/l-tyrosine-degradation-iii.yaml | maintained | L-tyrosine degradation III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/kgx | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4108 | 8448 passed, 3 skipped, 22 warnings in 7355.26s (2:02:35) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4108 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

Yeast converted labeled tyrosine to tyrosol. Aro80 supports expression of ARO9 and ARO10 and extracellular tyrosol accumulation under ammonium limitation. The two amino acceptor assignments remain supported. The individual Pdc and reductase assignments remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

Tryptophol induced both genes in an ARO80-dependent response. Tyrosol did not give comparable induction. The tagged localization and promoter assays are distinct from the transcript measurements and whole-cell tracer readouts. The gene and protein cross-references preserve separate molecular endpoints. The directional Rhea equations specify the balanced chemistry. The new evidence keeps the substrate assay, reporter, amino donor and extracellular alcohol measurements separate.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-4108.

Retain the resolved amino acceptor finding and the two open isozyme findings. Aro10 activity and Aro80-dependent regulation do not isolate individual Pdc proteins or assign the terminal tyrosol production to a specific reductase.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### aminotransferase: Verify exact aromatic aminotransferase substrate pairs

major / resolved / confirmed; issue key: tyrosine-20261212-aminotransferase.

Original 1982 and 1998 assays support tyrosine transamination with 2-oxoglutarate by native aminotransferase I and with pyruvate by native aminotransferase II. The molecular assignments come from independent mutant genetics and cloned S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate under the tested conditions. The generic annotation remains attributed. The ARO9 assignment is consistent with the native fraction and the genetic results. The S288C identifiers connect the transcriptional target and protein. The induced fraction used tyrosine and pyruvate. The reporter and rescue experiments with tryptophan address regulation and leave this substrate assignment grounded in the original tyrosine assay.

Disposition: The ARO9 assignment is consistent with the native fraction and the genetic results. The S288C identifiers connect the transcriptional target and protein. The induced fraction used tyrosine and pyruvate. The reporter and rescue experiments with tryptophan address regulation and leave this substrate assignment grounded in the original tyrosine assay.

### pdc-decarboxylase: Individual Pdc substrate assignments remain unresolved for 4-hydroxyphenylpyruvate

major / open / confirmed; issue key: tyrosine-20261212-pdc-decarboxylase.

The strain 5 preparation released carbon dioxide from 4-hydroxyphenylpyruvate. IME677 made tyrosol with ScPDC1, but the separate extract comparison used other substrates. The recombinant Aro10 assay and new whole-cell tracer results cannot isolate direct turnover by Pdc1, Pdc5 or Pdc6.

### aldehyde-reductase: NADH-linked aldehyde reduction is demonstrated at preparation level and the contributions of the five ADH isozymes remain open

major / open / confirmed; issue key: tyrosine-20261212-aldehyde-reductase.

The strain 5 extract and crystalline yeast preparation support NADH oxidation with the aldehyde. The tracer experiments establish the alcohol endpoint. They cannot partition reduction across five yeast alcohol dehydrogenases, specify mitochondrial access or identify the aldehyde from the acid standard.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Retain the resolved pair-specific Aro8 and Aro9 findings and their strain and acceptor qualifiers.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-pdc-decarboxylase

Identify primary para-hydroxyphenylpyruvate assays with a sequence-identified Pdc1, Pdc5 or Pdc6, and check the reaction products and exact enzyme preparation.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-aldehyde-reductase

Seek individually identified yeast ADH preparations measuring forward 4-hydroxyphenylacetaldehyde reduction, tyrosol output and coenzyme use. Keep any native mitochondrial contribution contingent on substrate access.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-tyrosine-degradation-iii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 130 top-level edges and 35 references. Tryptophol induced both genes in an ARO80-dependent response. Tyrosol did not give comparable induction. The tagged localization and promoter assays are distinct from the transcript measurements and whole-cell tracer readouts. |
| predecessor | reviews/structured/20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the resolved amino acceptor finding and the two open isozyme findings. Aro10 activity and Aro80-dependent regulation do not isolate individual Pdc proteins or assign the terminal tyrosol production to a specific reductase. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4108; .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-aromatic-regulation-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Tryptophol induced both genes in an ARO80-dependent response. Tyrosol did not give comparable induction. The tagged localization and promoter assays are distinct from the transcript measurements and whole-cell tracer readouts. |
| tyrosine-kradolfer | PMID:6763508 https://link.springer.com/content/pdf/10.1007/BF00415010.pdf; Original publisher PDF pp. 242–247, strain and cell-extract preparation, transaminase assays, chromatographic separation, Fig. 3A–D and Table 3 including both acceptor footnotes. Figure 3 and Table 3 pixels read. | supports | Wild-type X2180-series extracts were separated by DEAE chromatography. Constitutive peak I yielded apparent Km values for tryptophan and tyrosine of 6 and 0.3 mM with 0.75 mM 2-oxoglutarate. Induced peak II yielded 0.4 mM for tryptophan with 0.2 mM phenylpyruvate. Fig. 3D shows tyrosine turnover with pyruvate in the second peak after growth on phenylalanine. This peak had no detected 2-oxoglutarate turnover. The enzyme names were biochemical assignments before molecular cloning. |
| tyrosine-urrestarazu | PMID:9491082 https://link.springer.com/content/pdf/10.1007/s004380050643.pdf; Original publisher PDF pp. 231–234, preparation, assay readouts, Tables 1–4, genotype and growth conditions. Tables 2 and 4 pixels read. | supports | Cell-free native extracts were desalted and assayed at 30 °C. Table 2 identifies 3962c-derived aro8 mutants MG3100 and MG3101 separately from isogenic wild-type comparator Σ1278b. Tryptophan/2-oxoglutarate activity was strongly reduced in both mutants, with radioactive indolepyruvate measured. Table 4 associates tyrosine/2-oxoglutarate product formation with ARO8 and induced tryptophan/phenylpyruvate activity with ARO9 in tetrad 30151. |
| tyrosine-iraqui | PMID:9491083 https://link.springer.com/content/pdf/10.1007/s004380050644.pdf; Original publisher PDF pp. 239–243, plasmid construction, cloning/sequence, complementation and Table 2. Table 2 pixels read. | supports | S288C YCp50 genomic-library transformants T451 and T458 complemented 26704c (aro8-2 aro9-1 ura3). After growth on urea plus tryptophan, Trp/phenylpyruvate activity was 158, 1, 11 and 166 nmol/min/mg in Σ1278b, 26704c, T451 and T458, respectively. The genomic-library donor is distinct from the Σ1278b fragments used for the independent sequencing work. There is no tyrosine/pyruvate measurement in the T458 assay. |
| strain5-ketoacid | PMID:13546168; Printed pp. 210 and 215–216, strain, aromatic ketoacid, Figure 5 and caption. | supports | The strain 5 extract released CO₂ on addition of 4-hydroxyphenylpyruvate. This experiment did not identify the PDC isozyme. |
| strain5-aldehyde | PMID:13546168; Printed pp. 214–215, coupled tyrosine balance and isolation of the aromatic aldehyde derivative. | supports | The extract formed glutamate, carbon dioxide and aldehyde from tyrosine with 2-oxoglutarate. A separate isolation produced a crystalline 2,4-dinitrophenylhydrazone of the aromatic aldehyde. |
| strain5-nadh | PMID:13546168; Printed pp. 215–217, aldehyde reduction, Table 6, Figure 6 and caption. | supports | The aldehyde lowered reduced DPN absorbance in extract. Washed cells had residual aldehyde in the ether-extractable phenol measurement. The paper reports a reverse reaction with oxidized DPN in extract. |
| purified-carboxylase | PMID:13856344; Printed p. 571, Table 4, rows 7 and 8, and footnote. | supports | The purified preparation gave zero measured CO₂ in the lower-protein, shorter assay. It yielded 4.8 µmol CO₂ in the higher-protein, longer assay. No aldehyde recovery was reported for these rows. |
| crystalline-adh | PMID:13856344; Printed pp. 568–569, 572 and 575, Figure 3 filled triangles, accompanying text and reverse test. | supports | Commercial crystalline yeast alcohol dehydrogenase showed aldehyde-dependent NADH oxidation. The reverse tyrosol test was negative under the reported conditions. The source did not identify a specific yeast ADH gene. |
| ime677-tyrosol | PMID:34584841; Article XML p0145 and p0210; Table 1, Figure 6A.II and Table 6, pOH2PE yield. | supports | IME677 accumulated 0.15 mM extracellular tyrosol. It expressed ScPDC1 in a CEN.PK-derived strain lacking all four chromosomal decarboxylase genes tested. Neither of the two bacterial replacements yielded detectable tyrosol in the reported bioreactor comparison. |
| ime667-extract | PMID:34584841; Table 1, IME667 and IME677; Methods p0155 and Figure 4. | supports | The distinct extract comparison tested IME667 with pyruvate and phenylpyruvate. Exact 4-hydroxyphenylpyruvate turnover by purified ScPdc1 was outside that assay. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |
| aro80-identity | UniProtKB:Q04052; Version 176, results[0], genes, organism, sequence, GeneID and SGD links and comments[0–1]. | supports | Reviewed Q04052 maps to YDR421W in S288C. Its nuclear annotation agrees with microscopy of a separate fusion. |
| aro9-gene | Entrez:856539; Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry. | supports | The transcriptional target ARO9 maps to YHR137W and SGD S000001179. |
| aro10-gene | Entrez:851987; Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry. | supports | The transcriptional target ARO10 maps to YDR380W and SGD S000002788. |
| aro9-reaction | UniProtKB:P38840; Version 182, genes[0], GeneID in cross-reference 16 (zero-based) and comments[1].reaction. | supports | The S288C protein maps to ARO9. Its generic RHEA:17533 assignment does not establish 2-oxoglutarate use in the native inducible fraction. |
| aro10-reaction | UniProtKB:Q06408; Version 195, genes[0], GeneID in cross-reference 15 (zero-based) and comments[6].reaction. | supports | The reference protein maps to ARO10. The RHEA:18697 assignment specifies an aldehyde and carbon dioxide as the products. The recombinant assay provides the substrate test. |
| recombinant-aro10 | PMID:21501384; Purification and activity assay methods and Table 1, 4-hydroxyphenylpyruvate row. | supports | Recombinant ScPPDC-His turned over the aromatic keto acid in the coupled assay. The tagged Aro10 result gives no individual Pdc substrate assignment. The coupling enzyme cannot identify the native reductase. |
| aro80-loss-and-rescue | PMID:10207060; PMC84129, Table 5 and Figs. 5 and 6. Compare 23346c, 30701a, 30312d and the complemented extract. | supports | The ARO9 reporter and both transcript responses depended on ARO80 in the tryptophan comparison. Complementation restored much of the extract activity with tryptophan and phenylpyruvate. Growth on tyrosine as nitrogen source and alcohol formation are separate phenotypes. |
| aro80-tags | PMID:23651256; Lee and Hahn, Figs. 1C–E, 6A–B and 7A–B, Table 1 and methods, pp. 1122, 1128–1129 and 1132. | supports | EGFP–Aro80 remained nuclear. HA chromatin immunoprecipitation covered both promoters. TAP RNA measurements covered both genes, with promoter occupancy tested at ARO9 and a control. Tryptophan induction occurred under different nitrogen conditions. |
| aromatic-regulation | PMID:16618799; PMC1472474, Table 1, Figs. 4A–B and 5C–G, Methods and Results on nitrogen and density. | supports | High ammonium reduced the tyrosol signal. In low ammonium the aro80 mutant retained a weaker signal than wild type. Tryptophol induced both ARO9 and ARO10 in an ARO80-dependent response. The promoter replacement and panel F concern ARO9. |
| carbon-to-alcohol | PMID:16618799; PMC1472474, Figs. 3C and 5A. Strain, thin-layer chromatography and HPLC methods. | supports | The labeled tyrosine experiment identified extracellular tyrosol by comparison with a standard. The double mutant received supplemental tyrosine and phenylalanine. The proline time course used a separate HPLC readout. |
| red-fruit-carbon | PMID:34891088; Gallardo-Fernández et al., sections 2.1–2.5, Tables 1B and 2B, Figs. 1B, 2B and 4B. | supports | The authors reported labeled tyrosol in Red Fruit yeast after adding ring-labeled tyrosine. The printed mass difference is 0.99515. The 4-HPAA standard is the acid, so it cannot establish the aldehyde step. |

## Limits And Additional Notes

- The 1958 strain 5 and the 2021 CEN.PK-derived strains have distinct provenance from the S288C reference entries.
- The 1958 phenol assay counts residual aldehyde. The 1960 crystalline preparation has unspecified isozyme composition and its absorbance assay follows NADH. The two reports distinguish reverse activity by preparation.
- The 2021 Pdc1-complemented culture supports whole-cell tyrosol production in an engineered glucose-grown system. Its separate extract assay tested pyruvate and unsubstituted phenylpyruvate.
- The historical carboxylase preparation did not identify a PDC gene or report an aldehyde recovery for its aromatic ketoacid assay. The native contributions of the modeled isozymes and the mitochondrial connections remain unresolved.
- The S288C database entries identify the reference genes and proteins. The transcription, localization and tracer studies used different strains and constructs. The assays reviewed here do not establish direct ligand binding to Aro80.
- Supplemental tyrosine could dilute the double-mutant tracer. The Red Fruit assignments follow the published tables and figures. The tabulated mass shift is inconsistent with a single carbon-13 substitution and the raw spectra were not independently reanalyzed.
- This scientific self-review carries no independent or human approval.
- The isotope and expression studies establish distinct parts of the pathway. Individual decarboxylase and reductase predictions retain their original status.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T172636Z-yeast-tyrosol-aro80-regulation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-tyrosine degradation III
started_at: '2026-12-18T17:26:32.294836Z'
finished_at: '2026-12-18T17:26:36.076464Z'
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
summary: Yeast converted labeled tyrosine to tyrosol. Aro80 supports expression of
  ARO9 and ARO10 and extracellular tyrosol accumulation under ammonium limitation.
  The two amino acceptor assignments remain supported. The individual Pdc and reductase
  assignments remain open.
source:
  git_revision: 138db67ca04c95691eadfdd685bfb0d3f688265a
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5a2e953137087cce7962f7d4b6920483eb8bf379109ddcb1ccc310796fc0cd1b
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d0613012a385e1c61d7122e4e7bc90c87d6c7ed71fd4a7c1abfc67e6b8e5c6e9
    role: context
  - path: data/pathways/l-tyrosine-degradation-iii.yaml
    sha256: 2bb659a8a13490b507a1527be62a1f7a86234eba8122ceaf5bf22d650a44d3a9
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-aromatic-regulation-application.json
    sha256: 7b3b90b08eea60da22651fd27838748cfabe5cdb3741f436d3f55df151f876ff
    role: context
  - path: reviews/structured/20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels/review.yaml
    sha256: 42cffd166be1b756f26eb10c118b8580fe2a74eb417cbfd7e79b3e444be6f174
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
- target_id: gomodel:YeastPathways_PWY3O-4108
  path: data/pathways/l-tyrosine-degradation-iii.yaml
  label: L-tyrosine degradation III
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4108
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
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7355.26s (2:02:35)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-tyrosine-degradation-iii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-18T17:26:36.076464Z'
  support: supports
  snapshot_sha256: 2bb659a8a13490b507a1527be62a1f7a86234eba8122ceaf5bf22d650a44d3a9
  summary: The record has 130 top-level edges and 35 references. Tryptophol induced
    both genes in an ARO80-dependent response. Tyrosol did not give comparable induction.
    The tagged localization and promoter assays are distinct from the transcript measurements
    and whole-cell tracer readouts.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T17:26:36.076464Z'
  support: context_only
  snapshot_sha256: 42cffd166be1b756f26eb10c118b8580fe2a74eb417cbfd7e79b3e444be6f174
  summary: Retain the resolved amino acceptor finding and the two open isozyme findings.
    Aro10 activity and Aro80-dependent regulation do not isolate individual Pdc proteins
    or assign the terminal tyrosol production to a specific reductase.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4108
  locator: .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/final-output-checks.json
  accessed_at: '2026-12-18T17:26:36.076464Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-aromatic-regulation-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-18T17:26:36.076464Z'
  support: supports
  snapshot_sha256: 7b3b90b08eea60da22651fd27838748cfabe5cdb3741f436d3f55df151f876ff
  summary: Tryptophol induced both genes in an ARO80-dependent response. Tyrosol did
    not give comparable induction. The tagged localization and promoter assays are
    distinct from the transcript measurements and whole-cell tracer readouts.
- evidence_id: tyrosine-kradolfer
  kind: primary_source
  reference: PMID:6763508 https://link.springer.com/content/pdf/10.1007/BF00415010.pdf
  locator: Original publisher PDF pp. 242–247, strain and cell-extract preparation,
    transaminase assays, chromatographic separation, Fig. 3A–D and Table 3 including
    both acceptor footnotes. Figure 3 and Table 3 pixels read.
  support: supports
  snapshot_sha256: 6c76e1d662961351d50f9aa9c345e237f83db1575b7995f0c486f8011bc4e374
  summary: Wild-type X2180-series extracts were separated by DEAE chromatography.
    Constitutive peak I yielded apparent Km values for tryptophan and tyrosine of
    6 and 0.3 mM with 0.75 mM 2-oxoglutarate. Induced peak II yielded 0.4 mM for tryptophan
    with 0.2 mM phenylpyruvate. Fig. 3D shows tyrosine turnover with pyruvate in the
    second peak after growth on phenylalanine. This peak had no detected 2-oxoglutarate
    turnover. The enzyme names were biochemical assignments before molecular cloning.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tyrosine-urrestarazu
  kind: primary_source
  reference: PMID:9491082 https://link.springer.com/content/pdf/10.1007/s004380050643.pdf
  locator: Original publisher PDF pp. 231–234, preparation, assay readouts, Tables
    1–4, genotype and growth conditions. Tables 2 and 4 pixels read.
  support: supports
  snapshot_sha256: 6d45544f16cd9e2317c52944b870fd6e8617bffd0dd255373247b5f438c3976d
  summary: Cell-free native extracts were desalted and assayed at 30 °C. Table 2 identifies
    3962c-derived aro8 mutants MG3100 and MG3101 separately from isogenic wild-type
    comparator Σ1278b. Tryptophan/2-oxoglutarate activity was strongly reduced in
    both mutants, with radioactive indolepyruvate measured. Table 4 associates tyrosine/2-oxoglutarate
    product formation with ARO8 and induced tryptophan/phenylpyruvate activity with
    ARO9 in tetrad 30151.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tyrosine-iraqui
  kind: primary_source
  reference: PMID:9491083 https://link.springer.com/content/pdf/10.1007/s004380050644.pdf
  locator: Original publisher PDF pp. 239–243, plasmid construction, cloning/sequence,
    complementation and Table 2. Table 2 pixels read.
  support: supports
  snapshot_sha256: a2580461a26c00ea98363eee6be904b47d8d88259618300b52b5529dd5d719e3
  summary: S288C YCp50 genomic-library transformants T451 and T458 complemented 26704c
    (aro8-2 aro9-1 ura3). After growth on urea plus tryptophan, Trp/phenylpyruvate
    activity was 158, 1, 11 and 166 nmol/min/mg in Σ1278b, 26704c, T451 and T458,
    respectively. The genomic-library donor is distinct from the Σ1278b fragments
    used for the independent sequencing work. There is no tyrosine/pyruvate measurement
    in the T458 assay.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: strain5-ketoacid
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 210 and 215–216, strain, aromatic ketoacid, Figure 5 and caption.
  summary: The strain 5 extract released CO₂ on addition of 4-hydroxyphenylpyruvate.
    This experiment did not identify the PDC isozyme.
  support: supports
  snapshot_sha256: 4337192ea814b16a6bd05e841a087c6d087dabd70de5c9b01842445602a49397
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: strain5-aldehyde
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 214–215, coupled tyrosine balance and isolation of the aromatic
    aldehyde derivative.
  summary: The extract formed glutamate, carbon dioxide and aldehyde from tyrosine
    with 2-oxoglutarate. A separate isolation produced a crystalline 2,4-dinitrophenylhydrazone
    of the aromatic aldehyde.
  support: supports
  snapshot_sha256: ee8ed818455beb25d1bc51fb9c50c89ca31271c829db7984e1fc2fcc7ef4217c
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: strain5-nadh
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 215–217, aldehyde reduction, Table 6, Figure 6 and caption.
  summary: The aldehyde lowered reduced DPN absorbance in extract. Washed cells had
    residual aldehyde in the ether-extractable phenol measurement. The paper reports
    a reverse reaction with oxidized DPN in extract.
  support: supports
  snapshot_sha256: 5e921d3c4f1b6065614e82a531793c3334ae989cfba21409820bee3ce0689cd4
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-carboxylase
  kind: primary_source
  reference: PMID:13856344
  locator: Printed p. 571, Table 4, rows 7 and 8, and footnote.
  summary: The purified preparation gave zero measured CO₂ in the lower-protein, shorter
    assay. It yielded 4.8 µmol CO₂ in the higher-protein, longer assay. No aldehyde
    recovery was reported for these rows.
  support: supports
  snapshot_sha256: 21e1f1888818f0ab57cd36a6c7044b784ecc38537aa6566345f4c6d8d920ea86
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: crystalline-adh
  kind: primary_source
  reference: PMID:13856344
  locator: Printed pp. 568–569, 572 and 575, Figure 3 filled triangles, accompanying
    text and reverse test.
  summary: Commercial crystalline yeast alcohol dehydrogenase showed aldehyde-dependent
    NADH oxidation. The reverse tyrosol test was negative under the reported conditions.
    The source did not identify a specific yeast ADH gene.
  support: supports
  snapshot_sha256: 6b30151a540c5ef5a677125d45cf7764559bbc3877b2561bff79540df34c77c7
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ime677-tyrosol
  kind: primary_source
  reference: PMID:34584841
  locator: Article XML p0145 and p0210; Table 1, Figure 6A.II and Table 6, pOH2PE
    yield.
  summary: IME677 accumulated 0.15 mM extracellular tyrosol. It expressed ScPDC1 in
    a CEN.PK-derived strain lacking all four chromosomal decarboxylase genes tested.
    Neither of the two bacterial replacements yielded detectable tyrosol in the reported
    bioreactor comparison.
  support: supports
  snapshot_sha256: f1223a03bb18667ce08f682a5d7b491e9272222696358310b457275d4aacd1f7
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ime667-extract
  kind: primary_source
  reference: PMID:34584841
  locator: Table 1, IME667 and IME677; Methods p0155 and Figure 4.
  summary: The distinct extract comparison tested IME667 with pyruvate and phenylpyruvate.
    Exact 4-hydroxyphenylpyruvate turnover by purified ScPdc1 was outside that assay.
  support: supports
  snapshot_sha256: f1223a03bb18667ce08f682a5d7b491e9272222696358310b457275d4aacd1f7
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
- evidence_id: aro80-identity
  kind: database
  reference: UniProtKB:Q04052
  locator: Version 176, results[0], genes, organism, sequence, GeneID and SGD links
    and comments[0–1].
  snapshot_sha256: a951c3dc66bac398bafb47c12ee8096d3231d7629b806276ddab568a63772715
  support: supports
  summary: Reviewed Q04052 maps to YDR421W in S288C. Its nuclear annotation agrees
    with microscopy of a separate fusion.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro9-gene
  kind: database
  reference: Entrez:856539
  locator: Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry.
  snapshot_sha256: ace14a4016d5bfaace1b61fc48540211fecb44ab19d3f6afbd40013533a5e18c
  support: supports
  summary: The transcriptional target ARO9 maps to YHR137W and SGD S000001179.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro10-gene
  kind: database
  reference: Entrez:851987
  locator: Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry.
  snapshot_sha256: 8b9cf162e6269ab077d9a969639cf2e6eef6509ddb7056f9352287376331ecaa
  support: supports
  summary: The transcriptional target ARO10 maps to YDR380W and SGD S000002788.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro9-reaction
  kind: database
  reference: UniProtKB:P38840
  locator: Version 182, genes[0], GeneID in cross-reference 16 (zero-based) and comments[1].reaction.
  snapshot_sha256: db97944e1b16b95368760e5bfbcf21623bac54b211bbaa04b0680cfa14fce498
  support: supports
  summary: The S288C protein maps to ARO9. Its generic RHEA:17533 assignment does
    not establish 2-oxoglutarate use in the native inducible fraction.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro10-reaction
  kind: database
  reference: UniProtKB:Q06408
  locator: Version 195, genes[0], GeneID in cross-reference 15 (zero-based) and comments[6].reaction.
  snapshot_sha256: 41a56dcad0fc2bb4d17dfcf27f81f3b99f97de6bf9af99a8d3ca3c924e13fb0e
  support: supports
  summary: The reference protein maps to ARO10. The RHEA:18697 assignment specifies
    an aldehyde and carbon dioxide as the products. The recombinant assay provides
    the substrate test.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: recombinant-aro10
  kind: primary_source
  reference: PMID:21501384
  locator: Purification and activity assay methods and Table 1, 4-hydroxyphenylpyruvate
    row.
  snapshot_sha256: b2218c8443aa7db44eca4661531a3aa883a7c1beff95eff56aefb27ad1f44003
  support: supports
  summary: Recombinant ScPPDC-His turned over the aromatic keto acid in the coupled
    assay. The tagged Aro10 result gives no individual Pdc substrate assignment. The
    coupling enzyme cannot identify the native reductase.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro80-loss-and-rescue
  kind: primary_source
  reference: PMID:10207060
  locator: PMC84129, Table 5 and Figs. 5 and 6. Compare 23346c, 30701a, 30312d and
    the complemented extract.
  snapshot_sha256: 910ddc5bf391ac7f44a9062f022d5c48d02ee0300f91516d8bf06c496c337b75
  support: supports
  summary: The ARO9 reporter and both transcript responses depended on ARO80 in the
    tryptophan comparison. Complementation restored much of the extract activity with
    tryptophan and phenylpyruvate. Growth on tyrosine as nitrogen source and alcohol
    formation are separate phenotypes.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro80-tags
  kind: primary_source
  reference: PMID:23651256
  locator: Lee and Hahn, Figs. 1C–E, 6A–B and 7A–B, Table 1 and methods, pp. 1122,
    1128–1129 and 1132.
  snapshot_sha256: 45795340dd4d969f2f845a652c7bf85349c70a4e1a191e8adab3c82012ac5751
  support: supports
  summary: EGFP–Aro80 remained nuclear. HA chromatin immunoprecipitation covered both
    promoters. TAP RNA measurements covered both genes, with promoter occupancy tested
    at ARO9 and a control. Tryptophan induction occurred under different nitrogen
    conditions.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aromatic-regulation
  kind: primary_source
  reference: PMID:16618799
  locator: PMC1472474, Table 1, Figs. 4A–B and 5C–G, Methods and Results on nitrogen
    and density.
  snapshot_sha256: 1672e6dc0d7f9eb7b1daa1fceba6ce7d3348e98ad37401e400dfd6d6327a1c49
  support: supports
  summary: High ammonium reduced the tyrosol signal. In low ammonium the aro80 mutant
    retained a weaker signal than wild type. Tryptophol induced both ARO9 and ARO10
    in an ARO80-dependent response. The promoter replacement and panel F concern ARO9.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: carbon-to-alcohol
  kind: primary_source
  reference: PMID:16618799
  locator: PMC1472474, Figs. 3C and 5A. Strain, thin-layer chromatography and HPLC
    methods.
  snapshot_sha256: 1672e6dc0d7f9eb7b1daa1fceba6ce7d3348e98ad37401e400dfd6d6327a1c49
  support: supports
  summary: The labeled tyrosine experiment identified extracellular tyrosol by comparison
    with a standard. The double mutant received supplemental tyrosine and phenylalanine.
    The proline time course used a separate HPLC readout.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: red-fruit-carbon
  kind: primary_source
  reference: PMID:34891088
  locator: Gallardo-Fernández et al., sections 2.1–2.5, Tables 1B and 2B, Figs. 1B,
    2B and 4B.
  snapshot_sha256: 83dfd12a301af8628ce069bff969d5db7415ac5f3c58d94df1affc5aba99dfc6
  support: supports
  summary: The authors reported labeled tyrosol in Red Fruit yeast after adding ring-labeled
    tyrosine. The printed mass difference is 0.99515. The 4-HPAA standard is the acid,
    so it cannot establish the aldehyde step.
  accessed_at: '2026-12-18T17:26:36.076464Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast converted labeled tyrosine to tyrosol. Aro80 supports expression
    of ARO9 and ARO10 and extracellular tyrosol accumulation under ammonium limitation.
    The two amino acceptor assignments remain supported. The individual Pdc and reductase
    assignments remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - aro80-identity
  - aro9-gene
  - aro10-gene
  - aro9-reaction
  - aro10-reaction
  - recombinant-aro10
  - aro80-loss-and-rescue
  - aro80-tags
  - aromatic-regulation
  - carbon-to-alcohol
  - red-fruit-carbon
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Tryptophol induced both genes in an ARO80-dependent response. Tyrosol did
    not give comparable induction. The tagged localization and promoter assays are
    distinct from the transcript measurements and whole-cell tracer readouts. The
    gene and protein cross-references preserve separate molecular endpoints. The directional
    Rhea equations specify the balanced chemistry. The new evidence keeps the substrate
    assay, reporter, amino donor and extracellular alcohol measurements separate.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - aro80-identity
  - aro9-gene
  - aro10-gene
  - aro9-reaction
  - aro10-reaction
  - recombinant-aro10
  - aro80-loss-and-rescue
  - aro80-tags
  - aromatic-regulation
  - carbon-to-alcohol
  - red-fruit-carbon
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the resolved amino acceptor finding and the two open isozyme findings.
    Aro10 activity and Aro80-dependent regulation do not isolate individual Pdc proteins
    or assign the terminal tyrosol production to a specific reductase.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - aro80-identity
  - aro9-gene
  - aro10-gene
  - aro9-reaction
  - aro10-reaction
  - recombinant-aro10
  - aro80-loss-and-rescue
  - aro80-tags
  - aromatic-regulation
  - carbon-to-alcohol
  - red-fruit-carbon
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: tyrosine-20261212-aminotransferase
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Verify exact aromatic aminotransferase substrate pairs
  description: Original 1982 and 1998 assays support tyrosine transamination with
    2-oxoglutarate by native aminotransferase I and with pyruvate by native aminotransferase
    II. The molecular assignments come from independent mutant genetics and cloned
    S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate
    under the tested conditions. The generic annotation remains attributed. The ARO9
    assignment is consistent with the native fraction and the genetic results. The
    S288C identifiers connect the transcriptional target and protein. The induced
    fraction used tyrosine and pyruvate. The reporter and rescue experiments with
    tryptophan address regulation and leave this substrate assignment grounded in
    the original tyrosine assay.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[id=edge-003]
  - mechanistic_edges[id=edge-030]
  evidence_ids:
  - native
  - tyrosine-kradolfer
  - tyrosine-urrestarazu
  - tyrosine-iraqui
  - predecessor
  - source-bindings
  - aro9-gene
  - aro9-reaction
  - aro80-loss-and-rescue
  - aro80-tags
  normalization_reason: The exact pair-specific experiments, native preparations and
    molecular assignment were inspected and the positive edges are bounded to those
    measurements.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-tyrosine-aromatic-aminotransferase-genetics-evidence-followup
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tyrosine-ehrlich-primary-aminotransferases
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-tyrosol-physiological-and-enzyme-evidence
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
    finding_id: aminotransferase
  disposition_reason: The ARO9 assignment is consistent with the native fraction and
    the genetic results. The S288C identifiers connect the transcriptional target
    and protein. The induced fraction used tyrosine and pyruvate. The reporter and
    rescue experiments with tryptophan address regulation and leave this substrate
    assignment grounded in the original tyrosine assay.
- finding_id: pdc-decarboxylase
  issue_key: tyrosine-20261212-pdc-decarboxylase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual Pdc substrate assignments remain unresolved for 4-hydroxyphenylpyruvate
  description: The strain 5 preparation released carbon dioxide from 4-hydroxyphenylpyruvate.
    IME677 made tyrosol with ScPDC1, but the separate extract comparison used other
    substrates. The recombinant Aro10 assay and new whole-cell tracer results cannot
    isolate direct turnover by Pdc1, Pdc5 or Pdc6.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[edge-060]
  - mechanistic_edges[edge-064]
  - mechanistic_edges[edge-087]
  evidence_ids:
  - native
  - strain5-ketoacid
  - purified-carboxylase
  - ime677-tyrosol
  - ime667-extract
  - predecessor
  - source-bindings
  - aro10-gene
  - aro10-reaction
  - recombinant-aro10
  - aromatic-regulation
  - aro80-identity
  - aro80-tags
  - carbon-to-alcohol
  normalization_reason: Reconcile the direct preparation-specific reaction and whole-cell
    output while preserving the computational assignments at their stated scope.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-tyrosine-aromatic-aminotransferase-genetics-evidence-followup
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tyrosine-ehrlich-primary-aminotransferases
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-tyrosol-physiological-and-enzyme-evidence
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
    finding_id: pdc-decarboxylase
- finding_id: aldehyde-reductase
  issue_key: tyrosine-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: NADH-linked aldehyde reduction is demonstrated at preparation level and the
    contributions of the five ADH isozymes remain open
  description: The strain 5 extract and crystalline yeast preparation support NADH
    oxidation with the aldehyde. The tracer experiments establish the alcohol endpoint.
    They cannot partition reduction across five yeast alcohol dehydrogenases, specify
    mitochondrial access or identify the aldehyde from the acid standard.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[edge-011]
  - mechanistic_edges[edge-016]
  - mechanistic_edges[edge-025]
  - mechanistic_edges[edge-055]
  - mechanistic_edges[edge-063]
  evidence_ids:
  - native
  - strain5-aldehyde
  - strain5-nadh
  - crystalline-adh
  - ime677-tyrosol
  - predecessor
  - source-bindings
  - carbon-to-alcohol
  - aromatic-regulation
  - red-fruit-carbon
  normalization_reason: The 1958 paper is now directly accessible and the two historical
    assays establish the basis for the formal NADH-linked terminal chemistry. Neither
    identifies which individual ADH supplied the measured forward activity.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-tyrosine-aromatic-aminotransferase-genetics-evidence-followup
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tyrosine-ehrlich-primary-aminotransferases
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-tyrosol-physiological-and-enzyme-evidence
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
    finding_id: aldehyde-reductase
actions:
- action_id: resolve-aminotransferase
  description: Retain the resolved pair-specific Aro8 and Aro9 findings and their
    strain and acceptor qualifiers.
  finding_ids:
  - aminotransferase
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-pdc-decarboxylase
  description: Identify primary para-hydroxyphenylpyruvate assays with a sequence-identified
    Pdc1, Pdc5 or Pdc6, and check the reaction products and exact enzyme preparation.
  finding_ids:
  - pdc-decarboxylase
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-aldehyde-reductase
  description: Seek individually identified yeast ADH preparations measuring forward
    4-hydroxyphenylacetaldehyde reduction, tyrosol output and coenzyme use. Keep any
    native mitochondrial contribution contingent on substrate access.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
limitations:
- The 1958 strain 5 and the 2021 CEN.PK-derived strains have distinct provenance from
  the S288C reference entries.
- The 1958 phenol assay counts residual aldehyde. The 1960 crystalline preparation
  has unspecified isozyme composition and its absorbance assay follows NADH. The two
  reports distinguish reverse activity by preparation.
- The 2021 Pdc1-complemented culture supports whole-cell tyrosol production in an
  engineered glucose-grown system. Its separate extract assay tested pyruvate and
  unsubstituted phenylpyruvate.
- The historical carboxylase preparation did not identify a PDC gene or report an
  aldehyde recovery for its aromatic ketoacid assay. The native contributions of the
  modeled isozymes and the mitochondrial connections remain unresolved.
- The S288C database entries identify the reference genes and proteins. The transcription,
  localization and tracer studies used different strains and constructs. The assays
  reviewed here do not establish direct ligand binding to Aro80.
- Supplemental tyrosine could dilute the double-mutant tracer. The Red Fruit assignments
  follow the published tables and figures. The tabulated mass shift is inconsistent
  with a single carbon-13 substitution and the raw spectra were not independently
  reanalyzed.
- This scientific self-review carries no independent or human approval.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The isotope and expression studies establish distinct parts of the pathway. Individual
  decarboxylase and reductase predictions retain their original status.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
