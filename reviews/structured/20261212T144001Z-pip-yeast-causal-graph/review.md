# Scientific self-review of Saccharomyces cerevisiae phosphoinositide metabolism

- Review: 20261212T144001Z-pip-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T13:57:32Z
- Finished UTC: 2026-12-12T14:40:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

216 evidence-scoped yeast graph edges retain explicit positional chemistry, qualified catalysis and experimental limits.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d3b4059063ff076f2e8c79c75809eebbd5f7d086.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-242 | data/pathways/phosphatidylinositol-phosphate-biosynthesis.yaml | maintained | phosphatidylinositol phosphate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-242 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-242 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-242 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-242 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-242 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-242 | ========== 8251 passed, 3 skipped, 12 warnings in 2527.80s (0:42:07) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-242 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-242 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-242 | All nineteen original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch72/kgx | passed | True | gomodel:YeastPathways_PWY3O-242 | All 216 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-242 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-242.

Thirteen exact SGD-UniProt pairs identify S288c reference proteins. BJ2168 Pik1 fractions, SEY6210-derived Fab1 studies, W303-derived localization constructs, heterologous kinases and the Sac1-deleted MBP/six-His Inp52 construct retain distinct strain/preparation scopes. Human MTM1 methods and disease mutants are not transferred to yeast Ymr1.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-242.

Nineteen activities and82 material roles independently balance after four phosphoinositide ionic refinements. Fifty-nine retained chemical connections have exact shared material-role anchors. Variable lipid acyl groups cancel formally without selecting a single molecular species. Two unsupported imported Inp53/Sac1 PI35P2-to-PI3P activities and their23 dependent edges are quarantined; issued identifiers are not repurposed.

### Position-specific catalysis, conditional inhibition and localization

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-242.

Kinase genetic and biochemical sources support PI3P,PI4P,PI35P2 and PI45P2 synthesis with assay-specific scope. Inp52 isolated-domain HPLC explicitly identifies PI3P from PI35P2; the broader SAC-domain PI35P2-to-PI evidence does not establish the same first dephosphorylation for Inp53 or Sac1. Ymr1 deletion/recombinant and combined phosphatase genetics support PI3P turnover. Conditional protein locations and Fig4/Lsb6 metal evidence are separate from pathway flux.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-242.

Every239 baseline edge has a disposition;216 remain asserted. All222 native facts and123 biological individuals were inspected, with prior ten cytosolic omissions retained in provenance. Every current protein projection and final draft change was read. Nineteen activity identities, thirteen mappings, individual location/cofactor evidence grades and all retained connection anchors were checked.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-242.

The excluded Inp53/Sac1 routes lack inspected evidence of ordered first5-phosphate removal; valid aggregate PI35P2-to-PI turnover is not reassigned to their issued activity IDs. Inp51 retains native/reviewed assignment and primary-abstract context without a separately inspected purified assay. Inp52 detailed evidence comes from indexed primary web extraction; original figure pixels were unavailable and HPLC traces are reported as data not shown. Some older papers remain abstract-only. Complex association, predicted magnesium sites, cytosolic source assertions and tagged localization do not establish universal assembly, occupancy or common-compartment flux.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-242.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-242; UniProtKB:P34756; UniProtKB:P38994; UniProtKB:P32368; UniProtKB:P42837; UniProtKB:P47147; UniProtKB:P50942; UniProtKB:P42951; UniProtKB:P22543; UniProtKB:P40559; UniProtKB:Q12271; UniProtKB:Q08227; UniProtKB:P39104; UniProtKB:P37297; RHEA:12316; RHEA:12709; RHEA:13609; RHEA:14425; RHEA:19877; RHEA:22764; RHEA:32955; RHEA:55652; PMID:10224048; PMID:10625610; PMID:14528018; PMID:15798181; PMID:7989323; PMID:8288577; PMID:8385367; PMID:9811604; PMID:9624178; PMID:11116155; PMID:11792713; PMID:12361950; PMID:12686590; PMID:9763421; PMID:19037259; PMID:15169871; PMID:8194527; PMID:10900271; PMID:11094088; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Nineteen activities and82 material roles independently balance after four phosphoinositide ionic refinements. Fifty-nine retained chemical connections have exact shared material-role anchors. Variable lipid acyl groups cancel formally without selecting a single molecular species. Two unsupported imported Inp53/Sac1 PI35P2-to-PI3P activities and their23 dependent edges are quarantined; issued identifiers are not repurposed. |
| identity | gomodel:YeastPathways_PWY3O-242; UniProtKB:P34756; UniProtKB:P38994; UniProtKB:P32368; UniProtKB:P42837; UniProtKB:P47147; UniProtKB:P50942; UniProtKB:P42951; UniProtKB:P22543; UniProtKB:P40559; UniProtKB:Q12271; UniProtKB:Q08227; UniProtKB:P39104; UniProtKB:P37297; RHEA:12316; RHEA:12709; RHEA:13609; RHEA:14425; RHEA:19877; RHEA:22764; RHEA:32955; RHEA:55652; PMID:10224048; PMID:10625610; PMID:14528018; PMID:15798181; PMID:7989323; PMID:8288577; PMID:8385367; PMID:9811604; PMID:9624178; PMID:11116155; PMID:11792713; PMID:12361950; PMID:12686590; PMID:9763421; PMID:19037259; PMID:15169871; PMID:8194527; PMID:10900271; PMID:11094088; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Thirteen exact SGD-UniProt pairs identify S288c reference proteins. BJ2168 Pik1 fractions, SEY6210-derived Fab1 studies, W303-derived localization constructs, heterologous kinases and the Sac1-deleted MBP/six-His Inp52 construct retain distinct strain/preparation scopes. Human MTM1 methods and disease mutants are not transferred to yeast Ymr1. |
| primary | gomodel:YeastPathways_PWY3O-242; UniProtKB:P34756; UniProtKB:P38994; UniProtKB:P32368; UniProtKB:P42837; UniProtKB:P47147; UniProtKB:P50942; UniProtKB:P42951; UniProtKB:P22543; UniProtKB:P40559; UniProtKB:Q12271; UniProtKB:Q08227; UniProtKB:P39104; UniProtKB:P37297; RHEA:12316; RHEA:12709; RHEA:13609; RHEA:14425; RHEA:19877; RHEA:22764; RHEA:32955; RHEA:55652; PMID:10224048; PMID:10625610; PMID:14528018; PMID:15798181; PMID:7989323; PMID:8288577; PMID:8385367; PMID:9811604; PMID:9624178; PMID:11116155; PMID:11792713; PMID:12361950; PMID:12686590; PMID:9763421; PMID:19037259; PMID:15169871; PMID:8194527; PMID:10900271; PMID:11094088; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Kinase genetic and biochemical sources support PI3P,PI4P,PI35P2 and PI45P2 synthesis with assay-specific scope. Inp52 isolated-domain HPLC explicitly identifies PI3P from PI35P2; the broader SAC-domain PI35P2-to-PI evidence does not establish the same first dephosphorylation for Inp53 or Sac1. Ymr1 deletion/recombinant and combined phosphatase genetics support PI3P turnover. Conditional protein locations and Fig4/Lsb6 metal evidence are separate from pathway flux. |
| boundaries | gomodel:YeastPathways_PWY3O-242; UniProtKB:P34756; UniProtKB:P38994; UniProtKB:P32368; UniProtKB:P42837; UniProtKB:P47147; UniProtKB:P50942; UniProtKB:P42951; UniProtKB:P22543; UniProtKB:P40559; UniProtKB:Q12271; UniProtKB:Q08227; UniProtKB:P39104; UniProtKB:P37297; RHEA:12316; RHEA:12709; RHEA:13609; RHEA:14425; RHEA:19877; RHEA:22764; RHEA:32955; RHEA:55652; PMID:10224048; PMID:10625610; PMID:14528018; PMID:15798181; PMID:7989323; PMID:8288577; PMID:8385367; PMID:9811604; PMID:9624178; PMID:11116155; PMID:11792713; PMID:12361950; PMID:12686590; PMID:9763421; PMID:19037259; PMID:15169871; PMID:8194527; PMID:10900271; PMID:11094088; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The excluded Inp53/Sac1 routes lack inspected evidence of ordered first5-phosphate removal; valid aggregate PI35P2-to-PI turnover is not reassigned to their issued activity IDs. Inp51 retains native/reviewed assignment and primary-abstract context without a separately inspected purified assay. Inp52 detailed evidence comes from indexed primary web extraction; original figure pixels were unavailable and HPLC traces are reported as data not shown. Some older papers remain abstract-only. Complex association, predicted magnesium sites, cytosolic source assertions and tagged localization do not establish universal assembly, occupancy or common-compartment flux. |
| projection | data/pathways/phosphatidylinositol-phosphate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-242.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 216 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pip-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The excluded Inp53/Sac1 routes lack inspected evidence of ordered first5-phosphate removal; valid aggregate PI35P2-to-PI turnover is not reassigned to their issued activity IDs. Inp51 retains native/reviewed assignment and primary-abstract context without a separately inspected purified assay. Inp52 detailed evidence comes from indexed primary web extraction; original figure pixels were unavailable and HPLC traces are reported as data not shown. Some older papers remain abstract-only. Complex association, predicted magnesium sites, cytosolic source assertions and tagged localization do not establish universal assembly, occupancy or common-compartment flux.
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
review_id: 20261212T144001Z-pip-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae phosphoinositide metabolism
started_at: '2026-12-12T13:57:32Z'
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
summary: 216 evidence-scoped yeast graph edges retain explicit positional chemistry,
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
  - path: data/pathways/phosphatidylinositol-phosphate-biosynthesis.yaml
    sha256: 1786043197eb21b0a3af48dae5d862f7a6a4c610db53d4d2fa2aef161395df11
    role: target
  - path: research/causal_graphs/2026-12-10/pip-yeast-sources.json
    sha256: f170f78cf6d57632ceeed6229e3886ec5bf29363bb17ecf62f80522a4e257867
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-second-batch-authority-additions.json
    sha256: a814c9a4e1a1976e8222bc936e8daf8a1cf86fa27bdd5d7c82bb3e23ff211af3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-242
  path: data/pathways/phosphatidylinositol-phosphate-biosynthesis.yaml
  label: phosphatidylinositol phosphate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phosphatidylinositol-phosphate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-242
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2527.80s (0:42:07) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All nineteen original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch72/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch72/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 216 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-242; UniProtKB:P34756; UniProtKB:P38994;
    UniProtKB:P32368; UniProtKB:P42837; UniProtKB:P47147; UniProtKB:P50942; UniProtKB:P42951;
    UniProtKB:P22543; UniProtKB:P40559; UniProtKB:Q12271; UniProtKB:Q08227; UniProtKB:P39104;
    UniProtKB:P37297; RHEA:12316; RHEA:12709; RHEA:13609; RHEA:14425; RHEA:19877;
    RHEA:22764; RHEA:32955; RHEA:55652; PMID:10224048; PMID:10625610; PMID:14528018;
    PMID:15798181; PMID:7989323; PMID:8288577; PMID:8385367; PMID:9811604; PMID:9624178;
    PMID:11116155; PMID:11792713; PMID:12361950; PMID:12686590; PMID:9763421; PMID:19037259;
    PMID:15169871; PMID:8194527; PMID:10900271; PMID:11094088
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Nineteen activities and82 material roles independently balance after four
    phosphoinositide ionic refinements. Fifty-nine retained chemical connections have
    exact shared material-role anchors. Variable lipid acyl groups cancel formally
    without selecting a single molecular species. Two unsupported imported Inp53/Sac1
    PI35P2-to-PI3P activities and their23 dependent edges are quarantined; issued
    identifiers are not repurposed.
  accessed_at: '2026-12-12T14:40:01Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-242; UniProtKB:P34756; UniProtKB:P38994;
    UniProtKB:P32368; UniProtKB:P42837; UniProtKB:P47147; UniProtKB:P50942; UniProtKB:P42951;
    UniProtKB:P22543; UniProtKB:P40559; UniProtKB:Q12271; UniProtKB:Q08227; UniProtKB:P39104;
    UniProtKB:P37297; RHEA:12316; RHEA:12709; RHEA:13609; RHEA:14425; RHEA:19877;
    RHEA:22764; RHEA:32955; RHEA:55652; PMID:10224048; PMID:10625610; PMID:14528018;
    PMID:15798181; PMID:7989323; PMID:8288577; PMID:8385367; PMID:9811604; PMID:9624178;
    PMID:11116155; PMID:11792713; PMID:12361950; PMID:12686590; PMID:9763421; PMID:19037259;
    PMID:15169871; PMID:8194527; PMID:10900271; PMID:11094088
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Thirteen exact SGD-UniProt pairs identify S288c reference proteins. BJ2168
    Pik1 fractions, SEY6210-derived Fab1 studies, W303-derived localization constructs,
    heterologous kinases and the Sac1-deleted MBP/six-His Inp52 construct retain distinct
    strain/preparation scopes. Human MTM1 methods and disease mutants are not transferred
    to yeast Ymr1.
  accessed_at: '2026-12-12T14:40:01Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-242; UniProtKB:P34756; UniProtKB:P38994;
    UniProtKB:P32368; UniProtKB:P42837; UniProtKB:P47147; UniProtKB:P50942; UniProtKB:P42951;
    UniProtKB:P22543; UniProtKB:P40559; UniProtKB:Q12271; UniProtKB:Q08227; UniProtKB:P39104;
    UniProtKB:P37297; RHEA:12316; RHEA:12709; RHEA:13609; RHEA:14425; RHEA:19877;
    RHEA:22764; RHEA:32955; RHEA:55652; PMID:10224048; PMID:10625610; PMID:14528018;
    PMID:15798181; PMID:7989323; PMID:8288577; PMID:8385367; PMID:9811604; PMID:9624178;
    PMID:11116155; PMID:11792713; PMID:12361950; PMID:12686590; PMID:9763421; PMID:19037259;
    PMID:15169871; PMID:8194527; PMID:10900271; PMID:11094088
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Kinase genetic and biochemical sources support PI3P,PI4P,PI35P2 and PI45P2
    synthesis with assay-specific scope. Inp52 isolated-domain HPLC explicitly identifies
    PI3P from PI35P2; the broader SAC-domain PI35P2-to-PI evidence does not establish
    the same first dephosphorylation for Inp53 or Sac1. Ymr1 deletion/recombinant
    and combined phosphatase genetics support PI3P turnover. Conditional protein locations
    and Fig4/Lsb6 metal evidence are separate from pathway flux.
  accessed_at: '2026-12-12T14:40:01Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-242; UniProtKB:P34756; UniProtKB:P38994;
    UniProtKB:P32368; UniProtKB:P42837; UniProtKB:P47147; UniProtKB:P50942; UniProtKB:P42951;
    UniProtKB:P22543; UniProtKB:P40559; UniProtKB:Q12271; UniProtKB:Q08227; UniProtKB:P39104;
    UniProtKB:P37297; RHEA:12316; RHEA:12709; RHEA:13609; RHEA:14425; RHEA:19877;
    RHEA:22764; RHEA:32955; RHEA:55652; PMID:10224048; PMID:10625610; PMID:14528018;
    PMID:15798181; PMID:7989323; PMID:8288577; PMID:8385367; PMID:9811604; PMID:9624178;
    PMID:11116155; PMID:11792713; PMID:12361950; PMID:12686590; PMID:9763421; PMID:19037259;
    PMID:15169871; PMID:8194527; PMID:10900271; PMID:11094088
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The excluded Inp53/Sac1 routes lack inspected evidence of ordered first5-phosphate
    removal; valid aggregate PI35P2-to-PI turnover is not reassigned to their issued
    activity IDs. Inp51 retains native/reviewed assignment and primary-abstract context
    without a separately inspected purified assay. Inp52 detailed evidence comes from
    indexed primary web extraction; original figure pixels were unavailable and HPLC
    traces are reported as data not shown. Some older papers remain abstract-only.
    Complex association, predicted magnesium sites, cytosolic source assertions and
    tagged localization do not establish universal assembly, occupancy or common-compartment
    flux.
  accessed_at: '2026-12-12T14:40:01Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phosphatidylinositol-phosphate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-242.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T14:40:01Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 216 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pip-yeast-sources.json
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
  summary: Thirteen exact SGD-UniProt pairs identify S288c reference proteins. BJ2168
    Pik1 fractions, SEY6210-derived Fab1 studies, W303-derived localization constructs,
    heterologous kinases and the Sac1-deleted MBP/six-His Inp52 construct retain distinct
    strain/preparation scopes. Human MTM1 methods and disease mutants are not transferred
    to yeast Ymr1.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Nineteen activities and82 material roles independently balance after four
    phosphoinositide ionic refinements. Fifty-nine retained chemical connections have
    exact shared material-role anchors. Variable lipid acyl groups cancel formally
    without selecting a single molecular species. Two unsupported imported Inp53/Sac1
    PI35P2-to-PI3P activities and their23 dependent edges are quarantined; issued
    identifiers are not repurposed.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- assessment_id: causality
  area: evidence
  topic: Position-specific catalysis, conditional inhibition and localization
  outcome: supported
  summary: Kinase genetic and biochemical sources support PI3P,PI4P,PI35P2 and PI45P2
    synthesis with assay-specific scope. Inp52 isolated-domain HPLC explicitly identifies
    PI3P from PI35P2; the broader SAC-domain PI35P2-to-PI evidence does not establish
    the same first dephosphorylation for Inp53 or Sac1. Ymr1 deletion/recombinant
    and combined phosphatase genetics support PI3P turnover. Conditional protein locations
    and Fig4/Lsb6 metal evidence are separate from pathway flux.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: Every239 baseline edge has a disposition;216 remain asserted. All222 native
    facts and123 biological individuals were inspected, with prior ten cytosolic omissions
    retained in provenance. Every current protein projection and final draft change
    was read. Nineteen activity identities, thirteen mappings, individual location/cofactor
    evidence grades and all retained connection anchors were checked.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Thirteen exact SGD-UniProt pairs identify S288c reference proteins. BJ2168
      Pik1 fractions, SEY6210-derived Fab1 studies, W303-derived localization constructs,
      heterologous kinases and the Sac1-deleted MBP/six-His Inp52 construct retain
      distinct strain/preparation scopes. Human MTM1 methods and disease mutants are
      not transferred to yeast Ymr1.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Nineteen activities and82 material roles independently balance after four
      phosphoinositide ionic refinements. Fifty-nine retained chemical connections
      have exact shared material-role anchors. Variable lipid acyl groups cancel formally
      without selecting a single molecular species. Two unsupported imported Inp53/Sac1
      PI35P2-to-PI3P activities and their23 dependent edges are quarantined; issued
      identifiers are not repurposed.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Every239 baseline edge has a disposition;216 remain asserted. All222 native
      facts and123 biological individuals were inspected, with prior ten cytosolic
      omissions retained in provenance. Every current protein projection and final
      draft change was read. Nineteen activity identities, thirteen mappings, individual
      location/cofactor evidence grades and all retained connection anchors were checked.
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
  - gomodel:YeastPathways_PWY3O-242
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The excluded Inp53/Sac1 routes lack inspected evidence of ordered first5-phosphate
    removal; valid aggregate PI35P2-to-PI turnover is not reassigned to their issued
    activity IDs. Inp51 retains native/reviewed assignment and primary-abstract context
    without a separately inspected purified assay. Inp52 detailed evidence comes from
    indexed primary web extraction; original figure pixels were unavailable and HPLC
    traces are reported as data not shown. Some older papers remain abstract-only.
    Complex association, predicted magnesium sites, cytosolic source assertions and
    tagged localization do not establish universal assembly, occupancy or common-compartment
    flux.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-242
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The excluded Inp53/Sac1 routes lack inspected evidence of ordered first5-phosphate
  removal; valid aggregate PI35P2-to-PI turnover is not reassigned to their issued
  activity IDs. Inp51 retains native/reviewed assignment and primary-abstract context
  without a separately inspected purified assay. Inp52 detailed evidence comes from
  indexed primary web extraction; original figure pixels were unavailable and HPLC
  traces are reported as data not shown. Some older papers remain abstract-only. Complex
  association, predicted magnesium sites, cytosolic source assertions and tagged localization
  do not establish universal assembly, occupancy or common-compartment flux.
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
