# Petrobactin causal graph scientific assessment

- Review: 20261213T161720Z-petrobactin-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T15:22:24Z
- Finished UTC: 2026-12-13T16:17:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

All 94 original petrobactin graph edges are retained with 54 explicit material coefficients, the source-defined AsbF dimer count and 12 intermediate handoffs. Native chemical connectivity and source-specific protein forms are preserved. The physiological carrier-maturation catalyst remains unassigned, so the full native causal mechanism is evidence-limited.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6289 | data/pathways/petrobactin-biosynthesis.yaml | maintained | petrobactin biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6289 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6289 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6289 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6289 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6289 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6289 | ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) =========== |
| just lint | passed | True | MetaCyc:PWY-6289 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6289 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6289 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch95/kgx | passed | True | MetaCyc:PWY-6289 | All 94 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6289 | No whitespace errors. |

## Scientific And Domain Assessments

### Native and experimental identities

identity: supported. Targets: MetaCyc:PWY-6289.

Six versioned Sterne proteins are distinct from recombinant preparations and species-level UniProt entries. Current AsbA and AsbD accessions retain the older identifiers as secondary aliases with exact native sequence matches. AsbB and AsbE retain their two- and four-residue N-terminal differences. Figure Ames labels do not override the primary Sterne Methods context.

### Material roles and intermediate handoffs

graph: supported. Targets: MetaCyc:PWY-6289.

Nine selected directed Rhea activities have independent elemental and charge balance with the unchanged carrier remainder accounted for separately. Five native terminal material roles preserve CPD-9985 connectivity and the independently supported holo-carrier state. Equal formula and charge do not make ChEBI:142778 the same product. Twelve exact intermediate handoffs preserve convergent in vitro branches without selecting an intracellular order.

### Catalyst and preparation scope

evidence: concern. Targets: MetaCyc:PWY-6289.

AsbF solution dimer evidence, preferred bound Mn and separate biochemical/crystallographic preparations are qualified. AsbB dimer evidence is retained on its gene-product role without inventing a complex identifier or monomer sufficiency. The generic apo-to-holo carrier activity has no inspected physiological Sterne catalyst assignment.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6289.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### carrier-maturation-catalyst: Physiological carrier-maturation catalyst remains unassigned

major / open / confirmed; issue key: petrobactin-20261212-native-carrier-maturation.

The selected native route includes RHEA:48405 carrier phosphopantetheinylation but no inspected source identifies its physiological Sterne catalyst. A generic reaction, carrier-state chemistry or recombinant reconstitution does not supply that organism-specific causal assignment. This is an evidence gap, not evidence that maturation is absent.

## Recommended Actions And Acceptance Checks

### verify-native-carrier-maturation

Inspect published strain-specific evidence for the physiological carrier-maturation assignment and preserve the explicit unknown unless that evidence supports a native causal edge.

- Verify the published source organism, protein identity and causal assignment independently of heterologous laboratory reconstitution.
- Save any supported correction through native history and a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected native MetaCyc XML, ChEBI 255 and Rhea 142 source statements; native-source-index.json; native-reading-receipt.json; chemical-reading-receipt.json; rhea-replay.json; graph-role-checks.json | supports | Nine selected directed Rhea activities have independent elemental and charge balance with the unchanged carrier remainder accounted for separately. Five native terminal material roles preserve CPD-9985 connectivity and the independently supported holo-carrier state. Equal formula and charge do not make ChEBI:142778 the same product. Twelve exact intermediate handoffs preserve convergent in vitro branches without selecting an intracellular order. |
| identity | Selected Sterne GenPept, ENA and current UniProt sources; protein-identity-reading.jsonl; protein-reading-receipt.json; uniprot-scientific-reading.jsonl | supports | Six versioned Sterne proteins are distinct from recombinant preparations and species-level UniProt entries. Current AsbA and AsbD accessions retain the older identifiers as secondary aliases with exact native sequence matches. AsbB and AsbE retain their two- and four-residue N-terminal differences. Figure Ames labels do not override the primary Sterne Methods context. |
| primary | PMID:22408253; PMID:18955706; PMID:17346033; primary-reading-progress.json; selected original PDF/HTML and Figure 1 | supports | AsbF solution dimer evidence, preferred bound Mn and separate biochemical/crystallographic preparations are qualified. AsbB dimer evidence is retained on its gene-product role without inventing a complex identifier or monomer sufficiency. The generic apo-to-holo carrier activity has no inspected physiological Sterne catalyst assignment. |
| projection | data/pathways/petrobactin-biosynthesis.yaml; pages/records/MetaCyc_PWY-6289.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 94 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/petrobactin-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The physiological apo-carrier activation catalyst remains unassigned.
- The early AsbC/D/E paper was available only as an abstract and the later AsbB supplement was not recovered.
- The selected terminal product differs in arm connectivity from ChEBI:142778; no exact terminal Rhea equivalence is asserted.
- Convergent in vitro branches do not establish a unique intracellular order; native assembly and complete tagged-construct equality remain limited.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 183 original edge triples are preserved. Existing 106 material coefficients, the AsbF dimer count and 23 intermediate handoffs were checked. Nine selected Rhea activities have formal balances; a full formula-balance claim for twelve native bacillibactin activities is not made. Tagged preparations, upstream annotation-only roles, current UniProt consolidation, distinct protein starts and the petrobactin product connectivity conflict remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T161720Z-petrobactin-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Petrobactin causal graph scientific assessment
started_at: '2026-12-13T15:22:24Z'
finished_at: '2026-12-13T16:17:20Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: All 94 original petrobactin graph edges are retained with 54 explicit material
  coefficients, the source-defined AsbF dimer count and 12 intermediate handoffs.
  Native chemical connectivity and source-specific protein forms are preserved. The
  physiological carrier-maturation catalyst remains unassigned, so the full native
  causal mechanism is evidence-limited.
source:
  git_revision: d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2bc418432f0af6454951ba766f7ec53bc454ca66a9e3177f69a0823f9ddffcec
    role: context
  - path: data/pathways/petrobactin-biosynthesis.yaml
    sha256: 1e70e476786917f937e7be89e528ad8f37a59c95bea99936af98f4679822eea0
    role: target
  - path: research/causal_graphs/2026-12-10/ninety-fifth-batch-authority-additions.json
    sha256: 28e2b7b412441ab5da75c2f9c728cdf83b224b39db5271dc8fff26ae6b834019
    role: context
  - path: research/causal_graphs/2026-12-10/petrobactin-bacteria-sources.json
    sha256: e293c3c21f6ffca918aac9f8b52e91b6101f6c9a693d1f57c9d655de14b8b4c3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6289
  path: data/pathways/petrobactin-biosynthesis.yaml
  label: petrobactin biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/petrobactin-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6289
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6289
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6289
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6289
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6289
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6289
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) ===========
  target_ids:
  - MetaCyc:PWY-6289
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6289
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6289
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-6289
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch95/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch95/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 94 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6289
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6289
evidence:
- evidence_id: native
  kind: database
  reference: Selected native MetaCyc XML, ChEBI 255 and Rhea 142 source statements
  locator: native-source-index.json; native-reading-receipt.json; chemical-reading-receipt.json;
    rhea-replay.json; graph-role-checks.json
  summary: Nine selected directed Rhea activities have independent elemental and charge
    balance with the unchanged carrier remainder accounted for separately. Five native
    terminal material roles preserve CPD-9985 connectivity and the independently supported
    holo-carrier state. Equal formula and charge do not make ChEBI:142778 the same
    product. Twelve exact intermediate handoffs preserve convergent in vitro branches
    without selecting an intracellular order.
  accessed_at: '2026-12-13T16:17:20Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Selected Sterne GenPept, ENA and current UniProt sources
  locator: protein-identity-reading.jsonl; protein-reading-receipt.json; uniprot-scientific-reading.jsonl
  summary: Six versioned Sterne proteins are distinct from recombinant preparations
    and species-level UniProt entries. Current AsbA and AsbD accessions retain the
    older identifiers as secondary aliases with exact native sequence matches. AsbB
    and AsbE retain their two- and four-residue N-terminal differences. Figure Ames
    labels do not override the primary Sterne Methods context.
  accessed_at: '2026-12-13T16:17:20Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:22408253; PMID:18955706; PMID:17346033
  locator: primary-reading-progress.json; selected original PDF/HTML and Figure 1
  summary: AsbF solution dimer evidence, preferred bound Mn and separate biochemical/crystallographic
    preparations are qualified. AsbB dimer evidence is retained on its gene-product
    role without inventing a complex identifier or monomer sufficiency. The generic
    apo-to-holo carrier activity has no inspected physiological Sterne catalyst assignment.
  accessed_at: '2026-12-13T16:17:20Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/petrobactin-biosynthesis.yaml; pages/records/MetaCyc_PWY-6289.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T16:17:20Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 94 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/petrobactin-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T16:17:20Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Native and experimental identities
  outcome: supported
  summary: Six versioned Sterne proteins are distinct from recombinant preparations
    and species-level UniProt entries. Current AsbA and AsbD accessions retain the
    older identifiers as secondary aliases with exact native sequence matches. AsbB
    and AsbE retain their two- and four-residue N-terminal differences. Figure Ames
    labels do not override the primary Sterne Methods context.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6289
- assessment_id: material
  area: graph
  topic: Material roles and intermediate handoffs
  outcome: supported
  summary: Nine selected directed Rhea activities have independent elemental and charge
    balance with the unchanged carrier remainder accounted for separately. Five native
    terminal material roles preserve CPD-9985 connectivity and the independently supported
    holo-carrier state. Equal formula and charge do not make ChEBI:142778 the same
    product. Twelve exact intermediate handoffs preserve convergent in vitro branches
    without selecting an intracellular order.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY-6289
- assessment_id: function
  area: evidence
  topic: Catalyst and preparation scope
  outcome: concern
  summary: AsbF solution dimer evidence, preferred bound Mn and separate biochemical/crystallographic
    preparations are qualified. AsbB dimer evidence is retained on its gene-product
    role without inventing a complex identifier or monomer sufficiency. The generic
    apo-to-holo carrier activity has no inspected physiological Sterne catalyst assignment.
  evidence_ids:
  - identity
  - primary
  - native
  target_ids:
  - MetaCyc:PWY-6289
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6289
  evidence_ids:
  - projection
findings:
- finding_id: carrier-maturation-catalyst
  issue_key: petrobactin-20261212-native-carrier-maturation
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Physiological carrier-maturation catalyst remains unassigned
  description: The selected native route includes RHEA:48405 carrier phosphopantetheinylation
    but no inspected source identifies its physiological Sterne catalyst. A generic
    reaction, carrier-state chemistry or recombinant reconstitution does not supply
    that organism-specific causal assignment. This is an evidence gap, not evidence
    that maturation is absent.
  target_ids:
  - MetaCyc:PWY-6289
  field_paths:
  - reactions
  - mechanistic_edges
  evidence_ids:
  - native
  - primary
  - identity
  normalization_reason: A required native preparation step has chemical support but
    lacks an organism-specific causal agent.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/petrobactin-biosynthesis.yaml
    role: maintained pathway record
actions:
- action_id: verify-native-carrier-maturation
  description: Inspect published strain-specific evidence for the physiological carrier-maturation
    assignment and preserve the explicit unknown unless that evidence supports a native
    causal edge.
  finding_ids:
  - carrier-maturation-catalyst
  target_ids:
  - MetaCyc:PWY-6289
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/petrobactin-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify the published source organism, protein identity and causal assignment independently
    of heterologous laboratory reconstitution.
  - Save any supported correction through native history and a successor scientific
    assessment.
limitations:
- Agent self-review, not independent or human approval.
- The physiological apo-carrier activation catalyst remains unassigned.
- The early AsbC/D/E paper was available only as an abstract and the later AsbB supplement
  was not recovered.
- The selected terminal product differs in arm connectivity from ChEBI:142778; no
  exact terminal Rhea equivalence is asserted.
- Convergent in vitro branches do not establish a unique intracellular order; native
  assembly and complete tagged-construct equality remain limited.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 183 original edge triples
  are preserved. Existing 106 material coefficients, the AsbF dimer count and 23 intermediate
  handoffs were checked. Nine selected Rhea activities have formal balances; a full
  formula-balance claim for twelve native bacillibactin activities is not made. Tagged
  preparations, upstream annotation-only roles, current UniProt consolidation, distinct
  protein starts and the petrobactin product connectivity conflict remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
