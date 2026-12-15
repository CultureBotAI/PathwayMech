# Scientific successor review of 3-hydroxypropanoate/4-hydroxybutanate cycle

- Review: 20261215T214147Z-metallosphaera-carbon-fixation-preparations
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Original kinetic tables establish the activities of five recombinant M. sedula proteins. The native carboxylase assembly model and five transferred metal assignments now carry formal prediction labels.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5789 | data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml | maintained | 3-hydroxypropanoate/4-hydroxybutanate cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-5789 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-5789 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:PWY-5789 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-5789 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-5789 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5789 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5789 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5789 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5789 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-5789 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:PWY-5789 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-5789.

Original kinetic tables establish the activities of five recombinant M. sedula proteins. The native carboxylase assembly model and five transferred metal assignments now carry formal prediction labels.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-5789.

The purified native carboxylase contains all three named subunits. Substrate-specific assays identify both 4-hydroxybutyrate ligases, the dehydratase, the bifunctional Msed_0399 and the β-ketothiolase. The two 4-hydroxybutyrate ligase measurements come from Table 3 of PMID:23258541. Individual kinetic measurements in PMID:24532060 are in Table 2. The zinc content of the S. tokodaii protein and the magnesium-containing ligase assays constrain what can be assigned to each M. sedula protein.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:PWY-5789.

The predecessor had no open formal findings. The present graph and review identify each experimental preparation and mark the remaining inferred assignments.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-5789.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 164 top-level edges, 0 detailed contexts, and 109 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T032902Z-hydroxypropionate-hydroxybutyrate-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The predecessor had no open formal findings. The present graph and review identify each experimental preparation and mark the remaining inferred assignments. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-5789; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The purified native carboxylase contains all three named subunits. Substrate-specific assays identify both 4-hydroxybutyrate ligases, the dehydratase, the bifunctional Msed_0399 and the β-ketothiolase. |
| two-4hb-ligases | PMID:23258541; Table 3, 4HB rows for Msed_0394 and Msed_0406. Methods, CoA synthetase assays. | supports | Purified Msed_0394 and Msed_0406 had apparent maximal activities of 0.22 and 1.7 µmol/min/mg with 4-hydroxybutyrate. Their apparent substrate Km values were 1.54 and 2.00 mM, respectively. |
| ligase-assay-magnesium | PMID:23258541; Experimental Procedures, CoA Synthetase Assays. Free-CoA and HPLC measurements. | supports | The purified ligase assays used ATP and 5 mM MgCl₂ for the free-CoA readout or 10 mM MgCl₂ for HPLC product confirmation. These assays establish activity in magnesium-containing mixtures. |
| second-4hb-ligase-table | PMID:24532060; Table 2, Msed_0406 4-hydroxybutyrate row. | supports | This study lists 1.69 ± 0.11 µmol/min/mg and a Km of 2.0 ± 0.4 mM for the Msed_0406 ligase on 4-hydroxybutyrate. |
| msed0399-124 | PMID:24532060; Table 2, individual recombinant Msed_0399 kinetic rows. Table 1 identifies the preparations and their earlier sources. | supports | The reported maximal activity of recombinant Msed_0399 for crotonyl-CoA hydration was 20.2 ± 2.3 µmol/min/mg. The table gives the individual enzyme measurement separately from the four-enzyme reconstruction. |
| msed0399-125 | PMID:24532060; Table 2, individual recombinant Msed_0399 kinetic rows. Table 1 identifies the preparations and their earlier sources. | supports | The reported maximal activity of recombinant Msed_0399 for (S)-3-hydroxybutyryl-CoA oxidation was 16.0 ± 1.5 µmol/min/mg. The table gives the individual enzyme measurement separately from the four-enzyme reconstruction. |
| msed1321-kinetics | PMID:24532060; Table 2, Msed_1321 row. Results, Conversion of 4-hydroxybutyrate to acetyl-CoA. | supports | The recombinant 4-hydroxybutyryl-CoA dehydratase had an apparent Vmax of 2.20 ± 0.16 µmol/min/mg and a Km of 0.15 ± 0.04 mM. |
| msed0656-kinetics | PMID:24532060; Table 2, Msed_0656 row. Results, Conversion of 4-hydroxybutyrate to acetyl-CoA. | supports | The recombinant β-ketothiolase had an apparent Vmax of 141 ± 10 µmol/min/mg with acetoacetyl-CoA and a Km of 0.18 ± 0.03 mM. |
| sulfolobus-reductase-zinc | PMID:19429610; Results, Characterization of the recombinant acryloyl-CoA reductase (ST0480). Methods, acryloyl-CoA reductase assay. | supports | Plasma emission spectroscopy measured 0.8 mol Zn per mol of purified recombinant S. tokodaii reductase. Added zinc did not change activity and EDTA treatment did not inactivate this preparation. |
| carboxylase-native-mass | PMID:12581213; Figure 2B, lanes 6 and 8. Results, pp. 740–741, and Discussion, proposed quaternary structure. | supports | The active native fraction eluted at 560 ± 50 kDa. N-terminal sequencing identified two chains in the 57 kDa band and AccB in the smaller band. The authors calculated 530 kDa for four units each containing the three chains. |

## Limits And Additional Notes

- The native mass and three N termini support the proposed carboxylase architecture. The exact copy numbers remain modeled.
- The magnesium-containing ligase assays establish activity in those mixtures. Direct metal binding, manganese substitution and native occupancy remain unresolved.
- The 0.8 Zn per reductase monomer measurement applies to S. tokodaii.
- The relative contribution of alternative hydratases and dehydrogenases depends on cellular conditions.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-metallosphaera-carbon-fixation-preparations
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of 3-hydroxypropanoate/4-hydroxybutanate cycle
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
verdict: pass_with_limitations
scientific_review: true
summary: Original kinetic tables establish the activities of five recombinant M. sedula
  proteins. The native carboxylase assembly model and five transferred metal assignments
  now carry formal prediction labels.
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
  - path: data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml
    sha256: a518b8d961c733613ef37910810790443471ab21445ee901cf0ffab0c768e14d
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261214T032902Z-hydroxypropionate-hydroxybutyrate-causal-graph/review.yaml
    sha256: ce52d7d6acb27be298ee4e99e79034167f752d77aec308f67fddcf5cd4761ce1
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
- target_id: MetaCyc:PWY-5789
  path: data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml
  label: 3-hydroxypropanoate/4-hydroxybutanate cycle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5789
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
  - MetaCyc:PWY-5789
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:PWY-5789
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5789
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: a518b8d961c733613ef37910810790443471ab21445ee901cf0ffab0c768e14d
  summary: The current native record has 164 top-level edges, 0 detailed contexts,
    and 109 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T032902Z-hydroxypropionate-hydroxybutyrate-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: ce52d7d6acb27be298ee4e99e79034167f752d77aec308f67fddcf5cd4761ce1
  summary: The predecessor had no open formal findings. The present graph and review
    identify each experimental preparation and mark the remaining inferred assignments.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-5789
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
  summary: The purified native carboxylase contains all three named subunits. Substrate-specific
    assays identify both 4-hydroxybutyrate ligases, the dehydratase, the bifunctional
    Msed_0399 and the β-ketothiolase.
- evidence_id: two-4hb-ligases
  kind: primary_source
  reference: PMID:23258541
  locator: Table 3, 4HB rows for Msed_0394 and Msed_0406. Methods, CoA synthetase
    assays.
  summary: Purified Msed_0394 and Msed_0406 had apparent maximal activities of 0.22
    and 1.7 µmol/min/mg with 4-hydroxybutyrate. Their apparent substrate Km values
    were 1.54 and 2.00 mM, respectively.
  snapshot_sha256: 9071887acd9c68311ab76e39c0d5d3c93f29ff4c819df66920d01b022cc71a0d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ligase-assay-magnesium
  kind: primary_source
  reference: PMID:23258541
  locator: Experimental Procedures, CoA Synthetase Assays. Free-CoA and HPLC measurements.
  summary: The purified ligase assays used ATP and 5 mM MgCl₂ for the free-CoA readout
    or 10 mM MgCl₂ for HPLC product confirmation. These assays establish activity
    in magnesium-containing mixtures.
  snapshot_sha256: 9071887acd9c68311ab76e39c0d5d3c93f29ff4c819df66920d01b022cc71a0d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: second-4hb-ligase-table
  kind: primary_source
  reference: PMID:24532060
  locator: Table 2, Msed_0406 4-hydroxybutyrate row.
  summary: This study lists 1.69 ± 0.11 µmol/min/mg and a Km of 2.0 ± 0.4 mM for the
    Msed_0406 ligase on 4-hydroxybutyrate.
  snapshot_sha256: d0241ab0f508e37f712d9a319ff2256669d71b3da5dac35b6c6aef73485daba9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: msed0399-124
  kind: primary_source
  reference: PMID:24532060
  locator: Table 2, individual recombinant Msed_0399 kinetic rows. Table 1 identifies
    the preparations and their earlier sources.
  summary: The reported maximal activity of recombinant Msed_0399 for crotonyl-CoA
    hydration was 20.2 ± 2.3 µmol/min/mg. The table gives the individual enzyme measurement
    separately from the four-enzyme reconstruction.
  snapshot_sha256: d0241ab0f508e37f712d9a319ff2256669d71b3da5dac35b6c6aef73485daba9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: msed0399-125
  kind: primary_source
  reference: PMID:24532060
  locator: Table 2, individual recombinant Msed_0399 kinetic rows. Table 1 identifies
    the preparations and their earlier sources.
  summary: The reported maximal activity of recombinant Msed_0399 for (S)-3-hydroxybutyryl-CoA
    oxidation was 16.0 ± 1.5 µmol/min/mg. The table gives the individual enzyme measurement
    separately from the four-enzyme reconstruction.
  snapshot_sha256: d0241ab0f508e37f712d9a319ff2256669d71b3da5dac35b6c6aef73485daba9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: msed1321-kinetics
  kind: primary_source
  reference: PMID:24532060
  locator: Table 2, Msed_1321 row. Results, Conversion of 4-hydroxybutyrate to acetyl-CoA.
  summary: The recombinant 4-hydroxybutyryl-CoA dehydratase had an apparent Vmax of
    2.20 ± 0.16 µmol/min/mg and a Km of 0.15 ± 0.04 mM.
  snapshot_sha256: d0241ab0f508e37f712d9a319ff2256669d71b3da5dac35b6c6aef73485daba9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: msed0656-kinetics
  kind: primary_source
  reference: PMID:24532060
  locator: Table 2, Msed_0656 row. Results, Conversion of 4-hydroxybutyrate to acetyl-CoA.
  summary: The recombinant β-ketothiolase had an apparent Vmax of 141 ± 10 µmol/min/mg
    with acetoacetyl-CoA and a Km of 0.18 ± 0.03 mM.
  snapshot_sha256: d0241ab0f508e37f712d9a319ff2256669d71b3da5dac35b6c6aef73485daba9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sulfolobus-reductase-zinc
  kind: primary_source
  reference: PMID:19429610
  locator: Results, Characterization of the recombinant acryloyl-CoA reductase (ST0480).
    Methods, acryloyl-CoA reductase assay.
  summary: Plasma emission spectroscopy measured 0.8 mol Zn per mol of purified recombinant
    S. tokodaii reductase. Added zinc did not change activity and EDTA treatment did
    not inactivate this preparation.
  snapshot_sha256: e8ab5fb758090f23ffb714c457afa2689482e9d5078209de0fbe30d593ef398d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: carboxylase-native-mass
  kind: primary_source
  reference: PMID:12581213
  locator: Figure 2B, lanes 6 and 8. Results, pp. 740–741, and Discussion, proposed
    quaternary structure.
  summary: The active native fraction eluted at 560 ± 50 kDa. N-terminal sequencing
    identified two chains in the 57 kDa band and AccB in the smaller band. The authors
    calculated 530 kDa for four units each containing the three chains.
  snapshot_sha256: 8701f3b037a247208bfdf96ae0c1277be92a96da99fc441e1b003bf6ef0c0627
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Original kinetic tables establish the activities of five recombinant M.
    sedula proteins. The native carboxylase assembly model and five transferred metal
    assignments now carry formal prediction labels.
  target_ids:
  - MetaCyc:PWY-5789
  evidence_ids:
  - native
  - two-4hb-ligases
  - ligase-assay-magnesium
  - second-4hb-ligase-table
  - msed0399-124
  - msed0399-125
  - msed1321-kinetics
  - msed0656-kinetics
  - sulfolobus-reductase-zinc
  - carboxylase-native-mass
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The purified native carboxylase contains all three named subunits. Substrate-specific
    assays identify both 4-hydroxybutyrate ligases, the dehydratase, the bifunctional
    Msed_0399 and the β-ketothiolase. The two 4-hydroxybutyrate ligase measurements
    come from Table 3 of PMID:23258541. Individual kinetic measurements in PMID:24532060
    are in Table 2. The zinc content of the S. tokodaii protein and the magnesium-containing
    ligase assays constrain what can be assigned to each M. sedula protein.
  target_ids:
  - MetaCyc:PWY-5789
  evidence_ids:
  - native
  - two-4hb-ligases
  - ligase-assay-magnesium
  - second-4hb-ligase-table
  - msed0399-124
  - msed0399-125
  - msed1321-kinetics
  - msed0656-kinetics
  - sulfolobus-reductase-zinc
  - carboxylase-native-mass
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The predecessor had no open formal findings. The present graph and review
    identify each experimental preparation and mark the remaining inferred assignments.
  target_ids:
  - MetaCyc:PWY-5789
  evidence_ids:
  - native
  - two-4hb-ligases
  - ligase-assay-magnesium
  - second-4hb-ligase-table
  - msed0399-124
  - msed0399-125
  - msed1321-kinetics
  - msed0656-kinetics
  - sulfolobus-reductase-zinc
  - carboxylase-native-mass
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:PWY-5789
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- The native mass and three N termini support the proposed carboxylase architecture.
  The exact copy numbers remain modeled.
- The magnesium-containing ligase assays establish activity in those mixtures. Direct
  metal binding, manganese substitution and native occupancy remain unresolved.
- The 0.8 Zn per reductase monomer measurement applies to S. tokodaii.
- The relative contribution of alternative hydratases and dehydrogenases depends on
  cellular conditions.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T032902Z-hydroxypropionate-hydroxybutyrate-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
