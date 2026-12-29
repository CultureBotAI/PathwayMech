# Scientific self-review of flavin biosynthesis I

- Review: 20261213T094849Z-flavin-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T09:42:53Z
- Finished UTC: 2026-12-13T09:48:49Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

85 edges have balanced flavin chemistry, primary evidence with explicit scope, and a verified aminouracil recycling connection.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base e77d1cfffb4559483b7f4d81644f4e8e3734c978.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:RIBOSYN2-PWY | data/pathways/flavin-biosynthesis-i.yaml | maintained | flavin biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:RIBOSYN2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:RIBOSYN2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:RIBOSYN2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:RIBOSYN2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:RIBOSYN2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:RIBOSYN2-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2360.37s (0:39:20) =========== Full suite ran once for unchanged cohort86–88 at e77d1cfffb4559483b7f4d81644f4e8e3734c978. |
| just lint | passed | True | MetaCyc:RIBOSYN2-PWY | All checks passed at the same frozen cohort revision. |
| just render-pages | passed | True | MetaCyc:RIBOSYN2-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:RIBOSYN2-PWY | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch88/kgx | passed | True | MetaCyc:RIBOSYN2-PWY | All 85 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:RIBOSYN2-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Pathway and preparation identity

identity: supported. Targets: MetaCyc:RIBOSYN2-PWY.

The record retains E. coli pathway identity and eight reviewed K-12 protein accessions. Source organism, genomic donor, recombinant host and actual assay preparation remain distinct; the unspecified RibF genomic donor is not relabelled as a demonstrated K-12 construct.

### Directed material chemistry

graph: supported. Targets: MetaCyc:RIBOSYN2-PWY.

Nine directed activities have 44 explicit material-role coefficients and independent element/charge balances. Eight existing ordered connections and the added aminouracil recycling connection use exact shared intermediates. No stable lumazine/riboflavin enzyme complex is inferred.

### Causal predicates and empirical scope

evidence: supported. Targets: MetaCyc:RIBOSYN2-PWY.

All seven original pages of the RibB study were inspected. Primary abstracts and selected RibF main text support the other enzyme assignments within their organism and preparation scopes. Newer RibA phosphate measurements support the issued net equation; primary E. coli assembly evidence conflicts with the old parent-pathway complex description.

### Graph and source coverage

completeness: supported. Targets: MetaCyc:RIBOSYN2-PWY.

All 85 current edges have local endpoints and source coverage. Existing participants, reactions and mappings are retained; every current reference has a selected hash-verified object. This does not equate source coverage with direct experimental support.

### Remaining biological and source limitations

evidence: unknown. Targets: MetaCyc:RIBOSYN2-PWY.

Most older studies remain indexed abstracts. The RibF genomic donor strain is unspecified; the K-12 protein annotation remains homology-supported. Phosphatase physiological dominance and exact intermediate-specific alternative-metal activity remain unresolved. RibD zinc and RibB membrane localization are annotation-level evidence; the RibD direction conflict is explicit.

### Native and generated agreement

representation: supported. Targets: MetaCyc:RIBOSYN2-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact MetaCyc objects, directed Rhea and pinned ChEBI authority; native-reading-receipt.json; formal-chemistry-check.json; native-fas-chemistry-check.json | supports | Nine directed activities have 44 explicit material-role coefficients and independent element/charge balances. Eight existing ordered connections and the added aminouracil recycling connection use exact shared intermediates. No stable lumazine/riboflavin enzyme complex is inferred. |
| identity | Complete baseline and private draft with endpoint qualifiers; baseline-record-reading-receipt.json; protein-reading-receipt.json; draft-reading-receipt.json | supports | The record retains E. coli pathway identity and eight reviewed K-12 protein accessions. Source organism, genomic donor, recombinant host and actual assay preparation remain distinct; the unspecified RibF genomic donor is not relabelled as a demonstrated K-12 construct. |
| primary | PMID:1597419; PMID:8320220; PMID:34569786; PMID:9068650; PMID:8969176; PMID:9022701; PMID:24123841; PMID:23836860; Source-specific primary reading receipts and selected original/derived evidence files | supports | All seven original pages of the RibB study were inspected. Primary abstracts and selected RibF main text support the other enzyme assignments within their organism and preparation scopes. Newer RibA phosphate measurements support the issued net equation; primary E. coli assembly evidence conflicts with the old parent-pathway complex description. |
| boundaries | Selected source acquisition, original-hash comparison and challenge rejection; historical-source-gaps.json; primary reading receipts; preview-curation.json | supports | Most older studies remain indexed abstracts. The RibF genomic donor strain is unspecified; the K-12 protein annotation remains homology-supported. Phosphatase physiological dominance and exact intermediate-specific alternative-metal activity remain unresolved. RibD zinc and RibB membrane localization are annotation-level evidence; the RibD direction conflict is explicit. |
| projection | data/pathways/flavin-biosynthesis-i.yaml; pages/records/MetaCyc_RIBOSYN2-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 85 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/flavin-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Most older studies remain indexed abstracts. The RibF genomic donor strain is unspecified; the K-12 protein annotation remains homology-supported. Phosphatase physiological dominance and exact intermediate-specific alternative-metal activity remain unresolved. RibD zinc and RibB membrane localization are annotation-level evidence; the RibD direction conflict is explicit.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 211 edges have local endpoints. The 79 Rhea material roles and 15 independent balances were inspected; 38 additional native biotin roles match source equations without an independent formula claim. Flavin gains the verified aminouracil recycling connection. Primary assay and construct scope, alternative phosphatases, annotation conflicts and the unresolved biotin first-condensation catalyst remain explicit. Source-specific receipts distinguish original scanned pages, web extractions, abstracts and rejected browser challenges.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T094849Z-flavin-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of flavin biosynthesis I
started_at: '2026-12-13T09:42:53Z'
finished_at: '2026-12-13T09:48:49Z'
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
summary: 85 edges have balanced flavin chemistry, primary evidence with explicit scope,
  and a verified aminouracil recycling connection.
source:
  git_revision: e77d1cfffb4559483b7f4d81644f4e8e3734c978
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 2680908ef1c61dd4b335982065e22cd87ebd5d2c8e7b130691fd294c93a401e4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 29961821ea8167402b8272535d33d05c850d42b84d17477074da459a29175532
    role: context
  - path: data/pathways/flavin-biosynthesis-i.yaml
    sha256: d86c99e04e11a93769119a96f8089747eeedc36369412e025dcb7fb54971790e
    role: target
  - path: research/causal_graphs/2026-12-10/eighty-eighth-batch-authority-additions.json
    sha256: 8cc3ea5ea0d761553c6df3e170d5357533027a7f0bec005c057c7ed2a0dc7d8e
    role: context
  - path: research/causal_graphs/2026-12-10/flavin-bacteria-sources.json
    sha256: 04034763006c054f3b92655d8c740b63fb112609c5162133022d2c777f58cbbe
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:RIBOSYN2-PWY
  path: data/pathways/flavin-biosynthesis-i.yaml
  label: flavin biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/flavin-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:RIBOSYN2-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2360.37s (0:39:20) ===========
    Full suite ran once for unchanged cohort86–88 at e77d1cfffb4559483b7f4d81644f4e8e3734c978.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed at the same frozen cohort revision.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch88/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch88/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 85 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Exact MetaCyc objects, directed Rhea and pinned ChEBI authority
  locator: native-reading-receipt.json; formal-chemistry-check.json; native-fas-chemistry-check.json
  summary: Nine directed activities have 44 explicit material-role coefficients and
    independent element/charge balances. Eight existing ordered connections and the
    added aminouracil recycling connection use exact shared intermediates. No stable
    lumazine/riboflavin enzyme complex is inferred.
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Complete baseline and private draft with endpoint qualifiers
  locator: baseline-record-reading-receipt.json; protein-reading-receipt.json; draft-reading-receipt.json
  summary: The record retains E. coli pathway identity and eight reviewed K-12 protein
    accessions. Source organism, genomic donor, recombinant host and actual assay
    preparation remain distinct; the unspecified RibF genomic donor is not relabelled
    as a demonstrated K-12 construct.
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:1597419; PMID:8320220; PMID:34569786; PMID:9068650; PMID:8969176;
    PMID:9022701; PMID:24123841; PMID:23836860
  locator: Source-specific primary reading receipts and selected original/derived
    evidence files
  summary: All seven original pages of the RibB study were inspected. Primary abstracts
    and selected RibF main text support the other enzyme assignments within their
    organism and preparation scopes. Newer RibA phosphate measurements support the
    issued net equation; primary E. coli assembly evidence conflicts with the old
    parent-pathway complex description.
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Selected source acquisition, original-hash comparison and challenge rejection
  locator: historical-source-gaps.json; primary reading receipts; preview-curation.json
  summary: Most older studies remain indexed abstracts. The RibF genomic donor strain
    is unspecified; the K-12 protein annotation remains homology-supported. Phosphatase
    physiological dominance and exact intermediate-specific alternative-metal activity
    remain unresolved. RibD zinc and RibB membrane localization are annotation-level
    evidence; the RibD direction conflict is explicit.
  search_scope: Exact selected pathway claims and named primary leads; local recovery
    included hidden and ignored files. Selected source mismatch does not establish
    global absence.
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/flavin-biosynthesis-i.yaml; pages/records/MetaCyc_RIBOSYN2-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 85 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/flavin-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Pathway and preparation identity
  outcome: supported
  summary: The record retains E. coli pathway identity and eight reviewed K-12 protein
    accessions. Source organism, genomic donor, recombinant host and actual assay
    preparation remain distinct; the unspecified RibF genomic donor is not relabelled
    as a demonstrated K-12 construct.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- assessment_id: material
  area: graph
  topic: Directed material chemistry
  outcome: supported
  summary: Nine directed activities have 44 explicit material-role coefficients and
    independent element/charge balances. Eight existing ordered connections and the
    added aminouracil recycling connection use exact shared intermediates. No stable
    lumazine/riboflavin enzyme complex is inferred.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- assessment_id: causality
  area: evidence
  topic: Causal predicates and empirical scope
  outcome: supported
  summary: All seven original pages of the RibB study were inspected. Primary abstracts
    and selected RibF main text support the other enzyme assignments within their
    organism and preparation scopes. Newer RibA phosphate measurements support the
    issued net equation; primary E. coli assembly evidence conflicts with the old
    parent-pathway complex description.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- assessment_id: coverage
  area: completeness
  topic: Graph and source coverage
  outcome: supported
  summary: All 85 current edges have local endpoints and source coverage. Existing
    participants, reactions and mappings are retained; every current reference has
    a selected hash-verified object. This does not equate source coverage with direct
    experimental support.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: The record retains E. coli pathway identity and eight reviewed K-12 protein
      accessions. Source organism, genomic donor, recombinant host and actual assay
      preparation remain distinct; the unspecified RibF genomic donor is not relabelled
      as a demonstrated K-12 construct.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Most older studies remain indexed abstracts. The RibF genomic donor strain
      is unspecified; the K-12 protein annotation remains homology-supported. Phosphatase
      physiological dominance and exact intermediate-specific alternative-metal activity
      remain unresolved. RibD zinc and RibB membrane localization are annotation-level
      evidence; the RibD direction conflict is explicit.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 85 current edges have local endpoints and source coverage. Existing
      participants, reactions and mappings are retained; every current reference has
      a selected hash-verified object. This does not equate source coverage with direct
      experimental support.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Purified proteins, coupled assays, complementation, structural trapping
      and database inference remain distinct.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining biological and source limitations
  outcome: unknown
  summary: Most older studies remain indexed abstracts. The RibF genomic donor strain
    is unspecified; the K-12 protein annotation remains homology-supported. Phosphatase
    physiological dominance and exact intermediate-specific alternative-metal activity
    remain unresolved. RibD zinc and RibB membrane localization are annotation-level
    evidence; the RibD direction conflict is explicit.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:RIBOSYN2-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Most older studies remain indexed abstracts. The RibF genomic donor strain is unspecified;
  the K-12 protein annotation remains homology-supported. Phosphatase physiological
  dominance and exact intermediate-specific alternative-metal activity remain unresolved.
  RibD zinc and RibB membrane localization are annotation-level evidence; the RibD
  direction conflict is explicit.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 211 edges have local
  endpoints. The 79 Rhea material roles and 15 independent balances were inspected;
  38 additional native biotin roles match source equations without an independent
  formula claim. Flavin gains the verified aminouracil recycling connection. Primary
  assay and construct scope, alternative phosphatases, annotation conflicts and the
  unresolved biotin first-condensation catalyst remain explicit. Source-specific receipts
  distinguish original scanned pages, web extractions, abstracts and rejected browser
  challenges.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
