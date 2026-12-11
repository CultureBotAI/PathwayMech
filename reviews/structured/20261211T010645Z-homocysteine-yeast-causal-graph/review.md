# Scientific self-review of yeast homocysteine biosynthesis and alternative Hsu1 catalyst

- Review: 20261211T010645Z-homocysteine-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T00:23:54Z
- Finished UTC: 2026-12-11T01:06:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two issued activities have 28 evidence-bearing edges and nine balanced material roles. Exact Hsu1 Q12198 identity and preparation-specific Hsu1/Met17 catalysis extend the graph, with Met2 genetic support and explicitly bounded historical chemistry.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a376a8a74a97a5becc35fa3fd33c200cc5f0f573.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5344 | data/pathways/l-homocysteine-biosynthesis.yaml | maintained | L-homocysteine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5344 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5344 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5344 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5344 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5344 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5344 | ========== 8252 passed, 3 skipped, 12 warnings in 2535.54s (0:42:15) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-5344 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5344 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5344 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch18/kgx | passed | True | gomodel:YeastPathways_PWY-5344 | All 28 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5344 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-5344.

Met2 entry 196/sequence 2 and Met17 entry 225/sequence 3 map exactly to native SGD participants. New Hsu1 Q12198 is a reviewed 575-residue S288c reference with exact SGD:S000003981 cross-reference. Original native JSON supplies its independent authority name and synonyms. Historical strain 6 activity and tagged/cleaved 2022 constructs are not assumed sequence-identical to current reference proteins.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY-5344.

All 16 original integrated facts are retained. The homoserine-acetylation equation balances four material roles. The native H2S input/H+ output convention balances five sulfhydrylase roles and is formally related to the Rhea hydrosulfide equation; explicit species are not conflated. Two exact memberships supplement broader process membership.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY-5344.

The 1987 approximately 30%-pure preparation supports O-acetylhomoserine formation at reaction level. Yu 2022 met2 deletion prevents NaHS rescue in a met17-deficient background. Van Oss purified, TEV-cleaved His10-mRuby2 Met17/Hsu1 preparations produced LC-MS-verified homocysteine. Yu retained His/thioredoxin preparations and Hsu1-GFP omission controls provide additional activity and PLP support with DTNB-background limits.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-5344.

All 16 native facts, both source reactions, nine material roles and all relevant protein annotations were checked bidirectionally. Two memberships, Met2 genetic support, four construct-specific catalytic edges, Hsu1 PLP dependence and homology-only location were added. Native reaction order/location, formal acid dissociation and measured enzyme activity remain distinct.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY-5344.

Figure 3 OAH concentrations are in mM whereas reviewed kinetic annotations use µM; no exact constants are imported. Hsu1 K376A impurity/altered-migration and possible-folding effects prevent a precise residue-mechanism claim. Predicted monomeric structure is not experimental assembly evidence. Conditional growth rescue does not establish universal MET17 auxotrophy, and Hsu1 cytoplasmic location remains a homology annotation.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5344.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original gomodel:YeastPathways_PWY-5344; five exact YeastCyc22.5 frames; Rhea142 families13701/27822; ChEBI255; Complete native facts and frame fields; all material roles and independent chemical balance. | supports | All 16 original integrated facts are retained. The homoserine-acetylation equation balances four material roles. The native H2S input/H+ output convention balances five sulfhydrylase roles and is formally related to the Rhea hydrosulfide equation; explicit species are not conflated. Two exact memberships supplement broader process membership. |
| identity | UniProtKB:P08465, P06106 and Q12198; exact SGD mappings; original2022 construct tables; Exact accession, SGD cross-reference, source versions and experimental constructs. | supports | Met2 entry 196/sequence 2 and Met17 entry 225/sequence 3 map exactly to native SGD participants. New Hsu1 Q12198 is a reviewed 575-residue S288c reference with exact SGD:S000003981 cross-reference. Original native JSON supplies its independent authority name and synonyms. Historical strain 6 activity and tagged/cleaved 2022 constructs are not assumed sequence-identical to current reference proteins. |
| primary | PMID:3301801; PMID:36379252; PMID:36455053; DOI:10.1016/j.jbc.2022.102697 supplementary information; All six 1987 original scans; complete 2022 Van Oss and Yu main texts; original Figure 3 for both studies; Van Oss supplementary Methods/captions plus original FigureS9 and Tables S7/S10. | supports | The 1987 approximately 30%-pure preparation supports O-acetylhomoserine formation at reaction level. Yu 2022 met2 deletion prevents NaHS rescue in a met17-deficient background. Van Oss purified, TEV-cleaved His10-mRuby2 Met17/Hsu1 preparations produced LC-MS-verified homocysteine. Yu retained His/thioredoxin preparations and Hsu1-GFP omission controls provide additional activity and PLP support with DTNB-background limits. |
| boundaries | PMID:3301801; PMID:36379252; PMID:36455053; DOI:10.1016/j.jbc.2022.102697 supplementary information; original source annotations; Original assay methods, figure/table limitations, conflicting evidence and evidence access. | supports | Figure 3 OAH concentrations are in mM whereas reviewed kinetic annotations use µM; no exact constants are imported. Hsu1 K376A impurity/altered-migration and possible-folding effects prevent a precise residue-mechanism claim. Predicted monomeric structure is not experimental assembly evidence. Conditional growth rescue does not establish universal MET17 auxotrophy, and Hsu1 cytoplasmic location remains a homology annotation. |
| projection | data/pathways/l-homocysteine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-5344.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 28 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/homocysteine-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native ordering and cytosolic reaction placements remain integrated source claims; Hsu1 location is homology-based.
- 1987 strain-6 enzyme was about 30% pure and lacked full sequence identity; weak SAM/SAH effects are not proof of direct feedback regulation.
- Reviewed UniProt Km units differ from the original 2022 mM OAH axis; no exact constants imported.
- Hsu1 K376A loss of activity cannot distinguish direct catalytic chemistry from folding effects in the impurity-containing preparation.
- Predicted Hsu1 monomeric structure is not a measured oligomer state.
- Yu 2022 DTNB thiol readout is not molecule-specific and has substantial background; separate LC-MS results support homocysteine formation.
- Growth rescue depends on medium, density, temperature and gas exchange; no universal MET17 auxotrophy or direct H2S regulatory receptor mechanism is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full suite. Eight Rhea identities were added from independently inspected pinned ontology and matched to the balanced current Rhea source; the new Hsu1 identity was extracted from original reviewed UniProt JSON. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T010645Z-homocysteine-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast homocysteine biosynthesis and alternative Hsu1
  catalyst
started_at: '2026-12-11T00:23:54Z'
finished_at: '2026-12-11T01:06:45Z'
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
summary: Two issued activities have 28 evidence-bearing edges and nine balanced material
  roles. Exact Hsu1 Q12198 identity and preparation-specific Hsu1/Met17 catalysis
  extend the graph, with Met2 genetic support and explicitly bounded historical chemistry.
source:
  git_revision: a376a8a74a97a5becc35fa3fd33c200cc5f0f573
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 653e31962b1999fccef220f90d87980486c99a0c44d0495b7486b0991611c6e1
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 12668de3e7f615b446cf9eb0ebe8d771e0b07737877d1b6a92a41bb89d5b7acf
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 556a0740b7e176840742838a64f1e68287610b682cbe7b9defd9f7aa271531c6
    role: context
  - path: data/pathways/l-homocysteine-biosynthesis.yaml
    sha256: 717a5fd4774c506ccea74a53b381853b2ec92ff8b0f4a7d426927e96ed1c063c
    role: target
  - path: research/causal_graphs/2026-12-10/eighteenth-batch-authority-additions.json
    sha256: 68f6a5229d7a1deaf7caeb6bbf5e23f281466eedb811d0818bb8e6287a35695d
    role: context
  - path: research/causal_graphs/2026-12-10/homocysteine-yeast-sources.json
    sha256: 49ac4bf24a3cc6e9b505848c88693e19e9de1eab74fa2ceeab1a52b2270613a2
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-5344
  path: data/pathways/l-homocysteine-biosynthesis.yaml
  label: L-homocysteine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-homocysteine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5344
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2535.54s (0:42:15) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch18/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch18/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 28 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5344
evidence:
- evidence_id: native
  kind: database
  reference: Original gomodel:YeastPathways_PWY-5344; five exact YeastCyc22.5 frames;
    Rhea142 families13701/27822; ChEBI255
  locator: Complete native facts and frame fields; all material roles and independent
    chemical balance.
  summary: All 16 original integrated facts are retained. The homoserine-acetylation
    equation balances four material roles. The native H2S input/H+ output convention
    balances five sulfhydrylase roles and is formally related to the Rhea hydrosulfide
    equation; explicit species are not conflated. Two exact memberships supplement
    broader process membership.
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P08465, P06106 and Q12198; exact SGD mappings; original2022
    construct tables
  locator: Exact accession, SGD cross-reference, source versions and experimental
    constructs.
  summary: Met2 entry 196/sequence 2 and Met17 entry 225/sequence 3 map exactly to
    native SGD participants. New Hsu1 Q12198 is a reviewed 575-residue S288c reference
    with exact SGD:S000003981 cross-reference. Original native JSON supplies its independent
    authority name and synonyms. Historical strain 6 activity and tagged/cleaved 2022
    constructs are not assumed sequence-identical to current reference proteins.
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:3301801; PMID:36379252; PMID:36455053; DOI:10.1016/j.jbc.2022.102697
    supplementary information
  locator: All six 1987 original scans; complete 2022 Van Oss and Yu main texts; original
    Figure 3 for both studies; Van Oss supplementary Methods/captions plus original
    FigureS9 and Tables S7/S10.
  summary: The 1987 approximately 30%-pure preparation supports O-acetylhomoserine
    formation at reaction level. Yu 2022 met2 deletion prevents NaHS rescue in a met17-deficient
    background. Van Oss purified, TEV-cleaved His10-mRuby2 Met17/Hsu1 preparations
    produced LC-MS-verified homocysteine. Yu retained His/thioredoxin preparations
    and Hsu1-GFP omission controls provide additional activity and PLP support with
    DTNB-background limits.
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:3301801; PMID:36379252; PMID:36455053; DOI:10.1016/j.jbc.2022.102697
    supplementary information; original source annotations
  locator: Original assay methods, figure/table limitations, conflicting evidence
    and evidence access.
  summary: Figure 3 OAH concentrations are in mM whereas reviewed kinetic annotations
    use µM; no exact constants are imported. Hsu1 K376A impurity/altered-migration
    and possible-folding effects prevent a precise residue-mechanism claim. Predicted
    monomeric structure is not experimental assembly evidence. Conditional growth
    rescue does not establish universal MET17 auxotrophy, and Hsu1 cytoplasmic location
    remains a homology annotation.
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-homocysteine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-5344.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 28 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/homocysteine-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T01:06:45Z'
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
  summary: Met2 entry 196/sequence 2 and Met17 entry 225/sequence 3 map exactly to
    native SGD participants. New Hsu1 Q12198 is a reviewed 575-residue S288c reference
    with exact SGD:S000003981 cross-reference. Original native JSON supplies its independent
    authority name and synonyms. Historical strain 6 activity and tagged/cleaved 2022
    constructs are not assumed sequence-identical to current reference proteins.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 16 original integrated facts are retained. The homoserine-acetylation
    equation balances four material roles. The native H2S input/H+ output convention
    balances five sulfhydrylase roles and is formally related to the Rhea hydrosulfide
    equation; explicit species are not conflated. Two exact memberships supplement
    broader process membership.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: The 1987 approximately 30%-pure preparation supports O-acetylhomoserine
    formation at reaction level. Yu 2022 met2 deletion prevents NaHS rescue in a met17-deficient
    background. Van Oss purified, TEV-cleaved His10-mRuby2 Met17/Hsu1 preparations
    produced LC-MS-verified homocysteine. Yu retained His/thioredoxin preparations
    and Hsu1-GFP omission controls provide additional activity and PLP support with
    DTNB-background limits.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 16 native facts, both source reactions, nine material roles and all
    relevant protein annotations were checked bidirectionally. Two memberships, Met2
    genetic support, four construct-specific catalytic edges, Hsu1 PLP dependence
    and homology-only location were added. Native reaction order/location, formal
    acid dissociation and measured enzyme activity remain distinct.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference proteins are distinguished from historical strain 6 partial
      purification, FY4 gene inserts expressed in BL21(DE3) RIPL CodonPlus with TEV-cleaved
      fusion tags, BY4741-derived retained His/thioredoxin fusions and Hsu1-GFP from
      the yeast GFP library.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 16 original integrated facts are retained. The homoserine-acetylation
      equation balances four material roles. The native H2S input/H+ output convention
      balances five sulfhydrylase roles and is formally related to the Rhea hydrosulfide
      equation; explicit species are not conflated. Two exact memberships supplement
      broader process membership.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 16 native facts, both source reactions, nine material roles and all
      relevant protein annotations were checked bidirectionally. Two memberships,
      Met2 genetic support, four construct-specific catalytic edges, Hsu1 PLP dependence
      and homology-only location were added. Native reaction order/location, formal
      acid dissociation and measured enzyme activity remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated source assertions, reviewed homology/high-throughput annotations
      and inspected primary experiments remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Figure 3 OAH concentrations are in mM whereas reviewed kinetic annotations
    use µM; no exact constants are imported. Hsu1 K376A impurity/altered-migration
    and possible-folding effects prevent a precise residue-mechanism claim. Predicted
    monomeric structure is not experimental assembly evidence. Conditional growth
    rescue does not establish universal MET17 auxotrophy, and Hsu1 cytoplasmic location
    remains a homology annotation.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5344
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-5344
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Native ordering and cytosolic reaction placements remain integrated source claims;
  Hsu1 location is homology-based.
- 1987 strain-6 enzyme was about 30% pure and lacked full sequence identity; weak
  SAM/SAH effects are not proof of direct feedback regulation.
- Reviewed UniProt Km units differ from the original 2022 mM OAH axis; no exact constants
  imported.
- Hsu1 K376A loss of activity cannot distinguish direct catalytic chemistry from folding
  effects in the impurity-containing preparation.
- Predicted Hsu1 monomeric structure is not a measured oligomer state.
- Yu 2022 DTNB thiol readout is not molecule-specific and has substantial background;
  separate LC-MS results support homocysteine formation.
- Growth rescue depends on medium, density, temperature and gas exchange; no universal
  MET17 auxotrophy or direct H2S regulatory receptor mechanism is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full
  suite. Eight Rhea identities were added from independently inspected pinned ontology
  and matched to the balanced current Rhea source; the new Hsu1 identity was extracted
  from original reviewed UniProt JSON. All previous authority terms and sources were
  preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
