# Scientific successor review of Spermidine Biosynthesis and Metabolism

- Review: 20261215T184330Z-ecoli-methylthioribose-medium
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T18:43:15.650707Z
- Finished UTC: 2026-12-15T18:43:30.030763Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 1973 author abstract establishes extracellular 5-methylthioribose during E. coli growth with sulfate. One new location edge records the culture-medium observation. Transport511 retains its modeled cytosol-to-periplasm assignment.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8d16bfe68a3c27297fe81cd5b11a8676d5192330.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002097 | data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml | maintained | Spermidine Biosynthesis and Metabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | PathBank:SMP0002097 | 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36) |
| git diff --check | passed | True | PathBank:SMP0002097 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: PathBank:SMP0002097.

The 1973 author abstract establishes extracellular 5-methylthioribose during E. coli growth with sulfate. One new location edge records the culture-medium observation. Transport511 retains its modeled cytosol-to-periplasm assignment.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: PathBank:SMP0002097.

The graph connects the named MTR pool to the extracellular region with separate primary evidence, GO compartment semantics and the original PathBank instance. All three source-defined chemical instances and the model transport sides remain distinguishable. The 1973 publisher-deposited abstract, obtained by exact DOI query, contains the tracer and chromatography observation missing from the retained PubMed and Europe PMC entries. The study used sulfate as external sulfur. The 2006 author abstract concerns the distinct T3 SAM hydrolase perturbation. The QuickGO response grounds the compartment definition.

### Explicit predecessor finding reassessment

completeness: concern. Targets: PathBank:SMP0002097.

Carry the major transport-mechanism finding forward. The independent physiological observation improves support for extracellular MTR and supplies no periplasmic localization, membrane transporter, energy source or route.

### Native and generated graph agreement

representation: supported. Targets: PathBank:SMP0002097.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### mtr-transport-mechanism: Extracellular MTR is observed while the periplasmic route and catalyst remain unresolved

major / open / confirmed; issue key: spermidine-ecoli-20261213-mtr-transport-mechanism.

The 1973 study identifies extracellular MTR in E. coli at compound-name resolution. The model assigns distinct MTR instances to the cytosol and periplasm. The sulfate-tracer observation and the separate 2006 T3 SAM hydrolase experiment leave Transport511 and its protein and energy coupling untested.

## Recommended Actions And Acceptance Checks

### resolve-mtr-transport-mechanism

Seek compartment-resolved evidence for the E. coli MTR trajectory together with the identity and coupling of the transporter in a specified strain. Retain the 1973 species-level culture-medium readout and the distinct 2006 perturbation as separate endpoints.

- Bind exact source files and claim-specific locators; separate extracellular accumulation from periplasmic transport.
- Record supported changes through native history and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 65 top-level edges, 0 detailed contexts, and 48 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T000553Z-spermidine-ecoli-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Carry the major transport-mechanism finding forward. The independent physiological observation improves support for extracellular MTR and supplies no periplasmic localization, membrane transporter, energy source or route. |
| projection | Final generated record page and KGX export for PathBank:SMP0002097; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The graph connects the named MTR pool to the extracellular region with separate primary evidence, GO compartment semantics and the original PathBank instance. All three source-defined chemical instances and the model transport sides remain distinguishable. |
| 1973-extracellular-mtr | PMID:4203512, DOI 10.1139/m73-217; Publisher-deposited Crossref DOI-filtered record, message.items[0].abstract, opening three sentences and remaining nutrient comparisons. PMID identity independently checked. | supports | Schroeder et al. used sulfate as external sulfur and identified methylthioribose in the E. coli culture medium by tracer and chromatography. The strain, anomer, route through the envelope and protein are unspecified. |
| go-extracellular-region | GO:0005576; QuickGO results[0], id, name, definition.text, aspect and isObsolete. | supports | GO:0005576 is the active cellular component outside the outermost structure of the cell. It matches the extracellular medium compartment. |
| native-mtr-compartments | PathBank:SMP0002097; BioPAX SmallMolecule subjects Compound/PW_C000855, Compound/PW_C000855_Cytosol and Compound/PW_C000855_Periplasmic_Space, along with Transport subject Transports/511. | supports | The three instances share a chemical reference. Only the two compartment-specific instances carry a cellularLocation, and Transport511 uses those two as its sides. The product’s unlocalized instance supports a name-level link to the physiological observation. |
| 2006-export-assay | PMID:16788729; Original PubMed XML, PubmedArticle selected by MedlineCitation/PMID=16788729, Article/Abstract/AbstractText. PMID:4203512 in the same saved XML has bibliographic data. | supports | The separate 2006 abstract studied radiolabeled methionine, plasmid-directed coliphage T3 SAM hydrolase and metK mutants. Enhanced extracellular MTR in that context is a compartment endpoint with distinct perturbations. |

## Limits And Additional Notes

- The recoverable 1973 primary evidence is the publisher-deposited author abstract. The study’s original pages, strain identity, quantitative detection procedures and product-anomer assignment remain unverified.
- The observation traces the named extracellular product. Its origin in specific PathBank reaction 5167, passage through the modeled periplasmic state, and transporter identity or coupling require independent measurements.
- The 2006 overproduction experiment is retained at its reported perturbation scope. The present correction does not transfer either experiment to K-12, BW25113 or an exact stereochemical structure.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T184330Z-ecoli-methylthioribose-medium
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Spermidine Biosynthesis and Metabolism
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
summary: The 1973 author abstract establishes extracellular 5-methylthioribose during
  E. coli growth with sulfate. One new location edge records the culture-medium observation.
  Transport511 retains its modeled cytosol-to-periplasm assignment.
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
  - path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    sha256: 240015228bc855b2a474dbcc2a3aabb01a9a0655a138a4e876b2a646becc3698
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
    sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
    role: context
  - path: reviews/structured/20261215T000553Z-spermidine-ecoli-causal-graph/review.yaml
    sha256: 81fbdb7c043eb6087d0d148a04e6f9cf5976f9f33551c014b4a48888228243eb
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
- target_id: PathBank:SMP0002097
  path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
  label: Spermidine Biosynthesis and Metabolism
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002097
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
  - PathBank:SMP0002097
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36)
  target_ids:
  - PathBank:SMP0002097
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002097
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: 240015228bc855b2a474dbcc2a3aabb01a9a0655a138a4e876b2a646becc3698
  summary: The current native record has 65 top-level edges, 0 detailed contexts,
    and 48 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T000553Z-spermidine-ecoli-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: context_only
  snapshot_sha256: 81fbdb7c043eb6087d0d148a04e6f9cf5976f9f33551c014b4a48888228243eb
  summary: Carry the major transport-mechanism finding forward. The independent physiological
    observation improves support for extracellular MTR and supplies no periplasmic
    localization, membrane transporter, energy source or route.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for PathBank:SMP0002097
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
  summary: The graph connects the named MTR pool to the extracellular region with
    separate primary evidence, GO compartment semantics and the original PathBank
    instance. All three source-defined chemical instances and the model transport
    sides remain distinguishable.
- evidence_id: 1973-extracellular-mtr
  kind: primary_source
  reference: PMID:4203512, DOI 10.1139/m73-217
  locator: Publisher-deposited Crossref DOI-filtered record, message.items[0].abstract,
    opening three sentences and remaining nutrient comparisons. PMID identity independently
    checked.
  summary: Schroeder et al. used sulfate as external sulfur and identified methylthioribose
    in the E. coli culture medium by tracer and chromatography. The strain, anomer,
    route through the envelope and protein are unspecified.
  snapshot_sha256: 87691cc227005340e683b38f511d3e1bc00f2556d245d84e961e92f81305e512
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: go-extracellular-region
  kind: database
  reference: GO:0005576
  locator: QuickGO results[0], id, name, definition.text, aspect and isObsolete.
  summary: GO:0005576 is the active cellular component outside the outermost structure
    of the cell. It matches the extracellular medium compartment.
  snapshot_sha256: 76d6529047cd0d6de6c3562e2a0f5175d2b251ef2e20204bca953079fbaa4f6b
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: native-mtr-compartments
  kind: database
  reference: PathBank:SMP0002097
  locator: BioPAX SmallMolecule subjects Compound/PW_C000855, Compound/PW_C000855_Cytosol
    and Compound/PW_C000855_Periplasmic_Space, along with Transport subject Transports/511.
  summary: The three instances share a chemical reference. Only the two compartment-specific
    instances carry a cellularLocation, and Transport511 uses those two as its sides.
    The product’s unlocalized instance supports a name-level link to the physiological
    observation.
  snapshot_sha256: 03524344c6d1ba883c1fce39a48f852a1f92c3440542ccfe81d141ff9e862bf2
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: 2006-export-assay
  kind: primary_source
  reference: PMID:16788729
  locator: Original PubMed XML, PubmedArticle selected by MedlineCitation/PMID=16788729,
    Article/Abstract/AbstractText. PMID:4203512 in the same saved XML has bibliographic
    data.
  summary: The separate 2006 abstract studied radiolabeled methionine, plasmid-directed
    coliphage T3 SAM hydrolase and metK mutants. Enhanced extracellular MTR in that
    context is a compartment endpoint with distinct perturbations.
  snapshot_sha256: 933b4c694612a47bcaaeb1b5db2bd3df2a1ce4804f0737cc5f339afa3a962bd4
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 1973 author abstract establishes extracellular 5-methylthioribose during
    E. coli growth with sulfate. One new location edge records the culture-medium
    observation. Transport511 retains its modeled cytosol-to-periplasm assignment.
  target_ids:
  - PathBank:SMP0002097
  evidence_ids:
  - native
  - 1973-extracellular-mtr
  - go-extracellular-region
  - native-mtr-compartments
  - 2006-export-assay
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The graph connects the named MTR pool to the extracellular region with
    separate primary evidence, GO compartment semantics and the original PathBank
    instance. All three source-defined chemical instances and the model transport
    sides remain distinguishable. The 1973 publisher-deposited abstract, obtained
    by exact DOI query, contains the tracer and chromatography observation missing
    from the retained PubMed and Europe PMC entries. The study used sulfate as external
    sulfur. The 2006 author abstract concerns the distinct T3 SAM hydrolase perturbation.
    The QuickGO response grounds the compartment definition.
  target_ids:
  - PathBank:SMP0002097
  evidence_ids:
  - native
  - 1973-extracellular-mtr
  - go-extracellular-region
  - native-mtr-compartments
  - 2006-export-assay
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Carry the major transport-mechanism finding forward. The independent physiological
    observation improves support for extracellular MTR and supplies no periplasmic
    localization, membrane transporter, energy source or route.
  target_ids:
  - PathBank:SMP0002097
  evidence_ids:
  - native
  - 1973-extracellular-mtr
  - go-extracellular-region
  - native-mtr-compartments
  - 2006-export-assay
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - PathBank:SMP0002097
  evidence_ids:
  - projection
findings:
- finding_id: mtr-transport-mechanism
  issue_key: spermidine-ecoli-20261213-mtr-transport-mechanism
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Extracellular MTR is observed while the periplasmic route and catalyst remain
    unresolved
  description: The 1973 study identifies extracellular MTR in E. coli at compound-name
    resolution. The model assigns distinct MTR instances to the cytosol and periplasm.
    The sulfate-tracer observation and the separate 2006 T3 SAM hydrolase experiment
    leave Transport511 and its protein and energy coupling untested.
  target_ids:
  - PathBank:SMP0002097
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - predecessor
  - 1973-extracellular-mtr
  - go-extracellular-region
  - native-mtr-compartments
  - 2006-export-assay
  normalization_reason: Retain the historical major finding because extracellular
    recovery gives the final sampled compartment while the transport mechanism requires
    route-specific experimental evidence.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000553Z-spermidine-ecoli-causal-graph
    finding_id: mtr-transport-mechanism
actions:
- action_id: resolve-mtr-transport-mechanism
  description: Seek compartment-resolved evidence for the E. coli MTR trajectory together
    with the identity and coupling of the transporter in a specified strain. Retain
    the 1973 species-level culture-medium readout and the distinct 2006 perturbation
    as separate endpoints.
  finding_ids:
  - mtr-transport-mechanism
  target_ids:
  - PathBank:SMP0002097
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    role: maintained pathway record
  acceptance_checks:
  - Bind exact source files and claim-specific locators; separate extracellular accumulation
    from periplasmic transport.
  - Record supported changes through native history and save a successor scientific
    assessment.
limitations:
- The recoverable 1973 primary evidence is the publisher-deposited author abstract.
  The study’s original pages, strain identity, quantitative detection procedures and
  product-anomer assignment remain unverified.
- The observation traces the named extracellular product. Its origin in specific PathBank
  reaction 5167, passage through the modeled periplasmic state, and transporter identity
  or coupling require independent measurements.
- The 2006 overproduction experiment is retained at its reported perturbation scope.
  The present correction does not transfer either experiment to K-12, BW25113 or an
  exact stereochemical structure.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T000553Z-spermidine-ecoli-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
