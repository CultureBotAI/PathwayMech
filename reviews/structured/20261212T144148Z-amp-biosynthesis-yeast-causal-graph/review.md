# Scientific self-review of Saccharomyces cerevisiae adenine nucleotide synthesis

- Review: 20261212T144148Z-amp-biosynthesis-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T13:57:34Z
- Finished UTC: 2026-12-12T14:41:48Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

39 evidence-scoped yeast graph edges retain balanced nucleotide chemistry, supported connections and preparation-specific catalytic or inhibitory evidence.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d3b4059063ff076f2e8c79c75809eebbd5f7d086.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-7219 | data/pathways/adenosine-ribonucleotides-de-novo-biosynthesis.yaml | maintained | adenosine ribonucleotides de novo biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-7219 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-7219 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-7219 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-7219 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-7219 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-7219 | ========== 8251 passed, 3 skipped, 12 warnings in 2527.80s (0:42:07) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-7219 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-7219 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-7219 | All ten original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch73/kgx | passed | True | gomodel:YeastPathways_PWY-7219 | All 39 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-7219 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-7219.

Four exact SGD-UniProt pairs identify S288c reference proteins. Historical AKY2 in the 1988 paper denotes modern ADK1, not modern ADK2. AH215 and AH22/AH33 disruption and rescue strains, native purified Ade12, PLY121/PLY122 crude Ade13 extracts and short S288c versus long D273-10B Adk2 preparations retain separate scopes.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY-7219.

Four activities and 17 material roles independently balance. Three chemical connections link adenylosuccinate formation, AMP release and alternative AMP phosphorylation. Adk1 uses ATP and yields two ADP; Adk2 uses GTP with ADP and GDP products. Rhea reversibility is distinguished from net physiological flux. Ionic states and proton counts are formal chemical bookkeeping.

### Preparation-specific catalysis, inhibition and localization

evidence: supported. Targets: gomodel:YeastPathways_PWY-7219.

Complete Ade12 Methods, Results and selected original figures support native enzyme activity and competitive GMP/GDP inhibition with respect to GTP in a specified pH 8 preparation. Complete Adk1 disruption, compartment-fractionation and rescue experiments support its ATP/AMP kinase function and mitochondrial plus cytoplasmic distribution. Ade13 primary indexed full-text Methods and Table 4 support crude-extract adenylosuccinate consumption with activity loss in mutants. The 2005 Adk2 abstract qualifies an earlier claim that the short form is inactive.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-7219.

All 33 baseline edges retain explicit dispositions; six additions yield 39. All native biological individuals and 28 source facts were inspected; four historical source exclusions remain documented. Four mapping identities retain current exact source locators. Full baseline, protein annotations, balanced roles and every changed final draft scalar were read.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY-7219.

Adk2 2005 evidence remains abstract-only; exact full construct and assay details are unresolved. Ade13 original figure pixels were unavailable; crude-extract substrate disappearance does not directly quantify fumarate. The Ade12 paper reports 434 residues whereas the current reviewed entry has 433; these are not equated. Historical mitochondrial activity fractions do not establish a universal distribution. Assay magnesium is distinct from native metal occupancy, and DNA-binding inhibition does not establish a physiological replication role.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-7219.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-7219; UniProtKB:P80210; UniProtKB:P26364; UniProtKB:P07170; UniProtKB:Q05911; RHEA:12973; RHEA:15753; RHEA:16853; RHEA:29863; PMID:8706758; PMID:2850178; PMID:9335580; PMID:15753074; PMID:8537371; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four activities and 17 material roles independently balance. Three chemical connections link adenylosuccinate formation, AMP release and alternative AMP phosphorylation. Adk1 uses ATP and yields two ADP; Adk2 uses GTP with ADP and GDP products. Rhea reversibility is distinguished from net physiological flux. Ionic states and proton counts are formal chemical bookkeeping. |
| identity | gomodel:YeastPathways_PWY-7219; UniProtKB:P80210; UniProtKB:P26364; UniProtKB:P07170; UniProtKB:Q05911; RHEA:12973; RHEA:15753; RHEA:16853; RHEA:29863; PMID:8706758; PMID:2850178; PMID:9335580; PMID:15753074; PMID:8537371; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four exact SGD-UniProt pairs identify S288c reference proteins. Historical AKY2 in the 1988 paper denotes modern ADK1, not modern ADK2. AH215 and AH22/AH33 disruption and rescue strains, native purified Ade12, PLY121/PLY122 crude Ade13 extracts and short S288c versus long D273-10B Adk2 preparations retain separate scopes. |
| primary | gomodel:YeastPathways_PWY-7219; UniProtKB:P80210; UniProtKB:P26364; UniProtKB:P07170; UniProtKB:Q05911; RHEA:12973; RHEA:15753; RHEA:16853; RHEA:29863; PMID:8706758; PMID:2850178; PMID:9335580; PMID:15753074; PMID:8537371; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete Ade12 Methods, Results and selected original figures support native enzyme activity and competitive GMP/GDP inhibition with respect to GTP in a specified pH 8 preparation. Complete Adk1 disruption, compartment-fractionation and rescue experiments support its ATP/AMP kinase function and mitochondrial plus cytoplasmic distribution. Ade13 primary indexed full-text Methods and Table 4 support crude-extract adenylosuccinate consumption with activity loss in mutants. The 2005 Adk2 abstract qualifies an earlier claim that the short form is inactive. |
| boundaries | gomodel:YeastPathways_PWY-7219; UniProtKB:P80210; UniProtKB:P26364; UniProtKB:P07170; UniProtKB:Q05911; RHEA:12973; RHEA:15753; RHEA:16853; RHEA:29863; PMID:8706758; PMID:2850178; PMID:9335580; PMID:15753074; PMID:8537371; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Adk2 2005 evidence remains abstract-only; exact full construct and assay details are unresolved. Ade13 original figure pixels were unavailable; crude-extract substrate disappearance does not directly quantify fumarate. The Ade12 paper reports 434 residues whereas the current reviewed entry has 433; these are not equated. Historical mitochondrial activity fractions do not establish a universal distribution. Assay magnesium is distinct from native metal occupancy, and DNA-binding inhibition does not establish a physiological replication role. |
| projection | data/pathways/adenosine-ribonucleotides-de-novo-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-7219.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 39 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/amp-biosynthesis-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Adk2 2005 evidence remains abstract-only; exact full construct and assay details are unresolved. Ade13 original figure pixels were unavailable; crude-extract substrate disappearance does not directly quantify fumarate. The Ade12 paper reports 434 residues whereas the current reviewed entry has 433; these are not equated. Historical mitochondrial activity fractions do not establish a universal distribution. Assay magnesium is distinct from native metal occupancy, and DNA-binding inhibition does not establish a physiological replication role.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 111 edges include 52 balanced material roles and eight verified chemical connections. Ten activities independently balance; ten mapping identities retain refreshed locators. All 97 baseline edges retain explicit dispositions. Ade12 GDP/GMP inhibition and isoform-specific mycophenolic-acid inhibition retain experimental preparation scope. Historical AKY2 is distinguished from modern ADK2, and purified Adk2 short/long preparation discrepancies remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T144148Z-amp-biosynthesis-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae adenine nucleotide synthesis
started_at: '2026-12-12T13:57:34Z'
finished_at: '2026-12-12T14:41:48Z'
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
summary: 39 evidence-scoped yeast graph edges retain balanced nucleotide chemistry,
  supported connections and preparation-specific catalytic or inhibitory evidence.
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
  - path: data/pathways/adenosine-ribonucleotides-de-novo-biosynthesis.yaml
    sha256: b05e848ac18e7250612babe53af4ed3f936125624d52a4a80aeb132a202ddfc5
    role: target
  - path: research/causal_graphs/2026-12-10/amp-biosynthesis-yeast-sources.json
    sha256: 68ea7b760551d26c2d971e0038ed8b076241685b5452004f92474ee202103833
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-third-batch-authority-additions.json
    sha256: 4c213a8ed182beae4ed7c5b911c99e3ba1777c2a39e480ebcde824c8951984de
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-7219
  path: data/pathways/adenosine-ribonucleotides-de-novo-biosynthesis.yaml
  label: adenosine ribonucleotides de novo biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-ribonucleotides-de-novo-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-7219
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2527.80s (0:42:07) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All ten original mapping pairs preserved; all unrelated parsed export rows
    preserved.
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch73/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch73/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 39 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-7219
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-7219; UniProtKB:P80210; UniProtKB:P26364; UniProtKB:P07170;
    UniProtKB:Q05911; RHEA:12973; RHEA:15753; RHEA:16853; RHEA:29863; PMID:8706758;
    PMID:2850178; PMID:9335580; PMID:15753074; PMID:8537371
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four activities and 17 material roles independently balance. Three chemical
    connections link adenylosuccinate formation, AMP release and alternative AMP phosphorylation.
    Adk1 uses ATP and yields two ADP; Adk2 uses GTP with ADP and GDP products. Rhea
    reversibility is distinguished from net physiological flux. Ionic states and proton
    counts are formal chemical bookkeeping.
  accessed_at: '2026-12-12T14:41:48Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY-7219; UniProtKB:P80210; UniProtKB:P26364; UniProtKB:P07170;
    UniProtKB:Q05911; RHEA:12973; RHEA:15753; RHEA:16853; RHEA:29863; PMID:8706758;
    PMID:2850178; PMID:9335580; PMID:15753074; PMID:8537371
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four exact SGD-UniProt pairs identify S288c reference proteins. Historical
    AKY2 in the 1988 paper denotes modern ADK1, not modern ADK2. AH215 and AH22/AH33
    disruption and rescue strains, native purified Ade12, PLY121/PLY122 crude Ade13
    extracts and short S288c versus long D273-10B Adk2 preparations retain separate
    scopes.
  accessed_at: '2026-12-12T14:41:48Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-7219; UniProtKB:P80210; UniProtKB:P26364; UniProtKB:P07170;
    UniProtKB:Q05911; RHEA:12973; RHEA:15753; RHEA:16853; RHEA:29863; PMID:8706758;
    PMID:2850178; PMID:9335580; PMID:15753074; PMID:8537371
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete Ade12 Methods, Results and selected original figures support native
    enzyme activity and competitive GMP/GDP inhibition with respect to GTP in a specified
    pH 8 preparation. Complete Adk1 disruption, compartment-fractionation and rescue
    experiments support its ATP/AMP kinase function and mitochondrial plus cytoplasmic
    distribution. Ade13 primary indexed full-text Methods and Table 4 support crude-extract
    adenylosuccinate consumption with activity loss in mutants. The 2005 Adk2 abstract
    qualifies an earlier claim that the short form is inactive.
  accessed_at: '2026-12-12T14:41:48Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-7219; UniProtKB:P80210; UniProtKB:P26364; UniProtKB:P07170;
    UniProtKB:Q05911; RHEA:12973; RHEA:15753; RHEA:16853; RHEA:29863; PMID:8706758;
    PMID:2850178; PMID:9335580; PMID:15753074; PMID:8537371
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Adk2 2005 evidence remains abstract-only; exact full construct and assay
    details are unresolved. Ade13 original figure pixels were unavailable; crude-extract
    substrate disappearance does not directly quantify fumarate. The Ade12 paper reports
    434 residues whereas the current reviewed entry has 433; these are not equated.
    Historical mitochondrial activity fractions do not establish a universal distribution.
    Assay magnesium is distinct from native metal occupancy, and DNA-binding inhibition
    does not establish a physiological replication role.
  accessed_at: '2026-12-12T14:41:48Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/adenosine-ribonucleotides-de-novo-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-7219.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T14:41:48Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 39 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/amp-biosynthesis-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T14:41:48Z'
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
  summary: Four exact SGD-UniProt pairs identify S288c reference proteins. Historical
    AKY2 in the 1988 paper denotes modern ADK1, not modern ADK2. AH215 and AH22/AH33
    disruption and rescue strains, native purified Ade12, PLY121/PLY122 crude Ade13
    extracts and short S288c versus long D273-10B Adk2 preparations retain separate
    scopes.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four activities and 17 material roles independently balance. Three chemical
    connections link adenylosuccinate formation, AMP release and alternative AMP phosphorylation.
    Adk1 uses ATP and yields two ADP; Adk2 uses GTP with ADP and GDP products. Rhea
    reversibility is distinguished from net physiological flux. Ionic states and proton
    counts are formal chemical bookkeeping.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- assessment_id: causality
  area: evidence
  topic: Preparation-specific catalysis, inhibition and localization
  outcome: supported
  summary: Complete Ade12 Methods, Results and selected original figures support native
    enzyme activity and competitive GMP/GDP inhibition with respect to GTP in a specified
    pH 8 preparation. Complete Adk1 disruption, compartment-fractionation and rescue
    experiments support its ATP/AMP kinase function and mitochondrial plus cytoplasmic
    distribution. Ade13 primary indexed full-text Methods and Table 4 support crude-extract
    adenylosuccinate consumption with activity loss in mutants. The 2005 Adk2 abstract
    qualifies an earlier claim that the short form is inactive.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 33 baseline edges retain explicit dispositions; six additions yield
    39. All native biological individuals and 28 source facts were inspected; four
    historical source exclusions remain documented. Four mapping identities retain
    current exact source locators. Full baseline, protein annotations, balanced roles
    and every changed final draft scalar were read.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Four exact SGD-UniProt pairs identify S288c reference proteins. Historical
      AKY2 in the 1988 paper denotes modern ADK1, not modern ADK2. AH215 and AH22/AH33
      disruption and rescue strains, native purified Ade12, PLY121/PLY122 crude Ade13
      extracts and short S288c versus long D273-10B Adk2 preparations retain separate
      scopes.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four activities and 17 material roles independently balance. Three chemical
      connections link adenylosuccinate formation, AMP release and alternative AMP
      phosphorylation. Adk1 uses ATP and yields two ADP; Adk2 uses GTP with ADP and
      GDP products. Rhea reversibility is distinguished from net physiological flux.
      Ionic states and proton counts are formal chemical bookkeeping.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 33 baseline edges retain explicit dispositions; six additions yield
      39. All native biological individuals and 28 source facts were inspected; four
      historical source exclusions remain documented. Four mapping identities retain
      current exact source locators. Full baseline, protein annotations, balanced
      roles and every changed final draft scalar were read.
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
  - gomodel:YeastPathways_PWY-7219
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Adk2 2005 evidence remains abstract-only; exact full construct and assay
    details are unresolved. Ade13 original figure pixels were unavailable; crude-extract
    substrate disappearance does not directly quantify fumarate. The Ade12 paper reports
    434 residues whereas the current reviewed entry has 433; these are not equated.
    Historical mitochondrial activity fractions do not establish a universal distribution.
    Assay magnesium is distinct from native metal occupancy, and DNA-binding inhibition
    does not establish a physiological replication role.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-7219
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-7219
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Adk2 2005 evidence remains abstract-only; exact full construct and assay details
  are unresolved. Ade13 original figure pixels were unavailable; crude-extract substrate
  disappearance does not directly quantify fumarate. The Ade12 paper reports 434 residues
  whereas the current reviewed entry has 433; these are not equated. Historical mitochondrial
  activity fractions do not establish a universal distribution. Assay magnesium is
  distinct from native metal occupancy, and DNA-binding inhibition does not establish
  a physiological replication role.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 111 edges include
  52 balanced material roles and eight verified chemical connections. Ten activities
  independently balance; ten mapping identities retain refreshed locators. All 97
  baseline edges retain explicit dispositions. Ade12 GDP/GMP inhibition and isoform-specific
  mycophenolic-acid inhibition retain experimental preparation scope. Historical AKY2
  is distinguished from modern ADK2, and purified Adk2 short/long preparation discrepancies
  remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
