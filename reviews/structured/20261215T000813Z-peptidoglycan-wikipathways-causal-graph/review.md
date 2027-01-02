# Scientific self-review of Peptidoglycan cytoplasmic synthesis and recycling pathways

- Review: 20261215T000813Z-peptidoglycan-wikipathways-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T23:17:16Z
- Finished UTC: 2026-12-15T00:08:13Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 212-edge microbial graph has exact source bindings and scoped causal support. The aggregate lipid-II-to-peptidoglycan and wall-breakdown events remain unresolved elementary mechanisms. Anomer-specific versus broader sugar pools lack an evidenced connecting step; the generic MurP phosphotransfer carrier lacks a resolved physiological chain.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 883c9f39848def85955b6fd1e14c25b887eb9e61.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP5060 | data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml | maintained | Peptidoglycan cytoplasmic synthesis and recycling pathways |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | WikiPathways:WP5060 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP5060 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | WikiPathways:WP5060 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | WikiPathways:WP5060 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | WikiPathways:WP5060 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | WikiPathways:WP5060 | ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) =========== |
| just lint | passed | True | WikiPathways:WP5060 | All checks passed. |
| just render-pages | passed | True | WikiPathways:WP5060 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | WikiPathways:WP5060 | All21 exact source mappings and all other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch130/kgx | passed | True | WikiPathways:WP5060 | All 212 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | WikiPathways:WP5060 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact source and molecular identities

identity: supported. Targets: WikiPathways:WP5060.

All 130 reference hashes bind retained exact source files. All issued reaction IDs, taxa, source mappings and original GPML assertions remain; corrected chemical interpretations are explicitly distinguished.

### Material roles and direction

graph: supported. Targets: WikiPathways:WP5060.

Twenty-two small-molecule equations balance elements and charge with exact Rhea roles, including two D-alanine equivalents for DdlB. The MurP histidyl-carrier equation is explicitly generic. AmpG connects distinct periplasmic and cytoplasmic source nodes.

### Experimental scope and assembly

evidence: supported. Targets: WikiPathways:WP5060.

AmpG specificity, MurJ transport, Mpl substrate scope, GlmU oligomeric active-site structure and NagA alternative-metal forms have claim-specific primary evidence and construct boundaries. Exact supplementary inspection limits are retained. Other gene-product roles and locations are source-annotation scoped.

### Mechanistic coverage

completeness: unknown. Targets: WikiPathways:WP5060.

The aggregate lipid-II-to-peptidoglycan and wall-breakdown events remain unresolved elementary mechanisms. Anomer-specific versus broader sugar pools lack an evidenced connecting step; the generic MurP phosphotransfer carrier lacks a resolved physiological chain.

### Native and generated agreement

representation: supported. Targets: WikiPathways:WP5060.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### periplasmic-assembly-remodeling: Periplasmic assembly and remodeling remain aggregated

major / open / confirmed; issue key: peptidoglycan-wikipathways-20261213-periplasmic-assembly-remodeling.

The preserved d89b1 event combines flipping, glycan polymerization and peptide cross-linking, while the wall-breakdown interface lacks a resolved enzyme and bond-level sequence. Clarified protein roles do not supply the missing elementary mechanism.

### sugar-and-pts-handoffs: Sugar-state and phosphotransfer connections remain unresolved

major / open / confirmed; issue key: peptidoglycan-wikipathways-20261213-sugar-and-pts-handoffs.

NagB alpha/beta-specific chemical states and MurP beta-muramate phosphate differ from neighboring broader sugar classes. No direct mutarotation handoff is asserted, and the MurP phosphohistidyl carrier is generic rather than an identified physiological PTS chain.

## Recommended Actions And Acceptance Checks

### resolve-periplasmic-assembly-remodeling

Inspect direct E. coli primary evidence and exact molecular identities for this gap; add supported step-level mechanisms or explicitly rescope the represented boundary while preserving issued source events and history.

- Bind exact source files with edge-specific support, construct and compartment scope.
- Validate chemical roles and identities, regenerate projections, and save a successor scientific assessment through native history.

### resolve-sugar-and-pts-handoffs

Inspect direct E. coli primary evidence and exact molecular identities for this gap; add supported step-level mechanisms or explicitly rescope the represented boundary while preserving issued source events and history.

- Bind exact source files with edge-specific support, construct and compartment scope.
- Validate chemical roles and identities, regenerate projections, and save a successor scientific assessment through native history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact original WikiPathways GPML and current UniProt sources; private-source-bindings.json; gpml-scientific-reading-receipt.json; annotation-reading receipts | supports | All 130 reference hashes bind retained exact source files. All issued reaction IDs, taxa, source mappings and original GPML assertions remain; corrected chemical interpretations are explicitly distinguished. |
| chemistry | Inspected Rhea142 and ChEBI255 source roles and chemical states; peptidoglycan-equation-checks.json; chemical-reading-receipt.json; rhea-role-reading-receipt.json | supports | Twenty-two small-molecule equations balance elements and charge with exact Rhea roles, including two D-alanine equivalents for DdlB. The MurP histidyl-carrier equation is explicitly generic. AmpG connects distinct periplasmic and cytoplasmic source nodes. |
| primary | Claim-specific original primary texts and selected supplementary evidence; primary-*-reading-receipt.json; native reference source_version and edge locators | supports | AmpG specificity, MurJ transport, Mpl substrate scope, GlmU oligomeric active-site structure and NagA alternative-metal forms have claim-specific primary evidence and construct boundaries. Exact supplementary inspection limits are retained. Other gene-product roles and locations are source-annotation scoped. |
| boundaries | Qualified source pathway and remaining completeness limits; Native description and edge-specific qualifications | supports | The aggregate lipid-II-to-peptidoglycan and wall-breakdown events remain unresolved elementary mechanisms. Anomer-specific versus broader sugar pools lack an evidenced connecting step; the generic MurP phosphotransfer carrier lacks a resolved physiological chain. |
| projection | data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml; pages/records/WikiPathways_WP5060.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 212 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/peptidoglycan-wikipathways-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The aggregate polymerization/flipping/cross-linking and cell-wall-breakdown interfaces are not fully resolved elementary reaction networks.
- Anomer-specific and broader sugar classes are not connected through unsupported mutarotation steps.
- RHEA-COMP histidyl states are generic carrier classes, not fully identified physiological MurP phosphotransfer partners.
- Several enzyme/location assignments remain reviewed or automatic source annotations rather than independently inspected primary experiments.
- The 22 balanced equations use exact selected ionic species; the MurP equation contains generic histidyl carrier states and has no whole-protein balance claim.
- Several source-native muropeptides lack exact protonation and formula assignments; explicit hydrolytic water roles do not imply complete atom balance.
- NagA, Mpl and MurJ experimental constructs remain distinct from source organisms; the 2023 AmpG supplement inspection covers stated text, cells and selected figures only.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Restore missing material roles and exact chemical states in E. coli peptidoglycan synthesis/recycling and yeast TCA, distinguish AmpG compartments and assembled TCA catalysts, retain experimental preparation scope, and preserve unresolved periplasmic and phosphotransfer mechanisms.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T000813Z-peptidoglycan-wikipathways-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Peptidoglycan cytoplasmic synthesis and recycling
  pathways
started_at: '2026-12-14T23:17:16Z'
finished_at: '2026-12-15T00:08:13Z'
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
summary: The 212-edge microbial graph has exact source bindings and scoped causal
  support. The aggregate lipid-II-to-peptidoglycan and wall-breakdown events remain
  unresolved elementary mechanisms. Anomer-specific versus broader sugar pools lack
  an evidenced connecting step; the generic MurP phosphotransfer carrier lacks a resolved
  physiological chain.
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
  - path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    sha256: fad6ee908b72cce3f5d694ec2597f2ba7cc2eb6e44a49c03abdcc4fc0c2e2ccb
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-thirtieth-batch-authority-additions.json
    sha256: 656bd5f817d3be0926cdc2777368b6049c588b96d5c08e1882ba46b9a4081079
    role: context
  - path: research/causal_graphs/2026-12-10/peptidoglycan-wikipathways-sources.json
    sha256: b72712983617b0cacdcc86e13afbe4880ad64b8bb62e2b5eb62c0c9d2d451040
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: WikiPathways:WP5060
  path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
  label: Peptidoglycan cytoplasmic synthesis and recycling pathways
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP5060
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) ===========
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All21 exact source mappings and all other parsed export rows preserved.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch130/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch130/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 212 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP5060
evidence:
- evidence_id: native
  kind: database
  reference: Exact original WikiPathways GPML and current UniProt sources
  locator: private-source-bindings.json; gpml-scientific-reading-receipt.json; annotation-reading
    receipts
  summary: All 130 reference hashes bind retained exact source files. All issued reaction
    IDs, taxa, source mappings and original GPML assertions remain; corrected chemical
    interpretations are explicitly distinguished.
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Inspected Rhea142 and ChEBI255 source roles and chemical states
  locator: peptidoglycan-equation-checks.json; chemical-reading-receipt.json; rhea-role-reading-receipt.json
  summary: Twenty-two small-molecule equations balance elements and charge with exact
    Rhea roles, including two D-alanine equivalents for DdlB. The MurP histidyl-carrier
    equation is explicitly generic. AmpG connects distinct periplasmic and cytoplasmic
    source nodes.
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Claim-specific original primary texts and selected supplementary evidence
  locator: primary-*-reading-receipt.json; native reference source_version and edge
    locators
  summary: AmpG specificity, MurJ transport, Mpl substrate scope, GlmU oligomeric
    active-site structure and NagA alternative-metal forms have claim-specific primary
    evidence and construct boundaries. Exact supplementary inspection limits are retained.
    Other gene-product roles and locations are source-annotation scoped.
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
- evidence_id: boundaries
  kind: record_content
  reference: Qualified source pathway and remaining completeness limits
  locator: Native description and edge-specific qualifications
  summary: The aggregate lipid-II-to-peptidoglycan and wall-breakdown events remain
    unresolved elementary mechanisms. Anomer-specific versus broader sugar pools lack
    an evidenced connecting step; the generic MurP phosphotransfer carrier lacks a
    resolved physiological chain.
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml;
    pages/records/WikiPathways_WP5060.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 212 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/peptidoglycan-wikipathways-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact source and molecular identities
  outcome: supported
  summary: All 130 reference hashes bind retained exact source files. All issued reaction
    IDs, taxa, source mappings and original GPML assertions remain; corrected chemical
    interpretations are explicitly distinguished.
  evidence_ids:
  - native
  target_ids:
  - WikiPathways:WP5060
- assessment_id: chemistry
  area: graph
  topic: Material roles and direction
  outcome: supported
  summary: Twenty-two small-molecule equations balance elements and charge with exact
    Rhea roles, including two D-alanine equivalents for DdlB. The MurP histidyl-carrier
    equation is explicitly generic. AmpG connects distinct periplasmic and cytoplasmic
    source nodes.
  evidence_ids:
  - native
  - chemistry
  target_ids:
  - WikiPathways:WP5060
- assessment_id: causality
  area: evidence
  topic: Experimental scope and assembly
  outcome: supported
  summary: AmpG specificity, MurJ transport, Mpl substrate scope, GlmU oligomeric
    active-site structure and NagA alternative-metal forms have claim-specific primary
    evidence and construct boundaries. Exact supplementary inspection limits are retained.
    Other gene-product roles and locations are source-annotation scoped.
  evidence_ids:
  - primary
  - native
  target_ids:
  - WikiPathways:WP5060
- assessment_id: coverage
  area: completeness
  topic: Mechanistic coverage
  outcome: unknown
  summary: The aggregate lipid-II-to-peptidoglycan and wall-breakdown events remain
    unresolved elementary mechanisms. Anomer-specific versus broader sugar pools lack
    an evidenced connecting step; the generic MurP phosphotransfer carrier lacks a
    resolved physiological chain.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - WikiPathways:WP5060
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - projection
findings:
- finding_id: periplasmic-assembly-remodeling
  issue_key: peptidoglycan-wikipathways-20261213-periplasmic-assembly-remodeling
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Periplasmic assembly and remodeling remain aggregated
  description: The preserved d89b1 event combines flipping, glycan polymerization
    and peptide cross-linking, while the wall-breakdown interface lacks a resolved
    enzyme and bond-level sequence. Clarified protein roles do not supply the missing
    elementary mechanism.
  target_ids:
  - WikiPathways:WP5060
  field_paths:
  - mechanistic_edges
  - reactions
  - participants
  evidence_ids:
  - native
  - chemistry
  - primary
  - boundaries
  normalization_reason: Qualifying a source boundary does not resolve the remaining
    mechanistic connections.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
- finding_id: sugar-and-pts-handoffs
  issue_key: peptidoglycan-wikipathways-20261213-sugar-and-pts-handoffs
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Sugar-state and phosphotransfer connections remain unresolved
  description: NagB alpha/beta-specific chemical states and MurP beta-muramate phosphate
    differ from neighboring broader sugar classes. No direct mutarotation handoff
    is asserted, and the MurP phosphohistidyl carrier is generic rather than an identified
    physiological PTS chain.
  target_ids:
  - WikiPathways:WP5060
  field_paths:
  - mechanistic_edges
  - reactions
  - participants
  evidence_ids:
  - native
  - chemistry
  - primary
  - boundaries
  normalization_reason: Qualifying a source boundary does not resolve the remaining
    mechanistic connections.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
actions:
- action_id: resolve-periplasmic-assembly-remodeling
  description: Inspect direct E. coli primary evidence and exact molecular identities
    for this gap; add supported step-level mechanisms or explicitly rescope the represented
    boundary while preserving issued source events and history.
  finding_ids:
  - periplasmic-assembly-remodeling
  target_ids:
  - WikiPathways:WP5060
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  acceptance_checks:
  - Bind exact source files with edge-specific support, construct and compartment
    scope.
  - Validate chemical roles and identities, regenerate projections, and save a successor
    scientific assessment through native history.
- action_id: resolve-sugar-and-pts-handoffs
  description: Inspect direct E. coli primary evidence and exact molecular identities
    for this gap; add supported step-level mechanisms or explicitly rescope the represented
    boundary while preserving issued source events and history.
  finding_ids:
  - sugar-and-pts-handoffs
  target_ids:
  - WikiPathways:WP5060
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  acceptance_checks:
  - Bind exact source files with edge-specific support, construct and compartment
    scope.
  - Validate chemical roles and identities, regenerate projections, and save a successor
    scientific assessment through native history.
limitations:
- Agent self-review, not independent or human approval.
- The aggregate polymerization/flipping/cross-linking and cell-wall-breakdown interfaces
  are not fully resolved elementary reaction networks.
- Anomer-specific and broader sugar classes are not connected through unsupported
  mutarotation steps.
- RHEA-COMP histidyl states are generic carrier classes, not fully identified physiological
  MurP phosphotransfer partners.
- Several enzyme/location assignments remain reviewed or automatic source annotations
  rather than independently inspected primary experiments.
- The 22 balanced equations use exact selected ionic species; the MurP equation contains
  generic histidyl carrier states and has no whole-protein balance claim.
- Several source-native muropeptides lack exact protonation and formula assignments;
  explicit hydrolytic water roles do not imply complete atom balance.
- NagA, Mpl and MurJ experimental constructs remain distinct from source organisms;
  the 2023 AmpG supplement inspection covers stated text, cells and selected figures
  only.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Restore missing material roles
  and exact chemical states in E. coli peptidoglycan synthesis/recycling and yeast
  TCA, distinguish AmpG compartments and assembled TCA catalysts, retain experimental
  preparation scope, and preserve unresolved periplasmic and phosphotransfer mechanisms.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
