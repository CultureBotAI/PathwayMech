# Scientific self-review of PathBank fructoselysine and psicoselysine degradation

- Review: 20261211T132058Z-fructoselysine-pathbank-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T12:37:36Z
- Finished UTC: 2026-12-11T13:20:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Thirty edges retain the three-step E. coli pathway with corrected native-source attributions and balanced ionic chemistry. The complete recovered BioPAX original supports controller, assembly and membership statements; exact chemistry, order and localization retain their independent evidence sources.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 47230fa206965a0ec48751e3ae89703311ba6ba2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002063 | data/pathways/fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml | maintained | Fructoselysine and Psicoselysine Degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002063 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002063 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002063 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002063 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002063 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002063 | ========== 8252 passed, 3 skipped, 12 warnings in 2128.53s (0:35:28) =========== |
| just lint | passed | True | PathBank:SMP0002063 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002063 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002063 | Regenerated mapping export is byte-identical; six source-scoped protein mappings preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch34/kgx | passed | True | PathBank:SMP0002063 | All 30 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002063 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0002063.

Native species562 and exact UniProt accessions establish source identity, not assay background. BL21-derived constructs remain distinct from current K-12 proteins; FrlC275/276 and FrlB historical starts are qualified. Native complexes declare8/12 copies, while primary gel filtration gives only indirect assembly estimates.

### Material chemistry and pathway direction

graph: supported. Targets: PathBank:SMP0002063.

Original pathwayComponent fields include three reactions and three controllers. Native nextStep and cellularLocation are absent across all106objects. Shared compound nodes plus independent primary chemistry support handoffs. The epimerase input is mislabeled/underspecified; native ATP/ADP/betaG6P neutral forms require explicit ionic normalization.

### Bounded primary causal evidence

evidence: supported. Targets: PathBank:SMP0002063.

Complete2002 indexed Methods/results/captions and the original2004 full text/five figures support ATP-dependent C6 phosphorylation, reversible deglycation and epimerization, alternative metals and zinc effects. Native beta-specific FrlB output is retained without claiming that the primary coupled assay resolves exclusive anomer use.

### Bidirectional source coverage

completeness: supported. Targets: PathBank:SMP0002063.

All23 baseline edges have dispositions.30 final edges contain11 balanced material roles, three added core memberships, two corrected handoffs, three catalytic assignments, two assemblies, four alternative metal relations, two inhibition edges and three corrected computational locations.20 participants, three reactions and three preserved protein mappings.

### Unresolved primary and preparation scope

evidence: unknown. Targets: PathBank:SMP0002063.

No false native Rhea cross-reference, ordering or location is retained. Exact intermediate chemistry comes from independent evidence; no exact mapping is added to underspecified native chemical nodes. Cytosolic localization is computational external annotation. In vitro metal effects do not establish physiological occupancy, binding stoichiometry or direct zinc binding.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002063.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | PathBank:SMP0002063 / PW002049.owl; seven external MetaCyc22.5 chemical/protein frames; UniProt P45541/P45543/P0AC00; Rhea28378/28382/28390; ChEBI255; PMID:12147680,14641112; All106 original BioPAX objects; independent exact XML/JSON/Rhea evidence; complete indexed2002 scientific body and captions; original six-page2004 PDF and five figures. | supports | Original pathwayComponent fields include three reactions and three controllers. Native nextStep and cellularLocation are absent across all106objects. Shared compound nodes plus independent primary chemistry support handoffs. The epimerase input is mislabeled/underspecified; native ATP/ADP/betaG6P neutral forms require explicit ionic normalization. |
| identity | PathBank:SMP0002063 / PW002049.owl; seven external MetaCyc22.5 chemical/protein frames; UniProt P45541/P45543/P0AC00; Rhea28378/28382/28390; ChEBI255; PMID:12147680,14641112; All106 original BioPAX objects; independent exact XML/JSON/Rhea evidence; complete indexed2002 scientific body and captions; original six-page2004 PDF and five figures. | supports | Native species562 and exact UniProt accessions establish source identity, not assay background. BL21-derived constructs remain distinct from current K-12 proteins; FrlC275/276 and FrlB historical starts are qualified. Native complexes declare8/12 copies, while primary gel filtration gives only indirect assembly estimates. |
| primary | PathBank:SMP0002063 / PW002049.owl; seven external MetaCyc22.5 chemical/protein frames; UniProt P45541/P45543/P0AC00; Rhea28378/28382/28390; ChEBI255; PMID:12147680,14641112; All106 original BioPAX objects; independent exact XML/JSON/Rhea evidence; complete indexed2002 scientific body and captions; original six-page2004 PDF and five figures. | supports | Complete2002 indexed Methods/results/captions and the original2004 full text/five figures support ATP-dependent C6 phosphorylation, reversible deglycation and epimerization, alternative metals and zinc effects. Native beta-specific FrlB output is retained without claiming that the primary coupled assay resolves exclusive anomer use. |
| boundaries | PathBank:SMP0002063 / PW002049.owl; seven external MetaCyc22.5 chemical/protein frames; UniProt P45541/P45543/P0AC00; Rhea28378/28382/28390; ChEBI255; PMID:12147680,14641112; All106 original BioPAX objects; independent exact XML/JSON/Rhea evidence; complete indexed2002 scientific body and captions; original six-page2004 PDF and five figures. | supports | No false native Rhea cross-reference, ordering or location is retained. Exact intermediate chemistry comes from independent evidence; no exact mapping is added to underspecified native chemical nodes. Cytosolic localization is computational external annotation. In vitro metal effects do not establish physiological occupancy, binding stoichiometry or direct zinc binding. |
| projection | data/pathways/fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml; pages/records/PathBank_SMP0002063.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 30 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fructoselysine-pathbank-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- No false native Rhea cross-reference, ordering or location is retained. Exact intermediate chemistry comes from independent evidence; no exact mapping is added to underspecified native chemical nodes. Cytosolic localization is computational external annotation. In vitro metal effects do not establish physiological occupancy, binding stoichiometry or direct zinc binding.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Sixty-nine edges include twenty-two balanced material roles across two source-specific three-reaction pathways. One exact Rhea master authority was added; all prior terms and six protein mappings were preserved. Native PathBank corrections, beta-product boundaries, experimental constructs, computational localization and regulatory inference remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T132058Z-fructoselysine-pathbank-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of PathBank fructoselysine and psicoselysine degradation
started_at: '2026-12-11T12:37:36Z'
finished_at: '2026-12-11T13:20:58Z'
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
summary: Thirty edges retain the three-step E. coli pathway with corrected native-source
  attributions and balanced ionic chemistry. The complete recovered BioPAX original
  supports controller, assembly and membership statements; exact chemistry, order
  and localization retain their independent evidence sources.
source:
  git_revision: 47230fa206965a0ec48751e3ae89703311ba6ba2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 851ef0af1be291a882f0ab2a8c1a73975cb0f7b839157edd999e534859666271
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml
    sha256: e8100242fcc06a2d4ff4c8424cb7e6af2ba8581b306881c9a23390ed2771eab7
    role: target
  - path: research/causal_graphs/2026-12-10/fructoselysine-pathbank-sources.json
    sha256: ab4c77c973677cc402f196b512044935b77bc5db131992d38e0ae7a8e7910f12
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-fourth-batch-authority-additions.json
    sha256: 425ef6efeeec1e04eb4ff474e934b0344ad518ba67e5a7a65f4bc1933b254d41
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0002063
  path: data/pathways/fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml
  label: Fructoselysine and Psicoselysine Degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002063
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002063
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002063
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002063
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002063
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002063
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2128.53s (0:35:28) ===========
  target_ids:
  - PathBank:SMP0002063
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002063
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002063
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated mapping export is byte-identical; six source-scoped protein
    mappings preserved.
  target_ids:
  - PathBank:SMP0002063
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch34/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch34/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 30 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002063
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002063
evidence:
- evidence_id: native
  kind: database
  reference: PathBank:SMP0002063 / PW002049.owl; seven external MetaCyc22.5 chemical/protein
    frames; UniProt P45541/P45543/P0AC00; Rhea28378/28382/28390; ChEBI255; PMID:12147680,14641112
  locator: All106 original BioPAX objects; independent exact XML/JSON/Rhea evidence;
    complete indexed2002 scientific body and captions; original six-page2004 PDF and
    five figures.
  summary: Original pathwayComponent fields include three reactions and three controllers.
    Native nextStep and cellularLocation are absent across all106objects. Shared compound
    nodes plus independent primary chemistry support handoffs. The epimerase input
    is mislabeled/underspecified; native ATP/ADP/betaG6P neutral forms require explicit
    ionic normalization.
  accessed_at: '2026-12-11T13:20:58Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: PathBank:SMP0002063 / PW002049.owl; seven external MetaCyc22.5 chemical/protein
    frames; UniProt P45541/P45543/P0AC00; Rhea28378/28382/28390; ChEBI255; PMID:12147680,14641112
  locator: All106 original BioPAX objects; independent exact XML/JSON/Rhea evidence;
    complete indexed2002 scientific body and captions; original six-page2004 PDF and
    five figures.
  summary: Native species562 and exact UniProt accessions establish source identity,
    not assay background. BL21-derived constructs remain distinct from current K-12
    proteins; FrlC275/276 and FrlB historical starts are qualified. Native complexes
    declare8/12 copies, while primary gel filtration gives only indirect assembly
    estimates.
  accessed_at: '2026-12-11T13:20:58Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PathBank:SMP0002063 / PW002049.owl; seven external MetaCyc22.5 chemical/protein
    frames; UniProt P45541/P45543/P0AC00; Rhea28378/28382/28390; ChEBI255; PMID:12147680,14641112
  locator: All106 original BioPAX objects; independent exact XML/JSON/Rhea evidence;
    complete indexed2002 scientific body and captions; original six-page2004 PDF and
    five figures.
  summary: Complete2002 indexed Methods/results/captions and the original2004 full
    text/five figures support ATP-dependent C6 phosphorylation, reversible deglycation
    and epimerization, alternative metals and zinc effects. Native beta-specific FrlB
    output is retained without claiming that the primary coupled assay resolves exclusive
    anomer use.
  accessed_at: '2026-12-11T13:20:58Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PathBank:SMP0002063 / PW002049.owl; seven external MetaCyc22.5 chemical/protein
    frames; UniProt P45541/P45543/P0AC00; Rhea28378/28382/28390; ChEBI255; PMID:12147680,14641112
  locator: All106 original BioPAX objects; independent exact XML/JSON/Rhea evidence;
    complete indexed2002 scientific body and captions; original six-page2004 PDF and
    five figures.
  summary: No false native Rhea cross-reference, ordering or location is retained.
    Exact intermediate chemistry comes from independent evidence; no exact mapping
    is added to underspecified native chemical nodes. Cytosolic localization is computational
    external annotation. In vitro metal effects do not establish physiological occupancy,
    binding stoichiometry or direct zinc binding.
  accessed_at: '2026-12-11T13:20:58Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml;
    pages/records/PathBank_SMP0002063.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T13:20:58Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 30 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fructoselysine-pathbank-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T13:20:58Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Native species562 and exact UniProt accessions establish source identity,
    not assay background. BL21-derived constructs remain distinct from current K-12
    proteins; FrlC275/276 and FrlB historical starts are qualified. Native complexes
    declare8/12 copies, while primary gel filtration gives only indirect assembly
    estimates.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - PathBank:SMP0002063
- assessment_id: material
  area: graph
  topic: Material chemistry and pathway direction
  outcome: supported
  summary: Original pathwayComponent fields include three reactions and three controllers.
    Native nextStep and cellularLocation are absent across all106objects. Shared compound
    nodes plus independent primary chemistry support handoffs. The epimerase input
    is mislabeled/underspecified; native ATP/ADP/betaG6P neutral forms require explicit
    ionic normalization.
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0002063
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: Complete2002 indexed Methods/results/captions and the original2004 full
    text/five figures support ATP-dependent C6 phosphorylation, reversible deglycation
    and epimerization, alternative metals and zinc effects. Native beta-specific FrlB
    output is retained without claiming that the primary coupled assay resolves exclusive
    anomer use.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - PathBank:SMP0002063
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All23 baseline edges have dispositions.30 final edges contain11 balanced
    material roles, three added core memberships, two corrected handoffs, three catalytic
    assignments, two assemblies, four alternative metal relations, two inhibition
    edges and three corrected computational locations.20 participants, three reactions
    and three preserved protein mappings.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native E. coli species source, K-12 reference annotation and BL21 recombinant
      experiments retain separate evidence scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Original pathwayComponent fields include three reactions and three controllers.
      Native nextStep and cellularLocation are absent across all106objects. Shared
      compound nodes plus independent primary chemistry support handoffs. The epimerase
      input is mislabeled/underspecified; native ATP/ADP/betaG6P neutral forms require
      explicit ionic normalization.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All23 baseline edges have dispositions.30 final edges contain11 balanced
      material roles, three added core memberships, two corrected handoffs, three
      catalytic assignments, two assemblies, four alternative metal relations, two
      inhibition edges and three corrected computational locations.20 participants,
      three reactions and three preserved protein mappings.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original experiments, indexed primary text, formal chemistry and computational
      native annotations have distinct evidence strength.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - PathBank:SMP0002063
- assessment_id: limits
  area: evidence
  topic: Unresolved primary and preparation scope
  outcome: unknown
  summary: No false native Rhea cross-reference, ordering or location is retained.
    Exact intermediate chemistry comes from independent evidence; no exact mapping
    is added to underspecified native chemical nodes. Cytosolic localization is computational
    external annotation. In vitro metal effects do not establish physiological occupancy,
    binding stoichiometry or direct zinc binding.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0002063
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002063
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- No false native Rhea cross-reference, ordering or location is retained. Exact intermediate
  chemistry comes from independent evidence; no exact mapping is added to underspecified
  native chemical nodes. Cytosolic localization is computational external annotation.
  In vitro metal effects do not establish physiological occupancy, binding stoichiometry
  or direct zinc binding.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Sixty-nine edges
  include twenty-two balanced material roles across two source-specific three-reaction
  pathways. One exact Rhea master authority was added; all prior terms and six protein
  mappings were preserved. Native PathBank corrections, beta-product boundaries, experimental
  constructs, computational localization and regulatory inference remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
