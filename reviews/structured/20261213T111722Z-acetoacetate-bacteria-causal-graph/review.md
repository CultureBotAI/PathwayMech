# Scientific self-review of acetoacetate degradation (to acetyl CoA)

- Review: 20261213T111722Z-acetoacetate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T11:17:14Z
- Finished UTC: 2026-12-13T11:17:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

52 edges distinguish enzyme-specific inhibition, AtoC control of structural genes and encoded proteins, with strengthened AtoB primary evidence.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base eda0f7cf6d1fce6761e85ca786f2189b6a46eac6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:ACETOACETATE-DEG-PWY | data/pathways/acetoacetate-degradation.yaml | maintained | acetoacetate degradation (to acetyl CoA) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:ACETOACETATE-DEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:ACETOACETATE-DEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:ACETOACETATE-DEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:ACETOACETATE-DEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:ACETOACETATE-DEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:ACETOACETATE-DEG-PWY | ========== 8291 passed, 3 skipped, 12 warnings in 2782.80s (0:46:22) =========== |
| just lint | passed | True | MetaCyc:ACETOACETATE-DEG-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:ACETOACETATE-DEG-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:ACETOACETATE-DEG-PWY | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch89/kgx | passed | True | MetaCyc:ACETOACETATE-DEG-PWY | All 52 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:ACETOACETATE-DEG-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Pathway, protein and preparation identity

identity: supported. Targets: MetaCyc:ACETOACETATE-DEG-PWY.

Three exact MetaCyc atoD/atoA/atoB gene identities encode P76458/P76459/P76461. Two complete EcoCyc 27.0 activity originals establish enzyme-specific inhibitor endpoints. Database MG1655 context remains distinct from E. coli B preparations and the tagged BL21-derived AtoB experiment.

### Directed material chemistry

graph: supported. Targets: MetaCyc:ACETOACETATE-DEG-PWY.

Two exact Rhea equations independently balance by element and charge. Native chemical, protein-residue and activity identities remain distinct; generic protein states are not assigned invented whole-protein formulas. All retained source roles and assembly annotations were re-inspected.

### Causal predicates and experimental scope

evidence: supported. Targets: MetaCyc:ACETOACETATE-DEG-PWY.

The inspected 1975 thiolase purification,2007 AtoC promoter experiments,2016 AtoB Methods/Results and 2022 transferase assays support distinct preparations. AtoC control is assigned to structural genes, not direct protein activation. PDB 5F0V/5F38 sequences omit the terminal Asn and have tag/modification differences; they are not asserted identical to every biochemical construct.

### Graph and source coverage

completeness: supported. Targets: MetaCyc:ACETOACETATE-DEG-PWY.

All 52 edges retain local endpoints and traceable source evidence. Original graph facts are preserved or explicitly narrowed, and current reference hashes match selected objects. This distinguishes source coverage from direct experimental support.

### Remaining scientific and source limits

evidence: unknown. Targets: MetaCyc:ACETOACETATE-DEG-PWY.

Older transferase and 1976 kinetic papers remain abstract/database-level support; exact inhibitor preparations and potency are incompletely specified. The 2016 figure pixels/SI and detailed YdiF supplementary clone information were not inspected. Retained YdiF reverse-assay evidence is not silently made a physiological forward flux.

### Native and generated agreement

representation: supported. Targets: MetaCyc:ACETOACETATE-DEG-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Complete native MetaCyc/EcoCyc objects; exact Rhea and pinned ChEBI; native-reading-receipt.json; native-role-check.json; formal-chemistry-check.json | supports | Two exact Rhea equations independently balance by element and charge. Native chemical, protein-residue and activity identities remain distinct; generic protein states are not assigned invented whole-protein formulas. All retained source roles and assembly annotations were re-inspected. |
| identity | Exact native participants and source-specific identity records; gene-reading-receipt.json; protein-reading-receipt.json; new-protein-reading-receipt.json; taxonomy-reading-receipt.json | supports | Three exact MetaCyc atoD/atoA/atoB gene identities encode P76458/P76459/P76461. Two complete EcoCyc 27.0 activity originals establish enzyme-specific inhibitor endpoints. Database MG1655 context remains distinct from E. coli B preparations and the tagged BL21-derived AtoB experiment. |
| primary | PMID:236278; PMID:17616594; PMID:27380370; PMID:36333310; Source-specific primary reading receipts; original and derived evidence files | supports | The inspected 1975 thiolase purification,2007 AtoC promoter experiments,2016 AtoB Methods/Results and 2022 transferase assays support distinct preparations. AtoC control is assigned to structural genes, not direct protein activation. PDB 5F0V/5F38 sequences omit the terminal Asn and have tag/modification differences; they are not asserted identical to every biochemical construct. |
| boundaries | Selected primary acquisition, complete-original recovery and reviewed evidence limits; historical-source-gaps.json; preview-curation.json; source-specific reading receipts | supports | Older transferase and 1976 kinetic papers remain abstract/database-level support; exact inhibitor preparations and potency are incompletely specified. The 2016 figure pixels/SI and detailed YdiF supplementary clone information were not inspected. Retained YdiF reverse-assay evidence is not silently made a physiological forward flux. |
| projection | data/pathways/acetoacetate-degradation.yaml; pages/records/MetaCyc_ACETOACETATE-DEG-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 52 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/acetoacetate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Older transferase and 1976 kinetic papers remain abstract/database-level support; exact inhibitor preparations and potency are incompletely specified. The 2016 figure pixels/SI and detailed YdiF supplementary clone information were not inspected. Retained YdiF reverse-assay evidence is not silently made a physiological forward flux.
- Agent self-review only; maintained application, required gates and full suite precede final saved review.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. A subsequent description-only correction clarified AtoB and YdiF source-access scope, with fresh generated-projection reading and all required gates passing after the correction. All134 edges retain exact local endpoints. Acetoacetate regulation now targets verified structural genes or enzyme-specific activities, with complete issuing authority originals. Glutaryl-CoA material coefficients, assembly annotations and intermediate handoffs match exact sources; BamM composite evidence is distinct from nondecarboxylating-member support. Source-specific receipts preserve original, derived and partial-primary reading scopes, incomplete cofactor occupancy and unresolved physiological/kinetic claims.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T111722Z-acetoacetate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of acetoacetate degradation (to acetyl CoA)
started_at: '2026-12-13T11:17:14Z'
finished_at: '2026-12-13T11:17:22Z'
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
summary: 52 edges distinguish enzyme-specific inhibition, AtoC control of structural
  genes and encoded proteins, with strengthened AtoB primary evidence.
source:
  git_revision: eda0f7cf6d1fce6761e85ca786f2189b6a46eac6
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
  - path: data/pathways/acetoacetate-degradation.yaml
    sha256: 83710aeeb3787f9e912fb8af1e40ec25592685d9152a31bfff985baa6ce85a0e
    role: target
  - path: research/causal_graphs/2026-12-10/acetoacetate-bacteria-sources.json
    sha256: 1383017eb2a3ceca81a10df106fff09451de7bec7631e682c080bbc2e9ae06e4
    role: context
  - path: research/causal_graphs/2026-12-10/eighty-ninth-batch-authority-additions.json
    sha256: 458fe62326a843e2f429098608735aaf7a4117f30f29b94aaa80f01bbe86e81d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:ACETOACETATE-DEG-PWY
  path: data/pathways/acetoacetate-degradation.yaml
  label: acetoacetate degradation (to acetyl CoA)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetoacetate-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2782.80s (0:46:22) ===========
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch89/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch89/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 52 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Complete native MetaCyc/EcoCyc objects; exact Rhea and pinned ChEBI
  locator: native-reading-receipt.json; native-role-check.json; formal-chemistry-check.json
  summary: Two exact Rhea equations independently balance by element and charge. Native
    chemical, protein-residue and activity identities remain distinct; generic protein
    states are not assigned invented whole-protein formulas. All retained source roles
    and assembly annotations were re-inspected.
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Exact native participants and source-specific identity records
  locator: gene-reading-receipt.json; protein-reading-receipt.json; new-protein-reading-receipt.json;
    taxonomy-reading-receipt.json
  summary: Three exact MetaCyc atoD/atoA/atoB gene identities encode P76458/P76459/P76461.
    Two complete EcoCyc 27.0 activity originals establish enzyme-specific inhibitor
    endpoints. Database MG1655 context remains distinct from E. coli B preparations
    and the tagged BL21-derived AtoB experiment.
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:236278; PMID:17616594; PMID:27380370; PMID:36333310
  locator: Source-specific primary reading receipts; original and derived evidence
    files
  summary: The inspected 1975 thiolase purification,2007 AtoC promoter experiments,2016
    AtoB Methods/Results and 2022 transferase assays support distinct preparations.
    AtoC control is assigned to structural genes, not direct protein activation. PDB
    5F0V/5F38 sequences omit the terminal Asn and have tag/modification differences;
    they are not asserted identical to every biochemical construct.
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Selected primary acquisition, complete-original recovery and reviewed
    evidence limits
  locator: historical-source-gaps.json; preview-curation.json; source-specific reading
    receipts
  summary: Older transferase and 1976 kinetic papers remain abstract/database-level
    support; exact inhibitor preparations and potency are incompletely specified.
    The 2016 figure pixels/SI and detailed YdiF supplementary clone information were
    not inspected. Retained YdiF reverse-assay evidence is not silently made a physiological
    forward flux.
  search_scope: Exact selected pathway claims and named primary leads; local recovery
    included hidden and ignored files. Selected-file mismatch is not global absence.
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/acetoacetate-degradation.yaml; pages/records/MetaCyc_ACETOACETATE-DEG-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 52 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/acetoacetate-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Pathway, protein and preparation identity
  outcome: supported
  summary: Three exact MetaCyc atoD/atoA/atoB gene identities encode P76458/P76459/P76461.
    Two complete EcoCyc 27.0 activity originals establish enzyme-specific inhibitor
    endpoints. Database MG1655 context remains distinct from E. coli B preparations
    and the tagged BL21-derived AtoB experiment.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- assessment_id: material
  area: graph
  topic: Directed material chemistry
  outcome: supported
  summary: Two exact Rhea equations independently balance by element and charge. Native
    chemical, protein-residue and activity identities remain distinct; generic protein
    states are not assigned invented whole-protein formulas. All retained source roles
    and assembly annotations were re-inspected.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- assessment_id: causality
  area: evidence
  topic: Causal predicates and experimental scope
  outcome: supported
  summary: The inspected 1975 thiolase purification,2007 AtoC promoter experiments,2016
    AtoB Methods/Results and 2022 transferase assays support distinct preparations.
    AtoC control is assigned to structural genes, not direct protein activation. PDB
    5F0V/5F38 sequences omit the terminal Asn and have tag/modification differences;
    they are not asserted identical to every biochemical construct.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- assessment_id: coverage
  area: completeness
  topic: Graph and source coverage
  outcome: supported
  summary: All 52 edges retain local endpoints and traceable source evidence. Original
    graph facts are preserved or explicitly narrowed, and current reference hashes
    match selected objects. This distinguishes source coverage from direct experimental
    support.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Three exact MetaCyc atoD/atoA/atoB gene identities encode P76458/P76459/P76461.
      Two complete EcoCyc 27.0 activity originals establish enzyme-specific inhibitor
      endpoints. Database MG1655 context remains distinct from E. coli B preparations
      and the tagged BL21-derived AtoB experiment.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Older transferase and 1976 kinetic papers remain abstract/database-level
      support; exact inhibitor preparations and potency are incompletely specified.
      The 2016 figure pixels/SI and detailed YdiF supplementary clone information
      were not inspected. Retained YdiF reverse-assay evidence is not silently made
      a physiological forward flux.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 52 edges retain local endpoints and traceable source evidence. Original
      graph facts are preserved or explicitly narrowed, and current reference hashes
      match selected objects. This distinguishes source coverage from direct experimental
      support.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Purified native/recombinant proteins, genetics, structural metadata, database
      assertions and abstracts remain distinct.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining scientific and source limits
  outcome: unknown
  summary: Older transferase and 1976 kinetic papers remain abstract/database-level
    support; exact inhibitor preparations and potency are incompletely specified.
    The 2016 figure pixels/SI and detailed YdiF supplementary clone information were
    not inspected. Retained YdiF reverse-assay evidence is not silently made a physiological
    forward flux.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:ACETOACETATE-DEG-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Older transferase and 1976 kinetic papers remain abstract/database-level support;
  exact inhibitor preparations and potency are incompletely specified. The 2016 figure
  pixels/SI and detailed YdiF supplementary clone information were not inspected.
  Retained YdiF reverse-assay evidence is not silently made a physiological forward
  flux.
- Agent self-review only; maintained application, required gates and full suite precede
  final saved review.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. A subsequent description-only
  correction clarified AtoB and YdiF source-access scope, with fresh generated-projection
  reading and all required gates passing after the correction. All134 edges retain
  exact local endpoints. Acetoacetate regulation now targets verified structural genes
  or enzyme-specific activities, with complete issuing authority originals. Glutaryl-CoA
  material coefficients, assembly annotations and intermediate handoffs match exact
  sources; BamM composite evidence is distinct from nondecarboxylating-member support.
  Source-specific receipts preserve original, derived and partial-primary reading
  scopes, incomplete cofactor occupancy and unresolved physiological/kinetic claims.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
