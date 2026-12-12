# Scientific self-review of Saccharomyces cerevisiae glycine cleavage

- Review: 20261212T101501Z-glycine-cleavage-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:52Z
- Finished UTC: 2026-12-12T10:15:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

29 evidence-scoped edges describe the balanced yeast glycine-cleavage carrier cycle, with gene-function evidence separated from reviewed cofactor and localization annotations.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_GLYCLEAV-PWY | data/pathways/glycine-cleavage.yaml | maintained | glycine cleavage |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_GLYCLEAV-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_GLYCLEAV-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_GLYCLEAV-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_GLYCLEAV-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_GLYCLEAV-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_GLYCLEAV-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_GLYCLEAV-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_GLYCLEAV-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_GLYCLEAV-PWY | All five original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch65/kgx | passed | True | gomodel:YeastPathways_GLYCLEAV-PWY | All 29 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_GLYCLEAV-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_GLYCLEAV-PWY.

All three original SGD-UniProt protein mappings remain. Reviewed S288c Gcv2, Gcv1 and Lpd1 identities are distinguished from historical complementation and reporter strains. Gcv3 is the lipoyl carrier rather than an independent catalyst. The historical Gcv3 report describes 177 residues whereas the current reviewed reference has 170; these are not claimed to be an exact sequence match.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_GLYCLEAV-PWY.

Three activities and fifteen material roles balance against the inspected Rhea and ChEBI sources. The unchanged protein backbone is explicit in the carrier-cycle balance; whole oxidized, aminomethylated and reduced carrier proteins are not replaced with isolated reactive residues. Three material handoffs close the carrier cycle. Folate roles now use reaction-compatible stereochemistry and charge, while the broader original assertions remain traceable.

### Catalysis, genetic function and localization within experimental scope

evidence: supported. Targets: gomodel:YeastPathways_GLYCLEAV-PWY.

The complete Gcv2 paper supports gene complementation, whole-cell glycine decarboxylation and conditional reporter induction. It does not establish direct glycine allostery, binding of the proposed transcription factors or a purified Gcv2 kinetic mechanism. Gcv1, Gcv3 and Lpd1 gene-function studies were read at abstract scope. Their claims remain distinct from reviewed database catalytic, cofactor and localization annotations, including the annotated evidence grades.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_GLYCLEAV-PWY.

All twenty-six baseline edges have explicit dispositions and are retained with evidence corrections; three material handoffs produce twenty-nine final edges. Twenty-one native GO-CAM facts remain represented and three historical cytosol assertions remain explicitly omitted. All material roles, carrier states and exact source assertions were inspected. The complete pathway cycle is represented without asserting a quantitative in vivo flux.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_GLYCLEAV-PWY.

Gcv1, Gcv3 and Lpd1 primary studies are abstract-only. Gcv2 PLP and several localization assignments retain similarity-based evidence rather than direct experimental verification. The Lpd1 FAD annotation cites experimental evidence whose original paper was not independently recovered. The current versus historical Gcv3 sequence difference remains unresolved. No direct enzyme channeling, transcription-factor binding or universal assembly state is inferred.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_GLYCLEAV-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_GLYCLEAV-PWY; UniProtKB:P09624; UniProtKB:P48015; UniProtKB:P49095; RHEA:15045; RHEA:16945; RHEA:24304; PMID:8830251; PMID:7498764; PMID:9020168; PMID:9047339; UniProtKB:P39726; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three activities and fifteen material roles balance against the inspected Rhea and ChEBI sources. The unchanged protein backbone is explicit in the carrier-cycle balance; whole oxidized, aminomethylated and reduced carrier proteins are not replaced with isolated reactive residues. Three material handoffs close the carrier cycle. Folate roles now use reaction-compatible stereochemistry and charge, while the broader original assertions remain traceable. |
| identity | gomodel:YeastPathways_GLYCLEAV-PWY; UniProtKB:P09624; UniProtKB:P48015; UniProtKB:P49095; RHEA:15045; RHEA:16945; RHEA:24304; PMID:8830251; PMID:7498764; PMID:9020168; PMID:9047339; UniProtKB:P39726; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | All three original SGD-UniProt protein mappings remain. Reviewed S288c Gcv2, Gcv1 and Lpd1 identities are distinguished from historical complementation and reporter strains. Gcv3 is the lipoyl carrier rather than an independent catalyst. The historical Gcv3 report describes 177 residues whereas the current reviewed reference has 170; these are not claimed to be an exact sequence match. |
| primary | gomodel:YeastPathways_GLYCLEAV-PWY; UniProtKB:P09624; UniProtKB:P48015; UniProtKB:P49095; RHEA:15045; RHEA:16945; RHEA:24304; PMID:8830251; PMID:7498764; PMID:9020168; PMID:9047339; UniProtKB:P39726; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete Gcv2 paper supports gene complementation, whole-cell glycine decarboxylation and conditional reporter induction. It does not establish direct glycine allostery, binding of the proposed transcription factors or a purified Gcv2 kinetic mechanism. Gcv1, Gcv3 and Lpd1 gene-function studies were read at abstract scope. Their claims remain distinct from reviewed database catalytic, cofactor and localization annotations, including the annotated evidence grades. |
| boundaries | gomodel:YeastPathways_GLYCLEAV-PWY; UniProtKB:P09624; UniProtKB:P48015; UniProtKB:P49095; RHEA:15045; RHEA:16945; RHEA:24304; PMID:8830251; PMID:7498764; PMID:9020168; PMID:9047339; UniProtKB:P39726; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Gcv1, Gcv3 and Lpd1 primary studies are abstract-only. Gcv2 PLP and several localization assignments retain similarity-based evidence rather than direct experimental verification. The Lpd1 FAD annotation cites experimental evidence whose original paper was not independently recovered. The current versus historical Gcv3 sequence difference remains unresolved. No direct enzyme channeling, transcription-factor binding or universal assembly state is inferred. |
| projection | data/pathways/glycine-cleavage.yaml; pages/records/gomodel_YeastPathways_GLYCLEAV-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 29 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glycine-cleavage-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Gcv1, Gcv3 and Lpd1 primary studies are abstract-only. Gcv2 PLP and several localization assignments retain similarity-based evidence rather than direct experimental verification. The Lpd1 FAD annotation cites experimental evidence whose original paper was not independently recovered. The current versus historical Gcv3 sequence difference remains unresolved. No direct enzyme channeling, transcription-factor binding or universal assembly state is inferred.
- No complete quantitative physiological flux, obligatory enzyme channeling, universal native assembly or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 55 edges include 30 material roles and five material handoffs. Six modeled activities balance independently, including unchanged carrier backbones and quinone substituents. All five original protein mappings remain. Every one of the 51 baseline edges has an explicit disposition; one spontaneous-reaction cytosol assertion is quarantined. Genetic and whole-cell glycine evidence is distinct from purified proline-enzyme measurements, reporter induction, structural constructs and source-only cofactor/location annotations.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101501Z-glycine-cleavage-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae glycine cleavage
started_at: '2026-12-12T09:27:52Z'
finished_at: '2026-12-12T10:15:01Z'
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
summary: 29 evidence-scoped edges describe the balanced yeast glycine-cleavage carrier
  cycle, with gene-function evidence separated from reviewed cofactor and localization
  annotations.
source:
  git_revision: 360e3121917390698bf60c4e4e1f37e21735f9e1
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5c00b62b9c4690b73a3f4b678059fc6105e6735352a52ec39c830ecf843f8050
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: efb8f62fcb2576567c8aa38e05d65dab6e0617016e80d2993c00b4bcf6a3f2b2
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d24f3d52475ce70b2d1edcbc60e65b520cf4ff77c7bf0ed064cdaf1a61197359
    role: context
  - path: data/pathways/glycine-cleavage.yaml
    sha256: b953860ea32fa19fa5b7ba5d390ea6c52d2a9998d83b8f9b0a719ebb91b68139
    role: target
  - path: research/causal_graphs/2026-12-10/glycine-cleavage-yeast-sources.json
    sha256: 3f54fbf6d57d32450882c0cde41fb0d183c16f97dfa917b2e7e559e2d4d77329
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-fifth-batch-authority-additions.json
    sha256: 81f9412f8d65d4ad213be4c13d85476ac5e821ad59abb2cb70dd5a12bb993ad2
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_GLYCLEAV-PWY
  path: data/pathways/glycine-cleavage.yaml
  label: glycine cleavage
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glycine-cleavage.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All five original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch65/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch65/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 29 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_GLYCLEAV-PWY; UniProtKB:P09624; UniProtKB:P48015;
    UniProtKB:P49095; RHEA:15045; RHEA:16945; RHEA:24304; PMID:8830251; PMID:7498764;
    PMID:9020168; PMID:9047339; UniProtKB:P39726
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three activities and fifteen material roles balance against the inspected
    Rhea and ChEBI sources. The unchanged protein backbone is explicit in the carrier-cycle
    balance; whole oxidized, aminomethylated and reduced carrier proteins are not
    replaced with isolated reactive residues. Three material handoffs close the carrier
    cycle. Folate roles now use reaction-compatible stereochemistry and charge, while
    the broader original assertions remain traceable.
  accessed_at: '2026-12-12T10:15:01Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_GLYCLEAV-PWY; UniProtKB:P09624; UniProtKB:P48015;
    UniProtKB:P49095; RHEA:15045; RHEA:16945; RHEA:24304; PMID:8830251; PMID:7498764;
    PMID:9020168; PMID:9047339; UniProtKB:P39726
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: All three original SGD-UniProt protein mappings remain. Reviewed S288c
    Gcv2, Gcv1 and Lpd1 identities are distinguished from historical complementation
    and reporter strains. Gcv3 is the lipoyl carrier rather than an independent catalyst.
    The historical Gcv3 report describes 177 residues whereas the current reviewed
    reference has 170; these are not claimed to be an exact sequence match.
  accessed_at: '2026-12-12T10:15:01Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_GLYCLEAV-PWY; UniProtKB:P09624; UniProtKB:P48015;
    UniProtKB:P49095; RHEA:15045; RHEA:16945; RHEA:24304; PMID:8830251; PMID:7498764;
    PMID:9020168; PMID:9047339; UniProtKB:P39726
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete Gcv2 paper supports gene complementation, whole-cell glycine
    decarboxylation and conditional reporter induction. It does not establish direct
    glycine allostery, binding of the proposed transcription factors or a purified
    Gcv2 kinetic mechanism. Gcv1, Gcv3 and Lpd1 gene-function studies were read at
    abstract scope. Their claims remain distinct from reviewed database catalytic,
    cofactor and localization annotations, including the annotated evidence grades.
  accessed_at: '2026-12-12T10:15:01Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_GLYCLEAV-PWY; UniProtKB:P09624; UniProtKB:P48015;
    UniProtKB:P49095; RHEA:15045; RHEA:16945; RHEA:24304; PMID:8830251; PMID:7498764;
    PMID:9020168; PMID:9047339; UniProtKB:P39726
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Gcv1, Gcv3 and Lpd1 primary studies are abstract-only. Gcv2 PLP and several
    localization assignments retain similarity-based evidence rather than direct experimental
    verification. The Lpd1 FAD annotation cites experimental evidence whose original
    paper was not independently recovered. The current versus historical Gcv3 sequence
    difference remains unresolved. No direct enzyme channeling, transcription-factor
    binding or universal assembly state is inferred.
  accessed_at: '2026-12-12T10:15:01Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/glycine-cleavage.yaml; pages/records/gomodel_YeastPathways_GLYCLEAV-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:15:01Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 29 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glycine-cleavage-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:15:01Z'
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
  summary: All three original SGD-UniProt protein mappings remain. Reviewed S288c
    Gcv2, Gcv1 and Lpd1 identities are distinguished from historical complementation
    and reporter strains. Gcv3 is the lipoyl carrier rather than an independent catalyst.
    The historical Gcv3 report describes 177 residues whereas the current reviewed
    reference has 170; these are not claimed to be an exact sequence match.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three activities and fifteen material roles balance against the inspected
    Rhea and ChEBI sources. The unchanged protein backbone is explicit in the carrier-cycle
    balance; whole oxidized, aminomethylated and reduced carrier proteins are not
    replaced with isolated reactive residues. Three material handoffs close the carrier
    cycle. Folate roles now use reaction-compatible stereochemistry and charge, while
    the broader original assertions remain traceable.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- assessment_id: causality
  area: evidence
  topic: Catalysis, genetic function and localization within experimental scope
  outcome: supported
  summary: The complete Gcv2 paper supports gene complementation, whole-cell glycine
    decarboxylation and conditional reporter induction. It does not establish direct
    glycine allostery, binding of the proposed transcription factors or a purified
    Gcv2 kinetic mechanism. Gcv1, Gcv3 and Lpd1 gene-function studies were read at
    abstract scope. Their claims remain distinct from reviewed database catalytic,
    cofactor and localization annotations, including the annotated evidence grades.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All twenty-six baseline edges have explicit dispositions and are retained
    with evidence corrections; three material handoffs produce twenty-nine final edges.
    Twenty-one native GO-CAM facts remain represented and three historical cytosol
    assertions remain explicitly omitted. All material roles, carrier states and exact
    source assertions were inspected. The complete pathway cycle is represented without
    asserting a quantitative in vivo flux.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: All three original SGD-UniProt protein mappings remain. Reviewed S288c
      Gcv2, Gcv1 and Lpd1 identities are distinguished from historical complementation
      and reporter strains. Gcv3 is the lipoyl carrier rather than an independent
      catalyst. The historical Gcv3 report describes 177 residues whereas the current
      reviewed reference has 170; these are not claimed to be an exact sequence match.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three activities and fifteen material roles balance against the inspected
      Rhea and ChEBI sources. The unchanged protein backbone is explicit in the carrier-cycle
      balance; whole oxidized, aminomethylated and reduced carrier proteins are not
      replaced with isolated reactive residues. Three material handoffs close the
      carrier cycle. Folate roles now use reaction-compatible stereochemistry and
      charge, while the broader original assertions remain traceable.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All twenty-six baseline edges have explicit dispositions and are retained
      with evidence corrections; three material handoffs produce twenty-nine final
      edges. Twenty-one native GO-CAM facts remain represented and three historical
      cytosol assertions remain explicitly omitted. All material roles, carrier states
      and exact source assertions were inspected. The complete pathway cycle is represented
      without asserting a quantitative in vivo flux.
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
  - gomodel:YeastPathways_GLYCLEAV-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Gcv1, Gcv3 and Lpd1 primary studies are abstract-only. Gcv2 PLP and several
    localization assignments retain similarity-based evidence rather than direct experimental
    verification. The Lpd1 FAD annotation cites experimental evidence whose original
    paper was not independently recovered. The current versus historical Gcv3 sequence
    difference remains unresolved. No direct enzyme channeling, transcription-factor
    binding or universal assembly state is inferred.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_GLYCLEAV-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Gcv1, Gcv3 and Lpd1 primary studies are abstract-only. Gcv2 PLP and several localization
  assignments retain similarity-based evidence rather than direct experimental verification.
  The Lpd1 FAD annotation cites experimental evidence whose original paper was not
  independently recovered. The current versus historical Gcv3 sequence difference
  remains unresolved. No direct enzyme channeling, transcription-factor binding or
  universal assembly state is inferred.
- No complete quantitative physiological flux, obligatory enzyme channeling, universal
  native assembly or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 55 edges include 30
  material roles and five material handoffs. Six modeled activities balance independently,
  including unchanged carrier backbones and quinone substituents. All five original
  protein mappings remain. Every one of the 51 baseline edges has an explicit disposition;
  one spontaneous-reaction cytosol assertion is quarantined. Genetic and whole-cell
  glycine evidence is distinct from purified proline-enzyme measurements, reporter
  induction, structural constructs and source-only cofactor/location annotations.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
