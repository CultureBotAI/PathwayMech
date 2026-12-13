# Ergothioneine chemistry and preparation-specific enzyme evidence

- Review: 20261213T201934Z-ergothioneine-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T19:40:34Z
- Finished UTC: 2026-12-13T20:19:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 54-edge graph has33 explicit independently verified material coefficients and preserves six handoffs. Seven native reactions balance. EgtD/EgtC/EgtE preparations retain strain, sequence, tag, variant and solution-versus-crystal limits; EgtA and the terminal reductant remain qualified.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bee2af582cd6802190b2cedf2f973328d2f9063.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-7255 | data/pathways/ergothioneine-biosynthesis-i.yaml | maintained | ergothioneine biosynthesis I (bacteria) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-7255 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-7255 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-7255 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-7255 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-7255 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-7255 | ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) =========== |
| just lint | passed | True | MetaCyc:PWY-7255 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-7255 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-7255 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch96/kgx | passed | True | MetaCyc:PWY-7255 | All 54 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-7255 | No whitespace errors. |

## Scientific And Domain Assessments

### Ordered native chemistry

graph: supported. Targets: MetaCyc:PWY-7255.

All54 triples are retained,33 coefficients are explicit and all seven native reactions balance; six intermediate handoffs remain exact.

### Protein and construct identities

identity: supported. Targets: MetaCyc:PWY-7255.

EgtD residue2 and cleavage remnant, EgtC sequence variants and C2A, and tagged EgtE preparations remain explicit.

### Inferred and unresolved roles

evidence: supported. Targets: MetaCyc:PWY-7255.

EgtA by-similarity activity and the unidentified physiological terminal reductant are retained as limitations, without converting surrogate experiments into direct MC2155 assays.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-7255.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected original MetaCyc22.5 XML; Rhea142; ChEBI255; native-reading-receipt.json; graph-role-checks.json; rhea-replay.json; chemical-reading-receipt.json | supports | All33 material roles and seven native balances were checked. Neutral terminal thiol/thione states retain their native identity; a composite terminal Rhea reaction is not substituted for the separate native steps. |
| identity | UniProtKB:A0R5N1, A0R5M8, A0R5N0, A0R5M9, A0R5M7; protein-reading-receipt.json; egtc-construct-comparison.json; egtd-construct-comparison.json | supports | Current MC2155 sequences are distinct from DSM43465 preparations and printed recombinant variants. EgtA remains a by-similarity annotation. |
| primary | PMID:24817736; PMID:23629716; PMID:26079795; PMID:26149121; PMID:38072054; DOI:10.1021/ja101721e; DOI:10.1021/acschembio.8b00127; primary-reading-progress.json; selected primary methods/results and original supplement page readings | supports | Extracted and visually inspected source ranges support EgtD cleavage, three EgtC constructs, EgtE solution dimer versus crystal tetramer and preparation-specific PLP occupancy. No physiological terminal electron donor is identified. |
| projection | data/pathways/ergothioneine-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-7255.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 54 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ergothioneine-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- EgtA direct MC2155 catalytic assay was not verified.
- The physiological terminal reductant is unidentified.
- The inspected primary preparations have strain, sequence and construct limits; selected supporting information was not read in full.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all132 native edge triples. Add33 verified ergothioneine material coefficients and explicit experimental preparation qualifiers. Myxochelin remains a partial native-source audit:32 selected original MetaCyc bodies and41 material roles are not newly reverified.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T201934Z-ergothioneine-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Ergothioneine chemistry and preparation-specific enzyme evidence
started_at: '2026-12-13T19:40:34Z'
finished_at: '2026-12-13T20:19:34Z'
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
summary: The 54-edge graph has33 explicit independently verified material coefficients
  and preserves six handoffs. Seven native reactions balance. EgtD/EgtC/EgtE preparations
  retain strain, sequence, tag, variant and solution-versus-crystal limits; EgtA and
  the terminal reductant remain qualified.
source:
  git_revision: 6bee2af582cd6802190b2cedf2f973328d2f9063
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 10ad69a05cb4345e38845aca1f22b771b3eb5405a2df76b3cb55a1acb9269889
    role: context
  - path: data/pathways/ergothioneine-biosynthesis-i.yaml
    sha256: 5d0c94efd9697251268c57db64e297a41ffcdcdc34d87cd9c993a6004dc9f900
    role: target
  - path: research/causal_graphs/2026-12-10/ergothioneine-bacteria-sources.json
    sha256: f39962077eb730e0063a61376dad74d491c243c7b1a6065a36a5e5fae28f20fe
    role: context
  - path: research/causal_graphs/2026-12-10/ninety-sixth-batch-authority-additions.json
    sha256: 8d3aa319885262118aff9968fb7bfe15a4a44c4064c4ddd28f0aec81ced1b67a
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-7255
  path: data/pathways/ergothioneine-biosynthesis-i.yaml
  label: ergothioneine biosynthesis I (bacteria)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ergothioneine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-7255
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7255
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7255
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7255
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7255
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7255
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) ===========
  target_ids:
  - MetaCyc:PWY-7255
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-7255
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-7255
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-7255
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch96/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch96/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 54 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-7255
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-7255
evidence:
- evidence_id: native
  kind: database
  reference: Selected original MetaCyc22.5 XML; Rhea142; ChEBI255
  locator: native-reading-receipt.json; graph-role-checks.json; rhea-replay.json;
    chemical-reading-receipt.json
  summary: All33 material roles and seven native balances were checked. Neutral terminal
    thiol/thione states retain their native identity; a composite terminal Rhea reaction
    is not substituted for the separate native steps.
  accessed_at: '2026-12-13T20:19:34Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:A0R5N1, A0R5M8, A0R5N0, A0R5M9, A0R5M7
  locator: protein-reading-receipt.json; egtc-construct-comparison.json; egtd-construct-comparison.json
  summary: Current MC2155 sequences are distinct from DSM43465 preparations and printed
    recombinant variants. EgtA remains a by-similarity annotation.
  accessed_at: '2026-12-13T20:19:34Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:24817736; PMID:23629716; PMID:26079795; PMID:26149121; PMID:38072054;
    DOI:10.1021/ja101721e; DOI:10.1021/acschembio.8b00127
  locator: primary-reading-progress.json; selected primary methods/results and original
    supplement page readings
  summary: Extracted and visually inspected source ranges support EgtD cleavage, three
    EgtC constructs, EgtE solution dimer versus crystal tetramer and preparation-specific
    PLP occupancy. No physiological terminal electron donor is identified.
  accessed_at: '2026-12-13T20:19:34Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ergothioneine-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-7255.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T20:19:34Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 54 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ergothioneine-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T20:19:34Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Ordered native chemistry
  outcome: supported
  summary: All54 triples are retained,33 coefficients are explicit and all seven native
    reactions balance; six intermediate handoffs remain exact.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-7255
- assessment_id: scope
  area: identity
  topic: Protein and construct identities
  outcome: supported
  summary: EgtD residue2 and cleavage remnant, EgtC sequence variants and C2A, and
    tagged EgtE preparations remain explicit.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-7255
- assessment_id: limits
  area: evidence
  topic: Inferred and unresolved roles
  outcome: supported
  summary: EgtA by-similarity activity and the unidentified physiological terminal
    reductant are retained as limitations, without converting surrogate experiments
    into direct MC2155 assays.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-7255
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-7255
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- EgtA direct MC2155 catalytic assay was not verified.
- The physiological terminal reductant is unidentified.
- The inspected primary preparations have strain, sequence and construct limits; selected
  supporting information was not read in full.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all132 native edge
  triples. Add33 verified ergothioneine material coefficients and explicit experimental
  preparation qualifiers. Myxochelin remains a partial native-source audit:32 selected
  original MetaCyc bodies and41 material roles are not newly reverified.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
