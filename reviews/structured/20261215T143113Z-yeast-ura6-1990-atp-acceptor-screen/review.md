# Scientific successor review of salvage pathways of pyrimidine ribonucleotides

- Review: 20261215T143113Z-yeast-ura6-1990-atp-acceptor-screen
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The original 1990 Ura6 autoradiogram shows no visible diphosphate spot in the CMP lane of a radiolabelled ATP assay with a purified yeast fraction. The conflicting 1992 positive report and separate 2026 recombinant GTP/CMP assay retain distinct biochemical scopes. The 96-edge salvage graph still leaves the GTP-dependent cytidine kinase catalyst unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-RNT-SALV | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml | maintained | salvage pathways of pyrimidine ribonucleotides |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The original 1990 Ura6 autoradiogram shows no visible diphosphate spot in the CMP lane of a radiolabelled ATP assay with a purified yeast fraction. The conflicting 1992 positive report and separate 2026 recombinant GTP/CMP assay retain distinct biochemical scopes. The 96-edge salvage graph still leaves the GTP-dependent cytidine kinase catalyst unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Figure 5 names the CMP and dCMP lanes separately. Neither has a visible band at the diphosphate level. UMP and dUMP yield clear bands and ATP-only controls show no product at that position. The final Superose 12 fraction came from yeast strain G1906c carrying the YEp352-SOC8 plasmid. The paper reports 20 ng of purified fraction V with 0.5 mM radiolabelled ATP and 2.5 mM acceptor at 37 C for 10 min. The readout was labelled nucleoside diphosphate after TLC. The 1990 strain and native reference allele have no independently demonstrated sequence identity here. The authors classed UMP and dUMP as strong acceptors and GMP, dGMP and dTMP as weaker acceptors. Table III gives kinetic results for UMP, dUMP and dTMP. A numerical CMP detection threshold remains unavailable from the inspected panel, caption and Results. The 1992 indexed abstract reports sizeable CMP phosphorylation and lack of GMP phosphorylation. The 1993 indexed abstract reports positive and donor-specific activity with several substrates. Neither abstract resolves the source-specific detection limits. The 2026 recombinant ScURA6/EcAcK study monitors CTP production under GTP/AcP/CMP conditions.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Retain both immediate predecessor findings and their older occurrences. The 1990 evidence now identifies the preparation, radiolabelled ATP, separate CMP and dCMP lanes, assay conditions and observed CMP product bound. The quantitative threshold, 1992 and 1993 specificity methods and physiological ATP/CMP turnover remain open. The historical experiment supplied CMP and provides no catalyst assignment for the independent cytidine/GTP reaction.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### gtp-cytidine-catalyst: GTP-dependent cytidine kinase has no validated catalyst

major / open / confirmed; issue key: pyrimidine-salvage-20261212-gtp-cytidine-catalyst.

The issued native CYTIDINEKIN-RXN explicitly consumes GTP. Current Urk1 annotation and inspected primary assays support ATP; the original catalyst edge is quarantined and a separate ATP activity added. No GTP-specific turnover experiment or alternative yeast catalyst has been inspected.

### ura6-cmp-specificity: The historical ATP/CMP non-detection and positive CMP report remain preparation-specific

major / open / confirmed; issue key: pyrimidine-salvage-20261212-ura6-cmp-specificity.

The 1990 original defines a purified G1906c/YEp352-SOC8 preparation, a radiolabelled ATP donor and an explicit CMP lane without a visible diphosphate spot. The tested dCMP lane is distinct. The panel supplies a qualitative non-detection and its quantitative bound remains unknown. The 1992 report of CMP activity and the 1993 substrate panel still require original methods for matched comparison. The 2026 GTP/EcAcK assay measures CTP production in a different system. Native ATP-dependent CMP turnover remains uncertain.

## Recommended Actions And Acceptance Checks

### resolve-gtp-cytidine-catalyst

Inspect direct donor-specific yeast cytidine kinase experiments or exact source correction history. Preserve issued reaction identities while resolving or retiring the unsupported pathway role through native history.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

### resolve-ura6-cmp-specificity

Recover the 1992 positive CMP and 1993 substrate-panel Methods and tables. Compare preparation and allele identity, radiolabel or detection method, donor and acceptor, assay-specific detection limits and products. Seek a numerical bound for the 1990 CMP lane. Preserve separate GTP/CMP recombinant evidence and the independently unresolved GTP-dependent cytidine kinase.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 96 top-level edges, 0 detailed contexts, and 28 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T120535Z-pyrimidine-salvage-evidence-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain both immediate predecessor findings and their older occurrences. The 1990 evidence now identifies the preparation, radiolabelled ATP, separate CMP and dCMP lanes, assay conditions and observed CMP product bound. The quantitative threshold, 1992 and 1993 specificity methods and physiological ATP/CMP turnover remain open. The historical experiment supplied CMP and provides no catalyst assignment for the independent cytidine/GTP reaction. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_YEAST-RNT-SALV; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Figure 5 names the CMP and dCMP lanes separately. Neither has a visible band at the diphosphate level. UMP and dUMP yield clear bands and ATP-only controls show no product at that position. The final Superose 12 fraction came from yeast strain G1906c carrying the YEp352-SOC8 plasmid. The paper reports 20 ng of purified fraction V with 0.5 mM radiolabelled ATP and 2.5 mM acceptor at 37 C for 10 min. The readout was labelled nucleoside diphosphate after TLC. The 1990 strain and native reference allele have no independently demonstrated sequence identity here. |
| ura6-1990-figure5 | PMID:2172245; Original Figure 5 on printed p. 19124, CMP and dCMP lanes, internal ATP-only controls and UMP/dUMP positive lanes. The named journal article is the source of the independently preserved Semantic Scholar figure crop. | supports | Direct inspection of the original 1990 lane labels and diphosphate migration zone finds no visible CMP spot under those conditions. Identical raster bytes were returned by both the original figure object and its CDN. |
| ura6-1990-assay | PMID:2172245; Original printed pp. 19123–19125, Table I and Figure 3 purification, Figure 5 legend and Results, and Table III selected acceptors. Bound digest is for selected PDF page-text extraction from the public copy. | supports | The original article names strain G1906c/YEp352-SOC8, final fraction V, radiolabelled ATP, nucleotide concentrations and duration. Table III reports no CMP kinetics. |
| 1992-positive-abstract | PMID:1333436; Indexed authors’ abstract in Europe PMC, verified against the archived publisher abstract. The article Methods and quantitative rates were unavailable. | supports | The authors report significant CMP activity and no GMP activity. The abstract does not provide enough information to match the 1990 preparation and detection conditions. |

## Limits And Additional Notes

- The public six-page 1990 paper was read through a PDF text extraction and the original Fig. 5 crop was separately inspected. The captured extraction omits the miniprint on the last two pages. The figure demonstrates a visual non-detection and does not quantify its numerical threshold.
- The 1992 and 1993 full Methods and paired quantitative thresholds remain unverified. Donor preference measured with UMP does not establish the activity of an untested donor/acceptor pair.
- The assay does not determine physiological branch flux. The 2026 construct junctions and assay pH discrepancy retain their original limitations. GTP-dependent cytidine kinase identification and other inherited Fur1/transport limits remain open. This scientific assessment is a self-review.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-yeast-ura6-1990-atp-acceptor-screen
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of salvage pathways of pyrimidine ribonucleotides
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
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
summary: The original 1990 Ura6 autoradiogram shows no visible diphosphate spot in
  the CMP lane of a radiolabelled ATP assay with a purified yeast fraction. The conflicting
  1992 positive report and separate 2026 recombinant GTP/CMP assay retain distinct
  biochemical scopes. The 96-edge salvage graph still leaves the GTP-dependent cytidine
  kinase catalyst unresolved.
source:
  git_revision: 55efc0b5d23d60b71dfcc3681438f9ff54771012
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e51da6a8a7b52f3eb58b316a5f4ce1e3582dad89180e97674028061bd132f2c0
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    sha256: 71eb75e6acaab977728d52558db4636d6f877711db8ac000ca0fd73589dec788
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T120535Z-pyrimidine-salvage-evidence-followup/review.yaml
    sha256: 9db15adb5bb9c689af0360643e73941bd111b71f08fe7af4cba50aa8e97647b7
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 6b405883e9f4acc68a659cc2f880510cf522294f664a2fcfe1d513af97851484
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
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
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 71eb75e6acaab977728d52558db4636d6f877711db8ac000ca0fd73589dec788
  summary: The current native record has 96 top-level edges, 0 detailed contexts,
    and 28 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T120535Z-pyrimidine-salvage-evidence-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 9db15adb5bb9c689af0360643e73941bd111b71f08fe7af4cba50aa8e97647b7
  summary: Retain both immediate predecessor findings and their older occurrences.
    The 1990 evidence now identifies the preparation, radiolabelled ATP, separate
    CMP and dCMP lanes, assay conditions and observed CMP product bound. The quantitative
    threshold, 1992 and 1993 specificity methods and physiological ATP/CMP turnover
    remain open. The historical experiment supplied CMP and provides no catalyst assignment
    for the independent cytidine/GTP reaction.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_YEAST-RNT-SALV
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
  summary: Figure 5 names the CMP and dCMP lanes separately. Neither has a visible
    band at the diphosphate level. UMP and dUMP yield clear bands and ATP-only controls
    show no product at that position. The final Superose 12 fraction came from yeast
    strain G1906c carrying the YEp352-SOC8 plasmid. The paper reports 20 ng of purified
    fraction V with 0.5 mM radiolabelled ATP and 2.5 mM acceptor at 37 C for 10 min.
    The readout was labelled nucleoside diphosphate after TLC. The 1990 strain and
    native reference allele have no independently demonstrated sequence identity here.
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The original 1990 Ura6 autoradiogram shows no visible diphosphate spot
    in the CMP lane of a radiolabelled ATP assay with a purified yeast fraction. The
    conflicting 1992 positive report and separate 2026 recombinant GTP/CMP assay retain
    distinct biochemical scopes. The 96-edge salvage graph still leaves the GTP-dependent
    cytidine kinase catalyst unresolved.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - ura6-1990-figure5
  - ura6-1990-assay
  - 1992-positive-abstract
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Figure 5 names the CMP and dCMP lanes separately. Neither has a visible
    band at the diphosphate level. UMP and dUMP yield clear bands and ATP-only controls
    show no product at that position. The final Superose 12 fraction came from yeast
    strain G1906c carrying the YEp352-SOC8 plasmid. The paper reports 20 ng of purified
    fraction V with 0.5 mM radiolabelled ATP and 2.5 mM acceptor at 37 C for 10 min.
    The readout was labelled nucleoside diphosphate after TLC. The 1990 strain and
    native reference allele have no independently demonstrated sequence identity here.
    The authors classed UMP and dUMP as strong acceptors and GMP, dGMP and dTMP as
    weaker acceptors. Table III gives kinetic results for UMP, dUMP and dTMP. A numerical
    CMP detection threshold remains unavailable from the inspected panel, caption
    and Results. The 1992 indexed abstract reports sizeable CMP phosphorylation and
    lack of GMP phosphorylation. The 1993 indexed abstract reports positive and donor-specific
    activity with several substrates. Neither abstract resolves the source-specific
    detection limits. The 2026 recombinant ScURA6/EcAcK study monitors CTP production
    under GTP/AcP/CMP conditions.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - ura6-1990-figure5
  - ura6-1990-assay
  - 1992-positive-abstract
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain both immediate predecessor findings and their older occurrences.
    The 1990 evidence now identifies the preparation, radiolabelled ATP, separate
    CMP and dCMP lanes, assay conditions and observed CMP product bound. The quantitative
    threshold, 1992 and 1993 specificity methods and physiological ATP/CMP turnover
    remain open. The historical experiment supplied CMP and provides no catalyst assignment
    for the independent cytidine/GTP reaction.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - ura6-1990-figure5
  - ura6-1990-assay
  - 1992-positive-abstract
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
  - mechanistic_edges
  evidence_ids:
  - native
  - ura6-1990-figure5
  - ura6-1990-assay
  - 1992-positive-abstract
  - predecessor
  normalization_reason: Formal reaction balance, gene identity and generic annotations
    do not establish substrate- and donor-specific enzymology.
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
- finding_id: ura6-cmp-specificity
  issue_key: pyrimidine-salvage-20261212-ura6-cmp-specificity
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The historical ATP/CMP non-detection and positive CMP report remain preparation-specific
  description: The 1990 original defines a purified G1906c/YEp352-SOC8 preparation,
    a radiolabelled ATP donor and an explicit CMP lane without a visible diphosphate
    spot. The tested dCMP lane is distinct. The panel supplies a qualitative non-detection
    and its quantitative bound remains unknown. The 1992 report of CMP activity and
    the 1993 substrate panel still require original methods for matched comparison.
    The 2026 GTP/EcAcK assay measures CTP production in a different system. Native
    ATP-dependent CMP turnover remains uncertain.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - ura6-1990-figure5
  - ura6-1990-assay
  - 1992-positive-abstract
  - predecessor
  normalization_reason: The source resolves one historical preparation and its qualitative
    ATP/CMP endpoint. Different donors, preparations and readouts preclude a quantitative
    cross-study consensus.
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
  description: Recover the 1992 positive CMP and 1993 substrate-panel Methods and
    tables. Compare preparation and allele identity, radiolabel or detection method,
    donor and acceptor, assay-specific detection limits and products. Seek a numerical
    bound for the 1990 CMP lane. Preserve separate GTP/CMP recombinant evidence and
    the independently unresolved GTP-dependent cytidine kinase.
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
- The public six-page 1990 paper was read through a PDF text extraction and the original
  Fig. 5 crop was separately inspected. The captured extraction omits the miniprint
  on the last two pages. The figure demonstrates a visual non-detection and does not
  quantify its numerical threshold.
- The 1992 and 1993 full Methods and paired quantitative thresholds remain unverified.
  Donor preference measured with UMP does not establish the activity of an untested
  donor/acceptor pair.
- The assay does not determine physiological branch flux. The 2026 construct junctions
  and assay pH discrepancy retain their original limitations. GTP-dependent cytidine
  kinase identification and other inherited Fur1/transport limits remain open. This
  scientific assessment is a self-review.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T120535Z-pyrimidine-salvage-evidence-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
