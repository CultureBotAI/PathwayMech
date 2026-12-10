# Spermidine synthesis: balanced chemistry and qualified mature Spe2 evidence

- Review: 20261210T140849Z-spermidine-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T13:35:08Z
- Finished UTC: 2026-12-10T14:08:49Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The complete native model now has explicit balanced chemistry and pathway membership. Mature pyruvoyl Spe2, heterologous processing experiments and bounded aminopropyltransferase deletion evidence remain separately scoped.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f0a8096ebd4aeacfc80a40b758cb24c50309de57.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | data/pathways/spermidine-biosynthesis-i.yaml | maintained | spermidine biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2774.12s (0:46:14) =========== |
| just lint | passed | True | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch6/kgx | passed | True | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | All 21 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference proteins and mature state

identity: supported. Targets: gomodel:YeastPathways_BSUBPOLYAMSYN-PWY.

Exact SGD/UniProt identities and mature cofactor state are separated from heterologous experimental material.

### Balanced two-step pathway

graph: supported. Targets: gomodel:YeastPathways_BSUBPOLYAMSYN-PWY.

Both source-defined forward equations and the shared decarboxylated-SAM handoff are represented with explicit coefficients.

### Catalyst and cofactor support

evidence: supported. Targets: gomodel:YeastPathways_BSUBPOLYAMSYN-PWY.

Qualified Spe2 experiments and bounded deletion evidence support the stated activity links; source location inferences retain their lower evidence tier.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_BSUBPOLYAMSYN-PWY.

Every original GO-CAM fact is retained and inspected; additional exact membership and handoff edges are grounded in native objects.

### Remaining primary-source limits

evidence: unknown. Targets: gomodel:YeastPathways_BSUBPOLYAMSYN-PWY.

Original Spe2 figures and complete Spe3/Spe4 Methods remain unavailable; yeast processing, universal occupancy and growth essentiality are not asserted.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_BSUBPOLYAMSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| chemistry | gomodel:YeastPathways_BSUBPOLYAMSYN-PWY; RHEA:15982; RHEA:12722; Original model, complete facts/individuals and ECO0000245/GO_REF0000123; Rhea142 family/side/compound closure; ChEBI255 | supports | All 16 original source facts are retained; both equations balance atoms and charge with unit material coefficients. Membership and decarboxylated-SAM handoff imply no channeling or required protein complex. |
| identity | UniProtKB:P21182; UniProtKB:Q12074; GenBank:M38434.1; Complete three-entry UniProt query, exact SGD mappings, chain/PTM features; original GenBank AAA34421.1 translation | supports | Exact source identity and mature pyruvoyl state are verified. The 396-residue submitted SPE2 translation matches P21182, without proving the complete experimental vector or final termini. |
| spe2 | PMID:2266128; DOI:10.1016/S0021-9258(18)45708-0; Derived primary Experimental Procedures, Results, Discussion, TablesII/III and figure captions; original figures unavailable | supports | Purified recombinant activity, pulse-chase processing and reductive sequencing support the qualified Spe2 edges. Glu87-Ser88 cleavage and pyruvoyl alpha-chain assignment are distinct from the approximately half alanine-bearing chains; direct yeast processing was not demonstrated. |
| aminopropyltransferase | PMID:9073064; Complete indexed Europe PMC primary abstract; full Methods unavailable | supports | Deletion removes the respective enzyme activity. This supports the gene-activity link but does not establish a purified-enzyme mechanism, universal growth essentiality, or an unreported experimental construct. |
| projection | data/pathways/spermidine-biosynthesis-i.yaml; pages/records/gomodel_YeastPathways_BSUBPOLYAMSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 21 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/polyamines-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Spe2 primary figures unavailable; primary text and captions were inspected as derived web text.
- The inspected Spe2 processing experiments used heterologous expression and did not directly demonstrate processing in yeast.
- The purified Spe2 preparation was heterogeneous, so full precursor processing or cofactor occupancy is not asserted.
- Spe3/Spe4 evidence remains indexed-abstract-only; full assay conditions and purified constructs require follow-up.
- Cytosolic locations retain GO-CAM inference; handoff does not prove channeling or an obligatory complex.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four polyamine and curcumin records were held unchanged during the required full suite. Three independently verified Rhea master terms were added before the full suite; existing authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T140849Z-spermidine-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Spermidine synthesis: balanced chemistry and qualified mature Spe2 evidence'
started_at: '2026-12-10T13:35:08Z'
finished_at: '2026-12-10T14:08:49Z'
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
summary: The complete native model now has explicit balanced chemistry and pathway
  membership. Mature pyruvoyl Spe2, heterologous processing experiments and bounded
  aminopropyltransferase deletion evidence remain separately scoped.
source:
  git_revision: f0a8096ebd4aeacfc80a40b758cb24c50309de57
  state: working_tree
  inputs:
  - path: data/pathways/spermidine-biosynthesis-i.yaml
    sha256: 2920eccb375c6cbc713a816ebef9cb842970af965439997f40208b6c3b15cf70
    role: target
targets:
- target_id: gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
  path: data/pathways/spermidine-biosynthesis-i.yaml
  kind: maintained
  label: spermidine biosynthesis I
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/spermidine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2774.12s (0:46:14) ===========
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch6/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch6/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 21 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
evidence:
- evidence_id: chemistry
  kind: database
  reference: gomodel:YeastPathways_BSUBPOLYAMSYN-PWY; RHEA:15982; RHEA:12722
  locator: Original model, complete facts/individuals and ECO0000245/GO_REF0000123;
    Rhea142 family/side/compound closure; ChEBI255
  summary: All 16 original source facts are retained; both equations balance atoms
    and charge with unit material coefficients. Membership and decarboxylated-SAM
    handoff imply no channeling or required protein complex.
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P21182; UniProtKB:Q12074; GenBank:M38434.1
  locator: Complete three-entry UniProt query, exact SGD mappings, chain/PTM features;
    original GenBank AAA34421.1 translation
  summary: Exact source identity and mature pyruvoyl state are verified. The 396-residue
    submitted SPE2 translation matches P21182, without proving the complete experimental
    vector or final termini.
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
- evidence_id: spe2
  kind: primary_source
  reference: PMID:2266128; DOI:10.1016/S0021-9258(18)45708-0
  locator: Derived primary Experimental Procedures, Results, Discussion, TablesII/III
    and figure captions; original figures unavailable
  summary: Purified recombinant activity, pulse-chase processing and reductive sequencing
    support the qualified Spe2 edges. Glu87-Ser88 cleavage and pyruvoyl alpha-chain
    assignment are distinct from the approximately half alanine-bearing chains; direct
    yeast processing was not demonstrated.
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
- evidence_id: aminopropyltransferase
  kind: primary_source
  reference: PMID:9073064
  locator: Complete indexed Europe PMC primary abstract; full Methods unavailable
  summary: Deletion removes the respective enzyme activity. This supports the gene-activity
    link but does not establish a purified-enzyme mechanism, universal growth essentiality,
    or an unreported experimental construct.
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/spermidine-biosynthesis-i.yaml; pages/records/gomodel_YeastPathways_BSUBPOLYAMSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 21 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/polyamines-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference proteins and mature state
  summary: Exact SGD/UniProt identities and mature cofactor state are separated from
    heterologous experimental material.
  evidence_ids:
  - identity
  - spe2
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae source identities; direct Spe2 processing/activity in E.
      coli HT551 delta-speED/pGP1-2 expressing pT7SPE2. Spe3/Spe4 deletion evidence
      remains indexed-abstract-only.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - identity
    - spe2
  - name: source_object
    value: Exact GO-CAM YeastPathways_BSUBPOLYAMSYN-PWY and Rhea15982/12722 forward
      equations.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - identity
    - spe2
  - name: component_role
    value: Two enzyme activities, complete material participants, mature covalent
      cofactor, inferred location, pathway membership and shared-intermediate handoff.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - identity
    - spe2
  - name: evidence_tier
    value: Native database assertions and inspected primary experiments retain distinct
      evidence strength and construct scope.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - identity
    - spe2
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- assessment_id: material
  area: graph
  topic: Balanced two-step pathway
  summary: Both source-defined forward equations and the shared decarboxylated-SAM
    handoff are represented with explicit coefficients.
  evidence_ids:
  - chemistry
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae source identities; direct Spe2 processing/activity in E.
      coli HT551 delta-speED/pGP1-2 expressing pT7SPE2. Spe3/Spe4 deletion evidence
      remains indexed-abstract-only.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
  - name: source_object
    value: Exact GO-CAM YeastPathways_BSUBPOLYAMSYN-PWY and Rhea15982/12722 forward
      equations.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
  - name: component_role
    value: Two enzyme activities, complete material participants, mature covalent
      cofactor, inferred location, pathway membership and shared-intermediate handoff.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
  - name: evidence_tier
    value: Native database assertions and inspected primary experiments retain distinct
      evidence strength and construct scope.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalyst and cofactor support
  summary: Qualified Spe2 experiments and bounded deletion evidence support the stated
    activity links; source location inferences retain their lower evidence tier.
  evidence_ids:
  - spe2
  - aminopropyltransferase
  - identity
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae source identities; direct Spe2 processing/activity in E.
      coli HT551 delta-speED/pGP1-2 expressing pT7SPE2. Spe3/Spe4 deletion evidence
      remains indexed-abstract-only.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - spe2
    - aminopropyltransferase
    - identity
  - name: source_object
    value: Exact GO-CAM YeastPathways_BSUBPOLYAMSYN-PWY and Rhea15982/12722 forward
      equations.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - spe2
    - aminopropyltransferase
    - identity
  - name: component_role
    value: Two enzyme activities, complete material participants, mature covalent
      cofactor, inferred location, pathway membership and shared-intermediate handoff.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - spe2
    - aminopropyltransferase
    - identity
  - name: evidence_tier
    value: Native database assertions and inspected primary experiments retain distinct
      evidence strength and construct scope.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - spe2
    - aminopropyltransferase
    - identity
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  summary: Every original GO-CAM fact is retained and inspected; additional exact
    membership and handoff edges are grounded in native objects.
  evidence_ids:
  - chemistry
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae source identities; direct Spe2 processing/activity in E.
      coli HT551 delta-speED/pGP1-2 expressing pT7SPE2. Spe3/Spe4 deletion evidence
      remains indexed-abstract-only.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
  - name: source_object
    value: Exact GO-CAM YeastPathways_BSUBPOLYAMSYN-PWY and Rhea15982/12722 forward
      equations.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
  - name: component_role
    value: Two enzyme activities, complete material participants, mature covalent
      cofactor, inferred location, pathway membership and shared-intermediate handoff.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
  - name: evidence_tier
    value: Native database assertions and inspected primary experiments retain distinct
      evidence strength and construct scope.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining primary-source limits
  summary: Original Spe2 figures and complete Spe3/Spe4 Methods remain unavailable;
    yeast processing, universal occupancy and growth essentiality are not asserted.
  evidence_ids:
  - spe2
  - aminopropyltransferase
  outcome: unknown
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae source identities; direct Spe2 processing/activity in E.
      coli HT551 delta-speED/pGP1-2 expressing pT7SPE2. Spe3/Spe4 deletion evidence
      remains indexed-abstract-only.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - spe2
    - aminopropyltransferase
  - name: source_object
    value: Exact GO-CAM YeastPathways_BSUBPOLYAMSYN-PWY and Rhea15982/12722 forward
      equations.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - spe2
    - aminopropyltransferase
  - name: component_role
    value: Two enzyme activities, complete material participants, mature covalent
      cofactor, inferred location, pathway membership and shared-intermediate handoff.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - spe2
    - aminopropyltransferase
  - name: evidence_tier
    value: Native database assertions and inspected primary experiments retain distinct
      evidence strength and construct scope.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - spe2
    - aminopropyltransferase
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_BSUBPOLYAMSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Spe2 primary figures unavailable; primary text and captions were inspected as derived
  web text.
- The inspected Spe2 processing experiments used heterologous expression and did not
  directly demonstrate processing in yeast.
- The purified Spe2 preparation was heterogeneous, so full precursor processing or
  cofactor occupancy is not asserted.
- Spe3/Spe4 evidence remains indexed-abstract-only; full assay conditions and purified
  constructs require follow-up.
- Cytosolic locations retain GO-CAM inference; handoff does not prove channeling or
  an obligatory complex.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All four polyamine and curcumin records were held unchanged during the required
  full suite. Three independently verified Rhea master terms were added before the
  full suite; existing authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
