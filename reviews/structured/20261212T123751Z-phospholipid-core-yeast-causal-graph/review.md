# Scientific self-review of Saccharomyces cerevisiae phospholipid biosynthesis

- Review: 20261212T123751Z-phospholipid-core-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T11:47:37Z
- Finished UTC: 2026-12-12T12:37:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

87 evidence-scoped edges connect balanced yeast phospholipid activities; experimental identity, conditional localization and source-access limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 93b6a65b2a96042e51118d2f07a85f08f7a55823.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | data/pathways/phospholipid-biosynthesis.yaml | maintained | phospholipid biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | All eleven original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch71/kgx | passed | True | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | All 87 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PHOSLIPSYN2-PWY-1.

Eight exact SGD-UniProt pairs identify reference proteins. Native Cho1 preparations, tagged Psd1/Psd2, X2180/D373-derived methyltransferase mutants, tagged Opi3 topology constructs, recombinant His-Gep4 and D273-10B mitochondrial cardiolipin assays retain distinct strain and preparation scopes.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PHOSLIPSYN2-PWY-1.

Nine activities and forty-two material roles balance independently after seven lipid-identity refinements, CDP-DAG deduplication and restoration of the final methylation proton product. Eight exact shared-intermediate connections have source participant locators checked independently. Crd1 uses CDP-DAG plus PG rather than the historically excluded two-PG bacterial equation.

### Catalysis, conditional regulation and localization

evidence: supported. Targets: gomodel:YeastPathways_PHOSLIPSYN2-PWY-1.

Primary Cho1 and Psd evidence supports PS/PE formation with conditional and disputed localization. Selective methyltransferase disruption and original activity tables support principal Cho2 first-step activity and weaker overlapping Opi3 first methylation. Gep4 purified wild-type/D45N assays and genetic epistasis support PGP dephosphorylation. Native cardiolipin assays and later gene-assignment evidence have separate scopes; magnesium dependence is preparation-specific.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PHOSLIPSYN2-PWY-1.

All eighty-nine baseline edges have explicit dispositions. Four Psd assertions are quarantined, and a balanced proton product plus Opi3 first-methylation enabling edge yield eighty-seven final edges. All seventy-four original GO-CAM facts are replayed, including twelve historical omissions. Eight mapping identities remain unchanged with refreshed locators. Shared evidence-list aliasing and a stale Crd1 source hash were corrected before native application.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PHOSLIPSYN2-PWY-1.

Psd2 calcium prediction, earlier Golgi assignment and Psd1 lipid-droplet residence are not reinstated. Psd1 ER evidence remains condition-specific and disputed. Opi3 topology is consistent with, but does not demonstrate, in-trans catalysis. Pgs1 and several Crd1/localization reports remain abstract-only. Gep4 assay-buffer ATP/magnesium do not establish obligatory substrates or metal occupancy. Original figure pixels were inspected only where explicitly recorded; PS transport machinery and physiological branch flux remain unresolved.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PHOSLIPSYN2-PWY-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1; UniProtKB:P53037; UniProtKB:P39006; UniProtKB:P05375; UniProtKB:P25578; UniProtKB:P38812; UniProtKB:Q07560; UniProtKB:P08456; UniProtKB:P05374; CHEBI:45360; RHEA:11164; RHEA:12593; RHEA:16913; RHEA:20828; RHEA:32735; RHEA:32739; RHEA:32931; RHEA:33751; PMID:6088519; PMID:20016005; PMID:22984266; PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739; PMID:3005242; PMID:2445736; PMID:9545322; PMID:9442089; PMID:9614098; PMID:9799363; PMID:2684666; PMID:31932304; PMID:20485265; PMID:2171667; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Nine activities and forty-two material roles balance independently after seven lipid-identity refinements, CDP-DAG deduplication and restoration of the final methylation proton product. Eight exact shared-intermediate connections have source participant locators checked independently. Crd1 uses CDP-DAG plus PG rather than the historically excluded two-PG bacterial equation. |
| identity | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1; UniProtKB:P53037; UniProtKB:P39006; UniProtKB:P05375; UniProtKB:P25578; UniProtKB:P38812; UniProtKB:Q07560; UniProtKB:P08456; UniProtKB:P05374; CHEBI:45360; RHEA:11164; RHEA:12593; RHEA:16913; RHEA:20828; RHEA:32735; RHEA:32739; RHEA:32931; RHEA:33751; PMID:6088519; PMID:20016005; PMID:22984266; PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739; PMID:3005242; PMID:2445736; PMID:9545322; PMID:9442089; PMID:9614098; PMID:9799363; PMID:2684666; PMID:31932304; PMID:20485265; PMID:2171667; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eight exact SGD-UniProt pairs identify reference proteins. Native Cho1 preparations, tagged Psd1/Psd2, X2180/D373-derived methyltransferase mutants, tagged Opi3 topology constructs, recombinant His-Gep4 and D273-10B mitochondrial cardiolipin assays retain distinct strain and preparation scopes. |
| primary | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1; UniProtKB:P53037; UniProtKB:P39006; UniProtKB:P05375; UniProtKB:P25578; UniProtKB:P38812; UniProtKB:Q07560; UniProtKB:P08456; UniProtKB:P05374; CHEBI:45360; RHEA:11164; RHEA:12593; RHEA:16913; RHEA:20828; RHEA:32735; RHEA:32739; RHEA:32931; RHEA:33751; PMID:6088519; PMID:20016005; PMID:22984266; PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739; PMID:3005242; PMID:2445736; PMID:9545322; PMID:9442089; PMID:9614098; PMID:9799363; PMID:2684666; PMID:31932304; PMID:20485265; PMID:2171667; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Primary Cho1 and Psd evidence supports PS/PE formation with conditional and disputed localization. Selective methyltransferase disruption and original activity tables support principal Cho2 first-step activity and weaker overlapping Opi3 first methylation. Gep4 purified wild-type/D45N assays and genetic epistasis support PGP dephosphorylation. Native cardiolipin assays and later gene-assignment evidence have separate scopes; magnesium dependence is preparation-specific. |
| boundaries | gomodel:YeastPathways_PHOSLIPSYN2-PWY-1; UniProtKB:P53037; UniProtKB:P39006; UniProtKB:P05375; UniProtKB:P25578; UniProtKB:P38812; UniProtKB:Q07560; UniProtKB:P08456; UniProtKB:P05374; CHEBI:45360; RHEA:11164; RHEA:12593; RHEA:16913; RHEA:20828; RHEA:32735; RHEA:32739; RHEA:32931; RHEA:33751; PMID:6088519; PMID:20016005; PMID:22984266; PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739; PMID:3005242; PMID:2445736; PMID:9545322; PMID:9442089; PMID:9614098; PMID:9799363; PMID:2684666; PMID:31932304; PMID:20485265; PMID:2171667; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Psd2 calcium prediction, earlier Golgi assignment and Psd1 lipid-droplet residence are not reinstated. Psd1 ER evidence remains condition-specific and disputed. Opi3 topology is consistent with, but does not demonstrate, in-trans catalysis. Pgs1 and several Crd1/localization reports remain abstract-only. Gep4 assay-buffer ATP/magnesium do not establish obligatory substrates or metal occupancy. Original figure pixels were inspected only where explicitly recorded; PS transport machinery and physiological branch flux remain unresolved. |
| projection | data/pathways/phospholipid-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PHOSLIPSYN2-PWY-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 87 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phospholipid-core-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Psd2 calcium prediction, earlier Golgi assignment and Psd1 lipid-droplet residence are not reinstated. Psd1 ER evidence remains condition-specific and disputed. Opi3 topology is consistent with, but does not demonstrate, in-trans catalysis. Pgs1 and several Crd1/localization reports remain abstract-only. Gep4 assay-buffer ATP/magnesium do not establish obligatory substrates or metal occupancy. Original figure pixels were inspected only where explicitly recorded; PS transport machinery and physiological branch flux remain unresolved.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 119 edges include 57 balanced material roles and ten exact material connections. Twelve activities balance independently; eleven original mapping identities retain refreshed locators. All 117 baseline edges have explicit dispositions. Four Psd assertions are quarantined. The final PC methylation proton, weaker Opi3 first-step activity and conditional Ept1 activation/inhibition are supported with distinct chemical and experimental scopes. Shared evidence-list aliases and stale source-hash locators were corrected before application.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T123751Z-phospholipid-core-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae phospholipid biosynthesis
started_at: '2026-12-12T11:47:37Z'
finished_at: '2026-12-12T12:37:51Z'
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
summary: 87 evidence-scoped edges connect balanced yeast phospholipid activities;
  experimental identity, conditional localization and source-access limits remain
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
  - path: data/pathways/phospholipid-biosynthesis.yaml
    sha256: 55c6abd7f6127b16d2188f73a6e7d299461fbc98e7e2a99456decf8cded75d0e
    role: target
  - path: research/causal_graphs/2026-12-10/phospholipid-core-yeast-sources.json
    sha256: ae6104d5258356029acff5bf6c9c3d19f4abb530458657f12916630b160b263c
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-first-batch-authority-additions.json
    sha256: fb345a73037ea53de714cf857127a45ee25556068fa04c2412257b94ac275777
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
  path: data/pathways/phospholipid-biosynthesis.yaml
  label: phospholipid biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phospholipid-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) ===========
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All eleven original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch71/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch71/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 87 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PHOSLIPSYN2-PWY-1; UniProtKB:P53037; UniProtKB:P39006;
    UniProtKB:P05375; UniProtKB:P25578; UniProtKB:P38812; UniProtKB:Q07560; UniProtKB:P08456;
    UniProtKB:P05374; CHEBI:45360; RHEA:11164; RHEA:12593; RHEA:16913; RHEA:20828;
    RHEA:32735; RHEA:32739; RHEA:32931; RHEA:33751; PMID:6088519; PMID:20016005; PMID:22984266;
    PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739;
    PMID:3005242; PMID:2445736; PMID:9545322; PMID:9442089; PMID:9614098; PMID:9799363;
    PMID:2684666; PMID:31932304; PMID:20485265; PMID:2171667
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Nine activities and forty-two material roles balance independently after
    seven lipid-identity refinements, CDP-DAG deduplication and restoration of the
    final methylation proton product. Eight exact shared-intermediate connections
    have source participant locators checked independently. Crd1 uses CDP-DAG plus
    PG rather than the historically excluded two-PG bacterial equation.
  accessed_at: '2026-12-12T12:37:51Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PHOSLIPSYN2-PWY-1; UniProtKB:P53037; UniProtKB:P39006;
    UniProtKB:P05375; UniProtKB:P25578; UniProtKB:P38812; UniProtKB:Q07560; UniProtKB:P08456;
    UniProtKB:P05374; CHEBI:45360; RHEA:11164; RHEA:12593; RHEA:16913; RHEA:20828;
    RHEA:32735; RHEA:32739; RHEA:32931; RHEA:33751; PMID:6088519; PMID:20016005; PMID:22984266;
    PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739;
    PMID:3005242; PMID:2445736; PMID:9545322; PMID:9442089; PMID:9614098; PMID:9799363;
    PMID:2684666; PMID:31932304; PMID:20485265; PMID:2171667
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eight exact SGD-UniProt pairs identify reference proteins. Native Cho1
    preparations, tagged Psd1/Psd2, X2180/D373-derived methyltransferase mutants,
    tagged Opi3 topology constructs, recombinant His-Gep4 and D273-10B mitochondrial
    cardiolipin assays retain distinct strain and preparation scopes.
  accessed_at: '2026-12-12T12:37:51Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PHOSLIPSYN2-PWY-1; UniProtKB:P53037; UniProtKB:P39006;
    UniProtKB:P05375; UniProtKB:P25578; UniProtKB:P38812; UniProtKB:Q07560; UniProtKB:P08456;
    UniProtKB:P05374; CHEBI:45360; RHEA:11164; RHEA:12593; RHEA:16913; RHEA:20828;
    RHEA:32735; RHEA:32739; RHEA:32931; RHEA:33751; PMID:6088519; PMID:20016005; PMID:22984266;
    PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739;
    PMID:3005242; PMID:2445736; PMID:9545322; PMID:9442089; PMID:9614098; PMID:9799363;
    PMID:2684666; PMID:31932304; PMID:20485265; PMID:2171667
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Primary Cho1 and Psd evidence supports PS/PE formation with conditional
    and disputed localization. Selective methyltransferase disruption and original
    activity tables support principal Cho2 first-step activity and weaker overlapping
    Opi3 first methylation. Gep4 purified wild-type/D45N assays and genetic epistasis
    support PGP dephosphorylation. Native cardiolipin assays and later gene-assignment
    evidence have separate scopes; magnesium dependence is preparation-specific.
  accessed_at: '2026-12-12T12:37:51Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PHOSLIPSYN2-PWY-1; UniProtKB:P53037; UniProtKB:P39006;
    UniProtKB:P05375; UniProtKB:P25578; UniProtKB:P38812; UniProtKB:Q07560; UniProtKB:P08456;
    UniProtKB:P05374; CHEBI:45360; RHEA:11164; RHEA:12593; RHEA:16913; RHEA:20828;
    RHEA:32735; RHEA:32739; RHEA:32931; RHEA:33751; PMID:6088519; PMID:20016005; PMID:22984266;
    PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739;
    PMID:3005242; PMID:2445736; PMID:9545322; PMID:9442089; PMID:9614098; PMID:9799363;
    PMID:2684666; PMID:31932304; PMID:20485265; PMID:2171667
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Psd2 calcium prediction, earlier Golgi assignment and Psd1 lipid-droplet
    residence are not reinstated. Psd1 ER evidence remains condition-specific and
    disputed. Opi3 topology is consistent with, but does not demonstrate, in-trans
    catalysis. Pgs1 and several Crd1/localization reports remain abstract-only. Gep4
    assay-buffer ATP/magnesium do not establish obligatory substrates or metal occupancy.
    Original figure pixels were inspected only where explicitly recorded; PS transport
    machinery and physiological branch flux remain unresolved.
  accessed_at: '2026-12-12T12:37:51Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phospholipid-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PHOSLIPSYN2-PWY-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T12:37:51Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 87 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phospholipid-core-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T12:37:51Z'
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
  summary: Eight exact SGD-UniProt pairs identify reference proteins. Native Cho1
    preparations, tagged Psd1/Psd2, X2180/D373-derived methyltransferase mutants,
    tagged Opi3 topology constructs, recombinant His-Gep4 and D273-10B mitochondrial
    cardiolipin assays retain distinct strain and preparation scopes.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Nine activities and forty-two material roles balance independently after
    seven lipid-identity refinements, CDP-DAG deduplication and restoration of the
    final methylation proton product. Eight exact shared-intermediate connections
    have source participant locators checked independently. Crd1 uses CDP-DAG plus
    PG rather than the historically excluded two-PG bacterial equation.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- assessment_id: causality
  area: evidence
  topic: Catalysis, conditional regulation and localization
  outcome: supported
  summary: Primary Cho1 and Psd evidence supports PS/PE formation with conditional
    and disputed localization. Selective methyltransferase disruption and original
    activity tables support principal Cho2 first-step activity and weaker overlapping
    Opi3 first methylation. Gep4 purified wild-type/D45N assays and genetic epistasis
    support PGP dephosphorylation. Native cardiolipin assays and later gene-assignment
    evidence have separate scopes; magnesium dependence is preparation-specific.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All eighty-nine baseline edges have explicit dispositions. Four Psd assertions
    are quarantined, and a balanced proton product plus Opi3 first-methylation enabling
    edge yield eighty-seven final edges. All seventy-four original GO-CAM facts are
    replayed, including twelve historical omissions. Eight mapping identities remain
    unchanged with refreshed locators. Shared evidence-list aliasing and a stale Crd1
    source hash were corrected before native application.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Eight exact SGD-UniProt pairs identify reference proteins. Native Cho1
      preparations, tagged Psd1/Psd2, X2180/D373-derived methyltransferase mutants,
      tagged Opi3 topology constructs, recombinant His-Gep4 and D273-10B mitochondrial
      cardiolipin assays retain distinct strain and preparation scopes.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Nine activities and forty-two material roles balance independently after
      seven lipid-identity refinements, CDP-DAG deduplication and restoration of the
      final methylation proton product. Eight exact shared-intermediate connections
      have source participant locators checked independently. Crd1 uses CDP-DAG plus
      PG rather than the historically excluded two-PG bacterial equation.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All eighty-nine baseline edges have explicit dispositions. Four Psd assertions
      are quarantined, and a balanced proton product plus Opi3 first-methylation enabling
      edge yield eighty-seven final edges. All seventy-four original GO-CAM facts
      are replayed, including twelve historical omissions. Eight mapping identities
      remain unchanged with refreshed locators. Shared evidence-list aliasing and
      a stale Crd1 source hash were corrected before native application.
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
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Psd2 calcium prediction, earlier Golgi assignment and Psd1 lipid-droplet
    residence are not reinstated. Psd1 ER evidence remains condition-specific and
    disputed. Opi3 topology is consistent with, but does not demonstrate, in-trans
    catalysis. Pgs1 and several Crd1/localization reports remain abstract-only. Gep4
    assay-buffer ATP/magnesium do not establish obligatory substrates or metal occupancy.
    Original figure pixels were inspected only where explicitly recorded; PS transport
    machinery and physiological branch flux remain unresolved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PHOSLIPSYN2-PWY-1
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Psd2 calcium prediction, earlier Golgi assignment and Psd1 lipid-droplet residence
  are not reinstated. Psd1 ER evidence remains condition-specific and disputed. Opi3
  topology is consistent with, but does not demonstrate, in-trans catalysis. Pgs1
  and several Crd1/localization reports remain abstract-only. Gep4 assay-buffer ATP/magnesium
  do not establish obligatory substrates or metal occupancy. Original figure pixels
  were inspected only where explicitly recorded; PS transport machinery and physiological
  branch flux remain unresolved.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 119 edges include
  57 balanced material roles and ten exact material connections. Twelve activities
  balance independently; eleven original mapping identities retain refreshed locators.
  All 117 baseline edges have explicit dispositions. Four Psd assertions are quarantined.
  The final PC methylation proton, weaker Opi3 first-step activity and conditional
  Ept1 activation/inhibition are supported with distinct chemical and experimental
  scopes. Shared evidence-list aliases and stale source-hash locators were corrected
  before application.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
