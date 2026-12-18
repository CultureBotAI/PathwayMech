# Scientific successor review of tryptophan degradation

- Review: 20261218T172636Z-yeast-tryptophol-aro80-regulation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T17:26:32.294836Z
- Finished UTC: 2026-12-18T17:26:36.076464Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast converted labeled tryptophan to tryptophol. Aro80 supports expression of ARO9 and ARO10 and extracellular tryptophol accumulation under ammonium limitation. The two amino acceptor assignments remain supported. The individual Pdc and reductase assignments remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 138db67ca04c95691eadfdd685bfb0d3f688265a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-214 | data/pathways/tryptophan-degradation.yaml | maintained | tryptophan degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/kgx | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-214 | 8448 passed, 3 skipped, 22 warnings in 7355.26s (2:02:35) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-214 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-214.

Yeast converted labeled tryptophan to tryptophol. Aro80 supports expression of ARO9 and ARO10 and extracellular tryptophol accumulation under ammonium limitation. The two amino acceptor assignments remain supported. The individual Pdc and reductase assignments remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-214.

Tryptophol induced both genes in an ARO80-dependent response. Tyrosol did not give comparable induction. The tagged localization and promoter assays are distinct from the transcript measurements and whole-cell tracer readouts. The gene and protein cross-references preserve separate molecular endpoints. The directional Rhea equations specify the balanced chemistry. The new evidence keeps the substrate assay, reporter, amino donor and extracellular alcohol measurements separate.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-214.

Retain the resolved amino acceptor finding and the two open isozyme findings. Aro10 activity and Aro80-dependent regulation do not isolate individual Pdc proteins or assign the terminal tryptophol production to a specific reductase.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-214.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### aminotransferase: Verify exact aromatic aminotransferase substrate pairs

major / resolved / confirmed; issue key: tryptophan-20261212-aminotransferase.

Original 1982 and 1998 assays support tryptophan transamination with 2-oxoglutarate by native aminotransferase I and with phenylpyruvate by native aminotransferase II. The molecular assignments come from independent mutant genetics and cloned S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate under the tested conditions. The generic annotation remains attributed. The ARO9 assignment is consistent with the native fraction and the genetic results. The S288C identifiers connect the transcriptional target and protein. The ARO80 rescue restored extract activity with tryptophan and phenylpyruvate. The paired segregant measurements support the two amino acceptors despite the absence of a detectable indolepyruvate peak in IWD72.

Disposition: The ARO9 assignment is consistent with the native fraction and the genetic results. The S288C identifiers connect the transcriptional target and protein. The ARO80 rescue restored extract activity with tryptophan and phenylpyruvate. The paired segregant measurements support the two amino acceptors despite the absence of a detectable indolepyruvate peak in IWD72.

### pdc-decarboxylase: Individual Pdc substrate assignments remain unresolved for indole-3-pyruvate

major / open / confirmed; issue key: tryptophan-20261212-pdc-decarboxylase.

Recombinant Aro10 and the yeast PDC preparation provide distinct activity evidence. The latter lacks isozyme resolution. ESH380w gave zero, whereas 56.9.2 with an additional ydl080c lesion gave 1 µg/mL. The strain comparisons and the ARO80 response cannot allocate activity across Pdc1, Pdc5 and Pdc6.

### aldehyde-reductase: Identify the yeast reductase and cofactor pair for indole-3-acetaldehyde

major / open / confirmed; issue key: tryptophan-20261212-aldehyde-reductase.

Two isotope studies support conversion of tryptophan to tryptophol. The earlier feeding study supports the aldehyde-to-alcohol direction and reports the two yeasts together. Neither the regulatory response nor the balanced Rhea equation identifies the six proposed reductases or establishes which donor each uses.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Retain the two matched amino acceptor assignments with their original preparation limits. Keep the undetected intermediate in the isotope study distinct from the product observed in the enzyme assays.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-pdc-decarboxylase

Retain the family-level biochemical evidence on the three substrate edges. Verify each gene-specific enzyme assignment with a preparation of known identity and a direct indolepyruvate assay.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-aldehyde-reductase

Seek published forward measurements of indole-3-acetaldehyde reduction for each named yeast protein with the donor specified. Keep the prior qualitative whole-cell comparison separate.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/tryptophan-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 158 top-level edges and 32 references. Tryptophol induced both genes in an ARO80-dependent response. Tyrosol did not give comparable induction. The tagged localization and promoter assays are distinct from the transcript measurements and whole-cell tracer readouts. |
| predecessor | reviews/structured/20261217T093311Z-tryptophan-yeast-isotope-evidence/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the resolved amino acceptor finding and the two open isozyme findings. Aro10 activity and Aro80-dependent regulation do not isolate individual Pdc proteins or assign the terminal tryptophol production to a specific reductase. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214; .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-aromatic-regulation-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Tryptophol induced both genes in an ARO80-dependent response. Tyrosol did not give comparable induction. The tagged localization and promoter assays are distinct from the transcript measurements and whole-cell tracer readouts. |
| tryptophol-trace | PMID:12499363; Dickinson et al. (2003), pp. 8030–8031, wild-type Results and Figs. 4 and 5 on p. 8032. | supports | The culture supernatant of IWD72 supplied labeled tryptophan showed tryptophol C1 and C2 resonances at 61.8 and 27.3 ppm. No indolepyruvate signal appeared. The paper presents the intermediates in a pathway model. |
| tryptophol-genetics | PMID:12499363; Table I on p. 8029, growth comparison on p. 8031, and Fig. 6 and Table III on p. 8033. Compare ethanol rows and both tryptophol columns. | supports | IWD72, YSH5.127.17C and 55.2.1 yielded 7.1, 4.9 and 3.0 µg tryptophol per million cells. ESH380w yielded zero in both columns. Strain 56.9.2 gave 1 µg/mL despite a displayed value of 0.0 per million cells. Growth differed among strains. |
| alcohol-panel | PMID:12499363; Dickinson et al. (2003), Table I, p. 8029, Table IV, p. 8033, and first paragraph on p. 8034. | context_only | The measured product in Table IV is isoamyl alcohol from leucine. Other single amino acid results were grouped in the text. The authors could not recover a haploid defective in all six genes. The table cannot resolve an individual tryptophan reductase or donor. |
| tryptophan-kradolfer | PMID:6763508 https://link.springer.com/content/pdf/10.1007/BF00415010.pdf; Original publisher PDF pp. 242–247, strain and cell-extract preparation, transaminase assays, chromatographic separation, Fig. 3A–D and Table 3 including both acceptor footnotes. Figure 3 and Table 3 pixels read. | supports | Wild-type X2180-series extracts were separated by DEAE chromatography. Constitutive peak I yielded apparent Km values for tryptophan and tyrosine of 6 and 0.3 mM with 0.75 mM 2-oxoglutarate. Induced peak II yielded 0.4 mM for tryptophan with 0.2 mM phenylpyruvate. Fig. 3D shows tyrosine turnover with pyruvate in the second peak after growth on phenylalanine. This peak had no detected 2-oxoglutarate turnover. The enzyme names were biochemical assignments before molecular cloning. |
| tryptophan-urrestarazu | PMID:9491082 https://link.springer.com/content/pdf/10.1007/s004380050643.pdf; Original publisher PDF pp. 231–234, preparation, assay readouts, Tables 1–4, genotype and growth conditions. Tables 2 and 4 pixels read. | supports | Cell-free native extracts were desalted and assayed at 30 °C. Table 2 identifies 3962c-derived aro8 mutants MG3100 and MG3101 separately from isogenic wild-type comparator Σ1278b. Tryptophan/2-oxoglutarate activity was strongly reduced in both mutants, with radioactive indolepyruvate measured. Table 4 associates tyrosine/2-oxoglutarate product formation with ARO8 and induced tryptophan/phenylpyruvate activity with ARO9 in tetrad 30151. |
| tryptophan-iraqui | PMID:9491083 https://link.springer.com/content/pdf/10.1007/s004380050644.pdf; Original publisher PDF pp. 239–243, plasmid construction, cloning/sequence, complementation and Table 2. Table 2 pixels read. | supports | S288C YCp50 genomic-library transformants T451 and T458 complemented 26704c (aro8-2 aro9-1 ura3). After growth on urea plus tryptophan, Trp/phenylpyruvate activity was 158, 1, 11 and 166 nmol/min/mg in Σ1278b, 26704c, T451 and T458, respectively. The genomic-library donor is distinct from the Σ1278b fragments used for the independent sequencing work. There is no tyrosine/pyruvate measurement in the T458 assay. |
| scpdc-indolepyruvate | PMID:12752452 https://doi.org/10.1046/j.1432-1033.2003.03602.x; Schütz et al. original Wiley PDF. Printed pp. 2322 and 2324, enzyme definitions and assays. Printed p. 2327, Fig. 5 data and fitted curve with accompanying Results. Discussion p. 2329. | supports | The yeast PDC comparison measured a sigmoidal substrate response and an S0.5 of 0.7 mM. The reported kcat was 3.81 ± 0.24 per second. Coupling used horse liver alcohol dehydrogenase. Neither the S. cerevisiae enzyme abbreviation nor the sequence comparison establishes the Pdc isozyme composition. |
| rosazza-yeast-aldehyde-feeding | PMID:4580197 https://doi.org/10.1128/am.26.1.98-105.1973; Original journal scans. Printed p. 99, strain identity and methods. Printed p. 101, Table 3 I-Acetald row and footnote. Printed pp. 102–103, methods continuation and yeast comparison. | supports | Duplicate 48-hour fermentations with indole-3-acetaldehyde had tryptophol ++++ and indole-3-acetic acid + in the authors’ shared TLC table for S. cerevisiae NRRL Y-2034 and Z. priorianus SP-WISC 22. The authors attribute the direction to both species and give no individual isozyme or cofactor measurement. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |
| aro80-identity | UniProtKB:Q04052; Version 176, results[0], genes, organism, sequence, GeneID and SGD links and comments[0–1]. | supports | Reviewed Q04052 maps to YDR421W in S288C. Its nuclear annotation agrees with microscopy of a separate fusion. |
| aro9-gene | Entrez:856539; Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry. | supports | The transcriptional target ARO9 maps to YHR137W and SGD S000001179. |
| aro10-gene | Entrez:851987; Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry. | supports | The transcriptional target ARO10 maps to YDR380W and SGD S000002788. |
| aro9-reaction | UniProtKB:P38840; Version 182, genes[0], GeneID in cross-reference 16 (zero-based) and comments[1].reaction. | supports | The S288C protein maps to ARO9. Its generic RHEA:17533 assignment does not establish 2-oxoglutarate use in the native inducible fraction. |
| aro10-reaction | UniProtKB:Q06408; Version 195, genes[0], GeneID in cross-reference 15 (zero-based) and comments[3].reaction. | supports | The reference protein maps to ARO10. The RHEA:18017 assignment specifies an aldehyde and carbon dioxide as the products. The recombinant assay provides the substrate test. |
| recombinant-aro10 | PMID:21501384; Purification and activity assay methods and Table 1, indole-3-pyruvate row. | supports | Recombinant ScPPDC-His turned over the aromatic keto acid in the coupled assay. The tagged Aro10 result gives no individual Pdc substrate assignment. The coupling enzyme cannot identify the native reductase. |
| aro80-loss-and-rescue | PMID:10207060; PMC84129, Table 5 and Figs. 5 and 6. Compare 23346c, 30701a, 30312d and the complemented extract. | supports | The ARO9 reporter and both transcript responses depended on ARO80 in the tryptophan comparison. Complementation restored much of the extract activity with tryptophan and phenylpyruvate. Growth on tryptophan as nitrogen source and alcohol formation are separate phenotypes. |
| aro80-tags | PMID:23651256; Lee and Hahn, Figs. 1C–E, 6A–B and 7A–B, Table 1 and methods, pp. 1122, 1128–1129 and 1132. | supports | EGFP–Aro80 remained nuclear. HA chromatin immunoprecipitation covered both promoters. TAP RNA measurements covered both genes, with promoter occupancy tested at ARO9 and a control. Tryptophan induction occurred under different nitrogen conditions. |
| aromatic-regulation | PMID:16618799; PMC1472474, Table 1, Figs. 4A–B and 5C–G, Methods and Results on nitrogen and density. | supports | High ammonium reduced the tryptophol signal. In low ammonium the aro80 mutant retained a weaker signal than wild type. Tryptophol induced both ARO9 and ARO10 in an ARO80-dependent response. The promoter replacement and panel F concern ARO9. |
| carbon-to-alcohol | PMID:16618799; PMC1472474, Figs. 3C and 5A. Strain, thin-layer chromatography and HPLC methods. | supports | The labeled tryptophan experiment identified extracellular tryptophol by comparison with a standard. The double mutant received supplemental tyrosine and phenylalanine. The proline time course used a separate HPLC readout. |
| aro8-direction | UniProtKB:P53090; Version 192, comments[1].reaction, RHEA:17533. | supports | The current individual entry places 2-oxoglutarate on the input side and glutamate on the output side. This checks the direction independently of the historical batch locator. |
| terminal-orientation | RHEA:14873; Release 142 RDF, directional reaction 14875. | supports | The selected reverse equation consumes the aldehyde, NADH and a proton and gives tryptophol and NAD⁺. It does not select a yeast reductase. |

## Limits And Additional Notes

- The amino acceptors were added to assay mixtures. Intracellular flux, isozyme dominance and compartmental metabolite transport remain unresolved.
- The 1982 X2180-series fractions were partially purified. The identity of each historical assayed polypeptide at sequence resolution remains unverified. Whole-cell complementation and PLP structural evidence retain distinct scopes.
- The PDC, ADH and compartmental findings retain the primary-source and preparation limits documented in the predecessor.
- The original paper identifies the substrate response of a yeast PDC preparation and leaves its strain and isozyme composition unspecified. The coupled assay measures NADH consumption and does not establish yeast reductase identity, direct CO2 measurements or in vivo flux.
- Table 3 jointly scores cultures of two named yeast strains. It gives no strain-separated numerical yield, reductase identity, donor measurement or flux partition. Indolepyruvate alone generated acid in the medium control. The input for the terminal reaction comes from the separate indoleacetaldehyde feeding row.
- The endpoint spectrum does not give a turnover rate, amino acceptor or electron donor. No indolepyruvate signal was detected under these conditions. The five-gene strain gave a small volumetric value despite the rounded normalized entry.
- The S288C database entries identify the reference genes and proteins. The transcription, localization and tracer studies used different strains and constructs. The assays reviewed here do not establish direct ligand binding to Aro80.
- Whole-cell labeling and extract assays answer different questions. The extracellular alcohol signal cannot distinguish the competing amino acceptors or assign a reductase.
- This scientific self-review carries no independent or human approval.
- The isotope and expression studies establish distinct parts of the pathway. Individual decarboxylase and reductase predictions retain their original status.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T172636Z-yeast-tryptophol-aro80-regulation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of tryptophan degradation
started_at: '2026-12-18T17:26:32.294836Z'
finished_at: '2026-12-18T17:26:36.076464Z'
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
summary: Yeast converted labeled tryptophan to tryptophol. Aro80 supports expression
  of ARO9 and ARO10 and extracellular tryptophol accumulation under ammonium limitation.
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
  - path: data/pathways/tryptophan-degradation.yaml
    sha256: 4e910581bda08ee295c10e3861c68abe8bbc509d576ad256652f6e146efb7cc0
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-aromatic-regulation-application.json
    sha256: 7b3b90b08eea60da22651fd27838748cfabe5cdb3741f436d3f55df151f876ff
    role: context
  - path: reviews/structured/20261217T093311Z-tryptophan-yeast-isotope-evidence/review.yaml
    sha256: e6a186bd7ef6b939014447ea391fa7f73d3d1bf3139117be6a96f1f3011833bd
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
- target_id: gomodel:YeastPathways_PWY3O-214
  path: data/pathways/tryptophan-degradation.yaml
  label: tryptophan degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-214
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
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-aromatic-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7355.26s (2:02:35)
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/tryptophan-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-18T17:26:36.076464Z'
  support: supports
  snapshot_sha256: 4e910581bda08ee295c10e3861c68abe8bbc509d576ad256652f6e146efb7cc0
  summary: The record has 158 top-level edges and 32 references. Tryptophol induced
    both genes in an ARO80-dependent response. Tyrosol did not give comparable induction.
    The tagged localization and promoter assays are distinct from the transcript measurements
    and whole-cell tracer readouts.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261217T093311Z-tryptophan-yeast-isotope-evidence/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T17:26:36.076464Z'
  support: context_only
  snapshot_sha256: e6a186bd7ef6b939014447ea391fa7f73d3d1bf3139117be6a96f1f3011833bd
  summary: Retain the resolved amino acceptor finding and the two open isozyme findings.
    Aro10 activity and Aro80-dependent regulation do not isolate individual Pdc proteins
    or assign the terminal tryptophol production to a specific reductase.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214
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
- evidence_id: tryptophol-trace
  kind: primary_source
  reference: PMID:12499363
  locator: Dickinson et al. (2003), pp. 8030–8031, wild-type Results and Figs. 4 and
    5 on p. 8032.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: The culture supernatant of IWD72 supplied labeled tryptophan showed tryptophol
    C1 and C2 resonances at 61.8 and 27.3 ppm. No indolepyruvate signal appeared.
    The paper presents the intermediates in a pathway model.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: tryptophol-genetics
  kind: primary_source
  reference: PMID:12499363
  locator: Table I on p. 8029, growth comparison on p. 8031, and Fig. 6 and Table
    III on p. 8033. Compare ethanol rows and both tryptophol columns.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: IWD72, YSH5.127.17C and 55.2.1 yielded 7.1, 4.9 and 3.0 µg tryptophol per
    million cells. ESH380w yielded zero in both columns. Strain 56.9.2 gave 1 µg/mL
    despite a displayed value of 0.0 per million cells. Growth differed among strains.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: alcohol-panel
  kind: primary_source
  reference: PMID:12499363
  locator: Dickinson et al. (2003), Table I, p. 8029, Table IV, p. 8033, and first
    paragraph on p. 8034.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: The measured product in Table IV is isoamyl alcohol from leucine. Other
    single amino acid results were grouped in the text. The authors could not recover
    a haploid defective in all six genes. The table cannot resolve an individual tryptophan
    reductase or donor.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: context_only
- evidence_id: tryptophan-kradolfer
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
- evidence_id: tryptophan-urrestarazu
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
- evidence_id: tryptophan-iraqui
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
- evidence_id: scpdc-indolepyruvate
  kind: primary_source
  reference: PMID:12752452 https://doi.org/10.1046/j.1432-1033.2003.03602.x
  locator: Schütz et al. original Wiley PDF. Printed pp. 2322 and 2324, enzyme definitions
    and assays. Printed p. 2327, Fig. 5 data and fitted curve with accompanying Results.
    Discussion p. 2329.
  support: supports
  snapshot_sha256: d78b9d03b23ea4748f34ba0c10dfd42bcbb64a404ac6721ffd293cd8cd54f0af
  summary: The yeast PDC comparison measured a sigmoidal substrate response and an
    S0.5 of 0.7 mM. The reported kcat was 3.81 ± 0.24 per second. Coupling used horse
    liver alcohol dehydrogenase. Neither the S. cerevisiae enzyme abbreviation nor
    the sequence comparison establishes the Pdc isozyme composition.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: rosazza-yeast-aldehyde-feeding
  kind: primary_source
  reference: PMID:4580197 https://doi.org/10.1128/am.26.1.98-105.1973
  locator: Original journal scans. Printed p. 99, strain identity and methods. Printed
    p. 101, Table 3 I-Acetald row and footnote. Printed pp. 102–103, methods continuation
    and yeast comparison.
  support: supports
  snapshot_sha256: 7b375ef9a063f475943ee191987b8027241809d4eca03463b13bd999ad9ab284
  summary: Duplicate 48-hour fermentations with indole-3-acetaldehyde had tryptophol
    ++++ and indole-3-acetic acid + in the authors’ shared TLC table for S. cerevisiae
    NRRL Y-2034 and Z. priorianus SP-WISC 22. The authors attribute the direction
    to both species and give no individual isozyme or cofactor measurement.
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
  locator: Version 195, genes[0], GeneID in cross-reference 15 (zero-based) and comments[3].reaction.
  snapshot_sha256: 41a56dcad0fc2bb4d17dfcf27f81f3b99f97de6bf9af99a8d3ca3c924e13fb0e
  support: supports
  summary: The reference protein maps to ARO10. The RHEA:18017 assignment specifies
    an aldehyde and carbon dioxide as the products. The recombinant assay provides
    the substrate test.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: recombinant-aro10
  kind: primary_source
  reference: PMID:21501384
  locator: Purification and activity assay methods and Table 1, indole-3-pyruvate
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
    tryptophan and phenylpyruvate. Growth on tryptophan as nitrogen source and alcohol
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
  summary: High ammonium reduced the tryptophol signal. In low ammonium the aro80
    mutant retained a weaker signal than wild type. Tryptophol induced both ARO9 and
    ARO10 in an ARO80-dependent response. The promoter replacement and panel F concern
    ARO9.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: carbon-to-alcohol
  kind: primary_source
  reference: PMID:16618799
  locator: PMC1472474, Figs. 3C and 5A. Strain, thin-layer chromatography and HPLC
    methods.
  snapshot_sha256: 1672e6dc0d7f9eb7b1daa1fceba6ce7d3348e98ad37401e400dfd6d6327a1c49
  support: supports
  summary: The labeled tryptophan experiment identified extracellular tryptophol by
    comparison with a standard. The double mutant received supplemental tyrosine and
    phenylalanine. The proline time course used a separate HPLC readout.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro8-direction
  kind: database
  reference: UniProtKB:P53090
  locator: Version 192, comments[1].reaction, RHEA:17533.
  snapshot_sha256: 891761af8ccc6b7221edbfc2c68c14f57d1da70eac968b8a192a30e0677c9ac7
  support: supports
  summary: The current individual entry places 2-oxoglutarate on the input side and
    glutamate on the output side. This checks the direction independently of the historical
    batch locator.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: terminal-orientation
  kind: database
  reference: RHEA:14873
  locator: Release 142 RDF, directional reaction 14875.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The selected reverse equation consumes the aldehyde, NADH and a proton
    and gives tryptophol and NAD⁺. It does not select a yeast reductase.
  accessed_at: '2026-12-18T17:26:36.076464Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast converted labeled tryptophan to tryptophol. Aro80 supports expression
    of ARO9 and ARO10 and extracellular tryptophol accumulation under ammonium limitation.
    The two amino acceptor assignments remain supported. The individual Pdc and reductase
    assignments remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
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
  - aro8-direction
  - terminal-orientation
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
  - gomodel:YeastPathways_PWY3O-214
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
  - aro8-direction
  - terminal-orientation
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the resolved amino acceptor finding and the two open isozyme findings.
    Aro10 activity and Aro80-dependent regulation do not isolate individual Pdc proteins
    or assign the terminal tryptophol production to a specific reductase.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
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
  - aro8-direction
  - terminal-orientation
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: tryptophan-20261212-aminotransferase
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Verify exact aromatic aminotransferase substrate pairs
  description: Original 1982 and 1998 assays support tryptophan transamination with
    2-oxoglutarate by native aminotransferase I and with phenylpyruvate by native
    aminotransferase II. The molecular assignments come from independent mutant genetics
    and cloned S. cerevisiae genomic material. The induced fraction failed to use
    2-oxoglutarate under the tested conditions. The generic annotation remains attributed.
    The ARO9 assignment is consistent with the native fraction and the genetic results.
    The S288C identifiers connect the transcriptional target and protein. The ARO80
    rescue restored extract activity with tryptophan and phenylpyruvate. The paired
    segregant measurements support the two amino acceptors despite the absence of
    a detectable indolepyruvate peak in IWD72.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[id=edge-087]
  - mechanistic_edges[id=edge-043]
  - mechanistic_edges[id=edge-061]
  - mechanistic_edges[id=edge-079]
  evidence_ids:
  - native
  - tryptophol-trace
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
  - predecessor
  - source-bindings
  - aro9-gene
  - aro9-reaction
  - aro80-loss-and-rescue
  - aro80-tags
  - aro8-direction
  normalization_reason: The non-detection in the IWD72 supernatant is compatible with
    the direct aminotransferase assays in other preparations. It does not invalidate
    the previously supported amino acceptor assignments.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-tryptophan-degradation-evidence-levels
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-tryptophan-yeast-isotope-evidence
    finding_id: aminotransferase
  disposition_reason: The ARO9 assignment is consistent with the native fraction and
    the genetic results. The S288C identifiers connect the transcriptional target
    and protein. The ARO80 rescue restored extract activity with tryptophan and phenylpyruvate.
    The paired segregant measurements support the two amino acceptors despite the
    absence of a detectable indolepyruvate peak in IWD72.
- finding_id: pdc-decarboxylase
  issue_key: tryptophan-20261212-pdc-decarboxylase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual Pdc substrate assignments remain unresolved for indole-3-pyruvate
  description: Recombinant Aro10 and the yeast PDC preparation provide distinct activity
    evidence. The latter lacks isozyme resolution. ESH380w gave zero, whereas 56.9.2
    with an additional ydl080c lesion gave 1 µg/mL. The strain comparisons and the
    ARO80 response cannot allocate activity across Pdc1, Pdc5 and Pdc6.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[id=edge-037]
  - mechanistic_edges[id=edge-082]
  - mechanistic_edges[id=edge-085]
  - mechanistic_edges[id=edge-038]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-053]
  - mechanistic_edges[id=edge-081]
  evidence_ids:
  - native
  - tryptophol-genetics
  - tryptophol-trace
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
  - predecessor
  - source-bindings
  - aro10-gene
  - aro10-reaction
  - recombinant-aro10
  - aromatic-regulation
  - aro80-identity
  - aro80-tags
  - carbon-to-alcohol
  normalization_reason: The triple mutant removes the three Pdc activities together.
    The comparison with ESH380w constrains a shared contribution with Aro10, while
    the independent purified Aro10 and mixed PDC measurements retain different protein
    resolutions.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-tryptophan-degradation-evidence-levels
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-tryptophan-yeast-isotope-evidence
    finding_id: pdc-decarboxylase
- finding_id: aldehyde-reductase
  issue_key: tryptophan-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Identify the yeast reductase and cofactor pair for indole-3-acetaldehyde
  description: Two isotope studies support conversion of tryptophan to tryptophol.
    The earlier feeding study supports the aldehyde-to-alcohol direction and reports
    the two yeasts together. Neither the regulatory response nor the balanced Rhea
    equation identifies the six proposed reductases or establishes which donor each
    uses.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[id=edge-007]
  - mechanistic_edges[id=edge-012]
  - mechanistic_edges[id=edge-017]
  - mechanistic_edges[id=edge-035]
  - mechanistic_edges[id=edge-036]
  - mechanistic_edges[id=edge-066]
  - mechanistic_edges[id=edge-051]
  - mechanistic_edges[id=edge-055]
  - mechanistic_edges[id=edge-008]
  - mechanistic_edges[id=edge-026]
  - mechanistic_edges[id=edge-057]
  - mechanistic_edges[id=edge-060]
  - mechanistic_edges[id=edge-084]
  evidence_ids:
  - native
  - tryptophol-trace
  - alcohol-panel
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
  - predecessor
  - source-bindings
  - carbon-to-alcohol
  - aromatic-regulation
  - terminal-orientation
  normalization_reason: The isotope experiment and the previous precursor feeding
    study establish distinct whole-cell endpoints. Neither experiment identifies a
    reductase. No tryptophan-specific yield was tabulated for an isolated ADH or Sfa1
    preparation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-tryptophan-degradation-evidence-levels
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-tryptophan-yeast-isotope-evidence
    finding_id: aldehyde-reductase
actions:
- action_id: resolve-aminotransferase
  description: Retain the two matched amino acceptor assignments with their original
    preparation limits. Keep the undetected intermediate in the isotope study distinct
    from the product observed in the enzyme assays.
  finding_ids:
  - aminotransferase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-pdc-decarboxylase
  description: Retain the family-level biochemical evidence on the three substrate
    edges. Verify each gene-specific enzyme assignment with a preparation of known
    identity and a direct indolepyruvate assay.
  finding_ids:
  - pdc-decarboxylase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-aldehyde-reductase
  description: Seek published forward measurements of indole-3-acetaldehyde reduction
    for each named yeast protein with the donor specified. Keep the prior qualitative
    whole-cell comparison separate.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
limitations:
- The amino acceptors were added to assay mixtures. Intracellular flux, isozyme dominance
  and compartmental metabolite transport remain unresolved.
- The 1982 X2180-series fractions were partially purified. The identity of each historical
  assayed polypeptide at sequence resolution remains unverified. Whole-cell complementation
  and PLP structural evidence retain distinct scopes.
- The PDC, ADH and compartmental findings retain the primary-source and preparation
  limits documented in the predecessor.
- The original paper identifies the substrate response of a yeast PDC preparation
  and leaves its strain and isozyme composition unspecified. The coupled assay measures
  NADH consumption and does not establish yeast reductase identity, direct CO2 measurements
  or in vivo flux.
- Table 3 jointly scores cultures of two named yeast strains. It gives no strain-separated
  numerical yield, reductase identity, donor measurement or flux partition. Indolepyruvate
  alone generated acid in the medium control. The input for the terminal reaction
  comes from the separate indoleacetaldehyde feeding row.
- The endpoint spectrum does not give a turnover rate, amino acceptor or electron
  donor. No indolepyruvate signal was detected under these conditions. The five-gene
  strain gave a small volumetric value despite the rounded normalized entry.
- The S288C database entries identify the reference genes and proteins. The transcription,
  localization and tracer studies used different strains and constructs. The assays
  reviewed here do not establish direct ligand binding to Aro80.
- Whole-cell labeling and extract assays answer different questions. The extracellular
  alcohol signal cannot distinguish the competing amino acceptors or assign a reductase.
- This scientific self-review carries no independent or human approval.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261217T093311Z-tryptophan-yeast-isotope-evidence
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The isotope and expression studies establish distinct parts of the pathway. Individual
  decarboxylase and reductase predictions retain their original status.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
