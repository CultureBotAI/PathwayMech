# Scientific self-review of yeast homocysteine-to-cysteine causal graph

- Review: 20261211T010645Z-cysteine-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T00:23:51Z
- Finished UTC: 2026-12-11T01:06:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two issued activities have 23 evidence-bearing edges and nine balanced material roles. Native Cys4/Cys3 and recombinant Cys4 experiments support catalysis and PLP dependence, with historical preparation and SAM-conflict limits.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a376a8a74a97a5becc35fa3fd33c200cc5f0f573.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | data/pathways/l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml | maintained | L-cysteine biosynthesis III (from L-homocysteine) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | ========== 8252 passed, 3 skipped, 12 warnings in 2535.54s (0:42:15) =========== |
| just lint | passed | True | gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch18/kgx | passed | True | gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | All 23 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_HOMOCYSDEGR-PWY-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_HOMOCYSDEGR-PWY-1.

Reviewed Cys4 entry 218/sequence 1 and Cys3 entry 213/sequence 2 map exactly to the source SGD participants. Historical N-terminal matches support protein identity without proving full equivalence to modern S288c references. The native IS66-4C Cys4, recombinant PSTR4-2 Cys4 and final DARK1 Cys3 preparations retain distinct qualifiers.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_HOMOCYSDEGR-PWY-1.

All 16 original integrated facts are retained with explicit normalization of ammonia to ammonium. The original source assertion is preserved verbatim. Both forward equations balance nine material roles. Two exact memberships supplement native biological-process membership; cystathionine-mediated order remains a source assertion, not physical channeling.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_HOMOCYSDEGR-PWY-1.

Purified native Cys4 catalyzed cystathionine synthesis and recovered activity after PLP dialysis. Recombinant untagged pSEC/XL1-blue Cys4 produced radiolabeled cystathionine in a TLC assay; absorption/CD supported PLP and an aminoacrylate intermediate without detectable heme. Final DARK1 Cys3 preparations support cystathionine cleavage and PLP-dependent activity/stability, distinct from earlier mixed Met17/Cys3 fractions.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_HOMOCYSDEGR-PWY-1.

All 16 native facts, both source reactions, nine material roles and every reviewed cofactor/location field were checked bidirectionally. Two memberships and two primary catalysis edges were added. PLP support is preparation-specific; source reaction locations and ordering remain database assertions.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_HOMOCYSDEGR-PWY-1.

The 1994 modest SAM effect conflicts with the later 2000 abstract; no universal activation edge is added. Cys4 spectroscopic partial reversal does not establish net reverse pathway flux or a resolved residue mechanism. Cys3 Lys204 cofactor-adduct annotation remains homology-based. Current sequence-specific kinetics, physiological assembly occupancy and exclusive compartmentation remain unestablished.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_HOMOCYSDEGR-PWY-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original gomodel:YeastPathways_HOMOCYSDEGR-PWY-1; five exact YeastCyc22.5 frames; Rhea142 families10112/14005; ChEBI255; Complete native facts and frame fields; all material roles and independent chemical balance. | supports | All 16 original integrated facts are retained with explicit normalization of ammonia to ammonium. The original source assertion is preserved verbatim. Both forward equations balance nine material roles. Two exact memberships supplement native biological-process membership; cystathionine-mediated order remains a source assertion, not physical channeling. |
| identity | UniProtKB:P32582 and P31373; exact SGD:S000003387 and SGD:S000000010 mappings; Exact accession, SGD cross-reference, source versions and experimental constructs. | supports | Reviewed Cys4 entry 218/sequence 1 and Cys3 entry 213/sequence 2 map exactly to the source SGD participants. Historical N-terminal matches support protein identity without proving full equivalence to modern S288c references. The native IS66-4C Cys4, recombinant PSTR4-2 Cys4 and final DARK1 Cys3 preparations retain distinct qualifiers. |
| primary | PMID:8017103; PMID:10766767; PMID:8511969; PMID:11051561; Complete 1994 and 1993 Wiley TDM papers and 2000 archived JBC paper; original figures/tables at recorded scope; Maclean 2000 primary abstract only. | supports | Purified native Cys4 catalyzed cystathionine synthesis and recovered activity after PLP dialysis. Recombinant untagged pSEC/XL1-blue Cys4 produced radiolabeled cystathionine in a TLC assay; absorption/CD supported PLP and an aminoacrylate intermediate without detectable heme. Final DARK1 Cys3 preparations support cystathionine cleavage and PLP-dependent activity/stability, distinct from earlier mixed Met17/Cys3 fractions. |
| boundaries | PMID:8017103; PMID:10766767; PMID:8511969; PMID:11051561; original source annotations; Original assay methods, figure/table limitations, conflicting evidence and evidence access. | supports | The 1994 modest SAM effect conflicts with the later 2000 abstract; no universal activation edge is added. Cys4 spectroscopic partial reversal does not establish net reverse pathway flux or a resolved residue mechanism. Cys3 Lys204 cofactor-adduct annotation remains homology-based. Current sequence-specific kinetics, physiological assembly occupancy and exclusive compartmentation remain unestablished. |
| projection | data/pathways/l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml; pages/records/gomodel_YeastPathways_HOMOCYSDEGR-PWY-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 23 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cysteine-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native order and cytosolic reaction placements are integrated source assertions, not direct channeling or compartment experiments.
- Historical native strains and recombinant inserts are not assumed sequence-identical to current S288c proteins.
- The 1994 Cys4 modest SAM effect conflicts with the later PMID:11051561 abstract; no universal activation edge.
- Spectroscopy supports an aminoacrylate intermediate and partial reverse chemistry, not net reverse physiological flux or a yeast residue mechanism.
- Cys3 early fractions contained Met17 and a proteolytic Cys3 species; final DARK1 preparation and exact assay limits are retained.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full suite. Eight Rhea identities were added from independently inspected pinned ontology and matched to the balanced current Rhea source; the new Hsu1 identity was extracted from original reviewed UniProt JSON. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T010645Z-cysteine-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast homocysteine-to-cysteine causal graph
started_at: '2026-12-11T00:23:51Z'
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
summary: Two issued activities have 23 evidence-bearing edges and nine balanced material
  roles. Native Cys4/Cys3 and recombinant Cys4 experiments support catalysis and PLP
  dependence, with historical preparation and SAM-conflict limits.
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
  - path: data/pathways/l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml
    sha256: a8f4249fe6dc4f352effa5b4ff1c6b66efa2f178c2465f3c718b31f8b1c450d3
    role: target
  - path: research/causal_graphs/2026-12-10/cysteine-yeast-sources.json
    sha256: 3a4c74690daff49453fa2f9fe908c9c5eb5b3873d39b7b9214753a16ced377db
    role: context
  - path: research/causal_graphs/2026-12-10/eighteenth-batch-authority-additions.json
    sha256: 68f6a5229d7a1deaf7caeb6bbf5e23f281466eedb811d0818bb8e6287a35695d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
  path: data/pathways/l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml
  label: L-cysteine biosynthesis III (from L-homocysteine)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2535.54s (0:42:15) ===========
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch18/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch18/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 23 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
evidence:
- evidence_id: native
  kind: database
  reference: Original gomodel:YeastPathways_HOMOCYSDEGR-PWY-1; five exact YeastCyc22.5
    frames; Rhea142 families10112/14005; ChEBI255
  locator: Complete native facts and frame fields; all material roles and independent
    chemical balance.
  summary: All 16 original integrated facts are retained with explicit normalization
    of ammonia to ammonium. The original source assertion is preserved verbatim. Both
    forward equations balance nine material roles. Two exact memberships supplement
    native biological-process membership; cystathionine-mediated order remains a source
    assertion, not physical channeling.
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P32582 and P31373; exact SGD:S000003387 and SGD:S000000010
    mappings
  locator: Exact accession, SGD cross-reference, source versions and experimental
    constructs.
  summary: Reviewed Cys4 entry 218/sequence 1 and Cys3 entry 213/sequence 2 map exactly
    to the source SGD participants. Historical N-terminal matches support protein
    identity without proving full equivalence to modern S288c references. The native
    IS66-4C Cys4, recombinant PSTR4-2 Cys4 and final DARK1 Cys3 preparations retain
    distinct qualifiers.
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:8017103; PMID:10766767; PMID:8511969; PMID:11051561
  locator: Complete 1994 and 1993 Wiley TDM papers and 2000 archived JBC paper; original
    figures/tables at recorded scope; Maclean 2000 primary abstract only.
  summary: Purified native Cys4 catalyzed cystathionine synthesis and recovered activity
    after PLP dialysis. Recombinant untagged pSEC/XL1-blue Cys4 produced radiolabeled
    cystathionine in a TLC assay; absorption/CD supported PLP and an aminoacrylate
    intermediate without detectable heme. Final DARK1 Cys3 preparations support cystathionine
    cleavage and PLP-dependent activity/stability, distinct from earlier mixed Met17/Cys3
    fractions.
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:8017103; PMID:10766767; PMID:8511969; PMID:11051561; original source
    annotations
  locator: Original assay methods, figure/table limitations, conflicting evidence
    and evidence access.
  summary: The 1994 modest SAM effect conflicts with the later 2000 abstract; no universal
    activation edge is added. Cys4 spectroscopic partial reversal does not establish
    net reverse pathway flux or a resolved residue mechanism. Cys3 Lys204 cofactor-adduct
    annotation remains homology-based. Current sequence-specific kinetics, physiological
    assembly occupancy and exclusive compartmentation remain unestablished.
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml; pages/records/gomodel_YeastPathways_HOMOCYSDEGR-PWY-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 23 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cysteine-yeast-sources.json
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
  summary: Reviewed Cys4 entry 218/sequence 1 and Cys3 entry 213/sequence 2 map exactly
    to the source SGD participants. Historical N-terminal matches support protein
    identity without proving full equivalence to modern S288c references. The native
    IS66-4C Cys4, recombinant PSTR4-2 Cys4 and final DARK1 Cys3 preparations retain
    distinct qualifiers.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 16 original integrated facts are retained with explicit normalization
    of ammonia to ammonium. The original source assertion is preserved verbatim. Both
    forward equations balance nine material roles. Two exact memberships supplement
    native biological-process membership; cystathionine-mediated order remains a source
    assertion, not physical channeling.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Purified native Cys4 catalyzed cystathionine synthesis and recovered activity
    after PLP dialysis. Recombinant untagged pSEC/XL1-blue Cys4 produced radiolabeled
    cystathionine in a TLC assay; absorption/CD supported PLP and an aminoacrylate
    intermediate without detectable heme. Final DARK1 Cys3 preparations support cystathionine
    cleavage and PLP-dependent activity/stability, distinct from earlier mixed Met17/Cys3
    fractions.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 16 native facts, both source reactions, nine material roles and every
    reviewed cofactor/location field were checked bidirectionally. Two memberships
    and two primary catalysis edges were added. PLP support is preparation-specific;
    source reaction locations and ordering remain database assertions.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference identities are separate from IS66-4C native Cys4, PSTR4-2
      CYS4 in E. coli XL1-blue, early NA12-3C mixed fractions and final DARK1 Cys3
      purification. Native and recombinant assay conditions are recorded at the protein
      endpoint.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 16 original integrated facts are retained with explicit normalization
      of ammonia to ammonium. The original source assertion is preserved verbatim.
      Both forward equations balance nine material roles. Two exact memberships supplement
      native biological-process membership; cystathionine-mediated order remains a
      source assertion, not physical channeling.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 16 native facts, both source reactions, nine material roles and every
      reviewed cofactor/location field were checked bidirectionally. Two memberships
      and two primary catalysis edges were added. PLP support is preparation-specific;
      source reaction locations and ordering remain database assertions.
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
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: The 1994 modest SAM effect conflicts with the later 2000 abstract; no universal
    activation edge is added. Cys4 spectroscopic partial reversal does not establish
    net reverse pathway flux or a resolved residue mechanism. Cys3 Lys204 cofactor-adduct
    annotation remains homology-based. Current sequence-specific kinetics, physiological
    assembly occupancy and exclusive compartmentation remain unestablished.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_HOMOCYSDEGR-PWY-1
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Native order and cytosolic reaction placements are integrated source assertions,
  not direct channeling or compartment experiments.
- Historical native strains and recombinant inserts are not assumed sequence-identical
  to current S288c proteins.
- The 1994 Cys4 modest SAM effect conflicts with the later PMID:11051561 abstract;
  no universal activation edge.
- Spectroscopy supports an aminoacrylate intermediate and partial reverse chemistry,
  not net reverse physiological flux or a yeast residue mechanism.
- Cys3 early fractions contained Met17 and a proteolytic Cys3 species; final DARK1
  preparation and exact assay limits are retained.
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
