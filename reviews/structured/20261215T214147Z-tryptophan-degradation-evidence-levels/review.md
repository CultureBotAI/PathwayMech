# Scientific successor review of tryptophan degradation

- Review: 20261215T214147Z-tryptophan-degradation-evidence-levels
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Precursor-fed yeast formed tryptophol. The culture experiment identified neither the reductase nor its nucleotide donor. The multi-ADH genetic experiment tabulates the leucine substrate and reports the other amino acids collectively. An untyped yeast PDC preparation turned over indolepyruvate. Whole-cell complementation supports family participation and the direct Aro10 experiment supports its individual activity. Pdc1, Pdc5 and Pdc6 retain source-specific predicted activities. The source-specific review also identified 10 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-214 | data/pathways/tryptophan-degradation.yaml | maintained | tryptophan degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-214 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-214 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-214.

Precursor-fed yeast formed tryptophol. The culture experiment identified neither the reductase nor its nucleotide donor. The multi-ADH genetic experiment tabulates the leucine substrate and reports the other amino acids collectively. An untyped yeast PDC preparation turned over indolepyruvate. Whole-cell complementation supports family participation and the direct Aro10 experiment supports its individual activity. Pdc1, Pdc5 and Pdc6 retain source-specific predicted activities. The source-specific review also identified 10 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-214.

The preparation produced a sigmoidal response to indolepyruvate with S0.5 of 0.7 mM and kcat of 3.81 ± 0.24 per second. The direct preparation-level substrate evidence complements the source-model gene assignments and independent whole-cell genetics. Previously verified aromatic aminotransferase substrate pairings retain their separate evidence. The 1973 feeding experiment independently supplies the terminal aldehyde and detects tryptophol in yeast cultures. Its six modeled reaction occurrences share this organism-level material observation. The original publisher PDF supplies the yeast PDC definition on p. 2322, the assay readout on p. 2324 and the Figure 5 data, fit and caption on p. 2327. The protein named in the introduction is a sequence comparator. No particular yeast Pdc isozyme is identified as the Figure 5 material. Horse liver alcohol dehydrogenase was the auxiliary enzyme for indolepyruvate. Rosazza et al. identify both yeast cultures on p. 99. Table 3 on p. 101 reports their shared qualitative outcomes, and p. 103 explicitly attributes the conversion to both. Table 2 measures tryptophan metabolism quantitatively only in Z. priorianus. The 93% conversion printed on p. 101 therefore has no bearing on the S. cerevisiae yield. The source-specific review also identified 10 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-214.

The record page and KGX export identify 19 relationships as predictions, including 10 additional cofactor assignments. Carry forward the resolved aminotransferase finding. The indolepyruvate substrate is now independently supported for the yeast PDC preparation. The individual Pdc1, Pdc5 and Pdc6 assignments and the separate yeast aldehyde-reductase assignments remain open. The aldehyde-to-alcohol direction now has an independent S. cerevisiae culture observation. Individual enzyme and cofactor contributions remain open. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-214.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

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

The candidate fulfills the primary pair and construct action for edge-087, edge-043. Retain the preparation-specific limits and separate generic annotation during final validation.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-pdc-decarboxylase

Retain the family-level biochemical evidence on the three substrate edges. Verify each gene-specific enzyme assignment with a preparation of known identity and a direct indolepyruvate assay.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-aldehyde-reductase

Use a defined yeast enzyme and measured donor to test the individual reductase assignments. Preserve the separate controls and qualitative outcome reported for whole cultures.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/tryptophan-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 145 top-level edges, 0 detailed contexts, and 26 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The record page and KGX export identify 19 relationships as predictions, including 10 additional cofactor assignments. Carry forward the resolved aminotransferase finding. The indolepyruvate substrate is now independently supported for the yeast PDC preparation. The individual Pdc1, Pdc5 and Pdc6 assignments and the separate yeast aldehyde-reductase assignments remain open. The aldehyde-to-alcohol direction now has an independent S. cerevisiae culture observation. Individual enzyme and cofactor contributions remain open. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The preparation produced a sigmoidal response to indolepyruvate with S0.5 of 0.7 mM and kcat of 3.81 ± 0.24 per second. The direct preparation-level substrate evidence complements the source-model gene assignments and independent whole-cell genetics. Previously verified aromatic aminotransferase substrate pairings retain their separate evidence. The 1973 feeding experiment independently supplies the terminal aldehyde and detects tryptophol in yeast cultures. Its six modeled reaction occurrences share this organism-level material observation. |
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
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-tryptophan-degradation-evidence-levels
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of tryptophan degradation
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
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
summary: Precursor-fed yeast formed tryptophol. The culture experiment identified
  neither the reductase nor its nucleotide donor. The multi-ADH genetic experiment
  tabulates the leucine substrate and reports the other amino acids collectively.
  An untyped yeast PDC preparation turned over indolepyruvate. Whole-cell complementation
  supports family participation and the direct Aro10 experiment supports its individual
  activity. Pdc1, Pdc5 and Pdc6 retain source-specific predicted activities. The source-specific
  review also identified 10 cofactor assignments that rely on indirect evidence. The
  reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate
  responses in yeast extracts; the numerical affinities and subunit occupancy were
  unreported.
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
  - path: data/pathways/tryptophan-degradation.yaml
    sha256: eb55d904d3e1ba87ff673c74dfdcc9de34258bf49cea43a52dbfe7dc6a7aeb32
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases/review.yaml
    sha256: 5387a556f2fe91621188778d5c28bdad15c38ee1882ad4b3d3959a618101d23b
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
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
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
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: eb55d904d3e1ba87ff673c74dfdcc9de34258bf49cea43a52dbfe7dc6a7aeb32
  summary: The current native record has 145 top-level edges, 0 detailed contexts,
    and 26 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 5387a556f2fe91621188778d5c28bdad15c38ee1882ad4b3d3959a618101d23b
  summary: The record page and KGX export identify 19 relationships as predictions,
    including 10 additional cofactor assignments. Carry forward the resolved aminotransferase
    finding. The indolepyruvate substrate is now independently supported for the yeast
    PDC preparation. The individual Pdc1, Pdc5 and Pdc6 assignments and the separate
    yeast aldehyde-reductase assignments remain open. The aldehyde-to-alcohol direction
    now has an independent S. cerevisiae culture observation. Individual enzyme and
    cofactor contributions remain open. The cofactor assignments retain their experimental
    or similarity-based scope. No finding disposition changed in the cofactor review.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214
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
  summary: The preparation produced a sigmoidal response to indolepyruvate with S0.5
    of 0.7 mM and kcat of 3.81 ± 0.24 per second. The direct preparation-level substrate
    evidence complements the source-model gene assignments and independent whole-cell
    genetics. Previously verified aromatic aminotransferase substrate pairings retain
    their separate evidence. The 1973 feeding experiment independently supplies the
    terminal aldehyde and detects tryptophol in yeast cultures. Its six modeled reaction
    occurrences share this organism-level material observation.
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
  summary: Precursor-fed yeast formed tryptophol. The culture experiment identified
    neither the reductase nor its nucleotide donor. The multi-ADH genetic experiment
    tabulates the leucine substrate and reports the other amino acids collectively.
    An untyped yeast PDC preparation turned over indolepyruvate. Whole-cell complementation
    supports family participation and the direct Aro10 experiment supports its individual
    activity. Pdc1, Pdc5 and Pdc6 retain source-specific predicted activities. The
    source-specific review also identified 10 cofactor assignments that rely on indirect
    evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine
    diphosphate responses in yeast extracts; the numerical affinities and subunit
    occupancy were unreported.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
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
  summary: The preparation produced a sigmoidal response to indolepyruvate with S0.5
    of 0.7 mM and kcat of 3.81 ± 0.24 per second. The direct preparation-level substrate
    evidence complements the source-model gene assignments and independent whole-cell
    genetics. Previously verified aromatic aminotransferase substrate pairings retain
    their separate evidence. The 1973 feeding experiment independently supplies the
    terminal aldehyde and detects tryptophol in yeast cultures. Its six modeled reaction
    occurrences share this organism-level material observation. The original publisher
    PDF supplies the yeast PDC definition on p. 2322, the assay readout on p. 2324
    and the Figure 5 data, fit and caption on p. 2327. The protein named in the introduction
    is a sequence comparator. No particular yeast Pdc isozyme is identified as the
    Figure 5 material. Horse liver alcohol dehydrogenase was the auxiliary enzyme
    for indolepyruvate. Rosazza et al. identify both yeast cultures on p. 99. Table
    3 on p. 101 reports their shared qualitative outcomes, and p. 103 explicitly attributes
    the conversion to both. Table 2 measures tryptophan metabolism quantitatively
    only in Z. priorianus. The 93% conversion printed on p. 101 therefore has no bearing
    on the S. cerevisiae yield. The source-specific review also identified 10 cofactor
    assignments that rely on indirect evidence. The reciprocal-deletion experiment
    directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts;
    the numerical affinities and subunit occupancy were unreported.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The record page and KGX export identify 19 relationships as predictions,
    including 10 additional cofactor assignments. Carry forward the resolved aminotransferase
    finding. The indolepyruvate substrate is now independently supported for the yeast
    PDC preparation. The individual Pdc1, Pdc5 and Pdc6 assignments and the separate
    yeast aldehyde-reductase assignments remain open. The aldehyde-to-alcohol direction
    now has an independent S. cerevisiae culture observation. Individual enzyme and
    cofactor contributions remain open. The cofactor assignments retain their experimental
    or similarity-based scope. No finding disposition changed in the cofactor review.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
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
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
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
  evidence_ids:
  - native
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
  - predecessor
  normalization_reason: The exact pair-specific experiments, native preparations and
    molecular assignment were inspected and the positive edges are bounded to those
    measurements.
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
  evidence_ids:
  - native
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
  - predecessor
  normalization_reason: The new primary experiment supports a reaction substrate and
    is cited on each PDC substrate occurrence. Assigning the assay to an individual
    gene would require the preparation identity.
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
  evidence_ids:
  - native
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - scpdc-indolepyruvate
  - rosazza-yeast-aldehyde-feeding
  - pdc5-thdp-extracts
  - predecessor
  normalization_reason: The organism-level experiment supports the substrate and product
    roles shared across six occurrences. The separate yeast PDC assay used horse liver
    alcohol dehydrogenase as its coupling enzyme. Neither experiment demonstrably
    identifies the enzyme in the yeast cultures.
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
actions:
- action_id: resolve-aminotransferase
  description: The candidate fulfills the primary pair and construct action for edge-087,
    edge-043. Retain the preparation-specific limits and separate generic annotation
    during final validation.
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
  description: Use a defined yeast enzyme and measured donor to test the individual
    reductase assignments. Preserve the separate controls and qualitative outcome
    reported for whole cultures.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
