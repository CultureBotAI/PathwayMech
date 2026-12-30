# Scientific self-review of Saccharomyces cerevisiae chitin biosynthesis

- Review: 20261212T123056Z-chitin-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T11:47:05Z
- Finished UTC: 2026-12-12T12:30:56Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

26 evidence-scoped edges retain three balanced chain-extension activities and exclude six unsupported inter-synthase transfers.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 93b6a65b2a96042e51118d2f07a85f08f7a55823.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-15 | data/pathways/chitin-biosynthesis.yaml | maintained | chitin biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-15 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-15 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-15 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-15 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-15 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-15 | ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-15 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-15 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-15 | All seven original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch67/kgx | passed | True | gomodel:YeastPathways_PWY3O-15 | All 26 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-15 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-15.

Three original SGD-UniProt mapping identities remain, with refreshed current-entry locators. S288c reference identities are distinguished from W303-derived TCY1 and ECY membrane-assay preparations and their tagged or mutant plasmids.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-15.

Three activities and fifteen material roles balance independently with symbolic chitin n and n+1 states. Each consumes UDP-GlcNAc and one polymer chain and produces the extended chain, UDP and a hydron. Shared CHEBI:17029 does not distinguish chain lengths by itself; explicit source polymer indices retain that distinction.

### Catalysis, localization and preparation-specific evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-15.

The complete 1998 paper supports preparation-specific synthase activity and separates catalytic rates, protein abundance and cellular complementation. Several noncomplementing mutants retain activity. Earlier primary abstracts distinguish CHS1 repair, CHS2 primary-septum and CHS3 bud-ring/lateral-wall functions. Proposed phosphorylation and regulatory contacts remain hypotheses.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-15.

All twenty-nine baseline edges have explicit dispositions. Six reciprocal synthase-transfer links are quarantined because generic shared-polymer identity does not establish serial chain transfer. Three hydron products yield twenty-six final edges. All twenty-four retained native GO-CAM facts are replayed; the three previously excluded cytosolic activity facts remain excluded.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-15.

Several earlier primary reports and localization evidence remain abstract-only; the localization erratum was not inspected. The 1998 mutation-28 coordinate discrepancy remains unresolved. No exact deletion, universal metal occupancy, enzyme channeling, elementary catalytic step or physiological chain-length distribution is inferred.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-15.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-15; UniProtKB:P29465; UniProtKB:P08004; UniProtKB:P14180; RHEA:16637; PMID:2941152; PMID:2523889; PMID:2050738; PMID:7775457; PMID:8909536; PMID:9760183; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three activities and fifteen material roles balance independently with symbolic chitin n and n+1 states. Each consumes UDP-GlcNAc and one polymer chain and produces the extended chain, UDP and a hydron. Shared CHEBI:17029 does not distinguish chain lengths by itself; explicit source polymer indices retain that distinction. |
| identity | gomodel:YeastPathways_PWY3O-15; UniProtKB:P29465; UniProtKB:P08004; UniProtKB:P14180; RHEA:16637; PMID:2941152; PMID:2523889; PMID:2050738; PMID:7775457; PMID:8909536; PMID:9760183; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three original SGD-UniProt mapping identities remain, with refreshed current-entry locators. S288c reference identities are distinguished from W303-derived TCY1 and ECY membrane-assay preparations and their tagged or mutant plasmids. |
| primary | gomodel:YeastPathways_PWY3O-15; UniProtKB:P29465; UniProtKB:P08004; UniProtKB:P14180; RHEA:16637; PMID:2941152; PMID:2523889; PMID:2050738; PMID:7775457; PMID:8909536; PMID:9760183; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete 1998 paper supports preparation-specific synthase activity and separates catalytic rates, protein abundance and cellular complementation. Several noncomplementing mutants retain activity. Earlier primary abstracts distinguish CHS1 repair, CHS2 primary-septum and CHS3 bud-ring/lateral-wall functions. Proposed phosphorylation and regulatory contacts remain hypotheses. |
| boundaries | gomodel:YeastPathways_PWY3O-15; UniProtKB:P29465; UniProtKB:P08004; UniProtKB:P14180; RHEA:16637; PMID:2941152; PMID:2523889; PMID:2050738; PMID:7775457; PMID:8909536; PMID:9760183; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Several earlier primary reports and localization evidence remain abstract-only; the localization erratum was not inspected. The 1998 mutation-28 coordinate discrepancy remains unresolved. No exact deletion, universal metal occupancy, enzyme channeling, elementary catalytic step or physiological chain-length distribution is inferred. |
| projection | data/pathways/chitin-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-15.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 26 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/chitin-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Several earlier primary reports and localization evidence remain abstract-only; the localization erratum was not inspected. The 1998 mutation-28 coordinate discrepancy remains unresolved. No exact deletion, universal metal occupancy, enzyme channeling, elementary catalytic step or physiological chain-length distribution is inferred.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 61 edges include 31 balanced material roles and three pathway connections. Seven modeled activities balance independently, including symbolic chitin n/n+1 extension. Seven mapping identities remain with refreshed locators. All 64 baseline edges have explicit dispositions; six unsupported reciprocal synthase transfers are quarantined. Primary experimental preparations, abstract-only evidence and similarity annotations retain separate scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T123056Z-chitin-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae chitin biosynthesis
started_at: '2026-12-12T11:47:05Z'
finished_at: '2026-12-12T12:30:56Z'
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
summary: 26 evidence-scoped edges retain three balanced chain-extension activities
  and exclude six unsupported inter-synthase transfers.
source:
  git_revision: 93b6a65b2a96042e51118d2f07a85f08f7a55823
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 56e230fd409330d8013849ebaa2731cd6d2ec20ff21ca1e3d9d0bf7c4bfd11e9
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 4972360c3712ea5948699ac453dbc262c25326aeac24055339901ba76d657bc8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2489ce9857956a18599e8b6b2d48c49d58a4991ef574afd77c502bc272d23cbc
    role: context
  - path: data/pathways/chitin-biosynthesis.yaml
    sha256: dd79c200c2fb2f41cb2af5c2f050c3614bea419c13d1fed41a853b2e6ddaf541
    role: target
  - path: research/causal_graphs/2026-12-10/chitin-yeast-sources.json
    sha256: d83f9e6ff628b99f6ba63c2933171fbd3eafd932d03fa78c206ca869fbff8e73
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-seventh-batch-authority-additions.json
    sha256: dd37eb909c520317c5845e993a1a361b598c140b2880389287202e671aad1854
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-15
  path: data/pathways/chitin-biosynthesis.yaml
  label: chitin biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/chitin-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-15
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All seven original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch67/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch67/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 26 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-15; UniProtKB:P29465; UniProtKB:P08004; UniProtKB:P14180;
    RHEA:16637; PMID:2941152; PMID:2523889; PMID:2050738; PMID:7775457; PMID:8909536;
    PMID:9760183
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three activities and fifteen material roles balance independently with
    symbolic chitin n and n+1 states. Each consumes UDP-GlcNAc and one polymer chain
    and produces the extended chain, UDP and a hydron. Shared CHEBI:17029 does not
    distinguish chain lengths by itself; explicit source polymer indices retain that
    distinction.
  accessed_at: '2026-12-12T12:30:56Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-15; UniProtKB:P29465; UniProtKB:P08004; UniProtKB:P14180;
    RHEA:16637; PMID:2941152; PMID:2523889; PMID:2050738; PMID:7775457; PMID:8909536;
    PMID:9760183
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three original SGD-UniProt mapping identities remain, with refreshed current-entry
    locators. S288c reference identities are distinguished from W303-derived TCY1
    and ECY membrane-assay preparations and their tagged or mutant plasmids.
  accessed_at: '2026-12-12T12:30:56Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-15; UniProtKB:P29465; UniProtKB:P08004; UniProtKB:P14180;
    RHEA:16637; PMID:2941152; PMID:2523889; PMID:2050738; PMID:7775457; PMID:8909536;
    PMID:9760183
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete 1998 paper supports preparation-specific synthase activity
    and separates catalytic rates, protein abundance and cellular complementation.
    Several noncomplementing mutants retain activity. Earlier primary abstracts distinguish
    CHS1 repair, CHS2 primary-septum and CHS3 bud-ring/lateral-wall functions. Proposed
    phosphorylation and regulatory contacts remain hypotheses.
  accessed_at: '2026-12-12T12:30:56Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-15; UniProtKB:P29465; UniProtKB:P08004; UniProtKB:P14180;
    RHEA:16637; PMID:2941152; PMID:2523889; PMID:2050738; PMID:7775457; PMID:8909536;
    PMID:9760183
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Several earlier primary reports and localization evidence remain abstract-only;
    the localization erratum was not inspected. The 1998 mutation-28 coordinate discrepancy
    remains unresolved. No exact deletion, universal metal occupancy, enzyme channeling,
    elementary catalytic step or physiological chain-length distribution is inferred.
  accessed_at: '2026-12-12T12:30:56Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/chitin-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-15.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T12:30:56Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 26 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/chitin-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T12:30:56Z'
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
  summary: Three original SGD-UniProt mapping identities remain, with refreshed current-entry
    locators. S288c reference identities are distinguished from W303-derived TCY1
    and ECY membrane-assay preparations and their tagged or mutant plasmids.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three activities and fifteen material roles balance independently with
    symbolic chitin n and n+1 states. Each consumes UDP-GlcNAc and one polymer chain
    and produces the extended chain, UDP and a hydron. Shared CHEBI:17029 does not
    distinguish chain lengths by itself; explicit source polymer indices retain that
    distinction.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- assessment_id: causality
  area: evidence
  topic: Catalysis, localization and preparation-specific evidence
  outcome: supported
  summary: The complete 1998 paper supports preparation-specific synthase activity
    and separates catalytic rates, protein abundance and cellular complementation.
    Several noncomplementing mutants retain activity. Earlier primary abstracts distinguish
    CHS1 repair, CHS2 primary-septum and CHS3 bud-ring/lateral-wall functions. Proposed
    phosphorylation and regulatory contacts remain hypotheses.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All twenty-nine baseline edges have explicit dispositions. Six reciprocal
    synthase-transfer links are quarantined because generic shared-polymer identity
    does not establish serial chain transfer. Three hydron products yield twenty-six
    final edges. All twenty-four retained native GO-CAM facts are replayed; the three
    previously excluded cytosolic activity facts remain excluded.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Three original SGD-UniProt mapping identities remain, with refreshed current-entry
      locators. S288c reference identities are distinguished from W303-derived TCY1
      and ECY membrane-assay preparations and their tagged or mutant plasmids.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three activities and fifteen material roles balance independently with
      symbolic chitin n and n+1 states. Each consumes UDP-GlcNAc and one polymer chain
      and produces the extended chain, UDP and a hydron. Shared CHEBI:17029 does not
      distinguish chain lengths by itself; explicit source polymer indices retain
      that distinction.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All twenty-nine baseline edges have explicit dispositions. Six reciprocal
      synthase-transfer links are quarantined because generic shared-polymer identity
      does not establish serial chain transfer. Three hydron products yield twenty-six
      final edges. All twenty-four retained native GO-CAM facts are replayed; the
      three previously excluded cytosolic activity facts remain excluded.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary full texts, inspected figures/scans, abstracts, original database
      assertions and inferred annotations retain their distinct scopes.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Several earlier primary reports and localization evidence remain abstract-only;
    the localization erratum was not inspected. The 1998 mutation-28 coordinate discrepancy
    remains unresolved. No exact deletion, universal metal occupancy, enzyme channeling,
    elementary catalytic step or physiological chain-length distribution is inferred.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-15
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Several earlier primary reports and localization evidence remain abstract-only;
  the localization erratum was not inspected. The 1998 mutation-28 coordinate discrepancy
  remains unresolved. No exact deletion, universal metal occupancy, enzyme channeling,
  elementary catalytic step or physiological chain-length distribution is inferred.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 61 edges include 31
  balanced material roles and three pathway connections. Seven modeled activities
  balance independently, including symbolic chitin n/n+1 extension. Seven mapping
  identities remain with refreshed locators. All 64 baseline edges have explicit dispositions;
  six unsupported reciprocal synthase transfers are quarantined. Primary experimental
  preparations, abstract-only evidence and similarity annotations retain separate
  scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
