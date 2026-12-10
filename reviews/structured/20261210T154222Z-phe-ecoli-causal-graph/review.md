# E. coli phenylalanine biosynthesis: alternative aminotransferases and qualified PheA feedback

- Review: 20261210T154222Z-phe-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T15:11:15Z
- Finished UTC: 2026-12-10T15:42:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 22 original endpoints are retained with 11 balanced material coefficients, three memberships and two handoffs. Exact TyrB/AspC/IlvE identities and PLP annotations complete the terminal-step protein coverage. Primary genetic/extract evidence and cloned PheA activity/feedback are qualified to the tested preparations; article titles are no longer mechanistic evidence.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 12993143150019923c77e820eeda9067a12ede32.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PHESYN | data/pathways/l-phenylalanine-biosynthesis-i.yaml | maintained | L-phenylalanine biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PHESYN | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PHESYN | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PHESYN | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PHESYN | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PHESYN | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PHESYN | ========== 8252 passed, 3 skipped, 12 warnings in 2401.68s (0:40:01) =========== |
| just lint | passed | True | MetaCyc:PHESYN | All checks passed. |
| just render-pages | passed | True | MetaCyc:PHESYN | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PHESYN | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx | passed | True | MetaCyc:PHESYN | All 36 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PHESYN | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PHESYN.

Two new protein authorities derive from independent native UniProt data. All five source identities and relevant cofactor/location annotations are exact; reference taxon is not assay provenance. No IlvE cytoplasm annotation is invented.

### Complete material chemistry

graph: supported. Targets: MetaCyc:PHESYN.

Three source reactions and 11 material roles balance. TyrA contributes only its chorismate mutase activity here; its tyrosine-branch dehydrogenase and other-taxon enzymes remain outside the record scope.

### Catalytic and cofactor support

evidence: supported. Targets: MetaCyc:PHESYN.

Gelfand genetically isolated TyrB/AspC extract activities and IlvE restoration support alternative terminal contributions. NADPH is a coupling-system reagent. Nelms cloned wild-type-source PheA extract assays support both activities and feedback inhibition; resistant mutants are not assigned to reference PheA.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PHESYN.

All three source reactions, material roles and original endpoints are covered. Alternative terminal proteins are represented according to the evidence tier. Bifunctional TyrA chemistry outside PHESYN, other-taxon catalysts and fixed physiological assemblies are explicitly excluded.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:PHESYN.

No required three-aminotransferase complex, equal flux or universal IC50 is established. Nelms proposed binding/assembly mechanisms were not directly tested; Table1 plasmid-parent wording differs from construction text. Unavailable full papers are not treated as inspected mechanistic evidence.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PHESYN.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PHESYN; CHORISMATEMUT-RXN; PREPHENATEDEHYDRAT-RXN; RXN-10814; RHEA:13898; RHEA:21649; RHEA:25154; ChEBI255; Complete pathway and selected reaction/monomer/complex scientific XML fields; native Rhea142 closures and independent chemical checks including PLP. | supports | Three source reactions and 11 material roles balance. TyrA contributes only its chorismate mutase activity here; its tyrosine-branch dehydrogenase and other-taxon enzymes remain outside the record scope. |
| identity | UniProtKB:P07023; UniProtKB:P0A9J8; UniProtKB:P04693; UniProtKB:P00509; UniProtKB:P0AB80; Exact reviewed entries and single-result gene queries; complete functional comments, relevant features, reference metadata and native MetaCyc cross-references. | supports | Two new protein authorities derive from independent native UniProt data. All five source identities and relevant cofactor/location annotations are exact; reference taxon is not assay provenance. No IlvE cytoplasm annotation is invented. |
| primary | PMID:15983; PMID:1514806; All 12 original Gelfand 1977 pages and original erratum, six figures and six tables; Nelms1992 seven-page original mirror PDF, all main text, six figures/two tables. | supports | Gelfand genetically isolated TyrB/AspC extract activities and IlvE restoration support alternative terminal contributions. NADPH is a coupling-system reagent. Nelms cloned wild-type-source PheA extract assays support both activities and feedback inhibition; resistant mutants are not assigned to reference PheA. |
| boundaries | Gelfand 1977 plus erratum; Nelms1992; Europe PMC metadata for PMID:4261395, PMID:236311 and PMID:9497350; Strain and construct tables, extract assays, feedback figures, corrected medium units and failed full-text acquisition receipts. | supports | No required three-aminotransferase complex, equal flux or universal IC50 is established. Nelms proposed binding/assembly mechanisms were not directly tested; Table1 plasmid-parent wording differs from construction text. Unavailable full papers are not treated as inspected mechanistic evidence. |
| projection | data/pathways/l-phenylalanine-biosynthesis-i.yaml; pages/records/MetaCyc_PHESYN.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 36 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phe-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical alleles and constructs do not establish complete sequence matches to contemporary UniProt entries.
- IlvE phenylalanine contribution is supported genetically, without a purified-protein assay in the inspected study.
- PLP supplementation does not establish occupancy; protein-level cofactor annotations remain database assertions.
- Nelms used cell extracts; its proposed binding/assembly mechanism and universal inhibitor potency are not established.
- Nelms Table1 parent-plasmid wording differs from the construction narrative.
- Dopheide1972, Mavrides1975 and Zhang1998 full articles remain unavailable; abstract or title metadata is not primary methods evidence.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All five selected microbial records were held unchanged during the required full suite. Four authority terms were added from independent ChEBI/Rhea snapshots and exact native UniProt queries; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T154222Z-phe-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli phenylalanine biosynthesis: alternative aminotransferases and qualified
  PheA feedback'
started_at: '2026-12-10T15:11:15Z'
finished_at: '2026-12-10T15:42:22Z'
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
summary: All 22 original endpoints are retained with 11 balanced material coefficients,
  three memberships and two handoffs. Exact TyrB/AspC/IlvE identities and PLP annotations
  complete the terminal-step protein coverage. Primary genetic/extract evidence and
  cloned PheA activity/feedback are qualified to the tested preparations; article
  titles are no longer mechanistic evidence.
source:
  git_revision: 12993143150019923c77e820eeda9067a12ede32
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 241daa811cb6cffa7bd2e413a980652b1630c7a5b65ed4a1a4459fa953a55c7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 406acd8400c8235d12fcf13480fe08b0adf6b11d57c567134f191a5f6cfd39e2
    role: context
  - path: data/pathways/l-phenylalanine-biosynthesis-i.yaml
    sha256: 7243cf8ac4deef71c3f291858788fef18ec19bfd7f3523c37aee6a865c132988
    role: target
  - path: research/causal_graphs/2026-12-10/phe-ecoli-sources.json
    sha256: 9795c19d0fe10efbb496d4af09a78ee4ee61e5c6eae1b29121943d4146f9f384
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PHESYN
  path: data/pathways/l-phenylalanine-biosynthesis-i.yaml
  kind: maintained
  label: L-phenylalanine biosynthesis I
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-phenylalanine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PHESYN
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PHESYN
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PHESYN
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PHESYN
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PHESYN
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PHESYN
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2401.68s (0:40:01) ===========
  target_ids:
  - MetaCyc:PHESYN
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PHESYN
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PHESYN
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PHESYN
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 36 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PHESYN
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PHESYN
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PHESYN; CHORISMATEMUT-RXN; PREPHENATEDEHYDRAT-RXN; RXN-10814;
    RHEA:13898; RHEA:21649; RHEA:25154; ChEBI255
  locator: Complete pathway and selected reaction/monomer/complex scientific XML fields;
    native Rhea142 closures and independent chemical checks including PLP.
  summary: Three source reactions and 11 material roles balance. TyrA contributes
    only its chorismate mutase activity here; its tyrosine-branch dehydrogenase and
    other-taxon enzymes remain outside the record scope.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P07023; UniProtKB:P0A9J8; UniProtKB:P04693; UniProtKB:P00509;
    UniProtKB:P0AB80
  locator: Exact reviewed entries and single-result gene queries; complete functional
    comments, relevant features, reference metadata and native MetaCyc cross-references.
  summary: Two new protein authorities derive from independent native UniProt data.
    All five source identities and relevant cofactor/location annotations are exact;
    reference taxon is not assay provenance. No IlvE cytoplasm annotation is invented.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:15983; PMID:1514806
  locator: All 12 original Gelfand 1977 pages and original erratum, six figures and
    six tables; Nelms1992 seven-page original mirror PDF, all main text, six figures/two
    tables.
  summary: Gelfand genetically isolated TyrB/AspC extract activities and IlvE restoration
    support alternative terminal contributions. NADPH is a coupling-system reagent.
    Nelms cloned wild-type-source PheA extract assays support both activities and
    feedback inhibition; resistant mutants are not assigned to reference PheA.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Gelfand 1977 plus erratum; Nelms1992; Europe PMC metadata for PMID:4261395,
    PMID:236311 and PMID:9497350
  locator: Strain and construct tables, extract assays, feedback figures, corrected
    medium units and failed full-text acquisition receipts.
  summary: No required three-aminotransferase complex, equal flux or universal IC50
    is established. Nelms proposed binding/assembly mechanisms were not directly tested;
    Table1 plasmid-parent wording differs from construction text. Unavailable full
    papers are not treated as inspected mechanistic evidence.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-phenylalanine-biosynthesis-i.yaml; pages/records/MetaCyc_PHESYN.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 36 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phe-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T15:42:22Z'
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
  summary: Two new protein authorities derive from independent native UniProt data.
    All five source identities and relevant cofactor/location annotations are exact;
    reference taxon is not assay provenance. No IlvE cytoplasm annotation is invented.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries are separate from historical DG34/DG27/DG44 genetics
      and HW1012 expressing W3110-source pheA from pJN302; exact modern sequence matches
      unverified.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three source reactions and 11 material roles balance. TyrA contributes
      only its chorismate mutase activity here; its tyrosine-branch dehydrogenase
      and other-taxon enzymes remain outside the record scope.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three source reactions, material roles and original endpoints are covered.
      Alternative terminal proteins are represented according to the evidence tier.
      Bifunctional TyrA chemistry outside PHESYN, other-taxon catalysts and fixed
      physiological assemblies are explicitly excluded.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PHESYN
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: Three source reactions and 11 material roles balance. TyrA contributes
    only its chorismate mutase activity here; its tyrosine-branch dehydrogenase and
    other-taxon enzymes remain outside the record scope.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries are separate from historical DG34/DG27/DG44 genetics
      and HW1012 expressing W3110-source pheA from pJN302; exact modern sequence matches
      unverified.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three source reactions and 11 material roles balance. TyrA contributes
      only its chorismate mutase activity here; its tyrosine-branch dehydrogenase
      and other-taxon enzymes remain outside the record scope.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three source reactions, material roles and original endpoints are covered.
      Alternative terminal proteins are represented according to the evidence tier.
      Bifunctional TyrA chemistry outside PHESYN, other-taxon catalysts and fixed
      physiological assemblies are explicitly excluded.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PHESYN
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor support
  outcome: supported
  summary: Gelfand genetically isolated TyrB/AspC extract activities and IlvE restoration
    support alternative terminal contributions. NADPH is a coupling-system reagent.
    Nelms cloned wild-type-source PheA extract assays support both activities and
    feedback inhibition; resistant mutants are not assigned to reference PheA.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries are separate from historical DG34/DG27/DG44 genetics
      and HW1012 expressing W3110-source pheA from pJN302; exact modern sequence matches
      unverified.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three source reactions and 11 material roles balance. TyrA contributes
      only its chorismate mutase activity here; its tyrosine-branch dehydrogenase
      and other-taxon enzymes remain outside the record scope.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three source reactions, material roles and original endpoints are covered.
      Alternative terminal proteins are represented according to the evidence tier.
      Bifunctional TyrA chemistry outside PHESYN, other-taxon catalysts and fixed
      physiological assemblies are explicitly excluded.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PHESYN
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All three source reactions, material roles and original endpoints are covered.
    Alternative terminal proteins are represented according to the evidence tier.
    Bifunctional TyrA chemistry outside PHESYN, other-taxon catalysts and fixed physiological
    assemblies are explicitly excluded.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries are separate from historical DG34/DG27/DG44 genetics
      and HW1012 expressing W3110-source pheA from pJN302; exact modern sequence matches
      unverified.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three source reactions and 11 material roles balance. TyrA contributes
      only its chorismate mutase activity here; its tyrosine-branch dehydrogenase
      and other-taxon enzymes remain outside the record scope.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three source reactions, material roles and original endpoints are covered.
      Alternative terminal proteins are represented according to the evidence tier.
      Bifunctional TyrA chemistry outside PHESYN, other-taxon catalysts and fixed
      physiological assemblies are explicitly excluded.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PHESYN
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: No required three-aminotransferase complex, equal flux or universal IC50
    is established. Nelms proposed binding/assembly mechanisms were not directly tested;
    Table1 plasmid-parent wording differs from construction text. Unavailable full
    papers are not treated as inspected mechanistic evidence.
  evidence_ids:
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K-12 reference entries are separate from historical DG34/DG27/DG44 genetics
      and HW1012 expressing W3110-source pheA from pJN302; exact modern sequence matches
      unverified.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three source reactions and 11 material roles balance. TyrA contributes
      only its chorismate mutase activity here; its tyrosine-branch dehydrogenase
      and other-taxon enzymes remain outside the record scope.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three source reactions, material roles and original endpoints are covered.
      Alternative terminal proteins are represented according to the evidence tier.
      Bifunctional TyrA chemistry outside PHESYN, other-taxon catalysts and fixed
      physiological assemblies are explicitly excluded.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PHESYN
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PHESYN
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical alleles and constructs do not establish complete sequence matches to
  contemporary UniProt entries.
- IlvE phenylalanine contribution is supported genetically, without a purified-protein
  assay in the inspected study.
- PLP supplementation does not establish occupancy; protein-level cofactor annotations
  remain database assertions.
- Nelms used cell extracts; its proposed binding/assembly mechanism and universal
  inhibitor potency are not established.
- Nelms Table1 parent-plasmid wording differs from the construction narrative.
- Dopheide1972, Mavrides1975 and Zhang1998 full articles remain unavailable; abstract
  or title metadata is not primary methods evidence.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All five selected microbial records were held unchanged during the required full
  suite. Four authority terms were added from independent ChEBI/Rhea snapshots and
  exact native UniProt queries; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
