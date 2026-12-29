# Scientific successor review of salvage pathways of pyrimidine ribonucleotides

- Review: 20261215T214147Z-yeast-pyrimidine-donor-specific-model-claims
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The graph retains ATP/CMP chemistry measured in commercial yeast preparations and now represents the separate GTP-initiated recombinant Ura6/CMP assay at its measured scope. The yeast uridylate-kinase papers report conflicting CMP specificity. The native catalyst for GTP/cytidine remains unverified. Four GO-CAM assignments for the locations and physiological pathway membership of ATP/CMP and GTP/cytidine phosphorylation are now labeled as predictions.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-RNT-SALV | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml | maintained | salvage pathways of pyrimidine ribonucleotides |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The graph retains ATP/CMP chemistry measured in commercial yeast preparations and now represents the separate GTP-initiated recombinant Ura6/CMP assay at its measured scope. The yeast uridylate-kinase papers report conflicting CMP specificity. The native catalyst for GTP/cytidine remains unverified. Four GO-CAM assignments for the locations and physiological pathway membership of ATP/CMP and GTP/cytidine phosphorylation are now labeled as predictions.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Four ATP/CMP material roles retain their original yeast-fraction evidence. The sequence-qualified recombinant Ura6 observation is linked to a separately balanced GTP/CMP reaction. The distinct ATP-dependent Urk1 cytidine activity retains its existing support. The complete six-page Kohno et al. original, the independently archived 16-page Haynie and Whitesides original, and the original 1955 survey distinguish ATP/CMP activity in commercial preparations from the 1990 G1906c SOC8 negative panel and 1992 molecular attribution. The 1983 chromatographic product control was dUDP. The 1990 brewer’s-yeast positive assay followed ADP indirectly. Facts 8, 18, 44 and 58 of the yeast GO-CAM assert the two activity locations and two process memberships. Kurtz and colleagues supplied ATP when assaying radiolabeled cytidine in crude extract. Commercial yeast fractions supported ATP/CMP chemistry. These experiments do not determine where the two modeled reactions occur in intact yeast.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The two donor-specific activities have explicit predictions for their location and physiological pathway membership. The yeast-fraction ATP/CMP reaction, the separate recombinant GTP/CMP observation and the Urk1 ATP/cytidine measurement retain their experimental support. Both predecessor findings remain open.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### gtp-cytidine-catalyst: GTP-dependent cytidine kinase has no validated catalyst

major / open / confirmed; issue key: pyrimidine-salvage-20261212-gtp-cytidine-catalyst.

The issued native CYTIDINEKIN-RXN explicitly consumes GTP. Current Urk1 annotation and inspected primary assays support ATP; the original catalyst edge is quarantined and a separate ATP activity added. No GTP-specific turnover experiment or alternative yeast catalyst has been inspected.

### ura6-cmp-specificity: ATP-dependent CMP phosphorylation by molecularly identified native yeast Ura6 remains disputed

major / open / confirmed; issue key: pyrimidine-salvage-20261212-ura6-cmp-specificity.

The two commercial ATP/CMP preparations are not sequence-identified. The SOC8 negative panel, a positive 1992 author report without matched full methods, and the recombinant GTP/CMP coupled assay remain distinct. The active graph confines the gene-specific positive relation to the recombinant GTP/CMP system.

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
| native | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 100 top-level edges, 0 detailed contexts, and 31 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-yeast-ura6-1990-atp-acceptor-screen/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The two donor-specific activities have explicit predictions for their location and physiological pathway membership. The yeast-fraction ATP/CMP reaction, the separate recombinant GTP/CMP observation and the Urk1 ATP/cytidine measurement retain their experimental support. Both predecessor findings remain open. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_YEAST-RNT-SALV; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Four ATP/CMP material roles retain their original yeast-fraction evidence. The sequence-qualified recombinant Ura6 observation is linked to a separately balanced GTP/CMP reaction. The distinct ATP-dependent Urk1 cytidine activity retains its existing support. |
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

## Limits And Additional Notes

- The commercial baker’s-yeast and brewer’s-yeast samples have no reported strain, sequence or gene identifier. The 1983 gel provides apparent homogeneity, and the 1990 brewer’s-yeast preparation contains several kinase activities.
- The 1983 kinetic comparison was spectrophotometric, and the 1990 brewer’s-yeast assay followed coupled ADP formation. Direct chromatographic identification of CDP in those two ATP/CMP assays remains unverified.
- The 1990 SOC8 panel has no quantified CMP detection limit. Full matched methods for the 1992 and 1993 enzyme studies, native S288C ATP/CMP flux and the independent GTP-specific cytidine kinase remain unresolved.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-yeast-pyrimidine-donor-specific-model-claims
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of salvage pathways of pyrimidine ribonucleotides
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
summary: The graph retains ATP/CMP chemistry measured in commercial yeast preparations
  and now represents the separate GTP-initiated recombinant Ura6/CMP assay at its
  measured scope. The yeast uridylate-kinase papers report conflicting CMP specificity.
  The native catalyst for GTP/cytidine remains unverified. Four GO-CAM assignments
  for the locations and physiological pathway membership of ATP/CMP and GTP/cytidine
  phosphorylation are now labeled as predictions.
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
  - path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    sha256: 4a5cd8294076b3eb8915bb776a5d58145aa1341ef7015f25a9ef6605d0e8869a
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-yeast-ura6-1990-atp-acceptor-screen/review.yaml
    sha256: cee796ab7be19ff654ee5ee2fad2004fb5897147aaec2cb29e829ef5c7813f99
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
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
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
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 4a5cd8294076b3eb8915bb776a5d58145aa1341ef7015f25a9ef6605d0e8869a
  summary: The current native record has 100 top-level edges, 0 detailed contexts,
    and 31 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-yeast-ura6-1990-atp-acceptor-screen/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: cee796ab7be19ff654ee5ee2fad2004fb5897147aaec2cb29e829ef5c7813f99
  summary: The two donor-specific activities have explicit predictions for their location
    and physiological pathway membership. The yeast-fraction ATP/CMP reaction, the
    separate recombinant GTP/CMP observation and the Urk1 ATP/cytidine measurement
    retain their experimental support. Both predecessor findings remain open.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_YEAST-RNT-SALV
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
  summary: Four ATP/CMP material roles retain their original yeast-fraction evidence.
    The sequence-qualified recombinant Ura6 observation is linked to a separately
    balanced GTP/CMP reaction. The distinct ATP-dependent Urk1 cytidine activity retains
    its existing support.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The graph retains ATP/CMP chemistry measured in commercial yeast preparations
    and now represents the separate GTP-initiated recombinant Ura6/CMP assay at its
    measured scope. The yeast uridylate-kinase papers report conflicting CMP specificity.
    The native catalyst for GTP/cytidine remains unverified. Four GO-CAM assignments
    for the locations and physiological pathway membership of ATP/CMP and GTP/cytidine
    phosphorylation are now labeled as predictions.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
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
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Four ATP/CMP material roles retain their original yeast-fraction evidence.
    The sequence-qualified recombinant Ura6 observation is linked to a separately
    balanced GTP/CMP reaction. The distinct ATP-dependent Urk1 cytidine activity retains
    its existing support. The complete six-page Kohno et al. original, the independently
    archived 16-page Haynie and Whitesides original, and the original 1955 survey
    distinguish ATP/CMP activity in commercial preparations from the 1990 G1906c SOC8
    negative panel and 1992 molecular attribution. The 1983 chromatographic product
    control was dUDP. The 1990 brewer’s-yeast positive assay followed ADP indirectly.
    Facts 8, 18, 44 and 58 of the yeast GO-CAM assert the two activity locations and
    two process memberships. Kurtz and colleagues supplied ATP when assaying radiolabeled
    cytidine in crude extract. Commercial yeast fractions supported ATP/CMP chemistry.
    These experiments do not determine where the two modeled reactions occur in intact
    yeast.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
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
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The two donor-specific activities have explicit predictions for their location
    and physiological pathway membership. The yeast-fraction ATP/CMP reaction, the
    separate recombinant GTP/CMP observation and the Urk1 ATP/cytidine measurement
    retain their experimental support. Both predecessor findings remain open.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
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
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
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
  description: The issued native CYTIDINEKIN-RXN explicitly consumes GTP. Current
    Urk1 annotation and inspected primary assays support ATP; the original catalyst
    edge is quarantined and a separate ATP activity added. No GTP-specific turnover
    experiment or alternative yeast catalyst has been inspected.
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
  normalization_reason: The imported donor-specific chemical model persists without
    a verified physiological catalyst or activity compartment. The ATP-cytidine Urk1
    activity is independently retained.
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
- finding_id: ura6-cmp-specificity
  issue_key: pyrimidine-salvage-20261212-ura6-cmp-specificity
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: ATP-dependent CMP phosphorylation by molecularly identified native yeast
    Ura6 remains disputed
  description: The two commercial ATP/CMP preparations are not sequence-identified.
    The SOC8 negative panel, a positive 1992 author report without matched full methods,
    and the recombinant GTP/CMP coupled assay remain distinct. The active graph confines
    the gene-specific positive relation to the recombinant GTP/CMP system.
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
  normalization_reason: Keep the native ATP/CMP question open after removing the unqualified
    gene relation.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-yeast-ura6-1990-atp-acceptor-screen
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
