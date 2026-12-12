# Scientific self-review of Saccharomyces cerevisiae galactose degradation

- Review: 20261212T123242Z-galactose-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T11:47:12Z
- Finished UTC: 2026-12-12T12:32:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

48 evidence-scoped edges connect six balanced galactose activities while separating Gal10 dual function, reversible anomer equilibration and experimental constructs.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 93b6a65b2a96042e51118d2f07a85f08f7a55823.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | data/pathways/galactose-degradation.yaml | maintained | galactose degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | All nine original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch68/kgx | passed | True | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | All 48 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_YEAST-GALACT-METAB-PWY.

Five original SGD-UniProt mapping pairs remain with current exact-entry locators. S288c reference identity is distinguished from native diploid Gal10, the M518I extended recombinant crystal construct, historical native Gal1/Gal7 and tagged BY4741 Pgm1/Pgm2 preparations.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_YEAST-GALACT-METAB-PWY.

Six activities and seventeen material roles balance independently. Alpha-glucose 6-phosphate dianion replaces the generic acid-form endpoint. Six material connections link mutarotation, phosphorylation, uridyl transfer, UDP-sugar recycling and the two alternative Pgm activities. Gal10 NAD is a bound epimerase cofactor, not a net substrate or mutarotase cofactor.

### Catalysis, inhibitory phosphorylation and experimental scope

evidence: supported. Targets: gomodel:YeastPathways_YEAST-GALACT-METAB-PWY.

The complete Gal10 functional paper supports dual activities and disruption/complementation; its polarimetric assay measures alpha-sugar equilibration, whereas the graph selects beta-to-alpha orientation. The complete structural paper distinguishes two domains and a modified construct; channeling is only proposed. Direct recombinant Pgm assays measure the selected 1P-to-6P direction. Partial historical Gal7 text supports substrate turnover with unresolved miniprint Methods.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_YEAST-GALACT-METAB-PWY.

All forty-two baseline edges remain with explicit chemical or evidential scope; six exact handoffs yield forty-eight final edges. Every one of the thirty-five native GO-CAM facts is replayed. Gal7 zinc and Pgm1 magnesium retain similarity evidence; Pgm2 metal rescue is tied to the historical major isozyme rather than exact reference-sequence equivalence.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_YEAST-GALACT-METAB-PWY.

Gal1 reports remain abstract-only. Gal7 historical strain, miniprint methods and discrepant mass/pH results are unresolved. Gal10 structure does not demonstrate channeling or native turnover. Activity-location assertions do not demonstrate compartment-specific flux; historical metal rescue does not establish universal native occupancy.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-GALACT-METAB-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P04397; UniProtKB:P08431; UniProtKB:P04385; RHEA:13553; RHEA:13989; RHEA:22168; RHEA:23536; RHEA:28675; PMID:14764091; PMID:15795221; PMID:387754; PMID:23103740; PMID:1100398; PMID:14144; PMID:12106903; PMID:16115868; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Six activities and seventeen material roles balance independently. Alpha-glucose 6-phosphate dianion replaces the generic acid-form endpoint. Six material connections link mutarotation, phosphorylation, uridyl transfer, UDP-sugar recycling and the two alternative Pgm activities. Gal10 NAD is a bound epimerase cofactor, not a net substrate or mutarotase cofactor. |
| identity | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P04397; UniProtKB:P08431; UniProtKB:P04385; RHEA:13553; RHEA:13989; RHEA:22168; RHEA:23536; RHEA:28675; PMID:14764091; PMID:15795221; PMID:387754; PMID:23103740; PMID:1100398; PMID:14144; PMID:12106903; PMID:16115868; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five original SGD-UniProt mapping pairs remain with current exact-entry locators. S288c reference identity is distinguished from native diploid Gal10, the M518I extended recombinant crystal construct, historical native Gal1/Gal7 and tagged BY4741 Pgm1/Pgm2 preparations. |
| primary | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P04397; UniProtKB:P08431; UniProtKB:P04385; RHEA:13553; RHEA:13989; RHEA:22168; RHEA:23536; RHEA:28675; PMID:14764091; PMID:15795221; PMID:387754; PMID:23103740; PMID:1100398; PMID:14144; PMID:12106903; PMID:16115868; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete Gal10 functional paper supports dual activities and disruption/complementation; its polarimetric assay measures alpha-sugar equilibration, whereas the graph selects beta-to-alpha orientation. The complete structural paper distinguishes two domains and a modified construct; channeling is only proposed. Direct recombinant Pgm assays measure the selected 1P-to-6P direction. Partial historical Gal7 text supports substrate turnover with unresolved miniprint Methods. |
| boundaries | gomodel:YeastPathways_YEAST-GALACT-METAB-PWY; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P04397; UniProtKB:P08431; UniProtKB:P04385; RHEA:13553; RHEA:13989; RHEA:22168; RHEA:23536; RHEA:28675; PMID:14764091; PMID:15795221; PMID:387754; PMID:23103740; PMID:1100398; PMID:14144; PMID:12106903; PMID:16115868; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Gal1 reports remain abstract-only. Gal7 historical strain, miniprint methods and discrepant mass/pH results are unresolved. Gal10 structure does not demonstrate channeling or native turnover. Activity-location assertions do not demonstrate compartment-specific flux; historical metal rescue does not establish universal native occupancy. |
| projection | data/pathways/galactose-degradation.yaml; pages/records/gomodel_YeastPathways_YEAST-GALACT-METAB-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 48 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/galactose-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Gal1 reports remain abstract-only. Gal7 historical strain, miniprint methods and discrepant mass/pH results are unresolved. Gal10 structure does not demonstrate channeling or native turnover. Activity-location assertions do not demonstrate compartment-specific flux; historical metal rescue does not establish universal native occupancy.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 94 edges include 35 balanced material roles, ten material connections and two inhibitory kinase links. Ten activities balance independently. Nine original mapping identities remain with refreshed locators. All 86 baseline edges have explicit dispositions. Source-native generic glycerol phosphate, selected sn3P chemistry, Gal10 anomer direction and specific experimental preparations retain separate scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T123242Z-galactose-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae galactose degradation
started_at: '2026-12-12T11:47:12Z'
finished_at: '2026-12-12T12:32:42Z'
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
summary: 48 evidence-scoped edges connect six balanced galactose activities while
  separating Gal10 dual function, reversible anomer equilibration and experimental
  constructs.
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
  - path: data/pathways/galactose-degradation.yaml
    sha256: b30173222e5d02add840f4c4430ba33942da62461f77c1002077840d584efa89
    role: target
  - path: research/causal_graphs/2026-12-10/galactose-yeast-sources.json
    sha256: 8a4f1f30136d6b9cb8f15ad3dc6a897c2be04defbb937027240942b11b975eca
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-eighth-batch-authority-additions.json
    sha256: f547cfdb2827c4837d1f3af1aa75f8c6ed1122ee2a1866e1f836dc25191c26d9
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
  path: data/pathways/galactose-degradation.yaml
  label: galactose degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/galactose-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) ===========
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All nine original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch68/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch68/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 48 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_YEAST-GALACT-METAB-PWY; UniProtKB:P37012; UniProtKB:P33401;
    UniProtKB:P04397; UniProtKB:P08431; UniProtKB:P04385; RHEA:13553; RHEA:13989;
    RHEA:22168; RHEA:23536; RHEA:28675; PMID:14764091; PMID:15795221; PMID:387754;
    PMID:23103740; PMID:1100398; PMID:14144; PMID:12106903; PMID:16115868
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Six activities and seventeen material roles balance independently. Alpha-glucose
    6-phosphate dianion replaces the generic acid-form endpoint. Six material connections
    link mutarotation, phosphorylation, uridyl transfer, UDP-sugar recycling and the
    two alternative Pgm activities. Gal10 NAD is a bound epimerase cofactor, not a
    net substrate or mutarotase cofactor.
  accessed_at: '2026-12-12T12:32:42Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_YEAST-GALACT-METAB-PWY; UniProtKB:P37012; UniProtKB:P33401;
    UniProtKB:P04397; UniProtKB:P08431; UniProtKB:P04385; RHEA:13553; RHEA:13989;
    RHEA:22168; RHEA:23536; RHEA:28675; PMID:14764091; PMID:15795221; PMID:387754;
    PMID:23103740; PMID:1100398; PMID:14144; PMID:12106903; PMID:16115868
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five original SGD-UniProt mapping pairs remain with current exact-entry
    locators. S288c reference identity is distinguished from native diploid Gal10,
    the M518I extended recombinant crystal construct, historical native Gal1/Gal7
    and tagged BY4741 Pgm1/Pgm2 preparations.
  accessed_at: '2026-12-12T12:32:42Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_YEAST-GALACT-METAB-PWY; UniProtKB:P37012; UniProtKB:P33401;
    UniProtKB:P04397; UniProtKB:P08431; UniProtKB:P04385; RHEA:13553; RHEA:13989;
    RHEA:22168; RHEA:23536; RHEA:28675; PMID:14764091; PMID:15795221; PMID:387754;
    PMID:23103740; PMID:1100398; PMID:14144; PMID:12106903; PMID:16115868
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete Gal10 functional paper supports dual activities and disruption/complementation;
    its polarimetric assay measures alpha-sugar equilibration, whereas the graph selects
    beta-to-alpha orientation. The complete structural paper distinguishes two domains
    and a modified construct; channeling is only proposed. Direct recombinant Pgm
    assays measure the selected 1P-to-6P direction. Partial historical Gal7 text supports
    substrate turnover with unresolved miniprint Methods.
  accessed_at: '2026-12-12T12:32:42Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_YEAST-GALACT-METAB-PWY; UniProtKB:P37012; UniProtKB:P33401;
    UniProtKB:P04397; UniProtKB:P08431; UniProtKB:P04385; RHEA:13553; RHEA:13989;
    RHEA:22168; RHEA:23536; RHEA:28675; PMID:14764091; PMID:15795221; PMID:387754;
    PMID:23103740; PMID:1100398; PMID:14144; PMID:12106903; PMID:16115868
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Gal1 reports remain abstract-only. Gal7 historical strain, miniprint methods
    and discrepant mass/pH results are unresolved. Gal10 structure does not demonstrate
    channeling or native turnover. Activity-location assertions do not demonstrate
    compartment-specific flux; historical metal rescue does not establish universal
    native occupancy.
  accessed_at: '2026-12-12T12:32:42Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/galactose-degradation.yaml; pages/records/gomodel_YeastPathways_YEAST-GALACT-METAB-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T12:32:42Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 48 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/galactose-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T12:32:42Z'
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
  summary: Five original SGD-UniProt mapping pairs remain with current exact-entry
    locators. S288c reference identity is distinguished from native diploid Gal10,
    the M518I extended recombinant crystal construct, historical native Gal1/Gal7
    and tagged BY4741 Pgm1/Pgm2 preparations.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Six activities and seventeen material roles balance independently. Alpha-glucose
    6-phosphate dianion replaces the generic acid-form endpoint. Six material connections
    link mutarotation, phosphorylation, uridyl transfer, UDP-sugar recycling and the
    two alternative Pgm activities. Gal10 NAD is a bound epimerase cofactor, not a
    net substrate or mutarotase cofactor.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- assessment_id: causality
  area: evidence
  topic: Catalysis, inhibitory phosphorylation and experimental scope
  outcome: supported
  summary: The complete Gal10 functional paper supports dual activities and disruption/complementation;
    its polarimetric assay measures alpha-sugar equilibration, whereas the graph selects
    beta-to-alpha orientation. The complete structural paper distinguishes two domains
    and a modified construct; channeling is only proposed. Direct recombinant Pgm
    assays measure the selected 1P-to-6P direction. Partial historical Gal7 text supports
    substrate turnover with unresolved miniprint Methods.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All forty-two baseline edges remain with explicit chemical or evidential
    scope; six exact handoffs yield forty-eight final edges. Every one of the thirty-five
    native GO-CAM facts is replayed. Gal7 zinc and Pgm1 magnesium retain similarity
    evidence; Pgm2 metal rescue is tied to the historical major isozyme rather than
    exact reference-sequence equivalence.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Five original SGD-UniProt mapping pairs remain with current exact-entry
      locators. S288c reference identity is distinguished from native diploid Gal10,
      the M518I extended recombinant crystal construct, historical native Gal1/Gal7
      and tagged BY4741 Pgm1/Pgm2 preparations.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Six activities and seventeen material roles balance independently. Alpha-glucose
      6-phosphate dianion replaces the generic acid-form endpoint. Six material connections
      link mutarotation, phosphorylation, uridyl transfer, UDP-sugar recycling and
      the two alternative Pgm activities. Gal10 NAD is a bound epimerase cofactor,
      not a net substrate or mutarotase cofactor.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All forty-two baseline edges remain with explicit chemical or evidential
      scope; six exact handoffs yield forty-eight final edges. Every one of the thirty-five
      native GO-CAM facts is replayed. Gal7 zinc and Pgm1 magnesium retain similarity
      evidence; Pgm2 metal rescue is tied to the historical major isozyme rather than
      exact reference-sequence equivalence.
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
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Gal1 reports remain abstract-only. Gal7 historical strain, miniprint methods
    and discrepant mass/pH results are unresolved. Gal10 structure does not demonstrate
    channeling or native turnover. Activity-location assertions do not demonstrate
    compartment-specific flux; historical metal rescue does not establish universal
    native occupancy.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_YEAST-GALACT-METAB-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Gal1 reports remain abstract-only. Gal7 historical strain, miniprint methods and
  discrepant mass/pH results are unresolved. Gal10 structure does not demonstrate
  channeling or native turnover. Activity-location assertions do not demonstrate compartment-specific
  flux; historical metal rescue does not establish universal native occupancy.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 94 edges include 35
  balanced material roles, ten material connections and two inhibitory kinase links.
  Ten activities balance independently. Nine original mapping identities remain with
  refreshed locators. All 86 baseline edges have explicit dispositions. Source-native
  generic glycerol phosphate, selected sn3P chemistry, Gal10 anomer direction and
  specific experimental preparations retain separate scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
