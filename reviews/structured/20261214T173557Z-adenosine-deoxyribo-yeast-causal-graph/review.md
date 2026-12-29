# Scientific self-review of adenosine deoxyribonucleotides de novo biosynthesis II

- Review: 20261214T173557Z-adenosine-deoxyribo-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T16:25:05Z
- Finished UTC: 2026-12-14T17:35:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 44-edge yeast deoxyribonucleotide graph now has complete formal reaction roles, two dADP handoffs and exact protein/complex evidence. Assay preparations, peptide constructs, conditional localization and inferred Rnr1/Rnr3 assembly remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d2df9bf535f5853fdc6835265f0e3ba23c949af2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-7220-1 | data/pathways/adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml | maintained | adenosine deoxyribonucleotides de novo biosynthesis II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-7220-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-7220-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-7220-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-7220-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-7220-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-7220-1 | ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-7220-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-7220-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-7220-1 | One YNK1 source pointer refreshed; its mapping identity and all unrelated export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch120/kgx | passed | True | gomodel:YeastPathways_PWY-7220-1 | All 44 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-7220-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Complete versus partial reaction chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY-7220-1.

Both ADP-reduction variants and adenine-specific dADP phosphorylation have exact formal material roles and independent elemental/charge balance. Generic thioredoxin carrier chemistry does not establish a native isoform.

### Exact source identities and preparation scope

identity: supported. Targets: gomodel:YeastPathways_PWY-7220-1.

The pinned GO-CAM model, exact protein entries and current CPX-1102/CPX-1103 snapshots preserve native identities and composition coefficients. The YNK1 mapping identity is unchanged while its source pointer is refreshed.

### Pathway and protein-assignment coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-7220-1.

Two dADP handoffs connect the alternative native reductase activities to YNK1-dependent dATP formation. No physical channeling, simultaneous use of alternatives, exact assay-strain equivalence or independent proof of the inferred Rnr1/Rnr3 assembly is asserted.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-7220-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Pinned Noctua GO-CAM model YeastPathways_PWY-7220-1; exact UniProtKB and Complex Portal CPX-1102/CPX-1103 originals; ChEBI255 and Rhea142; .temp/causal-graphs-2026-12-10/adenosine-deoxyribo-yeast/selected-source-files.json; .temp/causal-graphs-2026-12-10/adenosine-deoxyribo-yeast/draft-report.json; .temp/causal-graphs-2026-12-10/adenosine-deoxyribo-yeast/quote-checks.json; .temp/causal-graphs-2026-12-10/batch120/draft-identifier-check.json; .temp/causal-graphs-2026-12-10/batch120/native-and-protein-reading-receipt.json | supports | The pinned GO-CAM model, exact protein entries and current CPX-1102/CPX-1103 snapshots preserve native identities and composition coefficients. The YNK1 mapping identity is unchanged while its source pointer is refreshed. |
| chemistry | gomodel:YeastPathways_PWY-7220-1; .temp/causal-graphs-2026-12-10/batch120/formal-chemistry-proof.json; .temp/causal-graphs-2026-12-10/batch120/biology-source-checks.json; .temp/causal-graphs-2026-12-10/adenosine-deoxyribo-yeast/chemical-authority.json | supports | Both ADP-reduction variants and adenine-specific dADP phosphorylation have exact formal material roles and independent elemental/charge balance. Generic thioredoxin carrier chemistry does not establish a native isoform. |
| primary | PMID:6370695,16537479,16537480,11893751,18851834; .temp/causal-graphs-2026-12-10/batch120/late-primary-reading.json; .temp/causal-graphs-2026-12-10/batch120/primary-reading-index.json; .temp/causal-graphs-2026-12-10/adenosine-deoxyribo-yeast/draft-report.json | supports | The 1984 partially purified baker-yeast assay, recombinant Rnr1 nucleotide structures, synthetic Rnr2/Rnr4 peptide structures and selected primary localization experiments retain distinct scopes. CPX-1103 remains inferred by paralogy, with abstract-level Rnr1/Rnr3 functional cross-talk support. |
| projection | data/pathways/adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml; pages/records/gomodel_YeastPathways_PWY-7220-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 44 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenosine-deoxyribo-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- CPX-1103 composition is inferred by paralogy. Abstract-level Rnr1/Rnr3 cross-talk does not prove the exact four-chain assembly.
- The 1984 Fala baker-yeast activity does not independently identify S288C, modern complex variants, or a specific physiological thioredoxin isoform.
- Rnr1 nucleotide and synthetic nonapeptide structures do not establish intact holoenzyme turnover or stoichiometry.
- YNK1 1969 kinetic and 2002 localization papers were not recovered; reviewed source annotations remain explicitly distinguished from directly inspected experiments.
- The 2008 localization paper was read in selected Results and Methods; the supplementary strain table was not inspected. Protein localization does not independently establish activity flux.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Complete thirteen chemical activities, add coupled hydrogenase and ten material handoffs, refresh exact protein and complex evidence, and retain partial diagram projections, inferred assemblies, provisional FolD identity and experimental-access limitations.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T173557Z-adenosine-deoxyribo-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of adenosine deoxyribonucleotides de novo biosynthesis
  II
started_at: '2026-12-14T16:25:05Z'
finished_at: '2026-12-14T17:35:57Z'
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
summary: The 44-edge yeast deoxyribonucleotide graph now has complete formal reaction
  roles, two dADP handoffs and exact protein/complex evidence. Assay preparations,
  peptide constructs, conditional localization and inferred Rnr1/Rnr3 assembly remain
  explicit.
source:
  git_revision: d2df9bf535f5853fdc6835265f0e3ba23c949af2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 49621e6342ab2be09c45166e21287ecf8878b9b51d3d7844be96643e47c9fde4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aa90b69c0967e1f414910de940147bf324bcbb65cd03d685810b395824ed9858
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2c1b4ebb3acd3f662de93b9a25fe5553cea05808049f279dcdcf6cdd14180064
    role: context
  - path: data/pathways/adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml
    sha256: aff4beffc34e78c013b557925ca2f89de7325eeea9549b62f64a12cb88fdc1fd
    role: target
  - path: research/causal_graphs/2026-12-10/adenosine-deoxyribo-yeast-sources.json
    sha256: 8e5944f8777c5167d5fecf9430d2c801c05ffd7e70f9ac5cbf8c22c7e8057852
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-twentieth-batch-authority-additions.json
    sha256: f51b8ad616718d6c3955e1d3a587edfdf3286074e7001d7424b35e285738b8ea
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-7220-1
  path: data/pathways/adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml
  label: adenosine deoxyribonucleotides de novo biosynthesis II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-7220-1
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: One YNK1 source pointer refreshed; its mapping identity and all unrelated
    export rows remain unchanged.
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch120/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch120/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 44 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
evidence:
- evidence_id: native
  kind: database
  reference: Pinned Noctua GO-CAM model YeastPathways_PWY-7220-1; exact UniProtKB
    and Complex Portal CPX-1102/CPX-1103 originals; ChEBI255 and Rhea142
  locator: .temp/causal-graphs-2026-12-10/adenosine-deoxyribo-yeast/selected-source-files.json;
    .temp/causal-graphs-2026-12-10/adenosine-deoxyribo-yeast/draft-report.json; .temp/causal-graphs-2026-12-10/adenosine-deoxyribo-yeast/quote-checks.json;
    .temp/causal-graphs-2026-12-10/batch120/draft-identifier-check.json; .temp/causal-graphs-2026-12-10/batch120/native-and-protein-reading-receipt.json
  summary: The pinned GO-CAM model, exact protein entries and current CPX-1102/CPX-1103
    snapshots preserve native identities and composition coefficients. The YNK1 mapping
    identity is unchanged while its source pointer is refreshed.
  accessed_at: '2026-12-14T17:35:57Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: gomodel:YeastPathways_PWY-7220-1
  locator: .temp/causal-graphs-2026-12-10/batch120/formal-chemistry-proof.json; .temp/causal-graphs-2026-12-10/batch120/biology-source-checks.json;
    .temp/causal-graphs-2026-12-10/adenosine-deoxyribo-yeast/chemical-authority.json
  summary: Both ADP-reduction variants and adenine-specific dADP phosphorylation have
    exact formal material roles and independent elemental/charge balance. Generic
    thioredoxin carrier chemistry does not establish a native isoform.
  accessed_at: '2026-12-14T17:35:57Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:6370695,16537479,16537480,11893751,18851834
  locator: .temp/causal-graphs-2026-12-10/batch120/late-primary-reading.json; .temp/causal-graphs-2026-12-10/batch120/primary-reading-index.json;
    .temp/causal-graphs-2026-12-10/adenosine-deoxyribo-yeast/draft-report.json
  summary: The 1984 partially purified baker-yeast assay, recombinant Rnr1 nucleotide
    structures, synthetic Rnr2/Rnr4 peptide structures and selected primary localization
    experiments retain distinct scopes. CPX-1103 remains inferred by paralogy, with
    abstract-level Rnr1/Rnr3 functional cross-talk support.
  accessed_at: '2026-12-14T17:35:57Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml;
    pages/records/gomodel_YeastPathways_PWY-7220-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:35:57Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 44 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenosine-deoxyribo-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T17:35:57Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Complete versus partial reaction chemistry
  outcome: supported
  summary: Both ADP-reduction variants and adenine-specific dADP phosphorylation have
    exact formal material roles and independent elemental/charge balance. Generic
    thioredoxin carrier chemistry does not establish a native isoform.
  evidence_ids:
  - chemistry
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- assessment_id: identity
  area: identity
  topic: Exact source identities and preparation scope
  outcome: supported
  summary: The pinned GO-CAM model, exact protein entries and current CPX-1102/CPX-1103
    snapshots preserve native identities and composition coefficients. The YNK1 mapping
    identity is unchanged while its source pointer is refreshed.
  evidence_ids:
  - native
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- assessment_id: coverage
  area: completeness
  topic: Pathway and protein-assignment coverage
  outcome: supported
  summary: Two dADP handoffs connect the alternative native reductase activities to
    YNK1-dependent dATP formation. No physical channeling, simultaneous use of alternatives,
    exact assay-strain equivalence or independent proof of the inferred Rnr1/Rnr3
    assembly is asserted.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-7220-1
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- CPX-1103 composition is inferred by paralogy. Abstract-level Rnr1/Rnr3 cross-talk
  does not prove the exact four-chain assembly.
- The 1984 Fala baker-yeast activity does not independently identify S288C, modern
  complex variants, or a specific physiological thioredoxin isoform.
- Rnr1 nucleotide and synthetic nonapeptide structures do not establish intact holoenzyme
  turnover or stoichiometry.
- YNK1 1969 kinetic and 2002 localization papers were not recovered; reviewed source
  annotations remain explicitly distinguished from directly inspected experiments.
- The 2008 localization paper was read in selected Results and Methods; the supplementary
  strain table was not inspected. Protein localization does not independently establish
  activity flux.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Complete thirteen chemical
  activities, add coupled hydrogenase and ten material handoffs, refresh exact protein
  and complex evidence, and retain partial diagram projections, inferred assemblies,
  provisional FolD identity and experimental-access limitations.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
