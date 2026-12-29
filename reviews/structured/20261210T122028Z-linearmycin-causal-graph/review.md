# Linearmycin: source-scoped LnyI contribution and product evidence

- Review: 20261210T122028Z-linearmycin-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T11:40:38Z
- Finished UTC: 2026-12-10T12:20:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The four retained edges support LnyI-dependent production and the three chemically assigned linearmycins within the tested Streptomyces sp. Mg1 system. They do not establish every PKS reaction or individual-subunit necessity.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base beb8ed6432ecfbc931b13b23f33b9642799c037d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MIBiG:BGC0002072 | data/pathways/linearmycin-biosynthetic-gene-cluster.yaml | maintained | linearmycin A and related metabolites biosynthetic gene cluster |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MIBiG:BGC0002072 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MIBiG:BGC0002072 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MIBiG:BGC0002072 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MIBiG:BGC0002072 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MIBiG:BGC0002072 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MIBiG:BGC0002072 | ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) =========== |
| just lint | passed | True | MIBiG:BGC0002072 | All checks passed. |
| just render-pages | passed | True | MIBiG:BGC0002072 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MIBiG:BGC0002072 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx | passed | True | MIBiG:BGC0002072 | All 4 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MIBiG:BGC0002072 | No whitespace errors. |

## Scientific And Domain Assessments

### Locus and product scope

identity: supported. Targets: MIBiG:BGC0002072.

The exact source protein and three chemically assigned metabolites are retained; all nine PKSs are not inferred to have independently measured essential roles.

### Deletion and complementation

evidence: supported. Targets: MIBiG:BGC0002072.

LnyI enables production in the stated deletion/complementation construct. The graph does not claim purified acyltransferase turnover or use a combined B/C peak as separate identification.

### Reaction-sequence coverage

graph: unknown. Targets: MIBiG:BGC0002072.

The four-edge contribution/product graph is supported, but module-specific elementary reactions remain unresolved in the inspected evidence.

### Native and generated agreement

representation: supported. Targets: MIBiG:BGC0002072.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary | PMID:28919037; DOI:10.1016/j.chembiol.2017.08.008; Original author PDF, Results and Methods; original Fig1, Fig2A, TableS1 and TableS3 visually checked; SHA256 eb5cd244b7769a401558cb61a2e3b024de363209ea082e8012a13663678ef23a | supports | Deletion and attB complementation with lnyI plus its upstream region support a contribution to production. MS/NMR assigns products; the combined B/C chromatographic peak alone does not distinguish them. |
| identity | MIBiG:BGC0002072; NCBIProtein:AKL64828.1; Complete active MIBiG entry3 and GenBank protein XML; sequence345aa, CP011664.1:1076160..1077197; ChEBI255 rows202459/202416/210490 | supports | The exact Mg1 LnyI source and product formulas are verified. MIBiG module and boundary limitations remain visible; a duplicate C product does not add a fourth metabolite. |
| context | PMID:42435068; DOI:10.1021/acssynbio.6c00274; PMC13505331 full XML, lny CRISPRi Results and Methods; no original figure or supplement inspection | supports | Later CRISPRi results distinguish modest single-target effects from combined repression. They do not establish universal individual-PKS necessity. |
| projection | data/pathways/linearmycin-biosynthetic-gene-cluster.yaml; pages/records/MIBiG_BGC0002072.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 4 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/linearmycin-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Four supported genetic/output edges do not reconstruct the complete PKS reaction sequence.
- Native source boundary and completeness label are retained as source metadata, not newly verified full-locus completeness.
- No isolated LnyI catalysis, substrate specificity, whole-protein sequence identity of a construct or physical metabolite channeling is established.
- The newer2026 CRISPRi study was inspected as context: its operon-wide perturbation does not prove each PKS protein individually necessary.
- Source publication receipts remain separate from scientific support.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- The preceding full run failed two tests: construct-specific display nodes were omitted from a graph-test expectation, and ten source-mapping paths were stale. The expectation was corrected without weakening base-node coverage, SSSOM was regenerated, and all 85 focused tests passed. The complete combined suite recorded here subsequently passed.
- Shared authority inputs changed by exactly three independently verified Rhea additions for batch 4. Existing authority objects and all batch 3 native records remained unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T122028Z-linearmycin-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Linearmycin: source-scoped LnyI contribution and product evidence'
started_at: '2026-12-10T11:40:38Z'
finished_at: '2026-12-10T12:20:28Z'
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
summary: The four retained edges support LnyI-dependent production and the three chemically
  assigned linearmycins within the tested Streptomyces sp. Mg1 system. They do not
  establish every PKS reaction or individual-subunit necessity.
source:
  git_revision: beb8ed6432ecfbc931b13b23f33b9642799c037d
  state: working_tree
  inputs:
  - path: data/identifier_authorities/ontology.json
    sha256: a727033eb385343e6ae65719ac60e02ac16e79b03674d43f8cfc29cbfb3a9a95
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: b6e88c50294e15419959d3399b682987c20c3e57a6a9f30e6fe43729264614da
    role: context
  - path: data/pathways/linearmycin-biosynthetic-gene-cluster.yaml
    sha256: 58c1a0a77b05b066c211b0a27503546ab7fecfefb94bc9e8b10f22c65aa8d500
    role: target
  - path: research/causal_graphs/2026-12-10/linearmycin-sources.json
    sha256: 494b39a07f7bbcb325fb136a6fadd6c65228443cd1678e4a679d425b06fe4fae
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 0763413b2174e746c8a06800e20853f79502fc03ed61ace403696fc4f396ea75
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MIBiG:BGC0002072
  path: data/pathways/linearmycin-biosynthetic-gene-cluster.yaml
  label: linearmycin A and related metabolites biosynthetic gene cluster
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/linearmycin-biosynthetic-gene-cluster.yaml
    role: maintained scientific pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MIBiG:BGC0002072
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0002072
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0002072
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0002072
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0002072
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0002072
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) ===========
  target_ids:
  - MIBiG:BGC0002072
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MIBiG:BGC0002072
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MIBiG:BGC0002072
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MIBiG:BGC0002072
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 4 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MIBiG:BGC0002072
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MIBiG:BGC0002072
evidence:
- evidence_id: primary
  kind: primary_source
  reference: PMID:28919037; DOI:10.1016/j.chembiol.2017.08.008
  locator: Original author PDF, Results and Methods; original Fig1, Fig2A, TableS1
    and TableS3 visually checked; SHA256 eb5cd244b7769a401558cb61a2e3b024de363209ea082e8012a13663678ef23a
  summary: Deletion and attB complementation with lnyI plus its upstream region support
    a contribution to production. MS/NMR assigns products; the combined B/C chromatographic
    peak alone does not distinguish them.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MIBiG:BGC0002072; NCBIProtein:AKL64828.1
  locator: Complete active MIBiG entry3 and GenBank protein XML; sequence345aa, CP011664.1:1076160..1077197;
    ChEBI255 rows202459/202416/210490
  summary: The exact Mg1 LnyI source and product formulas are verified. MIBiG module
    and boundary limitations remain visible; a duplicate C product does not add a
    fourth metabolite.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: context
  kind: primary_source
  reference: PMID:42435068; DOI:10.1021/acssynbio.6c00274
  locator: PMC13505331 full XML, lny CRISPRi Results and Methods; no original figure
    or supplement inspection
  summary: Later CRISPRi results distinguish modest single-target effects from combined
    repression. They do not establish universal individual-PKS necessity.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/linearmycin-biosynthetic-gene-cluster.yaml; pages/records/MIBiG_BGC0002072.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 4 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/linearmycin-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Locus and product scope
  summary: The exact source protein and three chemically assigned metabolites are
    retained; all nine PKSs are not inferred to have independently measured essential
    roles.
  evidence_ids:
  - identity
  - primary
  outcome: supported
  target_ids:
  - MIBiG:BGC0002072
- assessment_id: causality
  area: evidence
  topic: Deletion and complementation
  summary: LnyI enables production in the stated deletion/complementation construct.
    The graph does not claim purified acyltransferase turnover or use a combined B/C
    peak as separate identification.
  evidence_ids:
  - primary
  - context
  outcome: supported
  target_ids:
  - MIBiG:BGC0002072
- assessment_id: coverage
  area: graph
  topic: Reaction-sequence coverage
  summary: The four-edge contribution/product graph is supported, but module-specific
    elementary reactions remain unresolved in the inspected evidence.
  evidence_ids:
  - identity
  - primary
  outcome: unknown
  target_ids:
  - MIBiG:BGC0002072
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MIBiG:BGC0002072
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Four supported genetic/output edges do not reconstruct the complete PKS reaction
  sequence.
- Native source boundary and completeness label are retained as source metadata, not
  newly verified full-locus completeness.
- No isolated LnyI catalysis, substrate specificity, whole-protein sequence identity
  of a construct or physical metabolite channeling is established.
- 'The newer2026 CRISPRi study was inspected as context: its operon-wide perturbation
  does not prove each PKS protein individually necessary.'
- Source publication receipts remain separate from scientific support.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- 'The preceding full run failed two tests: construct-specific display nodes were
  omitted from a graph-test expectation, and ten source-mapping paths were stale.
  The expectation was corrected without weakening base-node coverage, SSSOM was regenerated,
  and all 85 focused tests passed. The complete combined suite recorded here subsequently
  passed.'
- Shared authority inputs changed by exactly three independently verified Rhea additions
  for batch 4. Existing authority objects and all batch 3 native records remained
  unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
