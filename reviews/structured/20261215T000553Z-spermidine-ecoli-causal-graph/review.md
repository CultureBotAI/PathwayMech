# Scientific self-review of Spermidine Biosynthesis and Metabolism

- Review: 20261215T000553Z-spermidine-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T23:17:13Z
- Finished UTC: 2026-12-15T00:05:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 64-edge microbial graph has verified source bindings and qualified causal context. The retained native MTR cytosol-to-periplasm event lacks an experimentally identified transporter, coupling mechanism or direct periplasmic localization evidence. The inspected export abstract concerns plasmid-directed T3 SAM hydrolase and extracellular MTR.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 883c9f39848def85955b6fd1e14c25b887eb9e61.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002097 | data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml | maintained | Spermidine Biosynthesis and Metabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002097 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002097 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002097 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002097 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002097 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002097 | ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) =========== |
| just lint | passed | True | PathBank:SMP0002097 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002097 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002097 | All four exact source mappings and all other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch129/kgx | passed | True | PathBank:SMP0002097 | All 64 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002097 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact source and protein scope

identity: supported. Targets: PathBank:SMP0002097.

All 47 references bind retained source files with explicit original or derived representation. Existing taxa and source mappings remain unchanged; 149 original edge endpoints across the pair are preserved.

### Material roles and molecular state

graph: supported. Targets: PathBank:SMP0002097.

SpeD now counts four precursor-derived alpha/beta pairs with explicit mature state. The added directed Rhea amidase equation has four independent atom/charge-balanced ionic roles; it is separate from ATP-dependent synthesis and native tautomer/protonation states.

### Experimental causal scope

evidence: supported. Targets: PathBank:SMP0002097.

The four original main scientific texts and all 19 main figures plus five scanned pages support the limited enzyme and physiological claims. The separate amidase activity is supported by reviewed annotation and the 1995 E. coli B abstract. Peroxide inhibits the assayed amidase while largely sparing synthetase under the stated conditions.

### Mechanistic coverage

completeness: unknown. Targets: PathBank:SMP0002097.

The retained native MTR cytosol-to-periplasm event lacks an experimentally identified transporter, coupling mechanism or direct periplasmic localization evidence. The inspected export abstract concerns plasmid-directed T3 SAM hydrolase and extracellular MTR.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002097.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### mtr-transport-mechanism: Native MTR transport lacks direct mechanistic support

major / open / confirmed; issue key: spermidine-ecoli-20261213-mtr-transport-mechanism.

The retained native MTR cytosol-to-periplasm event lacks an experimentally identified transporter, coupling mechanism or direct periplasmic localization evidence. The inspected export abstract concerns plasmid-directed T3 SAM hydrolase and extracellular MTR.

## Recommended Actions And Acceptance Checks

### resolve-mtr-transport-mechanism

Acquire and inspect direct MTR export, localization and transporter evidence in the relevant E. coli context. Resolve or explicitly rescope the periplasmic source event while retaining its original assertion and history.

- Bind exact source files and claim-specific locators; separate extracellular accumulation from periplasmic transport.
- Record supported changes through native history and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected MetaCyc or PathBank originals and exact UniProt and taxonomy objects; private-source-bindings.json; source-reading receipts; source manifest | supports | All 47 references bind retained source files with explicit original or derived representation. Existing taxa and source mappings remain unchanged; 149 original edge endpoints across the pair are preserved. |
| chemistry | Inspected native reaction roles, Rhea 142 and ChEBI 255 identities; pyochelin-role-replay.json; current-rhea-chemical-balances.json; chemical-and-identity-reading-receipt.json | supports | SpeD now counts four precursor-derived alpha/beta pairs with explicit mature state. The added directed Rhea amidase equation has four independent atom/charge-balanced ionic roles; it is separate from ATP-dependent synthesis and native tautomer/protonation states. |
| primary | Claim-specific primary full texts and separately identified indexed abstracts; completed-source-reading-receipt.json; retained-primary-reading-receipt.json; cambridge-supplement-reading-receipt.json; jats-bioc-reading-replay.json | supports | The four original main scientific texts and all 19 main figures plus five scanned pages support the limited enzyme and physiological claims. The separate amidase activity is supported by reviewed annotation and the 1995 E. coli B abstract. Peroxide inhibits the assayed amidase while largely sparing synthetase under the stated conditions. |
| boundaries | Qualified native graph and remaining limits; Native descriptions, edge qualifiers and source versions | supports | The retained native MTR cytosol-to-periplasm event lacks an experimentally identified transporter, coupling mechanism or direct periplasmic localization evidence. The inspected export abstract concerns plasmid-directed T3 SAM hydrolase and extracellular MTR. |
| projection | data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml; pages/records/PathBank_SMP0002097.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 64 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/spermidine-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The retained native MTR cytosol-to-periplasm event lacks an experimentally identified transporter, coupling mechanism or direct periplasmic localization evidence. The inspected export abstract concerns plasmid-directed T3 SAM hydrolase and extracellular MTR.
- Native PathBank protonation, stereochemistry and tautomer inconsistencies remain explicit; no complete normalized route balance or exact chemical identity across the added Gss ionic branch is claimed.
- Source K-12 accessions, BW25113 complex metadata, E. coli B purification and recombinant constructs remain distinct.
- Gss peroxide inhibition is based on the reported amidase surrogate assay, with fragment-specific structural evidence; the single-gss deletion did not show a universal survival defect.
- Many older enzyme papers remain abstract-scoped; the four retained main scientific texts and their 24 figure/scanned-page images were inspected, but linked supplements were not.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify 54 pyochelin material roles and 11 handoffs, qualify engineered proteins and carrier states, resolve the SpeD processed-pair count, add the independent Gss amidase branch with assay-scoped peroxide inhibition, and retain the unresolved MTR transport mechanism.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T000553Z-spermidine-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Spermidine Biosynthesis and Metabolism
started_at: '2026-12-14T23:17:13Z'
finished_at: '2026-12-15T00:05:53Z'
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
summary: The 64-edge microbial graph has verified source bindings and qualified causal
  context. The retained native MTR cytosol-to-periplasm event lacks an experimentally
  identified transporter, coupling mechanism or direct periplasmic localization evidence.
  The inspected export abstract concerns plasmid-directed T3 SAM hydrolase and extracellular
  MTR.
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
  - path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    sha256: 9c42cdd50ae9644291c98cb91b9700abddb4a260be2db2225f2de2afdbbd23ea
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-ninth-batch-authority-additions.json
    sha256: d0231376c79498763a97a66b89fbc6d9524565a8b96b05c68f9a303ac49b95fb
    role: context
  - path: research/causal_graphs/2026-12-10/spermidine-ecoli-sources.json
    sha256: a49bcc73767ede00ff5fd6b5cd83a6cb9584222cbeb5eb58b6d893273db27e30
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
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
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002097
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) ===========
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All four exact source mappings and all other parsed export rows preserved.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch129/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch129/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 64 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-11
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
  kind: database
  reference: Selected MetaCyc or PathBank originals and exact UniProt and taxonomy
    objects
  locator: private-source-bindings.json; source-reading receipts; source manifest
  summary: All 47 references bind retained source files with explicit original or
    derived representation. Existing taxa and source mappings remain unchanged; 149
    original edge endpoints across the pair are preserved.
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Inspected native reaction roles, Rhea 142 and ChEBI 255 identities
  locator: pyochelin-role-replay.json; current-rhea-chemical-balances.json; chemical-and-identity-reading-receipt.json
  summary: SpeD now counts four precursor-derived alpha/beta pairs with explicit mature
    state. The added directed Rhea amidase equation has four independent atom/charge-balanced
    ionic roles; it is separate from ATP-dependent synthesis and native tautomer/protonation
    states.
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Claim-specific primary full texts and separately identified indexed abstracts
  locator: completed-source-reading-receipt.json; retained-primary-reading-receipt.json;
    cambridge-supplement-reading-receipt.json; jats-bioc-reading-replay.json
  summary: The four original main scientific texts and all 19 main figures plus five
    scanned pages support the limited enzyme and physiological claims. The separate
    amidase activity is supported by reviewed annotation and the 1995 E. coli B abstract.
    Peroxide inhibits the assayed amidase while largely sparing synthetase under the
    stated conditions.
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
- evidence_id: boundaries
  kind: record_content
  reference: Qualified native graph and remaining limits
  locator: Native descriptions, edge qualifiers and source versions
  summary: The retained native MTR cytosol-to-periplasm event lacks an experimentally
    identified transporter, coupling mechanism or direct periplasmic localization
    evidence. The inspected export abstract concerns plasmid-directed T3 SAM hydrolase
    and extracellular MTR.
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml;
    pages/records/PathBank_SMP0002097.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 64 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/spermidine-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact source and protein scope
  outcome: supported
  summary: All 47 references bind retained source files with explicit original or
    derived representation. Existing taxa and source mappings remain unchanged; 149
    original edge endpoints across the pair are preserved.
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0002097
- assessment_id: chemistry
  area: graph
  topic: Material roles and molecular state
  outcome: supported
  summary: SpeD now counts four precursor-derived alpha/beta pairs with explicit mature
    state. The added directed Rhea amidase equation has four independent atom/charge-balanced
    ionic roles; it is separate from ATP-dependent synthesis and native tautomer/protonation
    states.
  evidence_ids:
  - native
  - chemistry
  target_ids:
  - PathBank:SMP0002097
- assessment_id: causality
  area: evidence
  topic: Experimental causal scope
  outcome: supported
  summary: The four original main scientific texts and all 19 main figures plus five
    scanned pages support the limited enzyme and physiological claims. The separate
    amidase activity is supported by reviewed annotation and the 1995 E. coli B abstract.
    Peroxide inhibits the assayed amidase while largely sparing synthetase under the
    stated conditions.
  evidence_ids:
  - primary
  - native
  target_ids:
  - PathBank:SMP0002097
- assessment_id: coverage
  area: completeness
  topic: Mechanistic coverage
  outcome: unknown
  summary: The retained native MTR cytosol-to-periplasm event lacks an experimentally
    identified transporter, coupling mechanism or direct periplasmic localization
    evidence. The inspected export abstract concerns plasmid-directed T3 SAM hydrolase
    and extracellular MTR.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0002097
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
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
  title: Native MTR transport lacks direct mechanistic support
  description: The retained native MTR cytosol-to-periplasm event lacks an experimentally
    identified transporter, coupling mechanism or direct periplasmic localization
    evidence. The inspected export abstract concerns plasmid-directed T3 SAM hydrolase
    and extracellular MTR.
  target_ids:
  - PathBank:SMP0002097
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: Preserving a qualified database event does not supply its
    missing transport mechanism or experimentally resolve its compartment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    role: maintained pathway record
actions:
- action_id: resolve-mtr-transport-mechanism
  description: Acquire and inspect direct MTR export, localization and transporter
    evidence in the relevant E. coli context. Resolve or explicitly rescope the periplasmic
    source event while retaining its original assertion and history.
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
- Agent self-review, not independent or human approval.
- The retained native MTR cytosol-to-periplasm event lacks an experimentally identified
  transporter, coupling mechanism or direct periplasmic localization evidence. The
  inspected export abstract concerns plasmid-directed T3 SAM hydrolase and extracellular
  MTR.
- Native PathBank protonation, stereochemistry and tautomer inconsistencies remain
  explicit; no complete normalized route balance or exact chemical identity across
  the added Gss ionic branch is claimed.
- Source K-12 accessions, BW25113 complex metadata, E. coli B purification and recombinant
  constructs remain distinct.
- Gss peroxide inhibition is based on the reported amidase surrogate assay, with fragment-specific
  structural evidence; the single-gss deletion did not show a universal survival defect.
- Many older enzyme papers remain abstract-scoped; the four retained main scientific
  texts and their 24 figure/scanned-page images were inspected, but linked supplements
  were not.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify 54 pyochelin material
  roles and 11 handoffs, qualify engineered proteins and carrier states, resolve the
  SpeD processed-pair count, add the independent Gss amidase branch with assay-scoped
  peroxide inhibition, and retain the unresolved MTR transport mechanism.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
