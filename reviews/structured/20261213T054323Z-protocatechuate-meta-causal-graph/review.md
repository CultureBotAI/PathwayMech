# Scientific self-review of protocatechuate degradation I (meta-cleavage pathway)

- Review: 20261213T054323Z-protocatechuate-meta-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T04:55:38Z
- Finished UTC: 2026-12-13T05:43:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

127 evidence-scoped edges preserve balanced pathway chemistry and distinguish exact source identities, preparations and measured effects from unresolved properties.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 188bc7adb94436ce7ed2e7171fe301f7a90114a8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:P184-PWY | data/pathways/protocatechuate-meta-cleavage.yaml | maintained | protocatechuate degradation I (meta-cleavage pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:P184-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:P184-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:P184-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:P184-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:P184-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:P184-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) =========== |
| just lint | passed | True | MetaCyc:P184-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:P184-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:P184-PWY | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch84/kgx | passed | True | MetaCyc:P184-PWY | All 127 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:P184-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Source identity and preparation scope

identity: supported. Targets: MetaCyc:P184-PWY.

All participant identities and original source references are preserved. Two unpurified or mixed historical activity links are narrowed to enables. Exact organisms, native versus recombinant preparations, and the shortened GalBNt crystal construct remain distinct. GalB metal support does not establish its physiological metal.

### Directed chemistry and shared-intermediate connections

graph: supported. Targets: MetaCyc:P184-PWY.

Eight source-defined activities retain 27 explicit material roles and seven existing shared-intermediate connections. Directed Rhea roles and native reaction-side orientation agree and all equations balance by elements and charge. The source E,E enol and unspecified CHA remain distinct from later SYK6 LigU/LigJ KCH/S-CHA chemistry.

### Assays, regulation and cofactor scope

evidence: supported. Targets: MetaCyc:P184-PWY.

Complete LigC, LigK, LigR and GalB scientific main texts, displayed tables and all32 main figure/equation images were read. LigC coenzyme kinetics and interpreted cyclic substrate preference, LigK metal and in-vitro oxaloacetate inhibition, LigR expression/promoter binding, and GalB preparation-specific metal assays are scoped individually. LigJ2018 is indexed-abstract context only and does not overwrite historical chemistry.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:P184-PWY.

All 127 baseline edges remain traceable with original endpoint identity and evidence retained; the draft has 127 edges. Seven existing material connections gain producing/consuming-slot evidence without adding duplicate edges. Original mappings, reactions and taxa remain unchanged. Baseline and successor fields, native scientific sources and exact chemical identity mappings were read; absence of a new experimental measurement is not converted into a biological claim.

### Unmeasured properties and unavailable sources

evidence: unknown. Targets: MetaCyc:P184-PWY.

The record intentionally represents a source-defined composite, not a reconstituted eight-step route in one strain. Gallate-module enzyme observations do not establish whole protocatechuate-route occurrence in KT2440. Historical exact reference bytes are missing for64 reference entries; selected22.5 fallback XML and newly retained primary sources are not represented as those originals. LigU/LigJ full Methods, some old assay stereochemistry and physiological metals remain unresolved but are not asserted beyond the documented source scope.

### Native and generated agreement

representation: supported. Targets: MetaCyc:P184-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:P184-PWY; directed Rhea family closure; ChEBI selected authority; formal-chemistry-check.json; material-role-direction-replay.json; chemical-identity-check.json; exact source versions and hashes | supports | Eight source-defined activities retain 27 explicit material roles and seven existing shared-intermediate connections. Directed Rhea roles and native reaction-side orientation agree and all equations balance by elements and charge. The source E,E enol and unspecified CHA remain distinct from later SYK6 LigU/LigJ KCH/S-CHA chemistry. |
| identity | MetaCyc native proteins and issuing identities; native-scientific-reading-receipt.json; pra-protein-identity-reading.json where applicable; preserved construct qualifiers | supports | All participant identities and original source references are preserved. Two unpurified or mixed historical activity links are narrowed to enables. Exact organisms, native versus recombinant preparations, and the shortened GalBNt crystal construct remain distinct. GalB metal support does not establish its physiological metal. |
| primary | PMID:11073908; PMID:12486039; PMID:20435721; PMID:26867578; PMID:30207699; Complete scientific main-text and image receipts; indexed-only source scopes explicitly separate | supports | Complete LigC, LigK, LigR and GalB scientific main texts, displayed tables and all32 main figure/equation images were read. LigC coenzyme kinetics and interpreted cyclic substrate preference, LigK metal and in-vitro oxaloacetate inhibition, LigR expression/promoter binding, and GalB preparation-specific metal assays are scoped individually. LigJ2018 is indexed-abstract context only and does not overwrite historical chemistry. |
| boundaries | MetaCyc:P184-PWY; historical-source-gaps.json; different-snapshot native-source-index.json; primary reading limitations and explicit record qualifiers | supports | The record intentionally represents a source-defined composite, not a reconstituted eight-step route in one strain. Gallate-module enzyme observations do not establish whole protocatechuate-route occurrence in KT2440. Historical exact reference bytes are missing for64 reference entries; selected22.5 fallback XML and newly retained primary sources are not represented as those originals. LigU/LigJ full Methods, some old assay stereochemistry and physiological metals remain unresolved but are not asserted beyond the documented source scope. |
| projection | data/pathways/protocatechuate-meta-cleavage.yaml; pages/records/MetaCyc_P184-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 127 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/protocatechuate-meta-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The record intentionally represents a source-defined composite, not a reconstituted eight-step route in one strain. Gallate-module enzyme observations do not establish whole protocatechuate-route occurrence in KT2440. Historical exact reference bytes are missing for64 reference entries; selected22.5 fallback XML and newly retained primary sources are not represented as those originals. LigU/LigJ full Methods, some old assay stereochemistry and physiological metals remain unresolved but are not asserted beyond the documented source scope.
- Agent self-review only; source-defined pathway coverage is not experimental reconstruction or validation of flux in every listed organism.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 174 edges include 47 material roles across 13 balanced activities and 11 checked existing material connections. Five primary scientific main texts and all 40 main figure/equation images were inspected. One exact PraR identity supports a reporter-scoped regulatory edge; seven catalytic predicates are narrowed. Historical versus modern reaction identities, transient intermediate geometry, organism scope, preparation details and physiological-metal uncertainty remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T054323Z-protocatechuate-meta-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of protocatechuate degradation I (meta-cleavage pathway)
started_at: '2026-12-13T04:55:38Z'
finished_at: '2026-12-13T05:43:23Z'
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
summary: 127 evidence-scoped edges preserve balanced pathway chemistry and distinguish
  exact source identities, preparations and measured effects from unresolved properties.
source:
  git_revision: 188bc7adb94436ce7ed2e7171fe301f7a90114a8
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 2680908ef1c61dd4b335982065e22cd87ebd5d2c8e7b130691fd294c93a401e4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 29961821ea8167402b8272535d33d05c850d42b84d17477074da459a29175532
    role: context
  - path: data/pathways/protocatechuate-meta-cleavage.yaml
    sha256: e6cd2feda8f3b0cc16d170745a7ceb742e9393203f3cd7aaa98e4045ad116ebb
    role: target
  - path: research/causal_graphs/2026-12-10/eighty-fourth-batch-authority-additions.json
    sha256: e98933af14d509eff01daf09e63201f961bf95625b537f031c8d869802fbc9b4
    role: context
  - path: research/causal_graphs/2026-12-10/protocatechuate-meta-sources.json
    sha256: de32625dbf30237b85b24a7a5dd0abb2b05743bf9ab07525da794a0131e9d861
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:P184-PWY
  path: data/pathways/protocatechuate-meta-cleavage.yaml
  label: protocatechuate degradation I (meta-cleavage pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-meta-cleavage.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:P184-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P184-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P184-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P184-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P184-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P184-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) ===========
  target_ids:
  - MetaCyc:P184-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:P184-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:P184-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:P184-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch84/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch84/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 127 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:P184-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:P184-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:P184-PWY; directed Rhea family closure; ChEBI selected authority
  locator: formal-chemistry-check.json; material-role-direction-replay.json; chemical-identity-check.json;
    exact source versions and hashes
  summary: Eight source-defined activities retain 27 explicit material roles and seven
    existing shared-intermediate connections. Directed Rhea roles and native reaction-side
    orientation agree and all equations balance by elements and charge. The source
    E,E enol and unspecified CHA remain distinct from later SYK6 LigU/LigJ KCH/S-CHA
    chemistry.
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc native proteins and issuing identities
  locator: native-scientific-reading-receipt.json; pra-protein-identity-reading.json
    where applicable; preserved construct qualifiers
  summary: All participant identities and original source references are preserved.
    Two unpurified or mixed historical activity links are narrowed to enables. Exact
    organisms, native versus recombinant preparations, and the shortened GalBNt crystal
    construct remain distinct. GalB metal support does not establish its physiological
    metal.
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:11073908; PMID:12486039; PMID:20435721; PMID:26867578; PMID:30207699
  locator: Complete scientific main-text and image receipts; indexed-only source scopes
    explicitly separate
  summary: Complete LigC, LigK, LigR and GalB scientific main texts, displayed tables
    and all32 main figure/equation images were read. LigC coenzyme kinetics and interpreted
    cyclic substrate preference, LigK metal and in-vitro oxaloacetate inhibition,
    LigR expression/promoter binding, and GalB preparation-specific metal assays are
    scoped individually. LigJ2018 is indexed-abstract context only and does not overwrite
    historical chemistry.
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
- evidence_id: boundaries
  kind: database
  reference: MetaCyc:P184-PWY
  locator: historical-source-gaps.json; different-snapshot native-source-index.json;
    primary reading limitations and explicit record qualifiers
  summary: The record intentionally represents a source-defined composite, not a reconstituted
    eight-step route in one strain. Gallate-module enzyme observations do not establish
    whole protocatechuate-route occurrence in KT2440. Historical exact reference bytes
    are missing for64 reference entries; selected22.5 fallback XML and newly retained
    primary sources are not represented as those originals. LigU/LigJ full Methods,
    some old assay stereochemistry and physiological metals remain unresolved but
    are not asserted beyond the documented source scope.
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/protocatechuate-meta-cleavage.yaml; pages/records/MetaCyc_P184-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 127 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/protocatechuate-meta-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Source identity and preparation scope
  outcome: supported
  summary: All participant identities and original source references are preserved.
    Two unpurified or mixed historical activity links are narrowed to enables. Exact
    organisms, native versus recombinant preparations, and the shortened GalBNt crystal
    construct remain distinct. GalB metal support does not establish its physiological
    metal.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:P184-PWY
- assessment_id: material
  area: graph
  topic: Directed chemistry and shared-intermediate connections
  outcome: supported
  summary: Eight source-defined activities retain 27 explicit material roles and seven
    existing shared-intermediate connections. Directed Rhea roles and native reaction-side
    orientation agree and all equations balance by elements and charge. The source
    E,E enol and unspecified CHA remain distinct from later SYK6 LigU/LigJ KCH/S-CHA
    chemistry.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:P184-PWY
- assessment_id: causality
  area: evidence
  topic: Assays, regulation and cofactor scope
  outcome: supported
  summary: Complete LigC, LigK, LigR and GalB scientific main texts, displayed tables
    and all32 main figure/equation images were read. LigC coenzyme kinetics and interpreted
    cyclic substrate preference, LigK metal and in-vitro oxaloacetate inhibition,
    LigR expression/promoter binding, and GalB preparation-specific metal assays are
    scoped individually. LigJ2018 is indexed-abstract context only and does not overwrite
    historical chemistry.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:P184-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 127 baseline edges remain traceable with original endpoint identity
    and evidence retained; the draft has 127 edges. Seven existing material connections
    gain producing/consuming-slot evidence without adding duplicate edges. Original
    mappings, reactions and taxa remain unchanged. Baseline and successor fields,
    native scientific sources and exact chemical identity mappings were read; absence
    of a new experimental measurement is not converted into a biological claim.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: All participant identities and original source references are preserved.
      Two unpurified or mixed historical activity links are narrowed to enables. Exact
      organisms, native versus recombinant preparations, and the shortened GalBNt
      crystal construct remain distinct. GalB metal support does not establish its
      physiological metal.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Eight source-defined activities retain 27 explicit material roles and seven
      existing shared-intermediate connections. Directed Rhea roles and native reaction-side
      orientation agree and all equations balance by elements and charge. The source
      E,E enol and unspecified CHA remain distinct from later SYK6 LigU/LigJ KCH/S-CHA
      chemistry.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 127 baseline edges remain traceable with original endpoint identity
      and evidence retained; the draft has 127 edges. Seven existing material connections
      gain producing/consuming-slot evidence without adding duplicate edges. Original
      mappings, reactions and taxa remain unchanged. Baseline and successor fields,
      native scientific sources and exact chemical identity mappings were read; absence
      of a new experimental measurement is not converted into a biological claim.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, experimental observations, author interpretations
      and abstract-only context retain distinct levels of evidence.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:P184-PWY
- assessment_id: limits
  area: evidence
  topic: Unmeasured properties and unavailable sources
  outcome: unknown
  summary: The record intentionally represents a source-defined composite, not a reconstituted
    eight-step route in one strain. Gallate-module enzyme observations do not establish
    whole protocatechuate-route occurrence in KT2440. Historical exact reference bytes
    are missing for64 reference entries; selected22.5 fallback XML and newly retained
    primary sources are not represented as those originals. LigU/LigJ full Methods,
    some old assay stereochemistry and physiological metals remain unresolved but
    are not asserted beyond the documented source scope.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:P184-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:P184-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The record intentionally represents a source-defined composite, not a reconstituted
  eight-step route in one strain. Gallate-module enzyme observations do not establish
  whole protocatechuate-route occurrence in KT2440. Historical exact reference bytes
  are missing for64 reference entries; selected22.5 fallback XML and newly retained
  primary sources are not represented as those originals. LigU/LigJ full Methods,
  some old assay stereochemistry and physiological metals remain unresolved but are
  not asserted beyond the documented source scope.
- Agent self-review only; source-defined pathway coverage is not experimental reconstruction
  or validation of flux in every listed organism.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 174 edges include
  47 material roles across 13 balanced activities and 11 checked existing material
  connections. Five primary scientific main texts and all 40 main figure/equation
  images were inspected. One exact PraR identity supports a reporter-scoped regulatory
  edge; seven catalytic predicates are narrowed. Historical versus modern reaction
  identities, transient intermediate geometry, organism scope, preparation details
  and physiological-metal uncertainty remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
