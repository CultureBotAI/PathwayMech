# PathBank cysteine synthesis: exact native provenance, balanced chemistry and bounded YdfG branch

- Review: 20261210T163825Z-cysteine-pathbank-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T16:07:46Z
- Finished UTC: 2026-12-10T16:38:25Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The native 277-object BioPAX member now supplies exact reaction, catalyst, compound and protein provenance. Seven unsupported localization edges and five unsupported ordering edges are removed; five material handoffs remain. Six memberships and qualified core enzyme evidence yield 73 edges, with reversible YdfG chemistry and explicit proton normalization.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 03f40c4c1c07e8ed2d0ac1b2ab6e6ad3fe8c985b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0000993 | data/pathways/cysteine-biosynthesis-from-serine-escherichia-coli.yaml | maintained | Secondary Metabolites: Cysteine Biosynthesis from Serine |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0000993 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0000993 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0000993 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0000993 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0000993 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0000993 | ========== 8252 passed, 3 skipped, 12 warnings in 2366.30s (0:39:26) =========== |
| just lint | passed | True | PathBank:SMP0000993 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0000993 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0000993 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx | passed | True | PathBank:SMP0000993 | All 73 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0000993 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0000993.

All seven proteins map to exact source objects. ECO0000305 denotes curator inference in manual assertion, not direct assay or automated evidence. The native aldehyde anion is distinct from Rhea zwitterion CHEBI77662.

### Complete material chemistry

graph: supported. Targets: PathBank:SMP0000993.

Exact native IDs replace erroneous locators. Source has no nextStep, cellularLocation or cofactor properties. YdfG reaction is reversible; the native aldehyde anion maps to CHEBI:58671 and requires two hydrons with normalized coenzyme/serine states.

### Catalytic and regulatory evidence

evidence: supported. Targets: PathBank:SMP0000993.

Core SerA/SerC/SerB/CysE/CysK activities, cofactors and regulation retain their exact experimental limits. YdfG original full methods were unavailable; abstract-level serine oxidation does not establish physiological reductive synthesis.

### Bidirectional source coverage

completeness: supported. Targets: PathBank:SMP0000993.

All six native reactions, seven catalysts, six source complex compositions, pathway components and material roles are accounted for. Unsupported locations/order/cofactor assertions are removed or replaced; explicit chemical normalization preserves native facts and issued identifiers.

### Unresolved experimental scope

evidence: unknown. Targets: PathBank:SMP0000993.

Native DL-phosphoserine and unspecified3PG are normalized to independently supported biochemical stereochemistry, not exact identities. The source YdfG branch remains annotated capacity with unresolved physiological flux; complex counts are not fixed cellular occupancies.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0000993.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | PathBank:SMP0000993; PW000977.owl; archive b3a9b9557d4147fac0159d178a27c13cc1180729eae9ccb4fb32abebb1656f44; Rhea142; ChEBI255; Complete277object decoded source member, all reaction sides/stoichiometries/controllers, protein references, complexes and pathway components; independent ChEBI statements and six equation balances. | supports | Exact native IDs replace erroneous locators. Source has no nextStep, cellularLocation or cofactor properties. YdfG reaction is reversible; the native aldehyde anion maps to CHEBI:58671 and requires two hydrons with normalized coenzyme/serine states. |
| identity | Seven exact reviewed UniProt entries; CHEBI:58671; ECO:0000305; Native protein-reference links and source-scoped complex counts; exact UniProt comments; independent ChEBI255 term extraction; official ECO definition. | supports | All seven proteins map to exact source objects. ECO0000305 denotes curator inference in manual assertion, not direct assay or automated evidence. The native aldehyde anion is distinct from Rhea zwitterion CHEBI77662. |
| primary | PMID:8550422; PMID:10595555; PMID:8706854; PMID:16990279; PMID:28337759; Identical verified source files and14qualified primary edges from the separately reviewed serine and cysteine drafts. | supports | Core SerA/SerC/SerB/CysE/CysK activities, cofactors and regulation retain their exact experimental limits. YdfG original full methods were unavailable; abstract-level serine oxidation does not establish physiological reductive synthesis. |
| boundaries | Native PW000977.owl; P39831 reviewed JSON; metadata PMID:12535615 and PMID:21349860; Native reversible direction, chemical structures/xrefs and inference-coded catalytic comments; unavailable primary originals. | supports | Native DL-phosphoserine and unspecified3PG are normalized to independently supported biochemical stereochemistry, not exact identities. The source YdfG branch remains annotated capacity with unresolved physiological flux; complex counts are not fixed cellular occupancies. |
| projection | data/pathways/cysteine-biosynthesis-from-serine-escherichia-coli.yaml; pages/records/PathBank_SMP0000993.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 73 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cysteine-pathbank-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Physiological reductive YdfG serine flux is not demonstrated.
- Native DL-phosphoserine and unspecified 3-phosphoglycerate are normalized to the independently supported L-serine/D-3-phosphoglycerate biochemistry, not asserted as exact identities.
- Native oligomer counts are source assertions, not fixed physiological assemblies.
- Exact experimental constructs and inaccessible original publications remain qualified as in the core serine and cysteine records.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full suite. One ChEBI term was added from the independent ChEBI255 snapshot; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T163825Z-cysteine-pathbank-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'PathBank cysteine synthesis: exact native provenance, balanced chemistry and
  bounded YdfG branch'
started_at: '2026-12-10T16:07:46Z'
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
summary: The native 277-object BioPAX member now supplies exact reaction, catalyst,
  compound and protein provenance. Seven unsupported localization edges and five unsupported
  ordering edges are removed; five material handoffs remain. Six memberships and qualified
  core enzyme evidence yield 73 edges, with reversible YdfG chemistry and explicit
  proton normalization.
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
  - path: data/pathways/cysteine-biosynthesis-from-serine-escherichia-coli.yaml
    sha256: efbca6ae7d47370f692f4fabc4b6f954db1265943a52a6f8fe5bc5a24f25a9ac
    role: target
  - path: research/causal_graphs/2026-12-10/cysteine-pathbank-sources.json
    sha256: 8f4968cd79f8ba51eb51ee001ae20488969f56bae09f3ebf1de2987b4e18a42a
    role: context
  - path: research/causal_graphs/2026-12-10/ninth-batch-authority-additions.json
    sha256: 323718cefbb581a3fec9a00cbd82cce6b29873b8a174cd9c3fb43982b60c7624
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0000993
  path: data/pathways/cysteine-biosynthesis-from-serine-escherichia-coli.yaml
  label: 'Secondary Metabolites: Cysteine Biosynthesis from Serine'
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/cysteine-biosynthesis-from-serine-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0000993
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0000993
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0000993
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0000993
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0000993
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0000993
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2366.30s (0:39:26) ===========
  target_ids:
  - PathBank:SMP0000993
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0000993
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0000993
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - PathBank:SMP0000993
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 73 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0000993
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0000993
evidence:
- evidence_id: native
  kind: database
  reference: PathBank:SMP0000993; PW000977.owl; archive b3a9b9557d4147fac0159d178a27c13cc1180729eae9ccb4fb32abebb1656f44;
    Rhea142; ChEBI255
  locator: Complete277object decoded source member, all reaction sides/stoichiometries/controllers,
    protein references, complexes and pathway components; independent ChEBI statements
    and six equation balances.
  summary: Exact native IDs replace erroneous locators. Source has no nextStep, cellularLocation
    or cofactor properties. YdfG reaction is reversible; the native aldehyde anion
    maps to CHEBI:58671 and requires two hydrons with normalized coenzyme/serine states.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Seven exact reviewed UniProt entries; CHEBI:58671; ECO:0000305
  locator: Native protein-reference links and source-scoped complex counts; exact
    UniProt comments; independent ChEBI255 term extraction; official ECO definition.
  summary: All seven proteins map to exact source objects. ECO0000305 denotes curator
    inference in manual assertion, not direct assay or automated evidence. The native
    aldehyde anion is distinct from Rhea zwitterion CHEBI77662.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:8550422; PMID:10595555; PMID:8706854; PMID:16990279; PMID:28337759
  locator: Identical verified source files and14qualified primary edges from the separately
    reviewed serine and cysteine drafts.
  summary: Core SerA/SerC/SerB/CysE/CysK activities, cofactors and regulation retain
    their exact experimental limits. YdfG original full methods were unavailable;
    abstract-level serine oxidation does not establish physiological reductive synthesis.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: boundaries
  kind: database
  reference: Native PW000977.owl; P39831 reviewed JSON; metadata PMID:12535615 and
    PMID:21349860
  locator: Native reversible direction, chemical structures/xrefs and inference-coded
    catalytic comments; unavailable primary originals.
  summary: Native DL-phosphoserine and unspecified3PG are normalized to independently
    supported biochemical stereochemistry, not exact identities. The source YdfG branch
    remains annotated capacity with unresolved physiological flux; complex counts
    are not fixed cellular occupancies.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/cysteine-biosynthesis-from-serine-escherichia-coli.yaml;
    pages/records/PathBank_SMP0000993.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 73 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cysteine-pathbank-sources.json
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
  summary: All seven proteins map to exact source objects. ECO0000305 denotes curator
    inference in manual assertion, not direct assay or automated evidence. The native
    aldehyde anion is distinct from Rhea zwitterion CHEBI77662.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: Native species-level E. coli is distinct from K-12 reference entries and
      the separately qualified serine/cysteine experimental preparations. No assay
      strain is inferred from a database organism field.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Exact native IDs replace erroneous locators. Source has no nextStep, cellularLocation
      or cofactor properties. YdfG reaction is reversible; the native aldehyde anion
      maps to CHEBI:58671 and requires two hydrons with normalized coenzyme/serine
      states.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six native reactions, seven catalysts, six source complex compositions,
      pathway components and material roles are accounted for. Unsupported locations/order/cofactor
      assertions are removed or replaced; explicit chemical normalization preserves
      native facts and issued identifiers.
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
  - PathBank:SMP0000993
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: Exact native IDs replace erroneous locators. Source has no nextStep, cellularLocation
    or cofactor properties. YdfG reaction is reversible; the native aldehyde anion
    maps to CHEBI:58671 and requires two hydrons with normalized coenzyme/serine states.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: Native species-level E. coli is distinct from K-12 reference entries and
      the separately qualified serine/cysteine experimental preparations. No assay
      strain is inferred from a database organism field.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Exact native IDs replace erroneous locators. Source has no nextStep, cellularLocation
      or cofactor properties. YdfG reaction is reversible; the native aldehyde anion
      maps to CHEBI:58671 and requires two hydrons with normalized coenzyme/serine
      states.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six native reactions, seven catalysts, six source complex compositions,
      pathway components and material roles are accounted for. Unsupported locations/order/cofactor
      assertions are removed or replaced; explicit chemical normalization preserves
      native facts and issued identifiers.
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
  - PathBank:SMP0000993
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Core SerA/SerC/SerB/CysE/CysK activities, cofactors and regulation retain
    their exact experimental limits. YdfG original full methods were unavailable;
    abstract-level serine oxidation does not establish physiological reductive synthesis.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: Native species-level E. coli is distinct from K-12 reference entries and
      the separately qualified serine/cysteine experimental preparations. No assay
      strain is inferred from a database organism field.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Exact native IDs replace erroneous locators. Source has no nextStep, cellularLocation
      or cofactor properties. YdfG reaction is reversible; the native aldehyde anion
      maps to CHEBI:58671 and requires two hydrons with normalized coenzyme/serine
      states.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six native reactions, seven catalysts, six source complex compositions,
      pathway components and material roles are accounted for. Unsupported locations/order/cofactor
      assertions are removed or replaced; explicit chemical normalization preserves
      native facts and issued identifiers.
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
  - PathBank:SMP0000993
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All six native reactions, seven catalysts, six source complex compositions,
    pathway components and material roles are accounted for. Unsupported locations/order/cofactor
    assertions are removed or replaced; explicit chemical normalization preserves
    native facts and issued identifiers.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native species-level E. coli is distinct from K-12 reference entries and
      the separately qualified serine/cysteine experimental preparations. No assay
      strain is inferred from a database organism field.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Exact native IDs replace erroneous locators. Source has no nextStep, cellularLocation
      or cofactor properties. YdfG reaction is reversible; the native aldehyde anion
      maps to CHEBI:58671 and requires two hydrons with normalized coenzyme/serine
      states.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six native reactions, seven catalysts, six source complex compositions,
      pathway components and material roles are accounted for. Unsupported locations/order/cofactor
      assertions are removed or replaced; explicit chemical normalization preserves
      native facts and issued identifiers.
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
  - PathBank:SMP0000993
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Native DL-phosphoserine and unspecified3PG are normalized to independently
    supported biochemical stereochemistry, not exact identities. The source YdfG branch
    remains annotated capacity with unresolved physiological flux; complex counts
    are not fixed cellular occupancies.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: Native species-level E. coli is distinct from K-12 reference entries and
      the separately qualified serine/cysteine experimental preparations. No assay
      strain is inferred from a database organism field.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Exact native IDs replace erroneous locators. Source has no nextStep, cellularLocation
      or cofactor properties. YdfG reaction is reversible; the native aldehyde anion
      maps to CHEBI:58671 and requires two hydrons with normalized coenzyme/serine
      states.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six native reactions, seven catalysts, six source complex compositions,
      pathway components and material roles are accounted for. Unsupported locations/order/cofactor
      assertions are removed or replaced; explicit chemical normalization preserves
      native facts and issued identifiers.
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
  - PathBank:SMP0000993
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0000993
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Physiological reductive YdfG serine flux is not demonstrated.
- Native DL-phosphoserine and unspecified 3-phosphoglycerate are normalized to the
  independently supported L-serine/D-3-phosphoglycerate biochemistry, not asserted
  as exact identities.
- Native oligomer counts are source assertions, not fixed physiological assemblies.
- Exact experimental constructs and inaccessible original publications remain qualified
  as in the core serine and cysteine records.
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
