# Scientific self-review of Saccharomyces cerevisiae inositol-phosphate metabolism

- Review: 20261212T144001Z-inositol-phosphate-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T13:57:29Z
- Finished UTC: 2026-12-12T14:40:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

149 evidence-scoped yeast graph edges retain explicit positional chemistry, qualified catalysis and experimental limits.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d3b4059063ff076f2e8c79c75809eebbd5f7d086.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-402 | data/pathways/inositol-phosphate-biosynthesis.yaml | maintained | inositol phosphate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-402 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-402 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-402 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-402 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-402 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-402 | ========== 8251 passed, 3 skipped, 12 warnings in 2527.80s (0:42:07) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-402 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-402 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-402 | All nineteen original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch72/kgx | passed | True | gomodel:YeastPathways_PWY3O-402 | All 149 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-402 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-402.

Six exact SGD-UniProt pairs identify S288c reference proteins. Tagged partial Plc1 preparations, recombinant Ipk1, unspecified older kinase constructs, supplied recombinant Ddp1 and isolated Vip1 domains retain separate experimental identities. Vip1 residues536–1107 expressed through an insect-cell system are not native full-length yeast protein.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-402.

Seventeen activities have81 material roles. Fifteen exact ionic equations independently balance; two PP-InsP4 transformations retain unresolved positional/ionic classes without a false complete balance. Sixteen chemical connections distinguish the Arg82 branches, IP6 formation and kinase/phosphatase cycles. Ddp1 1-IP7,5-IP7 and both IP8 hydrolysis products are separately represented.

### Position-specific catalysis, conditional inhibition and localization

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-402.

Ddp1 primary HPLC/kinetic analysis supports both IP7 substrates and preferential but nonexclusive IP8 5-position removal, with partial chromatographic resolution explicitly retained. Vip1 isolated-domain NMR and activity assays support1-IP7-to-IP6 and IP8-to-5-IP7 hydrolysis. Added orthophosphate inhibits the assayed phosphatase domain. Plc1 calcium dependence is preparation- and substrate-dependent; Ddp1 side-substrate metal assays do not establish IP7-specific occupancy.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-402.

All117 baseline edges retain explicit dispositions, with32 additional edges yielding149. Thirteen Rhea-matched activities and two exact GO-definition reactions have balanced selected ionic chemistry; two generic PP-InsP4 branches remain bounded. Every native biological individual/fact, current protein projection, baseline and final draft change was read. Six mapping identities remain unchanged with refreshed source locators.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-402.

PP-InsP4 isomer identity and the exact older Arg82/Kcs1 preparations remain unresolved. Most older kinase and Plc1 sources are abstract-only. Ddp1 original figure pixels were not inspected and its supplied construct is unspecified. Vip1 2020 and2025 constructs/pH differ; neither establishes full-length in-vivo flux. Source caption/body discrepancies, human DIPP comparisons and fission-yeast phenotypes are kept separate. Formal protonation and phosphate inhibition do not prove physiological phosphate-control strength.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-402.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-402; UniProtKB:Q12494; UniProtKB:Q06667; UniProtKB:Q99321; UniProtKB:P07250; UniProtKB:Q06685; PMID:32303658; PMID:11311242; PMID:10827188; RHEA:79724; UniProtKB:P32383; PMID:17050532; RHEA:10276; RHEA:11020; RHEA:11856; RHEA:12793; RHEA:17717; RHEA:20313; RHEA:22384; RHEA:33179; RHEA:37459; RHEA:37467; RHEA:79699; RHEA:79723; GO:0000825; GO:0000827; GO:0052846; RHEA:22385; PMID:10085096; PMID:10419486; PMID:10960485; PMID:15944147; PMID:17412958; PMID:31175919; PMID:8395015; PMID:39966396; PMID:33893105; PMID:24021644; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Seventeen activities have81 material roles. Fifteen exact ionic equations independently balance; two PP-InsP4 transformations retain unresolved positional/ionic classes without a false complete balance. Sixteen chemical connections distinguish the Arg82 branches, IP6 formation and kinase/phosphatase cycles. Ddp1 1-IP7,5-IP7 and both IP8 hydrolysis products are separately represented. |
| identity | gomodel:YeastPathways_PWY3O-402; UniProtKB:Q12494; UniProtKB:Q06667; UniProtKB:Q99321; UniProtKB:P07250; UniProtKB:Q06685; PMID:32303658; PMID:11311242; PMID:10827188; RHEA:79724; UniProtKB:P32383; PMID:17050532; RHEA:10276; RHEA:11020; RHEA:11856; RHEA:12793; RHEA:17717; RHEA:20313; RHEA:22384; RHEA:33179; RHEA:37459; RHEA:37467; RHEA:79699; RHEA:79723; GO:0000825; GO:0000827; GO:0052846; RHEA:22385; PMID:10085096; PMID:10419486; PMID:10960485; PMID:15944147; PMID:17412958; PMID:31175919; PMID:8395015; PMID:39966396; PMID:33893105; PMID:24021644; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Six exact SGD-UniProt pairs identify S288c reference proteins. Tagged partial Plc1 preparations, recombinant Ipk1, unspecified older kinase constructs, supplied recombinant Ddp1 and isolated Vip1 domains retain separate experimental identities. Vip1 residues536–1107 expressed through an insect-cell system are not native full-length yeast protein. |
| primary | gomodel:YeastPathways_PWY3O-402; UniProtKB:Q12494; UniProtKB:Q06667; UniProtKB:Q99321; UniProtKB:P07250; UniProtKB:Q06685; PMID:32303658; PMID:11311242; PMID:10827188; RHEA:79724; UniProtKB:P32383; PMID:17050532; RHEA:10276; RHEA:11020; RHEA:11856; RHEA:12793; RHEA:17717; RHEA:20313; RHEA:22384; RHEA:33179; RHEA:37459; RHEA:37467; RHEA:79699; RHEA:79723; GO:0000825; GO:0000827; GO:0052846; RHEA:22385; PMID:10085096; PMID:10419486; PMID:10960485; PMID:15944147; PMID:17412958; PMID:31175919; PMID:8395015; PMID:39966396; PMID:33893105; PMID:24021644; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Ddp1 primary HPLC/kinetic analysis supports both IP7 substrates and preferential but nonexclusive IP8 5-position removal, with partial chromatographic resolution explicitly retained. Vip1 isolated-domain NMR and activity assays support1-IP7-to-IP6 and IP8-to-5-IP7 hydrolysis. Added orthophosphate inhibits the assayed phosphatase domain. Plc1 calcium dependence is preparation- and substrate-dependent; Ddp1 side-substrate metal assays do not establish IP7-specific occupancy. |
| boundaries | gomodel:YeastPathways_PWY3O-402; UniProtKB:Q12494; UniProtKB:Q06667; UniProtKB:Q99321; UniProtKB:P07250; UniProtKB:Q06685; PMID:32303658; PMID:11311242; PMID:10827188; RHEA:79724; UniProtKB:P32383; PMID:17050532; RHEA:10276; RHEA:11020; RHEA:11856; RHEA:12793; RHEA:17717; RHEA:20313; RHEA:22384; RHEA:33179; RHEA:37459; RHEA:37467; RHEA:79699; RHEA:79723; GO:0000825; GO:0000827; GO:0052846; RHEA:22385; PMID:10085096; PMID:10419486; PMID:10960485; PMID:15944147; PMID:17412958; PMID:31175919; PMID:8395015; PMID:39966396; PMID:33893105; PMID:24021644; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | PP-InsP4 isomer identity and the exact older Arg82/Kcs1 preparations remain unresolved. Most older kinase and Plc1 sources are abstract-only. Ddp1 original figure pixels were not inspected and its supplied construct is unspecified. Vip1 2020 and2025 constructs/pH differ; neither establishes full-length in-vivo flux. Source caption/body discrepancies, human DIPP comparisons and fission-yeast phenotypes are kept separate. Formal protonation and phosphate inhibition do not prove physiological phosphate-control strength. |
| projection | data/pathways/inositol-phosphate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-402.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 149 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/inositol-phosphate-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PP-InsP4 isomer identity and the exact older Arg82/Kcs1 preparations remain unresolved. Most older kinase and Plc1 sources are abstract-only. Ddp1 original figure pixels were not inspected and its supplied construct is unspecified. Vip1 2020 and2025 constructs/pH differ; neither establishes full-length in-vivo flux. Source caption/body discrepancies, human DIPP comparisons and fission-yeast phenotypes are kept separate. Formal protonation and phosphate inhibition do not prove physiological phosphate-control strength.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their365 edges include163 material roles and75 verified chemical connections. Thirty-four activities independently balance; two PP-InsP4 class-level transformations do not claim full ionic balance. Nineteen mapping identities retain refreshed locators. All356 baseline edges have explicit dispositions;23 unsupported Inp53/Sac1 dependent edges are quarantined. Ddp1 positional preference, Vip1 domain-specific hydrolysis/inhibition and Inp52 product identity retain exact preparation and source-access limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T144001Z-inositol-phosphate-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae inositol-phosphate metabolism
started_at: '2026-12-12T13:57:29Z'
finished_at: '2026-12-12T14:40:01Z'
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
summary: 149 evidence-scoped yeast graph edges retain explicit positional chemistry,
  qualified catalysis and experimental limits.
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
  - path: data/pathways/inositol-phosphate-biosynthesis.yaml
    sha256: 05e9a81abdeea1be52088924f6afb98c7ef523260fc6ce932e93b4d7d1a4a9fe
    role: target
  - path: research/causal_graphs/2026-12-10/inositol-phosphate-yeast-sources.json
    sha256: 3c11d68c91f0f8afb7951e7bef083e715be68cb30ab61cb99b786bd43150be70
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-second-batch-authority-additions.json
    sha256: a814c9a4e1a1976e8222bc936e8daf8a1cf86fa27bdd5d7c82bb3e23ff211af3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-402
  path: data/pathways/inositol-phosphate-biosynthesis.yaml
  label: inositol phosphate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inositol-phosphate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-402
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2527.80s (0:42:07) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All nineteen original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch72/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch72/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 149 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-402; UniProtKB:Q12494; UniProtKB:Q06667;
    UniProtKB:Q99321; UniProtKB:P07250; UniProtKB:Q06685; PMID:32303658; PMID:11311242;
    PMID:10827188; RHEA:79724; UniProtKB:P32383; PMID:17050532; RHEA:10276; RHEA:11020;
    RHEA:11856; RHEA:12793; RHEA:17717; RHEA:20313; RHEA:22384; RHEA:33179; RHEA:37459;
    RHEA:37467; RHEA:79699; RHEA:79723; GO:0000825; GO:0000827; GO:0052846; RHEA:22385;
    PMID:10085096; PMID:10419486; PMID:10960485; PMID:15944147; PMID:17412958; PMID:31175919;
    PMID:8395015; PMID:39966396; PMID:33893105; PMID:24021644
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Seventeen activities have81 material roles. Fifteen exact ionic equations
    independently balance; two PP-InsP4 transformations retain unresolved positional/ionic
    classes without a false complete balance. Sixteen chemical connections distinguish
    the Arg82 branches, IP6 formation and kinase/phosphatase cycles. Ddp1 1-IP7,5-IP7
    and both IP8 hydrolysis products are separately represented.
  accessed_at: '2026-12-12T14:40:01Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-402; UniProtKB:Q12494; UniProtKB:Q06667;
    UniProtKB:Q99321; UniProtKB:P07250; UniProtKB:Q06685; PMID:32303658; PMID:11311242;
    PMID:10827188; RHEA:79724; UniProtKB:P32383; PMID:17050532; RHEA:10276; RHEA:11020;
    RHEA:11856; RHEA:12793; RHEA:17717; RHEA:20313; RHEA:22384; RHEA:33179; RHEA:37459;
    RHEA:37467; RHEA:79699; RHEA:79723; GO:0000825; GO:0000827; GO:0052846; RHEA:22385;
    PMID:10085096; PMID:10419486; PMID:10960485; PMID:15944147; PMID:17412958; PMID:31175919;
    PMID:8395015; PMID:39966396; PMID:33893105; PMID:24021644
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Six exact SGD-UniProt pairs identify S288c reference proteins. Tagged partial
    Plc1 preparations, recombinant Ipk1, unspecified older kinase constructs, supplied
    recombinant Ddp1 and isolated Vip1 domains retain separate experimental identities.
    Vip1 residues536–1107 expressed through an insect-cell system are not native full-length
    yeast protein.
  accessed_at: '2026-12-12T14:40:01Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-402; UniProtKB:Q12494; UniProtKB:Q06667;
    UniProtKB:Q99321; UniProtKB:P07250; UniProtKB:Q06685; PMID:32303658; PMID:11311242;
    PMID:10827188; RHEA:79724; UniProtKB:P32383; PMID:17050532; RHEA:10276; RHEA:11020;
    RHEA:11856; RHEA:12793; RHEA:17717; RHEA:20313; RHEA:22384; RHEA:33179; RHEA:37459;
    RHEA:37467; RHEA:79699; RHEA:79723; GO:0000825; GO:0000827; GO:0052846; RHEA:22385;
    PMID:10085096; PMID:10419486; PMID:10960485; PMID:15944147; PMID:17412958; PMID:31175919;
    PMID:8395015; PMID:39966396; PMID:33893105; PMID:24021644
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Ddp1 primary HPLC/kinetic analysis supports both IP7 substrates and preferential
    but nonexclusive IP8 5-position removal, with partial chromatographic resolution
    explicitly retained. Vip1 isolated-domain NMR and activity assays support1-IP7-to-IP6
    and IP8-to-5-IP7 hydrolysis. Added orthophosphate inhibits the assayed phosphatase
    domain. Plc1 calcium dependence is preparation- and substrate-dependent; Ddp1
    side-substrate metal assays do not establish IP7-specific occupancy.
  accessed_at: '2026-12-12T14:40:01Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-402; UniProtKB:Q12494; UniProtKB:Q06667;
    UniProtKB:Q99321; UniProtKB:P07250; UniProtKB:Q06685; PMID:32303658; PMID:11311242;
    PMID:10827188; RHEA:79724; UniProtKB:P32383; PMID:17050532; RHEA:10276; RHEA:11020;
    RHEA:11856; RHEA:12793; RHEA:17717; RHEA:20313; RHEA:22384; RHEA:33179; RHEA:37459;
    RHEA:37467; RHEA:79699; RHEA:79723; GO:0000825; GO:0000827; GO:0052846; RHEA:22385;
    PMID:10085096; PMID:10419486; PMID:10960485; PMID:15944147; PMID:17412958; PMID:31175919;
    PMID:8395015; PMID:39966396; PMID:33893105; PMID:24021644
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: PP-InsP4 isomer identity and the exact older Arg82/Kcs1 preparations remain
    unresolved. Most older kinase and Plc1 sources are abstract-only. Ddp1 original
    figure pixels were not inspected and its supplied construct is unspecified. Vip1
    2020 and2025 constructs/pH differ; neither establishes full-length in-vivo flux.
    Source caption/body discrepancies, human DIPP comparisons and fission-yeast phenotypes
    are kept separate. Formal protonation and phosphate inhibition do not prove physiological
    phosphate-control strength.
  accessed_at: '2026-12-12T14:40:01Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/inositol-phosphate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-402.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T14:40:01Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 149 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/inositol-phosphate-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T14:40:01Z'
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
  summary: Six exact SGD-UniProt pairs identify S288c reference proteins. Tagged partial
    Plc1 preparations, recombinant Ipk1, unspecified older kinase constructs, supplied
    recombinant Ddp1 and isolated Vip1 domains retain separate experimental identities.
    Vip1 residues536–1107 expressed through an insect-cell system are not native full-length
    yeast protein.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Seventeen activities have81 material roles. Fifteen exact ionic equations
    independently balance; two PP-InsP4 transformations retain unresolved positional/ionic
    classes without a false complete balance. Sixteen chemical connections distinguish
    the Arg82 branches, IP6 formation and kinase/phosphatase cycles. Ddp1 1-IP7,5-IP7
    and both IP8 hydrolysis products are separately represented.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- assessment_id: causality
  area: evidence
  topic: Position-specific catalysis, conditional inhibition and localization
  outcome: supported
  summary: Ddp1 primary HPLC/kinetic analysis supports both IP7 substrates and preferential
    but nonexclusive IP8 5-position removal, with partial chromatographic resolution
    explicitly retained. Vip1 isolated-domain NMR and activity assays support1-IP7-to-IP6
    and IP8-to-5-IP7 hydrolysis. Added orthophosphate inhibits the assayed phosphatase
    domain. Plc1 calcium dependence is preparation- and substrate-dependent; Ddp1
    side-substrate metal assays do not establish IP7-specific occupancy.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All117 baseline edges retain explicit dispositions, with32 additional edges
    yielding149. Thirteen Rhea-matched activities and two exact GO-definition reactions
    have balanced selected ionic chemistry; two generic PP-InsP4 branches remain bounded.
    Every native biological individual/fact, current protein projection, baseline
    and final draft change was read. Six mapping identities remain unchanged with
    refreshed source locators.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Six exact SGD-UniProt pairs identify S288c reference proteins. Tagged partial
      Plc1 preparations, recombinant Ipk1, unspecified older kinase constructs, supplied
      recombinant Ddp1 and isolated Vip1 domains retain separate experimental identities.
      Vip1 residues536–1107 expressed through an insect-cell system are not native
      full-length yeast protein.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Seventeen activities have81 material roles. Fifteen exact ionic equations
      independently balance; two PP-InsP4 transformations retain unresolved positional/ionic
      classes without a false complete balance. Sixteen chemical connections distinguish
      the Arg82 branches, IP6 formation and kinase/phosphatase cycles. Ddp1 1-IP7,5-IP7
      and both IP8 hydrolysis products are separately represented.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All117 baseline edges retain explicit dispositions, with32 additional edges
      yielding149. Thirteen Rhea-matched activities and two exact GO-definition reactions
      have balanced selected ionic chemistry; two generic PP-InsP4 branches remain
      bounded. Every native biological individual/fact, current protein projection,
      baseline and final draft change was read. Six mapping identities remain unchanged
      with refreshed source locators.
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
  - gomodel:YeastPathways_PWY3O-402
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: PP-InsP4 isomer identity and the exact older Arg82/Kcs1 preparations remain
    unresolved. Most older kinase and Plc1 sources are abstract-only. Ddp1 original
    figure pixels were not inspected and its supplied construct is unspecified. Vip1
    2020 and2025 constructs/pH differ; neither establishes full-length in-vivo flux.
    Source caption/body discrepancies, human DIPP comparisons and fission-yeast phenotypes
    are kept separate. Formal protonation and phosphate inhibition do not prove physiological
    phosphate-control strength.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-402
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- PP-InsP4 isomer identity and the exact older Arg82/Kcs1 preparations remain unresolved.
  Most older kinase and Plc1 sources are abstract-only. Ddp1 original figure pixels
  were not inspected and its supplied construct is unspecified. Vip1 2020 and2025
  constructs/pH differ; neither establishes full-length in-vivo flux. Source caption/body
  discrepancies, human DIPP comparisons and fission-yeast phenotypes are kept separate.
  Formal protonation and phosphate inhibition do not prove physiological phosphate-control
  strength.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their365 edges include163
  material roles and75 verified chemical connections. Thirty-four activities independently
  balance; two PP-InsP4 class-level transformations do not claim full ionic balance.
  Nineteen mapping identities retain refreshed locators. All356 baseline edges have
  explicit dispositions;23 unsupported Inp53/Sac1 dependent edges are quarantined.
  Ddp1 positional preference, Vip1 domain-specific hydrolysis/inhibition and Inp52
  product identity retain exact preparation and source-access limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
