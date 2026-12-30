# Scientific self-review of staphyloferrin B biosynthesis

- Review: 20261213T160835Z-staphyloferrin-b-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T15:22:08Z
- Finished UTC: 2026-12-13T16:08:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

73 source-scoped microbial pathway edges retain verified chemistry and distinguish native proteins, experimental constructs and conditional effects.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-8008 | data/pathways/staphyloferrin-b-biosynthesis.yaml | maintained | staphyloferrin B biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-8008 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-8008 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-8008 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-8008 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-8008 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-8008 | ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) =========== |
| just lint | passed | True | MetaCyc:PWY-8008 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-8008 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-8008 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch92/kgx | passed | True | MetaCyc:PWY-8008 | All 73 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-8008 | No whitespace errors. |

## Scientific And Domain Assessments

### Source protein and construct identity

identity: supported. Targets: MetaCyc:PWY-8008.

Seven Newman native sequences match their selected NCTC 8325 counterparts exactly, without equating strains or engineered preparations. SbnI initiation, tag removal, truncation and active-site variants are qualified; SbnA tag removal and variants remain separate. The 2009 SbnE/H/F/C preparations retain His6 tags. The reported 592-aa SbnF differs in length from the selected 616-aa native product, so exact construct correspondence is unresolved. S. pseudintermedius structures remain distinct from S. aureus biochemistry.

### Balanced chemistry and intermediate connections

graph: supported. Targets: MetaCyc:PWY-8008.

Seven selected directed Rhea equations balance by elements and charge. Forty reaction coefficients, two source-defined dimer counts and eight exact shared-intermediate handoffs are verified. The five ATP per formal product total is a pathway calculation. Linear dianionic CHEBI:136993 is distinguished from the neutral cyclic hemiaminal and synthetic equilibrating epimers documented in the 2015 original supplement.

### Experimental catalysis and conditional inhibition

evidence: supported. Targets: MetaCyc:PWY-8008.

Direct primary main texts support SbnI serine kinase and SbnA substrate chemistry, PLP and competitive cysteine inhibition. The latter has wild-type Ki 91±16 micromolar under specified in-vitro conditions. Publisher-extracted 2009 reconstitution supports the SbnE/H/F/C sequence. SbnB forward chemistry is supported by the 2014 indexed abstract, while reverse and dimer details are explicitly native annotations. RN6390 transcriptional phenotypes and heme-sensitive DNA binding do not imply strong kinase inhibition or prove cellular oxidative-stress feedback.

### Bidirectional source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-8008.

All 72 baseline edges retain reviewed dispositions; one assay-scoped cysteine inhibition edge produces 73. Three unrecovered thesis assertions were removed from active evidence with immutable historical provenance retained. Ten paired pathway equations and exact source-protein correspondence were replayed. Full selected scientific main texts, bounded PDF/supplement pages, all changed values and the complete baseline were read.

### Remaining experimental and access limits

evidence: unknown. Targets: MetaCyc:PWY-8008.

The 2014 full SbnAB paper and author thesis were not recovered. SbnB reverse-reaction and dimer support therefore remains source-attributed curation. The SbnF construct sequence is unresolved. Cysteine oxidative-stress feedback and heme-mediated cellular regulation remain proposed. Formal linear product, cyclic epimers, free ionic forms and receptor/assay contexts are distinguished. The 2009 publisher source is a derived web extraction; figure pixels were not inspected.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-8008.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:ENZRXN-26580; MetaCyc:ENZRXN-26574; MetaCyc:ENZRXN-26576; MetaCyc:ENZRXN-26577; MetaCyc:PWY-8008; MetaCyc:CPLX-9312; MetaCyc:CPLX-9313; MetaCyc:G1I0R-77-MONOMER; MetaCyc:G1I0R-70-MONOMER; MetaCyc:RXN-19819; MetaCyc:RXN-18395; MetaCyc:RXN-18393; MetaCyc:RXN-19820; MetaCyc:RXN-19821; MetaCyc:RXN-19822; MetaCyc:RXN-19823; MetaCyc:CPD-21431; MetaCyc:CPD-21432; MetaCyc:CPD-21433; MetaCyc:CPD-12590; NCBIProtein:BAF66340.1; UniProtKB:Q2G1M5; NCBIProtein:BAF66332.1; UniProtKB:Q2G1N3; NCBIProtein:BAF66333.1; UniProtKB:Q2G1N2; NCBIProtein:BAF66336.1; UniProtKB:Q2G1M9; NCBIProtein:BAF66339.1; UniProtKB:Q2G1M6; NCBIProtein:BAF66337.1; UniProtKB:Q2G1M8; NCBIProtein:BAF66334.1; UniProtKB:Q2G1N1; KEGG:M00875; RHEA:59113; RHEA:52385; RHEA:51929; RHEA:59125; RHEA:59121; RHEA:59129; RHEA:59133; CHEBI:136993; PMID:29483190; PMID:26794841; PMID:21906287; PMID:19775248; PMID:24485762; PMID:26030732; DOI:10.1021/jacs.5b04557.s001; PubChem:122234488; EC:6.3.2.56; PMID:26534960; PMID:31197035; CHEBI:35235; rhea-replay.json; chemical-selected-statements.json; native-source-index.json; source-specific reading receipts | supports | Seven selected directed Rhea equations balance by elements and charge. Forty reaction coefficients, two source-defined dimer counts and eight exact shared-intermediate handoffs are verified. The five ATP per formal product total is a pathway calculation. Linear dianionic CHEBI:136993 is distinguished from the neutral cyclic hemiaminal and synthetic equilibrating epimers documented in the 2015 original supplement. |
| identity | MetaCyc:ENZRXN-26580; MetaCyc:ENZRXN-26574; MetaCyc:ENZRXN-26576; MetaCyc:ENZRXN-26577; MetaCyc:PWY-8008; MetaCyc:CPLX-9312; MetaCyc:CPLX-9313; MetaCyc:G1I0R-77-MONOMER; MetaCyc:G1I0R-70-MONOMER; MetaCyc:RXN-19819; MetaCyc:RXN-18395; MetaCyc:RXN-18393; MetaCyc:RXN-19820; MetaCyc:RXN-19821; MetaCyc:RXN-19822; MetaCyc:RXN-19823; MetaCyc:CPD-21431; MetaCyc:CPD-21432; MetaCyc:CPD-21433; MetaCyc:CPD-12590; NCBIProtein:BAF66340.1; UniProtKB:Q2G1M5; NCBIProtein:BAF66332.1; UniProtKB:Q2G1N3; NCBIProtein:BAF66333.1; UniProtKB:Q2G1N2; NCBIProtein:BAF66336.1; UniProtKB:Q2G1M9; NCBIProtein:BAF66339.1; UniProtKB:Q2G1M6; NCBIProtein:BAF66337.1; UniProtKB:Q2G1M8; NCBIProtein:BAF66334.1; UniProtKB:Q2G1N1; KEGG:M00875; RHEA:59113; RHEA:52385; RHEA:51929; RHEA:59125; RHEA:59121; RHEA:59129; RHEA:59133; CHEBI:136993; PMID:29483190; PMID:26794841; PMID:21906287; PMID:19775248; PMID:24485762; PMID:26030732; DOI:10.1021/jacs.5b04557.s001; PubChem:122234488; EC:6.3.2.56; PMID:26534960; PMID:31197035; CHEBI:35235; protein-identity-replay.json; protein-reading-receipt.json; draft-reading-receipt.json | supports | Seven Newman native sequences match their selected NCTC 8325 counterparts exactly, without equating strains or engineered preparations. SbnI initiation, tag removal, truncation and active-site variants are qualified; SbnA tag removal and variants remain separate. The 2009 SbnE/H/F/C preparations retain His6 tags. The reported 592-aa SbnF differs in length from the selected 616-aa native product, so exact construct correspondence is unresolved. S. pseudintermedius structures remain distinct from S. aureus biochemistry. |
| primary | MetaCyc:ENZRXN-26580; MetaCyc:ENZRXN-26574; MetaCyc:ENZRXN-26576; MetaCyc:ENZRXN-26577; MetaCyc:PWY-8008; MetaCyc:CPLX-9312; MetaCyc:CPLX-9313; MetaCyc:G1I0R-77-MONOMER; MetaCyc:G1I0R-70-MONOMER; MetaCyc:RXN-19819; MetaCyc:RXN-18395; MetaCyc:RXN-18393; MetaCyc:RXN-19820; MetaCyc:RXN-19821; MetaCyc:RXN-19822; MetaCyc:RXN-19823; MetaCyc:CPD-21431; MetaCyc:CPD-21432; MetaCyc:CPD-21433; MetaCyc:CPD-12590; NCBIProtein:BAF66340.1; UniProtKB:Q2G1M5; NCBIProtein:BAF66332.1; UniProtKB:Q2G1N3; NCBIProtein:BAF66333.1; UniProtKB:Q2G1N2; NCBIProtein:BAF66336.1; UniProtKB:Q2G1M9; NCBIProtein:BAF66339.1; UniProtKB:Q2G1M6; NCBIProtein:BAF66337.1; UniProtKB:Q2G1M8; NCBIProtein:BAF66334.1; UniProtKB:Q2G1N1; KEGG:M00875; RHEA:59113; RHEA:52385; RHEA:51929; RHEA:59125; RHEA:59121; RHEA:59129; RHEA:59133; CHEBI:136993; PMID:29483190; PMID:26794841; PMID:21906287; PMID:19775248; PMID:24485762; PMID:26030732; DOI:10.1021/jacs.5b04557.s001; PubChem:122234488; EC:6.3.2.56; PMID:26534960; PMID:31197035; CHEBI:35235; Primary-specific main-text, PDF, web and supplement reading receipts; primary-abstract-reading-receipt.json | supports | Direct primary main texts support SbnI serine kinase and SbnA substrate chemistry, PLP and competitive cysteine inhibition. The latter has wild-type Ki 91±16 micromolar under specified in-vitro conditions. Publisher-extracted 2009 reconstitution supports the SbnE/H/F/C sequence. SbnB forward chemistry is supported by the 2014 indexed abstract, while reverse and dimer details are explicitly native annotations. RN6390 transcriptional phenotypes and heme-sensitive DNA binding do not imply strong kinase inhibition or prove cellular oxidative-stress feedback. |
| boundaries | MetaCyc:ENZRXN-26580; MetaCyc:ENZRXN-26574; MetaCyc:ENZRXN-26576; MetaCyc:ENZRXN-26577; MetaCyc:PWY-8008; MetaCyc:CPLX-9312; MetaCyc:CPLX-9313; MetaCyc:G1I0R-77-MONOMER; MetaCyc:G1I0R-70-MONOMER; MetaCyc:RXN-19819; MetaCyc:RXN-18395; MetaCyc:RXN-18393; MetaCyc:RXN-19820; MetaCyc:RXN-19821; MetaCyc:RXN-19822; MetaCyc:RXN-19823; MetaCyc:CPD-21431; MetaCyc:CPD-21432; MetaCyc:CPD-21433; MetaCyc:CPD-12590; NCBIProtein:BAF66340.1; UniProtKB:Q2G1M5; NCBIProtein:BAF66332.1; UniProtKB:Q2G1N3; NCBIProtein:BAF66333.1; UniProtKB:Q2G1N2; NCBIProtein:BAF66336.1; UniProtKB:Q2G1M9; NCBIProtein:BAF66339.1; UniProtKB:Q2G1M6; NCBIProtein:BAF66337.1; UniProtKB:Q2G1M8; NCBIProtein:BAF66334.1; UniProtKB:Q2G1N1; KEGG:M00875; RHEA:59113; RHEA:52385; RHEA:51929; RHEA:59125; RHEA:59121; RHEA:59129; RHEA:59133; CHEBI:136993; PMID:29483190; PMID:26794841; PMID:21906287; PMID:19775248; PMID:24485762; PMID:26030732; DOI:10.1021/jacs.5b04557.s001; PubChem:122234488; EC:6.3.2.56; PMID:26534960; PMID:31197035; CHEBI:35235; historical-source-gaps.json; bounded source recovery and reading receipts | supports | The 2014 full SbnAB paper and author thesis were not recovered. SbnB reverse-reaction and dimer support therefore remains source-attributed curation. The SbnF construct sequence is unresolved. Cysteine oxidative-stress feedback and heme-mediated cellular regulation remain proposed. Formal linear product, cyclic epimers, free ionic forms and receptor/assay contexts are distinguished. The 2009 publisher source is a derived web extraction; figure pixels were not inspected. |
| projection | data/pathways/staphyloferrin-b-biosynthesis.yaml; pages/records/MetaCyc_PWY-8008.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 73 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/staphyloferrin-b-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2014 full article and thesis were not recovered; SbnB reverse-reaction and dimer details remain curated-source assertions.
- SbnF exact engineered sequence correspondence remains unresolved; functional participation does not imply native monomer sufficiency.
- Cysteine inhibition is demonstrated in vitro; oxidative-stress feedback and heme-mediated intracellular source switching remain models.
- Linear Rhea product, neutral cyclic supplement/PubChem form, selected ionic states and intermediate stereochemistry remain distinguished.
- The 2014 full SbnAB paper and author thesis were not recovered. SbnB reverse-reaction and dimer support therefore remains source-attributed curation. The SbnF construct sequence is unresolved. Cysteine oxidative-stress feedback and heme-mediated cellular regulation remain proposed. Formal linear product, cyclic epimers, free ionic forms and receptor/assay contexts are distinguished. The 2009 publisher source is a derived web extraction; figure pixels were not inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 104 edges retain local endpoints and traceable evidence. Fifty-six material coefficients, ten balanced equations, two dimer counts and ten shared-intermediate connections were independently checked. The obsolete automatic SfaC PLP assertion and unrecovered thesis evidence were replaced with explicitly bounded support. New SbnA cysteine inhibition is restricted to the measured recombinant preparation. Native sequence identity, engineered constructs, conditional regulation and linear/cyclic chemical forms remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T160835Z-staphyloferrin-b-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of staphyloferrin B biosynthesis
started_at: '2026-12-13T15:22:08Z'
finished_at: '2026-12-13T16:08:35Z'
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
summary: 73 source-scoped microbial pathway edges retain verified chemistry and distinguish
  native proteins, experimental constructs and conditional effects.
source:
  git_revision: d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2bc418432f0af6454951ba766f7ec53bc454ca66a9e3177f69a0823f9ddffcec
    role: context
  - path: data/pathways/staphyloferrin-b-biosynthesis.yaml
    sha256: 5619d1b4c8765a16de7b7d68b3b9b668cb0332759c0cca7811ca4b2a8b08d570
    role: target
  - path: research/causal_graphs/2026-12-10/ninety-second-batch-authority-additions.json
    sha256: 0ad3fed58891effd510f6697b4dc78c423a0c1e97ba442e5b78a9b3be302c417
    role: context
  - path: research/causal_graphs/2026-12-10/staphyloferrin-b-sources.json
    sha256: 07152103b9078f5e277b512e5732f27a98b7fb3714b105eb6639ab7a8ccf54d2
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-8008
  path: data/pathways/staphyloferrin-b-biosynthesis.yaml
  label: staphyloferrin B biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/staphyloferrin-b-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-8008
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8008
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8008
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8008
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8008
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-8008
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) ===========
  target_ids:
  - MetaCyc:PWY-8008
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-8008
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-8008
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-8008
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch92/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch92/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 73 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-8008
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-8008
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:ENZRXN-26580; MetaCyc:ENZRXN-26574; MetaCyc:ENZRXN-26576; MetaCyc:ENZRXN-26577;
    MetaCyc:PWY-8008; MetaCyc:CPLX-9312; MetaCyc:CPLX-9313; MetaCyc:G1I0R-77-MONOMER;
    MetaCyc:G1I0R-70-MONOMER; MetaCyc:RXN-19819; MetaCyc:RXN-18395; MetaCyc:RXN-18393;
    MetaCyc:RXN-19820; MetaCyc:RXN-19821; MetaCyc:RXN-19822; MetaCyc:RXN-19823; MetaCyc:CPD-21431;
    MetaCyc:CPD-21432; MetaCyc:CPD-21433; MetaCyc:CPD-12590; NCBIProtein:BAF66340.1;
    UniProtKB:Q2G1M5; NCBIProtein:BAF66332.1; UniProtKB:Q2G1N3; NCBIProtein:BAF66333.1;
    UniProtKB:Q2G1N2; NCBIProtein:BAF66336.1; UniProtKB:Q2G1M9; NCBIProtein:BAF66339.1;
    UniProtKB:Q2G1M6; NCBIProtein:BAF66337.1; UniProtKB:Q2G1M8; NCBIProtein:BAF66334.1;
    UniProtKB:Q2G1N1; KEGG:M00875; RHEA:59113; RHEA:52385; RHEA:51929; RHEA:59125;
    RHEA:59121; RHEA:59129; RHEA:59133; CHEBI:136993; PMID:29483190; PMID:26794841;
    PMID:21906287; PMID:19775248; PMID:24485762; PMID:26030732; DOI:10.1021/jacs.5b04557.s001;
    PubChem:122234488; EC:6.3.2.56; PMID:26534960; PMID:31197035; CHEBI:35235
  locator: rhea-replay.json; chemical-selected-statements.json; native-source-index.json;
    source-specific reading receipts
  summary: Seven selected directed Rhea equations balance by elements and charge.
    Forty reaction coefficients, two source-defined dimer counts and eight exact shared-intermediate
    handoffs are verified. The five ATP per formal product total is a pathway calculation.
    Linear dianionic CHEBI:136993 is distinguished from the neutral cyclic hemiaminal
    and synthetic equilibrating epimers documented in the 2015 original supplement.
  accessed_at: '2026-12-13T16:08:35Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: MetaCyc:ENZRXN-26580; MetaCyc:ENZRXN-26574; MetaCyc:ENZRXN-26576; MetaCyc:ENZRXN-26577;
    MetaCyc:PWY-8008; MetaCyc:CPLX-9312; MetaCyc:CPLX-9313; MetaCyc:G1I0R-77-MONOMER;
    MetaCyc:G1I0R-70-MONOMER; MetaCyc:RXN-19819; MetaCyc:RXN-18395; MetaCyc:RXN-18393;
    MetaCyc:RXN-19820; MetaCyc:RXN-19821; MetaCyc:RXN-19822; MetaCyc:RXN-19823; MetaCyc:CPD-21431;
    MetaCyc:CPD-21432; MetaCyc:CPD-21433; MetaCyc:CPD-12590; NCBIProtein:BAF66340.1;
    UniProtKB:Q2G1M5; NCBIProtein:BAF66332.1; UniProtKB:Q2G1N3; NCBIProtein:BAF66333.1;
    UniProtKB:Q2G1N2; NCBIProtein:BAF66336.1; UniProtKB:Q2G1M9; NCBIProtein:BAF66339.1;
    UniProtKB:Q2G1M6; NCBIProtein:BAF66337.1; UniProtKB:Q2G1M8; NCBIProtein:BAF66334.1;
    UniProtKB:Q2G1N1; KEGG:M00875; RHEA:59113; RHEA:52385; RHEA:51929; RHEA:59125;
    RHEA:59121; RHEA:59129; RHEA:59133; CHEBI:136993; PMID:29483190; PMID:26794841;
    PMID:21906287; PMID:19775248; PMID:24485762; PMID:26030732; DOI:10.1021/jacs.5b04557.s001;
    PubChem:122234488; EC:6.3.2.56; PMID:26534960; PMID:31197035; CHEBI:35235
  locator: protein-identity-replay.json; protein-reading-receipt.json; draft-reading-receipt.json
  summary: Seven Newman native sequences match their selected NCTC 8325 counterparts
    exactly, without equating strains or engineered preparations. SbnI initiation,
    tag removal, truncation and active-site variants are qualified; SbnA tag removal
    and variants remain separate. The 2009 SbnE/H/F/C preparations retain His6 tags.
    The reported 592-aa SbnF differs in length from the selected 616-aa native product,
    so exact construct correspondence is unresolved. S. pseudintermedius structures
    remain distinct from S. aureus biochemistry.
  accessed_at: '2026-12-13T16:08:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:ENZRXN-26580; MetaCyc:ENZRXN-26574; MetaCyc:ENZRXN-26576; MetaCyc:ENZRXN-26577;
    MetaCyc:PWY-8008; MetaCyc:CPLX-9312; MetaCyc:CPLX-9313; MetaCyc:G1I0R-77-MONOMER;
    MetaCyc:G1I0R-70-MONOMER; MetaCyc:RXN-19819; MetaCyc:RXN-18395; MetaCyc:RXN-18393;
    MetaCyc:RXN-19820; MetaCyc:RXN-19821; MetaCyc:RXN-19822; MetaCyc:RXN-19823; MetaCyc:CPD-21431;
    MetaCyc:CPD-21432; MetaCyc:CPD-21433; MetaCyc:CPD-12590; NCBIProtein:BAF66340.1;
    UniProtKB:Q2G1M5; NCBIProtein:BAF66332.1; UniProtKB:Q2G1N3; NCBIProtein:BAF66333.1;
    UniProtKB:Q2G1N2; NCBIProtein:BAF66336.1; UniProtKB:Q2G1M9; NCBIProtein:BAF66339.1;
    UniProtKB:Q2G1M6; NCBIProtein:BAF66337.1; UniProtKB:Q2G1M8; NCBIProtein:BAF66334.1;
    UniProtKB:Q2G1N1; KEGG:M00875; RHEA:59113; RHEA:52385; RHEA:51929; RHEA:59125;
    RHEA:59121; RHEA:59129; RHEA:59133; CHEBI:136993; PMID:29483190; PMID:26794841;
    PMID:21906287; PMID:19775248; PMID:24485762; PMID:26030732; DOI:10.1021/jacs.5b04557.s001;
    PubChem:122234488; EC:6.3.2.56; PMID:26534960; PMID:31197035; CHEBI:35235
  locator: Primary-specific main-text, PDF, web and supplement reading receipts; primary-abstract-reading-receipt.json
  summary: Direct primary main texts support SbnI serine kinase and SbnA substrate
    chemistry, PLP and competitive cysteine inhibition. The latter has wild-type Ki
    91±16 micromolar under specified in-vitro conditions. Publisher-extracted 2009
    reconstitution supports the SbnE/H/F/C sequence. SbnB forward chemistry is supported
    by the 2014 indexed abstract, while reverse and dimer details are explicitly native
    annotations. RN6390 transcriptional phenotypes and heme-sensitive DNA binding
    do not imply strong kinase inhibition or prove cellular oxidative-stress feedback.
  accessed_at: '2026-12-13T16:08:35Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: MetaCyc:ENZRXN-26580; MetaCyc:ENZRXN-26574; MetaCyc:ENZRXN-26576; MetaCyc:ENZRXN-26577;
    MetaCyc:PWY-8008; MetaCyc:CPLX-9312; MetaCyc:CPLX-9313; MetaCyc:G1I0R-77-MONOMER;
    MetaCyc:G1I0R-70-MONOMER; MetaCyc:RXN-19819; MetaCyc:RXN-18395; MetaCyc:RXN-18393;
    MetaCyc:RXN-19820; MetaCyc:RXN-19821; MetaCyc:RXN-19822; MetaCyc:RXN-19823; MetaCyc:CPD-21431;
    MetaCyc:CPD-21432; MetaCyc:CPD-21433; MetaCyc:CPD-12590; NCBIProtein:BAF66340.1;
    UniProtKB:Q2G1M5; NCBIProtein:BAF66332.1; UniProtKB:Q2G1N3; NCBIProtein:BAF66333.1;
    UniProtKB:Q2G1N2; NCBIProtein:BAF66336.1; UniProtKB:Q2G1M9; NCBIProtein:BAF66339.1;
    UniProtKB:Q2G1M6; NCBIProtein:BAF66337.1; UniProtKB:Q2G1M8; NCBIProtein:BAF66334.1;
    UniProtKB:Q2G1N1; KEGG:M00875; RHEA:59113; RHEA:52385; RHEA:51929; RHEA:59125;
    RHEA:59121; RHEA:59129; RHEA:59133; CHEBI:136993; PMID:29483190; PMID:26794841;
    PMID:21906287; PMID:19775248; PMID:24485762; PMID:26030732; DOI:10.1021/jacs.5b04557.s001;
    PubChem:122234488; EC:6.3.2.56; PMID:26534960; PMID:31197035; CHEBI:35235
  locator: historical-source-gaps.json; bounded source recovery and reading receipts
  summary: The 2014 full SbnAB paper and author thesis were not recovered. SbnB reverse-reaction
    and dimer support therefore remains source-attributed curation. The SbnF construct
    sequence is unresolved. Cysteine oxidative-stress feedback and heme-mediated cellular
    regulation remain proposed. Formal linear product, cyclic epimers, free ionic
    forms and receptor/assay contexts are distinguished. The 2009 publisher source
    is a derived web extraction; figure pixels were not inspected.
  search_scope: Named microbial pathway claims and exact selected objects. Historical-object
    recovery included hidden and ignored files; bounded failures are not claims of
    global absence.
  accessed_at: '2026-12-13T16:08:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/staphyloferrin-b-biosynthesis.yaml; pages/records/MetaCyc_PWY-8008.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T16:08:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 73 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/staphyloferrin-b-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T16:08:35Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Source protein and construct identity
  outcome: supported
  summary: Seven Newman native sequences match their selected NCTC 8325 counterparts
    exactly, without equating strains or engineered preparations. SbnI initiation,
    tag removal, truncation and active-site variants are qualified; SbnA tag removal
    and variants remain separate. The 2009 SbnE/H/F/C preparations retain His6 tags.
    The reported 592-aa SbnF differs in length from the selected 616-aa native product,
    so exact construct correspondence is unresolved. S. pseudintermedius structures
    remain distinct from S. aureus biochemistry.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-8008
- assessment_id: material
  area: graph
  topic: Balanced chemistry and intermediate connections
  outcome: supported
  summary: Seven selected directed Rhea equations balance by elements and charge.
    Forty reaction coefficients, two source-defined dimer counts and eight exact shared-intermediate
    handoffs are verified. The five ATP per formal product total is a pathway calculation.
    Linear dianionic CHEBI:136993 is distinguished from the neutral cyclic hemiaminal
    and synthetic equilibrating epimers documented in the 2015 original supplement.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-8008
- assessment_id: causality
  area: evidence
  topic: Experimental catalysis and conditional inhibition
  outcome: supported
  summary: Direct primary main texts support SbnI serine kinase and SbnA substrate
    chemistry, PLP and competitive cysteine inhibition. The latter has wild-type Ki
    91±16 micromolar under specified in-vitro conditions. Publisher-extracted 2009
    reconstitution supports the SbnE/H/F/C sequence. SbnB forward chemistry is supported
    by the 2014 indexed abstract, while reverse and dimer details are explicitly native
    annotations. RN6390 transcriptional phenotypes and heme-sensitive DNA binding
    do not imply strong kinase inhibition or prove cellular oxidative-stress feedback.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-8008
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source and graph coverage
  outcome: supported
  summary: All 72 baseline edges retain reviewed dispositions; one assay-scoped cysteine
    inhibition edge produces 73. Three unrecovered thesis assertions were removed
    from active evidence with immutable historical provenance retained. Ten paired
    pathway equations and exact source-protein correspondence were replayed. Full
    selected scientific main texts, bounded PDF/supplement pages, all changed values
    and the complete baseline were read.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Seven Newman native sequences match their selected NCTC 8325 counterparts
      exactly, without equating strains or engineered preparations. SbnI initiation,
      tag removal, truncation and active-site variants are qualified; SbnA tag removal
      and variants remain separate. The 2009 SbnE/H/F/C preparations retain His6 tags.
      The reported 592-aa SbnF differs in length from the selected 616-aa native product,
      so exact construct correspondence is unresolved. S. pseudintermedius structures
      remain distinct from S. aureus biochemistry.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The 2014 full SbnAB paper and author thesis were not recovered. SbnB reverse-reaction
      and dimer support therefore remains source-attributed curation. The SbnF construct
      sequence is unresolved. Cysteine oxidative-stress feedback and heme-mediated
      cellular regulation remain proposed. Formal linear product, cyclic epimers,
      free ionic forms and receptor/assay contexts are distinguished. The 2009 publisher
      source is a derived web extraction; figure pixels were not inspected.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Seven selected directed Rhea equations balance by elements and charge.
      Forty reaction coefficients, two source-defined dimer counts and eight exact
      shared-intermediate handoffs are verified. The five ATP per formal product total
      is a pathway calculation. Linear dianionic CHEBI:136993 is distinguished from
      the neutral cyclic hemiaminal and synthetic equilibrating epimers documented
      in the 2015 original supplement.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Direct primary main texts support SbnI serine kinase and SbnA substrate
      chemistry, PLP and competitive cysteine inhibition. The latter has wild-type
      Ki 91±16 micromolar under specified in-vitro conditions. Publisher-extracted
      2009 reconstitution supports the SbnE/H/F/C sequence. SbnB forward chemistry
      is supported by the 2014 indexed abstract, while reverse and dimer details are
      explicitly native annotations. RN6390 transcriptional phenotypes and heme-sensitive
      DNA binding do not imply strong kinase inhibition or prove cellular oxidative-stress
      feedback.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-8008
- assessment_id: limits
  area: evidence
  topic: Remaining experimental and access limits
  outcome: unknown
  summary: The 2014 full SbnAB paper and author thesis were not recovered. SbnB reverse-reaction
    and dimer support therefore remains source-attributed curation. The SbnF construct
    sequence is unresolved. Cysteine oxidative-stress feedback and heme-mediated cellular
    regulation remain proposed. Formal linear product, cyclic epimers, free ionic
    forms and receptor/assay contexts are distinguished. The 2009 publisher source
    is a derived web extraction; figure pixels were not inspected.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-8008
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-8008
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 2014 full article and thesis were not recovered; SbnB reverse-reaction and dimer
  details remain curated-source assertions.
- SbnF exact engineered sequence correspondence remains unresolved; functional participation
  does not imply native monomer sufficiency.
- Cysteine inhibition is demonstrated in vitro; oxidative-stress feedback and heme-mediated
  intracellular source switching remain models.
- Linear Rhea product, neutral cyclic supplement/PubChem form, selected ionic states
  and intermediate stereochemistry remain distinguished.
- The 2014 full SbnAB paper and author thesis were not recovered. SbnB reverse-reaction
  and dimer support therefore remains source-attributed curation. The SbnF construct
  sequence is unresolved. Cysteine oxidative-stress feedback and heme-mediated cellular
  regulation remain proposed. Formal linear product, cyclic epimers, free ionic forms
  and receptor/assay contexts are distinguished. The 2009 publisher source is a derived
  web extraction; figure pixels were not inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 104 edges retain local
  endpoints and traceable evidence. Fifty-six material coefficients, ten balanced
  equations, two dimer counts and ten shared-intermediate connections were independently
  checked. The obsolete automatic SfaC PLP assertion and unrecovered thesis evidence
  were replaced with explicitly bounded support. New SbnA cysteine inhibition is restricted
  to the measured recombinant preparation. Native sequence identity, engineered constructs,
  conditional regulation and linear/cyclic chemical forms remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
