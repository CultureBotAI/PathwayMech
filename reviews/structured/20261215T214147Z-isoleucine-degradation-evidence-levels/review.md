# Scientific successor review of Isoleucine degradation

- Review: 20261215T214147Z-isoleucine-degradation-evidence-levels
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The measured NADPH response in Figure 30 is labeled Gre2 in the figure and attributed to Adh6 in Example 7. Its assignment to Gre2 remains a prediction. The separate assays of the other NADPH reductases retain their individual evidence. Whole-cell ADH-family results span multiple amino acids. The purified NADPH enzymes and commercial NADH-active ADH preparation do not identify these five proteins on 2-methylbutanal with NADH. Adh1 showed low reported activity with 2-methylbutanal in a comparison with an unspecified cofactor. A separate reverse-direction test found no detectable turnover under its assay conditions. Neither result measures purified forward NADH use. The source-specific review also identified 12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP178 | data/pathways/isoleucine-degradation.yaml | maintained | Isoleucine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP178 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | WikiPathways:WP178 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP178.

The measured NADPH response in Figure 30 is labeled Gre2 in the figure and attributed to Adh6 in Example 7. Its assignment to Gre2 remains a prediction. The separate assays of the other NADPH reductases retain their individual evidence. Whole-cell ADH-family results span multiple amino acids. The purified NADPH enzymes and commercial NADH-active ADH preparation do not identify these five proteins on 2-methylbutanal with NADH. Adh1 showed low reported activity with 2-methylbutanal in a comparison with an unspecified cofactor. A separate reverse-direction test found no detectable turnover under its assay conditions. Neither result measures purified forward NADH use. The source-specific review also identified 12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP178.

The Adh1 edge now distinguishes source-assigned low forward activity from Green’s reverse-direction null and Ford’s NADH-positive commercial preparation. The graph records Figure 30’s Gre2 attribution with its conflicting Adh6 cross-reference and attaches the measured aldehyde and donor to the two NADPH input edges. The grant supplies separate yeast Adh6 and Adh7 crude-extract observations and affinity-purified His-Adh6 kinetics. The earlier purified Ypr1, Adh6 and Adh7 studies retain their own construct and assay scope. The original issued grant distinguishes the Fig. 27 Adh1 activity comparison from the measured NADPH oxidation in Fig. 30. Its Table 1 CAA88277 row explicitly names S. cerevisiae GRE2. UniProtKB Q12068 links the same CAA88277.1 accession. The Figure 30 label and figure description identify Gre2, while Example 7 also cites that figure when discussing Adh6. The source-specific review also identified 12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Explicit predecessor finding reassessment

completeness: concern. Targets: WikiPathways:WP178.

The record page and KGX export identify 19 relationships as predictions, including 12 additional cofactor assignments. Carry forward both open findings from the applied thirty-record isoleucine graph. The new Adh1 comparison specifies the branched aldehyde but omits the donor and precise protein preparation. The Gre2-labelled panel specifies NADPH. The exact enzyme in the preparation remains unresolved because Example 7 also cites this figure for Adh6. Neither experiment measures mitochondrial handoff. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP178.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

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
| native | data/pathways/isoleucine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 71 top-level edges, 0 detailed contexts, and 37 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-isoleucine-bat-ypr1-assays/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The record page and KGX export identify 19 relationships as predictions, including 12 additional cofactor assignments. Carry forward both open findings from the applied thirty-record isoleucine graph. The new Adh1 comparison specifies the branched aldehyde but omits the donor and precise protein preparation. The Gre2-labelled panel specifies NADPH. The exact enzyme in the preparation remains unresolved because Example 7 also cites this figure for Adh6. Neither experiment measures mitochondrial handoff. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review. |
| projection | Final generated record page and KGX export for WikiPathways:WP178; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The Adh1 edge now distinguishes source-assigned low forward activity from Green’s reverse-direction null and Ford’s NADH-positive commercial preparation. The graph records Figure 30’s Gre2 attribution with its conflicting Adh6 cross-reference and attaches the measured aldehyde and donor to the two NADPH input edges. The grant supplies separate yeast Adh6 and Adh7 crude-extract observations and affinity-purified His-Adh6 kinetics. The earlier purified Ypr1, Adh6 and Adh7 studies retain their own construct and assay scope. |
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
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-isoleucine-degradation-evidence-levels
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Isoleucine degradation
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
summary: The measured NADPH response in Figure 30 is labeled Gre2 in the figure and
  attributed to Adh6 in Example 7. Its assignment to Gre2 remains a prediction. The
  separate assays of the other NADPH reductases retain their individual evidence.
  Whole-cell ADH-family results span multiple amino acids. The purified NADPH enzymes
  and commercial NADH-active ADH preparation do not identify these five proteins on
  2-methylbutanal with NADH. Adh1 showed low reported activity with 2-methylbutanal
  in a comparison with an unspecified cofactor. A separate reverse-direction test
  found no detectable turnover under its assay conditions. Neither result measures
  purified forward NADH use. The source-specific review also identified 12 cofactor
  assignments that rely on indirect evidence. The reciprocal-deletion experiment directly
  compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical
  affinities and subunit occupancy were unreported.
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
  - path: data/pathways/isoleucine-degradation.yaml
    sha256: 8200f3782f08dcd906f49a471baa31fc952414db53c69c3e7871a2300c099db8
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-isoleucine-bat-ypr1-assays/review.yaml
    sha256: eff2a0c408bb23ccd9cc7c87101276ab186405273300ee7003d357401a497cc6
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
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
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
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 8200f3782f08dcd906f49a471baa31fc952414db53c69c3e7871a2300c099db8
  summary: The current native record has 71 top-level edges, 0 detailed contexts,
    and 37 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-isoleucine-bat-ypr1-assays/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: eff2a0c408bb23ccd9cc7c87101276ab186405273300ee7003d357401a497cc6
  summary: The record page and KGX export identify 19 relationships as predictions,
    including 12 additional cofactor assignments. Carry forward both open findings
    from the applied thirty-record isoleucine graph. The new Adh1 comparison specifies
    the branched aldehyde but omits the donor and precise protein preparation. The
    Gre2-labelled panel specifies NADPH. The exact enzyme in the preparation remains
    unresolved because Example 7 also cites this figure for Adh6. Neither experiment
    measures mitochondrial handoff. The cofactor assignments retain their experimental
    or similarity-based scope. No finding disposition changed in the cofactor review.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP178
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
  summary: The Adh1 edge now distinguishes source-assigned low forward activity from
    Green’s reverse-direction null and Ford’s NADH-positive commercial preparation.
    The graph records Figure 30’s Gre2 attribution with its conflicting Adh6 cross-reference
    and attaches the measured aldehyde and donor to the two NADPH input edges. The
    grant supplies separate yeast Adh6 and Adh7 crude-extract observations and affinity-purified
    His-Adh6 kinetics. The earlier purified Ypr1, Adh6 and Adh7 studies retain their
    own construct and assay scope.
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
  summary: The measured NADPH response in Figure 30 is labeled Gre2 in the figure
    and attributed to Adh6 in Example 7. Its assignment to Gre2 remains a prediction.
    The separate assays of the other NADPH reductases retain their individual evidence.
    Whole-cell ADH-family results span multiple amino acids. The purified NADPH enzymes
    and commercial NADH-active ADH preparation do not identify these five proteins
    on 2-methylbutanal with NADH. Adh1 showed low reported activity with 2-methylbutanal
    in a comparison with an unspecified cofactor. A separate reverse-direction test
    found no detectable turnover under its assay conditions. Neither result measures
    purified forward NADH use. The source-specific review also identified 12 cofactor
    assignments that rely on indirect evidence. The reciprocal-deletion experiment
    directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts;
    the numerical affinities and subunit occupancy were unreported.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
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
  summary: The Adh1 edge now distinguishes source-assigned low forward activity from
    Green’s reverse-direction null and Ford’s NADH-positive commercial preparation.
    The graph records Figure 30’s Gre2 attribution with its conflicting Adh6 cross-reference
    and attaches the measured aldehyde and donor to the two NADPH input edges. The
    grant supplies separate yeast Adh6 and Adh7 crude-extract observations and affinity-purified
    His-Adh6 kinetics. The earlier purified Ypr1, Adh6 and Adh7 studies retain their
    own construct and assay scope. The original issued grant distinguishes the Fig.
    27 Adh1 activity comparison from the measured NADPH oxidation in Fig. 30. Its
    Table 1 CAA88277 row explicitly names S. cerevisiae GRE2. UniProtKB Q12068 links
    the same CAA88277.1 accession. The Figure 30 label and figure description identify
    Gre2, while Example 7 also cites that figure when discussing Adh6. The source-specific
    review also identified 12 cofactor assignments that rely on indirect evidence.
    The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate
    responses in yeast extracts; the numerical affinities and subunit occupancy were
    unreported.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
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
  outcome: concern
  summary: The record page and KGX export identify 19 relationships as predictions,
    including 12 additional cofactor assignments. Carry forward both open findings
    from the applied thirty-record isoleucine graph. The new Adh1 comparison specifies
    the branched aldehyde but omits the donor and precise protein preparation. The
    Gre2-labelled panel specifies NADPH. The exact enzyme in the preparation remains
    unresolved because Example 7 also cites this figure for Adh6. Neither experiment
    measures mitochondrial handoff. The cofactor assignments retain their experimental
    or similarity-based scope. No finding disposition changed in the cofactor review.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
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
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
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
  evidence_ids:
  - native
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
  normalization_reason: The exact catalytic reactions were corroborated for defined
    protein preparations. They do not supply an intercompartment transport measurement.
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
  evidence_ids:
  - native
  - primary
  - adh1-oxidation
  - ypr1-identity
  - adh6-adh7
  - gre2-reference
  - patent-adh1-forward
  - patent-gre2-nadph
  - predecessor
  normalization_reason: Use the figure-specific cofactor and preparation for each
    claim. The purified Adh1 alcohol oxidation experiment concerns the reverse direction.
    The Gre2 assay does not establish Adh1/NADH turnover.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-isoleucine-bat-ypr1-assays
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
