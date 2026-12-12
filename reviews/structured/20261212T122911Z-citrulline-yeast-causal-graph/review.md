# Scientific self-review of Saccharomyces cerevisiae citrulline biosynthesis

- Review: 20261212T122911Z-citrulline-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T11:46:58Z
- Finished UTC: 2026-12-12T12:29:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

29 evidence-scoped edges connect balanced carbamoyl-phosphate synthesis and citrulline formation, with complex membership and native localization supported within explicit source and strain limits.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 93b6a65b2a96042e51118d2f07a85f08f7a55823.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_CITRUL-BIO2-PWY | data/pathways/citrulline-biosynthesis.yaml | maintained | citrulline biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_CITRUL-BIO2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_CITRUL-BIO2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_CITRUL-BIO2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_CITRUL-BIO2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_CITRUL-BIO2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_CITRUL-BIO2-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_CITRUL-BIO2-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_CITRUL-BIO2-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_CITRUL-BIO2-PWY | All six original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch66/kgx | passed | True | gomodel:YeastPathways_CITRUL-BIO2-PWY | All 29 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_CITRUL-BIO2-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_CITRUL-BIO2-PWY.

Three original SGD-UniProt mapping pairs remain. CPA1 and CPA2 are subunits of the carbamoyl-phosphate synthetase complex, not two independent whole-reaction catalysts. Current S288c reference identities are distinguished from Sigma1278b-isogenic native diploids used for fractionation and recombinant ARG3/CAR1 constructs. The unrecovered historical CPX-579 snapshot is not claimed re-read.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_CITRUL-BIO2-PWY.

Two activities and fourteen material roles balance independently. The glutamine-dependent whole-complex reaction uses two ATP and yields two ADP and two protons. Ornithine carbamoyltransferase yields the additional proton required by its ionic equation. One explicit carbamoyl-phosphate handoff connects the two reactions. Comparison ammonium-dependent CPS and glutaminase equations are not introduced as independently observed native pathway steps.

### Catalysis and localization within source and experimental scope

evidence: supported. Targets: gomodel:YeastPathways_CITRUL-BIO2-PWY.

The complete 1977 localization paper supports cytosolic/nonmitochondrial CPS and OTCase activity in specified native diploids by fractionation and stepwise disruption. Soluble fractions are not pure. The 1978 and 1996 abstracts distinguish CPA1 glutamine handling and CPA2 synthesis within the heterodimer, with CPA1 stimulation under ammonium conditions retained as a bounded observation. The 2003 full text was read through an institutional PDF web extraction, while the graph cites its independently retained abstract for general OTCase function. Its agmatine assays, fusion experiments, homology model and mutation-specific kinetics are not generalized into native regulatory or elementary mechanism edges.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_CITRUL-BIO2-PWY.

All twenty-eight baseline edges have explicit dispositions and remain with source/evidence corrections; the new material connection yields twenty-nine edges. All twenty original native GO-CAM facts are replayed. Two auxiliary-model component facts retain their exact pathway-import evidence closure. Existing complex membership and localization claims use inspected replacement evidence rather than the unavailable old CPX hash.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_CITRUL-BIO2-PWY.

Several subunit-function and localization studies remain abstract-only. Reviewed CPA2 divalent-metal binding is inference-based and does not establish eight occupied metal ions per native complex. The primary localization preparations are not S288c and do not establish exclusive localization in every condition. No enzyme channeling, universal assembly or added elementary step is inferred. Elsevier XML metadata-only responses are excluded as full experimental evidence.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_CITRUL-BIO2-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_CITRUL-BIO2-PWY; gomodel:YeastPathways_ARGSYNBSUB-PWY; UniProtKB:P07258; UniProtKB:P03965; UniProtKB:P05150; RHEA:18633; RHEA:19513; PMID:200419; PMID:206535; PMID:8626695; PMID:12679340; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Two activities and fourteen material roles balance independently. The glutamine-dependent whole-complex reaction uses two ATP and yields two ADP and two protons. Ornithine carbamoyltransferase yields the additional proton required by its ionic equation. One explicit carbamoyl-phosphate handoff connects the two reactions. Comparison ammonium-dependent CPS and glutaminase equations are not introduced as independently observed native pathway steps. |
| identity | gomodel:YeastPathways_CITRUL-BIO2-PWY; gomodel:YeastPathways_ARGSYNBSUB-PWY; UniProtKB:P07258; UniProtKB:P03965; UniProtKB:P05150; RHEA:18633; RHEA:19513; PMID:200419; PMID:206535; PMID:8626695; PMID:12679340; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three original SGD-UniProt mapping pairs remain. CPA1 and CPA2 are subunits of the carbamoyl-phosphate synthetase complex, not two independent whole-reaction catalysts. Current S288c reference identities are distinguished from Sigma1278b-isogenic native diploids used for fractionation and recombinant ARG3/CAR1 constructs. The unrecovered historical CPX-579 snapshot is not claimed re-read. |
| primary | gomodel:YeastPathways_CITRUL-BIO2-PWY; gomodel:YeastPathways_ARGSYNBSUB-PWY; UniProtKB:P07258; UniProtKB:P03965; UniProtKB:P05150; RHEA:18633; RHEA:19513; PMID:200419; PMID:206535; PMID:8626695; PMID:12679340; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete 1977 localization paper supports cytosolic/nonmitochondrial CPS and OTCase activity in specified native diploids by fractionation and stepwise disruption. Soluble fractions are not pure. The 1978 and 1996 abstracts distinguish CPA1 glutamine handling and CPA2 synthesis within the heterodimer, with CPA1 stimulation under ammonium conditions retained as a bounded observation. The 2003 full text was read through an institutional PDF web extraction, while the graph cites its independently retained abstract for general OTCase function. Its agmatine assays, fusion experiments, homology model and mutation-specific kinetics are not generalized into native regulatory or elementary mechanism edges. |
| boundaries | gomodel:YeastPathways_CITRUL-BIO2-PWY; gomodel:YeastPathways_ARGSYNBSUB-PWY; UniProtKB:P07258; UniProtKB:P03965; UniProtKB:P05150; RHEA:18633; RHEA:19513; PMID:200419; PMID:206535; PMID:8626695; PMID:12679340; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Several subunit-function and localization studies remain abstract-only. Reviewed CPA2 divalent-metal binding is inference-based and does not establish eight occupied metal ions per native complex. The primary localization preparations are not S288c and do not establish exclusive localization in every condition. No enzyme channeling, universal assembly or added elementary step is inferred. Elsevier XML metadata-only responses are excluded as full experimental evidence. |
| projection | data/pathways/citrulline-biosynthesis.yaml; pages/records/gomodel_YeastPathways_CITRUL-BIO2-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 29 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/citrulline-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Several subunit-function and localization studies remain abstract-only. Reviewed CPA2 divalent-metal binding is inference-based and does not establish eight occupied metal ions per native complex. The primary localization preparations are not S288c and do not establish exclusive localization in every condition. No enzyme channeling, universal assembly or added elementary step is inferred. Elsevier XML metadata-only responses are excluded as full experimental evidence.
- No quantitative physiological pathway flux, obligatory channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 56 edges include 24 material roles and three material handoffs. Five modeled activities balance independently, and all six original mapping pairs remain. All 53 baseline edges have explicit dispositions. Exact source import assertions, strain-specific primary localization, generic phosphatase chemistry and substrate-specific experiments retain their separate scopes. The INM2 L-1/D-3 assignment remains an explicit evidence finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T122911Z-citrulline-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae citrulline biosynthesis
started_at: '2026-12-12T11:46:58Z'
finished_at: '2026-12-12T12:29:11Z'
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
summary: 29 evidence-scoped edges connect balanced carbamoyl-phosphate synthesis and
  citrulline formation, with complex membership and native localization supported
  within explicit source and strain limits.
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
  - path: data/pathways/citrulline-biosynthesis.yaml
    sha256: f373a5648a4d8bcb464c960db57380b7637914005666fd67ae8a488f01063c18
    role: target
  - path: research/causal_graphs/2026-12-10/citrulline-yeast-sources.json
    sha256: 192ff7e48e8510ccceaa9c38117f27fabf79154e770662549a97f66a71f4f887
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-sixth-batch-authority-additions.json
    sha256: 8b07ca074d7c6a96d829d592c0f30233d993f5a794d01b2a0e558ed9ce95fe33
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-citrulline-inositol-evidence-scope-correction.json
    sha256: 436b71d000af08adb0a0970715fd80e0ab4c9cf3c4feffa490d8958c586e20c9
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_CITRUL-BIO2-PWY
  path: data/pathways/citrulline-biosynthesis.yaml
  label: citrulline biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/citrulline-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) ===========
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All six original mapping pairs preserved; all unrelated parsed export rows
    preserved.
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch66/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch66/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 29 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_CITRUL-BIO2-PWY; gomodel:YeastPathways_ARGSYNBSUB-PWY;
    UniProtKB:P07258; UniProtKB:P03965; UniProtKB:P05150; RHEA:18633; RHEA:19513;
    PMID:200419; PMID:206535; PMID:8626695; PMID:12679340
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Two activities and fourteen material roles balance independently. The glutamine-dependent
    whole-complex reaction uses two ATP and yields two ADP and two protons. Ornithine
    carbamoyltransferase yields the additional proton required by its ionic equation.
    One explicit carbamoyl-phosphate handoff connects the two reactions. Comparison
    ammonium-dependent CPS and glutaminase equations are not introduced as independently
    observed native pathway steps.
  accessed_at: '2026-12-12T12:29:11Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_CITRUL-BIO2-PWY; gomodel:YeastPathways_ARGSYNBSUB-PWY;
    UniProtKB:P07258; UniProtKB:P03965; UniProtKB:P05150; RHEA:18633; RHEA:19513;
    PMID:200419; PMID:206535; PMID:8626695; PMID:12679340
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three original SGD-UniProt mapping pairs remain. CPA1 and CPA2 are subunits
    of the carbamoyl-phosphate synthetase complex, not two independent whole-reaction
    catalysts. Current S288c reference identities are distinguished from Sigma1278b-isogenic
    native diploids used for fractionation and recombinant ARG3/CAR1 constructs. The
    unrecovered historical CPX-579 snapshot is not claimed re-read.
  accessed_at: '2026-12-12T12:29:11Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_CITRUL-BIO2-PWY; gomodel:YeastPathways_ARGSYNBSUB-PWY;
    UniProtKB:P07258; UniProtKB:P03965; UniProtKB:P05150; RHEA:18633; RHEA:19513;
    PMID:200419; PMID:206535; PMID:8626695; PMID:12679340
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete 1977 localization paper supports cytosolic/nonmitochondrial
    CPS and OTCase activity in specified native diploids by fractionation and stepwise
    disruption. Soluble fractions are not pure. The 1978 and 1996 abstracts distinguish
    CPA1 glutamine handling and CPA2 synthesis within the heterodimer, with CPA1 stimulation
    under ammonium conditions retained as a bounded observation. The 2003 full text
    was read through an institutional PDF web extraction, while the graph cites its
    independently retained abstract for general OTCase function. Its agmatine assays,
    fusion experiments, homology model and mutation-specific kinetics are not generalized
    into native regulatory or elementary mechanism edges.
  accessed_at: '2026-12-12T12:29:11Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_CITRUL-BIO2-PWY; gomodel:YeastPathways_ARGSYNBSUB-PWY;
    UniProtKB:P07258; UniProtKB:P03965; UniProtKB:P05150; RHEA:18633; RHEA:19513;
    PMID:200419; PMID:206535; PMID:8626695; PMID:12679340
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Several subunit-function and localization studies remain abstract-only.
    Reviewed CPA2 divalent-metal binding is inference-based and does not establish
    eight occupied metal ions per native complex. The primary localization preparations
    are not S288c and do not establish exclusive localization in every condition.
    No enzyme channeling, universal assembly or added elementary step is inferred.
    Elsevier XML metadata-only responses are excluded as full experimental evidence.
  accessed_at: '2026-12-12T12:29:11Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/citrulline-biosynthesis.yaml; pages/records/gomodel_YeastPathways_CITRUL-BIO2-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T12:29:11Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 29 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/citrulline-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T12:29:11Z'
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
  summary: Three original SGD-UniProt mapping pairs remain. CPA1 and CPA2 are subunits
    of the carbamoyl-phosphate synthetase complex, not two independent whole-reaction
    catalysts. Current S288c reference identities are distinguished from Sigma1278b-isogenic
    native diploids used for fractionation and recombinant ARG3/CAR1 constructs. The
    unrecovered historical CPX-579 snapshot is not claimed re-read.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Two activities and fourteen material roles balance independently. The glutamine-dependent
    whole-complex reaction uses two ATP and yields two ADP and two protons. Ornithine
    carbamoyltransferase yields the additional proton required by its ionic equation.
    One explicit carbamoyl-phosphate handoff connects the two reactions. Comparison
    ammonium-dependent CPS and glutaminase equations are not introduced as independently
    observed native pathway steps.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- assessment_id: causality
  area: evidence
  topic: Catalysis and localization within source and experimental scope
  outcome: supported
  summary: The complete 1977 localization paper supports cytosolic/nonmitochondrial
    CPS and OTCase activity in specified native diploids by fractionation and stepwise
    disruption. Soluble fractions are not pure. The 1978 and 1996 abstracts distinguish
    CPA1 glutamine handling and CPA2 synthesis within the heterodimer, with CPA1 stimulation
    under ammonium conditions retained as a bounded observation. The 2003 full text
    was read through an institutional PDF web extraction, while the graph cites its
    independently retained abstract for general OTCase function. Its agmatine assays,
    fusion experiments, homology model and mutation-specific kinetics are not generalized
    into native regulatory or elementary mechanism edges.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All twenty-eight baseline edges have explicit dispositions and remain with
    source/evidence corrections; the new material connection yields twenty-nine edges.
    All twenty original native GO-CAM facts are replayed. Two auxiliary-model component
    facts retain their exact pathway-import evidence closure. Existing complex membership
    and localization claims use inspected replacement evidence rather than the unavailable
    old CPX hash.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Three original SGD-UniProt mapping pairs remain. CPA1 and CPA2 are subunits
      of the carbamoyl-phosphate synthetase complex, not two independent whole-reaction
      catalysts. Current S288c reference identities are distinguished from Sigma1278b-isogenic
      native diploids used for fractionation and recombinant ARG3/CAR1 constructs.
      The unrecovered historical CPX-579 snapshot is not claimed re-read.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two activities and fourteen material roles balance independently. The glutamine-dependent
      whole-complex reaction uses two ATP and yields two ADP and two protons. Ornithine
      carbamoyltransferase yields the additional proton required by its ionic equation.
      One explicit carbamoyl-phosphate handoff connects the two reactions. Comparison
      ammonium-dependent CPS and glutaminase equations are not introduced as independently
      observed native pathway steps.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All twenty-eight baseline edges have explicit dispositions and remain with
      source/evidence corrections; the new material connection yields twenty-nine
      edges. All twenty original native GO-CAM facts are replayed. Two auxiliary-model
      component facts retain their exact pathway-import evidence closure. Existing
      complex membership and localization claims use inspected replacement evidence
      rather than the unavailable old CPX hash.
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
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Several subunit-function and localization studies remain abstract-only.
    Reviewed CPA2 divalent-metal binding is inference-based and does not establish
    eight occupied metal ions per native complex. The primary localization preparations
    are not S288c and do not establish exclusive localization in every condition.
    No enzyme channeling, universal assembly or added elementary step is inferred.
    Elsevier XML metadata-only responses are excluded as full experimental evidence.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_CITRUL-BIO2-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Several subunit-function and localization studies remain abstract-only. Reviewed
  CPA2 divalent-metal binding is inference-based and does not establish eight occupied
  metal ions per native complex. The primary localization preparations are not S288c
  and do not establish exclusive localization in every condition. No enzyme channeling,
  universal assembly or added elementary step is inferred. Elsevier XML metadata-only
  responses are excluded as full experimental evidence.
- No quantitative physiological pathway flux, obligatory channeling, universal native
  metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 56 edges include 24
  material roles and three material handoffs. Five modeled activities balance independently,
  and all six original mapping pairs remain. All 53 baseline edges have explicit dispositions.
  Exact source import assertions, strain-specific primary localization, generic phosphatase
  chemistry and substrate-specific experiments retain their separate scopes. The INM2
  L-1/D-3 assignment remains an explicit evidence finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
