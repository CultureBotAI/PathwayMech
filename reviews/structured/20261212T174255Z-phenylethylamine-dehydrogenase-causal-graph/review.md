# Scientific self-review of P. putida strain-U phenylethylamine degradation II

- Review: 20261212T174255Z-phenylethylamine-dehydrogenase-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T16:53:46Z
- Finished UTC: 2026-12-12T17:42:55Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

28 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4d1b5fd176e9caf430911057c9e168f8d55416ef.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6534 | data/pathways/phenylethylamine-degradation-ii.yaml | maintained | phenylethylamine degradation II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6534 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6534 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6534 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6534 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6534 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6534 | ========== 8251 passed, 3 skipped, 12 warnings in 2703.04s (0:45:03) =========== |
| just lint | passed | True | MetaCyc:PWY-6534 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6534 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6534 | All five original protein mappings preserved; one reciprocal FeaB mapping added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch80/kgx | passed | True | MetaCyc:PWY-6534 | All 28 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6534 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6534.

Five strain-U Pea precursor sequences exactly match translated original EF406120.1 CDSs. Four native gene/product pairs are reciprocally anchored to UniProt. Unreviewed protein status is retained. PeaB is an accessory maturation factor, not a fourth PeaACD catalytic subunit; precursor identity does not determine mature cleavage boundaries.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-6534.

Twelve material roles cover deamination and NAD-dependent aldehyde oxidation, with two protons produced by the latter. Exact molecular balance is distinguished from the conditional matched A/AH2 acceptor-class equation. The aldehyde handoff is supported by exact product/substrate identity. The physiological electron acceptor remains unspecified.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-6534.

The strain-U primary abstract supports Pea-dependent deamination. Detailed assembly and cofactor statements remain native/BRENDA curation, including an explicitly in-silico heterotrimer assignment. Residual activity and growth after peaE loss preserve the possibility of alternative aldehyde-oxidizing activity. Paracoccus processing-protease/CTQ findings are comparative abstract-level context and are not assigned to strain U.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-6534.

All 24 baseline edges have reviewed dispositions. Four encoding edges yield 28 edges; all four original mapping objects remain unchanged. Exact chemical roles, source-specific context, original protein sequences, secondary source tables, primary abstract scope and all new draft values were inspected.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-6534.

Full strain-U primary Methods were unavailable. No exact physiological carrier, PeaE oligomer state or PeaEFG catalytic reaction is asserted. Source-curated PeaACD composition is not presented as a directly inspected purification experiment. Related-strain azurin or cytochrome experiments and Paracoccus maturation steps are not transferred to strain U.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6534.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | RHEA:36724; RHEA:21393; MetaCyc:PWY-6534; MetaCyc:RXN-11510; MetaCyc:PHENDEHYD-RXN; MetaCyc:CPLX-8088; MetaCyc:CPLX-8089; MetaCyc:MONOMER-15729; MetaCyc:MONOMER-15730; MetaCyc:MONOMER-15731; MetaCyc:MONOMER-15732; UniProtKB:B1N7H1; UniProtKB:B1N7H2; PMID:18177365; DOI:10.1111/j.1462-2920.2007.01464.x; CHEBI:20252; PMID:22235135; RHEA:36723; RHEA:21392; MetaCyc:G-12085; MetaCyc:G-12086; UniProtKB:B1N7G9; MetaCyc:G-12087; UniProtKB:B1N7H0; MetaCyc:G-12088; UniProtKB:B1N7H3; NCBIProtein:ABR57201.1; NCBIProtein:ABR57202.1; NCBIProtein:ABR57204.1; NCBIProtein:ABR57205.1; Edge-specific source locators, exact sequence/structure replay, chemical balance and bounded primary/secondary reading receipts. | supports | Twelve material roles cover deamination and NAD-dependent aldehyde oxidation, with two protons produced by the latter. Exact molecular balance is distinguished from the conditional matched A/AH2 acceptor-class equation. The aldehyde handoff is supported by exact product/substrate identity. The physiological electron acceptor remains unspecified. |
| identity | RHEA:36724; RHEA:21393; MetaCyc:PWY-6534; MetaCyc:RXN-11510; MetaCyc:PHENDEHYD-RXN; MetaCyc:CPLX-8088; MetaCyc:CPLX-8089; MetaCyc:MONOMER-15729; MetaCyc:MONOMER-15730; MetaCyc:MONOMER-15731; MetaCyc:MONOMER-15732; UniProtKB:B1N7H1; UniProtKB:B1N7H2; PMID:18177365; DOI:10.1111/j.1462-2920.2007.01464.x; CHEBI:20252; PMID:22235135; RHEA:36723; RHEA:21392; MetaCyc:G-12085; MetaCyc:G-12086; UniProtKB:B1N7G9; MetaCyc:G-12087; UniProtKB:B1N7H0; MetaCyc:G-12088; UniProtKB:B1N7H3; NCBIProtein:ABR57201.1; NCBIProtein:ABR57202.1; NCBIProtein:ABR57204.1; NCBIProtein:ABR57205.1; Edge-specific source locators, exact sequence/structure replay, chemical balance and bounded primary/secondary reading receipts. | supports | Five strain-U Pea precursor sequences exactly match translated original EF406120.1 CDSs. Four native gene/product pairs are reciprocally anchored to UniProt. Unreviewed protein status is retained. PeaB is an accessory maturation factor, not a fourth PeaACD catalytic subunit; precursor identity does not determine mature cleavage boundaries. |
| primary | RHEA:36724; RHEA:21393; MetaCyc:PWY-6534; MetaCyc:RXN-11510; MetaCyc:PHENDEHYD-RXN; MetaCyc:CPLX-8088; MetaCyc:CPLX-8089; MetaCyc:MONOMER-15729; MetaCyc:MONOMER-15730; MetaCyc:MONOMER-15731; MetaCyc:MONOMER-15732; UniProtKB:B1N7H1; UniProtKB:B1N7H2; PMID:18177365; DOI:10.1111/j.1462-2920.2007.01464.x; CHEBI:20252; PMID:22235135; RHEA:36723; RHEA:21392; MetaCyc:G-12085; MetaCyc:G-12086; UniProtKB:B1N7G9; MetaCyc:G-12087; UniProtKB:B1N7H0; MetaCyc:G-12088; UniProtKB:B1N7H3; NCBIProtein:ABR57201.1; NCBIProtein:ABR57202.1; NCBIProtein:ABR57204.1; NCBIProtein:ABR57205.1; Edge-specific source locators, exact sequence/structure replay, chemical balance and bounded primary/secondary reading receipts. | supports | The strain-U primary abstract supports Pea-dependent deamination. Detailed assembly and cofactor statements remain native/BRENDA curation, including an explicitly in-silico heterotrimer assignment. Residual activity and growth after peaE loss preserve the possibility of alternative aldehyde-oxidizing activity. Paracoccus processing-protease/CTQ findings are comparative abstract-level context and are not assigned to strain U. |
| boundaries | RHEA:36724; RHEA:21393; MetaCyc:PWY-6534; MetaCyc:RXN-11510; MetaCyc:PHENDEHYD-RXN; MetaCyc:CPLX-8088; MetaCyc:CPLX-8089; MetaCyc:MONOMER-15729; MetaCyc:MONOMER-15730; MetaCyc:MONOMER-15731; MetaCyc:MONOMER-15732; UniProtKB:B1N7H1; UniProtKB:B1N7H2; PMID:18177365; DOI:10.1111/j.1462-2920.2007.01464.x; CHEBI:20252; PMID:22235135; RHEA:36723; RHEA:21392; MetaCyc:G-12085; MetaCyc:G-12086; UniProtKB:B1N7G9; MetaCyc:G-12087; UniProtKB:B1N7H0; MetaCyc:G-12088; UniProtKB:B1N7H3; NCBIProtein:ABR57201.1; NCBIProtein:ABR57202.1; NCBIProtein:ABR57204.1; NCBIProtein:ABR57205.1; Edge-specific source locators, exact sequence/structure replay, chemical balance and bounded primary/secondary reading receipts. | supports | Full strain-U primary Methods were unavailable. No exact physiological carrier, PeaE oligomer state or PeaEFG catalytic reaction is asserted. Source-curated PeaACD composition is not presented as a directly inspected purification experiment. Related-strain azurin or cytochrome experiments and Paracoccus maturation steps are not transferred to strain U. |
| projection | data/pathways/phenylethylamine-degradation-ii.yaml; pages/records/MetaCyc_PWY-6534.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 28 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phenylethylamine-dehydrogenase-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Full strain-U primary Methods were unavailable. No exact physiological carrier, PeaE oligomer state or PeaEFG catalytic reaction is asserted. Source-curated PeaACD composition is not presented as a directly inspected purification experiment. Related-strain azurin or cytochrome experiments and Paracoccus maturation steps are not transferred to strain U.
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
review_id: 20261212T174255Z-phenylethylamine-dehydrogenase-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of P. putida strain-U phenylethylamine degradation II
started_at: '2026-12-12T16:53:46Z'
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
summary: 28 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/phenylethylamine-degradation-ii.yaml
    sha256: c8787b2ab25a217ddf538b81ad9987915ff57e844669668bb2f45d2cdcdad9de
    role: target
  - path: research/causal_graphs/2026-12-10/eightieth-batch-authority-additions.json
    sha256: db2e0463c3fa9e5038d7debd73da623f4ed9ba645f72d293c447abf26326f14c
    role: context
  - path: research/causal_graphs/2026-12-10/phenylethylamine-dehydrogenase-sources.json
    sha256: bef3e52830073d661a1c8bb1014be84a29f49abf71ced7a782b960c0348871d0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6534
  path: data/pathways/phenylethylamine-degradation-ii.yaml
  label: phenylethylamine degradation II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phenylethylamine-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6534
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6534
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6534
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6534
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6534
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6534
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2703.04s (0:45:03) ===========
  target_ids:
  - MetaCyc:PWY-6534
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6534
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6534
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All five original protein mappings preserved; one reciprocal FeaB mapping
    added. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-6534
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch80/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch80/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 28 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6534
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6534
evidence:
- evidence_id: native
  kind: database
  reference: RHEA:36724; RHEA:21393; MetaCyc:PWY-6534; MetaCyc:RXN-11510; MetaCyc:PHENDEHYD-RXN;
    MetaCyc:CPLX-8088; MetaCyc:CPLX-8089; MetaCyc:MONOMER-15729; MetaCyc:MONOMER-15730;
    MetaCyc:MONOMER-15731; MetaCyc:MONOMER-15732; UniProtKB:B1N7H1; UniProtKB:B1N7H2;
    PMID:18177365; DOI:10.1111/j.1462-2920.2007.01464.x; CHEBI:20252; PMID:22235135;
    RHEA:36723; RHEA:21392; MetaCyc:G-12085; MetaCyc:G-12086; UniProtKB:B1N7G9; MetaCyc:G-12087;
    UniProtKB:B1N7H0; MetaCyc:G-12088; UniProtKB:B1N7H3; NCBIProtein:ABR57201.1; NCBIProtein:ABR57202.1;
    NCBIProtein:ABR57204.1; NCBIProtein:ABR57205.1
  locator: Edge-specific source locators, exact sequence/structure replay, chemical
    balance and bounded primary/secondary reading receipts.
  summary: Twelve material roles cover deamination and NAD-dependent aldehyde oxidation,
    with two protons produced by the latter. Exact molecular balance is distinguished
    from the conditional matched A/AH2 acceptor-class equation. The aldehyde handoff
    is supported by exact product/substrate identity. The physiological electron acceptor
    remains unspecified.
  accessed_at: '2026-12-12T17:42:55Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: RHEA:36724; RHEA:21393; MetaCyc:PWY-6534; MetaCyc:RXN-11510; MetaCyc:PHENDEHYD-RXN;
    MetaCyc:CPLX-8088; MetaCyc:CPLX-8089; MetaCyc:MONOMER-15729; MetaCyc:MONOMER-15730;
    MetaCyc:MONOMER-15731; MetaCyc:MONOMER-15732; UniProtKB:B1N7H1; UniProtKB:B1N7H2;
    PMID:18177365; DOI:10.1111/j.1462-2920.2007.01464.x; CHEBI:20252; PMID:22235135;
    RHEA:36723; RHEA:21392; MetaCyc:G-12085; MetaCyc:G-12086; UniProtKB:B1N7G9; MetaCyc:G-12087;
    UniProtKB:B1N7H0; MetaCyc:G-12088; UniProtKB:B1N7H3; NCBIProtein:ABR57201.1; NCBIProtein:ABR57202.1;
    NCBIProtein:ABR57204.1; NCBIProtein:ABR57205.1
  locator: Edge-specific source locators, exact sequence/structure replay, chemical
    balance and bounded primary/secondary reading receipts.
  summary: Five strain-U Pea precursor sequences exactly match translated original
    EF406120.1 CDSs. Four native gene/product pairs are reciprocally anchored to UniProt.
    Unreviewed protein status is retained. PeaB is an accessory maturation factor,
    not a fourth PeaACD catalytic subunit; precursor identity does not determine mature
    cleavage boundaries.
  accessed_at: '2026-12-12T17:42:55Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: RHEA:36724; RHEA:21393; MetaCyc:PWY-6534; MetaCyc:RXN-11510; MetaCyc:PHENDEHYD-RXN;
    MetaCyc:CPLX-8088; MetaCyc:CPLX-8089; MetaCyc:MONOMER-15729; MetaCyc:MONOMER-15730;
    MetaCyc:MONOMER-15731; MetaCyc:MONOMER-15732; UniProtKB:B1N7H1; UniProtKB:B1N7H2;
    PMID:18177365; DOI:10.1111/j.1462-2920.2007.01464.x; CHEBI:20252; PMID:22235135;
    RHEA:36723; RHEA:21392; MetaCyc:G-12085; MetaCyc:G-12086; UniProtKB:B1N7G9; MetaCyc:G-12087;
    UniProtKB:B1N7H0; MetaCyc:G-12088; UniProtKB:B1N7H3; NCBIProtein:ABR57201.1; NCBIProtein:ABR57202.1;
    NCBIProtein:ABR57204.1; NCBIProtein:ABR57205.1
  locator: Edge-specific source locators, exact sequence/structure replay, chemical
    balance and bounded primary/secondary reading receipts.
  summary: The strain-U primary abstract supports Pea-dependent deamination. Detailed
    assembly and cofactor statements remain native/BRENDA curation, including an explicitly
    in-silico heterotrimer assignment. Residual activity and growth after peaE loss
    preserve the possibility of alternative aldehyde-oxidizing activity. Paracoccus
    processing-protease/CTQ findings are comparative abstract-level context and are
    not assigned to strain U.
  accessed_at: '2026-12-12T17:42:55Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: RHEA:36724; RHEA:21393; MetaCyc:PWY-6534; MetaCyc:RXN-11510; MetaCyc:PHENDEHYD-RXN;
    MetaCyc:CPLX-8088; MetaCyc:CPLX-8089; MetaCyc:MONOMER-15729; MetaCyc:MONOMER-15730;
    MetaCyc:MONOMER-15731; MetaCyc:MONOMER-15732; UniProtKB:B1N7H1; UniProtKB:B1N7H2;
    PMID:18177365; DOI:10.1111/j.1462-2920.2007.01464.x; CHEBI:20252; PMID:22235135;
    RHEA:36723; RHEA:21392; MetaCyc:G-12085; MetaCyc:G-12086; UniProtKB:B1N7G9; MetaCyc:G-12087;
    UniProtKB:B1N7H0; MetaCyc:G-12088; UniProtKB:B1N7H3; NCBIProtein:ABR57201.1; NCBIProtein:ABR57202.1;
    NCBIProtein:ABR57204.1; NCBIProtein:ABR57205.1
  locator: Edge-specific source locators, exact sequence/structure replay, chemical
    balance and bounded primary/secondary reading receipts.
  summary: Full strain-U primary Methods were unavailable. No exact physiological
    carrier, PeaE oligomer state or PeaEFG catalytic reaction is asserted. Source-curated
    PeaACD composition is not presented as a directly inspected purification experiment.
    Related-strain azurin or cytochrome experiments and Paracoccus maturation steps
    are not transferred to strain U.
  accessed_at: '2026-12-12T17:42:55Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phenylethylamine-degradation-ii.yaml; pages/records/MetaCyc_PWY-6534.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T17:42:55Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 28 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phenylethylamine-dehydrogenase-sources.json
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
  summary: Five strain-U Pea precursor sequences exactly match translated original
    EF406120.1 CDSs. Four native gene/product pairs are reciprocally anchored to UniProt.
    Unreviewed protein status is retained. PeaB is an accessory maturation factor,
    not a fourth PeaACD catalytic subunit; precursor identity does not determine mature
    cleavage boundaries.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6534
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Twelve material roles cover deamination and NAD-dependent aldehyde oxidation,
    with two protons produced by the latter. Exact molecular balance is distinguished
    from the conditional matched A/AH2 acceptor-class equation. The aldehyde handoff
    is supported by exact product/substrate identity. The physiological electron acceptor
    remains unspecified.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6534
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The strain-U primary abstract supports Pea-dependent deamination. Detailed
    assembly and cofactor statements remain native/BRENDA curation, including an explicitly
    in-silico heterotrimer assignment. Residual activity and growth after peaE loss
    preserve the possibility of alternative aldehyde-oxidizing activity. Paracoccus
    processing-protease/CTQ findings are comparative abstract-level context and are
    not assigned to strain U.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6534
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 24 baseline edges have reviewed dispositions. Four encoding edges yield
    28 edges; all four original mapping objects remain unchanged. Exact chemical roles,
    source-specific context, original protein sequences, secondary source tables,
    primary abstract scope and all new draft values were inspected.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Five strain-U Pea precursor sequences exactly match translated original
      EF406120.1 CDSs. Four native gene/product pairs are reciprocally anchored to
      UniProt. Unreviewed protein status is retained. PeaB is an accessory maturation
      factor, not a fourth PeaACD catalytic subunit; precursor identity does not determine
      mature cleavage boundaries.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Twelve material roles cover deamination and NAD-dependent aldehyde oxidation,
      with two protons produced by the latter. Exact molecular balance is distinguished
      from the conditional matched A/AH2 acceptor-class equation. The aldehyde handoff
      is supported by exact product/substrate identity. The physiological electron
      acceptor remains unspecified.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 24 baseline edges have reviewed dispositions. Four encoding edges yield
      28 edges; all four original mapping objects remain unchanged. Exact chemical
      roles, source-specific context, original protein sequences, secondary source
      tables, primary abstract scope and all new draft values were inspected.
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
  - MetaCyc:PWY-6534
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Full strain-U primary Methods were unavailable. No exact physiological
    carrier, PeaE oligomer state or PeaEFG catalytic reaction is asserted. Source-curated
    PeaACD composition is not presented as a directly inspected purification experiment.
    Related-strain azurin or cytochrome experiments and Paracoccus maturation steps
    are not transferred to strain U.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6534
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6534
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Full strain-U primary Methods were unavailable. No exact physiological carrier,
  PeaE oligomer state or PeaEFG catalytic reaction is asserted. Source-curated PeaACD
  composition is not presented as a directly inspected purification experiment. Related-strain
  azurin or cytochrome experiments and Paracoccus maturation steps are not transferred
  to strain U.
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
