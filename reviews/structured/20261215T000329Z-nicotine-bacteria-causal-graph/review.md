# Scientific self-review of nicotine degradation II (pyrrolidine pathway)

- Review: 20261215T000329Z-nicotine-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T23:17:08Z
- Finished UTC: 2026-12-15T00:03:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 99-edge microbial graph has verified source bindings and corrected causal context. The physiological SpmABC electron acceptor and direct purified cofactor identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference have differing formula/charge and are not equated. Exact S16 catalysts and cofactor specificity for the NADP-dependent aldehyde and succinate-semialdehyde oxidation steps remain unassigned. HZN6 purification does not resolve them.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 883c9f39848def85955b6fd1e14c25b887eb9e61.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6993 | data/pathways/nicotine-degradation-ii.yaml | maintained | nicotine degradation II (pyrrolidine pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6993 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6993 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6993 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6993 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6993 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6993 | ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) =========== |
| just lint | passed | True | MetaCyc:PWY-6993 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6993 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6993 | All thirteen exact source mappings and all other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch128/kgx | passed | True | MetaCyc:PWY-6993 | All 99 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6993 | No whitespace errors. |

## Scientific And Domain Assessments

### Source and protein identity

identity: supported. Targets: MetaCyc:PWY-6993.

All 53 references bind exact retained files, with original or derived representation labeled. All 3 original source mappings and existing organism scopes remain unchanged. Source organism is not treated as an experimental assay taxon.

### Reaction identity and material coefficients

graph: supported. Targets: MetaCyc:PWY-6993.

Fifty Rhea material coefficients and five native SpmABC coefficients preserve formal reaction chemistry, including two CycN molecules per oxidative turnover. The ChEBI N-methylmyosmine alias is independently resolved. Generic acceptor chemistry is not an identified physiological partner.

### Causal and experimental scope

evidence: supported. Targets: MetaCyc:PWY-6993.

Four original nicotine full texts distinguish S16 deletion/complementation, recombinant NicA2/Pnao/CycN and downstream enzyme assays. RefSeq132aa equals UniProt, and PDB mature105aa matches28-132; this does not establish native cleavage. Polar spmA interruption does not measure purified SpmABC assembly or cofactor. Coupled-assay NAD(P) cofactors are not assigned to Nfo or Ami.

### Remaining mechanistic coverage

completeness: unknown. Targets: MetaCyc:PWY-6993.

The physiological SpmABC electron acceptor and direct purified cofactor identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference have differing formula/charge and are not equated. Exact S16 catalysts and cofactor specificity for the NADP-dependent aldehyde and succinate-semialdehyde oxidation steps remain unassigned. HZN6 purification does not resolve them.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6993.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### spmabc-physiological-support: SpmABC acceptor and cofactor require direct support

major / open / confirmed; issue key: nicotine-bacteria-20261213-spmabc-physiological-support.

The physiological SpmABC electron acceptor and direct purified cofactor identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference have differing formula/charge and are not equated.

### s16-oxidation-catalysts: Two S16 NADP-linked oxidation steps lack verified catalyst assignments

major / open / confirmed; issue key: nicotine-bacteria-20261213-s16-oxidation-catalysts.

Exact S16 catalysts and cofactor specificity for the NADP-dependent aldehyde and succinate-semialdehyde oxidation steps remain unassigned. HZN6 purification does not resolve them.

## Recommended Actions And Acceptance Checks

### resolve-spmabc-physiological-support

Inspect physiological partner and purified SpmABC cofactor evidence; do not equate conflicting molybdenum-cofactor identities by cross-reference alone.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

### resolve-s16-oxidation-catalysts

Identify exact S16 proteins with inspected biochemical specificity evidence for the retained aldehyde and succinate-semialdehyde steps; keep HZN6 measurements separate.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact retained GO-CAM or MetaCyc, UniProt, Rhea and sequence identity objects; Source reading receipts; private-source-bindings.json; source manifest | supports | All 53 references bind exact retained files, with original or derived representation labeled. All 3 original source mappings and existing organism scopes remain unchanged. Source organism is not treated as an experimental assay taxon. |
| chemistry | Oriented Rhea142 reactions and independent ChEBI255 identities; draft-formal-chemistry-check.json; rhea-roles-reading.txt; chemical-properties.json; cycn-identity-check.json | supports | Fifty Rhea material coefficients and five native SpmABC coefficients preserve formal reaction chemistry, including two CycN molecules per oxidative turnover. The ChEBI N-methylmyosmine alias is independently resolved. Generic acceptor chemistry is not an identified physiological partner. |
| primary | Claim-specific original scientific texts and separately identified indexed abstracts; Source-specific primary reading receipts and exact original source files | supports | Four original nicotine full texts distinguish S16 deletion/complementation, recombinant NicA2/Pnao/CycN and downstream enzyme assays. RefSeq132aa equals UniProt, and PDB mature105aa matches28-132; this does not establish native cleavage. Polar spmA interruption does not measure purified SpmABC assembly or cofactor. Coupled-assay NAD(P) cofactors are not assigned to Nfo or Ami. |
| boundaries | Current graph and explicit scientific evidence gaps; Draft descriptions, qualifiers and source versions | supports | The physiological SpmABC electron acceptor and direct purified cofactor identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference have differing formula/charge and are not equated. Exact S16 catalysts and cofactor specificity for the NADP-dependent aldehyde and succinate-semialdehyde oxidation steps remain unassigned. HZN6 purification does not resolve them. |
| projection | data/pathways/nicotine-degradation-ii.yaml; pages/records/MetaCyc_PWY-6993.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 99 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nicotine-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The physiological SpmABC electron acceptor and direct purified cofactor identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference have differing formula/charge and are not equated.
- Exact S16 catalysts and cofactor specificity for the NADP-dependent aldehyde and succinate-semialdehyde oxidation steps remain unassigned. HZN6 purification does not resolve them.
- HspB two-NADH stoichiometry is the selected formal database equation; original full assay Methods were not recovered.
- CycN downstream reoxidation and native S16 periplasmic localization remain unresolved or predicted.
- Primary main scientific text and Methods were inspected; separate supplements, coordinates and figure pixels were not.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify exact yeast reaction identities,104 material coefficients across both graphs and CycN sequence identity; correct beta-oxidation continuity and Faa2 compartment, qualify primary constructs, and retain Dci1 and nicotine mechanistic gaps.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T000329Z-nicotine-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of nicotine degradation II (pyrrolidine pathway)
started_at: '2026-12-14T23:17:08Z'
finished_at: '2026-12-15T00:03:29Z'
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
summary: The 99-edge microbial graph has verified source bindings and corrected causal
  context. The physiological SpmABC electron acceptor and direct purified cofactor
  identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference have
  differing formula/charge and are not equated. Exact S16 catalysts and cofactor specificity
  for the NADP-dependent aldehyde and succinate-semialdehyde oxidation steps remain
  unassigned. HZN6 purification does not resolve them.
source:
  git_revision: 883c9f39848def85955b6fd1e14c25b887eb9e61
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 12b516a9f9d5ba968a92378be8e1d69c566810fd774d9dc9540ce86c8a775e91
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c85b8f813102596f36881bc6f377bdedca2c5c8db492e4904a3603954d60c292
    role: context
  - path: data/pathways/nicotine-degradation-ii.yaml
    sha256: 23aba1dddc89819728650936e1e4f017f205ddd090eaf72385d329288083d732
    role: target
  - path: research/causal_graphs/2026-12-10/dci1-assignment-conflict-curation.json
    sha256: 3adefb22902234ff67f90a83a5a185c4e28f07a9fa2e30bb9077e08242f79b51
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-eighth-batch-authority-additions.json
    sha256: 2023638b7ac2e17b81c4bc2f389168769f4bfa1cf718555f1dacda80bcf064a6
    role: context
  - path: research/causal_graphs/2026-12-10/nicotine-bacteria-sources.json
    sha256: c047670a6ab3306d63c73059cb7f0e035ee341963af9fe13923dff87297a1726
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:PWY-6993
  path: data/pathways/nicotine-degradation-ii.yaml
  label: nicotine degradation II (pyrrolidine pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6993
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) ===========
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All thirteen exact source mappings and all other parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch128/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch128/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 99 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6993
evidence:
- evidence_id: native
  kind: database
  reference: Exact retained GO-CAM or MetaCyc, UniProt, Rhea and sequence identity
    objects
  locator: Source reading receipts; private-source-bindings.json; source manifest
  summary: All 53 references bind exact retained files, with original or derived representation
    labeled. All 3 original source mappings and existing organism scopes remain unchanged.
    Source organism is not treated as an experimental assay taxon.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Oriented Rhea142 reactions and independent ChEBI255 identities
  locator: draft-formal-chemistry-check.json; rhea-roles-reading.txt; chemical-properties.json;
    cycn-identity-check.json
  summary: Fifty Rhea material coefficients and five native SpmABC coefficients preserve
    formal reaction chemistry, including two CycN molecules per oxidative turnover.
    The ChEBI N-methylmyosmine alias is independently resolved. Generic acceptor chemistry
    is not an identified physiological partner.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Claim-specific original scientific texts and separately identified indexed
    abstracts
  locator: Source-specific primary reading receipts and exact original source files
  summary: Four original nicotine full texts distinguish S16 deletion/complementation,
    recombinant NicA2/Pnao/CycN and downstream enzyme assays. RefSeq132aa equals UniProt,
    and PDB mature105aa matches28-132; this does not establish native cleavage. Polar
    spmA interruption does not measure purified SpmABC assembly or cofactor. Coupled-assay
    NAD(P) cofactors are not assigned to Nfo or Ami.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: boundaries
  kind: record_content
  reference: Current graph and explicit scientific evidence gaps
  locator: Draft descriptions, qualifiers and source versions
  summary: The physiological SpmABC electron acceptor and direct purified cofactor
    identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference have
    differing formula/charge and are not equated. Exact S16 catalysts and cofactor
    specificity for the NADP-dependent aldehyde and succinate-semialdehyde oxidation
    steps remain unassigned. HZN6 purification does not resolve them.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/nicotine-degradation-ii.yaml; pages/records/MetaCyc_PWY-6993.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 99 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nicotine-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Source and protein identity
  outcome: supported
  summary: All 53 references bind exact retained files, with original or derived representation
    labeled. All 3 original source mappings and existing organism scopes remain unchanged.
    Source organism is not treated as an experimental assay taxon.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6993
- assessment_id: chemistry
  area: graph
  topic: Reaction identity and material coefficients
  outcome: supported
  summary: Fifty Rhea material coefficients and five native SpmABC coefficients preserve
    formal reaction chemistry, including two CycN molecules per oxidative turnover.
    The ChEBI N-methylmyosmine alias is independently resolved. Generic acceptor chemistry
    is not an identified physiological partner.
  evidence_ids:
  - chemistry
  - native
  target_ids:
  - MetaCyc:PWY-6993
- assessment_id: causality
  area: evidence
  topic: Causal and experimental scope
  outcome: supported
  summary: Four original nicotine full texts distinguish S16 deletion/complementation,
    recombinant NicA2/Pnao/CycN and downstream enzyme assays. RefSeq132aa equals UniProt,
    and PDB mature105aa matches28-132; this does not establish native cleavage. Polar
    spmA interruption does not measure purified SpmABC assembly or cofactor. Coupled-assay
    NAD(P) cofactors are not assigned to Nfo or Ami.
  evidence_ids:
  - primary
  - native
  target_ids:
  - MetaCyc:PWY-6993
- assessment_id: coverage
  area: completeness
  topic: Remaining mechanistic coverage
  outcome: unknown
  summary: The physiological SpmABC electron acceptor and direct purified cofactor
    identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference have
    differing formula/charge and are not equated. Exact S16 catalysts and cofactor
    specificity for the NADP-dependent aldehyde and succinate-semialdehyde oxidation
    steps remain unassigned. HZN6 purification does not resolve them.
  evidence_ids:
  - boundaries
  - primary
  - native
  target_ids:
  - MetaCyc:PWY-6993
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6993
  evidence_ids:
  - projection
findings:
- finding_id: spmabc-physiological-support
  issue_key: nicotine-bacteria-20261213-spmabc-physiological-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: SpmABC acceptor and cofactor require direct support
  description: The physiological SpmABC electron acceptor and direct purified cofactor
    identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference have
    differing formula/charge and are not equated.
  target_ids:
  - MetaCyc:PWY-6993
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: Retaining an explicitly limited source assertion does not
    resolve its missing mechanistic support.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
- finding_id: s16-oxidation-catalysts
  issue_key: nicotine-bacteria-20261213-s16-oxidation-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Two S16 NADP-linked oxidation steps lack verified catalyst assignments
  description: Exact S16 catalysts and cofactor specificity for the NADP-dependent
    aldehyde and succinate-semialdehyde oxidation steps remain unassigned. HZN6 purification
    does not resolve them.
  target_ids:
  - MetaCyc:PWY-6993
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: Retaining an explicitly limited source assertion does not
    resolve its missing mechanistic support.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
actions:
- action_id: resolve-spmabc-physiological-support
  description: Inspect physiological partner and purified SpmABC cofactor evidence;
    do not equate conflicting molybdenum-cofactor identities by cross-reference alone.
  finding_ids:
  - spmabc-physiological-support
  target_ids:
  - MetaCyc:PWY-6993
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: resolve-s16-oxidation-catalysts
  description: Identify exact S16 proteins with inspected biochemical specificity
    evidence for the retained aldehyde and succinate-semialdehyde steps; keep HZN6
    measurements separate.
  finding_ids:
  - s16-oxidation-catalysts
  target_ids:
  - MetaCyc:PWY-6993
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- Agent self-review, not independent or human approval.
- The physiological SpmABC electron acceptor and direct purified cofactor identity
  remain unresolved. Native CPD0-1882 and its ChEBI cross-reference have differing
  formula/charge and are not equated.
- Exact S16 catalysts and cofactor specificity for the NADP-dependent aldehyde and
  succinate-semialdehyde oxidation steps remain unassigned. HZN6 purification does
  not resolve them.
- HspB two-NADH stoichiometry is the selected formal database equation; original full
  assay Methods were not recovered.
- CycN downstream reoxidation and native S16 periplasmic localization remain unresolved
  or predicted.
- Primary main scientific text and Methods were inspected; separate supplements, coordinates
  and figure pixels were not.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify exact yeast reaction
  identities,104 material coefficients across both graphs and CycN sequence identity;
  correct beta-oxidation continuity and Faa2 compartment, qualify primary constructs,
  and retain Dci1 and nicotine mechanistic gaps.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
