# Scientific successor review of Spermidine Biosynthesis and Metabolism

- Review: 20261215T214147Z-ecoli-mtr-drawing-and-sam-interface
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The PathWhiz drawing assigns one MTR node to both the Pfs product and the modeled Transport511 input. It assigns different SAM nodes to the subpathway output and SpeD input. Cytosolic-fraction proteomics independently locates SpeD in MC4100.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002097 | data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml | maintained | Spermidine Biosynthesis and Metabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | PathBank:SMP0002097 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | PathBank:SMP0002097 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: PathBank:SMP0002097.

The PathWhiz drawing assigns one MTR node to both the Pfs product and the modeled Transport511 input. It assigns different SAM nodes to the subpathway output and SpeD input. Cytosolic-fraction proteomics independently locates SpeD in MC4100.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: PathBank:SMP0002097.

The graph records source-specific transport chemistry, observed extracellular MTR and the measured cytosolic SpeD fraction in their stated contexts. Its SAM interface retains its source-defined cytosolic output and the SpeD substrate. The 1973 publisher-deposited abstract, obtained by exact DOI query, contains the tracer and chromatography observation missing from the retained PubMed and Europe PMC entries. The study used sulfate as external sulfur. The 2006 author abstract concerns the distinct T3 SAM hydrolase perturbation. The QuickGO response grounds the compartment definition. Paired original PathWhiz and BioPAX files establish where the modeled MTR and SAM interfaces converge or use different physical instances. Primary MC4100 proteomics places SpeD and MetK in a cytosolic fraction without measuring a direct SAM handoff.

### Explicit predecessor finding reassessment

completeness: concern. Targets: PathBank:SMP0002097.

Carry the major MTR transport finding forward. The exact drawn MTR link is established; the actual periplasmic route, transporter and coupling in a defined strain remain unresolved.

### Native and generated graph agreement

representation: supported. Targets: PathBank:SMP0002097.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### mtr-transport-mechanism: Extracellular MTR is observed while the periplasmic route and catalyst remain unresolved

major / open / confirmed; issue key: spermidine-ecoli-20261213-mtr-transport-mechanism.

The original PathWhiz representation explicitly connects the Pfs product and Transport511 input at a single drawn compound. The paired BioPAX transport distinguishes the cytosolic and periplasmic MTR instances. Culture-medium tracer and chromatography evidence establishes extracellular MTR in E. coli. The actual path to the periplasm, transporter identity and energy coupling remain untested.

## Recommended Actions And Acceptance Checks

### resolve-mtr-transport-mechanism

Seek compartment-resolved evidence for the E. coli MTR trajectory together with the identity and coupling of the transporter in a specified strain. Retain the 1973 species-level culture-medium readout and the distinct 2006 perturbation as separate endpoints.

- Bind exact source files and claim-specific locators; separate extracellular accumulation from periplasmic transport.
- Record supported changes through native history and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 65 top-level edges, 0 detailed contexts, and 50 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T184330Z-ecoli-methylthioribose-medium/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Carry the major MTR transport finding forward. The exact drawn MTR link is established; the actual periplasmic route, transporter and coupling in a defined strain remain unresolved. |
| projection | Final generated record page and KGX export for PathBank:SMP0002097; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The graph records source-specific transport chemistry, observed extracellular MTR and the measured cytosolic SpeD fraction in their stated contexts. Its SAM interface retains its source-defined cytosolic output and the SpeD substrate. |
| 1973-extracellular-mtr | PMID:4203512, DOI 10.1139/m73-217; Publisher-deposited Crossref DOI-filtered record, message.items[0].abstract, opening three sentences and remaining nutrient comparisons. PMID identity independently checked. | supports | Schroeder et al. used sulfate as external sulfur and identified methylthioribose in the E. coli culture medium by tracer and chromatography. The strain, anomer, route through the envelope and protein are unspecified. |
| go-extracellular-region | GO:0005576; QuickGO results[0], id, name, definition.text, aspect and isObsolete. | supports | GO:0005576 is the active cellular component outside the outermost structure of the cell. It matches the extracellular medium compartment. |
| native-mtr-compartments | PathBank:SMP0002097; BioPAX SmallMolecule subjects Compound/PW_C000855, Compound/PW_C000855_Cytosol and Compound/PW_C000855_Periplasmic_Space, along with Transport subject Transports/511. | supports | The three instances share a chemical reference. Only the two compartment-specific instances carry a cellularLocation, and Transport511 uses those two as its sides. The product’s unlocalized instance supports a name-level link to the physiological observation. |
| 2006-export-assay | PMID:16788729; Original PubMed XML, PubmedArticle selected by MedlineCitation/PMID=16788729, Article/Abstract/AbstractText. PMID:4203512 in the same saved XML has bibliographic data. | supports | The separate 2006 abstract studied radiolabeled methionine, plasmid-directed coliphage T3 SAM hydrolase and metK mutants. Enhanced extracellular MTR in that context is a compartment endpoint with distinct perturbations. |
| pwml-physical-instances | PathBank:PW002085; PathWhiz PW002085, visualization 1838. Reaction visualizations 20726 and 20729, transport visualization 965, subpathway visualization 566437 and their compound-locations. | supports | Pfs and Transport511 share location 71448. The SAM interface output uses 13486000; the SpeD input uses 71434. |
| mc4100-cytosol-method | PMID:18304323; Methods, Preparation of E. coli cytosolic lysate and Results for pooled rich/minimal data. | supports | Cytosolic-fraction proteomics of MC4100 identifies proteins in a biochemical fraction; neither metabolite flux nor SpeD maturity is resolved. |
| mc4100-sped-metk | DOI:10.1186/1471-2164-9-102; Original Supplementary Table S2, Sheet1, rows 126 and 411. | supports | MetK and SpeD were detected with 27 and 10 parent ions respectively. The P09159 SpeD accession is a secondary accession of Swiss-Prot P0A7F6. |

## Limits And Additional Notes

- The recoverable 1973 primary evidence is the publisher-deposited author abstract. The study’s original pages, strain identity, quantitative detection procedures and product-anomer assignment remain unverified.
- The observation traces the named extracellular product. Its origin in specific PathBank reaction 5167, passage through the modeled periplasmic state, and transporter identity or coupling require independent measurements.
- The 2006 overproduction experiment is retained at its reported perturbation scope. The present correction does not transfer either experiment to K-12, BW25113 or an exact stereochemical structure.
- MC4100 cytosolic-fraction recovery of MetK and SpeD establishes coexistence in the measured fraction. It does not establish direct transfer from the abstract PathBank SAM interface or assign the maturation state of the detected SpeD protein.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-ecoli-mtr-drawing-and-sam-interface
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Spermidine Biosynthesis and Metabolism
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
summary: The PathWhiz drawing assigns one MTR node to both the Pfs product and the
  modeled Transport511 input. It assigns different SAM nodes to the subpathway output
  and SpeD input. Cytosolic-fraction proteomics independently locates SpeD in MC4100.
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
  - path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    sha256: 8fb6c1be03825ab0a15ea72a06a2ac4f9d07286f26868b96d5d196f8bd51c96f
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T184330Z-ecoli-methylthioribose-medium/review.yaml
    sha256: c803b51b93531b7638d45e86c8622fb3a8598990a62776e833ddae84f24a3f79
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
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
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 8fb6c1be03825ab0a15ea72a06a2ac4f9d07286f26868b96d5d196f8bd51c96f
  summary: The current native record has 65 top-level edges, 0 detailed contexts,
    and 50 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T184330Z-ecoli-methylthioribose-medium/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: c803b51b93531b7638d45e86c8622fb3a8598990a62776e833ddae84f24a3f79
  summary: Carry the major MTR transport finding forward. The exact drawn MTR link
    is established; the actual periplasmic route, transporter and coupling in a defined
    strain remain unresolved.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for PathBank:SMP0002097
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
  summary: The graph records source-specific transport chemistry, observed extracellular
    MTR and the measured cytosolic SpeD fraction in their stated contexts. Its SAM
    interface retains its source-defined cytosolic output and the SpeD substrate.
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: go-extracellular-region
  kind: database
  reference: GO:0005576
  locator: QuickGO results[0], id, name, definition.text, aspect and isObsolete.
  summary: GO:0005576 is the active cellular component outside the outermost structure
    of the cell. It matches the extracellular medium compartment.
  snapshot_sha256: 76d6529047cd0d6de6c3562e2a0f5175d2b251ef2e20204bca953079fbaa4f6b
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pwml-physical-instances
  kind: database
  reference: PathBank:PW002085
  locator: PathWhiz PW002085, visualization 1838. Reaction visualizations 20726 and
    20729, transport visualization 965, subpathway visualization 566437 and their
    compound-locations.
  snapshot_sha256: eb46124c7cbbf84cfa8d19183ec548b490070a51b1e6aa200a66773a08bee942
  support: supports
  summary: Pfs and Transport511 share location 71448. The SAM interface output uses
    13486000; the SpeD input uses 71434.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: mc4100-cytosol-method
  kind: primary_source
  reference: PMID:18304323
  locator: Methods, Preparation of E. coli cytosolic lysate and Results for pooled
    rich/minimal data.
  snapshot_sha256: f046cf56e678e298ad420e6d130306663768a4d09c053c29441f11b0d7f2d599
  support: supports
  summary: Cytosolic-fraction proteomics of MC4100 identifies proteins in a biochemical
    fraction; neither metabolite flux nor SpeD maturity is resolved.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: mc4100-sped-metk
  kind: primary_source
  reference: DOI:10.1186/1471-2164-9-102
  locator: Original Supplementary Table S2, Sheet1, rows 126 and 411.
  snapshot_sha256: 99661bdd916d25344a85bdd2c15eb459cea9e1511a29c6f1d123517e492137b0
  support: supports
  summary: MetK and SpeD were detected with 27 and 10 parent ions respectively. The
    P09159 SpeD accession is a secondary accession of Swiss-Prot P0A7F6.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The PathWhiz drawing assigns one MTR node to both the Pfs product and the
    modeled Transport511 input. It assigns different SAM nodes to the subpathway output
    and SpeD input. Cytosolic-fraction proteomics independently locates SpeD in MC4100.
  target_ids:
  - PathBank:SMP0002097
  evidence_ids:
  - native
  - 1973-extracellular-mtr
  - go-extracellular-region
  - native-mtr-compartments
  - 2006-export-assay
  - pwml-physical-instances
  - mc4100-cytosol-method
  - mc4100-sped-metk
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The graph records source-specific transport chemistry, observed extracellular
    MTR and the measured cytosolic SpeD fraction in their stated contexts. Its SAM
    interface retains its source-defined cytosolic output and the SpeD substrate.
    The 1973 publisher-deposited abstract, obtained by exact DOI query, contains the
    tracer and chromatography observation missing from the retained PubMed and Europe
    PMC entries. The study used sulfate as external sulfur. The 2006 author abstract
    concerns the distinct T3 SAM hydrolase perturbation. The QuickGO response grounds
    the compartment definition. Paired original PathWhiz and BioPAX files establish
    where the modeled MTR and SAM interfaces converge or use different physical instances.
    Primary MC4100 proteomics places SpeD and MetK in a cytosolic fraction without
    measuring a direct SAM handoff.
  target_ids:
  - PathBank:SMP0002097
  evidence_ids:
  - native
  - 1973-extracellular-mtr
  - go-extracellular-region
  - native-mtr-compartments
  - 2006-export-assay
  - pwml-physical-instances
  - mc4100-cytosol-method
  - mc4100-sped-metk
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Carry the major MTR transport finding forward. The exact drawn MTR link
    is established; the actual periplasmic route, transporter and coupling in a defined
    strain remain unresolved.
  target_ids:
  - PathBank:SMP0002097
  evidence_ids:
  - native
  - 1973-extracellular-mtr
  - go-extracellular-region
  - native-mtr-compartments
  - 2006-export-assay
  - pwml-physical-instances
  - mc4100-cytosol-method
  - mc4100-sped-metk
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
  description: The original PathWhiz representation explicitly connects the Pfs product
    and Transport511 input at a single drawn compound. The paired BioPAX transport
    distinguishes the cytosolic and periplasmic MTR instances. Culture-medium tracer
    and chromatography evidence establishes extracellular MTR in E. coli. The actual
    path to the periplasm, transporter identity and energy coupling remain untested.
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
  - pwml-physical-instances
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-ecoli-methylthioribose-medium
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
- MC4100 cytosolic-fraction recovery of MetK and SpeD establishes coexistence in the
  measured fraction. It does not establish direct transfer from the abstract PathBank
  SAM interface or assign the maturation state of the detected SpeD protein.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T184330Z-ecoli-methylthioribose-medium
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
