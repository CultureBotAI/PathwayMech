# E. coli tyrosine synthesis: balanced reactions, alternative aminotransferases and qualified feedback

- Review: 20261210T163825Z-tyrosine-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T16:07:37Z
- Finished UTC: 2026-12-10T16:38:25Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The three-step route preserves all 22 original endpoints with 11 balanced material coefficients, three memberships and two handoffs. Exact TyrB/AspC identity and scoped primary TyrA, PheA and terminal-transamination evidence distinguish reference annotations from historical constructs and assays.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 03f40c4c1c07e8ed2d0ac1b2ab6e6ad3fe8c985b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:TYRSYN | data/pathways/l-tyrosine-biosynthesis-i.yaml | maintained | L-tyrosine biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:TYRSYN | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:TYRSYN | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:TYRSYN | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:TYRSYN | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:TYRSYN | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:TYRSYN | ========== 8252 passed, 3 skipped, 12 warnings in 2366.30s (0:39:26) =========== |
| just lint | passed | True | MetaCyc:TYRSYN | All checks passed. |
| just render-pages | passed | True | MetaCyc:TYRSYN | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:TYRSYN | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx | passed | True | MetaCyc:TYRSYN | All 38 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:TYRSYN | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:TYRSYN.

Exact TyrA/PheA/TyrB/AspC reference identities do not establish complete identity of historical or fusion preparations. PLP and location assertions retain database evidence scope.

### Complete material chemistry

graph: supported. Targets: MetaCyc:TYRSYN.

All three reactions and 11 material roles balance. Shared intermediates and membership are distinct from channeling and obligatory assembly.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:TYRSYN.

Preparation-specific TyrA activities and tyrosine inhibition, PheA mutase activity and phenylalanine inhibition, and genetically isolated TyrB/AspC extract activities support the qualified edges. Resistant mutants are not assigned to reference proteins.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:TYRSYN.

All source reactions and original endpoints remain accounted for; terminal alternatives are separated from obligatory complexes. PheA dehydration outside this branch and universal IlvE contribution are excluded.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:TYRSYN.

Chen abstract domain boundary differs from actual constructs. Lutke schematic IlvE-to-tyrosine assignment is not adopted over condition-specific genetics. Different TyrA specific activities are not normalized to a universal constant.

### Native and generated agreement

representation: supported. Targets: MetaCyc:TYRSYN.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:TYRSYN; RHEA:13898; RHEA:13870; RHEA:15095; ChEBI255; Complete native pathway, reaction, protein and complex scientific XML fields; selected Rhea142 closures and independent chemical formula/charge checks. | supports | All three reactions and 11 material roles balance. Shared intermediates and membership are distinct from channeling and obligatory assembly. |
| identity | UniProtKB:P07023; UniProtKB:P0A9J8; UniProtKB:P04693; UniProtKB:P00509; Exact reviewed entries, native source cross-references, complete functional comments and relevant features. | supports | Exact TyrA/PheA/TyrB/AspC reference identities do not establish complete identity of historical or fusion preparations. PLP and location assertions retain database evidence scope. |
| primary | PMID:12581215; PMID:16269762; PMID:15983; PMID:1514806; Chen2003 original seven-page PDF and all figures/tables; Lutke2005 complete original HTML, Table1 and Figures1-4; Gelfand1977 original scans plus erratum and Nelms1992 original mirror PDF. | supports | Preparation-specific TyrA activities and tyrosine inhibition, PheA mutase activity and phenylalanine inhibition, and genetically isolated TyrB/AspC extract activities support the qualified edges. Resistant mutants are not assigned to reference proteins. |
| boundaries | Chen2003; Lutke2005; Gelfand1977; Nelms1992; Construct tables, domain boundaries, assay directions and genetic restoration conditions. | supports | Chen abstract domain boundary differs from actual constructs. Lutke schematic IlvE-to-tyrosine assignment is not adopted over condition-specific genetics. Different TyrA specific activities are not normalized to a universal constant. |
| projection | data/pathways/l-tyrosine-biosynthesis-i.yaml; pages/records/MetaCyc_TYRSYN.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 38 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tyrosine-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Exact modern reference identity of historic preparations and final fusion sequences remains unverified.
- Fixed physiological oligomerization, channeling and atomic inhibitory sites are not established by the inspected experiments.
- Chen abstract domain boundary differs from actual constructs, and several background citations concern different proteins; those statements are not imported as direct measurements.
- Lutke Figure1 includes IlvE under tyrosine, but Gelfand IlvE restoration did not rescue tyrosine prototrophy under its conditions; no universal absence of IlvE activity is claimed.
- The 2003 and 2005 TyrA specific activities differ greatly; no numerical normalization or common catalytic constant is inferred.
- Mavrides1975 full text is unavailable; title/abstract not promoted to primary mechanistic evidence.
- Native TyrB/AspC dimer and detailed PLP-intermediate descriptions are database annotations; no fixed complex or atomic reaction sequence added.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full suite. One ChEBI term was added from the independent ChEBI255 snapshot; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T163825Z-tyrosine-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli tyrosine synthesis: balanced reactions, alternative aminotransferases
  and qualified feedback'
started_at: '2026-12-10T16:07:37Z'
finished_at: '2026-12-10T16:38:25Z'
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
summary: The three-step route preserves all 22 original endpoints with 11 balanced
  material coefficients, three memberships and two handoffs. Exact TyrB/AspC identity
  and scoped primary TyrA, PheA and terminal-transamination evidence distinguish reference
  annotations from historical constructs and assays.
source:
  git_revision: 03f40c4c1c07e8ed2d0ac1b2ab6e6ad3fe8c985b
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 406acd8400c8235d12fcf13480fe08b0adf6b11d57c567134f191a5f6cfd39e2
    role: context
  - path: data/pathways/l-tyrosine-biosynthesis-i.yaml
    sha256: a5320aead183a9d7c84fd44da08180d2639d9e72fa3159cec65c1a0be2147345
    role: target
  - path: research/causal_graphs/2026-12-10/ninth-batch-authority-additions.json
    sha256: 323718cefbb581a3fec9a00cbd82cce6b29873b8a174cd9c3fb43982b60c7624
    role: context
  - path: research/causal_graphs/2026-12-10/tyrosine-ecoli-sources.json
    sha256: 7f520a263410c93c4450e4db7450233d8a13146decdd6da14db734bc933b56c5
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:TYRSYN
  path: data/pathways/l-tyrosine-biosynthesis-i.yaml
  label: L-tyrosine biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:TYRSYN
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:TYRSYN
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:TYRSYN
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:TYRSYN
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:TYRSYN
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:TYRSYN
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2366.30s (0:39:26) ===========
  target_ids:
  - MetaCyc:TYRSYN
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:TYRSYN
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:TYRSYN
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:TYRSYN
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 38 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:TYRSYN
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:TYRSYN
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:TYRSYN; RHEA:13898; RHEA:13870; RHEA:15095; ChEBI255
  locator: Complete native pathway, reaction, protein and complex scientific XML fields;
    selected Rhea142 closures and independent chemical formula/charge checks.
  summary: All three reactions and 11 material roles balance. Shared intermediates
    and membership are distinct from channeling and obligatory assembly.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P07023; UniProtKB:P0A9J8; UniProtKB:P04693; UniProtKB:P00509
  locator: Exact reviewed entries, native source cross-references, complete functional
    comments and relevant features.
  summary: Exact TyrA/PheA/TyrB/AspC reference identities do not establish complete
    identity of historical or fusion preparations. PLP and location assertions retain
    database evidence scope.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:12581215; PMID:16269762; PMID:15983; PMID:1514806
  locator: Chen2003 original seven-page PDF and all figures/tables; Lutke2005 complete
    original HTML, Table1 and Figures1-4; Gelfand1977 original scans plus erratum
    and Nelms1992 original mirror PDF.
  summary: Preparation-specific TyrA activities and tyrosine inhibition, PheA mutase
    activity and phenylalanine inhibition, and genetically isolated TyrB/AspC extract
    activities support the qualified edges. Resistant mutants are not assigned to
    reference proteins.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Chen2003; Lutke2005; Gelfand1977; Nelms1992
  locator: Construct tables, domain boundaries, assay directions and genetic restoration
    conditions.
  summary: Chen abstract domain boundary differs from actual constructs. Lutke schematic
    IlvE-to-tyrosine assignment is not adopted over condition-specific genetics. Different
    TyrA specific activities are not normalized to a universal constant.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-tyrosine-biosynthesis-i.yaml; pages/records/MetaCyc_TYRSYN.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 38 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tyrosine-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Exact TyrA/PheA/TyrB/AspC reference identities do not establish complete
    identity of historical or fusion preparations. PLP and location assertions retain
    database evidence scope.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries are distinct from tagged TyrA in BL21-derived
      hosts, historical DG34/DG27 extracts and W3110-source PheA expressed in HW1012.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three reactions and 11 material roles balance. Shared intermediates
      and membership are distinct from channeling and obligatory assembly.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All source reactions and original endpoints remain accounted for; terminal
      alternatives are separated from obligatory complexes. PheA dehydration outside
      this branch and universal IlvE contribution are excluded.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:TYRSYN
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All three reactions and 11 material roles balance. Shared intermediates
    and membership are distinct from channeling and obligatory assembly.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries are distinct from tagged TyrA in BL21-derived
      hosts, historical DG34/DG27 extracts and W3110-source PheA expressed in HW1012.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three reactions and 11 material roles balance. Shared intermediates
      and membership are distinct from channeling and obligatory assembly.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All source reactions and original endpoints remain accounted for; terminal
      alternatives are separated from obligatory complexes. PheA dehydration outside
      this branch and universal IlvE contribution are excluded.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:TYRSYN
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Preparation-specific TyrA activities and tyrosine inhibition, PheA mutase
    activity and phenylalanine inhibition, and genetically isolated TyrB/AspC extract
    activities support the qualified edges. Resistant mutants are not assigned to
    reference proteins.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries are distinct from tagged TyrA in BL21-derived
      hosts, historical DG34/DG27 extracts and W3110-source PheA expressed in HW1012.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three reactions and 11 material roles balance. Shared intermediates
      and membership are distinct from channeling and obligatory assembly.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All source reactions and original endpoints remain accounted for; terminal
      alternatives are separated from obligatory complexes. PheA dehydration outside
      this branch and universal IlvE contribution are excluded.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:TYRSYN
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All source reactions and original endpoints remain accounted for; terminal
    alternatives are separated from obligatory complexes. PheA dehydration outside
    this branch and universal IlvE contribution are excluded.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries are distinct from tagged TyrA in BL21-derived
      hosts, historical DG34/DG27 extracts and W3110-source PheA expressed in HW1012.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three reactions and 11 material roles balance. Shared intermediates
      and membership are distinct from channeling and obligatory assembly.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All source reactions and original endpoints remain accounted for; terminal
      alternatives are separated from obligatory complexes. PheA dehydration outside
      this branch and universal IlvE contribution are excluded.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:TYRSYN
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Chen abstract domain boundary differs from actual constructs. Lutke schematic
    IlvE-to-tyrosine assignment is not adopted over condition-specific genetics. Different
    TyrA specific activities are not normalized to a universal constant.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries are distinct from tagged TyrA in BL21-derived
      hosts, historical DG34/DG27 extracts and W3110-source PheA expressed in HW1012.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three reactions and 11 material roles balance. Shared intermediates
      and membership are distinct from channeling and obligatory assembly.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All source reactions and original endpoints remain accounted for; terminal
      alternatives are separated from obligatory complexes. PheA dehydration outside
      this branch and universal IlvE contribution are excluded.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:TYRSYN
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:TYRSYN
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Exact modern reference identity of historic preparations and final fusion sequences
  remains unverified.
- Fixed physiological oligomerization, channeling and atomic inhibitory sites are
  not established by the inspected experiments.
- Chen abstract domain boundary differs from actual constructs, and several background
  citations concern different proteins; those statements are not imported as direct
  measurements.
- Lutke Figure1 includes IlvE under tyrosine, but Gelfand IlvE restoration did not
  rescue tyrosine prototrophy under its conditions; no universal absence of IlvE activity
  is claimed.
- The 2003 and 2005 TyrA specific activities differ greatly; no numerical normalization
  or common catalytic constant is inferred.
- Mavrides1975 full text is unavailable; title/abstract not promoted to primary mechanistic
  evidence.
- Native TyrB/AspC dimer and detailed PLP-intermediate descriptions are database annotations;
  no fixed complex or atomic reaction sequence added.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full
  suite. One ChEBI term was added from the independent ChEBI255 snapshot; all previous
  authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
