# Scientific self-review of yeast tyrosine biosynthesis causal graph

- Review: 20261211T001120Z-tyrosine-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T23:31:23Z
- Finished UTC: 2026-12-11T00:11:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Five activities have 58 evidence-bearing edges and 20 balanced material roles. The experimentally supported NAD-dependent prephenate route complements the retained native NADP route. Five exact record memberships, six inferred handoffs and preparation-specific Aro7, aminotransferase and Tyr1 evidence preserve alternative-route and assay scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ce78eb1ddf4f214417ca97756e61d4cbfbc79fe6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4120 | data/pathways/tyrosine-biosynthesis.yaml | maintained | tyrosine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4120 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4120 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4120 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4120 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4120 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4120 | ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4120 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4120 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4120 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx | passed | True | gomodel:YeastPathways_PWY3O-4120 | All 58 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4120 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-4120.

Four reviewed S288c references map exactly to native SGD participants. P20049 NADP-only catalytic commentary and NAD+ IDA GO evidence are distinguished; the inspected 2019 paper supports both cofactors. Synthetic ScTyrA in pET28a is not asserted identical to the complete current 452-residue sequence: full insert/tag sequence and host strain were unavailable in inspected main text. Shared Aro7 and Aro8 preparations and Aro9 homology-based cofactor annotation remain explicitly qualified.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4120.

All 27 integrated native facts retained and checked against endpoints/evidence individuals. Four Rhea equations plus the exact native tyrosine/alanine aminotransferase equation balance independently, yielding 20 material roles. The added NAD activity has five material edges and a bounded primary-evidence pathway membership. Biosynthetic reverse aminotransferase directions are preserved; native layout/loop inconsistencies do not determine inferred handoffs.

### Catalytic and regulatory evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4120.

Purified recombinant ScTyrA supports both NAD+ and NADP+ prephenate dehydrogenase, preferring NAD+. Tyrosine inhibits both activities without abolishing them at the highest tested concentration. Historical extract phenylalanine activation applies to the NAD reaction and remains separate from modern protein-specific evidence and expression effects. Aro7 catalysis/regulation, tagged localization and Aro8 cofactor structure retain their original assay boundaries; aminotransferase genetics is not exact amino-donor turnover.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-4120.

Four original activities and the added NAD route have complete material, catalyst-evidence and record-membership accounting. All 20 roles, five memberships and six inferred handoffs checked; no cytosolic measurement is invented for the new in-vitro route. Four added Tyr-related edges represent two recombinant catalytic activities, bounded tyrosine inhibition and reaction-level historical phenylalanine activation. Shared aromatic-pathway evidence is scoped independently in this record.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-4120.

No exact Rhea family is assigned to the native tyrosine/alanine reaction; its native frame roles and ChEBI balance are explicit. Modern ScTyrA full construct sequence, host strain and supplements are not inspected. Table1 catalytic-efficiency values are arithmetically inconsistent with kcat/Km, so no exact kinetics are imported. Figure3 caption wording is not direct tyrosine-product evidence; low arogenate activity precludes an absolute substrate-exclusivity claim. Native nuclear Aro7, fixed PLP occupancy, mutant-derived atomic mechanisms, direct channeling and cellular flux remain unasserted.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4120.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original gomodel:YeastPathways_PWY3O-4120 member; ten exact YeastCyc22.5 frames; Rhea142 families13897/21640/13869/15093; native RXN3O-4157; ChEBI255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | All 27 integrated native facts retained and checked against endpoints/evidence individuals. Four Rhea equations plus the exact native tyrosine/alanine aminotransferase equation balance independently, yielding 20 material roles. The added NAD activity has five material edges and a bounded primary-evidence pathway membership. Biosynthetic reverse aminotransferase directions are preserved; native layout/loop inconsistencies do not determine inferred handoffs. |
| identity | UniProtKB:P32178,P20049,P53090,P38840; exact SGD mappings; original native activities and ScTyrA construct Methods; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | Four reviewed S288c references map exactly to native SGD participants. P20049 NADP-only catalytic commentary and NAD+ IDA GO evidence are distinguished; the inspected 2019 paper supports both cofactors. Synthetic ScTyrA in pET28a is not asserted identical to the complete current 452-residue sequence: full insert/tag sequence and host strain were unavailable in inspected main text. Shared Aro7 and Aro8 preparations and Aro9 homology-based cofactor annotation remain explicitly qualified. |
| primary | PMID:30771296; PMID:6060189; PMID:9642265; PMID:12455686; PMID:23893908; PMID:9491082; PMID:9491083; Lopez2019 archived original author PDF complete main text/captions/Table1, original Figures1/3/4/Table1 pixels; all original Wiley1967 pages; JBC1998 complete main text/Figures1–3/TableI; relevant Gcn4 localization Methods/Results/Figure4; full Aro8 structure article/figures; ARO8/ARO9 abstracts only. | supports | Purified recombinant ScTyrA supports both NAD+ and NADP+ prephenate dehydrogenase, preferring NAD+. Tyrosine inhibits both activities without abolishing them at the highest tested concentration. Historical extract phenylalanine activation applies to the NAD reaction and remains separate from modern protein-specific evidence and expression effects. Aro7 catalysis/regulation, tagged localization and Aro8 cofactor structure retain their original assay boundaries; aminotransferase genetics is not exact amino-donor turnover. |
| boundaries | PMID:30771296; PMID:6060189; PMID:9642265; PMID:12455686; PMID:23893908; PMID:9491082; PMID:9491083; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | No exact Rhea family is assigned to the native tyrosine/alanine reaction; its native frame roles and ChEBI balance are explicit. Modern ScTyrA full construct sequence, host strain and supplements are not inspected. Table1 catalytic-efficiency values are arithmetically inconsistent with kcat/Km, so no exact kinetics are imported. Figure3 caption wording is not direct tyrosine-product evidence; low arogenate activity precludes an absolute substrate-exclusivity claim. Native nuclear Aro7, fixed PLP occupancy, mutant-derived atomic mechanisms, direct channeling and cellular flux remain unasserted. |
| projection | data/pathways/tyrosine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-4120.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 58 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tyrosine-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- ARO8/ARO9 genetics are abstract-only; exact donor specificity is retained from integrated native source assertions, not inferred from generic Rhea17533.
- No exact Rhea family was assigned to the native tyrosine/alanine aminotransferase; the exact native equation balances independently.
- The full ScTyrA insert/tag sequence and host strain were not specified in inspected main text; no exact modern-reference equivalence.
- Table1 kinetic efficiency values conflict arithmetically with printed kcat and Km; no exact kinetics imported. Figure3 caption wording is not direct product proof, and very low arogenate activity precludes absolute substrate exclusivity.
- Native pathway ordering includes alternative transaminase loop/layout discrepancies; handoffs derive explicitly from balanced chemistry rather than those layouts.
- Historical extract activation and modern recombinant inhibition are preparation-specific; no gene-expression effect is substituted for direct catalysis.
- No native nuclear Aro7 localization, fixed PLP occupancy, physical channeling, complete cellular flux or mutant-derived native atomic mechanism is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All six selected microbial records were held unchanged during the required full suite. Seven Rhea identities were added from independently inspected pinned ontology and matched to the balanced current Rhea source; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T001120Z-tyrosine-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast tyrosine biosynthesis causal graph
started_at: '2026-12-10T23:31:23Z'
finished_at: '2026-12-11T00:11:20Z'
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
summary: Five activities have 58 evidence-bearing edges and 20 balanced material roles.
  The experimentally supported NAD-dependent prephenate route complements the retained
  native NADP route. Five exact record memberships, six inferred handoffs and preparation-specific
  Aro7, aminotransferase and Tyr1 evidence preserve alternative-route and assay scope.
source:
  git_revision: ce78eb1ddf4f214417ca97756e61d4cbfbc79fe6
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 2e0b98802cd9d9fc2f667538bc731e680309194ce64e6a11a2effdb27d1b9f5a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 265b6880f4bf44d70804f7ce929029b3fe80ad1e6d9d4be38ef58f196ff0af76
    role: context
  - path: data/pathways/tyrosine-biosynthesis.yaml
    sha256: 0f49dc3550cd08bf3751c299cb92dce926fd231cf0d8cf3589ee6d4b273ccb4d
    role: target
  - path: research/causal_graphs/2026-12-10/seventeenth-batch-authority-additions.json
    sha256: db5542267565740b59665b346be0dbf00c497cded203cd6949f9e7e20ecf7295
    role: context
  - path: research/causal_graphs/2026-12-10/tyrosine-yeast-sources.json
    sha256: 00dd4e494e43ea0ba99ab4b145c14ba596a933863cb29b7e85898e414fcb2ae2
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-4120
  path: data/pathways/tyrosine-biosynthesis.yaml
  label: tyrosine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tyrosine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4120
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 58 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
evidence:
- evidence_id: native
  kind: database
  reference: Original gomodel:YeastPathways_PWY3O-4120 member; ten exact YeastCyc22.5
    frames; Rhea142 families13897/21640/13869/15093; native RXN3O-4157; ChEBI255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: All 27 integrated native facts retained and checked against endpoints/evidence
    individuals. Four Rhea equations plus the exact native tyrosine/alanine aminotransferase
    equation balance independently, yielding 20 material roles. The added NAD activity
    has five material edges and a bounded primary-evidence pathway membership. Biosynthetic
    reverse aminotransferase directions are preserved; native layout/loop inconsistencies
    do not determine inferred handoffs.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P32178,P20049,P53090,P38840; exact SGD mappings; original native
    activities and ScTyrA construct Methods
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: 'Four reviewed S288c references map exactly to native SGD participants.
    P20049 NADP-only catalytic commentary and NAD+ IDA GO evidence are distinguished;
    the inspected 2019 paper supports both cofactors. Synthetic ScTyrA in pET28a is
    not asserted identical to the complete current 452-residue sequence: full insert/tag
    sequence and host strain were unavailable in inspected main text. Shared Aro7
    and Aro8 preparations and Aro9 homology-based cofactor annotation remain explicitly
    qualified.'
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:30771296; PMID:6060189; PMID:9642265; PMID:12455686; PMID:23893908;
    PMID:9491082; PMID:9491083
  locator: Lopez2019 archived original author PDF complete main text/captions/Table1,
    original Figures1/3/4/Table1 pixels; all original Wiley1967 pages; JBC1998 complete
    main text/Figures1–3/TableI; relevant Gcn4 localization Methods/Results/Figure4;
    full Aro8 structure article/figures; ARO8/ARO9 abstracts only.
  summary: Purified recombinant ScTyrA supports both NAD+ and NADP+ prephenate dehydrogenase,
    preferring NAD+. Tyrosine inhibits both activities without abolishing them at
    the highest tested concentration. Historical extract phenylalanine activation
    applies to the NAD reaction and remains separate from modern protein-specific
    evidence and expression effects. Aro7 catalysis/regulation, tagged localization
    and Aro8 cofactor structure retain their original assay boundaries; aminotransferase
    genetics is not exact amino-donor turnover.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:30771296; PMID:6060189; PMID:9642265; PMID:12455686; PMID:23893908;
    PMID:9491082; PMID:9491083; original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: No exact Rhea family is assigned to the native tyrosine/alanine reaction;
    its native frame roles and ChEBI balance are explicit. Modern ScTyrA full construct
    sequence, host strain and supplements are not inspected. Table1 catalytic-efficiency
    values are arithmetically inconsistent with kcat/Km, so no exact kinetics are
    imported. Figure3 caption wording is not direct tyrosine-product evidence; low
    arogenate activity precludes an absolute substrate-exclusivity claim. Native nuclear
    Aro7, fixed PLP occupancy, mutant-derived atomic mechanisms, direct channeling
    and cellular flux remain unasserted.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/tyrosine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-4120.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 58 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tyrosine-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T00:11:20Z'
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
  summary: 'Four reviewed S288c references map exactly to native SGD participants.
    P20049 NADP-only catalytic commentary and NAD+ IDA GO evidence are distinguished;
    the inspected 2019 paper supports both cofactors. Synthetic ScTyrA in pET28a is
    not asserted identical to the complete current 452-residue sequence: full insert/tag
    sequence and host strain were unavailable in inspected main text. Shared Aro7
    and Aro8 preparations and Aro9 homology-based cofactor annotation remain explicitly
    qualified.'
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: Modern S288c references are separated from synthetic recombinant E. coli-expressed
      ScTyrA, historical S288C/HK11 extract preparations, RH1242 yeast Aro7, RH1347
      GFP-Aro7, Rosetta2(DE3) Aro8 and unresolved 1998 genetic backgrounds.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 27 integrated native facts retained and checked against endpoints/evidence
      individuals. Four Rhea equations plus the exact native tyrosine/alanine aminotransferase
      equation balance independently, yielding 20 material roles. The added NAD activity
      has five material edges and a bounded primary-evidence pathway membership. Biosynthetic
      reverse aminotransferase directions are preserved; native layout/loop inconsistencies
      do not determine inferred handoffs.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Four original activities and the added NAD route have complete material,
      catalyst-evidence and record-membership accounting. All 20 roles, five memberships
      and six inferred handoffs checked; no cytosolic measurement is invented for
      the new in-vitro route. Four added Tyr-related edges represent two recombinant
      catalytic activities, bounded tyrosine inhibition and reaction-level historical
      phenylalanine activation. Shared aromatic-pathway evidence is scoped independently
      in this record.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 27 integrated native facts retained and checked against endpoints/evidence
    individuals. Four Rhea equations plus the exact native tyrosine/alanine aminotransferase
    equation balance independently, yielding 20 material roles. The added NAD activity
    has five material edges and a bounded primary-evidence pathway membership. Biosynthetic
    reverse aminotransferase directions are preserved; native layout/loop inconsistencies
    do not determine inferred handoffs.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: Modern S288c references are separated from synthetic recombinant E. coli-expressed
      ScTyrA, historical S288C/HK11 extract preparations, RH1242 yeast Aro7, RH1347
      GFP-Aro7, Rosetta2(DE3) Aro8 and unresolved 1998 genetic backgrounds.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 27 integrated native facts retained and checked against endpoints/evidence
      individuals. Four Rhea equations plus the exact native tyrosine/alanine aminotransferase
      equation balance independently, yielding 20 material roles. The added NAD activity
      has five material edges and a bounded primary-evidence pathway membership. Biosynthetic
      reverse aminotransferase directions are preserved; native layout/loop inconsistencies
      do not determine inferred handoffs.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Four original activities and the added NAD route have complete material,
      catalyst-evidence and record-membership accounting. All 20 roles, five memberships
      and six inferred handoffs checked; no cytosolic measurement is invented for
      the new in-vitro route. Four added Tyr-related edges represent two recombinant
      catalytic activities, bounded tyrosine inhibition and reaction-level historical
      phenylalanine activation. Shared aromatic-pathway evidence is scoped independently
      in this record.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Purified recombinant ScTyrA supports both NAD+ and NADP+ prephenate dehydrogenase,
    preferring NAD+. Tyrosine inhibits both activities without abolishing them at
    the highest tested concentration. Historical extract phenylalanine activation
    applies to the NAD reaction and remains separate from modern protein-specific
    evidence and expression effects. Aro7 catalysis/regulation, tagged localization
    and Aro8 cofactor structure retain their original assay boundaries; aminotransferase
    genetics is not exact amino-donor turnover.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: Modern S288c references are separated from synthetic recombinant E. coli-expressed
      ScTyrA, historical S288C/HK11 extract preparations, RH1242 yeast Aro7, RH1347
      GFP-Aro7, Rosetta2(DE3) Aro8 and unresolved 1998 genetic backgrounds.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 27 integrated native facts retained and checked against endpoints/evidence
      individuals. Four Rhea equations plus the exact native tyrosine/alanine aminotransferase
      equation balance independently, yielding 20 material roles. The added NAD activity
      has five material edges and a bounded primary-evidence pathway membership. Biosynthetic
      reverse aminotransferase directions are preserved; native layout/loop inconsistencies
      do not determine inferred handoffs.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Four original activities and the added NAD route have complete material,
      catalyst-evidence and record-membership accounting. All 20 roles, five memberships
      and six inferred handoffs checked; no cytosolic measurement is invented for
      the new in-vitro route. Four added Tyr-related edges represent two recombinant
      catalytic activities, bounded tyrosine inhibition and reaction-level historical
      phenylalanine activation. Shared aromatic-pathway evidence is scoped independently
      in this record.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Four original activities and the added NAD route have complete material,
    catalyst-evidence and record-membership accounting. All 20 roles, five memberships
    and six inferred handoffs checked; no cytosolic measurement is invented for the
    new in-vitro route. Four added Tyr-related edges represent two recombinant catalytic
    activities, bounded tyrosine inhibition and reaction-level historical phenylalanine
    activation. Shared aromatic-pathway evidence is scoped independently in this record.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Modern S288c references are separated from synthetic recombinant E. coli-expressed
      ScTyrA, historical S288C/HK11 extract preparations, RH1242 yeast Aro7, RH1347
      GFP-Aro7, Rosetta2(DE3) Aro8 and unresolved 1998 genetic backgrounds.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 27 integrated native facts retained and checked against endpoints/evidence
      individuals. Four Rhea equations plus the exact native tyrosine/alanine aminotransferase
      equation balance independently, yielding 20 material roles. The added NAD activity
      has five material edges and a bounded primary-evidence pathway membership. Biosynthetic
      reverse aminotransferase directions are preserved; native layout/loop inconsistencies
      do not determine inferred handoffs.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Four original activities and the added NAD route have complete material,
      catalyst-evidence and record-membership accounting. All 20 roles, five memberships
      and six inferred handoffs checked; no cytosolic measurement is invented for
      the new in-vitro route. Four added Tyr-related edges represent two recombinant
      catalytic activities, bounded tyrosine inhibition and reaction-level historical
      phenylalanine activation. Shared aromatic-pathway evidence is scoped independently
      in this record.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: No exact Rhea family is assigned to the native tyrosine/alanine reaction;
    its native frame roles and ChEBI balance are explicit. Modern ScTyrA full construct
    sequence, host strain and supplements are not inspected. Table1 catalytic-efficiency
    values are arithmetically inconsistent with kcat/Km, so no exact kinetics are
    imported. Figure3 caption wording is not direct tyrosine-product evidence; low
    arogenate activity precludes an absolute substrate-exclusivity claim. Native nuclear
    Aro7, fixed PLP occupancy, mutant-derived atomic mechanisms, direct channeling
    and cellular flux remain unasserted.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: Modern S288c references are separated from synthetic recombinant E. coli-expressed
      ScTyrA, historical S288C/HK11 extract preparations, RH1242 yeast Aro7, RH1347
      GFP-Aro7, Rosetta2(DE3) Aro8 and unresolved 1998 genetic backgrounds.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 27 integrated native facts retained and checked against endpoints/evidence
      individuals. Four Rhea equations plus the exact native tyrosine/alanine aminotransferase
      equation balance independently, yielding 20 material roles. The added NAD activity
      has five material edges and a bounded primary-evidence pathway membership. Biosynthetic
      reverse aminotransferase directions are preserved; native layout/loop inconsistencies
      do not determine inferred handoffs.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Four original activities and the added NAD route have complete material,
      catalyst-evidence and record-membership accounting. All 20 roles, five memberships
      and six inferred handoffs checked; no cytosolic measurement is invented for
      the new in-vitro route. Four added Tyr-related edges represent two recombinant
      catalytic activities, bounded tyrosine inhibition and reaction-level historical
      phenylalanine activation. Shared aromatic-pathway evidence is scoped independently
      in this record.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4120
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- ARO8/ARO9 genetics are abstract-only; exact donor specificity is retained from integrated
  native source assertions, not inferred from generic Rhea17533.
- No exact Rhea family was assigned to the native tyrosine/alanine aminotransferase;
  the exact native equation balances independently.
- The full ScTyrA insert/tag sequence and host strain were not specified in inspected
  main text; no exact modern-reference equivalence.
- Table1 kinetic efficiency values conflict arithmetically with printed kcat and Km;
  no exact kinetics imported. Figure3 caption wording is not direct product proof,
  and very low arogenate activity precludes absolute substrate exclusivity.
- Native pathway ordering includes alternative transaminase loop/layout discrepancies;
  handoffs derive explicitly from balanced chemistry rather than those layouts.
- Historical extract activation and modern recombinant inhibition are preparation-specific;
  no gene-expression effect is substituted for direct catalysis.
- No native nuclear Aro7 localization, fixed PLP occupancy, physical channeling, complete
  cellular flux or mutant-derived native atomic mechanism is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All six selected microbial records were held unchanged during the required full
  suite. Seven Rhea identities were added from independently inspected pinned ontology
  and matched to the balanced current Rhea source; all previous authority terms and
  sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
