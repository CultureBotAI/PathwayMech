# Halomonas ectoine synthesis: exclude catabolic DoeD and preserve primary strain context

- Review: 20261210T145336Z-ectoine-halomonas-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T14:24:36Z
- Finished UTC: 2026-12-10T14:53:36Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The five-reaction source pathway now has 22 balanced material coefficients, four explicit intermediate handoffs and complete membership. DoeD is removed according to the native source exclusion. Direct OUT30018 biochemical activities are distinguished from DSM2581 reference proteins; uncertain assemblies and reversibility are bounded.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f9fdaae61b307bbf5c8a2a4a055674a8d38a3d31.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:P101-PWY | data/pathways/ectoine-biosynthesis.yaml | maintained | ectoine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:P101-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:P101-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:P101-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:P101-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:P101-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:P101-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2503.95s (0:41:43) =========== |
| just lint | passed | True | MetaCyc:P101-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:P101-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:P101-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch7/kgx | passed | True | MetaCyc:P101-PWY | All 40 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:P101-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Strain and exact reference identity

identity: supported. Targets: MetaCyc:P101-PWY.

DSM2581 reference identities are verified and not conflated with the OUT30018 enzyme preparations.

### Complete five-reaction chemistry

graph: supported. Targets: MetaCyc:P101-PWY.

All five source reactions balance atoms and charge with 22 unit coefficients and four intermediate handoffs.

### Primary catalysis and DoeD exclusion

evidence: supported. Targets: MetaCyc:P101-PWY.

EC-level preparations support three terminal activities. Native exclusion and catabolic physiology justify removing DoeD; remaining protein annotations retain their limits.

### Bidirectional source assessment

completeness: supported. Targets: MetaCyc:P101-PWY.

All native route reactions remain. Excluded DoeD, conditional assembly annotations, other-taxon generic catalysts and downstream branches have explicit reasons.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:P101-PWY.

Exact OUT30018 sequences, physiological assemblies, upstream biochemistry and full Witt 2011 conditions remain unknown.

### Native and generated agreement

representation: supported. Targets: MetaCyc:P101-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:P101-PWY; RHEA:23777,24286,11162,16902,17282; ChEBI release 255; Complete native pathway and five reaction XML; Rhea release 142 full family/side/compound closure; independent chemical terms and balance checks. | supports | All five internal reactions and 22 unit material coefficients are retained. Four shared intermediates support handoff. P101-PWY explicitly lists MONOMER-20120 under enzymes-not-used. |
| identity | UniProtKB:O52249,O52250,O52251,E1V7V7; GenBank:AF031489.1; Full reviewed entry comments/references/features; exact protein source XML; original GenBank source/CDS annotations and translations. | supports | Original DSM2581 EctA/B translations match current reference sequences; EctC submission is only 66 residues and matches the reference prefix. UniProt separately labels PMID:9864317 preparation OUT30018. No cross-strain full identity is established. DoeD physiological direction is degradative RHEA:11161. |
| enzymes | PMID:9864317; DOI:10.1128/jb.181.1.91-99.1999; Original primary HTML; complete Methods, Results, Discussion and Tables 1–5; all six original figures viewed. | supports | OUT30018 native biochemical preparations support the three EC activities and ADABA-to-ectoine radiotracer handoff. PLP reactivation is 10 micromolar with 10 mM KCl. EctA is not homogeneous; EctB hexamer is size-based inference; EctC dimer versus aggregation remains unresolved. No exact DSM2581 sequence or atomic binding assay is claimed. |
| genome | PMID:20849449; DOI:10.1111/j.1462-2920.2010.02336.x; Original JATS; complete main Methods, Results and Discussion, including precursor annotation and DoeD/ectB in-frame deletion findings. | supports | The genome reconstruction supports precursor-route context; DoeD deletion impairs ectoine catabolic growth. The ectB deletion and double ectB/doeD deletion strains still synthesize ectoine, showing redundancy. Genomic allostery prediction is not treated as a purified-enzyme result. |
| boundaries | PMID:21468713; PMID:10759521; Witt 2011 indexed abstract; Nakayama 2000 introduction and bacterial cloning Methods as derived primary text. | supports | The later synthase abstract reports reversible activity on alternative cyclic substrates without resolving the full experimental construct. OUT30018 and DSM2581 gene sources are distinguishable. Plant phenotypes and engineered alternative-products are outside this microbial pathway record. |
| projection | data/pathways/ectoine-biosynthesis.yaml; pages/records/MetaCyc_P101-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 40 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ectoine-halomonas-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Full OUT30018 protein sequences and final purified termini were not verified against DSM2581 reference entries.
- Physiological assembly, PLP occupancy and atomic potassium binding remain unresolved; source complex comments are bounded rather than converted to fixed assembly edges.
- The upstream precursor enzymes remain source-defined without new direct biochemical assays; allostery is not inferred from genomics.
- Witt 2011 is abstract-only; no alternative-product branch or absolute irreversibility is asserted.
- No inspected exact Halomonas atomic structure or metal experiment supports transferring EctC structural claims from other species.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All three trehalose and Halomonas ectoine records were held unchanged during the required full suite. No authority additions were required; existing authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T145336Z-ectoine-halomonas-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Halomonas ectoine synthesis: exclude catabolic DoeD and preserve primary strain
  context'
started_at: '2026-12-10T14:24:36Z'
finished_at: '2026-12-10T14:53:36Z'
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
summary: The five-reaction source pathway now has 22 balanced material coefficients,
  four explicit intermediate handoffs and complete membership. DoeD is removed according
  to the native source exclusion. Direct OUT30018 biochemical activities are distinguished
  from DSM2581 reference proteins; uncertain assemblies and reversibility are bounded.
source:
  git_revision: f9fdaae61b307bbf5c8a2a4a055674a8d38a3d31
  state: working_tree
  inputs:
  - path: data/pathways/ectoine-biosynthesis.yaml
    sha256: 1b59ed50421ecb8d25f20155f55416e6305ef6b2acd612864175d2e05c90cfde
    role: target
targets:
- target_id: MetaCyc:P101-PWY
  path: data/pathways/ectoine-biosynthesis.yaml
  kind: maintained
  label: ectoine biosynthesis
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ectoine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:P101-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P101-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P101-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P101-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P101-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P101-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2503.95s (0:41:43) ===========
  target_ids:
  - MetaCyc:P101-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:P101-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:P101-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:P101-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch7/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch7/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 40 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:P101-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:P101-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:P101-PWY; RHEA:23777,24286,11162,16902,17282; ChEBI release 255
  locator: Complete native pathway and five reaction XML; Rhea release 142 full family/side/compound
    closure; independent chemical terms and balance checks.
  summary: All five internal reactions and 22 unit material coefficients are retained.
    Four shared intermediates support handoff. P101-PWY explicitly lists MONOMER-20120
    under enzymes-not-used.
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:O52249,O52250,O52251,E1V7V7; GenBank:AF031489.1
  locator: Full reviewed entry comments/references/features; exact protein source
    XML; original GenBank source/CDS annotations and translations.
  summary: Original DSM2581 EctA/B translations match current reference sequences;
    EctC submission is only 66 residues and matches the reference prefix. UniProt
    separately labels PMID:9864317 preparation OUT30018. No cross-strain full identity
    is established. DoeD physiological direction is degradative RHEA:11161.
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
- evidence_id: enzymes
  kind: primary_source
  reference: PMID:9864317; DOI:10.1128/jb.181.1.91-99.1999
  locator: Original primary HTML; complete Methods, Results, Discussion and Tables
    1–5; all six original figures viewed.
  summary: OUT30018 native biochemical preparations support the three EC activities
    and ADABA-to-ectoine radiotracer handoff. PLP reactivation is 10 micromolar with
    10 mM KCl. EctA is not homogeneous; EctB hexamer is size-based inference; EctC
    dimer versus aggregation remains unresolved. No exact DSM2581 sequence or atomic
    binding assay is claimed.
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
- evidence_id: genome
  kind: primary_source
  reference: PMID:20849449; DOI:10.1111/j.1462-2920.2010.02336.x
  locator: Original JATS; complete main Methods, Results and Discussion, including
    precursor annotation and DoeD/ectB in-frame deletion findings.
  summary: The genome reconstruction supports precursor-route context; DoeD deletion
    impairs ectoine catabolic growth. The ectB deletion and double ectB/doeD deletion
    strains still synthesize ectoine, showing redundancy. Genomic allostery prediction
    is not treated as a purified-enzyme result.
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:21468713; PMID:10759521
  locator: Witt 2011 indexed abstract; Nakayama 2000 introduction and bacterial cloning
    Methods as derived primary text.
  summary: The later synthase abstract reports reversible activity on alternative
    cyclic substrates without resolving the full experimental construct. OUT30018
    and DSM2581 gene sources are distinguishable. Plant phenotypes and engineered
    alternative-products are outside this microbial pathway record.
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ectoine-biosynthesis.yaml; pages/records/MetaCyc_P101-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 40 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ectoine-halomonas-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Strain and exact reference identity
  outcome: supported
  summary: DSM2581 reference identities are verified and not conflated with the OUT30018
    enzyme preparations.
  evidence_ids:
  - identity
  - enzymes
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Direct 1999 enzyme preparations are native OUT30018/KS3; reference protein
      sequences and 2011 genetic experiments are DSM2581.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: source_object
    value: Exact MetaCyc P101-PWY five-reaction route, explicit DoeD exclusion, linked
      reaction/protein objects and Rhea 142 equations.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: component_role
    value: EC-level biochemical activities; source annotations for exact proteins
      and PLP; complete chemical flow and membership. Uncertain assembly nodes and
      catabolic DoeD are excluded with reasons.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: evidence_tier
    value: Original primary Methods/Results support preparation-specific activity;
      database annotations retain cross-strain limits; genome and abstract evidence
      remain bounded.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  target_ids:
  - MetaCyc:P101-PWY
- assessment_id: material
  area: graph
  topic: Complete five-reaction chemistry
  outcome: supported
  summary: All five source reactions balance atoms and charge with 22 unit coefficients
    and four intermediate handoffs.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: Direct 1999 enzyme preparations are native OUT30018/KS3; reference protein
      sequences and 2011 genetic experiments are DSM2581.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: source_object
    value: Exact MetaCyc P101-PWY five-reaction route, explicit DoeD exclusion, linked
      reaction/protein objects and Rhea 142 equations.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: component_role
    value: EC-level biochemical activities; source annotations for exact proteins
      and PLP; complete chemical flow and membership. Uncertain assembly nodes and
      catabolic DoeD are excluded with reasons.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: evidence_tier
    value: Original primary Methods/Results support preparation-specific activity;
      database annotations retain cross-strain limits; genome and abstract evidence
      remain bounded.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  target_ids:
  - MetaCyc:P101-PWY
- assessment_id: causality
  area: evidence
  topic: Primary catalysis and DoeD exclusion
  outcome: supported
  summary: EC-level preparations support three terminal activities. Native exclusion
    and catabolic physiology justify removing DoeD; remaining protein annotations
    retain their limits.
  evidence_ids:
  - enzymes
  - genome
  - identity
  - native
  dimensions:
  - name: taxon_condition
    value: Direct 1999 enzyme preparations are native OUT30018/KS3; reference protein
      sequences and 2011 genetic experiments are DSM2581.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: source_object
    value: Exact MetaCyc P101-PWY five-reaction route, explicit DoeD exclusion, linked
      reaction/protein objects and Rhea 142 equations.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: component_role
    value: EC-level biochemical activities; source annotations for exact proteins
      and PLP; complete chemical flow and membership. Uncertain assembly nodes and
      catabolic DoeD are excluded with reasons.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: evidence_tier
    value: Original primary Methods/Results support preparation-specific activity;
      database annotations retain cross-strain limits; genome and abstract evidence
      remain bounded.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  target_ids:
  - MetaCyc:P101-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source assessment
  outcome: supported
  summary: All native route reactions remain. Excluded DoeD, conditional assembly
    annotations, other-taxon generic catalysts and downstream branches have explicit
    reasons.
  evidence_ids:
  - native
  - enzymes
  - identity
  - genome
  dimensions:
  - name: taxon_condition
    value: Direct 1999 enzyme preparations are native OUT30018/KS3; reference protein
      sequences and 2011 genetic experiments are DSM2581.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: source_object
    value: Exact MetaCyc P101-PWY five-reaction route, explicit DoeD exclusion, linked
      reaction/protein objects and Rhea 142 equations.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: component_role
    value: EC-level biochemical activities; source annotations for exact proteins
      and PLP; complete chemical flow and membership. Uncertain assembly nodes and
      catabolic DoeD are excluded with reasons.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: evidence_tier
    value: Original primary Methods/Results support preparation-specific activity;
      database annotations retain cross-strain limits; genome and abstract evidence
      remain bounded.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  target_ids:
  - MetaCyc:P101-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Exact OUT30018 sequences, physiological assemblies, upstream biochemistry
    and full Witt 2011 conditions remain unknown.
  evidence_ids:
  - enzymes
  - identity
  - genome
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Direct 1999 enzyme preparations are native OUT30018/KS3; reference protein
      sequences and 2011 genetic experiments are DSM2581.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: source_object
    value: Exact MetaCyc P101-PWY five-reaction route, explicit DoeD exclusion, linked
      reaction/protein objects and Rhea 142 equations.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: component_role
    value: EC-level biochemical activities; source annotations for exact proteins
      and PLP; complete chemical flow and membership. Uncertain assembly nodes and
      catabolic DoeD are excluded with reasons.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  - name: evidence_tier
    value: Original primary Methods/Results support preparation-specific activity;
      database annotations retain cross-strain limits; genome and abstract evidence
      remain bounded.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - enzymes
    - genome
    - boundaries
  target_ids:
  - MetaCyc:P101-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:P101-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Full OUT30018 protein sequences and final purified termini were not verified against
  DSM2581 reference entries.
- Physiological assembly, PLP occupancy and atomic potassium binding remain unresolved;
  source complex comments are bounded rather than converted to fixed assembly edges.
- The upstream precursor enzymes remain source-defined without new direct biochemical
  assays; allostery is not inferred from genomics.
- Witt 2011 is abstract-only; no alternative-product branch or absolute irreversibility
  is asserted.
- No inspected exact Halomonas atomic structure or metal experiment supports transferring
  EctC structural claims from other species.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All three trehalose and Halomonas ectoine records were held unchanged during the
  required full suite. No authority additions were required; existing authority terms
  and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
