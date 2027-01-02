# Scientific self-review of Saccharomyces cerevisiae UTP and CTP synthesis

- Review: 20261212T144345Z-pyrimidine-synthesis-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T13:57:38Z
- Finished UTC: 2026-12-12T14:43:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

54 evidence-scoped edges connect four balanced activities and three chemical handoffs, with distinct Ura7/Ura8 GTP activation and CTP inhibition.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d3b4059063ff076f2e8c79c75809eebbd5f7d086.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-7176 | data/pathways/utp-and-ctp-de-novo-biosynthesis.yaml | maintained | UTP and CTP de novo biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-7176 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-7176 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-7176 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-7176 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-7176 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-7176 | ========== 8251 passed, 3 skipped, 12 warnings in 2527.80s (0:42:07) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-7176 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-7176 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-7176 | All eleven original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch74/kgx | passed | True | gomodel:YeastPathways_PWY-7176 | All 54 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-7176 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-7176.

Four exact SGD-UniProt mappings identify S288c references. Purified OK8/pFL44S-URA7, abstract-described Ura8 and Ura6 preparations, current Ynk1 annotations and E161K mutant studies retain separate identities. The E. coli maltose-binding Ura7 fusion used for antibody production is not the purified kinetic preparation.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY-7176.

Four activities and 26 material roles independently balance, including two formal product protons for each CTP synthase. Three product-to-substrate connections join UMP, UDP and UTP metabolism with alternative Ura7/Ura8 CTP synthesis. GTP is a regulator, not a stoichiometric substrate. Reversible kinase chemistry does not establish physiological reverse flux.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY-7176.

The complete primary Ura7 text supports purified activity, magnesium dependence, GTP stimulation and CTP inhibition with assay-specific cooperative behavior. Ura8 primary abstract independently supports its distinct regulation; quantitative constants are not transferred between isoforms. The E161K abstract supplies separately scoped mutant evidence. Ura6 UMP activity is supported independently of the historical CMP-specificity conflict.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-7176.

All 46 baseline edges remain; eight additions yield 54. Every native biological individual and 38 facts, all current protein scientific projections, the complete baseline and final draft changes were inspected. Four mapping identities retain refreshed exact locators. Material roles and all new regulatory edges retain explicit source scope.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY-7176.

Ura7 text was accessed as a derived indexed primary repost; original publisher bytes and figure pixels were unavailable. Ura8 and Ura6 reports remain abstract-limited. Ynk1 broad NDP kinase annotation is not a separate UDP-specific kinetic measurement. Historical protein sequences, mutant preparations, locations and assay metal concentrations are not equated to universal reference-protein properties.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-7176.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-7176; UniProtKB:P36010; UniProtKB:P38627; UniProtKB:P15700; UniProtKB:P28274; RHEA:24400; RHEA:25098; RHEA:26426; PMID:7559626; PMID:9668079; PMID:2172245; PMID:8391780; PMID:1333436; PMID:8075080; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four activities and 26 material roles independently balance, including two formal product protons for each CTP synthase. Three product-to-substrate connections join UMP, UDP and UTP metabolism with alternative Ura7/Ura8 CTP synthesis. GTP is a regulator, not a stoichiometric substrate. Reversible kinase chemistry does not establish physiological reverse flux. |
| identity | gomodel:YeastPathways_PWY-7176; UniProtKB:P36010; UniProtKB:P38627; UniProtKB:P15700; UniProtKB:P28274; RHEA:24400; RHEA:25098; RHEA:26426; PMID:7559626; PMID:9668079; PMID:2172245; PMID:8391780; PMID:1333436; PMID:8075080; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four exact SGD-UniProt mappings identify S288c references. Purified OK8/pFL44S-URA7, abstract-described Ura8 and Ura6 preparations, current Ynk1 annotations and E161K mutant studies retain separate identities. The E. coli maltose-binding Ura7 fusion used for antibody production is not the purified kinetic preparation. |
| primary | gomodel:YeastPathways_PWY-7176; UniProtKB:P36010; UniProtKB:P38627; UniProtKB:P15700; UniProtKB:P28274; RHEA:24400; RHEA:25098; RHEA:26426; PMID:7559626; PMID:9668079; PMID:2172245; PMID:8391780; PMID:1333436; PMID:8075080; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete primary Ura7 text supports purified activity, magnesium dependence, GTP stimulation and CTP inhibition with assay-specific cooperative behavior. Ura8 primary abstract independently supports its distinct regulation; quantitative constants are not transferred between isoforms. The E161K abstract supplies separately scoped mutant evidence. Ura6 UMP activity is supported independently of the historical CMP-specificity conflict. |
| boundaries | gomodel:YeastPathways_PWY-7176; UniProtKB:P36010; UniProtKB:P38627; UniProtKB:P15700; UniProtKB:P28274; RHEA:24400; RHEA:25098; RHEA:26426; PMID:7559626; PMID:9668079; PMID:2172245; PMID:8391780; PMID:1333436; PMID:8075080; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Ura7 text was accessed as a derived indexed primary repost; original publisher bytes and figure pixels were unavailable. Ura8 and Ura6 reports remain abstract-limited. Ynk1 broad NDP kinase annotation is not a separate UDP-specific kinetic measurement. Historical protein sequences, mutant preparations, locations and assay metal concentrations are not equated to universal reference-protein properties. |
| projection | data/pathways/utp-and-ctp-de-novo-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-7176.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 54 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-synthesis-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Ura7 text was accessed as a derived indexed primary repost; original publisher bytes and figure pixels were unavailable. Ura8 and Ura6 reports remain abstract-limited. Ynk1 broad NDP kinase annotation is not a separate UDP-specific kinetic measurement. Historical protein sequences, mutant preparations, locations and assay metal concentrations are not equated to universal reference-protein properties.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 150 edges retain 14 formally balanced activities, 71 material roles, ten chemical connections and eleven exact mapping identities. All 128 baseline edges have dispositions. ATP-dependent Urk1 is represented separately from the issued GTP activity; its unsupported catalyst edge is quarantined. Ura6 CMP specificity remains disputed. Ura7/Ura8 regulation and Cdd1 zinc/tetramer evidence retain preparation-specific scope.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T144345Z-pyrimidine-synthesis-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae UTP and CTP synthesis
started_at: '2026-12-12T13:57:38Z'
finished_at: '2026-12-12T14:43:45Z'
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
summary: 54 evidence-scoped edges connect four balanced activities and three chemical
  handoffs, with distinct Ura7/Ura8 GTP activation and CTP inhibition.
source:
  git_revision: d3b4059063ff076f2e8c79c75809eebbd5f7d086
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 56e230fd409330d8013849ebaa2731cd6d2ec20ff21ca1e3d9d0bf7c4bfd11e9
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: ef784fe5085606b268f3c5ff07094672f14ffd7df66204325eba7e71ef0d69ec
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2489ce9857956a18599e8b6b2d48c49d58a4991ef574afd77c502bc272d23cbc
    role: context
  - path: data/pathways/utp-and-ctp-de-novo-biosynthesis.yaml
    sha256: 946e0f139f2d46aacb56bcfac373a473c311102fcfb81c1d7afb5acd1f36c0fd
    role: target
  - path: research/causal_graphs/2026-12-10/pyrimidine-synthesis-yeast-sources.json
    sha256: 669928ed6803596de92dd5741908d6338cce18fae75d3b2efdaea4450551fa63
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-fourth-batch-authority-additions.json
    sha256: a63870092d79d4c10dcb0ecffffcb6bbdea84173682deda432d376e7af163ec9
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-7176
  path: data/pathways/utp-and-ctp-de-novo-biosynthesis.yaml
  label: UTP and CTP de novo biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/utp-and-ctp-de-novo-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-7176
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2527.80s (0:42:07) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All eleven original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch74/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch74/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 54 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-7176
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-7176; UniProtKB:P36010; UniProtKB:P38627; UniProtKB:P15700;
    UniProtKB:P28274; RHEA:24400; RHEA:25098; RHEA:26426; PMID:7559626; PMID:9668079;
    PMID:2172245; PMID:8391780; PMID:1333436; PMID:8075080
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four activities and 26 material roles independently balance, including
    two formal product protons for each CTP synthase. Three product-to-substrate connections
    join UMP, UDP and UTP metabolism with alternative Ura7/Ura8 CTP synthesis. GTP
    is a regulator, not a stoichiometric substrate. Reversible kinase chemistry does
    not establish physiological reverse flux.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY-7176; UniProtKB:P36010; UniProtKB:P38627; UniProtKB:P15700;
    UniProtKB:P28274; RHEA:24400; RHEA:25098; RHEA:26426; PMID:7559626; PMID:9668079;
    PMID:2172245; PMID:8391780; PMID:1333436; PMID:8075080
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four exact SGD-UniProt mappings identify S288c references. Purified OK8/pFL44S-URA7,
    abstract-described Ura8 and Ura6 preparations, current Ynk1 annotations and E161K
    mutant studies retain separate identities. The E. coli maltose-binding Ura7 fusion
    used for antibody production is not the purified kinetic preparation.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-7176; UniProtKB:P36010; UniProtKB:P38627; UniProtKB:P15700;
    UniProtKB:P28274; RHEA:24400; RHEA:25098; RHEA:26426; PMID:7559626; PMID:9668079;
    PMID:2172245; PMID:8391780; PMID:1333436; PMID:8075080
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete primary Ura7 text supports purified activity, magnesium dependence,
    GTP stimulation and CTP inhibition with assay-specific cooperative behavior. Ura8
    primary abstract independently supports its distinct regulation; quantitative
    constants are not transferred between isoforms. The E161K abstract supplies separately
    scoped mutant evidence. Ura6 UMP activity is supported independently of the historical
    CMP-specificity conflict.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-7176; UniProtKB:P36010; UniProtKB:P38627; UniProtKB:P15700;
    UniProtKB:P28274; RHEA:24400; RHEA:25098; RHEA:26426; PMID:7559626; PMID:9668079;
    PMID:2172245; PMID:8391780; PMID:1333436; PMID:8075080
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Ura7 text was accessed as a derived indexed primary repost; original publisher
    bytes and figure pixels were unavailable. Ura8 and Ura6 reports remain abstract-limited.
    Ynk1 broad NDP kinase annotation is not a separate UDP-specific kinetic measurement.
    Historical protein sequences, mutant preparations, locations and assay metal concentrations
    are not equated to universal reference-protein properties.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/utp-and-ctp-de-novo-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-7176.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 54 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-synthesis-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T14:43:45Z'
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
  summary: Four exact SGD-UniProt mappings identify S288c references. Purified OK8/pFL44S-URA7,
    abstract-described Ura8 and Ura6 preparations, current Ynk1 annotations and E161K
    mutant studies retain separate identities. The E. coli maltose-binding Ura7 fusion
    used for antibody production is not the purified kinetic preparation.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four activities and 26 material roles independently balance, including
    two formal product protons for each CTP synthase. Three product-to-substrate connections
    join UMP, UDP and UTP metabolism with alternative Ura7/Ura8 CTP synthesis. GTP
    is a regulator, not a stoichiometric substrate. Reversible kinase chemistry does
    not establish physiological reverse flux.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The complete primary Ura7 text supports purified activity, magnesium dependence,
    GTP stimulation and CTP inhibition with assay-specific cooperative behavior. Ura8
    primary abstract independently supports its distinct regulation; quantitative
    constants are not transferred between isoforms. The E161K abstract supplies separately
    scoped mutant evidence. Ura6 UMP activity is supported independently of the historical
    CMP-specificity conflict.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 46 baseline edges remain; eight additions yield 54. Every native biological
    individual and 38 facts, all current protein scientific projections, the complete
    baseline and final draft changes were inspected. Four mapping identities retain
    refreshed exact locators. Material roles and all new regulatory edges retain explicit
    source scope.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Four exact SGD-UniProt mappings identify S288c references. Purified OK8/pFL44S-URA7,
      abstract-described Ura8 and Ura6 preparations, current Ynk1 annotations and
      E161K mutant studies retain separate identities. The E. coli maltose-binding
      Ura7 fusion used for antibody production is not the purified kinetic preparation.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four activities and 26 material roles independently balance, including
      two formal product protons for each CTP synthase. Three product-to-substrate
      connections join UMP, UDP and UTP metabolism with alternative Ura7/Ura8 CTP
      synthesis. GTP is a regulator, not a stoichiometric substrate. Reversible kinase
      chemistry does not establish physiological reverse flux.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 46 baseline edges remain; eight additions yield 54. Every native biological
      individual and 38 facts, all current protein scientific projections, the complete
      baseline and final draft changes were inspected. Four mapping identities retain
      refreshed exact locators. Material roles and all new regulatory edges retain
      explicit source scope.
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
  - gomodel:YeastPathways_PWY-7176
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Ura7 text was accessed as a derived indexed primary repost; original publisher
    bytes and figure pixels were unavailable. Ura8 and Ura6 reports remain abstract-limited.
    Ynk1 broad NDP kinase annotation is not a separate UDP-specific kinetic measurement.
    Historical protein sequences, mutant preparations, locations and assay metal concentrations
    are not equated to universal reference-protein properties.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-7176
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-7176
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Ura7 text was accessed as a derived indexed primary repost; original publisher bytes
  and figure pixels were unavailable. Ura8 and Ura6 reports remain abstract-limited.
  Ynk1 broad NDP kinase annotation is not a separate UDP-specific kinetic measurement.
  Historical protein sequences, mutant preparations, locations and assay metal concentrations
  are not equated to universal reference-protein properties.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 150 edges retain 14
  formally balanced activities, 71 material roles, ten chemical connections and eleven
  exact mapping identities. All 128 baseline edges have dispositions. ATP-dependent
  Urk1 is represented separately from the issued GTP activity; its unsupported catalyst
  edge is quarantined. Ura6 CMP specificity remains disputed. Ura7/Ura8 regulation
  and Cdd1 zinc/tetramer evidence retain preparation-specific scope.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
