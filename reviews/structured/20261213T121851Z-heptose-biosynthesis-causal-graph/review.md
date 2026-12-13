# Scientific self-review of adp-l-glycero-beta-d-manno-heptose-biosynthesis

- Review: 20261213T121851Z-heptose-biosynthesis-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T11:36:16Z
- Finished UTC: 2026-12-13T12:18:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Correct the swapped MetaCyc phosphatase and adenylyltransferase reference titles. Remove 15 source-organism-as-assay-taxon assignments and an NADP-specific citation misplaced on the alternative NAD edge. Add the directly supported GmhB product-inhibition edge with assay limits and qualify its recombinant catalytic preparation. Retain and independently verify 19 material coefficients, five balances, three native assembly counts and four direct intermediate handoffs.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 2d47157216a259c0b0ad91c64d5f92fac75f64fb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1241 | data/pathways/adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml | maintained | ADP-L-glycero-beta-D-manno-heptose biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-1241 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1241 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1241 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1241 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1241 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1241 | ========== 8291 passed, 3 skipped, 12 warnings in 2524.92s (0:42:04) =========== |
| just lint | passed | True | MetaCyc:PWY0-1241 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-1241 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-1241 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch90/kgx | passed | True | MetaCyc:PWY0-1241 | All 44 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-1241 | No whitespace errors. |

## Scientific And Domain Assessments

### identity

identity: supported. Targets: MetaCyc:PWY0-1241.

Selected E. coli K-12 protein identities and MG1655 native assemblies remain distinct from expression hosts, domain fragments and other bacterial homologs. UniProt source organism is no longer represented as assay_taxon.

### material

graph: supported. Targets: MetaCyc:PWY0-1241.

19 material coefficients, 5 directed elemental/charge balances, 3 native assembly counts and 4 exact intermediate handoffs were verified. GmhA formal anomer ratios are not physiological flux ratios.

### causality

evidence: supported. Targets: MetaCyc:PWY0-1241.

Original GmhB biochemical and structural text supports C7-selective cleavage, beta preference with retained alpha activity, catalytic magnesium distinct from zinc binding, and purified-enzyme product inhibition. Other primary studies are abstract-scoped; a NADP-specific citation is removed from the NAD alternative edge.

### coverage

completeness: supported. Targets: MetaCyc:PWY0-1241.

All 44 edges have local endpoints and traceable source-specific evidence. Current reference hashes match selected objects. Source coverage is not equated with direct experimental evidence.

### limits

evidence: unknown. Targets: MetaCyc:PWY0-1241.

Detailed 2002 reconstitution and 2005 HldE domain methods remain inaccessible; source assertions now match their inspected abstracts. In vivo product inhibition, GmhA zinc requirement, GmhB physiological metal choice and zinc-loop function remain unestablished. No original figure pixels, coordinates or supplementary files inspected.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1241.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected exact pathway evidence and retained provenance; formal-chemistry-check.json; native-scientific-reading-receipt.json | supports | 19 material coefficients, 5 directed elemental/charge balances, 3 native assembly counts and 4 exact intermediate handoffs were verified. GmhA formal anomer ratios are not physiological flux ratios. |
| identity | Selected exact pathway evidence and retained provenance; protein-reading-receipt.json; draft-reading-receipt.json | supports | Selected E. coli K-12 protein identities and MG1655 native assemblies remain distinct from expression hosts, domain fragments and other bacterial homologs. UniProt source organism is no longer represented as assay_taxon. |
| primary | Selected exact pathway evidence and retained provenance; primary-abstract-reading-receipt.json; primary-20050614-bioc-reading-receipt.json; primary-20050615-html-reading-receipt.json | supports | Original GmhB biochemical and structural text supports C7-selective cleavage, beta preference with retained alpha activity, catalytic magnesium distinct from zinc binding, and purified-enzyme product inhibition. Other primary studies are abstract-scoped; a NADP-specific citation is removed from the NAD alternative edge. |
| boundaries | Selected exact pathway evidence and retained provenance; historical-source-gaps.json; source-specific acquisition/rejection receipts | supports | Detailed 2002 reconstitution and 2005 HldE domain methods remain inaccessible; source assertions now match their inspected abstracts. In vivo product inhibition, GmhA zinc requirement, GmhB physiological metal choice and zinc-loop function remain unestablished. No original figure pixels, coordinates or supplementary files inspected. |
| projection | data/pathways/adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml; pages/records/MetaCyc_PWY0-1241.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 44 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/heptose-biosynthesis-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Detailed 2002 reconstitution and 2005 HldE domain methods remain inaccessible; source assertions now match their inspected abstracts.
- In vivo product inhibition, GmhA zinc requirement, GmhB physiological metal choice and zinc-loop function remain unestablished.
- No original figure pixels, coordinates or supplementary files inspected.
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
review_id: 20261213T121851Z-heptose-biosynthesis-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of adp-l-glycero-beta-d-manno-heptose-biosynthesis
started_at: '2026-12-13T11:36:16Z'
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
summary: Correct the swapped MetaCyc phosphatase and adenylyltransferase reference
  titles. Remove 15 source-organism-as-assay-taxon assignments and an NADP-specific
  citation misplaced on the alternative NAD edge. Add the directly supported GmhB
  product-inhibition edge with assay limits and qualify its recombinant catalytic
  preparation. Retain and independently verify 19 material coefficients, five balances,
  three native assembly counts and four direct intermediate handoffs.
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
  - path: data/pathways/adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml
    sha256: 98120bdb5d8fbf4b5fc7f51c3c2eaa5d99dd02f2978f13495fd0ce744b167606
    role: target
  - path: research/causal_graphs/2026-12-10/heptose-biosynthesis-sources.json
    sha256: 1e12509ebecf69a7220ddf4270cef96689a38dc1362feb3601c6121e3bd09bb3
    role: context
  - path: research/causal_graphs/2026-12-10/ninetieth-batch-authority-additions.json
    sha256: e44a3fc7cad85b28019d1314b9156aae4be7875b636969f2a1206744318f52ba
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-1241
  path: data/pathways/adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml
  label: ADP-L-glycero-beta-D-manno-heptose biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1241
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1241
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1241
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1241
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1241
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1241
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2524.92s (0:42:04) ===========
  target_ids:
  - MetaCyc:PWY0-1241
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-1241
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-1241
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY0-1241
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch90/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch90/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 44 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-1241
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1241
evidence:
- evidence_id: native
  kind: database
  reference: Selected exact pathway evidence and retained provenance
  locator: formal-chemistry-check.json; native-scientific-reading-receipt.json
  summary: 19 material coefficients, 5 directed elemental/charge balances, 3 native
    assembly counts and 4 exact intermediate handoffs were verified. GmhA formal anomer
    ratios are not physiological flux ratios.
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
  locator: primary-abstract-reading-receipt.json; primary-20050614-bioc-reading-receipt.json;
    primary-20050615-html-reading-receipt.json
  summary: Original GmhB biochemical and structural text supports C7-selective cleavage,
    beta preference with retained alpha activity, catalytic magnesium distinct from
    zinc binding, and purified-enzyme product inhibition. Other primary studies are
    abstract-scoped; a NADP-specific citation is removed from the NAD alternative
    edge.
  accessed_at: '2026-12-13T12:18:51Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Selected exact pathway evidence and retained provenance
  locator: historical-source-gaps.json; source-specific acquisition/rejection receipts
  summary: Detailed 2002 reconstitution and 2005 HldE domain methods remain inaccessible;
    source assertions now match their inspected abstracts. In vivo product inhibition,
    GmhA zinc requirement, GmhB physiological metal choice and zinc-loop function
    remain unestablished. No original figure pixels, coordinates or supplementary
    files inspected.
  search_scope: Named pathway claims and primary leads; local historical-object recovery
    included hidden and ignored files. Bounded recovery failure is not global absence.
  accessed_at: '2026-12-13T12:18:51Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml; pages/records/MetaCyc_PWY0-1241.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T12:18:51Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 44 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/heptose-biosynthesis-sources.json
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
  - MetaCyc:PWY0-1241
- assessment_id: material
  area: graph
  topic: material
  outcome: supported
  summary: 19 material coefficients, 5 directed elemental/charge balances, 3 native
    assembly counts and 4 exact intermediate handoffs were verified. GmhA formal anomer
    ratios are not physiological flux ratios.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY0-1241
- assessment_id: causality
  area: evidence
  topic: causality
  outcome: supported
  summary: Original GmhB biochemical and structural text supports C7-selective cleavage,
    beta preference with retained alpha activity, catalytic magnesium distinct from
    zinc binding, and purified-enzyme product inhibition. Other primary studies are
    abstract-scoped; a NADP-specific citation is removed from the NAD alternative
    edge.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY0-1241
- assessment_id: coverage
  area: completeness
  topic: coverage
  outcome: supported
  summary: All 44 edges have local endpoints and traceable source-specific evidence.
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
    value: Detailed 2002 reconstitution and 2005 HldE domain methods remain inaccessible;
      source assertions now match their inspected abstracts. In vivo product inhibition,
      GmhA zinc requirement, GmhB physiological metal choice and zinc-loop function
      remain unestablished. No original figure pixels, coordinates or supplementary
      files inspected.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 44 edges have local endpoints and traceable source-specific evidence.
      Current reference hashes match selected objects. Source coverage is not equated
      with direct experimental evidence.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original GmhB biochemical and structural text supports C7-selective cleavage,
      beta preference with retained alpha activity, catalytic magnesium distinct from
      zinc binding, and purified-enzyme product inhibition. Other primary studies
      are abstract-scoped; a NADP-specific citation is removed from the NAD alternative
      edge.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY0-1241
- assessment_id: limits
  area: evidence
  topic: limits
  outcome: unknown
  summary: Detailed 2002 reconstitution and 2005 HldE domain methods remain inaccessible;
    source assertions now match their inspected abstracts. In vivo product inhibition,
    GmhA zinc requirement, GmhB physiological metal choice and zinc-loop function
    remain unestablished. No original figure pixels, coordinates or supplementary
    files inspected.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY0-1241
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-1241
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Detailed 2002 reconstitution and 2005 HldE domain methods remain inaccessible; source
  assertions now match their inspected abstracts.
- In vivo product inhibition, GmhA zinc requirement, GmhB physiological metal choice
  and zinc-loop function remain unestablished.
- No original figure pixels, coordinates or supplementary files inspected.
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
