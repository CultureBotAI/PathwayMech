# Scientific successor review of L-tyrosine degradation III

- Review: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A separate crystalline yeast ADH preparation and strain 5 extract support aromatic aldehyde reduction with NADH. The five named yeast isozymes are source-model assignments. The ScPDC1-complemented IME677 culture produced tyrosol. This assigns a cellular contribution and leaves the individual 4-hydroxyphenylpyruvate decarboxylation reaction inferred. The source model assigns Pdc6 and Pdc5. The isolated Aro10 activity and the strain 5 preparation do not identify either isozyme as the catalyst. The source-specific review also identified 9 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4108 | data/pathways/l-tyrosine-degradation-iii.yaml | maintained | L-tyrosine degradation III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4108 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4108 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

A separate crystalline yeast ADH preparation and strain 5 extract support aromatic aldehyde reduction with NADH. The five named yeast isozymes are source-model assignments. The ScPDC1-complemented IME677 culture produced tyrosol. This assigns a cellular contribution and leaves the individual 4-hydroxyphenylpyruvate decarboxylation reaction inferred. The source model assigns Pdc6 and Pdc5. The isolated Aro10 activity and the strain 5 preparation do not identify either isozyme as the catalyst. The source-specific review also identified 9 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

The source locators distinguish the isolated aldehyde derivative, coupled extract balance, manometric CO₂ measurements, NADH absorbance and HPLC measurements of extracellular tyrosol. The ScPDC1 qualifier identifies the tested culture and distinguishes the separate extract experiment. The earlier evidence for Aro8 and Aro9 remains specific to its original donors and acceptors. The original 1958 facsimiles identify Departmental strain 5 and distinguish ether-extractable phenol from its residual aldehyde fraction. The 1960 printed assay tables distinguish the extract from the purified carboxylase and its two assay conditions and the commercial crystalline dehydrogenase. The 2021 article identifies IME677 and IME667 separately and gives the extracellular tyrosol measurement and yield. The source-specific review also identified 9 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-4108.

The record page and KGX export identify 17 relationships as predictions, including 9 additional cofactor assignments. The prior aromatic aminotransferase finding remains resolved under its pair-specific assays. The PDC and ADH findings narrow to individual gene assignments, cofactor use and compartment-specific flux. Direct chemical observations at preparation level and the IME677 whole-cell result leave these protein-specific questions open. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### aminotransferase: Verify exact aromatic aminotransferase substrate pairs

major / resolved / confirmed; issue key: tyrosine-20261212-aminotransferase.

Original 1982 and 1998 assays support tyrosine transamination with 2-oxoglutarate by native aminotransferase I and with pyruvate by native aminotransferase II. The molecular assignments come from independent mutant genetics and cloned S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate under the tested conditions. The generic annotation remains attributed.

Disposition: Original 1982 and 1998 assays support tyrosine transamination with 2-oxoglutarate by native aminotransferase I and with pyruvate by native aminotransferase II. The molecular assignments come from independent mutant genetics and cloned S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate under the tested conditions. The generic annotation remains attributed.

### pdc-decarboxylase: Carboxylase preparation and Pdc1-complemented culture support the pathway while individual substrate turnover remains unresolved

major / open / confirmed; issue key: tyrosine-20261212-pdc-decarboxylase.

The strain 5 preparation released CO₂ from 4-hydroxyphenylpyruvate and IME677 produced tyrosol with ScPDC1 complementation. The 2021 extract experiment used different substrates. Neither series assigns direct aromatic ketoacid turnover to the three individual S288C PDC proteins.

### aldehyde-reductase: NADH-linked aldehyde reduction is demonstrated at preparation level and the contributions of the five ADH isozymes remain open

major / open / confirmed; issue key: tyrosine-20261212-aldehyde-reductase.

Strain 5 extract and a separate crystalline yeast alcohol dehydrogenase preparation oxidized NADH on aromatic aldehyde addition. The source-specific preparations had different reverse-reaction outcomes. The five modeled protein assignments, native flux and mitochondrial substrate supply remain unresolved.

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
| native | data/pathways/l-tyrosine-degradation-iii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 119 top-level edges, 0 detailed contexts, and 28 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T184330Z-tyrosol-physiological-and-enzyme-evidence/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The record page and KGX export identify 17 relationships as predictions, including 9 additional cofactor assignments. The prior aromatic aminotransferase finding remains resolved under its pair-specific assays. The PDC and ADH findings narrow to individual gene assignments, cofactor use and compartment-specific flux. Direct chemical observations at preparation level and the IME677 whole-cell result leave these protein-specific questions open. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4108; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The source locators distinguish the isolated aldehyde derivative, coupled extract balance, manometric CO₂ measurements, NADH absorbance and HPLC measurements of extracellular tyrosol. The ScPDC1 qualifier identifies the tested culture and distinguishes the separate extract experiment. The earlier evidence for Aro8 and Aro9 remains specific to its original donors and acceptors. |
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

## Limits And Additional Notes

- The 1958 strain 5 and the 2021 CEN.PK-derived strains have distinct provenance from the S288C reference entries.
- The 1958 phenol assay counts residual aldehyde. The 1960 crystalline preparation has unspecified isozyme composition and its absorbance assay follows NADH. The two reports distinguish reverse activity by preparation.
- The 2021 Pdc1-complemented culture supports whole-cell tyrosol production in an engineered glucose-grown system. Its separate extract assay tested pyruvate and unsubstituted phenylpyruvate.
- The historical carboxylase preparation did not identify a PDC gene or report an aldehyde recovery for its aromatic ketoacid assay. The native contributions of the modeled isozymes and the mitochondrial connections remain unresolved.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-tyrosine degradation III
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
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
summary: A separate crystalline yeast ADH preparation and strain 5 extract support
  aromatic aldehyde reduction with NADH. The five named yeast isozymes are source-model
  assignments. The ScPDC1-complemented IME677 culture produced tyrosol. This assigns
  a cellular contribution and leaves the individual 4-hydroxyphenylpyruvate decarboxylation
  reaction inferred. The source model assigns Pdc6 and Pdc5. The isolated Aro10 activity
  and the strain 5 preparation do not identify either isozyme as the catalyst. The
  source-specific review also identified 9 cofactor assignments that rely on indirect
  evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine
  diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy
  were unreported.
source:
  git_revision: 7e93a88214a2a1c81f38f44eff803bf5368e6e35
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: c495577457528ccae271d3648fed8d33a6f695d29c10f37876f6f9ab7cb02a39
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 18d280aa3c0d9dc6d5b7c49419e117bc7b524739a0deba7835ab42a7b8ee80c2
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 01dac66c338590c04b9cdb43d6a148ceae7e189c0d6e703bfea5cad34f99b1b9
    role: context
  - path: data/pathways/l-tyrosine-degradation-iii.yaml
    sha256: 19a01536f3a1abddc9d5eac022eca42ef5127df9cfed7f453f2f404d70dbd5c8
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T184330Z-tyrosol-physiological-and-enzyme-evidence/review.yaml
    sha256: 1f28a570fad0e146b21a51975248ee163f4a2dc379d068ae00d7475c9d194d47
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
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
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
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 19a01536f3a1abddc9d5eac022eca42ef5127df9cfed7f453f2f404d70dbd5c8
  summary: The current native record has 119 top-level edges, 0 detailed contexts,
    and 28 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T184330Z-tyrosol-physiological-and-enzyme-evidence/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 1f28a570fad0e146b21a51975248ee163f4a2dc379d068ae00d7475c9d194d47
  summary: The record page and KGX export identify 17 relationships as predictions,
    including 9 additional cofactor assignments. The prior aromatic aminotransferase
    finding remains resolved under its pair-specific assays. The PDC and ADH findings
    narrow to individual gene assignments, cofactor use and compartment-specific flux.
    Direct chemical observations at preparation level and the IME677 whole-cell result
    leave these protein-specific questions open. The cofactor assignments retain their
    experimental or similarity-based scope. No finding disposition changed in the
    cofactor review.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4108
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
  summary: The source locators distinguish the isolated aldehyde derivative, coupled
    extract balance, manometric CO₂ measurements, NADH absorbance and HPLC measurements
    of extracellular tyrosol. The ScPDC1 qualifier identifies the tested culture and
    distinguishes the separate extract experiment. The earlier evidence for Aro8 and
    Aro9 remains specific to its original donors and acceptors.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: A separate crystalline yeast ADH preparation and strain 5 extract support
    aromatic aldehyde reduction with NADH. The five named yeast isozymes are source-model
    assignments. The ScPDC1-complemented IME677 culture produced tyrosol. This assigns
    a cellular contribution and leaves the individual 4-hydroxyphenylpyruvate decarboxylation
    reaction inferred. The source model assigns Pdc6 and Pdc5. The isolated Aro10
    activity and the strain 5 preparation do not identify either isozyme as the catalyst.
    The source-specific review also identified 9 cofactor assignments that rely on
    indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and
    Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities
    and subunit occupancy were unreported.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - tyrosine-kradolfer
  - tyrosine-urrestarazu
  - tyrosine-iraqui
  - strain5-ketoacid
  - strain5-aldehyde
  - strain5-nadh
  - purified-carboxylase
  - crystalline-adh
  - ime677-tyrosol
  - ime667-extract
  - pdc5-thdp-extracts
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The source locators distinguish the isolated aldehyde derivative, coupled
    extract balance, manometric CO₂ measurements, NADH absorbance and HPLC measurements
    of extracellular tyrosol. The ScPDC1 qualifier identifies the tested culture and
    distinguishes the separate extract experiment. The earlier evidence for Aro8 and
    Aro9 remains specific to its original donors and acceptors. The original 1958
    facsimiles identify Departmental strain 5 and distinguish ether-extractable phenol
    from its residual aldehyde fraction. The 1960 printed assay tables distinguish
    the extract from the purified carboxylase and its two assay conditions and the
    commercial crystalline dehydrogenase. The 2021 article identifies IME677 and IME667
    separately and gives the extracellular tyrosol measurement and yield. The source-specific
    review also identified 9 cofactor assignments that rely on indirect evidence.
    The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate
    responses in yeast extracts; the numerical affinities and subunit occupancy were
    unreported.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - tyrosine-kradolfer
  - tyrosine-urrestarazu
  - tyrosine-iraqui
  - strain5-ketoacid
  - strain5-aldehyde
  - strain5-nadh
  - purified-carboxylase
  - crystalline-adh
  - ime677-tyrosol
  - ime667-extract
  - pdc5-thdp-extracts
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The record page and KGX export identify 17 relationships as predictions,
    including 9 additional cofactor assignments. The prior aromatic aminotransferase
    finding remains resolved under its pair-specific assays. The PDC and ADH findings
    narrow to individual gene assignments, cofactor use and compartment-specific flux.
    Direct chemical observations at preparation level and the IME677 whole-cell result
    leave these protein-specific questions open. The cofactor assignments retain their
    experimental or similarity-based scope. No finding disposition changed in the
    cofactor review.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - tyrosine-kradolfer
  - tyrosine-urrestarazu
  - tyrosine-iraqui
  - strain5-ketoacid
  - strain5-aldehyde
  - strain5-nadh
  - purified-carboxylase
  - crystalline-adh
  - ime677-tyrosol
  - ime667-extract
  - pdc5-thdp-extracts
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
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
    under the tested conditions. The generic annotation remains attributed.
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
  disposition_reason: Original 1982 and 1998 assays support tyrosine transamination
    with 2-oxoglutarate by native aminotransferase I and with pyruvate by native aminotransferase
    II. The molecular assignments come from independent mutant genetics and cloned
    S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate
    under the tested conditions. The generic annotation remains attributed.
- finding_id: pdc-decarboxylase
  issue_key: tyrosine-20261212-pdc-decarboxylase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Carboxylase preparation and Pdc1-complemented culture support the pathway
    while individual substrate turnover remains unresolved
  description: The strain 5 preparation released CO₂ from 4-hydroxyphenylpyruvate
    and IME677 produced tyrosol with ScPDC1 complementation. The 2021 extract experiment
    used different substrates. Neither series assigns direct aromatic ketoacid turnover
    to the three individual S288C PDC proteins.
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
- finding_id: aldehyde-reductase
  issue_key: tyrosine-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: NADH-linked aldehyde reduction is demonstrated at preparation level and the
    contributions of the five ADH isozymes remain open
  description: Strain 5 extract and a separate crystalline yeast alcohol dehydrogenase
    preparation oxidized NADH on aromatic aldehyde addition. The source-specific preparations
    had different reverse-reaction outcomes. The five modeled protein assignments,
    native flux and mitochondrial substrate supply remain unresolved.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T184330Z-tyrosol-physiological-and-enzyme-evidence
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
