# Scientific successor review of thiamine biosynthesis

- Review: 20261215T184330Z-yeast-thiamine-cto1-localization
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T18:43:15.650707Z
- Finished UTC: 2026-12-15T18:43:30.030763Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Cto1–GFP is cytosolic in all six reported LoQAtE conditions. Purified recombinant Cto1 hydrolyzes TMP with either Mg²⁺ or Mn²⁺ in separate assays. Three earlier findings remain open, including the physiological contribution of Cto1 to de novo TMP turnover.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8d16bfe68a3c27297fe81cd5b11a8676d5192330.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-17 | data/pathways/thiamine-biosynthesis.yaml | maintained | thiamine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-17 | 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-17 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-17.

Cto1–GFP is cytosolic in all six reported LoQAtE conditions. Purified recombinant Cto1 hydrolyzes TMP with either Mg²⁺ or Mn²⁺ in separate assays. Three earlier findings remain open, including the physiological contribution of Cto1 to de novo TMP turnover.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-17.

Three new edges preserve the GFP fusion and recombinant enzyme contexts. The original cellular HPLC comparison is attached to the existing pathway location and catalytic-capacity assertions. The LoQAtE producer workbook, imaging-library paper, whole-cell deletion plot and separate metal-saturation rows support the exact recorded conditions. The YCR015C concentrations from whole-cell extracts and the purified-enzyme rates measure different endpoints.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-17.

Carry the THI13 and ADT findings forward. Narrow the cytosolic phosphatase finding to in vivo function. Its previous tagged-protein location gap is addressed by the original atlas.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-17.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### thi13-net-chemistry: THI13 complete net chemistry remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-thi13-net-chemistry.

THI13 roles are bounded similarity inferences. Genetic redundancy and direct THI5 homolog experiments do not establish complete THI13 products, oxygen/redox balance or coefficients. This is an evidence gap, not evidence that yeast lacks the overall biosynthetic capacity.

### adt-conversion: The ADT conversion has no assigned enzyme or verified component sequence

major / open / confirmed; issue key: thiamin-yeast-20261211-adt-conversion.

The native six-role ADT conversion is a formally balanced aggregate. Inspected Candida THI6 assays are negative for ADT cleavage and do not identify the Saccharomyces enzyme or sequence. This is an evidence gap, not evidence that yeast lacks the overall biosynthetic capacity.

### cytosolic-tmp-phosphatase: The physiological contribution of cytosolic Cto1 to de novo TMP hydrolysis remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase.

Tagged Cto1 localizes to the cytosol in six atlas conditions. Recombinant yeast Cto1 hydrolyzes TMP in separate Mg²⁺ and Mn²⁺ assays. BY4741 cells lacking Cto1 showed no significant TMP accumulation in the tested condition. The direct native contribution of Cto1 or another phosphatase to de novo flux still requires evidence.

## Recommended Actions And Acceptance Checks

### resolve-thi13-net-chemistry

Inspect direct THI13 biochemical and construct evidence and resolve the complete balanced reaction only if supported. Preserve the THI5 versus THI13 distinction and alternative protein-bound products.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

### resolve-adt-conversion

Find and inspect direct yeast ADT-conversion evidence, including exact enzyme identity, products and assay conditions; otherwise retain the explicit unassigned aggregate.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

### resolve-cytosolic-tmp-phosphatase

Find direct organism-specific evidence linking Cto1 or another phosphatase to de novo TMP turnover in living yeast. Preserve the independently measured cytosolic distribution, the recombinant metal assay results and the separate Pho3 salvage reaction.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/thiamine-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 99 top-level edges, 0 detailed contexts, and 39 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T011152Z-thiamin-primary-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Carry the THI13 and ADT findings forward. Narrow the cytosolic phosphatase finding to in vivo function. Its previous tagged-protein location gap is addressed by the original atlas. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-17; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Three new edges preserve the GFP fusion and recombinant enzyme contexts. The original cellular HPLC comparison is attached to the existing pathway location and catalytic-capacity assertions. |
| cto1-tagged-location | PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/downloads; Proteome Summary workbook, Sheet1 header and row 2586, A/B and F/K/P/U/V/AA. | supports | The YCR015C fluorescence strain has a cytosol assignment in control medium, three environmental stresses and the two further genetic conditions. |
| cto1-microscopy-design | DOI:10.1093/nar/gkt933; Original atlas publication, p. D726, GFP collection and quantitative fluorescence. | supports | The atlas used C-terminal GFP fusions under natural promoters. Protein distribution can be interpreted independently of enzymatic activity. |
| cto1-metal-activation | DOI:10.1074/jbc.M115.657916 supplemental material; Publisher supplement, Tables 5–6, pp. 9, 12–13: row 9 YCR015C, column headings and footnotes. | supports | Substrate kinetics and separate Mg²⁺ and Mn²⁺ titrations establish recombinant TMP hydrolysis under each assay condition. Native occupancy and binding stoichiometry remain unresolved. |
| cto1-deletion-data | DOI:10.1074/jbc.M115.657916 supplemental material; Publisher supplement, figure legend p. 2 and Figure 2 p. 4. | supports | Three independent BY4741 and ycr015c deletion cultures were assessed by HPLC. The authors report no significant rise in TMP; the plotted whole-cell concentrations do not assign physiological flux. |
| cto1-cellular-assay | PMID:26071590; Methods: HPLC determination of thiamine and its phosphates; YCR015C Results and Fig. 2. | supports | The recombinant assays used an affinity-purified bacterial expression product. The separate identified yeast deletion comparison used defined medium without thiamine. |

## Limits And Additional Notes

- The LoQAtE evidence is a protein-level localization call on the GFP fusion. Raw image fields for this exact strain were not inspected.
- The Cto1 construct donor allele, resting cellular metal occupancy and fractional contribution to in vivo pathway flux are unmeasured.
- The BY4741 experiment compares steady-state pools under one medium condition. THI13 net chemistry and the ADT-conversion components remain open.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T184330Z-yeast-thiamine-cto1-localization
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of thiamine biosynthesis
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
summary: Cto1–GFP is cytosolic in all six reported LoQAtE conditions. Purified recombinant
  Cto1 hydrolyzes TMP with either Mg²⁺ or Mn²⁺ in separate assays. Three earlier findings
  remain open, including the physiological contribution of Cto1 to de novo TMP turnover.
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
  - path: data/pathways/thiamine-biosynthesis.yaml
    sha256: c41969687980d382435e6d63980a457c97921d312dbb0703e1436d21b07c8213
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
    sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
    role: context
  - path: reviews/structured/20261215T011152Z-thiamin-primary-followup/review.yaml
    sha256: c8caa3d04ec54d1bcb954daf7fe06959d6f049da53d388b4825d8ab007648e96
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
- target_id: gomodel:YeastPathways_PWY3O-17
  path: data/pathways/thiamine-biosynthesis.yaml
  label: thiamine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-17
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
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36)
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/thiamine-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: c41969687980d382435e6d63980a457c97921d312dbb0703e1436d21b07c8213
  summary: The current native record has 99 top-level edges, 0 detailed contexts,
    and 39 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T011152Z-thiamin-primary-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: context_only
  snapshot_sha256: c8caa3d04ec54d1bcb954daf7fe06959d6f049da53d388b4825d8ab007648e96
  summary: Carry the THI13 and ADT findings forward. Narrow the cytosolic phosphatase
    finding to in vivo function. Its previous tagged-protein location gap is addressed
    by the original atlas.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-17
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
  summary: Three new edges preserve the GFP fusion and recombinant enzyme contexts.
    The original cellular HPLC comparison is attached to the existing pathway location
    and catalytic-capacity assertions.
- evidence_id: cto1-tagged-location
  kind: database
  reference: PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/downloads
  locator: Proteome Summary workbook, Sheet1 header and row 2586, A/B and F/K/P/U/V/AA.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The YCR015C fluorescence strain has a cytosol assignment in control medium,
    three environmental stresses and the two further genetic conditions.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: cto1-microscopy-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Original atlas publication, p. D726, GFP collection and quantitative fluorescence.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used C-terminal GFP fusions under natural promoters. Protein
    distribution can be interpreted independently of enzymatic activity.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: cto1-metal-activation
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 supplemental material
  locator: 'Publisher supplement, Tables 5–6, pp. 9, 12–13: row 9 YCR015C, column
    headings and footnotes.'
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
  summary: Substrate kinetics and separate Mg²⁺ and Mn²⁺ titrations establish recombinant
    TMP hydrolysis under each assay condition. Native occupancy and binding stoichiometry
    remain unresolved.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: cto1-deletion-data
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 supplemental material
  locator: Publisher supplement, figure legend p. 2 and Figure 2 p. 4.
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
  summary: Three independent BY4741 and ycr015c deletion cultures were assessed by
    HPLC. The authors report no significant rise in TMP; the plotted whole-cell concentrations
    do not assign physiological flux.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: cto1-cellular-assay
  kind: primary_source
  reference: PMID:26071590
  locator: 'Methods: HPLC determination of thiamine and its phosphates; YCR015C Results
    and Fig. 2.'
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
  summary: The recombinant assays used an affinity-purified bacterial expression product.
    The separate identified yeast deletion comparison used defined medium without
    thiamine.
  accessed_at: '2026-12-15T18:43:30.030763Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Cto1–GFP is cytosolic in all six reported LoQAtE conditions. Purified recombinant
    Cto1 hydrolyzes TMP with either Mg²⁺ or Mn²⁺ in separate assays. Three earlier
    findings remain open, including the physiological contribution of Cto1 to de novo
    TMP turnover.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Three new edges preserve the GFP fusion and recombinant enzyme contexts.
    The original cellular HPLC comparison is attached to the existing pathway location
    and catalytic-capacity assertions. The LoQAtE producer workbook, imaging-library
    paper, whole-cell deletion plot and separate metal-saturation rows support the
    exact recorded conditions. The YCR015C concentrations from whole-cell extracts
    and the purified-enzyme rates measure different endpoints.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Carry the THI13 and ADT findings forward. Narrow the cytosolic phosphatase
    finding to in vivo function. Its previous tagged-protein location gap is addressed
    by the original atlas.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - projection
findings:
- finding_id: thi13-net-chemistry
  issue_key: thiamin-yeast-20261211-thi13-net-chemistry
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: THI13 complete net chemistry remains unresolved
  description: THI13 roles are bounded similarity inferences. Genetic redundancy and
    direct THI5 homolog experiments do not establish complete THI13 products, oxygen/redox
    balance or coefficients. This is an evidence gap, not evidence that yeast lacks
    the overall biosynthetic capacity.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - predecessor
  normalization_reason: Formal reaction balance or homolog evidence cannot complete
    the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-thiamin-primary-followup
    finding_id: thi13-net-chemistry
- finding_id: adt-conversion
  issue_key: thiamin-yeast-20261211-adt-conversion
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The ADT conversion has no assigned enzyme or verified component sequence
  description: The native six-role ADT conversion is a formally balanced aggregate.
    Inspected Candida THI6 assays are negative for ADT cleavage and do not identify
    the Saccharomyces enzyme or sequence. This is an evidence gap, not evidence that
    yeast lacks the overall biosynthetic capacity.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - predecessor
  normalization_reason: Formal reaction balance or homolog evidence cannot complete
    the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-thiamin-primary-followup
    finding_id: adt-conversion
- finding_id: cytosolic-tmp-phosphatase
  issue_key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The physiological contribution of cytosolic Cto1 to de novo TMP hydrolysis
    remains unresolved
  description: Tagged Cto1 localizes to the cytosol in six atlas conditions. Recombinant
    yeast Cto1 hydrolyzes TMP in separate Mg²⁺ and Mn²⁺ assays. BY4741 cells lacking
    Cto1 showed no significant TMP accumulation in the tested condition. The direct
    native contribution of Cto1 or another phosphatase to de novo flux still requires
    evidence.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - predecessor
  normalization_reason: The earlier uncertainty about tagged Cto1 localization has
    been resolved. Whole-cell concentration data and purified-enzyme activation leave
    the physiological assignment open.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-thiamin-primary-followup
    finding_id: cytosolic-tmp-phosphatase
actions:
- action_id: resolve-thi13-net-chemistry
  description: Inspect direct THI13 biochemical and construct evidence and resolve
    the complete balanced reaction only if supported. Preserve the THI5 versus THI13
    distinction and alternative protein-bound products.
  finding_ids:
  - thi13-net-chemistry
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
- action_id: resolve-adt-conversion
  description: Find and inspect direct yeast ADT-conversion evidence, including exact
    enzyme identity, products and assay conditions; otherwise retain the explicit
    unassigned aggregate.
  finding_ids:
  - adt-conversion
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
- action_id: resolve-cytosolic-tmp-phosphatase
  description: Find direct organism-specific evidence linking Cto1 or another phosphatase
    to de novo TMP turnover in living yeast. Preserve the independently measured cytosolic
    distribution, the recombinant metal assay results and the separate Pho3 salvage
    reaction.
  finding_ids:
  - cytosolic-tmp-phosphatase
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
limitations:
- The LoQAtE evidence is a protein-level localization call on the GFP fusion. Raw
  image fields for this exact strain were not inspected.
- The Cto1 construct donor allele, resting cellular metal occupancy and fractional
  contribution to in vivo pathway flux are unmeasured.
- The BY4741 experiment compares steady-state pools under one medium condition. THI13
  net chemistry and the ADT-conversion components remain open.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T011152Z-thiamin-primary-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
