# Scientific self-review of Saccharomyces cerevisiae UDP-N-acetylglucosamine biosynthesis

- Review: 20261212T123056Z-udp-glcnac-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T11:47:08Z
- Finished UTC: 2026-12-12T12:30:56Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

35 evidence-scoped edges retain four balanced activities and three material connections, with ionic identities, mutase direction and experimental preparations explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 93b6a65b2a96042e51118d2f07a85f08f7a55823.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | data/pathways/udp-n-acetylglucosamine-biosynthesis.yaml | maintained | UDP-N-acetylglucosamine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | All seven original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch67/kgx | passed | True | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | All 35 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY.

Four original SGD-UniProt mapping identities remain, with refreshed current-entry locators. Reference proteins are distinguished from ENY.WA-1A crude extracts and A451-derived GST fusions expressed in E. coli JM109. Mature Gfa1 Cys1 is precursor Cys2; Gna1 protein assignment does not imply isolated-monomer sufficiency.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY.

Four activities and sixteen material roles balance independently. Ten native acid-form or anomer-specific nodes are refined to Rhea ionic scope, with original endpoint assertions retained. Three exact material connections link GFA1, GNA1, PCM1 and QRI1. RHEA:23806 selects the biosynthetic 6P-to-1P mutase direction; diphosphate is CHEBI:33019, charge minus three.

### Catalysis, localization and preparation-specific evidence

evidence: supported. Targets: gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY.

The complete 1994 Pcm1 paper measures 1P-to-6P activity in crude extracts, opposite the biosynthetic direction. The complete 1999 Gna1 publisher-text extraction supports consumed acetyl-CoA and coupled GST-Gna1/Agm1/Uap1 product formation. Independent primary abstracts support Uap1 substrate specificity, Gfa1 processing and dimeric Gna1 structure. Coupled chemistry does not demonstrate a native complex.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY.

All thirty-five baseline edges remain with explicit source and chemical-scope corrections. All thirty-one native GO-CAM facts are replayed. The four activity assignments, sixteen material roles, three connections, process memberships, location annotations and similarity-based metal relation are individually qualified.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY.

GFA1 processing, UAP1 characterization and GNA1 structural papers retain abstract-only scope. Original GNA1 figure pixels were unavailable; corrupted rate units and lane matrices are not adopted. Magnesium occupancy is inferred by similarity, not measured by adding magnesium to an assay. No exclusive fructose anomer specificity, universal essentiality, compartment-specific flux or physical channeling is inferred.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY; UniProtKB:P43123; UniProtKB:P38628; UniProtKB:P43577; UniProtKB:P14742; RHEA:10292; RHEA:13237; RHEA:13509; RHEA:23804; PMID:8174553; PMID:9867860; PMID:11278591; PMID:9603950; PMID:15699032; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four activities and sixteen material roles balance independently. Ten native acid-form or anomer-specific nodes are refined to Rhea ionic scope, with original endpoint assertions retained. Three exact material connections link GFA1, GNA1, PCM1 and QRI1. RHEA:23806 selects the biosynthetic 6P-to-1P mutase direction; diphosphate is CHEBI:33019, charge minus three. |
| identity | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY; UniProtKB:P43123; UniProtKB:P38628; UniProtKB:P43577; UniProtKB:P14742; RHEA:10292; RHEA:13237; RHEA:13509; RHEA:23804; PMID:8174553; PMID:9867860; PMID:11278591; PMID:9603950; PMID:15699032; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four original SGD-UniProt mapping identities remain, with refreshed current-entry locators. Reference proteins are distinguished from ENY.WA-1A crude extracts and A451-derived GST fusions expressed in E. coli JM109. Mature Gfa1 Cys1 is precursor Cys2; Gna1 protein assignment does not imply isolated-monomer sufficiency. |
| primary | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY; UniProtKB:P43123; UniProtKB:P38628; UniProtKB:P43577; UniProtKB:P14742; RHEA:10292; RHEA:13237; RHEA:13509; RHEA:23804; PMID:8174553; PMID:9867860; PMID:11278591; PMID:9603950; PMID:15699032; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete 1994 Pcm1 paper measures 1P-to-6P activity in crude extracts, opposite the biosynthetic direction. The complete 1999 Gna1 publisher-text extraction supports consumed acetyl-CoA and coupled GST-Gna1/Agm1/Uap1 product formation. Independent primary abstracts support Uap1 substrate specificity, Gfa1 processing and dimeric Gna1 structure. Coupled chemistry does not demonstrate a native complex. |
| boundaries | gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY; UniProtKB:P43123; UniProtKB:P38628; UniProtKB:P43577; UniProtKB:P14742; RHEA:10292; RHEA:13237; RHEA:13509; RHEA:23804; PMID:8174553; PMID:9867860; PMID:11278591; PMID:9603950; PMID:15699032; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | GFA1 processing, UAP1 characterization and GNA1 structural papers retain abstract-only scope. Original GNA1 figure pixels were unavailable; corrupted rate units and lane matrices are not adopted. Magnesium occupancy is inferred by similarity, not measured by adding magnesium to an assay. No exclusive fructose anomer specificity, universal essentiality, compartment-specific flux or physical channeling is inferred. |
| projection | data/pathways/udp-n-acetylglucosamine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_UDPNAGSYN-YEAST-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 35 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/udp-glcnac-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- GFA1 processing, UAP1 characterization and GNA1 structural papers retain abstract-only scope. Original GNA1 figure pixels were unavailable; corrupted rate units and lane matrices are not adopted. Magnesium occupancy is inferred by similarity, not measured by adding magnesium to an assay. No exclusive fructose anomer specificity, universal essentiality, compartment-specific flux or physical channeling is inferred.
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
review_id: 20261212T123056Z-udp-glcnac-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae UDP-N-acetylglucosamine
  biosynthesis
started_at: '2026-12-12T11:47:08Z'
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
summary: 35 evidence-scoped edges retain four balanced activities and three material
  connections, with ionic identities, mutase direction and experimental preparations
  explicit.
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
  - path: data/pathways/udp-n-acetylglucosamine-biosynthesis.yaml
    sha256: 3a97018023b77fa45f2e7dc46a15daaf733f98c9d1c5b5c7ea5d3f3fd6c77a63
    role: target
  - path: research/causal_graphs/2026-12-10/sixty-seventh-batch-authority-additions.json
    sha256: dd37eb909c520317c5845e993a1a361b598c140b2880389287202e671aad1854
    role: context
  - path: research/causal_graphs/2026-12-10/udp-glcnac-yeast-sources.json
    sha256: 8b00e2ea873eab7dea220408fdfbc199687a1c760f4923b393758022581d13a0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
  path: data/pathways/udp-n-acetylglucosamine-biosynthesis.yaml
  label: UDP-N-acetylglucosamine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/udp-n-acetylglucosamine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) ===========
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All seven original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch67/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch67/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 35 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY; UniProtKB:P43123; UniProtKB:P38628;
    UniProtKB:P43577; UniProtKB:P14742; RHEA:10292; RHEA:13237; RHEA:13509; RHEA:23804;
    PMID:8174553; PMID:9867860; PMID:11278591; PMID:9603950; PMID:15699032
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four activities and sixteen material roles balance independently. Ten native
    acid-form or anomer-specific nodes are refined to Rhea ionic scope, with original
    endpoint assertions retained. Three exact material connections link GFA1, GNA1,
    PCM1 and QRI1. RHEA:23806 selects the biosynthetic 6P-to-1P mutase direction;
    diphosphate is CHEBI:33019, charge minus three.
  accessed_at: '2026-12-12T12:30:56Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY; UniProtKB:P43123; UniProtKB:P38628;
    UniProtKB:P43577; UniProtKB:P14742; RHEA:10292; RHEA:13237; RHEA:13509; RHEA:23804;
    PMID:8174553; PMID:9867860; PMID:11278591; PMID:9603950; PMID:15699032
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four original SGD-UniProt mapping identities remain, with refreshed current-entry
    locators. Reference proteins are distinguished from ENY.WA-1A crude extracts and
    A451-derived GST fusions expressed in E. coli JM109. Mature Gfa1 Cys1 is precursor
    Cys2; Gna1 protein assignment does not imply isolated-monomer sufficiency.
  accessed_at: '2026-12-12T12:30:56Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY; UniProtKB:P43123; UniProtKB:P38628;
    UniProtKB:P43577; UniProtKB:P14742; RHEA:10292; RHEA:13237; RHEA:13509; RHEA:23804;
    PMID:8174553; PMID:9867860; PMID:11278591; PMID:9603950; PMID:15699032
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete 1994 Pcm1 paper measures 1P-to-6P activity in crude extracts,
    opposite the biosynthetic direction. The complete 1999 Gna1 publisher-text extraction
    supports consumed acetyl-CoA and coupled GST-Gna1/Agm1/Uap1 product formation.
    Independent primary abstracts support Uap1 substrate specificity, Gfa1 processing
    and dimeric Gna1 structure. Coupled chemistry does not demonstrate a native complex.
  accessed_at: '2026-12-12T12:30:56Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY; UniProtKB:P43123; UniProtKB:P38628;
    UniProtKB:P43577; UniProtKB:P14742; RHEA:10292; RHEA:13237; RHEA:13509; RHEA:23804;
    PMID:8174553; PMID:9867860; PMID:11278591; PMID:9603950; PMID:15699032
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: GFA1 processing, UAP1 characterization and GNA1 structural papers retain
    abstract-only scope. Original GNA1 figure pixels were unavailable; corrupted rate
    units and lane matrices are not adopted. Magnesium occupancy is inferred by similarity,
    not measured by adding magnesium to an assay. No exclusive fructose anomer specificity,
    universal essentiality, compartment-specific flux or physical channeling is inferred.
  accessed_at: '2026-12-12T12:30:56Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/udp-n-acetylglucosamine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_UDPNAGSYN-YEAST-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T12:30:56Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 35 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/udp-glcnac-yeast-sources.json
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
  summary: Four original SGD-UniProt mapping identities remain, with refreshed current-entry
    locators. Reference proteins are distinguished from ENY.WA-1A crude extracts and
    A451-derived GST fusions expressed in E. coli JM109. Mature Gfa1 Cys1 is precursor
    Cys2; Gna1 protein assignment does not imply isolated-monomer sufficiency.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four activities and sixteen material roles balance independently. Ten native
    acid-form or anomer-specific nodes are refined to Rhea ionic scope, with original
    endpoint assertions retained. Three exact material connections link GFA1, GNA1,
    PCM1 and QRI1. RHEA:23806 selects the biosynthetic 6P-to-1P mutase direction;
    diphosphate is CHEBI:33019, charge minus three.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- assessment_id: causality
  area: evidence
  topic: Catalysis, localization and preparation-specific evidence
  outcome: supported
  summary: The complete 1994 Pcm1 paper measures 1P-to-6P activity in crude extracts,
    opposite the biosynthetic direction. The complete 1999 Gna1 publisher-text extraction
    supports consumed acetyl-CoA and coupled GST-Gna1/Agm1/Uap1 product formation.
    Independent primary abstracts support Uap1 substrate specificity, Gfa1 processing
    and dimeric Gna1 structure. Coupled chemistry does not demonstrate a native complex.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All thirty-five baseline edges remain with explicit source and chemical-scope
    corrections. All thirty-one native GO-CAM facts are replayed. The four activity
    assignments, sixteen material roles, three connections, process memberships, location
    annotations and similarity-based metal relation are individually qualified.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Four original SGD-UniProt mapping identities remain, with refreshed current-entry
      locators. Reference proteins are distinguished from ENY.WA-1A crude extracts
      and A451-derived GST fusions expressed in E. coli JM109. Mature Gfa1 Cys1 is
      precursor Cys2; Gna1 protein assignment does not imply isolated-monomer sufficiency.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four activities and sixteen material roles balance independently. Ten native
      acid-form or anomer-specific nodes are refined to Rhea ionic scope, with original
      endpoint assertions retained. Three exact material connections link GFA1, GNA1,
      PCM1 and QRI1. RHEA:23806 selects the biosynthetic 6P-to-1P mutase direction;
      diphosphate is CHEBI:33019, charge minus three.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All thirty-five baseline edges remain with explicit source and chemical-scope
      corrections. All thirty-one native GO-CAM facts are replayed. The four activity
      assignments, sixteen material roles, three connections, process memberships,
      location annotations and similarity-based metal relation are individually qualified.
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
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: GFA1 processing, UAP1 characterization and GNA1 structural papers retain
    abstract-only scope. Original GNA1 figure pixels were unavailable; corrupted rate
    units and lane matrices are not adopted. Magnesium occupancy is inferred by similarity,
    not measured by adding magnesium to an assay. No exclusive fructose anomer specificity,
    universal essentiality, compartment-specific flux or physical channeling is inferred.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_UDPNAGSYN-YEAST-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- GFA1 processing, UAP1 characterization and GNA1 structural papers retain abstract-only
  scope. Original GNA1 figure pixels were unavailable; corrupted rate units and lane
  matrices are not adopted. Magnesium occupancy is inferred by similarity, not measured
  by adding magnesium to an assay. No exclusive fructose anomer specificity, universal
  essentiality, compartment-specific flux or physical channeling is inferred.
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
