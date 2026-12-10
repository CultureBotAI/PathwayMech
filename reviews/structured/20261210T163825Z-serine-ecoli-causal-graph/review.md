# E. coli serine synthesis: balanced chemistry, qualified catalysis and evidence-specific cofactors

- Review: 20261210T163825Z-serine-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T16:07:40Z
- Finished UTC: 2026-12-10T16:38:25Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 28 original endpoints are preserved, with 13 balanced material coefficients, three memberships and two handoffs. Primary SerA/SerC/SerB activities and cofactor evidence are qualified to the preparations, while wild-type-source and four-cysteine-mutant SerA feedback remain distinct.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 03f40c4c1c07e8ed2d0ac1b2ab6e6ad3fe8c985b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:SERSYN-PWY | data/pathways/l-serine-biosynthesis-i.yaml | maintained | L-serine biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:SERSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:SERSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:SERSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:SERSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:SERSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:SERSYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2366.30s (0:39:26) =========== |
| just lint | passed | True | MetaCyc:SERSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:SERSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:SERSYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx | passed | True | MetaCyc:SERSYN-PWY | All 38 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:SERSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:SERSYN-PWY.

Protein activities and alternative SerB metals remain database annotations. The inspected direct SerB table documents magnesium; neither PLP nor metal occupancy is inferred from qualitative assays.

### Complete material chemistry

graph: supported. Targets: MetaCyc:SERSYN-PWY.

Three reactions and 13 material roles balance; reaction handoffs do not establish channeling. Entry taxonomy is not assay provenance.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:SERSYN-PWY.

Forward and reverse SerA activities, qualified SerA feedback, cleaved SerC transamination/PLP and SerB phosphoserine hydrolysis with magnesium support the selected primary edges. Grant uses a four-cysteine-substitution preparation and a surrogate reductase assay.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:SERSYN-PWY.

All three native steps and original endpoints retained; separate qualified primary preparations prevent mutant or detection-system effects from being assigned to the reference pathway.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:SERSYN-PWY.

Indexed source units can be lossy. Kuznetsova main text does not fully specify SerB stereochemistry or conditions; its pH9 paragraph is not the SerB phosphatase assay. Thesis general/HAD tag descriptions differ; exact tag topology is not asserted.

### Native and generated agreement

representation: supported. Targets: MetaCyc:SERSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:SERSYN-PWY; RHEA:12642; RHEA:14331; RHEA:21209; ChEBI255; Original native XML and complete selected Rhea142 reaction families, sides and compounds; independent labels/formula/charge. | supports | Three reactions and 13 material roles balance; reaction handoffs do not establish channeling. Entry taxonomy is not assay provenance. |
| identity | UniProtKB:P0A9T0; UniProtKB:P23721; UniProtKB:P0AGB0; Complete reviewed entries, exact BioCyc links, cofactor/regulation/location comments and source evidence codes. | supports | Protein activities and alternative SerB metals remain database annotations. The inspected direct SerB table documents magnesium; neither PLP nor metal occupancy is inferred from qualitative assays. |
| primary | PMID:8550422; PMID:10595555; PMID:8706854; PMID:16990279; Zhao indexed scientific body/tables/captions; original Grant five-page and Drewke four-page PDFs with figures/tables; indexed Kuznetsova main paper plus separately identified author-thesis figures. | supports | Forward and reverse SerA activities, qualified SerA feedback, cleaved SerC transamination/PLP and SerB phosphoserine hydrolysis with magnesium support the selected primary edges. Grant uses a four-cysteine-substitution preparation and a surrogate reductase assay. |
| boundaries | Zhao1996; Grant1999; Drewke1996; Kuznetsova2006 and author thesis2009; Methods, construct descriptions, substrate-table rows and original versus derived representations. | supports | Indexed source units can be lossy. Kuznetsova main text does not fully specify SerB stereochemistry or conditions; its pH9 paragraph is not the SerB phosphatase assay. Thesis general/HAD tag descriptions differ; exact tag topology is not asserted. |
| projection | data/pathways/l-serine-biosynthesis-i.yaml; pages/records/MetaCyc_SERSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 38 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/serine-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- No obligatory multi-enzyme complex or substrate channeling is established.
- Exact final construct sequences and historical SerC numbering remain unverified.
- Pizer1963 original and Kuznetsova2006 supplements were unavailable in the bounded acquisition.
- SerB alternative-metal annotations remain source-scoped; the inspected SerB-specific assay directly documents Mg, not fixed occupancy.
- Indexed Zhao/Kuznetsova text is a derived representation; missing figure images and ambiguous units are not treated as verified numerical measurements.
- The author thesis provides corroborating SerB table and figure content but differs in general versus HAD-specific tag descriptions; no exact tag topology is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full suite. One ChEBI term was added from the independent ChEBI255 snapshot; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T163825Z-serine-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli serine synthesis: balanced chemistry, qualified catalysis and evidence-specific
  cofactors'
started_at: '2026-12-10T16:07:40Z'
finished_at: '2026-12-10T16:38:25Z'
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
summary: All 28 original endpoints are preserved, with 13 balanced material coefficients,
  three memberships and two handoffs. Primary SerA/SerC/SerB activities and cofactor
  evidence are qualified to the preparations, while wild-type-source and four-cysteine-mutant
  SerA feedback remain distinct.
source:
  git_revision: 03f40c4c1c07e8ed2d0ac1b2ab6e6ad3fe8c985b
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 406acd8400c8235d12fcf13480fe08b0adf6b11d57c567134f191a5f6cfd39e2
    role: context
  - path: data/pathways/l-serine-biosynthesis-i.yaml
    sha256: 256beb0e1be5538724e5c6d48f56396995aa32c790f4458eb5f207102521e6f0
    role: target
  - path: research/causal_graphs/2026-12-10/ninth-batch-authority-additions.json
    sha256: 323718cefbb581a3fec9a00cbd82cce6b29873b8a174cd9c3fb43982b60c7624
    role: context
  - path: research/causal_graphs/2026-12-10/serine-ecoli-sources.json
    sha256: 47291cbf67316a0cc27395e49296da8cb8352edce648c0a7393461ca46eb4d0a
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:SERSYN-PWY
  path: data/pathways/l-serine-biosynthesis-i.yaml
  label: L-serine biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-serine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:SERSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SERSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SERSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SERSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SERSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SERSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2366.30s (0:39:26) ===========
  target_ids:
  - MetaCyc:SERSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:SERSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:SERSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:SERSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 38 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:SERSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:SERSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:SERSYN-PWY; RHEA:12642; RHEA:14331; RHEA:21209; ChEBI255
  locator: Original native XML and complete selected Rhea142 reaction families, sides
    and compounds; independent labels/formula/charge.
  summary: Three reactions and 13 material roles balance; reaction handoffs do not
    establish channeling. Entry taxonomy is not assay provenance.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0A9T0; UniProtKB:P23721; UniProtKB:P0AGB0
  locator: Complete reviewed entries, exact BioCyc links, cofactor/regulation/location
    comments and source evidence codes.
  summary: Protein activities and alternative SerB metals remain database annotations.
    The inspected direct SerB table documents magnesium; neither PLP nor metal occupancy
    is inferred from qualitative assays.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:8550422; PMID:10595555; PMID:8706854; PMID:16990279
  locator: Zhao indexed scientific body/tables/captions; original Grant five-page
    and Drewke four-page PDFs with figures/tables; indexed Kuznetsova main paper plus
    separately identified author-thesis figures.
  summary: Forward and reverse SerA activities, qualified SerA feedback, cleaved SerC
    transamination/PLP and SerB phosphoserine hydrolysis with magnesium support the
    selected primary edges. Grant uses a four-cysteine-substitution preparation and
    a surrogate reductase assay.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Zhao1996; Grant1999; Drewke1996; Kuznetsova2006 and author thesis2009
  locator: Methods, construct descriptions, substrate-table rows and original versus
    derived representations.
  summary: Indexed source units can be lossy. Kuznetsova main text does not fully
    specify SerB stereochemistry or conditions; its pH9 paragraph is not the SerB
    phosphatase assay. Thesis general/HAD tag descriptions differ; exact tag topology
    is not asserted.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-serine-biosynthesis-i.yaml; pages/records/MetaCyc_SERSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 38 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/serine-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T16:38:25Z'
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
  summary: Protein activities and alternative SerB metals remain database annotations.
    The inspected direct SerB table documents magnesium; neither PLP nor metal occupancy
    is inferred from qualitative assays.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries are separate from JM105 pSAWT SerA, XL1-Blue MalE-SerC/cleaved
      SerC and the DH5alpha-derived SerB cloning protocol; the SerB main-paper expression
      host is unspecified.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three reactions and 13 material roles balance; reaction handoffs do not
      establish channeling. Entry taxonomy is not assay provenance.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three native steps and original endpoints retained; separate qualified
      primary preparations prevent mutant or detection-system effects from being assigned
      to the reference pathway.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:SERSYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: Three reactions and 13 material roles balance; reaction handoffs do not
    establish channeling. Entry taxonomy is not assay provenance.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries are separate from JM105 pSAWT SerA, XL1-Blue MalE-SerC/cleaved
      SerC and the DH5alpha-derived SerB cloning protocol; the SerB main-paper expression
      host is unspecified.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three reactions and 13 material roles balance; reaction handoffs do not
      establish channeling. Entry taxonomy is not assay provenance.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three native steps and original endpoints retained; separate qualified
      primary preparations prevent mutant or detection-system effects from being assigned
      to the reference pathway.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:SERSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Forward and reverse SerA activities, qualified SerA feedback, cleaved SerC
    transamination/PLP and SerB phosphoserine hydrolysis with magnesium support the
    selected primary edges. Grant uses a four-cysteine-substitution preparation and
    a surrogate reductase assay.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries are separate from JM105 pSAWT SerA, XL1-Blue MalE-SerC/cleaved
      SerC and the DH5alpha-derived SerB cloning protocol; the SerB main-paper expression
      host is unspecified.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three reactions and 13 material roles balance; reaction handoffs do not
      establish channeling. Entry taxonomy is not assay provenance.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three native steps and original endpoints retained; separate qualified
      primary preparations prevent mutant or detection-system effects from being assigned
      to the reference pathway.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:SERSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All three native steps and original endpoints retained; separate qualified
    primary preparations prevent mutant or detection-system effects from being assigned
    to the reference pathway.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries are separate from JM105 pSAWT SerA, XL1-Blue MalE-SerC/cleaved
      SerC and the DH5alpha-derived SerB cloning protocol; the SerB main-paper expression
      host is unspecified.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three reactions and 13 material roles balance; reaction handoffs do not
      establish channeling. Entry taxonomy is not assay provenance.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three native steps and original endpoints retained; separate qualified
      primary preparations prevent mutant or detection-system effects from being assigned
      to the reference pathway.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:SERSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Indexed source units can be lossy. Kuznetsova main text does not fully
    specify SerB stereochemistry or conditions; its pH9 paragraph is not the SerB
    phosphatase assay. Thesis general/HAD tag descriptions differ; exact tag topology
    is not asserted.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries are separate from JM105 pSAWT SerA, XL1-Blue MalE-SerC/cleaved
      SerC and the DH5alpha-derived SerB cloning protocol; the SerB main-paper expression
      host is unspecified.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three reactions and 13 material roles balance; reaction handoffs do not
      establish channeling. Entry taxonomy is not assay provenance.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three native steps and original endpoints retained; separate qualified
      primary preparations prevent mutant or detection-system effects from being assigned
      to the reference pathway.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:SERSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:SERSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- No obligatory multi-enzyme complex or substrate channeling is established.
- Exact final construct sequences and historical SerC numbering remain unverified.
- Pizer1963 original and Kuznetsova2006 supplements were unavailable in the bounded
  acquisition.
- SerB alternative-metal annotations remain source-scoped; the inspected SerB-specific
  assay directly documents Mg, not fixed occupancy.
- Indexed Zhao/Kuznetsova text is a derived representation; missing figure images
  and ambiguous units are not treated as verified numerical measurements.
- The author thesis provides corroborating SerB table and figure content but differs
  in general versus HAD-specific tag descriptions; no exact tag topology is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full
  suite. One ChEBI term was added from the independent ChEBI255 snapshot; all previous
  authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
