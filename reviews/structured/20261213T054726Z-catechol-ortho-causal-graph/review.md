# Scientific self-review of catechol degradation III (ortho-cleavage pathway)

- Review: 20261213T054726Z-catechol-ortho-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T04:55:43Z
- Finished UTC: 2026-12-13T05:47:26Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

140 evidence-scoped edges preserve balanced microbial pathway chemistry and distinguish gene/product identity, experimental preparation and source limitations.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 188bc7adb94436ce7ed2e7171fe301f7a90114a8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5417 | data/pathways/catechol-degradation-iii.yaml | maintained | catechol degradation III (ortho-cleavage pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-5417 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5417 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5417 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5417 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5417 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-5417 | ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) =========== |
| just lint | passed | True | MetaCyc:PWY-5417 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-5417 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-5417 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch85/kgx | passed | True | MetaCyc:PWY-5417 | All 140 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-5417 | No whitespace errors. |

## Scientific And Domain Assessments

### Source identities and experimental preparations

identity: supported. Targets: MetaCyc:PWY-5417.

Twenty-three added encodes edges have reciprocal gene/product assertions in exact native XML. All 21 issuing protein objects were read; 20 active sequence checksums verified and one deleted accession kept historical. MT1 CatA/SalD and CatB/SalC, C1 versus mt2, PRS2260 versus KT2440, and native versus recombinant preparations remain distinct. No independent catalytic activity is conferred by gene or complex membership.

### Directed chemistry and pathway endpoint

graph: supported. Targets: MetaCyc:PWY-5417.

Six core activities retain 21 explicit material roles and five producing/consuming connections from catechol through oxoadipyl-CoA to acetyl-CoA and succinyl-CoA. Exact native orientation and Rhea roles agree; equations balance by elements and charge.

### Experimental support and causal predicates

evidence: supported. Targets: MetaCyc:PWY-5417.

The complete scientific main texts of the 2003 and 2007 MT1 papers, both B13 2002 papers and the 1980 hydrolase paper were inspected with tables and captions. The unstable chloromuconolactone CcaC assignment is narrowed to enables because the substrate was inferred in coupled assays; fluorinated analogue and trans-dienelactone assays remain direct. B13 impurity, inferred assembly, reversible transferase reaction and inhibitor-target distinctions are preserved.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-5417.

All 117 baseline edges remain represented with source identities and prior evidence retained. The draft contains 140 edges. Twenty-three encoding links are new; five core connections gain source-side support and one unstable-substrate catalyst predicate is narrowed. Native taxa, reactions and participants remain unchanged. No mapping pairs are added.

### Unmeasured properties and unavailable sources

evidence: unknown. Targets: MetaCyc:PWY-5417.

The record remains a source-defined microbial composite, not one experimentally reconstructed pathway in a single strain. All 211 historical reference objects are available: 209 selected files and two exact ChEBI subject references into a locally verified full snapshot. Historical source representation does not imply fresh full-text reading; original figure pixels, some old preparations and structural coordinates were not independently inspected.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5417.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-5417; Rhea directed families; ChEBI authority; formal-chemistry-check.json; material-role-direction-replay.json; available-authority-snapshots.json | supports | Six core activities retain 21 explicit material roles and five producing/consuming connections from catechol through oxoadipyl-CoA to acetyl-CoA and succinyl-CoA. Exact native orientation and Rhea roles agree; equations balance by elements and charge. |
| identity | MetaCyc native participants; issuing UniProt objects where present; native-reading-receipt.json; protein-reading-receipt.json; gene-pairs-reading-receipt.json | supports | Twenty-three added encodes edges have reciprocal gene/product assertions in exact native XML. All 21 issuing protein objects were read; 20 active sequence checksums verified and one deleted accession kept historical. MT1 CatA/SalD and CatB/SalC, C1 versus mt2, PRS2260 versus KT2440, and native versus recombinant preparations remain distinct. No independent catalytic activity is conferred by gene or complex membership. |
| primary | PMID:14617643; PMID:17172348; PMID:11741862; PMID:11741863; PMID:7391022; Complete scientific-text or indexed-abstract reading receipts; primary original hashes | supports | The complete scientific main texts of the 2003 and 2007 MT1 papers, both B13 2002 papers and the 1980 hydrolase paper were inspected with tables and captions. The unstable chloromuconolactone CcaC assignment is narrowed to enables because the substrate was inferred in coupled assays; fluorinated analogue and trans-dienelactone assays remain direct. B13 impurity, inferred assembly, reversible transferase reaction and inhibitor-target distinctions are preserved. |
| boundaries | MetaCyc:PWY-5417; historical-source-gaps.json; available-authority-snapshots.json; preparation-specific source limits | supports | The record remains a source-defined microbial composite, not one experimentally reconstructed pathway in a single strain. All 211 historical reference objects are available: 209 selected files and two exact ChEBI subject references into a locally verified full snapshot. Historical source representation does not imply fresh full-text reading; original figure pixels, some old preparations and structural coordinates were not independently inspected. |
| projection | data/pathways/catechol-degradation-iii.yaml; pages/records/MetaCyc_PWY-5417.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 140 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/catechol-ortho-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The record remains a source-defined microbial composite, not one experimentally reconstructed pathway in a single strain. All 211 historical reference objects are available: 209 selected files and two exact ChEBI subject references into a locally verified full snapshot. Historical source representation does not imply fresh full-text reading; original figure pixels, some old preparations and structural coordinates were not independently inspected.
- Agent self-review only; a source-defined pathway is not proof of flux or complete reconstruction in every listed organism.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 186 edges retain 36 explicit material roles across ten balanced core activities and eight verified material connections. Twenty-three exact reciprocal native gene/product links are added. CcaC unstable-substrate evidence is narrowed to enables. Five scientific main texts and indexed supporting records were inspected; original figure pixels were not independently read. Historical preparations, sequence assignments, assay metal salts and the uninspected dioxygenase correction remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T054726Z-catechol-ortho-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of catechol degradation III (ortho-cleavage pathway)
started_at: '2026-12-13T04:55:43Z'
finished_at: '2026-12-13T05:47:26Z'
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
summary: 140 evidence-scoped edges preserve balanced microbial pathway chemistry and
  distinguish gene/product identity, experimental preparation and source limitations.
source:
  git_revision: 188bc7adb94436ce7ed2e7171fe301f7a90114a8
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
  - path: data/pathways/catechol-degradation-iii.yaml
    sha256: ab5e0c63197763f62967620d685ed0b88f187dafcb56fb758e4154cc6c323b55
    role: target
  - path: research/causal_graphs/2026-12-10/catechol-ortho-sources.json
    sha256: 274133b38a2f5ab582abd99f7d4c6770a4d5391b63ba7551b5eff89cc1df55a2
    role: context
  - path: research/causal_graphs/2026-12-10/eighty-fifth-batch-authority-additions.json
    sha256: 7a114aa2cc206a0ca9ffee205a5a8d9fcb3064b166372573a50e8e1004b2a77e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-5417
  path: data/pathways/catechol-degradation-iii.yaml
  label: catechol degradation III (ortho-cleavage pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-iii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5417
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5417
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5417
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5417
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5417
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5417
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) ===========
  target_ids:
  - MetaCyc:PWY-5417
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-5417
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-5417
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-5417
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch85/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch85/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 140 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-5417
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5417
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-5417; Rhea directed families; ChEBI authority
  locator: formal-chemistry-check.json; material-role-direction-replay.json; available-authority-snapshots.json
  summary: Six core activities retain 21 explicit material roles and five producing/consuming
    connections from catechol through oxoadipyl-CoA to acetyl-CoA and succinyl-CoA.
    Exact native orientation and Rhea roles agree; equations balance by elements and
    charge.
  accessed_at: '2026-12-13T05:47:26Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc native participants; issuing UniProt objects where present
  locator: native-reading-receipt.json; protein-reading-receipt.json; gene-pairs-reading-receipt.json
  summary: Twenty-three added encodes edges have reciprocal gene/product assertions
    in exact native XML. All 21 issuing protein objects were read; 20 active sequence
    checksums verified and one deleted accession kept historical. MT1 CatA/SalD and
    CatB/SalC, C1 versus mt2, PRS2260 versus KT2440, and native versus recombinant
    preparations remain distinct. No independent catalytic activity is conferred by
    gene or complex membership.
  accessed_at: '2026-12-13T05:47:26Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:14617643; PMID:17172348; PMID:11741862; PMID:11741863; PMID:7391022
  locator: Complete scientific-text or indexed-abstract reading receipts; primary
    original hashes
  summary: The complete scientific main texts of the 2003 and 2007 MT1 papers, both
    B13 2002 papers and the 1980 hydrolase paper were inspected with tables and captions.
    The unstable chloromuconolactone CcaC assignment is narrowed to enables because
    the substrate was inferred in coupled assays; fluorinated analogue and trans-dienelactone
    assays remain direct. B13 impurity, inferred assembly, reversible transferase
    reaction and inhibitor-target distinctions are preserved.
  accessed_at: '2026-12-13T05:47:26Z'
  support: supports
- evidence_id: boundaries
  kind: database
  reference: MetaCyc:PWY-5417
  locator: historical-source-gaps.json; available-authority-snapshots.json; preparation-specific
    source limits
  summary: 'The record remains a source-defined microbial composite, not one experimentally
    reconstructed pathway in a single strain. All 211 historical reference objects
    are available: 209 selected files and two exact ChEBI subject references into
    a locally verified full snapshot. Historical source representation does not imply
    fresh full-text reading; original figure pixels, some old preparations and structural
    coordinates were not independently inspected.'
  accessed_at: '2026-12-13T05:47:26Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/catechol-degradation-iii.yaml; pages/records/MetaCyc_PWY-5417.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T05:47:26Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 140 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/catechol-ortho-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T05:47:26Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Source identities and experimental preparations
  outcome: supported
  summary: Twenty-three added encodes edges have reciprocal gene/product assertions
    in exact native XML. All 21 issuing protein objects were read; 20 active sequence
    checksums verified and one deleted accession kept historical. MT1 CatA/SalD and
    CatB/SalC, C1 versus mt2, PRS2260 versus KT2440, and native versus recombinant
    preparations remain distinct. No independent catalytic activity is conferred by
    gene or complex membership.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-5417
- assessment_id: material
  area: graph
  topic: Directed chemistry and pathway endpoint
  outcome: supported
  summary: Six core activities retain 21 explicit material roles and five producing/consuming
    connections from catechol through oxoadipyl-CoA to acetyl-CoA and succinyl-CoA.
    Exact native orientation and Rhea roles agree; equations balance by elements and
    charge.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-5417
- assessment_id: causality
  area: evidence
  topic: Experimental support and causal predicates
  outcome: supported
  summary: The complete scientific main texts of the 2003 and 2007 MT1 papers, both
    B13 2002 papers and the 1980 hydrolase paper were inspected with tables and captions.
    The unstable chloromuconolactone CcaC assignment is narrowed to enables because
    the substrate was inferred in coupled assays; fluorinated analogue and trans-dienelactone
    assays remain direct. B13 impurity, inferred assembly, reversible transferase
    reaction and inhibitor-target distinctions are preserved.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-5417
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 117 baseline edges remain represented with source identities and prior
    evidence retained. The draft contains 140 edges. Twenty-three encoding links are
    new; five core connections gain source-side support and one unstable-substrate
    catalyst predicate is narrowed. Native taxa, reactions and participants remain
    unchanged. No mapping pairs are added.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Twenty-three added encodes edges have reciprocal gene/product assertions
      in exact native XML. All 21 issuing protein objects were read; 20 active sequence
      checksums verified and one deleted accession kept historical. MT1 CatA/SalD
      and CatB/SalC, C1 versus mt2, PRS2260 versus KT2440, and native versus recombinant
      preparations remain distinct. No independent catalytic activity is conferred
      by gene or complex membership.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Six core activities retain 21 explicit material roles and five producing/consuming
      connections from catechol through oxoadipyl-CoA to acetyl-CoA and succinyl-CoA.
      Exact native orientation and Rhea roles agree; equations balance by elements
      and charge.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 117 baseline edges remain represented with source identities and prior
      evidence retained. The draft contains 140 edges. Twenty-three encoding links
      are new; five core connections gain source-side support and one unstable-substrate
      catalyst predicate is narrowed. Native taxa, reactions and participants remain
      unchanged. No mapping pairs are added.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Exact native source assertions, direct assays, author interpretations and
      indexed-only context remain distinct.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-5417
- assessment_id: limits
  area: evidence
  topic: Unmeasured properties and unavailable sources
  outcome: unknown
  summary: 'The record remains a source-defined microbial composite, not one experimentally
    reconstructed pathway in a single strain. All 211 historical reference objects
    are available: 209 selected files and two exact ChEBI subject references into
    a locally verified full snapshot. Historical source representation does not imply
    fresh full-text reading; original figure pixels, some old preparations and structural
    coordinates were not independently inspected.'
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-5417
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-5417
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- 'The record remains a source-defined microbial composite, not one experimentally
  reconstructed pathway in a single strain. All 211 historical reference objects are
  available: 209 selected files and two exact ChEBI subject references into a locally
  verified full snapshot. Historical source representation does not imply fresh full-text
  reading; original figure pixels, some old preparations and structural coordinates
  were not independently inspected.'
- Agent self-review only; a source-defined pathway is not proof of flux or complete
  reconstruction in every listed organism.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 186 edges retain 36
  explicit material roles across ten balanced core activities and eight verified material
  connections. Twenty-three exact reciprocal native gene/product links are added.
  CcaC unstable-substrate evidence is narrowed to enables. Five scientific main texts
  and indexed supporting records were inspected; original figure pixels were not independently
  read. Historical preparations, sequence assignments, assay metal salts and the uninspected
  dioxygenase correction remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
