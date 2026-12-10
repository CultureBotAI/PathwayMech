# Yeast glycogen module: polymer state, sugar-phosphate identity and qualified assays

- Review: 20261210T103110Z-glycogen-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T10:31:03Z
- Finished UTC: 2026-12-10T10:31:10Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The retained GPH1/PGM branch now represents residual glycogen correctly, verifies alpha sugar-phosphate material flow, and distinguishes primary recombinant assays from reviewed cofactor annotations.

## Scope And Provenance

Complete selected microbial pathway record and generated graph, with bidirectional source coverage checks.

Selection: One exact target from the frozen285-record corpus; no corpus-wide verdict.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 86db76f2b5a3b40b95f9806da147c796f2c528b4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP478 | data/pathways/glycogen-catabolism.yaml | maintained | Glycogen catabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | WikiPathways:WP478 | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP478 | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just validate-history | passed | True | WikiPathways:WP478 | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just check-pages | passed | True | WikiPathways:WP478 | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just validate | passed | True | WikiPathways:WP478 | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just test | passed | True | WikiPathways:WP478 | ========== 8252 passed, 3 skipped, 12 warnings in 2840.66s (0:47:20) =========== |
| just lint | passed | True | WikiPathways:WP478 | All checks passed after updating the existing glycogen identity regression. |
| just render-pages | passed | True | WikiPathways:WP478 | Rendered all285 records; all four updated component/evidence tables read. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch2/kgx | passed | True | WikiPathways:WP478 | All50 batch edges preserve maintained endpoints, evidence arrays and construct qualifiers. |
| git diff --check | passed | True | WikiPathways:WP478 | No whitespace errors. |
| Existing corpus identity regression | passed | True | WikiPathways:WP478 | 11 tests passed. The expected product now uses independently verified CHEBI:58225; the exclusion of oxidized CHEBI:75150 is retained. |

## Scientific And Domain Assessments

### Retained branch and polymer identity

identity: supported. Targets: WikiPathways:WP478.

The graph represents GPH1/PGM only. Residual glycogen has a shortened outer chain while retaining branching; no complete degradation or fixed polymer formula is claimed.

### Material flow, membership and intermediate

graph: supported. Targets: WikiPathways:WP478.

The alpha-G1P product supplies the PGM reaction. Rhea directions and unit small-molecule coefficients are explicit, and both retained reactions have native membership. No physical channeling is asserted.

### Construct-qualified activity and inhibition

evidence: supported. Targets: WikiPathways:WP478.

Primary Pgm catalysis and Gph inhibition have explicit construct/readout scope. G6P inhibition remains a reverse-direction enzyme assay, not a cellular flux observation.

### Annotation tiers and metal alternatives

evidence: supported. Targets: WikiPathways:WP478.

Cofactor edges retain reviewed database evidence strengths and alternative-metal qualification. Assay additives are not promoted to experimentally demonstrated necessity.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP478.

The regenerated component/evidence projection and KGX preserve the curated biological scope and construct qualifiers.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | WikiPathways:WP478; Complete exact WP478_r139587 GPML; all17 data nodes and17 interactions; pathway narrative | supports | The native shared-intermediate branch and narrative support GPH1 chain shortening and PGM conversion. The original maltodextrin endpoint conflicts with retained glycogen branches; that source assertion remains traceable. |
| chemistry | RHEA:41733; RHEA:23537; ChEBI255; Full native Rhea142 families41732 and23536; original independent ChEBI SemanticSQL rows | supports | The GPH reaction removes one outer-chain residue; whole glycogen is not an exact synonym of generic Rhea polymer instances. Small material endpoints use alpha sugar-phosphate dianions. The broad G6P assay class is kept separately. |
| pgm | PMID:23103740; DOI:10.1016/j.febslet.2012.09.042; Hosted-paper text extraction of Methods2.2-2.4 and Results3.1; Table3 transcription | supports | N-terminal His-tagged Pgm1 and Pgm2 were active in a coupled assay. Expression host, BY4741 coding-sequence source and assay additives are qualified. Original PDF and visual table inspection were unavailable. |
| inhibition | PMID:7592925; DOI:10.1074/jbc.270.45.26833; Expanded hosted-paper text extractionv2; expression, phosphorylation, kinetic methods, Results and Discussion | supports | G6P inhibition was measured using recombinant yeast phosphorylase in the reverse glycogen-synthesis direction. Unphosphorylated and bovine-kinase-phosphorylated preparations are distinguished; no cellular catabolic-flux claim follows. |
| proteins | UniProtKB:P06738; UniProtKB:P37012; UniProtKB:P33401; Complete reviewed entries; exact SGD cross-references, catalytic activities and cofactor comments | supports | Protein identities and catalytic assignments are verified. PGM1 Mg binding is similarity-based; PGM2 Mg and Zn are alternatives; GPH1 PLP annotation lacks a specified evidence code. Historical source locators remain traceable. |
| projection | data/pathways/glycogen-catabolism.yaml; pages/records/WikiPathways_WP478.html; Complete maintained record and regenerated component/evidence tables; all target KGX edges | supports | Read the complete target and projection. Compared all19 KGX edge endpoints, evidence arrays and endpoint qualifiers to maintained inputs. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glycogen-sources.json; Claim-specific primary methods/results and exact native source objects; retained source hashes and library publication state | supports | Selected source bytes and provenance are retained. Failed or deferred Drive publication is not shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- GDB1 and SGA1 branches remain outside this bounded module.
- Polymer endpoints use a class identifier with explicit before/after chain-state descriptions, not distinct molecular instances or fixed-formula balance.
- Original primary PDFs were unavailable; hosted text extractions were used without visual figure/table claims.
- GPH1 inhibition was assayed in the synthesis direction; cellular catabolic inhibition and anomer specificity were not established.
- PGM1 metal support is by similarity; PGM2 metals are alternatives.
- Only this target is assessed. Remaining corpus entries require their own scientific review.
- Selected imports are durable locally; only explicitly verified library receipts establish publication.
- No native status promotion is implied. Historical reviews remain immutable.
- An initial batch test run exposed the obsolete glycogen product-ID assertion and was stopped. The isolated failure was confirmed, the independently supported expected ID was updated, and the full suite was rerun.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T103110Z-glycogen-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Yeast glycogen module: polymer state, sugar-phosphate identity and qualified
  assays'
started_at: '2026-12-10T10:31:03Z'
finished_at: '2026-12-10T10:31:10Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed this record. No independent
    or human scientific approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The retained GPH1/PGM branch now represents residual glycogen correctly,
  verifies alpha sugar-phosphate material flow, and distinguishes primary recombinant
  assays from reviewed cofactor annotations.
source:
  git_revision: 86db76f2b5a3b40b95f9806da147c796f2c528b4
  state: working_tree
  inputs:
  - path: data/identifier_authorities/ontology.json
    sha256: 1b9465af79615504fc6c5039751a0400c938b2e25ff85bc4fcbbcf82e509fc7a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 3065caa74645fc57ffedef023ee29a8d153b3eca4cd0d4d489dbd0f9c52bcba6
    role: context
  - path: data/pathways/glycogen-catabolism.yaml
    sha256: ebcdb96c025ef1cbdee8b841d54908ff137222dd5ab2d8bb4587a37691bfba0b
    role: target
  - path: research/causal_graphs/2026-12-10/glycogen-sources.json
    sha256: 0fb7a76363c6c406f2c5c8c05e951bbcb9073d6d62e9063d45182e6d4f0855b1
    role: context
targets:
- target_id: WikiPathways:WP478
  path: data/pathways/glycogen-catabolism.yaml
  label: Glycogen catabolism
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glycogen-catabolism.yaml
    role: maintained scientific pathway record
scope:
  description: Complete selected microbial pathway record and generated graph, with
    bidirectional source coverage checks.
  selection: One exact target from the frozen285-record corpus; no corpus-wide verdict.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP478
checks:
- check_id: gate-1
  name: just validate-strict
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - WikiPathways:WP478
- check_id: gate-2
  name: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - WikiPathways:WP478
- check_id: gate-3
  name: just validate-history
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - WikiPathways:WP478
- check_id: gate-4
  name: just check-pages
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - WikiPathways:WP478
- check_id: gate-5
  name: just validate
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - WikiPathways:WP478
- check_id: gate-6
  name: just test
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just test
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2840.66s (0:47:20) ===========
  target_ids:
  - WikiPathways:WP478
- check_id: gate-7
  name: just lint
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  summary: All checks passed after updating the existing glycogen identity regression.
  target_ids:
  - WikiPathways:WP478
- check_id: gate-8
  name: just render-pages
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  summary: Rendered all285 records; all four updated component/evidence tables read.
  target_ids:
  - WikiPathways:WP478
- check_id: gate-9
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch2/kgx
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch2/kgx
  summary: All50 batch edges preserve maintained endpoints, evidence arrays and construct
    qualifiers.
  target_ids:
  - WikiPathways:WP478
- check_id: gate-10
  name: git diff --check
  status: passed
  required: true
  exit_code: 0
  command: git diff --check
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP478
- check_id: glycogen-regression
  name: Existing corpus identity regression
  status: passed
  required: true
  exit_code: 0
  command: .venv/bin/python -m pytest tests/test_corpus_integrity.py -q
  summary: 11 tests passed. The expected product now uses independently verified CHEBI:58225;
    the exclusion of oxidized CHEBI:75150 is retained.
  target_ids:
  - WikiPathways:WP478
evidence:
- evidence_id: native
  kind: database
  reference: WikiPathways:WP478
  locator: Complete exact WP478_r139587 GPML; all17 data nodes and17 interactions;
    pathway narrative
  summary: The native shared-intermediate branch and narrative support GPH1 chain
    shortening and PGM conversion. The original maltodextrin endpoint conflicts with
    retained glycogen branches; that source assertion remains traceable.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: chemistry
  kind: database
  reference: RHEA:41733; RHEA:23537; ChEBI255
  locator: Full native Rhea142 families41732 and23536; original independent ChEBI
    SemanticSQL rows
  summary: The GPH reaction removes one outer-chain residue; whole glycogen is not
    an exact synonym of generic Rhea polymer instances. Small material endpoints use
    alpha sugar-phosphate dianions. The broad G6P assay class is kept separately.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: pgm
  kind: primary_source
  reference: PMID:23103740; DOI:10.1016/j.febslet.2012.09.042
  locator: Hosted-paper text extraction of Methods2.2-2.4 and Results3.1; Table3 transcription
  summary: N-terminal His-tagged Pgm1 and Pgm2 were active in a coupled assay. Expression
    host, BY4741 coding-sequence source and assay additives are qualified. Original
    PDF and visual table inspection were unavailable.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: inhibition
  kind: primary_source
  reference: PMID:7592925; DOI:10.1074/jbc.270.45.26833
  locator: Expanded hosted-paper text extractionv2; expression, phosphorylation, kinetic
    methods, Results and Discussion
  summary: G6P inhibition was measured using recombinant yeast phosphorylase in the
    reverse glycogen-synthesis direction. Unphosphorylated and bovine-kinase-phosphorylated
    preparations are distinguished; no cellular catabolic-flux claim follows.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: proteins
  kind: database
  reference: UniProtKB:P06738; UniProtKB:P37012; UniProtKB:P33401
  locator: Complete reviewed entries; exact SGD cross-references, catalytic activities
    and cofactor comments
  summary: Protein identities and catalytic assignments are verified. PGM1 Mg binding
    is similarity-based; PGM2 Mg and Zn are alternatives; GPH1 PLP annotation lacks
    a specified evidence code. Historical source locators remain traceable.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/glycogen-catabolism.yaml; pages/records/WikiPathways_WP478.html
  locator: Complete maintained record and regenerated component/evidence tables; all
    target KGX edges
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
  summary: Read the complete target and projection. Compared all19 KGX edge endpoints,
    evidence arrays and endpoint qualifiers to maintained inputs.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glycogen-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    retained source hashes and library publication state
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
  summary: Selected source bytes and provenance are retained. Failed or deferred Drive
    publication is not shared availability.
  search_scope: Bounded to this microbial pathway and its exact sources; hidden and
    ignored local files included when establishing absence.
assessments:
- assessment_id: scope
  area: identity
  topic: Retained branch and polymer identity
  summary: The graph represents GPH1/PGM only. Residual glycogen has a shortened outer
    chain while retaining branching; no complete degradation or fixed polymer formula
    is claimed.
  evidence_ids:
  - native
  - chemistry
  outcome: supported
  target_ids:
  - WikiPathways:WP478
- assessment_id: flow
  area: graph
  topic: Material flow, membership and intermediate
  summary: The alpha-G1P product supplies the PGM reaction. Rhea directions and unit
    small-molecule coefficients are explicit, and both retained reactions have native
    membership. No physical channeling is asserted.
  evidence_ids:
  - native
  - chemistry
  outcome: supported
  target_ids:
  - WikiPathways:WP478
- assessment_id: primary
  area: evidence
  topic: Construct-qualified activity and inhibition
  summary: Primary Pgm catalysis and Gph inhibition have explicit construct/readout
    scope. G6P inhibition remains a reverse-direction enzyme assay, not a cellular
    flux observation.
  evidence_ids:
  - pgm
  - inhibition
  dimensions:
  - name: primary_access
    value: Hosted-paper full-text extractions; originals not retrieved
    definition: Relevant methods/results were inspected, but figure/table layout was
      not visually verified.
    evidence_ids:
    - pgm
    - inhibition
  - name: inhibition_direction
    value: Glycogen synthesis direction
    definition: The inhibitory assay orientation limits inference about physiological
      degradation.
    evidence_ids:
    - inhibition
  outcome: supported
  target_ids:
  - WikiPathways:WP478
- assessment_id: cofactors
  area: evidence
  topic: Annotation tiers and metal alternatives
  summary: Cofactor edges retain reviewed database evidence strengths and alternative-metal
    qualification. Assay additives are not promoted to experimentally demonstrated
    necessity.
  evidence_ids:
  - proteins
  - pgm
  outcome: supported
  target_ids:
  - WikiPathways:WP478
- assessment_id: projection
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The regenerated component/evidence projection and KGX preserve the curated
    biological scope and construct qualifiers.
  target_ids:
  - WikiPathways:WP478
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- GDB1 and SGA1 branches remain outside this bounded module.
- Polymer endpoints use a class identifier with explicit before/after chain-state
  descriptions, not distinct molecular instances or fixed-formula balance.
- Original primary PDFs were unavailable; hosted text extractions were used without
  visual figure/table claims.
- GPH1 inhibition was assayed in the synthesis direction; cellular catabolic inhibition
  and anomer specificity were not established.
- PGM1 metal support is by similarity; PGM2 metals are alternatives.
- Only this target is assessed. Remaining corpus entries require their own scientific
  review.
- Selected imports are durable locally; only explicitly verified library receipts
  establish publication.
notes:
- No native status promotion is implied. Historical reviews remain immutable.
- An initial batch test run exposed the obsolete glycogen product-ID assertion and
  was stopped. The isolated failure was confirmed, the independently supported expected
  ID was updated, and the full suite was rerun.
```
