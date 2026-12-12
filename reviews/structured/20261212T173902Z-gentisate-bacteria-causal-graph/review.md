# Scientific self-review of Bacterial gentisate degradation I

- Review: 20261212T173902Z-gentisate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T16:53:33Z
- Finished UTC: 2026-12-12T17:39:02Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

42 evidence-scoped edges retain exact chemical identities and strain-specific experimental support.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4d1b5fd176e9caf430911057c9e168f8d55416ef.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6223 | data/pathways/gentisate-degradation-i.yaml | maintained | gentisate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6223 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6223 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6223 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6223 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6223 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6223 | ========== 8251 passed, 3 skipped, 12 warnings in 2703.04s (0:45:03) =========== |
| just lint | passed | True | MetaCyc:PWY-6223 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6223 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6223 | One reciprocal Cgl protein mapping added; no baseline mapping objects existed in these records. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch78/kgx | passed | True | MetaCyc:PWY-6223 | All 42 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6223 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6223.

Exact deposited U2 NagI/NagL/NagK and NyZ101 BagL sequences match the selected UniProt entries. Four native genes have reciprocal gene/product evidence. U2 NagR matches AAG13636.1 exactly. One new reciprocal mapping identifies the ATCC 13032 Cgl3021 protein without assigning an exact tag extension. NagI recombinant initiation and Methods/figure host discrepancies remain unresolved.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-6223.

Three selected Rhea families give eleven material roles, independently balanced by elements and ionic charge. Cis/trans InChI distinguishes maleylpyruvate from fumarylpyruvate; exact native mycothiol identity is verified. Two exact shared intermediates connect the reactions. Cofactor alternatives are not promoted to net consumed reactants.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-6223.

U2 cloning and crude-extract experiments support all three core catalytic assignments. Purified tagged Cgl and BagL preparations support distinct thiol-dependent alternatives and assay-specific metal effects. NagR regulation combines native U2 cotranscription with a heterologous PaW340 promoter reporter; no direct promoter or inducer binding is asserted. RCSB entity/assembly records support later NagL dimer constructs with K/AK extensions; Cgl is monomeric and BagL dimerization is a mass-based inference.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-6223.

All 35 baseline edges retain dispositions. Four encoding and three NagR regulatory edges yield 42. The complete baseline, all changed draft values and six primary scientific-text representations were read within recorded bounds. Source identity, material chemistry, construct context and primary/database distinctions remain traceable.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-6223.

Original primary PDF bytes and figure pixels were unavailable in this session. Selected original database/sequence objects and bounded publisher/PMC indexed scientific text were inspected. Evidence remains distinguished from physiological occupancy, cellular flux and elementary reaction mechanisms. The 2012 BagL late Results were only partly recovered. NagK metal annotations remain by similarity; physiological thiol choice and native metal occupancy are not established. Cgl zinc/nickel fluorescence and proposed catalytic intermediates are not treated as direct native occupancy or observed intermediate steps.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6223.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6223; MetaCyc:GENTISATE-12-DIOXYGENASE-RXN; RHEA:18238; MetaCyc:MALEYLPYRUVATE-ISOMERASE-RXN; RHEA:17394; MetaCyc:RXN-10445; RHEA:26169; UniProtKB:O86041; UniProtKB:O86043; UniProtKB:O86042; PMID:11133965; PMID:22636771; PMID:16481315; MetaCyc:ENZRXN-16404; UniProtKB:H6TG59; RHEA:18237; RHEA:17393; RHEA:26168; PMID:13129957; PMID:17428791; PMID:18824004; MetaCyc:G-11272; MetaCyc:MONOMER-14769; MetaCyc:G-11273; MetaCyc:MONOMER-14770; MetaCyc:G-11274; MetaCyc:MONOMER-14771; MetaCyc:G18NG-12642; MetaCyc:G18NG-12642-MONOMER; UniProtKB:Q9EXL7; DOI:10.2210/pdb2JL4/pdb; DOI:10.2210/pdb2V6K/pdb; UniProtKB:Q8NLC1; Exact source hashes and edge-specific locators; original database/API objects, indexed primary text and abstract-only reading scopes are preserved in the source manifest and receipts. | supports | Three selected Rhea families give eleven material roles, independently balanced by elements and ionic charge. Cis/trans InChI distinguishes maleylpyruvate from fumarylpyruvate; exact native mycothiol identity is verified. Two exact shared intermediates connect the reactions. Cofactor alternatives are not promoted to net consumed reactants. |
| identity | MetaCyc:PWY-6223; MetaCyc:GENTISATE-12-DIOXYGENASE-RXN; RHEA:18238; MetaCyc:MALEYLPYRUVATE-ISOMERASE-RXN; RHEA:17394; MetaCyc:RXN-10445; RHEA:26169; UniProtKB:O86041; UniProtKB:O86043; UniProtKB:O86042; PMID:11133965; PMID:22636771; PMID:16481315; MetaCyc:ENZRXN-16404; UniProtKB:H6TG59; RHEA:18237; RHEA:17393; RHEA:26168; PMID:13129957; PMID:17428791; PMID:18824004; MetaCyc:G-11272; MetaCyc:MONOMER-14769; MetaCyc:G-11273; MetaCyc:MONOMER-14770; MetaCyc:G-11274; MetaCyc:MONOMER-14771; MetaCyc:G18NG-12642; MetaCyc:G18NG-12642-MONOMER; UniProtKB:Q9EXL7; DOI:10.2210/pdb2JL4/pdb; DOI:10.2210/pdb2V6K/pdb; UniProtKB:Q8NLC1; Exact source hashes and edge-specific locators; original database/API objects, indexed primary text and abstract-only reading scopes are preserved in the source manifest and receipts. | supports | Exact deposited U2 NagI/NagL/NagK and NyZ101 BagL sequences match the selected UniProt entries. Four native genes have reciprocal gene/product evidence. U2 NagR matches AAG13636.1 exactly. One new reciprocal mapping identifies the ATCC 13032 Cgl3021 protein without assigning an exact tag extension. NagI recombinant initiation and Methods/figure host discrepancies remain unresolved. |
| primary | MetaCyc:PWY-6223; MetaCyc:GENTISATE-12-DIOXYGENASE-RXN; RHEA:18238; MetaCyc:MALEYLPYRUVATE-ISOMERASE-RXN; RHEA:17394; MetaCyc:RXN-10445; RHEA:26169; UniProtKB:O86041; UniProtKB:O86043; UniProtKB:O86042; PMID:11133965; PMID:22636771; PMID:16481315; MetaCyc:ENZRXN-16404; UniProtKB:H6TG59; RHEA:18237; RHEA:17393; RHEA:26168; PMID:13129957; PMID:17428791; PMID:18824004; MetaCyc:G-11272; MetaCyc:MONOMER-14769; MetaCyc:G-11273; MetaCyc:MONOMER-14770; MetaCyc:G-11274; MetaCyc:MONOMER-14771; MetaCyc:G18NG-12642; MetaCyc:G18NG-12642-MONOMER; UniProtKB:Q9EXL7; DOI:10.2210/pdb2JL4/pdb; DOI:10.2210/pdb2V6K/pdb; UniProtKB:Q8NLC1; Exact source hashes and edge-specific locators; original database/API objects, indexed primary text and abstract-only reading scopes are preserved in the source manifest and receipts. | supports | U2 cloning and crude-extract experiments support all three core catalytic assignments. Purified tagged Cgl and BagL preparations support distinct thiol-dependent alternatives and assay-specific metal effects. NagR regulation combines native U2 cotranscription with a heterologous PaW340 promoter reporter; no direct promoter or inducer binding is asserted. RCSB entity/assembly records support later NagL dimer constructs with K/AK extensions; Cgl is monomeric and BagL dimerization is a mass-based inference. |
| boundaries | MetaCyc:PWY-6223; MetaCyc:GENTISATE-12-DIOXYGENASE-RXN; RHEA:18238; MetaCyc:MALEYLPYRUVATE-ISOMERASE-RXN; RHEA:17394; MetaCyc:RXN-10445; RHEA:26169; UniProtKB:O86041; UniProtKB:O86043; UniProtKB:O86042; PMID:11133965; PMID:22636771; PMID:16481315; MetaCyc:ENZRXN-16404; UniProtKB:H6TG59; RHEA:18237; RHEA:17393; RHEA:26168; PMID:13129957; PMID:17428791; PMID:18824004; MetaCyc:G-11272; MetaCyc:MONOMER-14769; MetaCyc:G-11273; MetaCyc:MONOMER-14770; MetaCyc:G-11274; MetaCyc:MONOMER-14771; MetaCyc:G18NG-12642; MetaCyc:G18NG-12642-MONOMER; UniProtKB:Q9EXL7; DOI:10.2210/pdb2JL4/pdb; DOI:10.2210/pdb2V6K/pdb; UniProtKB:Q8NLC1; Exact source hashes and edge-specific locators; original database/API objects, indexed primary text and abstract-only reading scopes are preserved in the source manifest and receipts. | supports | Original primary PDF bytes and figure pixels were unavailable in this session. Selected original database/sequence objects and bounded publisher/PMC indexed scientific text were inspected. Evidence remains distinguished from physiological occupancy, cellular flux and elementary reaction mechanisms. The 2012 BagL late Results were only partly recovered. NagK metal annotations remain by similarity; physiological thiol choice and native metal occupancy are not established. Cgl zinc/nickel fluorescence and proposed catalytic intermediates are not treated as direct native occupancy or observed intermediate steps. |
| projection | data/pathways/gentisate-degradation-i.yaml; pages/records/MetaCyc_PWY-6223.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 42 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/gentisate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Original primary PDF bytes and figure pixels were unavailable in this session. Selected original database/sequence objects and bounded publisher/PMC indexed scientific text were inspected. Evidence remains distinguished from physiological occupancy, cellular flux and elementary reaction mechanisms. The 2012 BagL late Results were only partly recovered. NagK metal annotations remain by similarity; physiological thiol choice and native metal occupancy are not established. Cgl zinc/nickel fluorescence and proposed catalytic intermediates are not treated as direct native occupancy or observed intermediate steps.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 66 edges contain six independently balanced reactions, 22 material roles and four exact intermediate connections. All 59 baseline edges retain dispositions. Four gene/product edges and three NagR operon-level regulation edges are added, along with one reciprocal Cgl protein mapping. Experimental constructs, inferred assembly/cofactor assignments and source-access limits remain explicit; KT2440 measurements are not transferred to strain U.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T173902Z-gentisate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Bacterial gentisate degradation I
started_at: '2026-12-12T16:53:33Z'
finished_at: '2026-12-12T17:39:02Z'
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
summary: 42 evidence-scoped edges retain exact chemical identities and strain-specific
  experimental support.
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
  - path: data/pathways/gentisate-degradation-i.yaml
    sha256: b9737e7cfe3898cddea079b19808695ba54e3c3aa9cdf06f9daeab1c46424993
    role: target
  - path: research/causal_graphs/2026-12-10/gentisate-bacteria-sources.json
    sha256: ab899dc88861d41e354817007c81dae263539c828de1f86282c39f431d3b9d3a
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-eighth-batch-authority-additions.json
    sha256: a7585f7119cc8a57b7d433cd135ce99d5323c8e4ea351f024a07ed4ce937f429
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6223
  path: data/pathways/gentisate-degradation-i.yaml
  label: gentisate degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/gentisate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6223
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6223
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6223
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6223
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6223
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6223
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2703.04s (0:45:03) ===========
  target_ids:
  - MetaCyc:PWY-6223
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6223
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6223
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: One reciprocal Cgl protein mapping added; no baseline mapping objects existed
    in these records. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-6223
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch78/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch78/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 42 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6223
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6223
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6223; MetaCyc:GENTISATE-12-DIOXYGENASE-RXN; RHEA:18238; MetaCyc:MALEYLPYRUVATE-ISOMERASE-RXN;
    RHEA:17394; MetaCyc:RXN-10445; RHEA:26169; UniProtKB:O86041; UniProtKB:O86043;
    UniProtKB:O86042; PMID:11133965; PMID:22636771; PMID:16481315; MetaCyc:ENZRXN-16404;
    UniProtKB:H6TG59; RHEA:18237; RHEA:17393; RHEA:26168; PMID:13129957; PMID:17428791;
    PMID:18824004; MetaCyc:G-11272; MetaCyc:MONOMER-14769; MetaCyc:G-11273; MetaCyc:MONOMER-14770;
    MetaCyc:G-11274; MetaCyc:MONOMER-14771; MetaCyc:G18NG-12642; MetaCyc:G18NG-12642-MONOMER;
    UniProtKB:Q9EXL7; DOI:10.2210/pdb2JL4/pdb; DOI:10.2210/pdb2V6K/pdb; UniProtKB:Q8NLC1
  locator: Exact source hashes and edge-specific locators; original database/API objects,
    indexed primary text and abstract-only reading scopes are preserved in the source
    manifest and receipts.
  summary: Three selected Rhea families give eleven material roles, independently
    balanced by elements and ionic charge. Cis/trans InChI distinguishes maleylpyruvate
    from fumarylpyruvate; exact native mycothiol identity is verified. Two exact shared
    intermediates connect the reactions. Cofactor alternatives are not promoted to
    net consumed reactants.
  accessed_at: '2026-12-12T17:39:02Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-6223; MetaCyc:GENTISATE-12-DIOXYGENASE-RXN; RHEA:18238; MetaCyc:MALEYLPYRUVATE-ISOMERASE-RXN;
    RHEA:17394; MetaCyc:RXN-10445; RHEA:26169; UniProtKB:O86041; UniProtKB:O86043;
    UniProtKB:O86042; PMID:11133965; PMID:22636771; PMID:16481315; MetaCyc:ENZRXN-16404;
    UniProtKB:H6TG59; RHEA:18237; RHEA:17393; RHEA:26168; PMID:13129957; PMID:17428791;
    PMID:18824004; MetaCyc:G-11272; MetaCyc:MONOMER-14769; MetaCyc:G-11273; MetaCyc:MONOMER-14770;
    MetaCyc:G-11274; MetaCyc:MONOMER-14771; MetaCyc:G18NG-12642; MetaCyc:G18NG-12642-MONOMER;
    UniProtKB:Q9EXL7; DOI:10.2210/pdb2JL4/pdb; DOI:10.2210/pdb2V6K/pdb; UniProtKB:Q8NLC1
  locator: Exact source hashes and edge-specific locators; original database/API objects,
    indexed primary text and abstract-only reading scopes are preserved in the source
    manifest and receipts.
  summary: Exact deposited U2 NagI/NagL/NagK and NyZ101 BagL sequences match the selected
    UniProt entries. Four native genes have reciprocal gene/product evidence. U2 NagR
    matches AAG13636.1 exactly. One new reciprocal mapping identifies the ATCC 13032
    Cgl3021 protein without assigning an exact tag extension. NagI recombinant initiation
    and Methods/figure host discrepancies remain unresolved.
  accessed_at: '2026-12-12T17:39:02Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-6223; MetaCyc:GENTISATE-12-DIOXYGENASE-RXN; RHEA:18238; MetaCyc:MALEYLPYRUVATE-ISOMERASE-RXN;
    RHEA:17394; MetaCyc:RXN-10445; RHEA:26169; UniProtKB:O86041; UniProtKB:O86043;
    UniProtKB:O86042; PMID:11133965; PMID:22636771; PMID:16481315; MetaCyc:ENZRXN-16404;
    UniProtKB:H6TG59; RHEA:18237; RHEA:17393; RHEA:26168; PMID:13129957; PMID:17428791;
    PMID:18824004; MetaCyc:G-11272; MetaCyc:MONOMER-14769; MetaCyc:G-11273; MetaCyc:MONOMER-14770;
    MetaCyc:G-11274; MetaCyc:MONOMER-14771; MetaCyc:G18NG-12642; MetaCyc:G18NG-12642-MONOMER;
    UniProtKB:Q9EXL7; DOI:10.2210/pdb2JL4/pdb; DOI:10.2210/pdb2V6K/pdb; UniProtKB:Q8NLC1
  locator: Exact source hashes and edge-specific locators; original database/API objects,
    indexed primary text and abstract-only reading scopes are preserved in the source
    manifest and receipts.
  summary: U2 cloning and crude-extract experiments support all three core catalytic
    assignments. Purified tagged Cgl and BagL preparations support distinct thiol-dependent
    alternatives and assay-specific metal effects. NagR regulation combines native
    U2 cotranscription with a heterologous PaW340 promoter reporter; no direct promoter
    or inducer binding is asserted. RCSB entity/assembly records support later NagL
    dimer constructs with K/AK extensions; Cgl is monomeric and BagL dimerization
    is a mass-based inference.
  accessed_at: '2026-12-12T17:39:02Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-6223; MetaCyc:GENTISATE-12-DIOXYGENASE-RXN; RHEA:18238; MetaCyc:MALEYLPYRUVATE-ISOMERASE-RXN;
    RHEA:17394; MetaCyc:RXN-10445; RHEA:26169; UniProtKB:O86041; UniProtKB:O86043;
    UniProtKB:O86042; PMID:11133965; PMID:22636771; PMID:16481315; MetaCyc:ENZRXN-16404;
    UniProtKB:H6TG59; RHEA:18237; RHEA:17393; RHEA:26168; PMID:13129957; PMID:17428791;
    PMID:18824004; MetaCyc:G-11272; MetaCyc:MONOMER-14769; MetaCyc:G-11273; MetaCyc:MONOMER-14770;
    MetaCyc:G-11274; MetaCyc:MONOMER-14771; MetaCyc:G18NG-12642; MetaCyc:G18NG-12642-MONOMER;
    UniProtKB:Q9EXL7; DOI:10.2210/pdb2JL4/pdb; DOI:10.2210/pdb2V6K/pdb; UniProtKB:Q8NLC1
  locator: Exact source hashes and edge-specific locators; original database/API objects,
    indexed primary text and abstract-only reading scopes are preserved in the source
    manifest and receipts.
  summary: Original primary PDF bytes and figure pixels were unavailable in this session.
    Selected original database/sequence objects and bounded publisher/PMC indexed
    scientific text were inspected. Evidence remains distinguished from physiological
    occupancy, cellular flux and elementary reaction mechanisms. The 2012 BagL late
    Results were only partly recovered. NagK metal annotations remain by similarity;
    physiological thiol choice and native metal occupancy are not established. Cgl
    zinc/nickel fluorescence and proposed catalytic intermediates are not treated
    as direct native occupancy or observed intermediate steps.
  accessed_at: '2026-12-12T17:39:02Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/gentisate-degradation-i.yaml; pages/records/MetaCyc_PWY-6223.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T17:39:02Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 42 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/gentisate-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T17:39:02Z'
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
  summary: Exact deposited U2 NagI/NagL/NagK and NyZ101 BagL sequences match the selected
    UniProt entries. Four native genes have reciprocal gene/product evidence. U2 NagR
    matches AAG13636.1 exactly. One new reciprocal mapping identifies the ATCC 13032
    Cgl3021 protein without assigning an exact tag extension. NagI recombinant initiation
    and Methods/figure host discrepancies remain unresolved.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6223
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three selected Rhea families give eleven material roles, independently
    balanced by elements and ionic charge. Cis/trans InChI distinguishes maleylpyruvate
    from fumarylpyruvate; exact native mycothiol identity is verified. Two exact shared
    intermediates connect the reactions. Cofactor alternatives are not promoted to
    net consumed reactants.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6223
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: U2 cloning and crude-extract experiments support all three core catalytic
    assignments. Purified tagged Cgl and BagL preparations support distinct thiol-dependent
    alternatives and assay-specific metal effects. NagR regulation combines native
    U2 cotranscription with a heterologous PaW340 promoter reporter; no direct promoter
    or inducer binding is asserted. RCSB entity/assembly records support later NagL
    dimer constructs with K/AK extensions; Cgl is monomeric and BagL dimerization
    is a mass-based inference.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6223
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 35 baseline edges retain dispositions. Four encoding and three NagR
    regulatory edges yield 42. The complete baseline, all changed draft values and
    six primary scientific-text representations were read within recorded bounds.
    Source identity, material chemistry, construct context and primary/database distinctions
    remain traceable.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Exact deposited U2 NagI/NagL/NagK and NyZ101 BagL sequences match the selected
      UniProt entries. Four native genes have reciprocal gene/product evidence. U2
      NagR matches AAG13636.1 exactly. One new reciprocal mapping identifies the ATCC
      13032 Cgl3021 protein without assigning an exact tag extension. NagI recombinant
      initiation and Methods/figure host discrepancies remain unresolved.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three selected Rhea families give eleven material roles, independently
      balanced by elements and ionic charge. Cis/trans InChI distinguishes maleylpyruvate
      from fumarylpyruvate; exact native mycothiol identity is verified. Two exact
      shared intermediates connect the reactions. Cofactor alternatives are not promoted
      to net consumed reactants.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 35 baseline edges retain dispositions. Four encoding and three NagR
      regulatory edges yield 42. The complete baseline, all changed draft values and
      six primary scientific-text representations were read within recorded bounds.
      Source identity, material chemistry, construct context and primary/database
      distinctions remain traceable.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database/API objects, indexed primary text, abstracts and inferred
      annotations retain their distinct scopes; original primary figure pixels were
      not available.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6223
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Original primary PDF bytes and figure pixels were unavailable in this session.
    Selected original database/sequence objects and bounded publisher/PMC indexed
    scientific text were inspected. Evidence remains distinguished from physiological
    occupancy, cellular flux and elementary reaction mechanisms. The 2012 BagL late
    Results were only partly recovered. NagK metal annotations remain by similarity;
    physiological thiol choice and native metal occupancy are not established. Cgl
    zinc/nickel fluorescence and proposed catalytic intermediates are not treated
    as direct native occupancy or observed intermediate steps.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6223
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6223
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Original primary PDF bytes and figure pixels were unavailable in this session. Selected
  original database/sequence objects and bounded publisher/PMC indexed scientific
  text were inspected. Evidence remains distinguished from physiological occupancy,
  cellular flux and elementary reaction mechanisms. The 2012 BagL late Results were
  only partly recovered. NagK metal annotations remain by similarity; physiological
  thiol choice and native metal occupancy are not established. Cgl zinc/nickel fluorescence
  and proposed catalytic intermediates are not treated as direct native occupancy
  or observed intermediate steps.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 66 edges contain six
  independently balanced reactions, 22 material roles and four exact intermediate
  connections. All 59 baseline edges retain dispositions. Four gene/product edges
  and three NagR operon-level regulation edges are added, along with one reciprocal
  Cgl protein mapping. Experimental constructs, inferred assembly/cofactor assignments
  and source-access limits remain explicit; KT2440 measurements are not transferred
  to strain U.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
