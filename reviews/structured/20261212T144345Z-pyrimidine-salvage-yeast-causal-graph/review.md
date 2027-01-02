# Scientific self-review of Saccharomyces cerevisiae pyrimidine ribonucleotide salvage

- Review: 20261212T144345Z-pyrimidine-salvage-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T13:57:41Z
- Finished UTC: 2026-12-12T14:43:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

96 evidence-scoped edges preserve ten balanced formal activities and seven connections, while the GTP-specific yeast catalyst and disputed Ura6 CMP assignment remain unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d3b4059063ff076f2e8c79c75809eebbd5f7d086.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-RNT-SALV | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml | maintained | salvage pathways of pyrimidine ribonucleotides |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | ========== 8251 passed, 3 skipped, 12 warnings in 2527.80s (0:42:07) =========== |
| just lint | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | All eleven original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch74/kgx | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | All 96 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Seven exact SGD-UniProt mappings identify S288c references. FL100-derived Urk1/Urh1/Cdd1 genetics and crude extracts, thrombin-cleaved pET28a Cdd1 in BL21(DE3) CodonPlus, historical Fur1 initiation and competing Ura6 preparations retain distinct scope. Tetrameric Cdd1 is separated from engineered dimers and human comparative models.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Ten formal activities and 45 material roles independently balance; Fur1 uses the reverse Rhea synthesis direction and diphosphate(3-). Seven chemical connections express exact intermediates. The new ATP-dependent Urk1 activity has a separate Rhea identity; the original GTP-labelled activity and its chemical assertions remain auditable without an unqualified Urk1 catalyst edge.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Original 1999 and 2002 papers support ATP-dependent Urk1 phosphorylation, alternative cytidine routes, Urh1 hydrolysis and substrate competition in specified extracts. The Cdd1 structural paper directly supports zinc-containing tetrameric recombinant protein and separate cytidine deaminase activity. The Fur1 abstract supports gene-specific extract activity with historical initiation limits. Ura6 CMP activity has conflicting reports, explicitly retained as a scientific gap.

### Source and graph coverage

completeness: unknown. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

All 82 baseline edges have dispositions: 81 retained and one unsupported GTP-specific catalyst assignment quarantined, with 15 additions yielding 96 edges. All 67 native facts and biological individuals, current protein projections, complete baseline and final draft changes were inspected. Seven mapping identities retain exact refreshed source locators. Chemical balance does not close the two catalyst-specific evidence gaps.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The original GTP-dependent cytidine kinase lacks a validated yeast catalyst in inspected evidence; ATP assay support does not establish GTP usage. Ura6 CMP specificity remains disputed and full competing Methods were unavailable. Cdd1 original figure pixels and Fur1 full Methods were unavailable. Similarity-derived Fur1 magnesium and GTP annotations are not direct experiments; assay inhibition is not a physiological concentration threshold.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### gtp-cytidine-catalyst: GTP-dependent cytidine kinase has no validated catalyst

major / open / confirmed; issue key: pyrimidine-salvage-20261212-gtp-cytidine-catalyst.

The issued native CYTIDINEKIN-RXN explicitly consumes GTP. Current Urk1 annotation and inspected primary assays support ATP; the original catalyst edge is quarantined and a separate ATP activity added. No GTP-specific turnover experiment or alternative yeast catalyst has been inspected.

### ura6-cmp-specificity: Ura6 CMP substrate specificity remains disputed

major / open / confirmed; issue key: pyrimidine-salvage-20261212-ura6-cmp-specificity.

The 1992 primary abstract supports CMP/AMP phosphorylation, whereas the current reviewed caution records contrary 1990 and 1993 experiments. The exact competing preparations, substrate controls and full kinetic Methods have not been recovered; balanced CMP chemistry does not settle enzyme assignment.

## Recommended Actions And Acceptance Checks

### resolve-gtp-cytidine-catalyst

Inspect direct donor-specific yeast cytidine kinase experiments or exact source correction history. Preserve issued reaction identities while resolving or retiring the unsupported pathway role through native history.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

### resolve-ura6-cmp-specificity

Recover and compare the original competing Ura6 substrate-specificity experiments, including preparation identity and CMP versus dCMP distinctions, and update the assignment only to the supported scope.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515; UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562; RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674; RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780; PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Ten formal activities and 45 material roles independently balance; Fur1 uses the reverse Rhea synthesis direction and diphosphate(3-). Seven chemical connections express exact intermediates. The new ATP-dependent Urk1 activity has a separate Rhea identity; the original GTP-labelled activity and its chemical assertions remain auditable without an unqualified Urk1 catalyst edge. |
| identity | gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515; UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562; RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674; RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780; PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Seven exact SGD-UniProt mappings identify S288c references. FL100-derived Urk1/Urh1/Cdd1 genetics and crude extracts, thrombin-cleaved pET28a Cdd1 in BL21(DE3) CodonPlus, historical Fur1 initiation and competing Ura6 preparations retain distinct scope. Tetrameric Cdd1 is separated from engineered dimers and human comparative models. |
| primary | gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515; UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562; RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674; RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780; PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Original 1999 and 2002 papers support ATP-dependent Urk1 phosphorylation, alternative cytidine routes, Urh1 hydrolysis and substrate competition in specified extracts. The Cdd1 structural paper directly supports zinc-containing tetrameric recombinant protein and separate cytidine deaminase activity. The Fur1 abstract supports gene-specific extract activity with historical initiation limits. Ura6 CMP activity has conflicting reports, explicitly retained as a scientific gap. |
| boundaries | gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515; UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562; RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674; RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780; PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The original GTP-dependent cytidine kinase lacks a validated yeast catalyst in inspected evidence; ATP assay support does not establish GTP usage. Ura6 CMP specificity remains disputed and full competing Methods were unavailable. Cdd1 original figure pixels and Fur1 full Methods were unavailable. Similarity-derived Fur1 magnesium and GTP annotations are not direct experiments; assay inhibition is not a physiological concentration threshold. |
| projection | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml; pages/records/gomodel_YeastPathways_YEAST-RNT-SALV.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 96 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-salvage-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The original GTP-dependent cytidine kinase lacks a validated yeast catalyst in inspected evidence; ATP assay support does not establish GTP usage. Ura6 CMP specificity remains disputed and full competing Methods were unavailable. Cdd1 original figure pixels and Fur1 full Methods were unavailable. Similarity-derived Fur1 magnesium and GTP annotations are not direct experiments; assay inhibition is not a physiological concentration threshold.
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
review_id: 20261212T144345Z-pyrimidine-salvage-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae pyrimidine ribonucleotide
  salvage
started_at: '2026-12-12T13:57:41Z'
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
verdict: needs_curation
scientific_review: true
summary: 96 evidence-scoped edges preserve ten balanced formal activities and seven
  connections, while the GTP-specific yeast catalyst and disputed Ura6 CMP assignment
  remain unresolved.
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
  - path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    sha256: c3027d4f648bf621d6cc4fcd301e4e89ba2211eb76b2ee2265e443e1437b4f81
    role: target
  - path: research/causal_graphs/2026-12-10/pyrimidine-salvage-yeast-sources.json
    sha256: 3a7500ec6e9eca16138bf164baf437fdf1d1d4042a3df6bf14c06795aec80e9a
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-fourth-batch-authority-additions.json
    sha256: a63870092d79d4c10dcb0ecffffcb6bbdea84173682deda432d376e7af163ec9
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_YEAST-RNT-SALV
  path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
  label: salvage pathways of pyrimidine ribonucleotides
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2527.80s (0:42:07) ===========
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All eleven original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch74/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch74/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 96 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515;
    UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562;
    RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674;
    RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780;
    PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Ten formal activities and 45 material roles independently balance; Fur1
    uses the reverse Rhea synthesis direction and diphosphate(3-). Seven chemical
    connections express exact intermediates. The new ATP-dependent Urk1 activity has
    a separate Rhea identity; the original GTP-labelled activity and its chemical
    assertions remain auditable without an unqualified Urk1 catalyst edge.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515;
    UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562;
    RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674;
    RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780;
    PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Seven exact SGD-UniProt mappings identify S288c references. FL100-derived
    Urk1/Urh1/Cdd1 genetics and crude extracts, thrombin-cleaved pET28a Cdd1 in BL21(DE3)
    CodonPlus, historical Fur1 initiation and competing Ura6 preparations retain distinct
    scope. Tetrameric Cdd1 is separated from engineered dimers and human comparative
    models.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515;
    UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562;
    RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674;
    RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780;
    PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Original 1999 and 2002 papers support ATP-dependent Urk1 phosphorylation,
    alternative cytidine routes, Urh1 hydrolysis and substrate competition in specified
    extracts. The Cdd1 structural paper directly supports zinc-containing tetrameric
    recombinant protein and separate cytidine deaminase activity. The Fur1 abstract
    supports gene-specific extract activity with historical initiation limits. Ura6
    CMP activity has conflicting reports, explicitly retained as a scientific gap.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515;
    UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562;
    RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674;
    RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780;
    PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The original GTP-dependent cytidine kinase lacks a validated yeast catalyst
    in inspected evidence; ATP assay support does not establish GTP usage. Ura6 CMP
    specificity remains disputed and full competing Methods were unavailable. Cdd1
    original figure pixels and Fur1 full Methods were unavailable. Similarity-derived
    Fur1 magnesium and GTP annotations are not direct experiments; assay inhibition
    is not a physiological concentration threshold.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml; pages/records/gomodel_YeastPathways_YEAST-RNT-SALV.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 96 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-salvage-yeast-sources.json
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
  summary: Seven exact SGD-UniProt mappings identify S288c references. FL100-derived
    Urk1/Urh1/Cdd1 genetics and crude extracts, thrombin-cleaved pET28a Cdd1 in BL21(DE3)
    CodonPlus, historical Fur1 initiation and competing Ura6 preparations retain distinct
    scope. Tetrameric Cdd1 is separated from engineered dimers and human comparative
    models.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Ten formal activities and 45 material roles independently balance; Fur1
    uses the reverse Rhea synthesis direction and diphosphate(3-). Seven chemical
    connections express exact intermediates. The new ATP-dependent Urk1 activity has
    a separate Rhea identity; the original GTP-labelled activity and its chemical
    assertions remain auditable without an unqualified Urk1 catalyst edge.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Original 1999 and 2002 papers support ATP-dependent Urk1 phosphorylation,
    alternative cytidine routes, Urh1 hydrolysis and substrate competition in specified
    extracts. The Cdd1 structural paper directly supports zinc-containing tetrameric
    recombinant protein and separate cytidine deaminase activity. The Fur1 abstract
    supports gene-specific extract activity with historical initiation limits. Ura6
    CMP activity has conflicting reports, explicitly retained as a scientific gap.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: 'All 82 baseline edges have dispositions: 81 retained and one unsupported
    GTP-specific catalyst assignment quarantined, with 15 additions yielding 96 edges.
    All 67 native facts and biological individuals, current protein projections, complete
    baseline and final draft changes were inspected. Seven mapping identities retain
    exact refreshed source locators. Chemical balance does not close the two catalyst-specific
    evidence gaps.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Seven exact SGD-UniProt mappings identify S288c references. FL100-derived
      Urk1/Urh1/Cdd1 genetics and crude extracts, thrombin-cleaved pET28a Cdd1 in
      BL21(DE3) CodonPlus, historical Fur1 initiation and competing Ura6 preparations
      retain distinct scope. Tetrameric Cdd1 is separated from engineered dimers and
      human comparative models.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Ten formal activities and 45 material roles independently balance; Fur1
      uses the reverse Rhea synthesis direction and diphosphate(3-). Seven chemical
      connections express exact intermediates. The new ATP-dependent Urk1 activity
      has a separate Rhea identity; the original GTP-labelled activity and its chemical
      assertions remain auditable without an unqualified Urk1 catalyst edge.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'All 82 baseline edges have dispositions: 81 retained and one unsupported
      GTP-specific catalyst assignment quarantined, with 15 additions yielding 96
      edges. All 67 native facts and biological individuals, current protein projections,
      complete baseline and final draft changes were inspected. Seven mapping identities
      retain exact refreshed source locators. Chemical balance does not close the
      two catalyst-specific evidence gaps.'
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
  - gomodel:YeastPathways_YEAST-RNT-SALV
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The original GTP-dependent cytidine kinase lacks a validated yeast catalyst
    in inspected evidence; ATP assay support does not establish GTP usage. Ura6 CMP
    specificity remains disputed and full competing Methods were unavailable. Cdd1
    original figure pixels and Fur1 full Methods were unavailable. Similarity-derived
    Fur1 magnesium and GTP annotations are not direct experiments; assay inhibition
    is not a physiological concentration threshold.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - projection
findings:
- finding_id: gtp-cytidine-catalyst
  issue_key: pyrimidine-salvage-20261212-gtp-cytidine-catalyst
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: GTP-dependent cytidine kinase has no validated catalyst
  description: The issued native CYTIDINEKIN-RXN explicitly consumes GTP. Current
    Urk1 annotation and inspected primary assays support ATP; the original catalyst
    edge is quarantined and a separate ATP activity added. No GTP-specific turnover
    experiment or alternative yeast catalyst has been inspected.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Formal reaction balance, gene identity and generic annotations
    do not establish substrate- and donor-specific enzymology.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
- finding_id: ura6-cmp-specificity
  issue_key: pyrimidine-salvage-20261212-ura6-cmp-specificity
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Ura6 CMP substrate specificity remains disputed
  description: The 1992 primary abstract supports CMP/AMP phosphorylation, whereas
    the current reviewed caution records contrary 1990 and 1993 experiments. The exact
    competing preparations, substrate controls and full kinetic Methods have not been
    recovered; balanced CMP chemistry does not settle enzyme assignment.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Formal reaction balance, gene identity and generic annotations
    do not establish substrate- and donor-specific enzymology.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
actions:
- action_id: resolve-gtp-cytidine-catalyst
  description: Inspect direct donor-specific yeast cytidine kinase experiments or
    exact source correction history. Preserve issued reaction identities while resolving
    or retiring the unsupported pathway role through native history.
  finding_ids:
  - gtp-cytidine-catalyst
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, preparation, donor and substrate identity, product
    detection and controls.
  - Write only evidence-backed changes through native curation/history; regenerate,
    validate and save a successor scientific assessment.
- action_id: resolve-ura6-cmp-specificity
  description: Recover and compare the original competing Ura6 substrate-specificity
    experiments, including preparation identity and CMP versus dCMP distinctions,
    and update the assignment only to the supported scope.
  finding_ids:
  - ura6-cmp-specificity
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, preparation, donor and substrate identity, product
    detection and controls.
  - Write only evidence-backed changes through native curation/history; regenerate,
    validate and save a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- The original GTP-dependent cytidine kinase lacks a validated yeast catalyst in inspected
  evidence; ATP assay support does not establish GTP usage. Ura6 CMP specificity remains
  disputed and full competing Methods were unavailable. Cdd1 original figure pixels
  and Fur1 full Methods were unavailable. Similarity-derived Fur1 magnesium and GTP
  annotations are not direct experiments; assay inhibition is not a physiological
  concentration threshold.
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
native_verdict: evidence_limited
```
