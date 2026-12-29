# Scientific successor review of fatty acid oxidation pathway

- Review: 20261215T184330Z-yeast-fatty-acid-diene-entry
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T18:43:15.650707Z
- Finished UTC: 2026-12-15T18:43:30.030763Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Seven new edges connect an assayed upstream sequence to the yeast fatty-acid oxidation graph. The 1999 C20 reaction and the later C12 reporter do not identify a unique native catalyst.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8d16bfe68a3c27297fe81cd5b11a8676d5192330.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-FAO-PWY | data/pathways/fatty-acid-oxidation-pathway.yaml | maintained | fatty acid oxidation pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36) |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

Seven new edges connect an assayed upstream sequence to the yeast fatty-acid oxidation graph. The 1999 C20 reaction and the later C12 reporter do not identify a unique native catalyst.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The original source distinguishes the eci1-deletion coupled assay from the dci1-deletion conversion assay. The graph uses the correct Rhea orientation, balances the represented equations and maps the C20 3,5 intermediate to the precise parent class. Two original JBC PDFs and the 2005 article as reproduced in the author’s dissertation supply primary observations. The 2009 negative result remains specific to its purified protein and C8 substrate. Release 142 RDF and live Rhea status were compared separately from ChEBI-255 structure and class information.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

Resolve the supported C20 upstream chemical handoff. Carry forward the distinct major native-catalyst finding and its outstanding experimental requirements.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### dci1-branch-continuity: The C20 assay establishes an upstream route to the diene substrate

major / resolved / confirmed; issue key: fao-yeast-20261213-dci1-branch-continuity.

Endogenous oxidase activity in yeast lysate and a Δ2-to-Δ3 isomerization generate a C20 3,5-diene for the added reporter. The graph now connects the upstream steps to the chemically defined C20 and class-level substrates. The two downstream alternatives retain their existing construct and geometry limits.

Disposition: The C20 sequence is supported by the original mixed-preparation assay, ChEBI structures and approved Rhea equations. The graph labels the rat reporter and keeps the independent native catalyst question open.

### dci1-catalyst-assignment: The native catalyst for the yeast diene isomerization remains unresolved

major / open / confirmed; issue key: fao-yeast-20261214-dci1-catalyst-assignment.

The purified C8 negative result and the positive C20 enriched-extract result concern distinct substrates and preparations. The 2005 PHA reporter retained substantial signal after DCI1 deletion with rumenic acid. Its C12 intermediate has different geometry and the reporter does not isolate a catalyst.

## Recommended Actions And Acceptance Checks

### resolve-dci1-branch-continuity

The C20 upstream sequence, material coefficients and connection to the formal diene-substrate class are now explicit. Retain the mixed preparation, reporter enzyme and lack of measured native flux.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

### resolve-dci1-catalyst-assignment

Seek a matched native or purified yeast preparation with controlled C20 and C8 substrates and structural product identification to resolve the enzyme assignment. Keep the independent PHA, growth and coupled-assay readouts distinct.

- Inspect primary evidence that directly establishes the protein responsible for the declared dienoyl-isomerization reaction, with exact construct and substrate scope.
- Do not transfer heterologous complementation, crude-lysate activity or a negative tagged-protein assay to an unqualified native-protein claim.
- Apply supported corrections through managed history and save a linked scientific successor.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/fatty-acid-oxidation-pathway.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 128 top-level edges, 0 detailed contexts, and 46 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T000329Z-fao-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Resolve the supported C20 upstream chemical handoff. Carry forward the distinct major native-catalyst finding and its outstanding experimental requirements. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_YEAST-FAO-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The original source distinguishes the eci1-deletion coupled assay from the dci1-deletion conversion assay. The graph uses the correct Rhea orientation, balances the represented equations and maps the C20 3,5 intermediate to the precise parent class. |
| coupled-c20-entry | PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514; Original JBC Table I and Enzyme Assays p. 24515; Results below Fig. 5 on p. 24519. | supports | In oleate-grown BJ1991 eci1-deletion lysates, endogenous Pox1 supplied the 2,5 intermediate and the DCI1-enriched extract supported formation of the 3,5 intermediate. The reporter reaction used excess purified recombinant rat di-isomerase. |
| c20-extract-traces | PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514; Original Fig. 5A–C, Table III and accompanying Results p. 24519. | supports | The C20 diene assay in the dci1-deletion background showed a flat vector trace, an A300 increase in the enriched yAG851 soluble extract at 6 nmol/min/mg and a separate rat positive control. Wild-type-like growth in the single dci1 deletion did not establish an obligatory native reaction. |
| fox2-utilization | PMID:11032827 https://doi.org/10.1074/jbc.M003305200; Original JBC Fig. 5 p. 900 and Figs. 6–7 p. 901, accompanying Results and strain table. | supports | The clearing assays compare two substrate geometries, deletion backgrounds, and native and rat complementation constructs. They support a possible direct downstream route in the reported yeast context. |
| rumenic-reporter | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Original published article reproduced in UFRGS dissertation, pp. 205, 208–211; Fig. 5, especially the values beneath each histogram. | supports | After rumenic acid feeding, the PHA reporter gave 16.1 ± 2.4 in wild type, 8.2 ± 1.1 in dci1Δ and 11.8 ± 1.7 in dci1Δ sps19Δ, in the figure’s PHA/dry-weight units × 10⁻⁴. The proposed 3Z,5E C12 intermediate is distinct from the C20 3E,5Z substrate. |
| c20-chemical-roles | Rhea release 142, RHEA:45230 and RHEA:45225; Directional and master RDF objects, substrate and product side URIs and contains1 participants. | supports | The approved Δ2-to-Δ3 and C20 di-isomerization equations identify the formal material roles. The first is oriented right-to-left relative to its master, and the second left-to-right. |
| c20-class | CHEBI:85090 https://www.ebi.ac.uk/chebi/CHEBI:85090; Public compound, default_structure, chemical_data and outgoing is-a relation to CHEBI:85110. | supports | The 3E,5Z C20 pentaenoyl-CoA is an explicit member of the formal 3E,5Z-dienoyl substrate class. |
| c20-input-stereochemistry | CHEBI:233774 https://www.ebi.ac.uk/chebi/CHEBI:233774; Public compound ascii_name, default_structure.standard_inchi and chemical_data; comparison with release 255. | supports | The 2E,5Z,8Z,11Z,14Z intermediate has five double bonds. The issued ChEBI ion and the original study anchor its identity; neither its exact chemical structure nor the first two steps depend on a preliminary reaction name. |
| rhea-family-status | Rhea SPARQL endpoint https://sparql.rhea-db.org/sparql; Issuer results for master accessions 84859, 84503, 45224 and 45228. | supports | Rhea returned preliminary status for the first two specific C20 families. The selected class and C20 di-isomerization masters were approved, in agreement with the release RDF. |

## Limits And Additional Notes

- The upstream assay used yeast lysate plus a rat reporter and did not resolve the individual endogenous isomerase.
- The 3,5 intermediate was inferred through the coupled assay. The A300 measurement is a conjugated-diene readout and does not independently identify all five double-bond geometries.
- The rumenic-acid PHA reporter samples a differently configured C12 branch and does not quantify C20 native flux.
- The historical Sps19 product-geometry and Eci1 preparation limitations remain in force.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T184330Z-yeast-fatty-acid-diene-entry
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of fatty acid oxidation pathway
started_at: '2026-12-15T18:43:15.650707Z'
finished_at: '2026-12-15T18:43:30.030763Z'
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
summary: Seven new edges connect an assayed upstream sequence to the yeast fatty-acid
  oxidation graph. The 1999 C20 reaction and the later C12 reporter do not identify
  a unique native catalyst.
source:
  git_revision: 8d16bfe68a3c27297fe81cd5b11a8676d5192330
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: c3b70421a052a02991122088f236e35bd4766cdbc5e3a7b6b7c0f6c5f81921d7
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/fatty-acid-oxidation-pathway.yaml
    sha256: b17ef0ae8c456f6ea3c73ecb8ac3b1148d2f7c55f625a8a36449a210fb0263f8
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
    sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
    role: context
  - path: reviews/structured/20261215T000329Z-fao-yeast-causal-graph/review.yaml
    sha256: f938ccd4513301560739366610514065941cbb750bcdbe74bc5a5445945ffe19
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
- target_id: gomodel:YeastPathways_YEAST-FAO-PWY
  path: data/pathways/fatty-acid-oxidation-pathway.yaml
  label: fatty acid oxidation pathway
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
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
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36)
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/fatty-acid-oxidation-pathway.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: b17ef0ae8c456f6ea3c73ecb8ac3b1148d2f7c55f625a8a36449a210fb0263f8
  summary: The current native record has 128 top-level edges, 0 detailed contexts,
    and 46 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T000329Z-fao-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: context_only
  snapshot_sha256: f938ccd4513301560739366610514065941cbb750bcdbe74bc5a5445945ffe19
  summary: Resolve the supported C20 upstream chemical handoff. Carry forward the
    distinct major native-catalyst finding and its outstanding experimental requirements.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_YEAST-FAO-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
  summary: The original source distinguishes the eci1-deletion coupled assay from
    the dci1-deletion conversion assay. The graph uses the correct Rhea orientation,
    balances the represented equations and maps the C20 3,5 intermediate to the precise
    parent class.
- evidence_id: coupled-c20-entry
  kind: primary_source
  reference: PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514
  locator: Original JBC Table I and Enzyme Assays p. 24515; Results below Fig. 5 on
    p. 24519.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: In oleate-grown BJ1991 eci1-deletion lysates, endogenous Pox1 supplied
    the 2,5 intermediate and the DCI1-enriched extract supported formation of the
    3,5 intermediate. The reporter reaction used excess purified recombinant rat di-isomerase.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: c20-extract-traces
  kind: primary_source
  reference: PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514
  locator: Original Fig. 5A–C, Table III and accompanying Results p. 24519.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: The C20 diene assay in the dci1-deletion background showed a flat vector
    trace, an A300 increase in the enriched yAG851 soluble extract at 6 nmol/min/mg
    and a separate rat positive control. Wild-type-like growth in the single dci1
    deletion did not establish an obligatory native reaction.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: fox2-utilization
  kind: primary_source
  reference: PMID:11032827 https://doi.org/10.1074/jbc.M003305200
  locator: Original JBC Fig. 5 p. 900 and Figs. 6–7 p. 901, accompanying Results and
    strain table.
  snapshot_sha256: ff498cdaf8508c48889f575a8663206884ee86eb6c2d40a00fb15c260d3c22a0
  support: supports
  summary: The clearing assays compare two substrate geometries, deletion backgrounds,
    and native and rat complementation constructs. They support a possible direct
    downstream route in the reported yeast context.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: rumenic-reporter
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Original published article reproduced in UFRGS dissertation, pp. 205, 208–211;
    Fig. 5, especially the values beneath each histogram.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  summary: After rumenic acid feeding, the PHA reporter gave 16.1 ± 2.4 in wild type,
    8.2 ± 1.1 in dci1Δ and 11.8 ± 1.7 in dci1Δ sps19Δ, in the figure’s PHA/dry-weight
    units × 10⁻⁴. The proposed 3Z,5E C12 intermediate is distinct from the C20 3E,5Z
    substrate.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: c20-chemical-roles
  kind: authority
  reference: Rhea release 142, RHEA:45230 and RHEA:45225
  locator: Directional and master RDF objects, substrate and product side URIs and
    contains1 participants.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved Δ2-to-Δ3 and C20 di-isomerization equations identify the formal
    material roles. The first is oriented right-to-left relative to its master, and
    the second left-to-right.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: c20-class
  kind: database
  reference: CHEBI:85090 https://www.ebi.ac.uk/chebi/CHEBI:85090
  locator: Public compound, default_structure, chemical_data and outgoing is-a relation
    to CHEBI:85110.
  snapshot_sha256: 4c746dd147ea7cc4123f61fdfe8e0f6b9785fcc6ad82cf1a808bef197fc01047
  support: supports
  summary: The 3E,5Z C20 pentaenoyl-CoA is an explicit member of the formal 3E,5Z-dienoyl
    substrate class.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: c20-input-stereochemistry
  kind: database
  reference: CHEBI:233774 https://www.ebi.ac.uk/chebi/CHEBI:233774
  locator: Public compound ascii_name, default_structure.standard_inchi and chemical_data;
    comparison with release 255.
  snapshot_sha256: e086198748e9dfdb87d0faeeecff299c43d1577a51cf4ae8d7f8a430665aab3a
  support: supports
  summary: The 2E,5Z,8Z,11Z,14Z intermediate has five double bonds. The issued ChEBI
    ion and the original study anchor its identity; neither its exact chemical structure
    nor the first two steps depend on a preliminary reaction name.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: rhea-family-status
  kind: database
  reference: Rhea SPARQL endpoint https://sparql.rhea-db.org/sparql
  locator: Issuer results for master accessions 84859, 84503, 45224 and 45228.
  snapshot_sha256: c958268537c82a156d03cb20d64bcad35027b755792a32ce9fdeff9c6f16d53c
  support: supports
  summary: Rhea returned preliminary status for the first two specific C20 families.
    The selected class and C20 di-isomerization masters were approved, in agreement
    with the release RDF.
  accessed_at: '2026-12-15T18:43:30.030763Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Seven new edges connect an assayed upstream sequence to the yeast fatty-acid
    oxidation graph. The 1999 C20 reaction and the later C12 reporter do not identify
    a unique native catalyst.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - coupled-c20-entry
  - c20-extract-traces
  - fox2-utilization
  - rumenic-reporter
  - c20-chemical-roles
  - c20-class
  - c20-input-stereochemistry
  - rhea-family-status
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The original source distinguishes the eci1-deletion coupled assay from
    the dci1-deletion conversion assay. The graph uses the correct Rhea orientation,
    balances the represented equations and maps the C20 3,5 intermediate to the precise
    parent class. Two original JBC PDFs and the 2005 article as reproduced in the
    author’s dissertation supply primary observations. The 2009 negative result remains
    specific to its purified protein and C8 substrate. Release 142 RDF and live Rhea
    status were compared separately from ChEBI-255 structure and class information.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - coupled-c20-entry
  - c20-extract-traces
  - fox2-utilization
  - rumenic-reporter
  - c20-chemical-roles
  - c20-class
  - c20-input-stereochemistry
  - rhea-family-status
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Resolve the supported C20 upstream chemical handoff. Carry forward the
    distinct major native-catalyst finding and its outstanding experimental requirements.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - coupled-c20-entry
  - c20-extract-traces
  - fox2-utilization
  - rumenic-reporter
  - c20-chemical-roles
  - c20-class
  - c20-input-stereochemistry
  - rhea-family-status
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - projection
findings:
- finding_id: dci1-branch-continuity
  issue_key: fao-yeast-20261213-dci1-branch-continuity
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The C20 assay establishes an upstream route to the diene substrate
  description: Endogenous oxidase activity in yeast lysate and a Δ2-to-Δ3 isomerization
    generate a C20 3,5-diene for the added reporter. The graph now connects the upstream
    steps to the chemically defined C20 and class-level substrates. The two downstream
    alternatives retain their existing construct and geometry limits.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - coupled-c20-entry
  - c20-extract-traces
  - c20-chemical-roles
  - c20-class
  - c20-input-stereochemistry
  normalization_reason: The historical action asked for source-specific upstream chemistry
    with the native-flux and catalyst limits retained. The original coupled assay
    and independent ionic and reaction checks supply that missing link.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-fao-yeast-causal-graph
    finding_id: dci1-branch-continuity
  disposition_reason: The C20 sequence is supported by the original mixed-preparation
    assay, ChEBI structures and approved Rhea equations. The graph labels the rat
    reporter and keeps the independent native catalyst question open.
- finding_id: dci1-catalyst-assignment
  issue_key: fao-yeast-20261214-dci1-catalyst-assignment
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The native catalyst for the yeast diene isomerization remains unresolved
  description: The purified C8 negative result and the positive C20 enriched-extract
    result concern distinct substrates and preparations. The 2005 PHA reporter retained
    substantial signal after DCI1 deletion with rumenic acid. Its C12 intermediate
    has different geometry and the reporter does not isolate a catalyst.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - predecessor
  - c20-extract-traces
  - rumenic-reporter
  normalization_reason: Separating the original assays rules out a transfer of substrate
    specificity or protein identity between them. A matched native preparation and
    compound-specific product measurement are still required.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-fao-yeast-causal-graph
    finding_id: dci1-catalyst-assignment
actions:
- action_id: resolve-dci1-branch-continuity
  description: The C20 upstream sequence, material coefficients and connection to
    the formal diene-substrate class are now explicit. Retain the mixed preparation,
    reporter enzyme and lack of measured native flux.
  finding_ids:
  - dci1-branch-continuity
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: resolve-dci1-catalyst-assignment
  description: Seek a matched native or purified yeast preparation with controlled
    C20 and C8 substrates and structural product identification to resolve the enzyme
    assignment. Keep the independent PHA, growth and coupled-assay readouts distinct.
  finding_ids:
  - dci1-catalyst-assignment
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect primary evidence that directly establishes the protein responsible for
    the declared dienoyl-isomerization reaction, with exact construct and substrate
    scope.
  - Do not transfer heterologous complementation, crude-lysate activity or a negative
    tagged-protein assay to an unqualified native-protein claim.
  - Apply supported corrections through managed history and save a linked scientific
    successor.
limitations:
- The upstream assay used yeast lysate plus a rat reporter and did not resolve the
  individual endogenous isomerase.
- The 3,5 intermediate was inferred through the coupled assay. The A300 measurement
  is a conjugated-diene readout and does not independently identify all five double-bond
  geometries.
- The rumenic-acid PHA reporter samples a differently configured C12 branch and does
  not quantify C20 native flux.
- The historical Sps19 product-geometry and Eci1 preparation limitations remain in
  force.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T000329Z-fao-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
