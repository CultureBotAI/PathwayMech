# Yeast Spo14 phospholipid hydrolysis: balanced chemistry and construct-qualified regulation

- Review: 20261210T103110Z-phospholipids-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T10:30:56Z
- Finished UTC: 2026-12-10T10:31:10Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The retained Spo14 module has balanced Rhea-supported material flow, explicit native membership, and primary-supported HA-construct catalysis and PIP2 activation.

## Scope And Provenance

Complete selected microbial pathway record and generated graph, with bidirectional source coverage checks.

Selection: One exact target from the frozen285-record corpus; no corpus-wide verdict.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 86db76f2b5a3b40b95f9806da147c796f2c528b4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP71 | data/pathways/phospholipids-degradation.yaml | maintained | Phospholipids degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | WikiPathways:WP71 | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP71 | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just validate-history | passed | True | WikiPathways:WP71 | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just check-pages | passed | True | WikiPathways:WP71 | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just validate | passed | True | WikiPathways:WP71 | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just test | passed | True | WikiPathways:WP71 | ========== 8252 passed, 3 skipped, 12 warnings in 2840.66s (0:47:20) =========== |
| just lint | passed | True | WikiPathways:WP71 | All checks passed after updating the existing glycogen identity regression. |
| just render-pages | passed | True | WikiPathways:WP71 | Rendered all285 records; all four updated component/evidence tables read. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch2/kgx | passed | True | WikiPathways:WP71 | All50 batch edges preserve maintained endpoints, evidence arrays and construct qualifiers. |
| git diff --check | passed | True | WikiPathways:WP71 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact retained branch and native membership

identity: supported. Targets: WikiPathways:WP71.

Issued WP71 interaction identity is preserved; explicit membership covers the retained Spo14 branch. Other diagram branches are outside this bounded record.

### Chemical states and direction

graph: supported. Targets: WikiPathways:WP71.

Rhea-supported hydrolysis has complete unit material coefficients and consistent lipid protonation. The original diagram assertions are retained as source statements, not identities between ionic states.

### Primary catalysis and activity stimulation

evidence: supported. Targets: WikiPathways:WP71.

Separate primary edges distinguish tagged-construct catalysis and PIP2 stimulation from unqualified database catalysis. Activator stoichiometry and channeling are not inferred.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP71.

The regenerated component/evidence projection and KGX preserve the curated biological scope and construct qualifiers.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | WikiPathways:WP71; Exact WP71_r20260926102110 GPML, full data-node/interaction/group/comment inventory; SHA2564f47195c00087954a101bee443f5ae9a87c40c7a0f8c0d64f5496a61a4b624cf | supports | The retained interaction is Spo14-mediated phosphatidylcholine hydrolysis. The broader diagram includes other branches; the previously excluded ISC1/PC assignment is not restored. |
| chemistry | RHEA:14446; CHEBI:57643; CHEBI:58608; Complete native Rhea142 family14445 and reaction sides; independent ChEBI255 SemanticSQL terms and formulas; chebi-authority-additions.json | supports | Five unit material edges use the independently verified lipid protonation states. The former mixed-state equation had excess hydrogen and charge; corrected generic-lipid equation balances. Original diagram assertions remain traceable without false exact synonyms. |
| catalysis | PMID:9425156; DOI:10.1083/jcb.140.1.81; Full PMC2132601 article; plasmid construction, immunoprecipitation and PLD assays; Results; TableI | supports | Tagged Spo14 preparations converted fluorescent PC to fluorescent PA. HA insertion and mutant comparisons are qualified; the assay does not determine all natural lipid species or their ionic states. |
| activation | PMID:10545103; DOI:10.1093/emboj/18.21.5911; Full publisher article, yeast assay methods, TableI; original Fig7A-B visually inspected | supports | PIP2 elevated activity of immunoprecipitated HA-Spo14. Two motif mutants retained similar basal activity but reduced stimulation. Activation is distinguished from absolute dependence, substrate consumption and localization. |
| identity | UniProtKB:P36126; data/identifier_authorities/ontology.json; Reviewed entry212, sequence3, exact SGD cross-reference; independent authority snapshots | supports | S288c source identity is verified. Experimental laboratory HA constructs are not asserted to have identical sequences to the untagged source protein. |
| projection | data/pathways/phospholipids-degradation.yaml; pages/records/WikiPathways_WP71.html; Complete maintained record and regenerated component/evidence tables; all target KGX edges | supports | Read the complete target and projection. Compared all9 KGX edge endpoints, evidence arrays and endpoint qualifiers to maintained inputs. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phospholipids-sources.json; Claim-specific primary methods/results and exact native source objects; retained source hashes and library publication state | supports | Selected source bytes and provenance are retained. Failed or deferred Drive publication is not shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- This is the retained Spo14 branch, not every WP71 reaction.
- HA constructs and fluorescent substrates limit direct generalization to native untagged proteins and all natural lipid species.
- No full construct sequence correspondence, recruitment mechanism or absolute PIP2 requirement is asserted.
- Only this target is assessed. Remaining corpus entries require their own scientific review.
- Selected imports are durable locally; only explicitly verified library receipts establish publication.
- No native status promotion is implied. Historical reviews remain immutable.
- An initial batch test run exposed the obsolete glycogen product-ID assertion and was stopped. The isolated failure was confirmed, the independently supported expected ID was updated, and the full suite was rerun.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T103110Z-phospholipids-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Yeast Spo14 phospholipid hydrolysis: balanced chemistry and construct-qualified
  regulation'
started_at: '2026-12-10T10:30:56Z'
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
summary: The retained Spo14 module has balanced Rhea-supported material flow, explicit
  native membership, and primary-supported HA-construct catalysis and PIP2 activation.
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
  - path: data/pathways/phospholipids-degradation.yaml
    sha256: b4cdfa6984226ef33c1039517c1e665d5ed895e8411436253b9910b852a802e3
    role: target
  - path: research/causal_graphs/2026-12-10/phospholipids-sources.json
    sha256: f7ed77a3828fc5604a3fd715d3ec4db781277264ce5a8ee57d058bbe97d7efe1
    role: context
targets:
- target_id: WikiPathways:WP71
  path: data/pathways/phospholipids-degradation.yaml
  label: Phospholipids degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phospholipids-degradation.yaml
    role: maintained scientific pathway record
scope:
  description: Complete selected microbial pathway record and generated graph, with
    bidirectional source coverage checks.
  selection: One exact target from the frozen285-record corpus; no corpus-wide verdict.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP71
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
  - WikiPathways:WP71
- check_id: gate-2
  name: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - WikiPathways:WP71
- check_id: gate-3
  name: just validate-history
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - WikiPathways:WP71
- check_id: gate-4
  name: just check-pages
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - WikiPathways:WP71
- check_id: gate-5
  name: just validate
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - WikiPathways:WP71
- check_id: gate-6
  name: just test
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just test
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2840.66s (0:47:20) ===========
  target_ids:
  - WikiPathways:WP71
- check_id: gate-7
  name: just lint
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  summary: All checks passed after updating the existing glycogen identity regression.
  target_ids:
  - WikiPathways:WP71
- check_id: gate-8
  name: just render-pages
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  summary: Rendered all285 records; all four updated component/evidence tables read.
  target_ids:
  - WikiPathways:WP71
- check_id: gate-9
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch2/kgx
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch2/kgx
  summary: All50 batch edges preserve maintained endpoints, evidence arrays and construct
    qualifiers.
  target_ids:
  - WikiPathways:WP71
- check_id: gate-10
  name: git diff --check
  status: passed
  required: true
  exit_code: 0
  command: git diff --check
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP71
evidence:
- evidence_id: native
  kind: database
  reference: WikiPathways:WP71
  locator: Exact WP71_r20260926102110 GPML, full data-node/interaction/group/comment
    inventory; SHA2564f47195c00087954a101bee443f5ae9a87c40c7a0f8c0d64f5496a61a4b624cf
  summary: The retained interaction is Spo14-mediated phosphatidylcholine hydrolysis.
    The broader diagram includes other branches; the previously excluded ISC1/PC assignment
    is not restored.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: chemistry
  kind: database
  reference: RHEA:14446; CHEBI:57643; CHEBI:58608
  locator: Complete native Rhea142 family14445 and reaction sides; independent ChEBI255
    SemanticSQL terms and formulas; chebi-authority-additions.json
  summary: Five unit material edges use the independently verified lipid protonation
    states. The former mixed-state equation had excess hydrogen and charge; corrected
    generic-lipid equation balances. Original diagram assertions remain traceable
    without false exact synonyms.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: catalysis
  kind: primary_source
  reference: PMID:9425156; DOI:10.1083/jcb.140.1.81
  locator: Full PMC2132601 article; plasmid construction, immunoprecipitation and
    PLD assays; Results; TableI
  summary: Tagged Spo14 preparations converted fluorescent PC to fluorescent PA. HA
    insertion and mutant comparisons are qualified; the assay does not determine all
    natural lipid species or their ionic states.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: activation
  kind: primary_source
  reference: PMID:10545103; DOI:10.1093/emboj/18.21.5911
  locator: Full publisher article, yeast assay methods, TableI; original Fig7A-B visually
    inspected
  summary: PIP2 elevated activity of immunoprecipitated HA-Spo14. Two motif mutants
    retained similar basal activity but reduced stimulation. Activation is distinguished
    from absolute dependence, substrate consumption and localization.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: identity
  kind: authority
  reference: UniProtKB:P36126; data/identifier_authorities/ontology.json
  locator: Reviewed entry212, sequence3, exact SGD cross-reference; independent authority
    snapshots
  summary: S288c source identity is verified. Experimental laboratory HA constructs
    are not asserted to have identical sequences to the untagged source protein.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phospholipids-degradation.yaml; pages/records/WikiPathways_WP71.html
  locator: Complete maintained record and regenerated component/evidence tables; all
    target KGX edges
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
  summary: Read the complete target and projection. Compared all9 KGX edge endpoints,
    evidence arrays and endpoint qualifiers to maintained inputs.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phospholipids-sources.json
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
  topic: Exact retained branch and native membership
  summary: Issued WP71 interaction identity is preserved; explicit membership covers
    the retained Spo14 branch. Other diagram branches are outside this bounded record.
  evidence_ids:
  - native
  - identity
  outcome: supported
  target_ids:
  - WikiPathways:WP71
- assessment_id: material
  area: graph
  topic: Chemical states and direction
  summary: Rhea-supported hydrolysis has complete unit material coefficients and consistent
    lipid protonation. The original diagram assertions are retained as source statements,
    not identities between ionic states.
  evidence_ids:
  - chemistry
  - native
  outcome: supported
  target_ids:
  - WikiPathways:WP71
- assessment_id: causality
  area: evidence
  topic: Primary catalysis and activity stimulation
  summary: Separate primary edges distinguish tagged-construct catalysis and PIP2
    stimulation from unqualified database catalysis. Activator stoichiometry and channeling
    are not inferred.
  evidence_ids:
  - catalysis
  - activation
  dimensions:
  - name: assay_construct
    value: Immunoprecipitated HA-Spo14; distinct experiments
    definition: The primary preparations are tagged laboratory constructs; mutant
      comparisons have separate scope.
    evidence_ids:
    - catalysis
    - activation
  - name: substrate_scope
    value: BODIPY-PC vesicles; PIP2 lipid class
    definition: Fluorescent assay substrates do not establish every natural acyl-chain
      specificity.
    evidence_ids:
    - catalysis
    - activation
  outcome: supported
  target_ids:
  - WikiPathways:WP71
- assessment_id: projection
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The regenerated component/evidence projection and KGX preserve the curated
    biological scope and construct qualifiers.
  target_ids:
  - WikiPathways:WP71
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- This is the retained Spo14 branch, not every WP71 reaction.
- HA constructs and fluorescent substrates limit direct generalization to native untagged
  proteins and all natural lipid species.
- No full construct sequence correspondence, recruitment mechanism or absolute PIP2
  requirement is asserted.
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
