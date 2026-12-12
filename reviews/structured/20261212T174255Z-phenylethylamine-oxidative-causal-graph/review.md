# Scientific self-review of E. coli oxidative phenylethylamine degradation I

- Review: 20261212T174255Z-phenylethylamine-oxidative-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T16:53:43Z
- Finished UTC: 2026-12-12T17:42:55Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

31 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4d1b5fd176e9caf430911057c9e168f8d55416ef.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:2PHENDEG-PWY | data/pathways/phenylethylamine-degradation-i.yaml | maintained | phenylethylamine degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:2PHENDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:2PHENDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:2PHENDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:2PHENDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:2PHENDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:2PHENDEG-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2703.04s (0:45:03) =========== |
| just lint | passed | True | MetaCyc:2PHENDEG-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:2PHENDEG-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:2PHENDEG-PWY | All five original protein mappings preserved; one reciprocal FeaB mapping added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch80/kgx | passed | True | MetaCyc:2PHENDEG-PWY | All 31 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:2PHENDEG-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:2PHENDEG-PWY.

TynA P46883, FeaB P80668 and FeaR Q47129 are source-scoped K-12 proteins. Two native gene/product pairs and one new reciprocal FeaB mapping are verified. RCSB 1D6U/1OAC canonical entities match mature TynA residues 31–757. W PadA has Arg265 where K-12 has His265; the historical preparations are not equated.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:2PHENDEG-PWY.

Both molecular reactions have twelve explicit material roles and independent element/charge balance. The NAD-dependent aldehyde oxidation produces two protons. The exact phenylacetaldehyde product/substrate identity supports a cross-compartment handoff while its transport mechanism remains unspecified.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:2PHENDEG-PWY.

Indexed MG1655-derived reporter experiments support different nutritional regulation of tynA and feaB. Isolated FeaR CTD binding does not establish full-length aldehyde binding, and published start-primer labels conflict with the reference sequence. W3110 deletion/bypass experiments and extract enzyme assay support oxidative deamination. Published peroxide flux is calculated, and environmental efflux is modeled. TynA homodimer evidence is sequence-checked; FeaB assembly disagreement is not resolved by transferring W or unverified recombinant preparation identity.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:2PHENDEG-PWY.

All 27 baseline edges retain reviewed dispositions. Two encoding and two gene-specific regulation edges yield 31 edges. The original mapping is preserved and the exact reciprocal FeaB mapping added. All changed draft values and the complete baseline were inspected; all cited source bytes are identified separately from derived web representations.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:2PHENDEG-PWY.

The exact K-12 FeaB oligomer state and FeaR CTD boundaries remain unresolved and are not asserted. Primary 1987, 1997 and 2006 sources were abstract-only; original 2013 figure pixels were unavailable. Source-defined chemistry does not establish whole-cell flux, direct aldehyde binding, channeling or universal K-12 growth.

### Native and generated agreement

representation: supported. Targets: MetaCyc:2PHENDEG-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | RHEA:25266; RHEA:21393; UniProtKB:P46883; UniProtKB:P80668; UniProtKB:Q47129; MetaCyc:2PHENDEG-PWY; MetaCyc:AMINEOXID-CPLX; MetaCyc:AMINEOXID-MONOMER; MetaCyc:PHENDEHYD-RXN; PMID:3309152; PMID:9043126; PMID:24013633; PMID:23913322; MetaCyc:AMINEPHEN-RXN; RHEA:25265; RHEA:21392; PMID:16731973; MetaCyc:EG13139; MetaCyc:G7961; MetaCyc:PHENDEHYD-MONOMER; DOI:10.2210/pdb1d6u/pdb; DOI:10.2210/pdb1oac/pdb; MetaCyc:PHENDEHYD-CPLX; NCBIProtein:CAA66106.1; Edge-specific source locators, exact sequence/structure replay, chemical balance and bounded primary/secondary reading receipts. | supports | Both molecular reactions have twelve explicit material roles and independent element/charge balance. The NAD-dependent aldehyde oxidation produces two protons. The exact phenylacetaldehyde product/substrate identity supports a cross-compartment handoff while its transport mechanism remains unspecified. |
| identity | RHEA:25266; RHEA:21393; UniProtKB:P46883; UniProtKB:P80668; UniProtKB:Q47129; MetaCyc:2PHENDEG-PWY; MetaCyc:AMINEOXID-CPLX; MetaCyc:AMINEOXID-MONOMER; MetaCyc:PHENDEHYD-RXN; PMID:3309152; PMID:9043126; PMID:24013633; PMID:23913322; MetaCyc:AMINEPHEN-RXN; RHEA:25265; RHEA:21392; PMID:16731973; MetaCyc:EG13139; MetaCyc:G7961; MetaCyc:PHENDEHYD-MONOMER; DOI:10.2210/pdb1d6u/pdb; DOI:10.2210/pdb1oac/pdb; MetaCyc:PHENDEHYD-CPLX; NCBIProtein:CAA66106.1; Edge-specific source locators, exact sequence/structure replay, chemical balance and bounded primary/secondary reading receipts. | supports | TynA P46883, FeaB P80668 and FeaR Q47129 are source-scoped K-12 proteins. Two native gene/product pairs and one new reciprocal FeaB mapping are verified. RCSB 1D6U/1OAC canonical entities match mature TynA residues 31–757. W PadA has Arg265 where K-12 has His265; the historical preparations are not equated. |
| primary | RHEA:25266; RHEA:21393; UniProtKB:P46883; UniProtKB:P80668; UniProtKB:Q47129; MetaCyc:2PHENDEG-PWY; MetaCyc:AMINEOXID-CPLX; MetaCyc:AMINEOXID-MONOMER; MetaCyc:PHENDEHYD-RXN; PMID:3309152; PMID:9043126; PMID:24013633; PMID:23913322; MetaCyc:AMINEPHEN-RXN; RHEA:25265; RHEA:21392; PMID:16731973; MetaCyc:EG13139; MetaCyc:G7961; MetaCyc:PHENDEHYD-MONOMER; DOI:10.2210/pdb1d6u/pdb; DOI:10.2210/pdb1oac/pdb; MetaCyc:PHENDEHYD-CPLX; NCBIProtein:CAA66106.1; Edge-specific source locators, exact sequence/structure replay, chemical balance and bounded primary/secondary reading receipts. | supports | Indexed MG1655-derived reporter experiments support different nutritional regulation of tynA and feaB. Isolated FeaR CTD binding does not establish full-length aldehyde binding, and published start-primer labels conflict with the reference sequence. W3110 deletion/bypass experiments and extract enzyme assay support oxidative deamination. Published peroxide flux is calculated, and environmental efflux is modeled. TynA homodimer evidence is sequence-checked; FeaB assembly disagreement is not resolved by transferring W or unverified recombinant preparation identity. |
| boundaries | RHEA:25266; RHEA:21393; UniProtKB:P46883; UniProtKB:P80668; UniProtKB:Q47129; MetaCyc:2PHENDEG-PWY; MetaCyc:AMINEOXID-CPLX; MetaCyc:AMINEOXID-MONOMER; MetaCyc:PHENDEHYD-RXN; PMID:3309152; PMID:9043126; PMID:24013633; PMID:23913322; MetaCyc:AMINEPHEN-RXN; RHEA:25265; RHEA:21392; PMID:16731973; MetaCyc:EG13139; MetaCyc:G7961; MetaCyc:PHENDEHYD-MONOMER; DOI:10.2210/pdb1d6u/pdb; DOI:10.2210/pdb1oac/pdb; MetaCyc:PHENDEHYD-CPLX; NCBIProtein:CAA66106.1; Edge-specific source locators, exact sequence/structure replay, chemical balance and bounded primary/secondary reading receipts. | supports | The exact K-12 FeaB oligomer state and FeaR CTD boundaries remain unresolved and are not asserted. Primary 1987, 1997 and 2006 sources were abstract-only; original 2013 figure pixels were unavailable. Source-defined chemistry does not establish whole-cell flux, direct aldehyde binding, channeling or universal K-12 growth. |
| projection | data/pathways/phenylethylamine-degradation-i.yaml; pages/records/MetaCyc_2PHENDEG-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 31 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phenylethylamine-oxidative-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The exact K-12 FeaB oligomer state and FeaR CTD boundaries remain unresolved and are not asserted. Primary 1987, 1997 and 2006 sources were abstract-only; original 2013 figure pixels were unavailable. Source-defined chemistry does not establish whole-cell flux, direct aldehyde binding, channeling or universal K-12 growth.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 59 edges include 24 explicit material roles and two exact aldehyde handoffs. Three Rhea families independently balance, with the generic acceptor family conditional on the same formal carrier. Six encoding and two gene-specific regulation edges are added. Five original mappings are preserved and one reciprocal FeaB mapping added. Exact source sequences, structural assemblies, nutrient context, secondary annotation tier and primary-access limitations remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T174255Z-phenylethylamine-oxidative-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli oxidative phenylethylamine degradation I
started_at: '2026-12-12T16:53:43Z'
finished_at: '2026-12-12T17:42:55Z'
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
summary: 31 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: 4d1b5fd176e9caf430911057c9e168f8d55416ef
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: f5768d7285998a6d3a4c7028cfbbd6f73f30493f9263d43cae41da82b7085eee
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bef28fc772b6bd5958722b1db7271d45949957a7e45d1a9667da70480e110ac9
    role: context
  - path: data/pathways/phenylethylamine-degradation-i.yaml
    sha256: 81bb76dd46d56245ee81acd2563284d6bf781c1c87c99750e24e7c2bb5c7ac67
    role: target
  - path: research/causal_graphs/2026-12-10/eightieth-batch-authority-additions.json
    sha256: db2e0463c3fa9e5038d7debd73da623f4ed9ba645f72d293c447abf26326f14c
    role: context
  - path: research/causal_graphs/2026-12-10/phenylethylamine-oxidative-sources.json
    sha256: 62805f90a2baaac1171da09e2febc965bc20c02d5d4800170960a8287f008909
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:2PHENDEG-PWY
  path: data/pathways/phenylethylamine-degradation-i.yaml
  label: phenylethylamine degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phenylethylamine-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:2PHENDEG-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2703.04s (0:45:03) ===========
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All five original protein mappings preserved; one reciprocal FeaB mapping
    added. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch80/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch80/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 31 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:2PHENDEG-PWY
evidence:
- evidence_id: native
  kind: database
  reference: RHEA:25266; RHEA:21393; UniProtKB:P46883; UniProtKB:P80668; UniProtKB:Q47129;
    MetaCyc:2PHENDEG-PWY; MetaCyc:AMINEOXID-CPLX; MetaCyc:AMINEOXID-MONOMER; MetaCyc:PHENDEHYD-RXN;
    PMID:3309152; PMID:9043126; PMID:24013633; PMID:23913322; MetaCyc:AMINEPHEN-RXN;
    RHEA:25265; RHEA:21392; PMID:16731973; MetaCyc:EG13139; MetaCyc:G7961; MetaCyc:PHENDEHYD-MONOMER;
    DOI:10.2210/pdb1d6u/pdb; DOI:10.2210/pdb1oac/pdb; MetaCyc:PHENDEHYD-CPLX; NCBIProtein:CAA66106.1
  locator: Edge-specific source locators, exact sequence/structure replay, chemical
    balance and bounded primary/secondary reading receipts.
  summary: Both molecular reactions have twelve explicit material roles and independent
    element/charge balance. The NAD-dependent aldehyde oxidation produces two protons.
    The exact phenylacetaldehyde product/substrate identity supports a cross-compartment
    handoff while its transport mechanism remains unspecified.
  accessed_at: '2026-12-12T17:42:55Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: RHEA:25266; RHEA:21393; UniProtKB:P46883; UniProtKB:P80668; UniProtKB:Q47129;
    MetaCyc:2PHENDEG-PWY; MetaCyc:AMINEOXID-CPLX; MetaCyc:AMINEOXID-MONOMER; MetaCyc:PHENDEHYD-RXN;
    PMID:3309152; PMID:9043126; PMID:24013633; PMID:23913322; MetaCyc:AMINEPHEN-RXN;
    RHEA:25265; RHEA:21392; PMID:16731973; MetaCyc:EG13139; MetaCyc:G7961; MetaCyc:PHENDEHYD-MONOMER;
    DOI:10.2210/pdb1d6u/pdb; DOI:10.2210/pdb1oac/pdb; MetaCyc:PHENDEHYD-CPLX; NCBIProtein:CAA66106.1
  locator: Edge-specific source locators, exact sequence/structure replay, chemical
    balance and bounded primary/secondary reading receipts.
  summary: TynA P46883, FeaB P80668 and FeaR Q47129 are source-scoped K-12 proteins.
    Two native gene/product pairs and one new reciprocal FeaB mapping are verified.
    RCSB 1D6U/1OAC canonical entities match mature TynA residues 31–757. W PadA has
    Arg265 where K-12 has His265; the historical preparations are not equated.
  accessed_at: '2026-12-12T17:42:55Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: RHEA:25266; RHEA:21393; UniProtKB:P46883; UniProtKB:P80668; UniProtKB:Q47129;
    MetaCyc:2PHENDEG-PWY; MetaCyc:AMINEOXID-CPLX; MetaCyc:AMINEOXID-MONOMER; MetaCyc:PHENDEHYD-RXN;
    PMID:3309152; PMID:9043126; PMID:24013633; PMID:23913322; MetaCyc:AMINEPHEN-RXN;
    RHEA:25265; RHEA:21392; PMID:16731973; MetaCyc:EG13139; MetaCyc:G7961; MetaCyc:PHENDEHYD-MONOMER;
    DOI:10.2210/pdb1d6u/pdb; DOI:10.2210/pdb1oac/pdb; MetaCyc:PHENDEHYD-CPLX; NCBIProtein:CAA66106.1
  locator: Edge-specific source locators, exact sequence/structure replay, chemical
    balance and bounded primary/secondary reading receipts.
  summary: Indexed MG1655-derived reporter experiments support different nutritional
    regulation of tynA and feaB. Isolated FeaR CTD binding does not establish full-length
    aldehyde binding, and published start-primer labels conflict with the reference
    sequence. W3110 deletion/bypass experiments and extract enzyme assay support oxidative
    deamination. Published peroxide flux is calculated, and environmental efflux is
    modeled. TynA homodimer evidence is sequence-checked; FeaB assembly disagreement
    is not resolved by transferring W or unverified recombinant preparation identity.
  accessed_at: '2026-12-12T17:42:55Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: RHEA:25266; RHEA:21393; UniProtKB:P46883; UniProtKB:P80668; UniProtKB:Q47129;
    MetaCyc:2PHENDEG-PWY; MetaCyc:AMINEOXID-CPLX; MetaCyc:AMINEOXID-MONOMER; MetaCyc:PHENDEHYD-RXN;
    PMID:3309152; PMID:9043126; PMID:24013633; PMID:23913322; MetaCyc:AMINEPHEN-RXN;
    RHEA:25265; RHEA:21392; PMID:16731973; MetaCyc:EG13139; MetaCyc:G7961; MetaCyc:PHENDEHYD-MONOMER;
    DOI:10.2210/pdb1d6u/pdb; DOI:10.2210/pdb1oac/pdb; MetaCyc:PHENDEHYD-CPLX; NCBIProtein:CAA66106.1
  locator: Edge-specific source locators, exact sequence/structure replay, chemical
    balance and bounded primary/secondary reading receipts.
  summary: The exact K-12 FeaB oligomer state and FeaR CTD boundaries remain unresolved
    and are not asserted. Primary 1987, 1997 and 2006 sources were abstract-only;
    original 2013 figure pixels were unavailable. Source-defined chemistry does not
    establish whole-cell flux, direct aldehyde binding, channeling or universal K-12
    growth.
  accessed_at: '2026-12-12T17:42:55Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phenylethylamine-degradation-i.yaml; pages/records/MetaCyc_2PHENDEG-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T17:42:55Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 31 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phenylethylamine-oxidative-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T17:42:55Z'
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
  summary: TynA P46883, FeaB P80668 and FeaR Q47129 are source-scoped K-12 proteins.
    Two native gene/product pairs and one new reciprocal FeaB mapping are verified.
    RCSB 1D6U/1OAC canonical entities match mature TynA residues 31–757. W PadA has
    Arg265 where K-12 has His265; the historical preparations are not equated.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Both molecular reactions have twelve explicit material roles and independent
    element/charge balance. The NAD-dependent aldehyde oxidation produces two protons.
    The exact phenylacetaldehyde product/substrate identity supports a cross-compartment
    handoff while its transport mechanism remains unspecified.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Indexed MG1655-derived reporter experiments support different nutritional
    regulation of tynA and feaB. Isolated FeaR CTD binding does not establish full-length
    aldehyde binding, and published start-primer labels conflict with the reference
    sequence. W3110 deletion/bypass experiments and extract enzyme assay support oxidative
    deamination. Published peroxide flux is calculated, and environmental efflux is
    modeled. TynA homodimer evidence is sequence-checked; FeaB assembly disagreement
    is not resolved by transferring W or unverified recombinant preparation identity.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 27 baseline edges retain reviewed dispositions. Two encoding and two
    gene-specific regulation edges yield 31 edges. The original mapping is preserved
    and the exact reciprocal FeaB mapping added. All changed draft values and the
    complete baseline were inspected; all cited source bytes are identified separately
    from derived web representations.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: TynA P46883, FeaB P80668 and FeaR Q47129 are source-scoped K-12 proteins.
      Two native gene/product pairs and one new reciprocal FeaB mapping are verified.
      RCSB 1D6U/1OAC canonical entities match mature TynA residues 31–757. W PadA
      has Arg265 where K-12 has His265; the historical preparations are not equated.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both molecular reactions have twelve explicit material roles and independent
      element/charge balance. The NAD-dependent aldehyde oxidation produces two protons.
      The exact phenylacetaldehyde product/substrate identity supports a cross-compartment
      handoff while its transport mechanism remains unspecified.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 27 baseline edges retain reviewed dispositions. Two encoding and two
      gene-specific regulation edges yield 31 edges. The original mapping is preserved
      and the exact reciprocal FeaB mapping added. All changed draft values and the
      complete baseline were inspected; all cited source bytes are identified separately
      from derived web representations.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary full texts, inspected figures/scans, abstracts, original database
      assertions and inferred annotations retain their distinct scopes.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The exact K-12 FeaB oligomer state and FeaR CTD boundaries remain unresolved
    and are not asserted. Primary 1987, 1997 and 2006 sources were abstract-only;
    original 2013 figure pixels were unavailable. Source-defined chemistry does not
    establish whole-cell flux, direct aldehyde binding, channeling or universal K-12
    growth.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:2PHENDEG-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:2PHENDEG-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The exact K-12 FeaB oligomer state and FeaR CTD boundaries remain unresolved and
  are not asserted. Primary 1987, 1997 and 2006 sources were abstract-only; original
  2013 figure pixels were unavailable. Source-defined chemistry does not establish
  whole-cell flux, direct aldehyde binding, channeling or universal K-12 growth.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 59 edges include 24
  explicit material roles and two exact aldehyde handoffs. Three Rhea families independently
  balance, with the generic acceptor family conditional on the same formal carrier.
  Six encoding and two gene-specific regulation edges are added. Five original mappings
  are preserved and one reciprocal FeaB mapping added. Exact source sequences, structural
  assemblies, nutrient context, secondary annotation tier and primary-access limitations
  remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
