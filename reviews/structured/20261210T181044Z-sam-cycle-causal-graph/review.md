# E. coli SAM cycle: exact material continuity and preparation-specific Pfs, LuxS and MetE catalysis

- Review: 20261210T181044Z-sam-cycle-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T17:39:29Z
- Finished UTC: 2026-12-10T18:10:44Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The six chemical reactions, generic methyl-acceptor classes and explicit SAM child pathway are traced through64 edges. Five equations and 26 material roles are verified; seven handoffs express shared intermediates. Native complex/cofactor annotations and five source cytosol locations are separated from retained GST-Pfs/LuxS and direct MetE methyl-transfer experiments, with spectroscopic and sequence limitations preserved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7ea460ce5c7f5d275b32bf26bc5fd6e2b096f03b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6151 | data/pathways/s-adenosyl-l-methionine-cycle-i.yaml | maintained | S-adenosyl-L-methionine cycle I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6151 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6151 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6151 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6151 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6151 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6151 | ========== 8252 passed, 3 skipped, 12 warnings in 2330.71s (0:38:50) =========== |
| just lint | passed | True | MetaCyc:PWY-6151 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6151 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6151 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch11/kgx | passed | True | MetaCyc:PWY-6151 | All 64 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6151 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6151.

Five exact protein links and five cytosol annotations are supported. MetK/Pfs composition is source-defined, not fixed cellular occupancy; LuxS generic iron and assembly claims remain by similarity. The LuxS catalytic comment has no evidence code. MetE also has an extracellular location annotation, without inferred extracellular pathway function.

### Complete material chemistry

graph: supported. Targets: MetaCyc:PWY-6151.

Five specified equations balance; the generic methyl-acceptor equation is not universally balanceable. Source child membership and seven shared-material connections are explicit. MetH monoglutamate chemistry is a documented branch of the broader native folate class; cobalamin reactivation is not a second net cycle transfer.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:PWY-6151.

Purified retained GST-Pfs generates SRH and adenine; GST-LuxS yields detected homocysteine, with proteins filtered between steps. Direct radiolabeled MetE methyl transfer and complementary trapping support either substrate-binding order. Stopped-flow spectra support N5 protonation before methyl transfer; this remains spectroscopic interpretation.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY-6151.

All six source chemical reactions, 26 material roles, seven shared-intermediate connections, source-defined MetK4/Pfs2 complexes, MetE/MetH alternatives, cofactors and five exact protein mappings are covered. SAM-PWY is explicit with two memberships. The generic methyl-transfer step has no unique acceptor or catalyst; AI2 product chemistry, transcriptional regulation and MetH reductive reactivation are not silently added as cycle steps.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:PWY-6151.

GST-fusion assays do not establish native Pfs dimer stoichiometry or Pfs-LuxS association. The 2001 study did not resolve DPD or AI2 structure; LuxS metal identity was not measured there. Complete MetK/MetH methods and historical assay sequences remain unavailable. MetE proton source and atomic transitions are unresolved; simulated intracellular occupancy and unobserved homocysteine inhibition are not imported as facts.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6151.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6151; SAM-PWY; 23 exact native frames; Rhea 142; ChEBI 255; Original pathway, reactions, monomers, complexes and enzyme-reaction XML scientific fields; five complete reaction-family closures and exact chemical formulas/charges. | supports | Five specified equations balance; the generic methyl-acceptor equation is not universally balanceable. Source child membership and seven shared-material connections are explicit. MetH monoglutamate chemistry is a documented branch of the broader native folate class; cobalamin reactivation is not a second net cycle transfer. |
| identity | UniProtKB:P0A817; P0AF12; P45578; P13009; P25665; MetaCyc:EG12712-MONOMER and SAM-PWY; Complete reviewed JSON relevant comments/features/references, exact BioCyc mappings, native monomer identity/location lists and independent common-name authority facts. | supports | Five exact protein links and five cytosol annotations are supported. MetK/Pfs composition is source-defined, not fixed cellular occupancy; LuxS generic iron and assembly claims remain by similarity. The LuxS catalytic comment has no evidence code. MetE also has an extracellular location annotation, without inferred extracellular pathway function. |
| primary | PMID:11489131; PMID:16618097; PMID:16618098; Schauder 2001 complete 14-page original and metabolic figures/Table1; two complete 2006 MetE author-manuscript originals, all 15 figures, four schemes and Table1. | supports | Purified retained GST-Pfs generates SRH and adenine; GST-LuxS yields detected homocysteine, with proteins filtered between steps. Direct radiolabeled MetE methyl transfer and complementary trapping support either substrate-binding order. Stopped-flow spectra support N5 protonation before methyl transfer; this remains spectroscopic interpretation. |
| boundaries | Schauder 2001; Taurog 2006 companion papers; primary MetK/Pfs/MetH metadata and abstracts; Purification, host/vector/tag and assay methods; mass/DTNB versus reporter readouts; original figure captions, simulations, and explicitly unavailable full methods. | supports | GST-fusion assays do not establish native Pfs dimer stoichiometry or Pfs-LuxS association. The 2001 study did not resolve DPD or AI2 structure; LuxS metal identity was not measured there. Complete MetK/MetH methods and historical assay sequences remain unavailable. MetE proton source and atomic transitions are unresolved; simulated intracellular occupancy and unobserved homocysteine inhibition are not imported as facts. |
| projection | data/pathways/s-adenosyl-l-methionine-cycle-i.yaml; pages/records/MetaCyc_PWY-6151.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 64 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sam-cycle-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- MetK complete primary methods and MetH forward-turnover methods remain unavailable; exact database annotations support their retained assignments.
- MetK/Pfs complex coefficients are source composition, not invariant cellular stoichiometry. LuxS homodimer and generic iron-cation annotations remain by similarity.
- DPD is not equated with downstream AI-2 structures; Schauder2001 did not directly resolve DPD/AI-2 structure. No universal signaling phenotype is asserted.
- Generic RXN7605 does not specify a unique acceptor or catalyst and cannot receive a universal atom-balance assertion.
- MetH monoglutamate branch does not exhaust the native polyglutamyl-folate class.
- MetE binding and protonation evidence is condition-specific; microscopic proton source, exact structural transitions and invariant intracellular complexes are not established.
- Complete historical recombinant sequences and referenced older purification details remain unresolved; no mutant or cross-species structural result is silently transferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite. Two MetaCyc identities were added from their independently inspected native frames; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T181044Z-sam-cycle-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli SAM cycle: exact material continuity and preparation-specific Pfs,
  LuxS and MetE catalysis'
started_at: '2026-12-10T17:39:29Z'
finished_at: '2026-12-10T18:10:44Z'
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
summary: The six chemical reactions, generic methyl-acceptor classes and explicit
  SAM child pathway are traced through64 edges. Five equations and 26 material roles
  are verified; seven handoffs express shared intermediates. Native complex/cofactor
  annotations and five source cytosol locations are separated from retained GST-Pfs/LuxS
  and direct MetE methyl-transfer experiments, with spectroscopic and sequence limitations
  preserved.
source:
  git_revision: 7ea460ce5c7f5d275b32bf26bc5fd6e2b096f03b
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 69e2b15ae9c85cf09c33d840dd7006de9167e5b4286d0ea1c8781d5a16af2beb
    role: context
  - path: data/pathways/s-adenosyl-l-methionine-cycle-i.yaml
    sha256: 42d98fd36283468131a2231aa5dc1fd598ac069c5fb0fda2654a6b294c70aa86
    role: target
  - path: research/causal_graphs/2026-12-10/eleventh-batch-authority-additions.json
    sha256: 8605f29d9643af6e29e36064343c1334123048f993578872bc1d18e56a2c65ec
    role: context
  - path: research/causal_graphs/2026-12-10/sam-cycle-sources.json
    sha256: a49dc87bb571151b26f905db8b27d08a426eac7ba7d0ccfcd5aad2b962006c24
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6151
  path: data/pathways/s-adenosyl-l-methionine-cycle-i.yaml
  label: S-adenosyl-L-methionine cycle I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/s-adenosyl-l-methionine-cycle-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6151
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6151
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6151
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6151
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6151
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6151
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2330.71s (0:38:50) ===========
  target_ids:
  - MetaCyc:PWY-6151
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6151
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6151
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PWY-6151
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch11/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch11/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 64 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6151
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6151
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6151; SAM-PWY; 23 exact native frames; Rhea 142; ChEBI 255
  locator: Original pathway, reactions, monomers, complexes and enzyme-reaction XML
    scientific fields; five complete reaction-family closures and exact chemical formulas/charges.
  summary: Five specified equations balance; the generic methyl-acceptor equation
    is not universally balanceable. Source child membership and seven shared-material
    connections are explicit. MetH monoglutamate chemistry is a documented branch
    of the broader native folate class; cobalamin reactivation is not a second net
    cycle transfer.
  accessed_at: '2026-12-10T18:10:44Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0A817; P0AF12; P45578; P13009; P25665; MetaCyc:EG12712-MONOMER
    and SAM-PWY
  locator: Complete reviewed JSON relevant comments/features/references, exact BioCyc
    mappings, native monomer identity/location lists and independent common-name authority
    facts.
  summary: Five exact protein links and five cytosol annotations are supported. MetK/Pfs
    composition is source-defined, not fixed cellular occupancy; LuxS generic iron
    and assembly claims remain by similarity. The LuxS catalytic comment has no evidence
    code. MetE also has an extracellular location annotation, without inferred extracellular
    pathway function.
  accessed_at: '2026-12-10T18:10:44Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:11489131; PMID:16618097; PMID:16618098
  locator: Schauder 2001 complete 14-page original and metabolic figures/Table1; two
    complete 2006 MetE author-manuscript originals, all 15 figures, four schemes and
    Table1.
  summary: Purified retained GST-Pfs generates SRH and adenine; GST-LuxS yields detected
    homocysteine, with proteins filtered between steps. Direct radiolabeled MetE methyl
    transfer and complementary trapping support either substrate-binding order. Stopped-flow
    spectra support N5 protonation before methyl transfer; this remains spectroscopic
    interpretation.
  accessed_at: '2026-12-10T18:10:44Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Schauder 2001; Taurog 2006 companion papers; primary MetK/Pfs/MetH metadata
    and abstracts
  locator: Purification, host/vector/tag and assay methods; mass/DTNB versus reporter
    readouts; original figure captions, simulations, and explicitly unavailable full
    methods.
  summary: GST-fusion assays do not establish native Pfs dimer stoichiometry or Pfs-LuxS
    association. The 2001 study did not resolve DPD or AI2 structure; LuxS metal identity
    was not measured there. Complete MetK/MetH methods and historical assay sequences
    remain unavailable. MetE proton source and atomic transitions are unresolved;
    simulated intracellular occupancy and unobserved homocysteine inhibition are not
    imported as facts.
  accessed_at: '2026-12-10T18:10:44Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/s-adenosyl-l-methionine-cycle-i.yaml; pages/records/MetaCyc_PWY-6151.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T18:10:44Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 64 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sam-cycle-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T18:10:44Z'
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
  summary: Five exact protein links and five cytosol annotations are supported. MetK/Pfs
    composition is source-defined, not fixed cellular occupancy; LuxS generic iron
    and assembly claims remain by similarity. The LuxS catalytic comment has no evidence
    code. MetE also has an extracellular location annotation, without inferred extracellular
    pathway function.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli K12 reference entries remain distinct from MG1655 pfs/luxS GST
      fusions expressed in BL21 and MetE expressed in GW2531/pJG816. Salmonella/O157:H7
      extracts and the Vibrio reporter belong to separate experimental roles. No universal
      K12-derivative activity or bacterial signaling phenotype is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five specified equations balance; the generic methyl-acceptor equation
      is not universally balanceable. Source child membership and seven shared-material
      connections are explicit. MetH monoglutamate chemistry is a documented branch
      of the broader native folate class; cobalamin reactivation is not a second net
      cycle transfer.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six source chemical reactions, 26 material roles, seven shared-intermediate
      connections, source-defined MetK4/Pfs2 complexes, MetE/MetH alternatives, cofactors
      and five exact protein mappings are covered. SAM-PWY is explicit with two memberships.
      The generic methyl-transfer step has no unique acceptor or catalyst; AI2 product
      chemistry, transcriptional regulation and MetH reductive reactivation are not
      silently added as cycle steps.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Exact native assertions, reference annotations, preparation-specific primary
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6151
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: Five specified equations balance; the generic methyl-acceptor equation
    is not universally balanceable. Source child membership and seven shared-material
    connections are explicit. MetH monoglutamate chemistry is a documented branch
    of the broader native folate class; cobalamin reactivation is not a second net
    cycle transfer.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: E. coli K12 reference entries remain distinct from MG1655 pfs/luxS GST
      fusions expressed in BL21 and MetE expressed in GW2531/pJG816. Salmonella/O157:H7
      extracts and the Vibrio reporter belong to separate experimental roles. No universal
      K12-derivative activity or bacterial signaling phenotype is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five specified equations balance; the generic methyl-acceptor equation
      is not universally balanceable. Source child membership and seven shared-material
      connections are explicit. MetH monoglutamate chemistry is a documented branch
      of the broader native folate class; cobalamin reactivation is not a second net
      cycle transfer.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six source chemical reactions, 26 material roles, seven shared-intermediate
      connections, source-defined MetK4/Pfs2 complexes, MetE/MetH alternatives, cofactors
      and five exact protein mappings are covered. SAM-PWY is explicit with two memberships.
      The generic methyl-transfer step has no unique acceptor or catalyst; AI2 product
      chemistry, transcriptional regulation and MetH reductive reactivation are not
      silently added as cycle steps.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Exact native assertions, reference annotations, preparation-specific primary
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6151
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Purified retained GST-Pfs generates SRH and adenine; GST-LuxS yields detected
    homocysteine, with proteins filtered between steps. Direct radiolabeled MetE methyl
    transfer and complementary trapping support either substrate-binding order. Stopped-flow
    spectra support N5 protonation before methyl transfer; this remains spectroscopic
    interpretation.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: E. coli K12 reference entries remain distinct from MG1655 pfs/luxS GST
      fusions expressed in BL21 and MetE expressed in GW2531/pJG816. Salmonella/O157:H7
      extracts and the Vibrio reporter belong to separate experimental roles. No universal
      K12-derivative activity or bacterial signaling phenotype is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five specified equations balance; the generic methyl-acceptor equation
      is not universally balanceable. Source child membership and seven shared-material
      connections are explicit. MetH monoglutamate chemistry is a documented branch
      of the broader native folate class; cobalamin reactivation is not a second net
      cycle transfer.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six source chemical reactions, 26 material roles, seven shared-intermediate
      connections, source-defined MetK4/Pfs2 complexes, MetE/MetH alternatives, cofactors
      and five exact protein mappings are covered. SAM-PWY is explicit with two memberships.
      The generic methyl-transfer step has no unique acceptor or catalyst; AI2 product
      chemistry, transcriptional regulation and MetH reductive reactivation are not
      silently added as cycle steps.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Exact native assertions, reference annotations, preparation-specific primary
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6151
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All six source chemical reactions, 26 material roles, seven shared-intermediate
    connections, source-defined MetK4/Pfs2 complexes, MetE/MetH alternatives, cofactors
    and five exact protein mappings are covered. SAM-PWY is explicit with two memberships.
    The generic methyl-transfer step has no unique acceptor or catalyst; AI2 product
    chemistry, transcriptional regulation and MetH reductive reactivation are not
    silently added as cycle steps.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: E. coli K12 reference entries remain distinct from MG1655 pfs/luxS GST
      fusions expressed in BL21 and MetE expressed in GW2531/pJG816. Salmonella/O157:H7
      extracts and the Vibrio reporter belong to separate experimental roles. No universal
      K12-derivative activity or bacterial signaling phenotype is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five specified equations balance; the generic methyl-acceptor equation
      is not universally balanceable. Source child membership and seven shared-material
      connections are explicit. MetH monoglutamate chemistry is a documented branch
      of the broader native folate class; cobalamin reactivation is not a second net
      cycle transfer.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six source chemical reactions, 26 material roles, seven shared-intermediate
      connections, source-defined MetK4/Pfs2 complexes, MetE/MetH alternatives, cofactors
      and five exact protein mappings are covered. SAM-PWY is explicit with two memberships.
      The generic methyl-transfer step has no unique acceptor or catalyst; AI2 product
      chemistry, transcriptional regulation and MetH reductive reactivation are not
      silently added as cycle steps.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Exact native assertions, reference annotations, preparation-specific primary
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6151
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: GST-fusion assays do not establish native Pfs dimer stoichiometry or Pfs-LuxS
    association. The 2001 study did not resolve DPD or AI2 structure; LuxS metal identity
    was not measured there. Complete MetK/MetH methods and historical assay sequences
    remain unavailable. MetE proton source and atomic transitions are unresolved;
    simulated intracellular occupancy and unobserved homocysteine inhibition are not
    imported as facts.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli K12 reference entries remain distinct from MG1655 pfs/luxS GST
      fusions expressed in BL21 and MetE expressed in GW2531/pJG816. Salmonella/O157:H7
      extracts and the Vibrio reporter belong to separate experimental roles. No universal
      K12-derivative activity or bacterial signaling phenotype is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five specified equations balance; the generic methyl-acceptor equation
      is not universally balanceable. Source child membership and seven shared-material
      connections are explicit. MetH monoglutamate chemistry is a documented branch
      of the broader native folate class; cobalamin reactivation is not a second net
      cycle transfer.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six source chemical reactions, 26 material roles, seven shared-intermediate
      connections, source-defined MetK4/Pfs2 complexes, MetE/MetH alternatives, cofactors
      and five exact protein mappings are covered. SAM-PWY is explicit with two memberships.
      The generic methyl-transfer step has no unique acceptor or catalyst; AI2 product
      chemistry, transcriptional regulation and MetH reductive reactivation are not
      silently added as cycle steps.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Exact native assertions, reference annotations, preparation-specific primary
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6151
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6151
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- MetK complete primary methods and MetH forward-turnover methods remain unavailable;
  exact database annotations support their retained assignments.
- MetK/Pfs complex coefficients are source composition, not invariant cellular stoichiometry.
  LuxS homodimer and generic iron-cation annotations remain by similarity.
- DPD is not equated with downstream AI-2 structures; Schauder2001 did not directly
  resolve DPD/AI-2 structure. No universal signaling phenotype is asserted.
- Generic RXN7605 does not specify a unique acceptor or catalyst and cannot receive
  a universal atom-balance assertion.
- MetH monoglutamate branch does not exhaust the native polyglutamyl-folate class.
- MetE binding and protonation evidence is condition-specific; microscopic proton
  source, exact structural transitions and invariant intracellular complexes are not
  established.
- Complete historical recombinant sequences and referenced older purification details
  remain unresolved; no mutant or cross-species structural result is silently transferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite.
  Two MetaCyc identities were added from their independently inspected native frames;
  all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
