# Scientific successor review of carnitine shuttle

- Review: 20261215T021209Z-carnitine-assay-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T02:12:06.046718Z
- Finished UTC: 2026-12-15T02:12:09.767949Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The current 40-edge yeast graph withdraws the unsupported Yat2 catalyst and activity-location assertions, preserves balanced unassigned chemistry, and narrows Yat1 and Crc1 evidence to the inspected preparations. Three inherited evidence gaps remain open under the existing strict completion assessment.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One of two source-supported corrections in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d75e50e54299b17e57329b8c6e19c9d077226f7a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4 | data/pathways/carnitine-shuttle.yaml | maintained | carnitine shuttle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/kgx | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4 | 8344 passed, 3 skipped, 22 warnings in 2332.66s (0:38:52) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The current 40-edge yeast graph withdraws the unsupported Yat2 catalyst and activity-location assertions, preserves balanced unassigned chemistry, and narrows Yat1 and Crc1 evidence to the inspected preparations. Three inherited evidence gaps remain open under the existing strict completion assessment.

### Experimental scope and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The 2001 equal-cell-number extract experiment and the 2016 below-detection assays do not isolate intrinsic Yat2 catalysis. Removing edge-011 and edge-028 corrects those positive assertions without claiming universal inactivity. Yat1 is tied to DL1 mitochondrial fractions, deletion/multicopy comparisons and separate reticulocyte translation/import controls; inner-isozyme leakage and possible cotranslational import remain explicit. Crc1 is tied to C-terminal six-His expression in YPH499, purification and proteoliposome carnitine/acylcarnitine exchange at 25 C. Native net flux, exact S288C allele equivalence, outer-membrane crossing and peroxisomal exit are not inferred from those experiments.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-4.

The Yat2 representation defect has been corrected, but the retained source activity remains experimentally unassigned and the inherited catalytic-evidence finding remains open. Yat1 precise topology and uncharacterized transfer boundaries also remain open. This is a narrower, supportable graph, not evidence that all pathway steps are experimentally established.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### yat2-catalysis: Resolve yat2 catalysis evidence

major / open / confirmed; issue key: carnitine-shuttle-20261212-yat2-catalysis.

The unsupported Yat2 enables edge and its activity-location assertion have been withdrawn after inspecting the conflicting 2001 and 2016 assays. The source activity remains as balanced chemistry without an assigned catalyst or compartment. Intrinsic Yat2 catalysis is unresolved; withdrawal is not evidence of universal inactivity. The remaining finding concerns this experimental assignment gap rather than the now-removed positive assertion.

### yat1-topology: Resolve yat1 topology evidence

minor / open / confirmed; issue key: carnitine-shuttle-20261212-yat1-topology.

The current graph retains mitochondrial association. DL1 fractionation and reticulocyte translation/import controls support the original outer-association interpretation, but the authors did not exclude cotranslational inner import; current ungraded inner-membrane annotation remains discordant. Exact topology and experimental S288C allele equivalence remain unresolved.

### shuttle-membrane-transfer: Resolve shuttle membrane transfer evidence

minor / open / confirmed; issue key: carnitine-shuttle-20261212-shuttle-membrane-transfer.

Purified tagged Crc1 supports reconstituted carnitine/acylcarnitine exchange, with native physiological direction and topology qualified separately. Peroxisomal exit and outer-mitochondrial transfer remain unidentified. Broad computational ordering does not provide their direct transport mechanism.

## Recommended Actions And Acceptance Checks

### resolve-yat2-catalysis

Identify primary evidence that isolates Yat2 catalytic activity or another catalyst for the retained unassigned activity. Keep the positive assertions withdrawn unless new experimental evidence supports reinstatement; do not turn negative assays into a universal inactivity claim.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-yat1-topology

Resolve the discordant Yat1 membrane-side assignment with direct localization/topology evidence in an identified preparation, retaining the DL1 and S288C distinction and the limitations of post-translational import assays.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-shuttle-membrane-transfer

Identify experimental support for the peroxisomal-exit and outer-mitochondrial transfer steps. Crc1 proteoliposome exchange alone does not close either boundary.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/carnitine-shuttle.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 40 edges and 13 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/carnitine-lrp-primary-corrections.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | The 2001 equal-cell-number extract experiment and the 2016 below-detection assays do not isolate intrinsic Yat2 catalysis. Removing edge-011 and edge-028 corrects those positive assertions without claiming universal inactivity. Yat1 is tied to DL1 mitochondrial fractions, deletion/multicopy comparisons and separate reticulocyte translation/import controls; inner-isozyme leakage and possible cotranslational import remain explicit. Crc1 is tied to C-terminal six-His expression in YPH499, purification and proteoliposome carnitine/acylcarnitine exchange at 25 C. Native net flux, exact S288C allele equivalence, outer-membrane crossing and peroxisomal exit are not inferred from those experiments. |
| predecessor | reviews/structured/20261214T001105Z-carnitine-shuttle-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The Yat2 representation defect has been corrected, but the retained source activity remains experimentally unassigned and the inherited catalytic-evidence finding remains open. Yat1 precise topology and uncharacterized transfer boundaries also remain open. This is a narrower, supportable graph, not evidence that all pathway steps are experimentally established. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- Yat2 intrinsic catalysis, exact Yat1 topology and unidentified transport boundaries remain open scientific gaps. The current graph does not assert that the withdrawn catalyst or activity location is established.
- Yat1 and Crc1 followup sources are retained derived web-reader text, not recovered original PDF bytes or newly inspected figure pixels. Reading scopes are recorded in the source receipts.
- CAT2 initiation/isoform interpretation and exact experimental S288C allele equivalence retain their existing source qualifications.
- The generic issued Crc1 exchange function is specialized to acetylcarnitine in this pathway; compartment occurrences and conditional substrate supply do not establish native net flux.
- Source artifacts are verified locally. Drive publication remains pending for the selected followup receipts.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T021209Z-carnitine-assay-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of carnitine shuttle
started_at: '2026-12-15T02:12:06.046718Z'
finished_at: '2026-12-15T02:12:09.767949Z'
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
summary: The current 40-edge yeast graph withdraws the unsupported Yat2 catalyst and
  activity-location assertions, preserves balanced unassigned chemistry, and narrows
  Yat1 and Crc1 evidence to the inspected preparations. Three inherited evidence gaps
  remain open under the existing strict completion assessment.
source:
  git_revision: d75e50e54299b17e57329b8c6e19c9d077226f7a
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: db56ff7ab31244928e68075cc7f43fbff4e1bae2a436459ab84ed878b4e26fac
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d17d8449012eff692edff30ac44decb859bca9e4b961d6c96f9fe408e7d5612a
    role: context
  - path: data/pathways/carnitine-shuttle.yaml
    sha256: bb9ea9e35d206f671e50276885891658551c899eadb2f8f019763d5e74ff6444
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/carnitine-lrp-primary-corrections.json
    sha256: c31beaffd48c4737d64ab30dc21c08a8c38f5359512d672b3759c296cb3a870f
    role: context
  - path: reviews/structured/20261214T001105Z-carnitine-shuttle-yeast-causal-graph/review.yaml
    sha256: 768901d34471b6f973cbf48f5858fd861255557497758e177059a118e933a861
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: bb3b43f2ec8d7129f26faae8faeffd2311cda490ad380052c971323de12d26af
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-4
  path: data/pathways/carnitine-shuttle.yaml
  label: carnitine shuttle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected primary-evidence correction and all predecessor findings.
  selection: One of two source-supported corrections in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4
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
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2332.66s (0:38:52)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/carnitine-shuttle.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T02:12:09.767949Z'
  support: supports
  snapshot_sha256: bb9ea9e35d206f671e50276885891658551c899eadb2f8f019763d5e74ff6444
  summary: The current native record contains 40 edges and 13 references. The complete
    prior reading plus all source-bound changes and final projection residuals cover
    the exact current record.
- evidence_id: primary
  kind: record_content
  reference: research/causal_graphs/2026-12-10/carnitine-lrp-primary-corrections.json
  locator: Record-specific source bindings, source locations, exact before/after hashes
    and scientific scope; primary reading receipts identified there.
  accessed_at: '2026-12-15T02:12:09.767949Z'
  support: supports
  snapshot_sha256: c31beaffd48c4737d64ab30dc21c08a8c38f5359512d672b3759c296cb3a870f
  summary: The 2001 equal-cell-number extract experiment and the 2016 below-detection
    assays do not isolate intrinsic Yat2 catalysis. Removing edge-011 and edge-028
    corrects those positive assertions without claiming universal inactivity. Yat1
    is tied to DL1 mitochondrial fractions, deletion/multicopy comparisons and separate
    reticulocyte translation/import controls; inner-isozyme leakage and possible cotranslational
    import remain explicit. Crc1 is tied to C-terminal six-His expression in YPH499,
    purification and proteoliposome carnitine/acylcarnitine exchange at 25 C. Native
    net flux, exact S288C allele equivalence, outer-membrane crossing and peroxisomal
    exit are not inferred from those experiments.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T001105Z-carnitine-shuttle-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T02:12:09.767949Z'
  support: context_only
  snapshot_sha256: 768901d34471b6f973cbf48f5858fd861255557497758e177059a118e933a861
  summary: The Yat2 representation defect has been corrected, but the retained source
    activity remains experimentally unassigned and the inherited catalytic-evidence
    finding remains open. Yat1 precise topology and uncharacterized transfer boundaries
    also remain open. This is a narrower, supportable graph, not evidence that all
    pathway steps are experimentally established.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/final-output-checks.json
  accessed_at: '2026-12-15T02:12:09.767949Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by reading every final residual and new history. All target KGX edges and contexts
    match the native record, including coefficients; unrelated records, authorities
    and mappings remain unchanged.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The current 40-edge yeast graph withdraws the unsupported Yat2 catalyst
    and activity-location assertions, preserves balanced unassigned chemistry, and
    narrows Yat1 and Crc1 evidence to the inspected preparations. Three inherited
    evidence gaps remain open under the existing strict completion assessment.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: The 2001 equal-cell-number extract experiment and the 2016 below-detection
    assays do not isolate intrinsic Yat2 catalysis. Removing edge-011 and edge-028
    corrects those positive assertions without claiming universal inactivity. Yat1
    is tied to DL1 mitochondrial fractions, deletion/multicopy comparisons and separate
    reticulocyte translation/import controls; inner-isozyme leakage and possible cotranslational
    import remain explicit. Crc1 is tied to C-terminal six-His expression in YPH499,
    purification and proteoliposome carnitine/acylcarnitine exchange at 25 C. Native
    net flux, exact S288C allele equivalence, outer-membrane crossing and peroxisomal
    exit are not inferred from those experiments.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The Yat2 representation defect has been corrected, but the retained source
    activity remains experimentally unassigned and the inherited catalytic-evidence
    finding remains open. Yat1 precise topology and uncharacterized transfer boundaries
    also remain open. This is a narrower, supportable graph, not evidence that all
    pathway steps are experimentally established.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - primary
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - projection
findings:
- finding_id: yat2-catalysis
  issue_key: carnitine-shuttle-20261212-yat2-catalysis
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve yat2 catalysis evidence
  description: The unsupported Yat2 enables edge and its activity-location assertion
    have been withdrawn after inspecting the conflicting 2001 and 2016 assays. The
    source activity remains as balanced chemistry without an assigned catalyst or
    compartment. Intrinsic Yat2 catalysis is unresolved; withdrawal is not evidence
    of universal inactivity. The remaining finding concerns this experimental assignment
    gap rather than the now-removed positive assertion.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - reactions[gomodel:YeastPathways_PWY3O-4/6a46ef0600000742]
  - description
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: yat2-catalysis
- finding_id: yat1-topology
  issue_key: carnitine-shuttle-20261212-yat1-topology
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Resolve yat1 topology evidence
  description: The current graph retains mitochondrial association. DL1 fractionation
    and reticulocyte translation/import controls support the original outer-association
    interpretation, but the authors did not exclude cotranslational inner import;
    current ungraded inner-membrane annotation remains discordant. Exact topology
    and experimental S288C allele equivalence remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[location-302dac6a15dc]
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: yat1-topology
- finding_id: shuttle-membrane-transfer
  issue_key: carnitine-shuttle-20261212-shuttle-membrane-transfer
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Resolve shuttle membrane transfer evidence
  description: Purified tagged Crc1 supports reconstituted carnitine/acylcarnitine
    exchange, with native physiological direction and topology qualified separately.
    Peroxisomal exit and outer-mitochondrial transfer remain unidentified. Broad computational
    ordering does not provide their direct transport mechanism.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[edge-018]
  - mechanistic_edges[edge-029]
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: shuttle-membrane-transfer
actions:
- action_id: resolve-yat2-catalysis
  description: Identify primary evidence that isolates Yat2 catalytic activity or
    another catalyst for the retained unassigned activity. Keep the positive assertions
    withdrawn unless new experimental evidence supports reinstatement; do not turn
    negative assays into a universal inactivity claim.
  finding_ids:
  - yat2-catalysis
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-yat1-topology
  description: Resolve the discordant Yat1 membrane-side assignment with direct localization/topology
    evidence in an identified preparation, retaining the DL1 and S288C distinction
    and the limitations of post-translational import assays.
  finding_ids:
  - yat1-topology
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-shuttle-membrane-transfer
  description: Identify experimental support for the peroxisomal-exit and outer-mitochondrial
    transfer steps. Crc1 proteoliposome exchange alone does not close either boundary.
  finding_ids:
  - shuttle-membrane-transfer
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
limitations:
- Agent self-review; no independent or human approval.
- Yat2 intrinsic catalysis, exact Yat1 topology and unidentified transport boundaries
  remain open scientific gaps. The current graph does not assert that the withdrawn
  catalyst or activity location is established.
- Yat1 and Crc1 followup sources are retained derived web-reader text, not recovered
  original PDF bytes or newly inspected figure pixels. Reading scopes are recorded
  in the source receipts.
- CAT2 initiation/isoform interpretation and exact experimental S288C allele equivalence
  retain their existing source qualifications.
- The generic issued Crc1 exchange function is specialized to acetylcarnitine in this
  pathway; compartment occurrences and conditional substrate supply do not establish
  native net flux.
- Source artifacts are verified locally. Drive publication remains pending for the
  selected followup receipts.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
  relationship: Scientific successor retaining all prior findings and exact lineage,
    with current source and representation updates.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
