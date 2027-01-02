# Scientific self-review of bacterial vitamin B6 salvage causal graph

- Review: 20261210T231242Z-plp-salvage-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T22:03:42Z
- Finished UTC: 2026-12-10T23:12:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Six balanced reactions have 72 evidence-bearing edges. Five native reactions are distinguished from the literature-supported PdxI PL-to-PN extension. Thirty material roles, three homodimers, three handoffs, potassium activation and PLP inhibition retain exact chemical, protein and experimental scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 358e137ba8d8f1fbbbeb9c2a54de5cb2e3c171fd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PLPSAL-PWY | data/pathways/pyridoxal-5-phosphate-salvage-i.yaml | maintained | pyridoxal 5'-phosphate salvage I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PLPSAL-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PLPSAL-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PLPSAL-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PLPSAL-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PLPSAL-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PLPSAL-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 4163.06s (1:09:23) =========== |
| just lint | passed | True | MetaCyc:PLPSAL-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:PLPSAL-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PLPSAL-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch16/kgx | passed | True | MetaCyc:PLPSAL-PWY | All 72 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PLPSAL-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PLPSAL-PWY.

Reviewed K12 proteins and three exact source homodimers are distinguished from recombinant/tagged assays and genetic disruptions. PdxI has reciprocal native accession mapping. PdxH6YLZ/6YMH sequence differences are exactly K72I/Y129F/R133L/H199A, not wild type. The native PDXH complex name is recovered from its exact object HTML because the XML lacks a direct name.

### Complete material chemistry

graph: supported. Targets: MetaCyc:PLPSAL-PWY.

All five MetaCyc22.5 reactions and two ordered intermediate links are retained; PdxI RHEA16131 adds a separately attributed PL reduction and PN handoff. Six equations balance with thirty material roles. NADPH is consumed and NADP produced; neither is misrepresented as a permanently bound cofactor. Native homodimer membership coefficients and six assembly catalytic assignments are explicit.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:PLPSAL-PWY.

Purified PdxI assays and BW25113 deletion/metabolite comparisons support PL reduction feeding PN phosphorylation under tested conditions. PdxK PL kinase assays support potassium activation and slow PLP inhibition. PdxH PNP oxidation assays support allosteric PLP inhibition and mutant-dependent changes. PdxY physiological PL phosphorylation is supported primarily by genetics and extracts, while purified activity remains very low.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PLPSAL-PWY.

All five native source reactions, two native handoffs and five native memberships are represented, with the independently supported PdxI sixth reaction, third handoff and extension membership. Thirty material edges, three native homodimers and qualified activity/regulation are checked in both graph-to-source and source-to-graph directions. Three other primary papers remain abstract/metadata-only; their full Methods are not newly claimed as inspected.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:PLPSAL-PWY.

PdxI reduction preference is not absolute irreversibility; the 2023 reverse reaction and strain/media differences are preserved. Crystallization Mg does not establish a PdxI cofactor requirement. PdxY catalytic mechanism and native substrate kinetics remain unresolved. PdxH mutant crystal asymmetry is not generalized to wild-type solution behavior; PNP kinetics are not assigned to PMP. Tentative PdxK mechanisms, disputed 2DDO/2DDW ligand labels, unshown potassium titration and PLP-adduct interpretation remain bounded. No channeling, transport location, toxicity mechanism or physiological PLP/NADH side branch is invented.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PLPSAL-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PLPSAL-PWY and thirteen exact native XML frames plus PDXH-CPLX native title; Rhea142; independently pinned Rhea139 authority; ChEBI255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | All five MetaCyc22.5 reactions and two ordered intermediate links are retained; PdxI RHEA16131 adds a separately attributed PL reduction and PN handoff. Six equations balance with thirty material roles. NADPH is consumed and NADP produced; neither is misrepresented as a permanently bound cofactor. Native homodimer membership coefficients and six assembly catalytic assignments are explicit. |
| identity | UniProtKB:P0AFI7,P40191,P77150,P25906; native PDXH/PDXK/PDXY complexes and EG11309-MONOMER; RCSB6YLZ/6YMH; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | Reviewed K12 proteins and three exact source homodimers are distinguished from recombinant/tagged assays and genetic disruptions. PdxI has reciprocal native accession mapping. PdxH6YLZ/6YMH sequence differences are exactly K72I/Y129F/R133L/H199A, not wild type. The native PDXH complex name is recovered from its exact object HTML because the XML lacks a direct name. |
| primary | PMID:9537380; PMID:15547280; PMID:16740960; PMID:22848564; PMID:31484724; PMID:34019876; PMID:32253339; PMID:37734924; All eight main scientific texts and scientific tables/captions; selected original figures documented individually; exact RCSB sequence records and native annotations. | supports | Purified PdxI assays and BW25113 deletion/metabolite comparisons support PL reduction feeding PN phosphorylation under tested conditions. PdxK PL kinase assays support potassium activation and slow PLP inhibition. PdxH PNP oxidation assays support allosteric PLP inhibition and mutant-dependent changes. PdxY physiological PL phosphorylation is supported primarily by genetics and extracts, while purified activity remains very low. |
| boundaries | PMID:9537380; PMID:15547280; PMID:16740960; PMID:22848564; PMID:31484724; PMID:34019876; PMID:32253339; PMID:37734924; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | PdxI reduction preference is not absolute irreversibility; the 2023 reverse reaction and strain/media differences are preserved. Crystallization Mg does not establish a PdxI cofactor requirement. PdxY catalytic mechanism and native substrate kinetics remain unresolved. PdxH mutant crystal asymmetry is not generalized to wild-type solution behavior; PNP kinetics are not assigned to PMP. Tentative PdxK mechanisms, disputed 2DDO/2DDW ligand labels, unshown potassium titration and PLP-adduct interpretation remain bounded. No channeling, transport location, toxicity mechanism or physiological PLP/NADH side branch is invented. |
| projection | data/pathways/pyridoxal-5-phosphate-salvage-i.yaml; pages/records/MetaCyc_PLPSAL-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 72 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/plp-salvage-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PdxY purified activity and exact catalytic mechanism remain unresolved; its physiological role is supported genetically.
- 2004 PdxK kinetics,2015 mechanism and1995 PdxH full text unavailable; those are not newly claimed as inspected full text.
- No inferred in-cell protein channeling, universal PL detour dominance, transport localization, PL-toxicity mechanism or atomic active-site step.
- Mutant structures, tag contexts and source-label/figure conflicts are explicitly separated from native protein claims.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite. Four MetaCyc identities, one UniProt identity and two Rhea identities were added from independently inspected native sources and pinned ontology; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T231242Z-plp-salvage-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial vitamin B6 salvage causal graph
started_at: '2026-12-10T22:03:42Z'
finished_at: '2026-12-10T23:12:42Z'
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
summary: Six balanced reactions have 72 evidence-bearing edges. Five native reactions
  are distinguished from the literature-supported PdxI PL-to-PN extension. Thirty
  material roles, three homodimers, three handoffs, potassium activation and PLP inhibition
  retain exact chemical, protein and experimental scope.
source:
  git_revision: 358e137ba8d8f1fbbbeb9c2a54de5cb2e3c171fd
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 0ba098355a8b1626eac223ee82176f5bade451852be8498dbf498f8107f00205
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 265b6880f4bf44d70804f7ce929029b3fe80ad1e6d9d4be38ef58f196ff0af76
    role: context
  - path: data/pathways/pyridoxal-5-phosphate-salvage-i.yaml
    sha256: 230a7c8dee5ebde896b098394eeac6cf7f14d09becdfbd5760c8ecd66533dbf5
    role: target
  - path: research/causal_graphs/2026-12-10/plp-salvage-ecoli-sources.json
    sha256: 4497db5ee5cbc9e57b4f53e6a8319dea4994f699f2226a844ddd42dfd8033e22
    role: context
  - path: research/causal_graphs/2026-12-10/sixteenth-batch-authority-additions.json
    sha256: 111b5ade2e34223c49c91f1e8af20f4a61458964a4cf484cb9dedf033883e408
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PLPSAL-PWY
  path: data/pathways/pyridoxal-5-phosphate-salvage-i.yaml
  label: pyridoxal 5'-phosphate salvage I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyridoxal-5-phosphate-salvage-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PLPSAL-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PLPSAL-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PLPSAL-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PLPSAL-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PLPSAL-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PLPSAL-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 4163.06s (1:09:23) ===========
  target_ids:
  - MetaCyc:PLPSAL-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PLPSAL-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PLPSAL-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PLPSAL-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch16/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch16/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 72 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PLPSAL-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PLPSAL-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PLPSAL-PWY and thirteen exact native XML frames plus PDXH-CPLX
    native title; Rhea142; independently pinned Rhea139 authority; ChEBI255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: All five MetaCyc22.5 reactions and two ordered intermediate links are retained;
    PdxI RHEA16131 adds a separately attributed PL reduction and PN handoff. Six equations
    balance with thirty material roles. NADPH is consumed and NADP produced; neither
    is misrepresented as a permanently bound cofactor. Native homodimer membership
    coefficients and six assembly catalytic assignments are explicit.
  accessed_at: '2026-12-10T23:12:42Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0AFI7,P40191,P77150,P25906; native PDXH/PDXK/PDXY complexes
    and EG11309-MONOMER; RCSB6YLZ/6YMH
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: Reviewed K12 proteins and three exact source homodimers are distinguished
    from recombinant/tagged assays and genetic disruptions. PdxI has reciprocal native
    accession mapping. PdxH6YLZ/6YMH sequence differences are exactly K72I/Y129F/R133L/H199A,
    not wild type. The native PDXH complex name is recovered from its exact object
    HTML because the XML lacks a direct name.
  accessed_at: '2026-12-10T23:12:42Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:9537380; PMID:15547280; PMID:16740960; PMID:22848564; PMID:31484724;
    PMID:34019876; PMID:32253339; PMID:37734924
  locator: All eight main scientific texts and scientific tables/captions; selected
    original figures documented individually; exact RCSB sequence records and native
    annotations.
  summary: Purified PdxI assays and BW25113 deletion/metabolite comparisons support
    PL reduction feeding PN phosphorylation under tested conditions. PdxK PL kinase
    assays support potassium activation and slow PLP inhibition. PdxH PNP oxidation
    assays support allosteric PLP inhibition and mutant-dependent changes. PdxY physiological
    PL phosphorylation is supported primarily by genetics and extracts, while purified
    activity remains very low.
  accessed_at: '2026-12-10T23:12:42Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:9537380; PMID:15547280; PMID:16740960; PMID:22848564; PMID:31484724;
    PMID:34019876; PMID:32253339; PMID:37734924; original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: PdxI reduction preference is not absolute irreversibility; the 2023 reverse
    reaction and strain/media differences are preserved. Crystallization Mg does not
    establish a PdxI cofactor requirement. PdxY catalytic mechanism and native substrate
    kinetics remain unresolved. PdxH mutant crystal asymmetry is not generalized to
    wild-type solution behavior; PNP kinetics are not assigned to PMP. Tentative PdxK
    mechanisms, disputed 2DDO/2DDW ligand labels, unshown potassium titration and
    PLP-adduct interpretation remain bounded. No channeling, transport location, toxicity
    mechanism or physiological PLP/NADH side branch is invented.
  accessed_at: '2026-12-10T23:12:42Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pyridoxal-5-phosphate-salvage-i.yaml; pages/records/MetaCyc_PLPSAL-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T23:12:42Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 72 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/plp-salvage-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T23:12:42Z'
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
  summary: Reviewed K12 proteins and three exact source homodimers are distinguished
    from recombinant/tagged assays and genetic disruptions. PdxI has reciprocal native
    accession mapping. PdxH6YLZ/6YMH sequence differences are exactly K72I/Y129F/R133L/H199A,
    not wild type. The native PDXH complex name is recovered from its exact object
    HTML because the XML lacks a direct name.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: Modern K12 identities are distinct from W3110-derived deletion strains,
      BW25113 and ASKA preparations, HMS174(DE3) tagged expression and MDS00 delta-pdxH
      expression. Physiological detour support is scoped to tested PL supplementation
      and growth conditions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All five MetaCyc22.5 reactions and two ordered intermediate links are retained;
      PdxI RHEA16131 adds a separately attributed PL reduction and PN handoff. Six
      equations balance with thirty material roles. NADPH is consumed and NADP produced;
      neither is misrepresented as a permanently bound cofactor. Native homodimer
      membership coefficients and six assembly catalytic assignments are explicit.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All five native source reactions, two native handoffs and five native memberships
      are represented, with the independently supported PdxI sixth reaction, third
      handoff and extension membership. Thirty material edges, three native homodimers
      and qualified activity/regulation are checked in both graph-to-source and source-to-graph
      directions. Three other primary papers remain abstract/metadata-only; their
      full Methods are not newly claimed as inspected.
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
  - MetaCyc:PLPSAL-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All five MetaCyc22.5 reactions and two ordered intermediate links are retained;
    PdxI RHEA16131 adds a separately attributed PL reduction and PN handoff. Six equations
    balance with thirty material roles. NADPH is consumed and NADP produced; neither
    is misrepresented as a permanently bound cofactor. Native homodimer membership
    coefficients and six assembly catalytic assignments are explicit.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: Modern K12 identities are distinct from W3110-derived deletion strains,
      BW25113 and ASKA preparations, HMS174(DE3) tagged expression and MDS00 delta-pdxH
      expression. Physiological detour support is scoped to tested PL supplementation
      and growth conditions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All five MetaCyc22.5 reactions and two ordered intermediate links are retained;
      PdxI RHEA16131 adds a separately attributed PL reduction and PN handoff. Six
      equations balance with thirty material roles. NADPH is consumed and NADP produced;
      neither is misrepresented as a permanently bound cofactor. Native homodimer
      membership coefficients and six assembly catalytic assignments are explicit.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All five native source reactions, two native handoffs and five native memberships
      are represented, with the independently supported PdxI sixth reaction, third
      handoff and extension membership. Thirty material edges, three native homodimers
      and qualified activity/regulation are checked in both graph-to-source and source-to-graph
      directions. Three other primary papers remain abstract/metadata-only; their
      full Methods are not newly claimed as inspected.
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
  - MetaCyc:PLPSAL-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Purified PdxI assays and BW25113 deletion/metabolite comparisons support
    PL reduction feeding PN phosphorylation under tested conditions. PdxK PL kinase
    assays support potassium activation and slow PLP inhibition. PdxH PNP oxidation
    assays support allosteric PLP inhibition and mutant-dependent changes. PdxY physiological
    PL phosphorylation is supported primarily by genetics and extracts, while purified
    activity remains very low.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: Modern K12 identities are distinct from W3110-derived deletion strains,
      BW25113 and ASKA preparations, HMS174(DE3) tagged expression and MDS00 delta-pdxH
      expression. Physiological detour support is scoped to tested PL supplementation
      and growth conditions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All five MetaCyc22.5 reactions and two ordered intermediate links are retained;
      PdxI RHEA16131 adds a separately attributed PL reduction and PN handoff. Six
      equations balance with thirty material roles. NADPH is consumed and NADP produced;
      neither is misrepresented as a permanently bound cofactor. Native homodimer
      membership coefficients and six assembly catalytic assignments are explicit.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All five native source reactions, two native handoffs and five native memberships
      are represented, with the independently supported PdxI sixth reaction, third
      handoff and extension membership. Thirty material edges, three native homodimers
      and qualified activity/regulation are checked in both graph-to-source and source-to-graph
      directions. Three other primary papers remain abstract/metadata-only; their
      full Methods are not newly claimed as inspected.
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
  - MetaCyc:PLPSAL-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All five native source reactions, two native handoffs and five native memberships
    are represented, with the independently supported PdxI sixth reaction, third handoff
    and extension membership. Thirty material edges, three native homodimers and qualified
    activity/regulation are checked in both graph-to-source and source-to-graph directions.
    Three other primary papers remain abstract/metadata-only; their full Methods are
    not newly claimed as inspected.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Modern K12 identities are distinct from W3110-derived deletion strains,
      BW25113 and ASKA preparations, HMS174(DE3) tagged expression and MDS00 delta-pdxH
      expression. Physiological detour support is scoped to tested PL supplementation
      and growth conditions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All five MetaCyc22.5 reactions and two ordered intermediate links are retained;
      PdxI RHEA16131 adds a separately attributed PL reduction and PN handoff. Six
      equations balance with thirty material roles. NADPH is consumed and NADP produced;
      neither is misrepresented as a permanently bound cofactor. Native homodimer
      membership coefficients and six assembly catalytic assignments are explicit.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All five native source reactions, two native handoffs and five native memberships
      are represented, with the independently supported PdxI sixth reaction, third
      handoff and extension membership. Thirty material edges, three native homodimers
      and qualified activity/regulation are checked in both graph-to-source and source-to-graph
      directions. Three other primary papers remain abstract/metadata-only; their
      full Methods are not newly claimed as inspected.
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
  - MetaCyc:PLPSAL-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: PdxI reduction preference is not absolute irreversibility; the 2023 reverse
    reaction and strain/media differences are preserved. Crystallization Mg does not
    establish a PdxI cofactor requirement. PdxY catalytic mechanism and native substrate
    kinetics remain unresolved. PdxH mutant crystal asymmetry is not generalized to
    wild-type solution behavior; PNP kinetics are not assigned to PMP. Tentative PdxK
    mechanisms, disputed 2DDO/2DDW ligand labels, unshown potassium titration and
    PLP-adduct interpretation remain bounded. No channeling, transport location, toxicity
    mechanism or physiological PLP/NADH side branch is invented.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: Modern K12 identities are distinct from W3110-derived deletion strains,
      BW25113 and ASKA preparations, HMS174(DE3) tagged expression and MDS00 delta-pdxH
      expression. Physiological detour support is scoped to tested PL supplementation
      and growth conditions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All five MetaCyc22.5 reactions and two ordered intermediate links are retained;
      PdxI RHEA16131 adds a separately attributed PL reduction and PN handoff. Six
      equations balance with thirty material roles. NADPH is consumed and NADP produced;
      neither is misrepresented as a permanently bound cofactor. Native homodimer
      membership coefficients and six assembly catalytic assignments are explicit.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All five native source reactions, two native handoffs and five native memberships
      are represented, with the independently supported PdxI sixth reaction, third
      handoff and extension membership. Thirty material edges, three native homodimers
      and qualified activity/regulation are checked in both graph-to-source and source-to-graph
      directions. Three other primary papers remain abstract/metadata-only; their
      full Methods are not newly claimed as inspected.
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
  - MetaCyc:PLPSAL-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PLPSAL-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- PdxY purified activity and exact catalytic mechanism remain unresolved; its physiological
  role is supported genetically.
- 2004 PdxK kinetics,2015 mechanism and1995 PdxH full text unavailable; those are
  not newly claimed as inspected full text.
- No inferred in-cell protein channeling, universal PL detour dominance, transport
  localization, PL-toxicity mechanism or atomic active-site step.
- Mutant structures, tag contexts and source-label/figure conflicts are explicitly
  separated from native protein claims.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite.
  Four MetaCyc identities, one UniProt identity and two Rhea identities were added
  from independently inspected native sources and pinned ontology; all previous authority
  terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
