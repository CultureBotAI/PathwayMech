# Scientific successor review of tryptophan degradation

- Review: 20261217T093311Z-tryptophan-yeast-isotope-evidence
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-17T09:33:09.169661Z
- Finished UTC: 2026-12-17T09:33:11.251621Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Labeled tryptophan yielded labeled tryptophol in IWD72. Production persisted after disrupting YDR380w alone or the three PDC genes together. The four-gene mutant gave no detectable tryptophol. The experiment distinguishes a group contribution from the activity of a particular Pdc isozyme.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 280896bd70b30554e4e3a18031a8beb1afbfbb91.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-214 | data/pathways/tryptophan-degradation.yaml | maintained | tryptophan degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/kgx | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-214 | 8422 passed, 3 skipped, 22 warnings in 7120.08s (1:58:40) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-214 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-214.

Labeled tryptophan yielded labeled tryptophol in IWD72. Production persisted after disrupting YDR380w alone or the three PDC genes together. The four-gene mutant gave no detectable tryptophol. The experiment distinguishes a group contribution from the activity of a particular Pdc isozyme.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-214.

The isotope spectrum establishes flux from tryptophan to the alcohol at the culture level. Earlier assays separately establish transamination with defined amino acceptors and biochemical activity on indolepyruvate. The spectrum alone does not demonstrate a detectable pool of that intermediate. The normalized and volumetric columns distinguish the quadruple mutant from the quintuple mutant. The growth curves and genotypes limit comparison. The leucine deletion table supplies no tryptophan-specific reductase measurements.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-214.

The paired aminotransferase finding remains resolved by the earlier assays. Individual Pdc substrate activities and the six proposed reductase and donor combinations remain open.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-214.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### aminotransferase: Verify exact aromatic aminotransferase substrate pairs

major / resolved / confirmed; issue key: tryptophan-20261212-aminotransferase.

Original 1982 and 1998 assays support tryptophan transamination with 2-oxoglutarate by native aminotransferase I and with phenylpyruvate by native aminotransferase II. The molecular assignments come from independent mutant genetics and cloned S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate under the tested conditions. The generic annotation remains attributed.

Disposition: Original 1982 and 1998 assays support tryptophan transamination with 2-oxoglutarate by native aminotransferase I and with phenylpyruvate by native aminotransferase II. The molecular assignments come from independent mutant genetics and cloned S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate under the tested conditions. The generic annotation remains attributed.

### pdc-decarboxylase: Resolve pdc decarboxylase substrate-specific support

major / open / confirmed; issue key: tryptophan-20261212-pdc-decarboxylase.

Schütz et al. directly measured indolepyruvate turnover in a yeast PDC preparation. Its isozyme composition was unspecified. The Dickinson genetic results support the PDC-family/ARO10 contribution to tryptophol. Individual Pdc1, Pdc5 and Pdc6 substrate capability remains unresolved.

### aldehyde-reductase: Identify the yeast reductase and cofactor pair for indole-3-acetaldehyde

major / open / confirmed; issue key: tryptophan-20261212-aldehyde-reductase.

Controlled precursor feeding establishes that S. cerevisiae NRRL Y-2034 cultures convert indole-3-acetaldehyde to tryptophol. The qualitative table is shared with Z. priorianus. No reductase was isolated and no pyridine nucleotide was assayed. The imported assignments for six isozyme-specific reactions still require gene- and donor-specific evidence.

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
| native | data/pathways/tryptophan-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 145 top-level edges and 26 references. The reaction directions, endpoint identities and prediction labels retain their prior scope. The revised evidence distinguishes substrate tracing, product identity and strain-level observations. |
| predecessor | reviews/structured/20261215T214147Z-tryptophan-degradation-evidence-levels/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The paired aminotransferase finding remains resolved by the earlier assays. Individual Pdc substrate activities and the six proposed reductase and donor combinations remain open. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214; .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-ehrlich-isotopes-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The isotope spectrum establishes flux from tryptophan to the alcohol at the culture level. Earlier assays separately establish transamination with defined amino acceptors and biochemical activity on indolepyruvate. The spectrum alone does not demonstrate a detectable pool of that intermediate. |
| tryptophol-trace | PMID:12499363; Dickinson et al. (2003), pp. 8030–8031, wild-type Results and Figs. 4 and 5 on p. 8032. | supports | The culture supernatant of IWD72 supplied labeled tryptophan showed tryptophol C1 and C2 resonances at 61.8 and 27.3 ppm. No indolepyruvate signal appeared. The paper presents the intermediates in a pathway model. |
| tryptophol-genetics | PMID:12499363; Table I on p. 8029, growth comparison on p. 8031, and Fig. 6 and Table III on p. 8033. Compare ethanol rows and both tryptophol columns. | supports | IWD72, YSH5.127.17C and 55.2.1 yielded 7.1, 4.9 and 3.0 µg tryptophol per million cells. ESH380w yielded zero in both columns. Strain 56.9.2 gave 1 µg/mL despite a displayed value of 0.0 per million cells. Growth differed among strains. |
| alcohol-panel | PMID:12499363; Dickinson et al. (2003), Table I, p. 8029, Table IV, p. 8033, and first paragraph on p. 8034. | context_only | The measured product in Table IV is isoamyl alcohol from leucine. Other single amino acid results were grouped in the text. The authors could not recover a haploid defective in all six genes. The table cannot resolve an individual tryptophan reductase or donor. |
| tryptophan-kradolfer | PMID:6763508 https://link.springer.com/content/pdf/10.1007/BF00415010.pdf; Original publisher PDF pp. 242–247, strain and cell-extract preparation, transaminase assays, chromatographic separation, Fig. 3A–D and Table 3 including both acceptor footnotes. Figure 3 and Table 3 pixels read. | supports | Wild-type X2180-series extracts were separated by DEAE chromatography. Constitutive peak I yielded apparent Km values for tryptophan and tyrosine of 6 and 0.3 mM with 0.75 mM 2-oxoglutarate. Induced peak II yielded 0.4 mM for tryptophan with 0.2 mM phenylpyruvate. Fig. 3D shows tyrosine turnover with pyruvate in the second peak after growth on phenylalanine. This peak had no detected 2-oxoglutarate turnover. The enzyme names were biochemical assignments before molecular cloning. |
| tryptophan-urrestarazu | PMID:9491082 https://link.springer.com/content/pdf/10.1007/s004380050643.pdf; Original publisher PDF pp. 231–234, preparation, assay readouts, Tables 1–4, genotype and growth conditions. Tables 2 and 4 pixels read. | supports | Cell-free native extracts were desalted and assayed at 30 °C. Table 2 identifies 3962c-derived aro8 mutants MG3100 and MG3101 separately from isogenic wild-type comparator Σ1278b. Tryptophan/2-oxoglutarate activity was strongly reduced in both mutants, with radioactive indolepyruvate measured. Table 4 associates tyrosine/2-oxoglutarate product formation with ARO8 and induced tryptophan/phenylpyruvate activity with ARO9 in tetrad 30151. |
| tryptophan-iraqui | PMID:9491083 https://link.springer.com/content/pdf/10.1007/s004380050644.pdf; Original publisher PDF pp. 239–243, plasmid construction, cloning/sequence, complementation and Table 2. Table 2 pixels read. | supports | S288C YCp50 genomic-library transformants T451 and T458 complemented 26704c (aro8-2 aro9-1 ura3). After growth on urea plus tryptophan, Trp/phenylpyruvate activity was 158, 1, 11 and 166 nmol/min/mg in Σ1278b, 26704c, T451 and T458, respectively. The genomic-library donor is distinct from the Σ1278b fragments used for the independent sequencing work. There is no tyrosine/pyruvate measurement in the T458 assay. |
| scpdc-indolepyruvate | PMID:12752452 https://doi.org/10.1046/j.1432-1033.2003.03602.x; Schütz et al. original Wiley PDF. Printed pp. 2322 and 2324, enzyme definitions and assays. Printed p. 2327, Fig. 5 data and fitted curve with accompanying Results. Discussion p. 2329. | supports | The yeast PDC comparison measured a sigmoidal substrate response and an S0.5 of 0.7 mM. The reported kcat was 3.81 ± 0.24 per second. Coupling used horse liver alcohol dehydrogenase. Neither the S. cerevisiae enzyme abbreviation nor the sequence comparison establishes the Pdc isozyme composition. |
| rosazza-yeast-aldehyde-feeding | PMID:4580197 https://doi.org/10.1128/am.26.1.98-105.1973; Original journal scans. Printed p. 99, strain identity and methods. Printed p. 101, Table 3 I-Acetald row and footnote. Printed pp. 102–103, methods continuation and yeast comparison. | supports | Duplicate 48-hour fermentations with indole-3-acetaldehyde had tryptophol ++++ and indole-3-acetic acid + in the authors’ shared TLC table for S. cerevisiae NRRL Y-2034 and Z. priorianus SP-WISC 22. The authors attribute the direction to both species and give no individual isozyme or cofactor measurement. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |

## Limits And Additional Notes

- The amino acceptors were added to assay mixtures. Intracellular flux, isozyme dominance and compartmental metabolite transport remain unresolved.
- The 1982 X2180-series fractions were partially purified. The identity of each historical assayed polypeptide at sequence resolution remains unverified. Whole-cell complementation and PLP structural evidence retain distinct scopes.
- The PDC, ADH and compartmental findings retain the primary-source and preparation limits documented in the predecessor.
- The original paper identifies the substrate response of a yeast PDC preparation and leaves its strain and isozyme composition unspecified. The coupled assay measures NADH consumption and does not establish yeast reductase identity, direct CO2 measurements or in vivo flux.
- Table 3 jointly scores cultures of two named yeast strains. It gives no strain-separated numerical yield, reductase identity, donor measurement or flux partition. Indolepyruvate alone generated acid in the medium control. The input for the terminal reaction comes from the separate indoleacetaldehyde feeding row.
- The endpoint spectrum does not give a turnover rate, amino acceptor or electron donor. No indolepyruvate signal was detected under these conditions. The five-gene strain gave a small volumetric value despite the rounded normalized entry.
- Whole-cell observations retain their strain backgrounds. Chemical tracing does not assign the individual catalysts or establish transport between compartments.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T093311Z-tryptophan-yeast-isotope-evidence
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of tryptophan degradation
started_at: '2026-12-17T09:33:09.169661Z'
finished_at: '2026-12-17T09:33:11.251621Z'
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
summary: Labeled tryptophan yielded labeled tryptophol in IWD72. Production persisted
  after disrupting YDR380w alone or the three PDC genes together. The four-gene mutant
  gave no detectable tryptophol. The experiment distinguishes a group contribution
  from the activity of a particular Pdc isozyme.
source:
  git_revision: 280896bd70b30554e4e3a18031a8beb1afbfbb91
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
  - path: data/pathways/tryptophan-degradation.yaml
    sha256: 47ae4e7fb0836c55e2123de5d8ed6111dad10d2033c694685e65242938136fd2
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-ehrlich-isotopes-application.json
    sha256: 5eb94326f33976c3cdc1bdf34cd02bde29f689c5a95bbf2d60eff9f88f9e4374
    role: context
  - path: reviews/structured/20261215T214147Z-tryptophan-degradation-evidence-levels/review.yaml
    sha256: f43a9286b4baccefbd7f130cbe0bcd1bc684a2ea1b6e1431550ae893ee15dcf6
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
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/kgx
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
  summary: 8422 passed, 3 skipped, 22 warnings in 7120.08s (1:58:40)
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
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
  snapshot_sha256: 47ae4e7fb0836c55e2123de5d8ed6111dad10d2033c694685e65242938136fd2
  summary: The record has 145 top-level edges and 26 references. The reaction directions,
    endpoint identities and prediction labels retain their prior scope. The revised
    evidence distinguishes substrate tracing, product identity and strain-level observations.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-tryptophan-degradation-evidence-levels/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: context_only
  snapshot_sha256: f43a9286b4baccefbd7f130cbe0bcd1bc684a2ea1b6e1431550ae893ee15dcf6
  summary: The paired aminotransferase finding remains resolved by the earlier assays.
    Individual Pdc substrate activities and the six proposed reductase and donor combinations
    remain open.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214
  locator: .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/final-output-checks.json
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-ehrlich-isotopes-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
  snapshot_sha256: 5eb94326f33976c3cdc1bdf34cd02bde29f689c5a95bbf2d60eff9f88f9e4374
  summary: The isotope spectrum establishes flux from tryptophan to the alcohol at
    the culture level. Earlier assays separately establish transamination with defined
    amino acceptors and biochemical activity on indolepyruvate. The spectrum alone
    does not demonstrate a detectable pool of that intermediate.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Labeled tryptophan yielded labeled tryptophol in IWD72. Production persisted
    after disrupting YDR380w alone or the three PDC genes together. The four-gene
    mutant gave no detectable tryptophol. The experiment distinguishes a group contribution
    from the activity of a particular Pdc isozyme.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - tryptophol-trace
  - tryptophol-genetics
  - alcohol-panel
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The isotope spectrum establishes flux from tryptophan to the alcohol at
    the culture level. Earlier assays separately establish transamination with defined
    amino acceptors and biochemical activity on indolepyruvate. The spectrum alone
    does not demonstrate a detectable pool of that intermediate. The normalized and
    volumetric columns distinguish the quadruple mutant from the quintuple mutant.
    The growth curves and genotypes limit comparison. The leucine deletion table supplies
    no tryptophan-specific reductase measurements.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - tryptophol-trace
  - tryptophol-genetics
  - alcohol-panel
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The paired aminotransferase finding remains resolved by the earlier assays.
    Individual Pdc substrate activities and the six proposed reductase and donor combinations
    remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - tryptophol-trace
  - tryptophol-genetics
  - alcohol-panel
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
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
  disposition_reason: Original 1982 and 1998 assays support tryptophan transamination
    with 2-oxoglutarate by native aminotransferase I and with phenylpyruvate by native
    aminotransferase II. The molecular assignments come from independent mutant genetics
    and cloned S. cerevisiae genomic material. The induced fraction failed to use
    2-oxoglutarate under the tested conditions. The generic annotation remains attributed.
- finding_id: pdc-decarboxylase
  issue_key: tryptophan-20261212-pdc-decarboxylase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve pdc decarboxylase substrate-specific support
  description: Schütz et al. directly measured indolepyruvate turnover in a yeast
    PDC preparation. Its isozyme composition was unspecified. The Dickinson genetic
    results support the PDC-family/ARO10 contribution to tryptophol. Individual Pdc1,
    Pdc5 and Pdc6 substrate capability remains unresolved.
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
- finding_id: aldehyde-reductase
  issue_key: tryptophan-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Identify the yeast reductase and cofactor pair for indole-3-acetaldehyde
  description: Controlled precursor feeding establishes that S. cerevisiae NRRL Y-2034
    cultures convert indole-3-acetaldehyde to tryptophol. The qualitative table is
    shared with Z. priorianus. No reductase was isolated and no pyridine nucleotide
    was assayed. The imported assignments for six isozyme-specific reactions still
    require gene- and donor-specific evidence.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-tryptophan-degradation-evidence-levels
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- Whole-cell observations retain their strain backgrounds. Chemical tracing does not
  assign the individual catalysts or establish transport between compartments.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
