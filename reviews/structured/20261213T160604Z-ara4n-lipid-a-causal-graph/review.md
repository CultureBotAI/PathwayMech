# Scientific self-review of l-ara4n-modified-lipid-a-biosynthesis

- Review: 20261213T160604Z-ara4n-lipid-a-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T15:22:03Z
- Finished UTC: 2026-12-13T16:06:04Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Remove source-organism-as-assay-taxon fields from UniProt and MetaCyc evidence. Independently verify all 26 material coefficients, six equations, the ArnA component count 6 and five material handoffs. Separate Salmonella ArnC/ArnD constructs and metal experiments from E. coli genetics; retain ArnE/F transport inference without inventing a demonstrated heterodimer. Restrict unrecovered 15807526 full-paper assertions to its inspected abstract and add directly inspected ArnA oligomer and ArnE/F assay context.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1338 | data/pathways/l-ara4n-modified-lipid-a-biosynthesis.yaml | maintained | polymyxin resistance |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-1338 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1338 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1338 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1338 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1338 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1338 | ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) =========== |
| just lint | passed | True | MetaCyc:PWY0-1338 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-1338 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-1338 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch91/kgx | passed | True | MetaCyc:PWY0-1338 | All 50 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-1338 | No whitespace errors. |

## Scientific And Domain Assessments

### identity

identity: supported. Targets: MetaCyc:PWY0-1338.

Selected E. coli protein identities, native complexes and reaction scope remain distinct from source organism labels and assay systems. Salmonella ArnC/ArnD expressed in E. coli remain Salmonella proteins; ArnB dimer is similarity-derived and ArnA hexamer is preparation-specific.

### material

graph: supported. Targets: MetaCyc:PWY0-1338.

All26 material coefficients, six exact directed equations, ArnA component count6 and five intermediate handoffs were independently verified. ArnB uses the right-to-left member; ArnT is a two-transfer net equation. Native pathway narrative errors are not propagated into the graph.

### causality

evidence: supported. Targets: MetaCyc:PWY0-1338.

Full main texts support ArnA oligomer and domain distinctions, E. coli MST100 ArnE/F/ArnD genetic experiments and separately scoped Salmonella ArnC/ArnD preparations. ArnC Mn was added but not confidently modeled; ArnD metal and analog assays do not establish E. coli physiological metal identity.

### coverage

completeness: supported. Targets: MetaCyc:PWY0-1338.

All50 edges retain their original local endpoints and traceable evidence. Source-organism assay labels are removed and inaccessible ArnA transformylase full-paper claims are reduced to the inspected abstract. ArnE/F transport is supported without claiming purified sufficiency or a demonstrated heterodimer.

### limits

evidence: unknown. Targets: MetaCyc:PWY0-1338.

ArnB dimer remains a similarity annotation; ArnA hexamer is preparation-specific and not obligatory for isolated domains. ArnE/F purified transport, fixed heterodimer stoichiometry and energy coupling remain unestablished. The 2019 ArnA paper and several older papers are limited to indexed abstracts; no original figures, coordinates or supplements inspected. The native ArnT equation summarizes two transfers; it does not impose double modification on every lipid-A molecule.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1338.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected exact pathway evidence and retained provenance; gocam-fact-replay.json; formal-chemistry-check.json; native-scientific-reading-receipt.json | supports | All26 material coefficients, six exact directed equations, ArnA component count6 and five intermediate handoffs were independently verified. ArnB uses the right-to-left member; ArnT is a two-transfer net equation. Native pathway narrative errors are not propagated into the graph. |
| identity | Selected exact pathway evidence and retained provenance; protein-reading-receipt.json; draft-reading-receipt.json | supports | Selected E. coli protein identities, native complexes and reaction scope remain distinct from source organism labels and assay systems. Salmonella ArnC/ArnD expressed in E. coli remain Salmonella proteins; ArnB dimer is similarity-derived and ArnA hexamer is preparation-specific. |
| primary | Selected exact pathway evidence and retained provenance; Primary-specific main-text reading receipts; primary-abstract-reading-receipt.json | supports | Full main texts support ArnA oligomer and domain distinctions, E. coli MST100 ArnE/F/ArnD genetic experiments and separately scoped Salmonella ArnC/ArnD preparations. ArnC Mn was added but not confidently modeled; ArnD metal and analog assays do not establish E. coli physiological metal identity. |
| boundaries | Selected exact pathway evidence and retained provenance; historical-source-gaps.json; source-specific acquisition/rejection receipts | supports | ArnB dimer remains a similarity annotation; ArnA hexamer is preparation-specific and not obligatory for isolated domains. ArnE/F purified transport, fixed heterodimer stoichiometry and energy coupling remain unestablished. The 2019 ArnA paper and several older papers are limited to indexed abstracts; no original figures, coordinates or supplements inspected. The native ArnT equation summarizes two transfers; it does not impose double modification on every lipid-A molecule. |
| projection | data/pathways/l-ara4n-modified-lipid-a-biosynthesis.yaml; pages/records/MetaCyc_PWY0-1338.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 50 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ara4n-lipid-a-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- ArnB dimer remains a similarity annotation; ArnA hexamer is preparation-specific and not obligatory for isolated domains.
- ArnE/F purified transport, fixed heterodimer stoichiometry and energy coupling remain unestablished.
- The 2019 ArnA paper and several older papers are limited to indexed abstracts; no original figures, coordinates or supplements inspected.
- The native ArnT equation summarizes two transfers; it does not impose double modification on every lipid-A molecule.
- Agent self-review only; final maintained gates, full suite and projection reading remain prerequisites.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 93 current edges retain local endpoints and traceable evidence. All 30 original GO-CAM assertions were replayed; six material inferences, two LpxB roles and two conditional LpxC inhibition edges were added. The separate aminoarabinose graph retains 26 verified material coefficients, six balanced equations, component count 6 and five handoffs. Exact source and assay boundaries remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T160604Z-ara4n-lipid-a-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of l-ara4n-modified-lipid-a-biosynthesis
started_at: '2026-12-13T15:22:03Z'
finished_at: '2026-12-13T16:06:04Z'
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
summary: Remove source-organism-as-assay-taxon fields from UniProt and MetaCyc evidence.
  Independently verify all 26 material coefficients, six equations, the ArnA component
  count 6 and five material handoffs. Separate Salmonella ArnC/ArnD constructs and
  metal experiments from E. coli genetics; retain ArnE/F transport inference without
  inventing a demonstrated heterodimer. Restrict unrecovered 15807526 full-paper assertions
  to its inspected abstract and add directly inspected ArnA oligomer and ArnE/F assay
  context.
source:
  git_revision: d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2bc418432f0af6454951ba766f7ec53bc454ca66a9e3177f69a0823f9ddffcec
    role: context
  - path: data/pathways/l-ara4n-modified-lipid-a-biosynthesis.yaml
    sha256: ef30ed230dafee5e588d0e4a6a69b51444fca0a389f5b9bbeb6fd9aa6bc99a2b
    role: target
  - path: research/causal_graphs/2026-12-10/ara4n-lipid-a-sources.json
    sha256: 224c31184896088a4470f2111a14f5d478d5e7ea78a4167d0e76829301143836
    role: context
  - path: research/causal_graphs/2026-12-10/ninety-first-batch-authority-additions.json
    sha256: 1c058504b684e3b0ef5fe004e4f7e82390dc22ed343e64a6d71089287cce5d77
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-1338
  path: data/pathways/l-ara4n-modified-lipid-a-biosynthesis.yaml
  label: polymyxin resistance
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-ara4n-modified-lipid-a-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1338
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1338
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1338
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1338
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1338
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1338
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) ===========
  target_ids:
  - MetaCyc:PWY0-1338
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-1338
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-1338
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY0-1338
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch91/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch91/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 50 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-1338
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1338
evidence:
- evidence_id: native
  kind: database
  reference: Selected exact pathway evidence and retained provenance
  locator: gocam-fact-replay.json; formal-chemistry-check.json; native-scientific-reading-receipt.json
  summary: All26 material coefficients, six exact directed equations, ArnA component
    count6 and five intermediate handoffs were independently verified. ArnB uses the
    right-to-left member; ArnT is a two-transfer net equation. Native pathway narrative
    errors are not propagated into the graph.
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Selected exact pathway evidence and retained provenance
  locator: protein-reading-receipt.json; draft-reading-receipt.json
  summary: Selected E. coli protein identities, native complexes and reaction scope
    remain distinct from source organism labels and assay systems. Salmonella ArnC/ArnD
    expressed in E. coli remain Salmonella proteins; ArnB dimer is similarity-derived
    and ArnA hexamer is preparation-specific.
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Selected exact pathway evidence and retained provenance
  locator: Primary-specific main-text reading receipts; primary-abstract-reading-receipt.json
  summary: Full main texts support ArnA oligomer and domain distinctions, E. coli
    MST100 ArnE/F/ArnD genetic experiments and separately scoped Salmonella ArnC/ArnD
    preparations. ArnC Mn was added but not confidently modeled; ArnD metal and analog
    assays do not establish E. coli physiological metal identity.
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Selected exact pathway evidence and retained provenance
  locator: historical-source-gaps.json; source-specific acquisition/rejection receipts
  summary: ArnB dimer remains a similarity annotation; ArnA hexamer is preparation-specific
    and not obligatory for isolated domains. ArnE/F purified transport, fixed heterodimer
    stoichiometry and energy coupling remain unestablished. The 2019 ArnA paper and
    several older papers are limited to indexed abstracts; no original figures, coordinates
    or supplements inspected. The native ArnT equation summarizes two transfers; it
    does not impose double modification on every lipid-A molecule.
  search_scope: Named pathway claims and primary leads; local historical-object recovery
    included hidden and ignored files. Bounded recovery failure is not global absence.
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-ara4n-modified-lipid-a-biosynthesis.yaml; pages/records/MetaCyc_PWY0-1338.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 50 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ara4n-lipid-a-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: identity
  outcome: supported
  summary: Selected E. coli protein identities, native complexes and reaction scope
    remain distinct from source organism labels and assay systems. Salmonella ArnC/ArnD
    expressed in E. coli remain Salmonella proteins; ArnB dimer is similarity-derived
    and ArnA hexamer is preparation-specific.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY0-1338
- assessment_id: material
  area: graph
  topic: material
  outcome: supported
  summary: All26 material coefficients, six exact directed equations, ArnA component
    count6 and five intermediate handoffs were independently verified. ArnB uses the
    right-to-left member; ArnT is a two-transfer net equation. Native pathway narrative
    errors are not propagated into the graph.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY0-1338
- assessment_id: causality
  area: evidence
  topic: causality
  outcome: supported
  summary: Full main texts support ArnA oligomer and domain distinctions, E. coli
    MST100 ArnE/F/ArnD genetic experiments and separately scoped Salmonella ArnC/ArnD
    preparations. ArnC Mn was added but not confidently modeled; ArnD metal and analog
    assays do not establish E. coli physiological metal identity.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY0-1338
- assessment_id: coverage
  area: completeness
  topic: coverage
  outcome: supported
  summary: All50 edges retain their original local endpoints and traceable evidence.
    Source-organism assay labels are removed and inaccessible ArnA transformylase
    full-paper claims are reduced to the inspected abstract. ArnE/F transport is supported
    without claiming purified sufficiency or a demonstrated heterodimer.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Selected E. coli protein identities, native complexes and reaction scope
      remain distinct from source organism labels and assay systems. Salmonella ArnC/ArnD
      expressed in E. coli remain Salmonella proteins; ArnB dimer is similarity-derived
      and ArnA hexamer is preparation-specific.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: ArnB dimer remains a similarity annotation; ArnA hexamer is preparation-specific
      and not obligatory for isolated domains. ArnE/F purified transport, fixed heterodimer
      stoichiometry and energy coupling remain unestablished. The 2019 ArnA paper
      and several older papers are limited to indexed abstracts; no original figures,
      coordinates or supplements inspected. The native ArnT equation summarizes two
      transfers; it does not impose double modification on every lipid-A molecule.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All50 edges retain their original local endpoints and traceable evidence.
      Source-organism assay labels are removed and inaccessible ArnA transformylase
      full-paper claims are reduced to the inspected abstract. ArnE/F transport is
      supported without claiming purified sufficiency or a demonstrated heterodimer.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Full main texts support ArnA oligomer and domain distinctions, E. coli
      MST100 ArnE/F/ArnD genetic experiments and separately scoped Salmonella ArnC/ArnD
      preparations. ArnC Mn was added but not confidently modeled; ArnD metal and
      analog assays do not establish E. coli physiological metal identity.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY0-1338
- assessment_id: limits
  area: evidence
  topic: limits
  outcome: unknown
  summary: ArnB dimer remains a similarity annotation; ArnA hexamer is preparation-specific
    and not obligatory for isolated domains. ArnE/F purified transport, fixed heterodimer
    stoichiometry and energy coupling remain unestablished. The 2019 ArnA paper and
    several older papers are limited to indexed abstracts; no original figures, coordinates
    or supplements inspected. The native ArnT equation summarizes two transfers; it
    does not impose double modification on every lipid-A molecule.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY0-1338
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-1338
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- ArnB dimer remains a similarity annotation; ArnA hexamer is preparation-specific
  and not obligatory for isolated domains.
- ArnE/F purified transport, fixed heterodimer stoichiometry and energy coupling remain
  unestablished.
- The 2019 ArnA paper and several older papers are limited to indexed abstracts; no
  original figures, coordinates or supplements inspected.
- The native ArnT equation summarizes two transfers; it does not impose double modification
  on every lipid-A molecule.
- Agent self-review only; final maintained gates, full suite and projection reading
  remain prerequisites.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 93 current edges retain
  local endpoints and traceable evidence. All 30 original GO-CAM assertions were replayed;
  six material inferences, two LpxB roles and two conditional LpxC inhibition edges
  were added. The separate aminoarabinose graph retains 26 verified material coefficients,
  six balanced equations, component count 6 and five handoffs. Exact source and assay
  boundaries remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
