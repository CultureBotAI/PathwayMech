# Scientific self-review of L-Carnitine Degradation I

- Review: 20261214T205735Z-carnitine-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T20:17:05Z
- Finished UTC: 2026-12-14T20:57:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 32-edge carnitine graph has source-bound preparation evidence and complete formal chemistry. Twelve unsupported assay-taxon assignments are removed; CaiC cell-free conditions and CaiA FAD stoichiometry are qualified.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 107d293c779152d0c68c45a911bd7f99ee53f38e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002051 | data/pathways/l-carnitine-degradation-i.yaml | maintained | L-Carnitine Degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002051 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002051 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002051 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002051 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002051 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002051 | ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) =========== |
| just lint | passed | True | PathBank:SMP0002051 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002051 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002051 | No source mappings changed; all parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch121/kgx | passed | True | PathBank:SMP0002051 | All 32 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002051 | No whitespace errors. |

## Scientific And Domain Assessments

### Complete source-scoped chemistry and material dependencies

graph: supported. Targets: PathBank:SMP0002051.

Four complete Rhea activities retain ATP-dependent CaiC initiation and the CoA recycling loop, with four material handoffs. CaiA-bound FAD is distinct from formal ETF carrier redox states. Exact material roles, elemental balance and charge were independently checked. Generic carrier or hydrogen donor classes do not establish native physiological donor identity.

### Reference identity and assay preparation

identity: supported. Targets: PathBank:SMP0002051.

The exact historical PathBank ZIP and native OWL member were recovered and verified. Source chemical-xref errors are not adopted as exact identifiers. Fresh UniProt entries identify reference proteins; their organism fields are no longer recast as assay-taxon evidence.

### Source-defined pathway boundary and experimental limits

completeness: supported. Targets: PathBank:SMP0002051.

The source-defined anaerobic carnitine-reduction route is represented without implying aerobic assimilation, universal K-12 growth, one ATP consumed per recycling turnover or a directly established Fix-to-CaiA electron path.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002051.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact PathBank OWL, fresh UniProt entries, pinned Rhea142 and independent ChEBI authority; selected-source-files.json; draft-report.json; native-and-protein-reading-receipt.json; draft-identifier-check.json | supports | The exact historical PathBank ZIP and native OWL member were recovered and verified. Source chemical-xref errors are not adopted as exact identifiers. Fresh UniProt entries identify reference proteins; their organism fields are no longer recast as assay-taxon evidence. |
| chemistry | PathBank:SMP0002051; formal-chemistry-proof.json; biology-source-checks.json; chemical-authority.json | supports | Four complete Rhea activities retain ATP-dependent CaiC initiation and the CoA recycling loop, with four material handoffs. CaiA-bound FAD is distinct from formal ETF carrier redox states. Exact material roles, elemental balance and charge were independently checked. Generic carrier or hydrogen donor classes do not establish native physiological donor identity. |
| primary | PMID:18266698,12081978,10209289,11551212,15518548,7815937; primary-reading-receipt.json; quote-checks.json; exact bound source artifacts | supports | The CaiC primary PDF establishes pBAD expression, cell-free extract assays, ATP dependence, AMP detection and complementation. BW25113 Fix phenotypes do not directly establish the CaiA electron-transfer route. Historical operon inference and abstract-level CaiA/CaiB/CaiD evidence retain their limits. |
| projection | data/pathways/l-carnitine-degradation-i.yaml; pages/records/PathBank_SMP0002051.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 32 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/carnitine-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Reference K-12 protein identity is distinct from O44K74 historical preparations and recombinant assay strains.
- The CaiC experiment used pBAD expression and cell-free extracts; no purified-enzyme or independent Mg requirement is asserted.
- FixA/FixB deletion phenotypes support a requirement in BW25113 carnitine reduction, but the exact electron-transfer route to CaiA remains hypothetical.
- CaiD, CaiB and CaiA additional primary support remains abstract-level; exact construct sequences and all methods were not recovered.
- The original Fix article body was inspected through a saved web rendering. Original HTML/XML recovery failed; the derived artifact is labeled explicitly.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Remove 23 inferred assay-taxon fields, add CaiC/GHIL/PhnJ preparation qualifications, bind exact fresh protein and primary evidence, and retain all 72 source-scoped causal edges with independently checked chemical roles.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T205735Z-carnitine-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of L-Carnitine Degradation I
started_at: '2026-12-14T20:17:05Z'
finished_at: '2026-12-14T20:57:35Z'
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
summary: The 32-edge carnitine graph has source-bound preparation evidence and complete
  formal chemistry. Twelve unsupported assay-taxon assignments are removed; CaiC cell-free
  conditions and CaiA FAD stoichiometry are qualified.
source:
  git_revision: 107d293c779152d0c68c45a911bd7f99ee53f38e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 49621e6342ab2be09c45166e21287ecf8878b9b51d3d7844be96643e47c9fde4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 6b42b9167bd92cd0a999aa491ae053c571c0a4603902bd643f2339f1d2b4422e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 7b84a91f7d80e63a3fba2e9de3b7a93c6737e20ad6b10d60fa22851317a0a18d
    role: context
  - path: data/pathways/l-carnitine-degradation-i.yaml
    sha256: 916c986abe1dee531a0b3fdb0e5ba55e5143cf130cffaa822dc5de1cd0ff7f95
    role: target
  - path: research/causal_graphs/2026-12-10/carnitine-bacteria-sources.json
    sha256: 74affb9e2af5aee92dcd060786fd519f238bb90d5d01d2f253a5580308c11f5a
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-first-batch-authority-additions.json
    sha256: d4bdd2840d1d888a241bdba79316c09ddeddd60493589bca228bcae3c231c933
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: PathBank:SMP0002051
  path: data/pathways/l-carnitine-degradation-i.yaml
  label: L-Carnitine Degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-carnitine-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002051
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002051
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002051
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002051
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002051
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002051
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) ===========
  target_ids:
  - PathBank:SMP0002051
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002051
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002051
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No source mappings changed; all parsed export rows preserved.
  target_ids:
  - PathBank:SMP0002051
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch121/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch121/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 32 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002051
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002051
evidence:
- evidence_id: native
  kind: database
  reference: Exact PathBank OWL, fresh UniProt entries, pinned Rhea142 and independent
    ChEBI authority
  locator: selected-source-files.json; draft-report.json; native-and-protein-reading-receipt.json;
    draft-identifier-check.json
  summary: The exact historical PathBank ZIP and native OWL member were recovered
    and verified. Source chemical-xref errors are not adopted as exact identifiers.
    Fresh UniProt entries identify reference proteins; their organism fields are no
    longer recast as assay-taxon evidence.
  accessed_at: '2026-12-14T20:57:35Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: PathBank:SMP0002051
  locator: formal-chemistry-proof.json; biology-source-checks.json; chemical-authority.json
  summary: Four complete Rhea activities retain ATP-dependent CaiC initiation and
    the CoA recycling loop, with four material handoffs. CaiA-bound FAD is distinct
    from formal ETF carrier redox states. Exact material roles, elemental balance
    and charge were independently checked. Generic carrier or hydrogen donor classes
    do not establish native physiological donor identity.
  accessed_at: '2026-12-14T20:57:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:18266698,12081978,10209289,11551212,15518548,7815937
  locator: primary-reading-receipt.json; quote-checks.json; exact bound source artifacts
  summary: The CaiC primary PDF establishes pBAD expression, cell-free extract assays,
    ATP dependence, AMP detection and complementation. BW25113 Fix phenotypes do not
    directly establish the CaiA electron-transfer route. Historical operon inference
    and abstract-level CaiA/CaiB/CaiD evidence retain their limits.
  accessed_at: '2026-12-14T20:57:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-carnitine-degradation-i.yaml; pages/records/PathBank_SMP0002051.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T20:57:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 32 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/carnitine-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T20:57:35Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Complete source-scoped chemistry and material dependencies
  outcome: supported
  summary: Four complete Rhea activities retain ATP-dependent CaiC initiation and
    the CoA recycling loop, with four material handoffs. CaiA-bound FAD is distinct
    from formal ETF carrier redox states. Exact material roles, elemental balance
    and charge were independently checked. Generic carrier or hydrogen donor classes
    do not establish native physiological donor identity.
  evidence_ids:
  - chemistry
  target_ids:
  - PathBank:SMP0002051
- assessment_id: identity
  area: identity
  topic: Reference identity and assay preparation
  outcome: supported
  summary: The exact historical PathBank ZIP and native OWL member were recovered
    and verified. Source chemical-xref errors are not adopted as exact identifiers.
    Fresh UniProt entries identify reference proteins; their organism fields are no
    longer recast as assay-taxon evidence.
  evidence_ids:
  - native
  - primary
  target_ids:
  - PathBank:SMP0002051
- assessment_id: coverage
  area: completeness
  topic: Source-defined pathway boundary and experimental limits
  outcome: supported
  summary: The source-defined anaerobic carnitine-reduction route is represented without
    implying aerobic assimilation, universal K-12 growth, one ATP consumed per recycling
    turnover or a directly established Fix-to-CaiA electron path.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - PathBank:SMP0002051
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002051
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Reference K-12 protein identity is distinct from O44K74 historical preparations
  and recombinant assay strains.
- The CaiC experiment used pBAD expression and cell-free extracts; no purified-enzyme
  or independent Mg requirement is asserted.
- FixA/FixB deletion phenotypes support a requirement in BW25113 carnitine reduction,
  but the exact electron-transfer route to CaiA remains hypothetical.
- CaiD, CaiB and CaiA additional primary support remains abstract-level; exact construct
  sequences and all methods were not recovered.
- The original Fix article body was inspected through a saved web rendering. Original
  HTML/XML recovery failed; the derived artifact is labeled explicitly.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Remove 23 inferred assay-taxon
  fields, add CaiC/GHIL/PhnJ preparation qualifications, bind exact fresh protein
  and primary evidence, and retain all 72 source-scoped causal edges with independently
  checked chemical roles.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
