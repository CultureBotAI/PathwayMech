# Bacterial preQ0 chemistry, homolog inference and QueD construct scope

- Review: 20261213T202311Z-preq0-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T19:40:36Z
- Finished UTC: 2026-12-13T20:23:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All41 connections and22 exact material roles are retained across four balanced transformations. Primary QueD structural/function evidence and full-text QueC genetics strengthen the graph; K-12 QueE/QueC HAMAP inference, homolog assays and preparation-specific occupancy remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bee2af582cd6802190b2cedf2f973328d2f9063.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0097288 | data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml | maintained | 7-cyano-7-deazaguanine biosynthetic process |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | GO:0097288 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | GO:0097288 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | GO:0097288 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | GO:0097288 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | GO:0097288 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | GO:0097288 | ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) =========== |
| just lint | passed | True | GO:0097288 | All checks passed. |
| just render-pages | passed | True | GO:0097288 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | GO:0097288 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch97/kgx | passed | True | GO:0097288 | All 41 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | GO:0097288 | No whitespace errors. |

## Scientific And Domain Assessments

### Four-step preQ0 route

graph: supported. Targets: GO:0097288.

Four balanced reactions and three exact handoffs connect GTP to free preQ0 without downstream tRNA or antibiotic branches.

### Organism and assay scope

evidence: supported. Targets: GO:0097288.

Direct E. coli evidence, mixed-species reconstruction, genetics and automatic K-12 inference are explicitly distinguished.

### Assembly and cofactor preparations

identity: supported. Targets: GO:0097288.

QueD crystallographic hexamer evidence does not establish a unique solution state; QueE occupancy and SAM regeneration are scoped to the Bacillus preparations.

### Native and generated agreement

representation: supported. Targets: GO:0097288.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6703 and selected original objects; Rhea142; GO:0097288; native-reading-receipt.json; rhea-replay.json; go-identity-reading-receipt.json; draft-graph-balances.json | supports | Four transformations and22 material roles independently agree with the directed chemistry. QueC uses two ATP-to-AMP activations; the retained native one-ATP/ADP equation is obsolete. SAM is regenerated rather than a net QueE substrate. |
| identity | UniProtKB:P0A6T5, P65870, P64554, P77756; protein-reading-receipt.json; current original JSON comments and FolE zinc-binding features | supports | The proteins retain exact database identities; entry organism was removed from assay-taxon fields. QueE/QueC assignments remain HAMAP-supported and QueD crystal versus solution assemblies remain distinct. |
| primary | PMID:19231875; PMID:19354300; PMID:23194065; PMID:26228534; PMID:16199558; PMID:24990950; primary-reading-progress.json; primary methods/results/captions | supports | E. coli FolE/QueD, B. subtilis QueE/QueC and S. rimosus ToyM are distinguished. HB101 queC complementation supports pathway position, not exact purified-enzyme stoichiometry. SeMet/C27A crystal preparations and QueE cluster occupancy remain preparation-specific. |
| projection | data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml; pages/records/GO_0097288.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 41 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/preq0-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- K-12 QueE and QueC catalytic/cofactor assignments remain HAMAP inference, not verified direct purified K-12 assays.
- The QueD solution report was inspected only as an abstract; solution assembly remains attributed to UniProt.
- The physiological QueE electron donor remains unidentified.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify nine balanced reactions and44 material roles. Correct two yeast protonation-state endpoints, preserve all82 edge identities and predicates, distinguish anonymous catalysts and computational locations, and qualify bacterial homolog inference and experimental constructs.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T202311Z-preq0-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Bacterial preQ0 chemistry, homolog inference and QueD construct scope
started_at: '2026-12-13T19:40:36Z'
finished_at: '2026-12-13T20:23:11Z'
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
summary: All41 connections and22 exact material roles are retained across four balanced
  transformations. Primary QueD structural/function evidence and full-text QueC genetics
  strengthen the graph; K-12 QueE/QueC HAMAP inference, homolog assays and preparation-specific
  occupancy remain explicit.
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
  - path: data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml
    sha256: 8ba52592456d4a248f248d27abbd063d8d5da51732d09b3aa3fa050c7742a676
    role: target
  - path: research/causal_graphs/2026-12-10/ninety-seventh-batch-authority-additions.json
    sha256: de238c3b701fae1918a6a6bfc9083992913cfe781706a6a7920c467d366cb1ef
    role: context
  - path: research/causal_graphs/2026-12-10/preq0-ecoli-sources.json
    sha256: d2c58b8d2ab7e557ebc829d187a433511077c7b05f5ff42f380a2b24c8ec12f9
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: GO:0097288
  path: data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml
  label: 7-cyano-7-deazaguanine biosynthetic process
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0097288
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) ===========
  target_ids:
  - GO:0097288
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - GO:0097288
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - GO:0097288
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - GO:0097288
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch97/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch97/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 41 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - GO:0097288
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0097288
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6703 and selected original objects; Rhea142; GO:0097288
  locator: native-reading-receipt.json; rhea-replay.json; go-identity-reading-receipt.json;
    draft-graph-balances.json
  summary: Four transformations and22 material roles independently agree with the
    directed chemistry. QueC uses two ATP-to-AMP activations; the retained native
    one-ATP/ADP equation is obsolete. SAM is regenerated rather than a net QueE substrate.
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0A6T5, P65870, P64554, P77756
  locator: protein-reading-receipt.json; current original JSON comments and FolE zinc-binding
    features
  summary: The proteins retain exact database identities; entry organism was removed
    from assay-taxon fields. QueE/QueC assignments remain HAMAP-supported and QueD
    crystal versus solution assemblies remain distinct.
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:19231875; PMID:19354300; PMID:23194065; PMID:26228534; PMID:16199558;
    PMID:24990950
  locator: primary-reading-progress.json; primary methods/results/captions
  summary: E. coli FolE/QueD, B. subtilis QueE/QueC and S. rimosus ToyM are distinguished.
    HB101 queC complementation supports pathway position, not exact purified-enzyme
    stoichiometry. SeMet/C27A crystal preparations and QueE cluster occupancy remain
    preparation-specific.
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml; pages/records/GO_0097288.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 41 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/preq0-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Four-step preQ0 route
  outcome: supported
  summary: Four balanced reactions and three exact handoffs connect GTP to free preQ0
    without downstream tRNA or antibiotic branches.
  evidence_ids:
  - native
  target_ids:
  - GO:0097288
- assessment_id: evidence
  area: evidence
  topic: Organism and assay scope
  outcome: supported
  summary: Direct E. coli evidence, mixed-species reconstruction, genetics and automatic
    K-12 inference are explicitly distinguished.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - GO:0097288
- assessment_id: assembly
  area: identity
  topic: Assembly and cofactor preparations
  outcome: supported
  summary: QueD crystallographic hexamer evidence does not establish a unique solution
    state; QueE occupancy and SAM regeneration are scoped to the Bacillus preparations.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - GO:0097288
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - GO:0097288
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- K-12 QueE and QueC catalytic/cofactor assignments remain HAMAP inference, not verified
  direct purified K-12 assays.
- The QueD solution report was inspected only as an abstract; solution assembly remains
  attributed to UniProt.
- The physiological QueE electron donor remains unidentified.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify nine balanced reactions
  and44 material roles. Correct two yeast protonation-state endpoints, preserve all82
  edge identities and predicates, distinguish anonymous catalysts and computational
  locations, and qualify bacterial homolog inference and experimental constructs.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
