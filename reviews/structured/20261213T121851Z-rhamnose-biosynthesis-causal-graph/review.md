# Scientific self-review of dtdp-l-rhamnose-biosynthesis

- Review: 20261213T121851Z-rhamnose-biosynthesis-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T11:36:13Z
- Finished UTC: 2026-12-13T12:18:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Remove 10 source-organism-as-assay-taxon assignments from reviewed protein evidence. Retain and independently verify 15 material coefficients, four balances, two native assembly counts and three direct intermediate handoffs. Scope RmlC primary assertions to the inspected abstract, separating E. coli extract evidence from purified M. tuberculosis enzyme experiments.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 2d47157216a259c0b0ad91c64d5f92fac75f64fb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0019305 | data/pathways/dtdp-l-rhamnose-biosynthesis.yaml | maintained | dTDP-rhamnose biosynthetic process |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | GO:0019305 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | GO:0019305 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | GO:0019305 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | GO:0019305 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | GO:0019305 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | GO:0019305 | ========== 8291 passed, 3 skipped, 12 warnings in 2524.92s (0:42:04) =========== |
| just lint | passed | True | GO:0019305 | All checks passed. |
| just render-pages | passed | True | GO:0019305 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | GO:0019305 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch90/kgx | passed | True | GO:0019305 | All 31 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | GO:0019305 | No whitespace errors. |

## Scientific And Domain Assessments

### identity

identity: supported. Targets: GO:0019305.

Selected E. coli K-12 protein identities and MG1655 native assemblies remain distinct from expression hosts, domain fragments and other bacterial homologs. UniProt source organism is no longer represented as assay_taxon.

### material

graph: supported. Targets: GO:0019305.

Fifteen material coefficients, four directed elemental/charge balances, two native assembly counts and three exact intermediate handoffs were verified. The final NADPH reduction uses the right-to-left member of the issued Rhea family.

### causality

evidence: supported. Targets: GO:0019305.

The RmlA abstract supports the homotetramer and both catalytic directions. RmlC evidence separates E. coli mutant extracts from purified M. tuberculosis enzyme. Exact K-12 strain/table assertions from unavailable original full text are retained only in historical provenance; homolog-supported RmlB/RmlD annotations remain explicit.

### coverage

completeness: supported. Targets: GO:0019305.

All 31 edges have local endpoints and traceable source-specific evidence. Current reference hashes match selected objects. Source coverage is not equated with direct experimental evidence.

### limits

evidence: unknown. Targets: GO:0019305.

The 1999 full paper and 1994 original PDF were not recovered in the bounded attempt; historical exact strain/table claims remain in provenance, not reasserted as new full-text verification. RmlB, RmlC and RmlD assignments retain explicit homolog/paralog annotation limits; no new K-12 purified-enzyme or physiological flux claim.

### Native and generated agreement

representation: supported. Targets: GO:0019305.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected exact pathway evidence and retained provenance; formal-chemistry-check.json; native-scientific-reading-receipt.json | supports | Fifteen material coefficients, four directed elemental/charge balances, two native assembly counts and three exact intermediate handoffs were verified. The final NADPH reduction uses the right-to-left member of the issued Rhea family. |
| identity | Selected exact pathway evidence and retained provenance; protein-reading-receipt.json; draft-reading-receipt.json | supports | Selected E. coli K-12 protein identities and MG1655 native assemblies remain distinct from expression hosts, domain fragments and other bacterial homologs. UniProt source organism is no longer represented as assay_taxon. |
| primary | Selected exact pathway evidence and retained provenance; primary-abstract-reading-receipt.json | supports | The RmlA abstract supports the homotetramer and both catalytic directions. RmlC evidence separates E. coli mutant extracts from purified M. tuberculosis enzyme. Exact K-12 strain/table assertions from unavailable original full text are retained only in historical provenance; homolog-supported RmlB/RmlD annotations remain explicit. |
| boundaries | Selected exact pathway evidence and retained provenance; historical-source-gaps.json; source-specific acquisition/rejection receipts | supports | The 1999 full paper and 1994 original PDF were not recovered in the bounded attempt; historical exact strain/table claims remain in provenance, not reasserted as new full-text verification. RmlB, RmlC and RmlD assignments retain explicit homolog/paralog annotation limits; no new K-12 purified-enzyme or physiological flux claim. |
| projection | data/pathways/dtdp-l-rhamnose-biosynthesis.yaml; pages/records/GO_0019305.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 31 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/rhamnose-biosynthesis-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1999 full paper and 1994 original PDF were not recovered in the bounded attempt; historical exact strain/table claims remain in provenance, not reasserted as new full-text verification.
- RmlB, RmlC and RmlD assignments retain explicit homolog/paralog annotation limits; no new K-12 purified-enzyme or physiological flux claim.
- Agent self-review only; final maintained gates, full suite and projection reading remain prerequisites.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All75 current edges retain local endpoints and traceable evidence;34 material coefficients,nine balances,five assembly counts andseven handoffs were independently verified. The new GmhB product-inhibition edge remains a purified-enzyme effect. Source-specific primary reading boundaries and historical full-text recovery limits are explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T121851Z-rhamnose-biosynthesis-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of dtdp-l-rhamnose-biosynthesis
started_at: '2026-12-13T11:36:13Z'
finished_at: '2026-12-13T12:18:51Z'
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
summary: Remove 10 source-organism-as-assay-taxon assignments from reviewed protein
  evidence. Retain and independently verify 15 material coefficients, four balances,
  two native assembly counts and three direct intermediate handoffs. Scope RmlC primary
  assertions to the inspected abstract, separating E. coli extract evidence from purified
  M. tuberculosis enzyme experiments.
source:
  git_revision: 2d47157216a259c0b0ad91c64d5f92fac75f64fb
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
  - path: data/pathways/dtdp-l-rhamnose-biosynthesis.yaml
    sha256: 579c423b9eae6f296484c3e41a699366d2cd388cdcfa72ef83b49d208cef0b35
    role: target
  - path: research/causal_graphs/2026-12-10/ninetieth-batch-authority-additions.json
    sha256: e44a3fc7cad85b28019d1314b9156aae4be7875b636969f2a1206744318f52ba
    role: context
  - path: research/causal_graphs/2026-12-10/rhamnose-biosynthesis-sources.json
    sha256: 0ebebe38831081975d26d3390cceba8429519cc1f418ce27c61d69a22beb9c4e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: GO:0019305
  path: data/pathways/dtdp-l-rhamnose-biosynthesis.yaml
  label: dTDP-rhamnose biosynthetic process
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dtdp-l-rhamnose-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0019305
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019305
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019305
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019305
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019305
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019305
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2524.92s (0:42:04) ===========
  target_ids:
  - GO:0019305
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - GO:0019305
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - GO:0019305
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - GO:0019305
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch90/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch90/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 31 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - GO:0019305
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0019305
evidence:
- evidence_id: native
  kind: database
  reference: Selected exact pathway evidence and retained provenance
  locator: formal-chemistry-check.json; native-scientific-reading-receipt.json
  summary: Fifteen material coefficients, four directed elemental/charge balances,
    two native assembly counts and three exact intermediate handoffs were verified.
    The final NADPH reduction uses the right-to-left member of the issued Rhea family.
  accessed_at: '2026-12-13T12:18:51Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Selected exact pathway evidence and retained provenance
  locator: protein-reading-receipt.json; draft-reading-receipt.json
  summary: Selected E. coli K-12 protein identities and MG1655 native assemblies remain
    distinct from expression hosts, domain fragments and other bacterial homologs.
    UniProt source organism is no longer represented as assay_taxon.
  accessed_at: '2026-12-13T12:18:51Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Selected exact pathway evidence and retained provenance
  locator: primary-abstract-reading-receipt.json
  summary: The RmlA abstract supports the homotetramer and both catalytic directions.
    RmlC evidence separates E. coli mutant extracts from purified M. tuberculosis
    enzyme. Exact K-12 strain/table assertions from unavailable original full text
    are retained only in historical provenance; homolog-supported RmlB/RmlD annotations
    remain explicit.
  accessed_at: '2026-12-13T12:18:51Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Selected exact pathway evidence and retained provenance
  locator: historical-source-gaps.json; source-specific acquisition/rejection receipts
  summary: The 1999 full paper and 1994 original PDF were not recovered in the bounded
    attempt; historical exact strain/table claims remain in provenance, not reasserted
    as new full-text verification. RmlB, RmlC and RmlD assignments retain explicit
    homolog/paralog annotation limits; no new K-12 purified-enzyme or physiological
    flux claim.
  search_scope: Named pathway claims and primary leads; local historical-object recovery
    included hidden and ignored files. Bounded recovery failure is not global absence.
  accessed_at: '2026-12-13T12:18:51Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/dtdp-l-rhamnose-biosynthesis.yaml; pages/records/GO_0019305.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T12:18:51Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 31 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/rhamnose-biosynthesis-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T12:18:51Z'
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
  summary: Selected E. coli K-12 protein identities and MG1655 native assemblies remain
    distinct from expression hosts, domain fragments and other bacterial homologs.
    UniProt source organism is no longer represented as assay_taxon.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019305
- assessment_id: material
  area: graph
  topic: material
  outcome: supported
  summary: Fifteen material coefficients, four directed elemental/charge balances,
    two native assembly counts and three exact intermediate handoffs were verified.
    The final NADPH reduction uses the right-to-left member of the issued Rhea family.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019305
- assessment_id: causality
  area: evidence
  topic: causality
  outcome: supported
  summary: The RmlA abstract supports the homotetramer and both catalytic directions.
    RmlC evidence separates E. coli mutant extracts from purified M. tuberculosis
    enzyme. Exact K-12 strain/table assertions from unavailable original full text
    are retained only in historical provenance; homolog-supported RmlB/RmlD annotations
    remain explicit.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019305
- assessment_id: coverage
  area: completeness
  topic: coverage
  outcome: supported
  summary: All 31 edges have local endpoints and traceable source-specific evidence.
    Current reference hashes match selected objects. Source coverage is not equated
    with direct experimental evidence.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Selected E. coli K-12 protein identities and MG1655 native assemblies remain
      distinct from expression hosts, domain fragments and other bacterial homologs.
      UniProt source organism is no longer represented as assay_taxon.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The 1999 full paper and 1994 original PDF were not recovered in the bounded
      attempt; historical exact strain/table claims remain in provenance, not reasserted
      as new full-text verification. RmlB, RmlC and RmlD assignments retain explicit
      homolog/paralog annotation limits; no new K-12 purified-enzyme or physiological
      flux claim.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 31 edges have local endpoints and traceable source-specific evidence.
      Current reference hashes match selected objects. Source coverage is not equated
      with direct experimental evidence.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: The RmlA abstract supports the homotetramer and both catalytic directions.
      RmlC evidence separates E. coli mutant extracts from purified M. tuberculosis
      enzyme. Exact K-12 strain/table assertions from unavailable original full text
      are retained only in historical provenance; homolog-supported RmlB/RmlD annotations
      remain explicit.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - GO:0019305
- assessment_id: limits
  area: evidence
  topic: limits
  outcome: unknown
  summary: The 1999 full paper and 1994 original PDF were not recovered in the bounded
    attempt; historical exact strain/table claims remain in provenance, not reasserted
    as new full-text verification. RmlB, RmlC and RmlD assignments retain explicit
    homolog/paralog annotation limits; no new K-12 purified-enzyme or physiological
    flux claim.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019305
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - GO:0019305
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 1999 full paper and 1994 original PDF were not recovered in the bounded attempt;
  historical exact strain/table claims remain in provenance, not reasserted as new
  full-text verification.
- RmlB, RmlC and RmlD assignments retain explicit homolog/paralog annotation limits;
  no new K-12 purified-enzyme or physiological flux claim.
- Agent self-review only; final maintained gates, full suite and projection reading
  remain prerequisites.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All75 current edges retain
  local endpoints and traceable evidence;34 material coefficients,nine balances,five
  assembly counts andseven handoffs were independently verified. The new GmhB product-inhibition
  edge remains a purified-enzyme effect. Source-specific primary reading boundaries
  and historical full-text recovery limits are explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
