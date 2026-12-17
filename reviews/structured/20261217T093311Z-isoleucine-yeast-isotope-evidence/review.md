# Scientific successor review of Isoleucine degradation

- Review: 20261217T093311Z-isoleucine-yeast-isotope-evidence
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-17T09:33:09.169661Z
- Finished UTC: 2026-12-17T09:33:11.251621Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Uniform labeling connects isoleucine, its branched keto acid and 2-methylbutanol in IWD72. The triple PDC mutant retained alcohol production, whereas the five-gene mutant did not. The spectrum leaves the compartment of the keto acid and the reductase unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 280896bd70b30554e4e3a18031a8beb1afbfbb91.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP178 | data/pathways/isoleucine-degradation.yaml | maintained | Isoleucine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/kgx | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP178 | 8422 passed, 3 skipped, 22 warnings in 7120.08s (1:58:40) |
| git diff --check | passed | True | WikiPathways:WP178 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP178.

Uniform labeling connects isoleucine, its branched keto acid and 2-methylbutanol in IWD72. The triple PDC mutant retained alcohol production, whereas the five-gene mutant did not. The spectrum leaves the compartment of the keto acid and the reductase unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP178.

The first step in Fig. 2 is a branched-chain aminotransferase reaction with 2-oxoglutarate. The tracer identifies the downstream carbon skeleton, while the independently assayed Bat1 and Bat2 reactions establish enzyme capability. The genetic series distinguishes a retained route to the alcohol from its loss in the quintuple mutant. The counts are strain-specific. The alcohol endpoint cannot distinguish NADH from NADPH or discriminate between the candidate reductases.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: WikiPathways:WP178.

Transport from mitochondrial Bat1 to cytosolic decarboxylation remains unresolved. The six forward NADH assignments lack individual biochemical and cellular support. The previous uncertainty over the Gre2-labeled NADPH panel remains.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP178.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### aminotransferase: Mitochondrial transfer from the Bat1 reaction remains unresolved

major / open / confirmed; issue key: isoleucine-degradation-20261212-aminotransferase.

The in vitro data identify the catabolic activity of both isoforms. The remaining localization question concerns passage of the keto acid between mitochondrial Bat1 and downstream cytosolic reactions.

Disposition: The previously demonstrated in vitro Bat1 and Bat2 reactions retain their own evidence. The current aldehyde assays do not address transport from mitochondrial Bat1.

### aldehyde-reductase: Individual NADH-dependent isozyme contributions remain unresolved

major / open / confirmed; issue key: isoleucine-degradation-20261212-aldehyde-reductase.

The grant reports low Adh1 activity with 2-methylbutanal and leaves the donor and exact preparation unspecified. Ford measured the aldehyde with NADH in a commercial yeast ADH preparation without isozyme assignment. The Gre2-labelled NADPH result and the purified Ypr1/Adh6/Adh7 NADPH assays support a separate route. The six individual forward NADH assignments and native mitochondrial contributions remain unresolved.

Disposition: The forward aldehyde comparison narrows the Adh1 substrate question, but its donor is unknown. The prior six-isozyme NADH question and compartmental contributions remain open.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Retain the two purified-enzyme assignments and their construct-specific experimental details. Seek direct evidence of keto-acid transport if connecting the mitochondrial Bat1 reaction to downstream cytosolic chemistry.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

### resolve-aldehyde-reductase

Retain the low Adh1 forward signal with its donor unspecified, the donor-specific but incompletely characterized Gre2 panel, and the independently purified NADPH preparations. Seek matched individual forward NADH assays and experimental evidence for physiological mitochondrial transfer.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/isoleucine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 71 top-level edges and 38 references. The reaction directions, endpoint identities and prediction labels retain their prior scope. The revised evidence distinguishes substrate tracing, product identity and strain-level observations. |
| predecessor | reviews/structured/20261215T214147Z-isoleucine-degradation-evidence-levels/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Transport from mitochondrial Bat1 to cytosolic decarboxylation remains unresolved. The six forward NADH assignments lack individual biochemical and cellular support. The previous uncertainty over the Gre2-labeled NADPH panel remains. |
| projection | Final generated record page and KGX export for WikiPathways:WP178; .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-ehrlich-isotopes-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The first step in Fig. 2 is a branched-chain aminotransferase reaction with 2-oxoglutarate. The tracer identifies the downstream carbon skeleton, while the independently assayed Bat1 and Bat2 reactions establish enzyme capability. |
| isoleucine-label | PMID:10753893; Dickinson et al. (2000), Fig. 1, p. 10938, wild-type Results and Fig. 2, p. 10939. | supports | Uniformly labeled isoleucine gave α-keto-β-methylvalerate, α-methylbutyrate and 2-methylbutanol labeled at every position. The authors identified a labeled leucine contaminant in the feed. The alternate routes share the keto acid. |
| isoleucine-genetics | PMID:10753893; Table I, p. 10938, and Table II, p. 10940, genotypes and paired GC-MS columns by carbon source. | supports | YSH5.127.-17C, JRD815–6.1 and 56.9.2 yielded 396, 145 and 0 µg/mL 2-methylbutanol on ethanol. The three PDC genes were disrupted in all three strains. The remaining two carry additional disruptions in YDL080c alone or YDL080c and YDR380w. |
| alcohol-panel | PMID:12499363; Dickinson et al. (2003), Table I, p. 8029, Table IV, p. 8033, and first paragraph on p. 8034. | context_only | The measured product in Table IV is isoamyl alcohol from leucine. Other single amino acid results were grouped in the text. The authors could not recover a haploid defective in all six genes. The table cannot resolve an individual isoleucine reductase or donor. |
| primary | PMID:12210903; Wiley ten-page version of record, printed pp. 1088–1093. Recombinant purification, Table 2 kinetics, Table 3 comparison and Table 4 cell extracts. | supports | S150-2B Ypr1p expressed as an N-terminal His-tagged protein in E. coli reduced the aldehyde. Deleting YPR1 reduced extract activity by 48.4% at 1 mM aldehyde and pH 6.6. |
| adh6-adh7 | PMID:11742541, PMID:12423374, hdl:10803/3550; Institutional thesis containing both published articles, PDF pp. 54 and 80, Table 2 of each. Chapter IV pp. 95–96 and Figure 10. | supports | Adh6 and Adh7 had relative NADPH-dependent reduction rates of 92% and 89% with 2-methylbutanal in the two assays. The native adh6 deletion comparison gave similar volatile profiles. |
| bat-kinetics | PMID:35699439; NCBI original JATS, Materials and Methods, recombinant BCAT purification and enzyme assay, Table 2 (Ile rows). | supports | The truncated Bat1 reference construct and full-length Bat2 each showed isoleucine turnover with apparent Km of 0.220 and 0.119 mM, respectively. |
| adh1-oxidation | PMID:8463307; Printed p. 7796, Table V, Sc I row, highest tested concentrations panel and footnote a. | supports | WT Adh1 had no measurable oxidation of (S)- or racemic 2-methyl-1-butanol up to 100 mM. The assay used NAD+. |
| source-definition | GO:0032018, RHEA:84375, RHEA:84377; Rhea release 142 original RDF, reaction direction table, five native chemical components. GO release 2026-07-26 cross-reference and separate ChEBI 255 replay. | supports | The approved family specifies the exact substrates, products and coefficients of the NADPH-dependent activity. The direction reverses the alcohol oxidation equation. |
| ypr1-identity | UniProtKB:Q12458; Reviewed UniProt release entry 186, full JSON, gene and organism, catalytic activity, evidence and phenotype. | supports | S288c YPR1 is linked to the Ford and Ellis activity assay. The physiological direction has separately graded evidence. |
| gre2-reference | UniProtKB:Q12068; Reviewed entry 178, taxon 559292, locus YOL151W, SGD:S000005511 and cross-references. EMBL Z48239 ProteinId CAA88277.1 is the counterpart of CAA88277 in grant Table 1. | supports | GRE2 maps to the S288C reference product with 342 amino acids. The source-specific substrate measurements are separate primary evidence. This gene-list join does not identify the preparation used in Figure 30. |
| patent-adh1-forward | google.patent:US9080188B2; Original issued PDF, sheet 28 of 78, Figure 27, three bars, Figure 27 description and Example 7. | supports | S. cerevisiae Adh1 showed 3 U/min/mg with 2-methylbutanal versus 15,800 with acetaldehyde and 3,800 with butyraldehyde, using the units printed on the figure. The donor, alcohol measurement and precise preparation are unspecified. |
| patent-gre2-nadph | google.patent:US9080188B2; Original issued PDF, sheet 31 of 78, Figure 30, NADPH oxidation axis and symbol labels, Table 1 protein accessions, Figure 30 description and Example 7. | supports | Figure 30 and its figure description identify Gre2. Approximately 295 mU/min was read from the 2-methylbutanal curve at 5 mM. The comparator for 3-methylbutanal was approximately 385 mU/min. The assay does not report alcohol recovery, a fitted Km or a panel-specific purification. Example 7 references Figures 30 and 31 while discussing Adh6. The figure label and the inconsistency are documented. |
| patent-adh6-kinetics | google.patent:US9080188B2; Example 7; original grant sheets 29–30, Figures 28–29. The upper Figure 28 graph is explicitly titled for the branched aldehyde, and the lower graph is titled for acetaldehyde. The brief description reverses their letter order. | supports | A yeast Adh6-overexpression extract had reported NADPH-dependent activity with 2-methylbutanal. A separate affinity-purified His-Adh6 preparation gave apparent Km values of 0.36 mM for the branched aldehyde and 0.58 mM for acetaldehyde. The purified comparison followed A340 with 0.5 mM NADPH. Figure 29B shows a higher Vmax for the branched aldehyde. |
| patent-adh7-extract | google.patent:US9080188B2; Example 7, screening of the two separate TEF-driven yeast overexpression extracts and subsequent affinity purification of Adh6. | supports | The authors specify 2-methylbutanal and NADPH for the Adh7-expressing yeast crude extract. They report no numerical rate or background subtraction for that Adh7 extract. This observation has a different preparation from the earlier purified Adh7 study. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |

## Limits And Additional Notes

- The named enantiomer of the 2-methylbutanal tested in the reductase assays was unspecified.
- The S150 extract comparison measured reductase activity. It provides no fractional estimate of the integrated flux in growing cells.
- The FY834α/FY18 volatile comparison used arbitrary units and is specific to its isoleucine culture conditions.
- The previously documented measurements of decarboxylases and the cytosolic handoffs retain their construct and compartment limits.
- The grant gives no donor or identifiable purification for its Adh1 comparison. One cannot combine that observation with the unassigned commercial NADH preparation to infer purified Adh1/NADH turnover.
- Figure 30 measures NADPH oxidation. It omits a panel-specific construct, purification, fitted Km, error estimate, substrate-free blank and direct alcohol readout. Example 7 also cites that figure while interpreting Adh6, despite the Gre2 figure label and matching figure description. The accession join identifies the S. cerevisiae gene-list entry. It cannot decide whether Gre2 or Adh6 produced the plotted activity or identify the assay preparation’s donor strain.
- The abstract and Results call the first reaction decarboxylation. Fig. 2 shows transamination. The BCAAT arrow and its substrate pair agree with the independent transaminase assays. The carbon trace does not establish the stereochemistry of the assay aldehyde.
- Whole-cell observations retain their strain backgrounds. Chemical tracing does not assign the individual catalysts or establish transport between compartments.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T093311Z-isoleucine-yeast-isotope-evidence
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Isoleucine degradation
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
summary: Uniform labeling connects isoleucine, its branched keto acid and 2-methylbutanol
  in IWD72. The triple PDC mutant retained alcohol production, whereas the five-gene
  mutant did not. The spectrum leaves the compartment of the keto acid and the reductase
  unresolved.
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
  - path: data/pathways/isoleucine-degradation.yaml
    sha256: bad145ad661d590b47735f585a1b65ed692797db92534285b381a949ae45bb57
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-ehrlich-isotopes-application.json
    sha256: 5eb94326f33976c3cdc1bdf34cd02bde29f689c5a95bbf2d60eff9f88f9e4374
    role: context
  - path: reviews/structured/20261215T214147Z-isoleucine-degradation-evidence-levels/review.yaml
    sha256: 7c84aa8b1474fcdf89df236edb0e5ce8451502031a3378ea17689c9539231bce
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
- target_id: WikiPathways:WP178
  path: data/pathways/isoleucine-degradation.yaml
  label: Isoleucine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP178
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
  - WikiPathways:WP178
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8422 passed, 3 skipped, 22 warnings in 7120.08s (1:58:40)
  target_ids:
  - WikiPathways:WP178
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP178
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/isoleucine-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
  snapshot_sha256: bad145ad661d590b47735f585a1b65ed692797db92534285b381a949ae45bb57
  summary: The record has 71 top-level edges and 38 references. The reaction directions,
    endpoint identities and prediction labels retain their prior scope. The revised
    evidence distinguishes substrate tracing, product identity and strain-level observations.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-isoleucine-degradation-evidence-levels/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: context_only
  snapshot_sha256: 7c84aa8b1474fcdf89df236edb0e5ce8451502031a3378ea17689c9539231bce
  summary: Transport from mitochondrial Bat1 to cytosolic decarboxylation remains
    unresolved. The six forward NADH assignments lack individual biochemical and cellular
    support. The previous uncertainty over the Gre2-labeled NADPH panel remains.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP178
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
  summary: The first step in Fig. 2 is a branched-chain aminotransferase reaction
    with 2-oxoglutarate. The tracer identifies the downstream carbon skeleton, while
    the independently assayed Bat1 and Bat2 reactions establish enzyme capability.
- evidence_id: isoleucine-label
  kind: primary_source
  reference: PMID:10753893
  locator: Dickinson et al. (2000), Fig. 1, p. 10938, wild-type Results and Fig. 2,
    p. 10939.
  snapshot_sha256: 18fea32084ff63f7ed1d919aabc05c5155d2626e662b17a89636bb1e54051378
  summary: Uniformly labeled isoleucine gave α-keto-β-methylvalerate, α-methylbutyrate
    and 2-methylbutanol labeled at every position. The authors identified a labeled
    leucine contaminant in the feed. The alternate routes share the keto acid.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: isoleucine-genetics
  kind: primary_source
  reference: PMID:10753893
  locator: Table I, p. 10938, and Table II, p. 10940, genotypes and paired GC-MS columns
    by carbon source.
  snapshot_sha256: 18fea32084ff63f7ed1d919aabc05c5155d2626e662b17a89636bb1e54051378
  summary: YSH5.127.-17C, JRD815–6.1 and 56.9.2 yielded 396, 145 and 0 µg/mL 2-methylbutanol
    on ethanol. The three PDC genes were disrupted in all three strains. The remaining
    two carry additional disruptions in YDL080c alone or YDL080c and YDR380w.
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
    a haploid defective in all six genes. The table cannot resolve an individual isoleucine
    reductase or donor.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: context_only
- evidence_id: primary
  kind: primary_source
  reference: PMID:12210903
  locator: Wiley ten-page version of record, printed pp. 1088–1093. Recombinant purification,
    Table 2 kinetics, Table 3 comparison and Table 4 cell extracts.
  support: supports
  snapshot_sha256: c12add99baf101b2c8851fbae5dc4e5d6c2e177496608c72f30d8b220ce605e5
  summary: S150-2B Ypr1p expressed as an N-terminal His-tagged protein in E. coli
    reduced the aldehyde. Deleting YPR1 reduced extract activity by 48.4% at 1 mM
    aldehyde and pH 6.6.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adh6-adh7
  kind: primary_source
  reference: PMID:11742541, PMID:12423374, hdl:10803/3550
  locator: Institutional thesis containing both published articles, PDF pp. 54 and
    80, Table 2 of each. Chapter IV pp. 95–96 and Figure 10.
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: Adh6 and Adh7 had relative NADPH-dependent reduction rates of 92% and 89%
    with 2-methylbutanal in the two assays. The native adh6 deletion comparison gave
    similar volatile profiles.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bat-kinetics
  kind: primary_source
  reference: PMID:35699439
  locator: NCBI original JATS, Materials and Methods, recombinant BCAT purification
    and enzyme assay, Table 2 (Ile rows).
  support: supports
  snapshot_sha256: 6dceeda8084a8af854ba294f894bedb578a35ed52702f1c947b4d4f7e51bd042
  summary: The truncated Bat1 reference construct and full-length Bat2 each showed
    isoleucine turnover with apparent Km of 0.220 and 0.119 mM, respectively.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adh1-oxidation
  kind: primary_source
  reference: PMID:8463307
  locator: Printed p. 7796, Table V, Sc I row, highest tested concentrations panel
    and footnote a.
  support: supports
  snapshot_sha256: ccd1e391c8accaf925680a14b3d872b3b3487ce0c6e0f1abec66221e19bf27a2
  summary: WT Adh1 had no measurable oxidation of (S)- or racemic 2-methyl-1-butanol
    up to 100 mM. The assay used NAD+.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: source-definition
  kind: database
  reference: GO:0032018, RHEA:84375, RHEA:84377
  locator: Rhea release 142 original RDF, reaction direction table, five native chemical
    components. GO release 2026-07-26 cross-reference and separate ChEBI 255 replay.
  support: supports
  snapshot_sha256: 7b0718ee37ebb0f4e0d5f36e10cbe02a9b50c69b2774675b34355b0836310d87
  summary: The approved family specifies the exact substrates, products and coefficients
    of the NADPH-dependent activity. The direction reverses the alcohol oxidation
    equation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ypr1-identity
  kind: database
  reference: UniProtKB:Q12458
  locator: Reviewed UniProt release entry 186, full JSON, gene and organism, catalytic
    activity, evidence and phenotype.
  support: supports
  snapshot_sha256: 09264ba29cf70f69ef0566f4a7b5fc05a7b5fa3e56f1b57482efc805aae4b20c
  summary: S288c YPR1 is linked to the Ford and Ellis activity assay. The physiological
    direction has separately graded evidence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-reference
  kind: database
  reference: UniProtKB:Q12068
  locator: Reviewed entry 178, taxon 559292, locus YOL151W, SGD:S000005511 and cross-references.
    EMBL Z48239 ProteinId CAA88277.1 is the counterpart of CAA88277 in grant Table
    1.
  support: supports
  snapshot_sha256: 6fd4b20e980363ab0645ff8d83a9fa9d5c529312ffc0dd3e666c17c504f57d88
  summary: GRE2 maps to the S288C reference product with 342 amino acids. The source-specific
    substrate measurements are separate primary evidence. This gene-list join does
    not identify the preparation used in Figure 30.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-adh1-forward
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Original issued PDF, sheet 28 of 78, Figure 27, three bars, Figure 27 description
    and Example 7.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: S. cerevisiae Adh1 showed 3 U/min/mg with 2-methylbutanal versus 15,800
    with acetaldehyde and 3,800 with butyraldehyde, using the units printed on the
    figure. The donor, alcohol measurement and precise preparation are unspecified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-gre2-nadph
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Original issued PDF, sheet 31 of 78, Figure 30, NADPH oxidation axis and
    symbol labels, Table 1 protein accessions, Figure 30 description and Example 7.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: Figure 30 and its figure description identify Gre2. Approximately 295 mU/min
    was read from the 2-methylbutanal curve at 5 mM. The comparator for 3-methylbutanal
    was approximately 385 mU/min. The assay does not report alcohol recovery, a fitted
    Km or a panel-specific purification. Example 7 references Figures 30 and 31 while
    discussing Adh6. The figure label and the inconsistency are documented.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-adh6-kinetics
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Example 7; original grant sheets 29–30, Figures 28–29. The upper Figure
    28 graph is explicitly titled for the branched aldehyde, and the lower graph is
    titled for acetaldehyde. The brief description reverses their letter order.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: A yeast Adh6-overexpression extract had reported NADPH-dependent activity
    with 2-methylbutanal. A separate affinity-purified His-Adh6 preparation gave apparent
    Km values of 0.36 mM for the branched aldehyde and 0.58 mM for acetaldehyde. The
    purified comparison followed A340 with 0.5 mM NADPH. Figure 29B shows a higher
    Vmax for the branched aldehyde.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: patent-adh7-extract
  kind: primary_source
  reference: google.patent:US9080188B2
  locator: Example 7, screening of the two separate TEF-driven yeast overexpression
    extracts and subsequent affinity purification of Adh6.
  support: supports
  snapshot_sha256: ef0f9b33dea67b57db68cacd710ed8a6f33a875d5882f3c67e8719af7e75a818
  summary: The authors specify 2-methylbutanal and NADPH for the Adh7-expressing yeast
    crude extract. They report no numerical rate or background subtraction for that
    Adh7 extract. This observation has a different preparation from the earlier purified
    Adh7 study.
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
  summary: Uniform labeling connects isoleucine, its branched keto acid and 2-methylbutanol
    in IWD72. The triple PDC mutant retained alcohol production, whereas the five-gene
    mutant did not. The spectrum leaves the compartment of the keto acid and the reductase
    unresolved.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
  - isoleucine-label
  - isoleucine-genetics
  - alcohol-panel
  - primary
  - adh6-adh7
  - bat-kinetics
  - adh1-oxidation
  - source-definition
  - ypr1-identity
  - gre2-reference
  - patent-adh1-forward
  - patent-gre2-nadph
  - patent-adh6-kinetics
  - patent-adh7-extract
  - pdc5-thdp-extracts
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The first step in Fig. 2 is a branched-chain aminotransferase reaction
    with 2-oxoglutarate. The tracer identifies the downstream carbon skeleton, while
    the independently assayed Bat1 and Bat2 reactions establish enzyme capability.
    The genetic series distinguishes a retained route to the alcohol from its loss
    in the quintuple mutant. The counts are strain-specific. The alcohol endpoint
    cannot distinguish NADH from NADPH or discriminate between the candidate reductases.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
  - isoleucine-label
  - isoleucine-genetics
  - alcohol-panel
  - primary
  - adh6-adh7
  - bat-kinetics
  - adh1-oxidation
  - source-definition
  - ypr1-identity
  - gre2-reference
  - patent-adh1-forward
  - patent-gre2-nadph
  - patent-adh6-kinetics
  - patent-adh7-extract
  - pdc5-thdp-extracts
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Transport from mitochondrial Bat1 to cytosolic decarboxylation remains
    unresolved. The six forward NADH assignments lack individual biochemical and cellular
    support. The previous uncertainty over the Gre2-labeled NADPH panel remains.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
  - isoleucine-label
  - isoleucine-genetics
  - alcohol-panel
  - primary
  - adh6-adh7
  - bat-kinetics
  - adh1-oxidation
  - source-definition
  - ypr1-identity
  - gre2-reference
  - patent-adh1-forward
  - patent-gre2-nadph
  - patent-adh6-kinetics
  - patent-adh7-extract
  - pdc5-thdp-extracts
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: isoleucine-degradation-20261212-aminotransferase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Mitochondrial transfer from the Bat1 reaction remains unresolved
  description: The in vitro data identify the catabolic activity of both isoforms.
    The remaining localization question concerns passage of the keto acid between
    mitochondrial Bat1 and downstream cytosolic reactions.
  target_ids:
  - WikiPathways:WP178
  field_paths:
  - mechanistic_edges[causal-review-11]
  - mechanistic_edges[causal-review-12]
  - mechanistic_edges[isoleucine-transamination-handoff]
  - mechanistic_edges[id=causal-review-1]
  - mechanistic_edges[id=causal-review-2]
  - mechanistic_edges[id=causal-review-5]
  evidence_ids:
  - native
  - isoleucine-label
  - primary
  - adh6-adh7
  - bat-kinetics
  - adh1-oxidation
  - source-definition
  - ypr1-identity
  - gre2-reference
  - patent-adh1-forward
  - patent-gre2-nadph
  - patent-adh6-kinetics
  - patent-adh7-extract
  - pdc5-thdp-extracts
  - predecessor
  normalization_reason: The isotope study identifies the keto acid in supernatant
    without resolving the compartment, stereochemical state or a route from Bat1.
    The existing cytosolic handoff retains its Bat2 restriction.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001049Z-isoleucine-degradation-yeast-causal-graph
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-isoleucine-bat-ypr1-assays
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-isoleucine-degradation-evidence-levels
    finding_id: aminotransferase
  disposition_reason: The previously demonstrated in vitro Bat1 and Bat2 reactions
    retain their own evidence. The current aldehyde assays do not address transport
    from mitochondrial Bat1.
- finding_id: aldehyde-reductase
  issue_key: isoleucine-degradation-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual NADH-dependent isozyme contributions remain unresolved
  description: The grant reports low Adh1 activity with 2-methylbutanal and leaves
    the donor and exact preparation unspecified. Ford measured the aldehyde with NADH
    in a commercial yeast ADH preparation without isozyme assignment. The Gre2-labelled
    NADPH result and the purified Ypr1/Adh6/Adh7 NADPH assays support a separate route.
    The six individual forward NADH assignments and native mitochondrial contributions
    remain unresolved.
  target_ids:
  - WikiPathways:WP178
  field_paths:
  - mechanistic_edges[causal-review-8]
  - mechanistic_edges[causal-review-9]
  - mechanistic_edges[causal-review-10]
  - mechanistic_edges[added-P00330-catalysis]
  - mechanistic_edges[added-P00331-catalysis]
  - mechanistic_edges[added-P07246-catalysis]
  - mechanistic_edges[id=causal-review-4]
  - mechanistic_edges[id=nadph-reduction-material-4]
  evidence_ids:
  - native
  - isoleucine-label
  - isoleucine-genetics
  - alcohol-panel
  - primary
  - adh1-oxidation
  - ypr1-identity
  - adh6-adh7
  - gre2-reference
  - patent-adh1-forward
  - patent-gre2-nadph
  - predecessor
  normalization_reason: Whole-cell product labeling and GC-MS cannot select among
    the possible donors or identify individual ADH proteins. The independent NADPH
    measurements and the conflicting attribution of the Gre2 panel retain their earlier
    scopes.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001049Z-isoleucine-degradation-yeast-causal-graph
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-isoleucine-bat-ypr1-assays
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-isoleucine-degradation-evidence-levels
    finding_id: aldehyde-reductase
  disposition_reason: The forward aldehyde comparison narrows the Adh1 substrate question,
    but its donor is unknown. The prior six-isozyme NADH question and compartmental
    contributions remain open.
actions:
- action_id: resolve-aminotransferase
  description: Retain the two purified-enzyme assignments and their construct-specific
    experimental details. Seek direct evidence of keto-acid transport if connecting
    the mitochondrial Bat1 reaction to downstream cytosolic chemistry.
  finding_ids:
  - aminotransferase
  target_ids:
  - WikiPathways:WP178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
- action_id: resolve-aldehyde-reductase
  description: Retain the low Adh1 forward signal with its donor unspecified, the
    donor-specific but incompletely characterized Gre2 panel, and the independently
    purified NADPH preparations. Seek matched individual forward NADH assays and experimental
    evidence for physiological mitochondrial transfer.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - WikiPathways:WP178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
limitations:
- The named enantiomer of the 2-methylbutanal tested in the reductase assays was unspecified.
- The S150 extract comparison measured reductase activity. It provides no fractional
  estimate of the integrated flux in growing cells.
- The FY834α/FY18 volatile comparison used arbitrary units and is specific to its
  isoleucine culture conditions.
- The previously documented measurements of decarboxylases and the cytosolic handoffs
  retain their construct and compartment limits.
- The grant gives no donor or identifiable purification for its Adh1 comparison. One
  cannot combine that observation with the unassigned commercial NADH preparation
  to infer purified Adh1/NADH turnover.
- Figure 30 measures NADPH oxidation. It omits a panel-specific construct, purification,
  fitted Km, error estimate, substrate-free blank and direct alcohol readout. Example
  7 also cites that figure while interpreting Adh6, despite the Gre2 figure label
  and matching figure description. The accession join identifies the S. cerevisiae
  gene-list entry. It cannot decide whether Gre2 or Adh6 produced the plotted activity
  or identify the assay preparation’s donor strain.
- The abstract and Results call the first reaction decarboxylation. Fig. 2 shows transamination.
  The BCAAT arrow and its substrate pair agree with the independent transaminase assays.
  The carbon trace does not establish the stereochemistry of the assay aldehyde.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-isoleucine-degradation-evidence-levels
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- Whole-cell observations retain their strain backgrounds. Chemical tracing does not
  assign the individual catalysts or establish transport between compartments.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
