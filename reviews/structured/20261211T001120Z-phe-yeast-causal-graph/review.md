# Scientific self-review of yeast phenylalanine biosynthesis causal graph

- Review: 20261211T001120Z-phe-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T23:31:19Z
- Finished UTC: 2026-12-11T00:11:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four issued activities have 46 evidence-bearing edges, 15 balanced material roles, four exact record memberships and three explicitly inferred handoffs. Aro7 catalysis and regulation, tagged localization, Aro8 structural cofactor evidence, ARO8/ARO9 genetics and historical dehydratase activity retain distinct preparation and evidence scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ce78eb1ddf4f214417ca97756e61d4cbfbc79fe6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4153 | data/pathways/phenylalanine-biosynthesis.yaml | maintained | phenylalanine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4153 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4153 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4153 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4153 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4153 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4153 | ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4153 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4153 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4153 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx | passed | True | gomodel:YeastPathways_PWY3O-4153 | All 46 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4153 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-4153.

Four reviewed S288c reference identities map exactly to native SGD participants. Pha2 remains probable with ECO:0000305 catalytic annotation, and the historical extract is not equated to purified modern Pha2. Native-sequence RH1242 Aro7, RH1347 GFP-Aro7, bacterial recombinant Aro8 crystal protein and abstract-level aro8/aro9 mutants are qualified separately. No fixed PLP occupancy or exact historical-to-current sequence equivalence is claimed.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4153.

All 27 original facts and their integrated ECO:0000245/GO_REF:0000123 evidence were read and retained. Four equations balance with 15 material roles. Chorismate mutase and prephenate dehydratase are forward; glutamate- and alanine-dependent aminotransferases use biosynthetic reverse orientations. Four exact pathway memberships and three material handoffs preserve the alternative routes.

### Catalytic and regulatory evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4153.

Purified yeast Aro7 catalysis, tyrosine inhibition and tryptophan/weak phenylalanine activation are preparation-specific. GFP-Aro7 is cytoplasmic; nuclear signals require engineered Gcn4 targeting sequences. Recombinant Aro8 structure supports heterogeneous PLP/PMP association, not universal half-site activity. Historical yeast extracts support prephenate-dehydratase reaction output. Double-mutant/complementation abstracts support genetic contributions of both aminotransferases without isolated substrate-pair turnover.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-4153.

All native facts and four activities checked bidirectionally; 15 material roles independently balanced, four memberships explicit and three handoffs labeled curator inference. Six added primary edges distinguish two genetic enables, purified Aro7 catalysis and three bounded regulatory effects. Existing location/cofactor and reaction-output edges gain narrowly scoped evidence, with no claim of physiological flux or direct substrate channeling.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-4153.

Pha2-specific isolated turnover is unresolved. Full 1998 ARO8/ARO9 Methods were unavailable. Aro9 generic catalytic annotation conflicts with its explicit substrate-function comment; exact alanine roles remain native assertions. The native pathway comment swaps ketoacid names, while inspected equations resolve exact chemistry. Aro7 TableI phenylalanine kinetic value differs from UniProt; exact kinetics are omitted. No direct phenylalanine binding is inferred from weak activation, and no native nuclear Aro7 or fixed cofactor occupancy is asserted.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4153.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original gomodel:YeastPathways_PWY3O-4153 member; ten exact YeastCyc22.5 frames; Rhea142 families13897/21648/25152/13053; independent ChEBI255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | All 27 original facts and their integrated ECO:0000245/GO_REF:0000123 evidence were read and retained. Four equations balance with 15 material roles. Chorismate mutase and prephenate dehydratase are forward; glutamate- and alanine-dependent aminotransferases use biosynthetic reverse orientations. Four exact pathway memberships and three material handoffs preserve the alternative routes. |
| identity | UniProtKB:P32178,P32452,P53090,P38840; exact SGD mappings; original source activities and preparation identifiers; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | Four reviewed S288c reference identities map exactly to native SGD participants. Pha2 remains probable with ECO:0000305 catalytic annotation, and the historical extract is not equated to purified modern Pha2. Native-sequence RH1242 Aro7, RH1347 GFP-Aro7, bacterial recombinant Aro8 crystal protein and abstract-level aro8/aro9 mutants are qualified separately. No fixed PLP occupancy or exact historical-to-current sequence equivalence is claimed. |
| primary | PMID:9642265; PMID:12455686; PMID:23893908; PMID:6060189; PMID:9491082; PMID:9491083; JBC1998 original author PDF complete main text and Figures1–3/TableI; Gcn4 localization Methods/Tables1–2 and Aro7 Results/Figure4; Bulfer2013 complete main text/TableI/both figures; all 12 original Wiley1967 pages; both 1998 aminotransferase primary abstracts. | supports | Purified yeast Aro7 catalysis, tyrosine inhibition and tryptophan/weak phenylalanine activation are preparation-specific. GFP-Aro7 is cytoplasmic; nuclear signals require engineered Gcn4 targeting sequences. Recombinant Aro8 structure supports heterogeneous PLP/PMP association, not universal half-site activity. Historical yeast extracts support prephenate-dehydratase reaction output. Double-mutant/complementation abstracts support genetic contributions of both aminotransferases without isolated substrate-pair turnover. |
| boundaries | PMID:9642265; PMID:12455686; PMID:23893908; PMID:6060189; PMID:9491082; PMID:9491083; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | Pha2-specific isolated turnover is unresolved. Full 1998 ARO8/ARO9 Methods were unavailable. Aro9 generic catalytic annotation conflicts with its explicit substrate-function comment; exact alanine roles remain native assertions. The native pathway comment swaps ketoacid names, while inspected equations resolve exact chemistry. Aro7 TableI phenylalanine kinetic value differs from UniProt; exact kinetics are omitted. No direct phenylalanine binding is inferred from weak activation, and no native nuclear Aro7 or fixed cofactor occupancy is asserted. |
| projection | data/pathways/phenylalanine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-4153.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 46 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phe-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical Pha activity is not modern Pha2-specific isolated turnover; reviewed Pha2 remains probable.
- ARO8/ARO9 genetic papers were abstract-only; the Aro9 generic catalytic annotation conflicts with its explicit substrate-function comment. Exact alanine-dependent native roles are not inferred from generic Rhea17533.
- Nuclear Aro7 evidence requires engineered Gcn4 targeting sequences; no native-nuclear edge.
- Aro8 crystal cofactor heterogeneity does not establish physiological occupancy, half-site reactivity or complete atomic mechanism.
- The native pathway commentary swaps aromatic ketoacid names; correct exact chemical equations are used.
- All27native facts remain integrated source assertions; no complete physiological flux, direct channeling or universal quantitative kinetics is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All six selected microbial records were held unchanged during the required full suite. Seven Rhea identities were added from independently inspected pinned ontology and matched to the balanced current Rhea source; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T001120Z-phe-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast phenylalanine biosynthesis causal graph
started_at: '2026-12-10T23:31:19Z'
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
summary: Four issued activities have 46 evidence-bearing edges, 15 balanced material
  roles, four exact record memberships and three explicitly inferred handoffs. Aro7
  catalysis and regulation, tagged localization, Aro8 structural cofactor evidence,
  ARO8/ARO9 genetics and historical dehydratase activity retain distinct preparation
  and evidence scope.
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
  - path: data/pathways/phenylalanine-biosynthesis.yaml
    sha256: 40a49a60cad4f738d0ecb1b65b94f4980d05718df884ec142959d09f20e2609f
    role: target
  - path: research/causal_graphs/2026-12-10/phe-yeast-sources.json
    sha256: 3166f2eba7e0be0b49291e3c1ce29fbaf9f6dbde6cfc5225c3973dfee1eae483
    role: context
  - path: research/causal_graphs/2026-12-10/seventeenth-batch-authority-additions.json
    sha256: db5542267565740b59665b346be0dbf00c497cded203cd6949f9e7e20ecf7295
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-4153
  path: data/pathways/phenylalanine-biosynthesis.yaml
  label: phenylalanine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phenylalanine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4153
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 46 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
evidence:
- evidence_id: native
  kind: database
  reference: Original gomodel:YeastPathways_PWY3O-4153 member; ten exact YeastCyc22.5
    frames; Rhea142 families13897/21648/25152/13053; independent ChEBI255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: All 27 original facts and their integrated ECO:0000245/GO_REF:0000123 evidence
    were read and retained. Four equations balance with 15 material roles. Chorismate
    mutase and prephenate dehydratase are forward; glutamate- and alanine-dependent
    aminotransferases use biosynthetic reverse orientations. Four exact pathway memberships
    and three material handoffs preserve the alternative routes.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P32178,P32452,P53090,P38840; exact SGD mappings; original source
    activities and preparation identifiers
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: Four reviewed S288c reference identities map exactly to native SGD participants.
    Pha2 remains probable with ECO:0000305 catalytic annotation, and the historical
    extract is not equated to purified modern Pha2. Native-sequence RH1242 Aro7, RH1347
    GFP-Aro7, bacterial recombinant Aro8 crystal protein and abstract-level aro8/aro9
    mutants are qualified separately. No fixed PLP occupancy or exact historical-to-current
    sequence equivalence is claimed.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:9642265; PMID:12455686; PMID:23893908; PMID:6060189; PMID:9491082;
    PMID:9491083
  locator: JBC1998 original author PDF complete main text and Figures1–3/TableI; Gcn4
    localization Methods/Tables1–2 and Aro7 Results/Figure4; Bulfer2013 complete main
    text/TableI/both figures; all 12 original Wiley1967 pages; both 1998 aminotransferase
    primary abstracts.
  summary: Purified yeast Aro7 catalysis, tyrosine inhibition and tryptophan/weak
    phenylalanine activation are preparation-specific. GFP-Aro7 is cytoplasmic; nuclear
    signals require engineered Gcn4 targeting sequences. Recombinant Aro8 structure
    supports heterogeneous PLP/PMP association, not universal half-site activity.
    Historical yeast extracts support prephenate-dehydratase reaction output. Double-mutant/complementation
    abstracts support genetic contributions of both aminotransferases without isolated
    substrate-pair turnover.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:9642265; PMID:12455686; PMID:23893908; PMID:6060189; PMID:9491082;
    PMID:9491083; original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: Pha2-specific isolated turnover is unresolved. Full 1998 ARO8/ARO9 Methods
    were unavailable. Aro9 generic catalytic annotation conflicts with its explicit
    substrate-function comment; exact alanine roles remain native assertions. The
    native pathway comment swaps ketoacid names, while inspected equations resolve
    exact chemistry. Aro7 TableI phenylalanine kinetic value differs from UniProt;
    exact kinetics are omitted. No direct phenylalanine binding is inferred from weak
    activation, and no native nuclear Aro7 or fixed cofactor occupancy is asserted.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phenylalanine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-4153.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 46 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phe-yeast-sources.json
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
  summary: Four reviewed S288c reference identities map exactly to native SGD participants.
    Pha2 remains probable with ECO:0000305 catalytic annotation, and the historical
    extract is not equated to purified modern Pha2. Native-sequence RH1242 Aro7, RH1347
    GFP-Aro7, bacterial recombinant Aro8 crystal protein and abstract-level aro8/aro9
    mutants are qualified separately. No fixed PLP occupancy or exact historical-to-current
    sequence equivalence is claimed.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: S288c reference identity is separated from RH1242 yeast overexpression,
      S288c-congenic RH1347 GFP-Aro7, Rosetta2(DE3) recombinant Aro8, historical S288C
      extract and strain-unresolved abstract-level aro8/aro9 genetics.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 27 original facts and their integrated ECO:0000245/GO_REF:0000123 evidence
      were read and retained. Four equations balance with 15 material roles. Chorismate
      mutase and prephenate dehydratase are forward; glutamate- and alanine-dependent
      aminotransferases use biosynthetic reverse orientations. Four exact pathway
      memberships and three material handoffs preserve the alternative routes.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All native facts and four activities checked bidirectionally; 15 material
      roles independently balanced, four memberships explicit and three handoffs labeled
      curator inference. Six added primary edges distinguish two genetic enables,
      purified Aro7 catalysis and three bounded regulatory effects. Existing location/cofactor
      and reaction-output edges gain narrowly scoped evidence, with no claim of physiological
      flux or direct substrate channeling.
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
  - gomodel:YeastPathways_PWY3O-4153
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 27 original facts and their integrated ECO:0000245/GO_REF:0000123 evidence
    were read and retained. Four equations balance with 15 material roles. Chorismate
    mutase and prephenate dehydratase are forward; glutamate- and alanine-dependent
    aminotransferases use biosynthetic reverse orientations. Four exact pathway memberships
    and three material handoffs preserve the alternative routes.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: S288c reference identity is separated from RH1242 yeast overexpression,
      S288c-congenic RH1347 GFP-Aro7, Rosetta2(DE3) recombinant Aro8, historical S288C
      extract and strain-unresolved abstract-level aro8/aro9 genetics.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 27 original facts and their integrated ECO:0000245/GO_REF:0000123 evidence
      were read and retained. Four equations balance with 15 material roles. Chorismate
      mutase and prephenate dehydratase are forward; glutamate- and alanine-dependent
      aminotransferases use biosynthetic reverse orientations. Four exact pathway
      memberships and three material handoffs preserve the alternative routes.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All native facts and four activities checked bidirectionally; 15 material
      roles independently balanced, four memberships explicit and three handoffs labeled
      curator inference. Six added primary edges distinguish two genetic enables,
      purified Aro7 catalysis and three bounded regulatory effects. Existing location/cofactor
      and reaction-output edges gain narrowly scoped evidence, with no claim of physiological
      flux or direct substrate channeling.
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
  - gomodel:YeastPathways_PWY3O-4153
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Purified yeast Aro7 catalysis, tyrosine inhibition and tryptophan/weak
    phenylalanine activation are preparation-specific. GFP-Aro7 is cytoplasmic; nuclear
    signals require engineered Gcn4 targeting sequences. Recombinant Aro8 structure
    supports heterogeneous PLP/PMP association, not universal half-site activity.
    Historical yeast extracts support prephenate-dehydratase reaction output. Double-mutant/complementation
    abstracts support genetic contributions of both aminotransferases without isolated
    substrate-pair turnover.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: S288c reference identity is separated from RH1242 yeast overexpression,
      S288c-congenic RH1347 GFP-Aro7, Rosetta2(DE3) recombinant Aro8, historical S288C
      extract and strain-unresolved abstract-level aro8/aro9 genetics.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 27 original facts and their integrated ECO:0000245/GO_REF:0000123 evidence
      were read and retained. Four equations balance with 15 material roles. Chorismate
      mutase and prephenate dehydratase are forward; glutamate- and alanine-dependent
      aminotransferases use biosynthetic reverse orientations. Four exact pathway
      memberships and three material handoffs preserve the alternative routes.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All native facts and four activities checked bidirectionally; 15 material
      roles independently balanced, four memberships explicit and three handoffs labeled
      curator inference. Six added primary edges distinguish two genetic enables,
      purified Aro7 catalysis and three bounded regulatory effects. Existing location/cofactor
      and reaction-output edges gain narrowly scoped evidence, with no claim of physiological
      flux or direct substrate channeling.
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
  - gomodel:YeastPathways_PWY3O-4153
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All native facts and four activities checked bidirectionally; 15 material
    roles independently balanced, four memberships explicit and three handoffs labeled
    curator inference. Six added primary edges distinguish two genetic enables, purified
    Aro7 catalysis and three bounded regulatory effects. Existing location/cofactor
    and reaction-output edges gain narrowly scoped evidence, with no claim of physiological
    flux or direct substrate channeling.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference identity is separated from RH1242 yeast overexpression,
      S288c-congenic RH1347 GFP-Aro7, Rosetta2(DE3) recombinant Aro8, historical S288C
      extract and strain-unresolved abstract-level aro8/aro9 genetics.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 27 original facts and their integrated ECO:0000245/GO_REF:0000123 evidence
      were read and retained. Four equations balance with 15 material roles. Chorismate
      mutase and prephenate dehydratase are forward; glutamate- and alanine-dependent
      aminotransferases use biosynthetic reverse orientations. Four exact pathway
      memberships and three material handoffs preserve the alternative routes.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All native facts and four activities checked bidirectionally; 15 material
      roles independently balanced, four memberships explicit and three handoffs labeled
      curator inference. Six added primary edges distinguish two genetic enables,
      purified Aro7 catalysis and three bounded regulatory effects. Existing location/cofactor
      and reaction-output edges gain narrowly scoped evidence, with no claim of physiological
      flux or direct substrate channeling.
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
  - gomodel:YeastPathways_PWY3O-4153
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Pha2-specific isolated turnover is unresolved. Full 1998 ARO8/ARO9 Methods
    were unavailable. Aro9 generic catalytic annotation conflicts with its explicit
    substrate-function comment; exact alanine roles remain native assertions. The
    native pathway comment swaps ketoacid names, while inspected equations resolve
    exact chemistry. Aro7 TableI phenylalanine kinetic value differs from UniProt;
    exact kinetics are omitted. No direct phenylalanine binding is inferred from weak
    activation, and no native nuclear Aro7 or fixed cofactor occupancy is asserted.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: S288c reference identity is separated from RH1242 yeast overexpression,
      S288c-congenic RH1347 GFP-Aro7, Rosetta2(DE3) recombinant Aro8, historical S288C
      extract and strain-unresolved abstract-level aro8/aro9 genetics.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 27 original facts and their integrated ECO:0000245/GO_REF:0000123 evidence
      were read and retained. Four equations balance with 15 material roles. Chorismate
      mutase and prephenate dehydratase are forward; glutamate- and alanine-dependent
      aminotransferases use biosynthetic reverse orientations. Four exact pathway
      memberships and three material handoffs preserve the alternative routes.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All native facts and four activities checked bidirectionally; 15 material
      roles independently balanced, four memberships explicit and three handoffs labeled
      curator inference. Six added primary edges distinguish two genetic enables,
      purified Aro7 catalysis and three bounded regulatory effects. Existing location/cofactor
      and reaction-output edges gain narrowly scoped evidence, with no claim of physiological
      flux or direct substrate channeling.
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
  - gomodel:YeastPathways_PWY3O-4153
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4153
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical Pha activity is not modern Pha2-specific isolated turnover; reviewed
  Pha2 remains probable.
- ARO8/ARO9 genetic papers were abstract-only; the Aro9 generic catalytic annotation
  conflicts with its explicit substrate-function comment. Exact alanine-dependent
  native roles are not inferred from generic Rhea17533.
- Nuclear Aro7 evidence requires engineered Gcn4 targeting sequences; no native-nuclear
  edge.
- Aro8 crystal cofactor heterogeneity does not establish physiological occupancy,
  half-site reactivity or complete atomic mechanism.
- The native pathway commentary swaps aromatic ketoacid names; correct exact chemical
  equations are used.
- All27native facts remain integrated source assertions; no complete physiological
  flux, direct channeling or universal quantitative kinetics is claimed.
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
