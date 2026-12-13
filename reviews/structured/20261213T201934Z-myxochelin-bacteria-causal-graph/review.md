# Myxochelin graph construct scope and unresolved native-source audit

- Review: 20261213T201934Z-myxochelin-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T19:40:32Z
- Finished UTC: 2026-12-13T20:19:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 78-edge graph preserves its historical chemistry while 14 protein edges gain source-backed construct qualifications. Native sequence matches and primary reconstitution evidence were inspected, but 32 selected MetaCyc bodies and 41 material roles remain incompletely reverified.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bee2af582cd6802190b2cedf2f973328d2f9063.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-8383 | data/pathways/myxochelin-a-and-b-biosynthesis.yaml | maintained | myxochelin A and B biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-8383 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-8383 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-8383 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-8383 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-8383 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-8383 | ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) =========== |
| just lint | passed | True | MetaCyc:PWY-8383 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-8383 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-8383 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch96/kgx | passed | True | MetaCyc:PWY-8383 | All 78 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-8383 | No whitespace errors. |

## Scientific And Domain Assessments

### Native proteins versus experimental constructs

identity: supported. Targets: MetaCyc:PWY-8383.

Four native sequence identities are exact; the experimentally assayed proteins retain their tags, extensions, processing and carrier-domain boundaries.

### Historical chemistry and source coverage

graph: concern. Targets: MetaCyc:PWY-8383.

All78 triples and coefficients are preserved, but the missing native bodies prevent a fresh complete reaction and carrier-structure replay. No claim is made that historical chemistry is thereby wrong.

### Evidence-specific protein scope

evidence: supported. Targets: MetaCyc:PWY-8383.

Fourteen qualifiers expose the relevant recombinant preparations without assigning fixed E:F:G:L assembly, full-length MxcG occupancy or a physiological PPTase.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-8383.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### native-originals: Native reaction and carrier-state originals require recovery

major / open / confirmed; issue key: myxochelin-bacteria-20261212-native-originals.

The current pass recovered only two selected native chemical bodies. It cannot independently reverify eight reaction equations, carrier-state identities or all native chemical mappings from the missing originals. Historical assertions remain distinguishable from newly inspected evidence.

## Recommended Actions And Acceptance Checks

### resolve-native-originals

Recover and inspect the32 selected native original bodies, or independently replace their claims with traceable primary/structured evidence; explicitly replay all46 material roles and carrier-state identities.

- Inspect exact original-source evidence and preserve organism, chemical and construct scope.
- Save supported changes through native history and a successor scientific assessment; do not infer source absence from failed retrieval.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| identity | AF299336.1; UniProtKB:Q9F638, Q9F637, Q9F636, Q9F631; NCBITaxon:675526; protein-reading-receipt.json; NCBIProtein-batch.xml selected CDS/source qualifiers; current UniProt originals | supports | All four complete CDS translations match their current native UniProt sequences. Species-level database scope, Sg a15 strain provenance and E. coli expression hosts remain distinct. |
| primary | https://pmc.ncbi.nlm.nih.gov/articles/PMC58696/; https://ndownloader.figshare.com/files/4631935; 2001 Methods and Figure2; original Figure5; complete four-page 2008 supporting information | supports | MxcE LEPG, MxcF/MxcG EFLEPG, initial-residue processing and isolated PCPG LEPG are distinct. His6-MxcL spectroscopy and A/B/aldehyde reconstitution are preparation-scoped. First amidated lysine nitrogen remains experimentally unresolved. |
| native | Selected Rhea142 and ChEBI255 statements; historical MetaCyc references; graph-role-checks.json; native-source-index.json; authority-cache-original-recovery.json; draft-report.json | supports | Five DHB adenylation roles were independently replayed. The other41 material roles retain historical provenance; 32 selected native originals were not recovered in bounded attempts, including a check of21 historical cache paths. |
| projection | data/pathways/myxochelin-a-and-b-biosynthesis.yaml; pages/records/MetaCyc_PWY-8383.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 78 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/myxochelin-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Partial native-source audit:32 selected MetaCyc originals remain unrecovered;41 of46 material roles are not freshly verified.
- Historical exact native/ChEBI structure comparisons are retained without native-side replay.
- The 2008 main article is abstract-only; complete MxcL engineered sequence, first amidated nitrogen and physiological PPTase remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all132 native edge triples. Add33 verified ergothioneine material coefficients and explicit experimental preparation qualifiers. Myxochelin remains a partial native-source audit:32 selected original MetaCyc bodies and41 material roles are not newly reverified.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T201934Z-myxochelin-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Myxochelin graph construct scope and unresolved native-source audit
started_at: '2026-12-13T19:40:32Z'
finished_at: '2026-12-13T20:19:34Z'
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
summary: The 78-edge graph preserves its historical chemistry while 14 protein edges
  gain source-backed construct qualifications. Native sequence matches and primary
  reconstitution evidence were inspected, but 32 selected MetaCyc bodies and 41 material
  roles remain incompletely reverified.
source:
  git_revision: 6bee2af582cd6802190b2cedf2f973328d2f9063
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 10ad69a05cb4345e38845aca1f22b771b3eb5405a2df76b3cb55a1acb9269889
    role: context
  - path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    sha256: 3ae8f54ec186a20b6ba6fcec8d71c4b15dc4ec05e7868fa30e7aea612054bf15
    role: target
  - path: research/causal_graphs/2026-12-10/myxochelin-bacteria-sources.json
    sha256: 23e3dc42b3f910d6bde05dd807e357087e644f988adc7ee980fa69d9b1c7a152
    role: context
  - path: research/causal_graphs/2026-12-10/ninety-sixth-batch-authority-additions.json
    sha256: 8d3aa319885262118aff9968fb7bfe15a4a44c4064c4ddd28f0aec81ced1b67a
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-8383
  path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
  label: myxochelin A and B biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-8383
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) ===========
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch96/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch96/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 78 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-8383
evidence:
- evidence_id: identity
  kind: database
  reference: AF299336.1; UniProtKB:Q9F638, Q9F637, Q9F636, Q9F631; NCBITaxon:675526
  locator: protein-reading-receipt.json; NCBIProtein-batch.xml selected CDS/source
    qualifiers; current UniProt originals
  summary: All four complete CDS translations match their current native UniProt sequences.
    Species-level database scope, Sg a15 strain provenance and E. coli expression
    hosts remain distinct.
  accessed_at: '2026-12-13T20:19:34Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC58696/; https://ndownloader.figshare.com/files/4631935
  locator: 2001 Methods and Figure2; original Figure5; complete four-page 2008 supporting
    information
  summary: MxcE LEPG, MxcF/MxcG EFLEPG, initial-residue processing and isolated PCPG
    LEPG are distinct. His6-MxcL spectroscopy and A/B/aldehyde reconstitution are
    preparation-scoped. First amidated lysine nitrogen remains experimentally unresolved.
  accessed_at: '2026-12-13T20:19:34Z'
  support: supports
- evidence_id: native
  kind: database
  reference: Selected Rhea142 and ChEBI255 statements; historical MetaCyc references
  locator: graph-role-checks.json; native-source-index.json; authority-cache-original-recovery.json;
    draft-report.json
  summary: Five DHB adenylation roles were independently replayed. The other41 material
    roles retain historical provenance; 32 selected native originals were not recovered
    in bounded attempts, including a check of21 historical cache paths.
  accessed_at: '2026-12-13T20:19:34Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/myxochelin-a-and-b-biosynthesis.yaml; pages/records/MetaCyc_PWY-8383.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T20:19:34Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 78 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/myxochelin-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T20:19:34Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Native proteins versus experimental constructs
  outcome: supported
  summary: Four native sequence identities are exact; the experimentally assayed proteins
    retain their tags, extensions, processing and carrier-domain boundaries.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-8383
- assessment_id: mechanism
  area: graph
  topic: Historical chemistry and source coverage
  outcome: concern
  summary: All78 triples and coefficients are preserved, but the missing native bodies
    prevent a fresh complete reaction and carrier-structure replay. No claim is made
    that historical chemistry is thereby wrong.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY-8383
- assessment_id: constructs
  area: evidence
  topic: Evidence-specific protein scope
  outcome: supported
  summary: Fourteen qualifiers expose the relevant recombinant preparations without
    assigning fixed E:F:G:L assembly, full-length MxcG occupancy or a physiological
    PPTase.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-8383
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-8383
  evidence_ids:
  - projection
findings:
- finding_id: native-originals
  issue_key: myxochelin-bacteria-20261212-native-originals
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Native reaction and carrier-state originals require recovery
  description: The current pass recovered only two selected native chemical bodies.
    It cannot independently reverify eight reaction equations, carrier-state identities
    or all native chemical mappings from the missing originals. Historical assertions
    remain distinguishable from newly inspected evidence.
  target_ids:
  - MetaCyc:PWY-8383
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - identity
  - primary
  - native
  normalization_reason: A bounded source or causal-identity gap prevents a completed
    evidence-backed graph assessment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    role: maintained pathway record
actions:
- action_id: resolve-native-originals
  description: Recover and inspect the32 selected native original bodies, or independently
    replace their claims with traceable primary/structured evidence; explicitly replay
    all46 material roles and carrier-state identities.
  finding_ids:
  - native-originals
  target_ids:
  - MetaCyc:PWY-8383
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact original-source evidence and preserve organism, chemical and construct
    scope.
  - Save supported changes through native history and a successor scientific assessment;
    do not infer source absence from failed retrieval.
limitations:
- Agent self-review, not independent or human approval.
- Partial native-source audit:32 selected MetaCyc originals remain unrecovered;41
  of46 material roles are not freshly verified.
- Historical exact native/ChEBI structure comparisons are retained without native-side
  replay.
- The 2008 main article is abstract-only; complete MxcL engineered sequence, first
  amidated nitrogen and physiological PPTase remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all132 native edge
  triples. Add33 verified ergothioneine material coefficients and explicit experimental
  preparation qualifiers. Myxochelin remains a partial native-source audit:32 selected
  original MetaCyc bodies and41 material roles are not newly reverified.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
