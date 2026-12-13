# Yeast folate reaction chemistry and compartment evidence

- Review: 20261213T202602Z-folate-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T19:40:44Z
- Finished UTC: 2026-12-13T20:26:02Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 136-edge graph has 68 verified material coefficients across 14 balanced activities and three explicit handoffs. Four mixed folate representations are replaced by exact charged stereospecific monoglutamates. Two contradictory MIS1 cytoplasmic assertions are removed; mitochondrial support, computational activity compartments and physical protein locations remain separately qualified.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bee2af582cd6802190b2cedf2f973328d2f9063.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-697 | data/pathways/folate-interconversions.yaml | maintained | folate interconversions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-697 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-697 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-697 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-697 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-697 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-697 | ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-697 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-697 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-697 | All 22 target mapping identities are unchanged; refreshed source locators resolve to exact original UniProt cross-references. All other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch98/kgx | passed | True | gomodel:YeastPathways_PWY3O-697 | All 136 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-697 | No whitespace errors. |

## Scientific And Domain Assessments

### Consistent explicit folate chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY3O-697.

The monoglutamate representation is a formal enzyme-chemistry convention. Four corrected endpoints, all 68 coefficients and three handoffs are independently supported; the retained reverse ligase representation is not a claim of unique physiological flux.

### MIS1 contradiction and other localization assertions

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-697.

Two conflicting imported cytoplasmic MIS1 activity locations are removed; three separately supported mitochondrial activity locations remain. Other computational compartments and physical protein locations retain their own evidence scope.

### Named catalysts and preparation limits

identity: supported. Targets: gomodel:YeastPathways_PWY3O-697.

Named assignments retain exact SGD–UniProt mappings. MET12 donor specificity is not resolved by the inspected abstract; its selected NADH branch remains a qualified database annotation. MET13 is NADPH-specific in the inspected evidence and is distinguished from the engineered chimera.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-697.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | GO-CAM YeastPathways_PWY3O-697; Rhea 142; ChEBI 255; gomodel-source-reading-receipt.json; gomodel-replay.json; rhea-replay.json; draft-graph-balances.json | supports | All 225 model individuals and 131 original facts were inspected; 103 retained baseline assertions replayed exactly. Corrected material endpoints use independent Rhea/ChEBI support. All 68 material roles and 14 actual reactions balance; the glycine-cleavage net is explicitly derived from three component equations. |
| protein | Current original UniProt entries for MIS1, ADE3, MTD1, MET12, MET13, DFR1, SHM1/2, CDC21 and glycine-cleavage components; Complex Portal CPX-1268; protein-reading-receipt.json; complex-reading-receipt.json; exact selected comment and SGD cross-reference locators | supports | Exact gene/protein mappings and catalytic/cofactor annotations were inspected. CPX-1268 composition is curator inference; reported component stoichiometries are not treated as native assembly measurements. Physical protein locations do not establish every activity compartment. |
| primary | https://pubmed.ncbi.nlm.nih.gov/3528153/; https://pubmed.ncbi.nlm.nih.gov/10600168/; https://pubmed.ncbi.nlm.nih.gov/11729203/; Original Europe PMC core JSON complete abstracts; primary-reading-progress.json | supports | MIS1 activity co-purification and mitochondrial fractionation, MET12/MET13 disruption/complementation and functional extracts, and MET13 NADPH/AdoMet sensitivity support bounded claims. The Arabidopsis/yeast chimera remains distinct; full methods and exact native strain/construct sequence were not inspected. |
| projection | data/pathways/folate-interconversions.yaml; pages/records/gomodel_YeastPathways_PWY3O-697.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 136 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/folate-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Folate monoglutamates provide formal reaction chemistry, not measured cellular polyglutamate-chain distributions.
- Several molecular assignments, cofactors and activity compartments remain computational or similarity-based annotations.
- The selected primary yeast studies are abstract-only; exact experimental strain/construct and the MET13 erratum body remain unverified.
- The MET12 NADH branch is independently annotated but donor specificity is not established by the inspected primary abstract.
- Glycine-cleavage complex composition is curator-inferred; native assembly stoichiometry is not measured.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 21 balanced reactions and 96 exact material roles. Add two aromatic-amino-acid feedback edges, correct four folate chemical identities, remove two contradictory MIS1 compartments, and preserve primary preparation and computational-evidence limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T202602Z-folate-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast folate reaction chemistry and compartment evidence
started_at: '2026-12-13T19:40:44Z'
finished_at: '2026-12-13T20:26:02Z'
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
summary: The 136-edge graph has 68 verified material coefficients across 14 balanced
  activities and three explicit handoffs. Four mixed folate representations are replaced
  by exact charged stereospecific monoglutamates. Two contradictory MIS1 cytoplasmic
  assertions are removed; mitochondrial support, computational activity compartments
  and physical protein locations remain separately qualified.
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
  - path: data/pathways/folate-interconversions.yaml
    sha256: 3fbdb648a6789b65e307c8817ecce0886c7e43f46ca8127de3eb3cfbf1422843
    role: target
  - path: research/causal_graphs/2026-12-10/folate-yeast-sources.json
    sha256: 51201aeaff769eb85de2c15f2ad61b73eabfbd5626f366a84ac2417a9311e3e1
    role: context
  - path: research/causal_graphs/2026-12-10/ninety-eighth-batch-authority-additions.json
    sha256: 8271cd5591c2789c8f0b324bd4123e771ef05521d4c7cefdb94f0bfadeef260e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-697
  path: data/pathways/folate-interconversions.yaml
  label: folate interconversions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/folate-interconversions.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-697
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All 22 target mapping identities are unchanged; refreshed source locators
    resolve to exact original UniProt cross-references. All other parsed export rows
    remain unchanged.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch98/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch98/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 136 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
evidence:
- evidence_id: native
  kind: database
  reference: GO-CAM YeastPathways_PWY3O-697; Rhea 142; ChEBI 255
  locator: gomodel-source-reading-receipt.json; gomodel-replay.json; rhea-replay.json;
    draft-graph-balances.json
  summary: All 225 model individuals and 131 original facts were inspected; 103 retained
    baseline assertions replayed exactly. Corrected material endpoints use independent
    Rhea/ChEBI support. All 68 material roles and 14 actual reactions balance; the
    glycine-cleavage net is explicitly derived from three component equations.
  accessed_at: '2026-12-13T20:26:02Z'
  support: supports
- evidence_id: protein
  kind: database
  reference: Current original UniProt entries for MIS1, ADE3, MTD1, MET12, MET13,
    DFR1, SHM1/2, CDC21 and glycine-cleavage components; Complex Portal CPX-1268
  locator: protein-reading-receipt.json; complex-reading-receipt.json; exact selected
    comment and SGD cross-reference locators
  summary: Exact gene/protein mappings and catalytic/cofactor annotations were inspected.
    CPX-1268 composition is curator inference; reported component stoichiometries
    are not treated as native assembly measurements. Physical protein locations do
    not establish every activity compartment.
  accessed_at: '2026-12-13T20:26:02Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/3528153/; https://pubmed.ncbi.nlm.nih.gov/10600168/;
    https://pubmed.ncbi.nlm.nih.gov/11729203/
  locator: Original Europe PMC core JSON complete abstracts; primary-reading-progress.json
  summary: MIS1 activity co-purification and mitochondrial fractionation, MET12/MET13
    disruption/complementation and functional extracts, and MET13 NADPH/AdoMet sensitivity
    support bounded claims. The Arabidopsis/yeast chimera remains distinct; full methods
    and exact native strain/construct sequence were not inspected.
  accessed_at: '2026-12-13T20:26:02Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/folate-interconversions.yaml; pages/records/gomodel_YeastPathways_PWY3O-697.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T20:26:02Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 136 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/folate-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T20:26:02Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Consistent explicit folate chemistry
  outcome: supported
  summary: The monoglutamate representation is a formal enzyme-chemistry convention.
    Four corrected endpoints, all 68 coefficients and three handoffs are independently
    supported; the retained reverse ligase representation is not a claim of unique
    physiological flux.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- assessment_id: compartments
  area: evidence
  topic: MIS1 contradiction and other localization assertions
  outcome: supported
  summary: Two conflicting imported cytoplasmic MIS1 activity locations are removed;
    three separately supported mitochondrial activity locations remain. Other computational
    compartments and physical protein locations retain their own evidence scope.
  evidence_ids:
  - native
  - protein
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- assessment_id: catalysts
  area: identity
  topic: Named catalysts and preparation limits
  outcome: supported
  summary: Named assignments retain exact SGD–UniProt mappings. MET12 donor specificity
    is not resolved by the inspected abstract; its selected NADH branch remains a
    qualified database annotation. MET13 is NADPH-specific in the inspected evidence
    and is distinguished from the engineered chimera.
  evidence_ids:
  - protein
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Folate monoglutamates provide formal reaction chemistry, not measured cellular polyglutamate-chain
  distributions.
- Several molecular assignments, cofactors and activity compartments remain computational
  or similarity-based annotations.
- The selected primary yeast studies are abstract-only; exact experimental strain/construct
  and the MET13 erratum body remain unverified.
- The MET12 NADH branch is independently annotated but donor specificity is not established
  by the inspected primary abstract.
- Glycine-cleavage complex composition is curator-inferred; native assembly stoichiometry
  is not measured.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 21 balanced reactions
  and 96 exact material roles. Add two aromatic-amino-acid feedback edges, correct
  four folate chemical identities, remove two contradictory MIS1 compartments, and
  preserve primary preparation and computational-evidence limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
