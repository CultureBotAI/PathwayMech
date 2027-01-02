# Scientific successor review of shikimate degradation I

- Review: 20261215T143113Z-shikimate-native-primary-acceptors
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two-step shikimate degradation graph now binds the original native IFO3244 substrate panel, kinetics, membrane fraction and PQQ preparation to the specific claims those experiments measured. All 32 triples and seven material coefficients are retained. The exact native IFO3244 shikimate/physiological-quinone pairing remains outside the positive graph.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:SHIKIMATEDEG-PWY | data/pathways/shikimate-degradation-i.yaml | maintained | shikimate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:SHIKIMATEDEG-PWY | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | MetaCyc:SHIKIMATEDEG-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:SHIKIMATEDEG-PWY.

The two-step shikimate degradation graph now binds the original native IFO3244 substrate panel, kinetics, membrane fraction and PQQ preparation to the specific claims those experiments measured. All 32 triples and seven material coefficients are retained. The exact native IFO3244 shikimate/physiological-quinone pairing remains outside the positive graph.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:SHIKIMATEDEG-PWY.

The original publisher body identifies the organism, growth setting, native membrane starting material, holoenzyme maintenance, standard PMS/DCIP assay, quantitative shikimate activity and distinct quinate-based electron-acceptor tests. An independent capture reproduces the scientific content of the primary experiment. At 10 mM, native IFO3244 QDH oxidized shikimate at 25 ± 4.3% of quinate activity. The apparent shikimate Km was 29.67 ± 2.98 mM and Vmax 1.08 ± 0.06 U/mg protein. Methods name quinate as donor for both Q2 and ferricyanide. The source supports a shikimate substrate role with artificial acceptors. The Q2 result is relevant only to quinate. The source also supports the washed-membrane location, quinate-dependent induction under the tested conditions, and PQQ maintenance of the native holoenzyme. The two archived captures reproduce one study.

### Explicit predecessor finding reassessment

completeness: supported. Targets: MetaCyc:SHIKIMATEDEG-PWY.

Resolve gox-shikimate-acceptor, issue key shikimate-20261212-gox-acceptor, through the predecessor’s explicitly authorized qualification/quarantine result. The original data are verified and the unsupported catalyst-to-physiological-reaction assertion remains withheld. Resolution concerns the representation and evidence action, with the biological acceptor still unknown.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:SHIKIMATEDEG-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### gox-shikimate-acceptor: Native IFO3244 shikimate activity is verified and the physiological acceptor pairing is withheld

major / resolved / confirmed; issue key: shikimate-20261212-gox-acceptor.

The original study quantifies shikimate activity in a PMS/DCIP assay and uses quinate in the Q2 and ferricyanide experiments. The shikimate input carries the supported experimental context and the exact native shikimate/physiological-quinone assignment is withheld.

Disposition: The original IFO3244 study measures shikimate oxidation with PMS/DCIP. Its Q2 experiment used quinate. The curated edges now record the shikimate assay and withhold a physiological shikimate–quinone assignment, fulfilling the predecessor action to qualify that pairing.

## Recommended Actions And Acceptance Checks

### verify-gox-shikimate

Completed the preparation-specific primary inspection and the historical action’s qualification alternative. Retain the native shikimate/PMS-DCIP substrate result and separate quinate-dependent acceptor measurements. Continue to withhold shikimate-022 unless a matched IFO3244 native shikimate/quinone experiment directly establishes that pairing.

- Recover and inspect the original preparation-specific substrate and acceptor measurements.
- Keep ADP1, LMD79.41, SA1/AC3 and IFO3244 evidence separate; save supported changes through native history and a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/shikimate-degradation-i.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 32 top-level edges, 0 detailed contexts, and 33 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T120535Z-shikimate-acceptor-evidence-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Resolve gox-shikimate-acceptor, issue key shikimate-20261212-gox-acceptor, through the predecessor’s explicitly authorized qualification/quarantine result. The original data are verified and the unsupported catalyst-to-physiological-reaction assertion remains withheld. Resolution concerns the representation and evidence action, with the biological acceptor still unknown. |
| projection | Final generated record page and KGX export for MetaCyc:SHIKIMATEDEG-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The original publisher body identifies the organism, growth setting, native membrane starting material, holoenzyme maintenance, standard PMS/DCIP assay, quantitative shikimate activity and distinct quinate-based electron-acceptor tests. An independent capture reproduces the scientific content of the primary experiment. |
| ifo-native-assays | PMID:15598527 https://academic.oup.com/femsle/article/241/2/157/654291; Original archived publisher body. Sections 2.2–2.4 and 3.1–3.3. Tables 1–3 and figure captions. | supports | Read sections 2.2–2.4 and 3.1–3.3 and the separate donor and acceptor results. The purified native IFO3244 preparation oxidized 10 mM shikimate at 25 ± 4.3% of the activity for 10 mM quinate in the standard coupled PMS/DCIP assay, pH 6.0, 25 °C. Apparent shikimate Km 29.67 ± 2.98 mM and Vmax 1.08 ± 0.06 U/mg were measured in this preparation. In the Q2 and ferricyanide assays, 10 mM quinate supplied the donor. Q2 reduction was monitored at 275 nm. Table 3 gives apparent Q2 Km 0.007 mM and Vmax 0.95 U/mg protein, for quinate oxidation. No test in the paper yields a physiological electron acceptor for shikimate turnover. The authors separated a washed membrane pellet and solubilized active QDH in detergent before chromatography. They added PQQ and MgCl2 to maintain the holoenzyme and observed partial recovery after PQQ incubation of inactive fractions. Native-gel activity staining used quinate. Denaturing electrophoresis revealed bands near 65 and 21 kDa. The authors proposed cleavage as one interpretation. No sequence equivalence or obligatory two-subunit assembly follows. Figure captions and the complete published tables were read; archived figure pixel data were not used. |
| ifo-second-capture | PMID:15598527 https://web.archive.org/web/20200326175607id_/https://academic.oup.com/femsle/article/241/2/157/654291; 2020 archive snapshot of the same publisher body. Both captures independently compared at scientific paragraphs and each cell of Tables 1–3. | context_only | Hash-verified 2018 and 2020 archived OUP captures contain the same scientific paragraphs used for the candidate and exactly the same three complete normalized table bodies. They are repeat captures of one study. |
| ifo-recombinant-comparison | PMID:20618134 https://doi.org/10.1134/S0006297910040085; Previously inspected partial attributed web text from 2010, lines 0–57, native and recombinant preparations and band discussion. | context_only | The 2010 recombinant PMS/DCIP assay and possible-contaminant interpretation do not identify the electron acceptor for native shikimate oxidation. |
| native-shikimate-reaction | MetaCyc:SHIKIMATE-PQQ-RXN https://biocyc.org/compound?orgid=META&amp;id=SHIKIMATE-PQQ-RXN; Reaction left/right, shikimate input and matched generic quinone/quinol roles. | supports | The native input is shikimate, while the electron acceptor and product are generic quinone classes. Formal stoichiometric roles alone do not establish the acceptor used by a particular IFO3244 preparation. |

## Limits And Additional Notes

- Physiological electron acceptance during shikimate oxidation, membrane orientation, enzyme-to-enzyme channeling and in-vivo flux remain unresolved.
- The 2004 two-band cleavage hypothesis and the 2010 possible-contaminant interpretation remain alternatives. Exact correspondence to a cloned sequence and PQQ binding stoichiometry remain unresolved.
- Acinetobacter baylyi ADP1 gene and expression evidence, LMD 79.41 growth and PQQ-mutant evidence, and separate SA1 holo-QDH/AC3 apo-QDH purifications retain their own strain and preparation scopes.
- The 2010 article remains a partial attributed reading. Archived 2004 table bodies and figure captions were verified. Original figure pixels were not used for these assignments.
- This scientific self-review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-shikimate-native-primary-acceptors
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of shikimate degradation I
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
verdict: pass_with_limitations
scientific_review: true
summary: The two-step shikimate degradation graph now binds the original native IFO3244
  substrate panel, kinetics, membrane fraction and PQQ preparation to the specific
  claims those experiments measured. All 32 triples and seven material coefficients
  are retained. The exact native IFO3244 shikimate/physiological-quinone pairing remains
  outside the positive graph.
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
  - path: data/pathways/shikimate-degradation-i.yaml
    sha256: bb9f80c22c9a1ab00e489750ab6e484dc4c4f9f5f85a07d9960f676a5a07b67c
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T120535Z-shikimate-acceptor-evidence-followup/review.yaml
    sha256: 64b44a02ebedd13c7e54e69684ddea8cee968d10a924f1d70e50a671d05b035e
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
- target_id: MetaCyc:SHIKIMATEDEG-PWY
  path: data/pathways/shikimate-degradation-i.yaml
  label: shikimate degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/shikimate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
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
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/shikimate-degradation-i.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: bb9f80c22c9a1ab00e489750ab6e484dc4c4f9f5f85a07d9960f676a5a07b67c
  summary: The current native record has 32 top-level edges, 0 detailed contexts,
    and 33 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T120535Z-shikimate-acceptor-evidence-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 64b44a02ebedd13c7e54e69684ddea8cee968d10a924f1d70e50a671d05b035e
  summary: Resolve gox-shikimate-acceptor, issue key shikimate-20261212-gox-acceptor,
    through the predecessor’s explicitly authorized qualification/quarantine result.
    The original data are verified and the unsupported catalyst-to-physiological-reaction
    assertion remains withheld. Resolution concerns the representation and evidence
    action, with the biological acceptor still unknown.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:SHIKIMATEDEG-PWY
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
  summary: The original publisher body identifies the organism, growth setting, native
    membrane starting material, holoenzyme maintenance, standard PMS/DCIP assay, quantitative
    shikimate activity and distinct quinate-based electron-acceptor tests. An independent
    capture reproduces the scientific content of the primary experiment.
- evidence_id: ifo-native-assays
  kind: primary_source
  reference: PMID:15598527 https://academic.oup.com/femsle/article/241/2/157/654291
  locator: Original archived publisher body. Sections 2.2–2.4 and 3.1–3.3. Tables
    1–3 and figure captions.
  support: supports
  snapshot_sha256: cc9d8e4bb1b9e222bd79e74cf7ce5c3b89f66e2f5b83e04c471fdf6be5ae5750
  summary: Read sections 2.2–2.4 and 3.1–3.3 and the separate donor and acceptor results.
    The purified native IFO3244 preparation oxidized 10 mM shikimate at 25 ± 4.3%
    of the activity for 10 mM quinate in the standard coupled PMS/DCIP assay, pH 6.0,
    25 °C. Apparent shikimate Km 29.67 ± 2.98 mM and Vmax 1.08 ± 0.06 U/mg were measured
    in this preparation. In the Q2 and ferricyanide assays, 10 mM quinate supplied
    the donor. Q2 reduction was monitored at 275 nm. Table 3 gives apparent Q2 Km
    0.007 mM and Vmax 0.95 U/mg protein, for quinate oxidation. No test in the paper
    yields a physiological electron acceptor for shikimate turnover. The authors separated
    a washed membrane pellet and solubilized active QDH in detergent before chromatography.
    They added PQQ and MgCl2 to maintain the holoenzyme and observed partial recovery
    after PQQ incubation of inactive fractions. Native-gel activity staining used
    quinate. Denaturing electrophoresis revealed bands near 65 and 21 kDa. The authors
    proposed cleavage as one interpretation. No sequence equivalence or obligatory
    two-subunit assembly follows. Figure captions and the complete published tables
    were read; archived figure pixel data were not used.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: ifo-second-capture
  kind: primary_source
  reference: PMID:15598527 https://web.archive.org/web/20200326175607id_/https://academic.oup.com/femsle/article/241/2/157/654291
  locator: 2020 archive snapshot of the same publisher body. Both captures independently
    compared at scientific paragraphs and each cell of Tables 1–3.
  support: context_only
  snapshot_sha256: 198037a72e7d8e72ca5617cf1f7dc525083f175744d0c2f4ce2ad8212defe380
  summary: Hash-verified 2018 and 2020 archived OUP captures contain the same scientific
    paragraphs used for the candidate and exactly the same three complete normalized
    table bodies. They are repeat captures of one study.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: ifo-recombinant-comparison
  kind: primary_source
  reference: PMID:20618134 https://doi.org/10.1134/S0006297910040085
  locator: Previously inspected partial attributed web text from 2010, lines 0–57,
    native and recombinant preparations and band discussion.
  support: context_only
  snapshot_sha256: 1a177cda6a2820505aa80ee04559b8f0147c0b527c14216f0089fb6ca88ca949
  summary: The 2010 recombinant PMS/DCIP assay and possible-contaminant interpretation
    do not identify the electron acceptor for native shikimate oxidation.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: native-shikimate-reaction
  kind: database
  reference: MetaCyc:SHIKIMATE-PQQ-RXN https://biocyc.org/compound?orgid=META&id=SHIKIMATE-PQQ-RXN
  locator: Reaction left/right, shikimate input and matched generic quinone/quinol
    roles.
  support: supports
  snapshot_sha256: 71c965c13cf5d52b57ef1bcb2ed6745e5d44005c74fcd057f503bafca09cfab2
  summary: The native input is shikimate, while the electron acceptor and product
    are generic quinone classes. Formal stoichiometric roles alone do not establish
    the acceptor used by a particular IFO3244 preparation.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The two-step shikimate degradation graph now binds the original native
    IFO3244 substrate panel, kinetics, membrane fraction and PQQ preparation to the
    specific claims those experiments measured. All 32 triples and seven material
    coefficients are retained. The exact native IFO3244 shikimate/physiological-quinone
    pairing remains outside the positive graph.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  evidence_ids:
  - native
  - ifo-native-assays
  - ifo-second-capture
  - ifo-recombinant-comparison
  - native-shikimate-reaction
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The original publisher body identifies the organism, growth setting, native
    membrane starting material, holoenzyme maintenance, standard PMS/DCIP assay, quantitative
    shikimate activity and distinct quinate-based electron-acceptor tests. An independent
    capture reproduces the scientific content of the primary experiment. At 10 mM,
    native IFO3244 QDH oxidized shikimate at 25 ± 4.3% of quinate activity. The apparent
    shikimate Km was 29.67 ± 2.98 mM and Vmax 1.08 ± 0.06 U/mg protein. Methods name
    quinate as donor for both Q2 and ferricyanide. The source supports a shikimate
    substrate role with artificial acceptors. The Q2 result is relevant only to quinate.
    The source also supports the washed-membrane location, quinate-dependent induction
    under the tested conditions, and PQQ maintenance of the native holoenzyme. The
    two archived captures reproduce one study.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  evidence_ids:
  - native
  - ifo-native-assays
  - ifo-second-capture
  - ifo-recombinant-comparison
  - native-shikimate-reaction
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: Resolve gox-shikimate-acceptor, issue key shikimate-20261212-gox-acceptor,
    through the predecessor’s explicitly authorized qualification/quarantine result.
    The original data are verified and the unsupported catalyst-to-physiological-reaction
    assertion remains withheld. Resolution concerns the representation and evidence
    action, with the biological acceptor still unknown.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  evidence_ids:
  - native
  - ifo-native-assays
  - ifo-second-capture
  - ifo-recombinant-comparison
  - native-shikimate-reaction
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  evidence_ids:
  - projection
findings:
- finding_id: gox-shikimate-acceptor
  issue_key: shikimate-20261212-gox-acceptor
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Native IFO3244 shikimate activity is verified and the physiological acceptor
    pairing is withheld
  description: The original study quantifies shikimate activity in a PMS/DCIP assay
    and uses quinate in the Q2 and ferricyanide experiments. The shikimate input carries
    the supported experimental context and the exact native shikimate/physiological-quinone
    assignment is withheld.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  field_paths:
  - mechanistic_edges[id=shikimate-003]
  - mechanistic_edges[id=shikimate-005]
  - mechanistic_edges[id=shikimate-024]
  - mechanistic_edges[id=shikimate-027]
  - references[id=PMID:15598527]
  evidence_ids:
  - native
  - ifo-native-assays
  - ifo-second-capture
  - ifo-recombinant-comparison
  - native-shikimate-reaction
  - predecessor
  normalization_reason: The accepted alternative was to qualify or quarantine the
    native pair after inspecting the original preparation-specific tests. The recovered
    methods and data delimit the experimental scope and the missing biological pairing
    is explicitly identified.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/shikimate-degradation-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161528Z-shikimate-bacteria-causal-graph
    finding_id: gox-shikimate-acceptor
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-shikimate-acceptor-evidence-followup
    finding_id: gox-shikimate-acceptor
  disposition_reason: The original IFO3244 study measures shikimate oxidation with
    PMS/DCIP. Its Q2 experiment used quinate. The curated edges now record the shikimate
    assay and withhold a physiological shikimate–quinone assignment, fulfilling the
    predecessor action to qualify that pairing.
actions:
- action_id: verify-gox-shikimate
  description: Completed the preparation-specific primary inspection and the historical
    action’s qualification alternative. Retain the native shikimate/PMS-DCIP substrate
    result and separate quinate-dependent acceptor measurements. Continue to withhold
    shikimate-022 unless a matched IFO3244 native shikimate/quinone experiment directly
    establishes that pairing.
  finding_ids:
  - gox-shikimate-acceptor
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/shikimate-degradation-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Recover and inspect the original preparation-specific substrate and acceptor measurements.
  - Keep ADP1, LMD79.41, SA1/AC3 and IFO3244 evidence separate; save supported changes
    through native history and a successor assessment.
limitations:
- Physiological electron acceptance during shikimate oxidation, membrane orientation,
  enzyme-to-enzyme channeling and in-vivo flux remain unresolved.
- The 2004 two-band cleavage hypothesis and the 2010 possible-contaminant interpretation
  remain alternatives. Exact correspondence to a cloned sequence and PQQ binding stoichiometry
  remain unresolved.
- Acinetobacter baylyi ADP1 gene and expression evidence, LMD 79.41 growth and PQQ-mutant
  evidence, and separate SA1 holo-QDH/AC3 apo-QDH purifications retain their own strain
  and preparation scopes.
- The 2010 article remains a partial attributed reading. Archived 2004 table bodies
  and figure captions were verified. Original figure pixels were not used for these
  assignments.
- This scientific self-review used the applied record. The regenerated pathway page
  and KGX export were checked, and the required repository checks passed.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T120535Z-shikimate-acceptor-evidence-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
