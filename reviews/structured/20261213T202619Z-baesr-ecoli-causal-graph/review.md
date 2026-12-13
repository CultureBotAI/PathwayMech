# BaeSR phosphotransfer, promoter control and preparation scope

- Review: 20261213T202619Z-baesr-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T19:40:46Z
- Finished UTC: 2026-12-13T20:26:19Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 15 native edge triples and six formal material roles are retained. Primary evidence strengthens the BaeS-to-BaeR transfer and BaeR cytosolic fraction while six unsupported assay-strain assignments are removed. Predicted phosphoacceptors, historical sequence differences and sensor-ligand uncertainty remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bee2af582cd6802190b2cedf2f973328d2f9063.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002123 | data/pathways/baesr-two-component-signal-transduction.yaml | maintained | BaeSR Two-Component Signal Transduction System |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002123 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002123 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002123 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002123 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002123 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002123 | ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) =========== |
| just lint | passed | True | PathBank:SMP0002123 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002123 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002123 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch99/kgx | passed | True | PathBank:SMP0002123 | All 15 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002123 | No whitespace errors. |

## Scientific And Domain Assessments

### Signal-transfer and transcriptional boundary

graph: supported. Targets: PathBank:SMP0002123.

The native two-event phosphotransfer model retains its exact endpoints and coefficients. Promoter control is distinct from phosphoacceptor prediction and from a direct BaeS ligand-binding assay.

### Experimental preparations

evidence: supported. Targets: PathBank:SMP0002123.

Historical BaeS sequence differences, full-length enriched fractions, truncated kinase preparations and modified BaeR expression constructs remain source-specific. Six source-organism labels are removed from assay fields.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002123.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | PathBank:SMP0002123; PathBank:PW002111; UniProtKB:P30847/P69228; NCBIProtein:BAA03140.1/BAA03141.1; baesr-native-reading.txt; baesr-source-verification.json | supports | Selected PWML scientific objects, all BioPAX objects, six coefficient-one roles, two protein sequence comparisons and phosphate identity conflict were inspected. The unbound PWML option namespace was repaired only in a reversible reading copy; original bytes were preserved. |
| primary | https://pubmed.ncbi.nlm.nih.gov/8282725/; https://pubmed.ncbi.nlm.nih.gov/12107134/; https://pubmed.ncbi.nlm.nih.gov/21515766/; https://pubmed.ncbi.nlm.nih.gov/15522865/; baesr-primary-reading-progress.json; exact original PDF, primary HTML, ten figure/table images and core abstract | supports | Primary methods distinguish enriched full-length BaeS membranes and BaeR cytosolic fractions, overexpression promoter-binding preparations and reporter stress responses. The purified kinase-domain study supports direct BaeS-BaeR transfer through its abstract; exact truncated-domain sequence, tag and assay strain remain unavailable. |
| projection | data/pathways/baesr-two-component-signal-transduction.yaml; pages/records/PathBank_SMP0002123.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 15 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/baesr-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The exact BaeS boundaries, tag and assay strain for PMID15522865 are unavailable; only its complete abstract was inspected.
- H250 and D61 remain predicted phosphoacceptor assignments.
- Native phosphate identifiers conflict and remain isolated; the graph is not a complete atom-resolved phosphorylation equation.
- No direct sensor-ligand binding, physiological oligomer count or universally obligatory BaeR phosphorylation for promoter binding is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 20 formal material roles and preserve all 61 edge triples. Add primary support, remove 50 unsupported assay-strain assignments, correct regulation-reference and reaction metadata, and retain the unresolved cyanide-effect conflict.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T202619Z-baesr-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: BaeSR phosphotransfer, promoter control and preparation scope
started_at: '2026-12-13T19:40:46Z'
finished_at: '2026-12-13T20:26:19Z'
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
summary: All 15 native edge triples and six formal material roles are retained. Primary
  evidence strengthens the BaeS-to-BaeR transfer and BaeR cytosolic fraction while
  six unsupported assay-strain assignments are removed. Predicted phosphoacceptors,
  historical sequence differences and sensor-ligand uncertainty remain explicit.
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
  - path: data/pathways/baesr-two-component-signal-transduction.yaml
    sha256: 40512d1ebff8cba6a10ef242f9698e5f1b41f668729a3e702b9b73b0716012f3
    role: target
  - path: research/causal_graphs/2026-12-10/baesr-ecoli-sources.json
    sha256: d8e0bb9d16f4f925e40813c2f074253dd690b87cbf9ad5a1565cb45dd16ea36c
    role: context
  - path: research/causal_graphs/2026-12-10/ninety-ninth-batch-authority-additions.json
    sha256: 2d34daa3fb868158662d98e3311a14289a0ad53be7762d4f9f3ea4781a9a817d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0002123
  path: data/pathways/baesr-two-component-signal-transduction.yaml
  label: BaeSR Two-Component Signal Transduction System
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/baesr-two-component-signal-transduction.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002123
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002123
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002123
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002123
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002123
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002123
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) ===========
  target_ids:
  - PathBank:SMP0002123
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002123
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002123
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - PathBank:SMP0002123
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch99/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch99/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 15 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002123
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002123
evidence:
- evidence_id: native
  kind: database
  reference: PathBank:SMP0002123; PathBank:PW002111; UniProtKB:P30847/P69228; NCBIProtein:BAA03140.1/BAA03141.1
  locator: baesr-native-reading.txt; baesr-source-verification.json
  summary: Selected PWML scientific objects, all BioPAX objects, six coefficient-one
    roles, two protein sequence comparisons and phosphate identity conflict were inspected.
    The unbound PWML option namespace was repaired only in a reversible reading copy;
    original bytes were preserved.
  accessed_at: '2026-12-13T20:26:19Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/8282725/; https://pubmed.ncbi.nlm.nih.gov/12107134/;
    https://pubmed.ncbi.nlm.nih.gov/21515766/; https://pubmed.ncbi.nlm.nih.gov/15522865/
  locator: baesr-primary-reading-progress.json; exact original PDF, primary HTML,
    ten figure/table images and core abstract
  summary: Primary methods distinguish enriched full-length BaeS membranes and BaeR
    cytosolic fractions, overexpression promoter-binding preparations and reporter
    stress responses. The purified kinase-domain study supports direct BaeS-BaeR transfer
    through its abstract; exact truncated-domain sequence, tag and assay strain remain
    unavailable.
  accessed_at: '2026-12-13T20:26:19Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/baesr-two-component-signal-transduction.yaml; pages/records/PathBank_SMP0002123.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T20:26:19Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 15 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/baesr-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T20:26:19Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: graph
  area: graph
  topic: Signal-transfer and transcriptional boundary
  outcome: supported
  summary: The native two-event phosphotransfer model retains its exact endpoints
    and coefficients. Promoter control is distinct from phosphoacceptor prediction
    and from a direct BaeS ligand-binding assay.
  evidence_ids:
  - native
  - primary
  target_ids:
  - PathBank:SMP0002123
- assessment_id: construct
  area: evidence
  topic: Experimental preparations
  outcome: supported
  summary: Historical BaeS sequence differences, full-length enriched fractions, truncated
    kinase preparations and modified BaeR expression constructs remain source-specific.
    Six source-organism labels are removed from assay fields.
  evidence_ids:
  - native
  - primary
  target_ids:
  - PathBank:SMP0002123
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002123
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The exact BaeS boundaries, tag and assay strain for PMID15522865 are unavailable;
  only its complete abstract was inspected.
- H250 and D61 remain predicted phosphoacceptor assignments.
- Native phosphate identifiers conflict and remain isolated; the graph is not a complete
  atom-resolved phosphorylation equation.
- No direct sensor-ligand binding, physiological oligomer count or universally obligatory
  BaeR phosphorylation for promoter binding is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 20 formal material
  roles and preserve all 61 edge triples. Add primary support, remove 50 unsupported
  assay-strain assignments, correct regulation-reference and reaction metadata, and
  retain the unresolved cyanide-effect conflict.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
