# Scientific self-review of staphyloferrin A biosynthesis

- Review: 20261213T160835Z-staphyloferrin-a-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T15:22:06Z
- Finished UTC: 2026-12-13T16:08:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

31 source-scoped microbial pathway edges retain verified chemistry and distinguish native proteins, experimental constructs and conditional effects.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-7990 | data/pathways/staphyloferrin-a-biosynthesis.yaml | maintained | staphyloferrin A biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-7990 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-7990 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-7990 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-7990 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-7990 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-7990 | ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) =========== |
| just lint | passed | True | MetaCyc:PWY-7990 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-7990 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-7990 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch92/kgx | passed | True | MetaCyc:PWY-7990 | All 31 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-7990 | No whitespace errors. |

## Scientific And Domain Assessments

### Source protein and construct identity

identity: supported. Targets: MetaCyc:PWY-7990.

Three Newman versioned GenPept proteins and current NCTC 8325 UniProt entries were compared. SfaB and SfaC match exactly; SfaD differs at residue 532. The 2010 Newman ligases retain N-terminal His6 tags, distinct from the cleaved HtsA receptor. Genome organism fields were removed from assay_taxon annotations.

### Balanced chemistry and intermediate connections

graph: supported. Targets: MetaCyc:PWY-7990.

Three directed Rhea equations balance independently by elements and charge. Sixteen material coefficients and two exact shared-intermediate handoffs are verified. Native unspecified citryl centers are not exact equivalents of the selected ChEBI S/R structures. The final receptor-bound stereochemistry is supported independently from the free-intermediate convention.

### Experimental catalysis and conditional inhibition

evidence: supported. Targets: MetaCyc:PWY-7990.

The inspected Beasley 2009 pages support Newman locus genetics and the putative SfaC assignment, not purified SfaC activity. The Cotton 2009 abstract supports sequential ligations; its RN4220 context is independently reported by Beasley. The complete 2010 main text supports the joint Newman His6 SfaB/D preparation and receptor-bound final-product stereochemistry. SfaC PLP association is now explicitly inferred from the native curated family assignment; current Q2FW73 has no cofactor comment.

### Bidirectional source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-7990.

All 31 baseline edges retain explicit dispositions and local endpoints. Obsolete automatic PLP support is replaced, source-organism labels are not treated as assay strains, and every updated source snapshot retains its historical provenance. All baseline scalars, changed draft values, native source objects and selected primary scopes were read.

### Remaining experimental and access limits

evidence: unknown. Targets: MetaCyc:PWY-7990.

SfaC ornithine specificity and PLP binding remain inferred. Cotton 2009 full methods were not recovered; Beasley PDF reading is limited to pages 1,3,6 with page 3 visually inspected. Native assembly and free-intermediate stereochemistry are unresolved. The Mg assignments are curated cofactors, not established physiological occupancy or binding counts.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-7990.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-7990; MetaCyc:ORNITHINE-RACEMASE-RXN; MetaCyc:RXN-19522; MetaCyc:RXN-19521; MetaCyc:MONOMER-20490; MetaCyc:MONOMER-20491; MetaCyc:MONOMER-20492; MetaCyc:ENZRXN-26282; MetaCyc:ENZRXN-26283; MetaCyc:ENZRXN-26284; MetaCyc:L-ORNITHINE; MetaCyc:CPD-217; MetaCyc:CPD-21047; MetaCyc:CPD-12589; KEGG:M00876; NCBIProtein:BAF68351.1; NCBIProtein:BAF68352.1; NCBIProtein:BAF68354.1; UniProtKB:Q2FW73; UniProtKB:Q2FW72; UniProtKB:Q2FW70; PMID:19138128; PMID:20147287; PMID:19400778; RHEA:11585; RHEA:59137; RHEA:59141; CHEBI:142973; rhea-replay.json; chemical-selected-statements.json; native-source-index.json; source-specific reading receipts | supports | Three directed Rhea equations balance independently by elements and charge. Sixteen material coefficients and two exact shared-intermediate handoffs are verified. Native unspecified citryl centers are not exact equivalents of the selected ChEBI S/R structures. The final receptor-bound stereochemistry is supported independently from the free-intermediate convention. |
| identity | MetaCyc:PWY-7990; MetaCyc:ORNITHINE-RACEMASE-RXN; MetaCyc:RXN-19522; MetaCyc:RXN-19521; MetaCyc:MONOMER-20490; MetaCyc:MONOMER-20491; MetaCyc:MONOMER-20492; MetaCyc:ENZRXN-26282; MetaCyc:ENZRXN-26283; MetaCyc:ENZRXN-26284; MetaCyc:L-ORNITHINE; MetaCyc:CPD-217; MetaCyc:CPD-21047; MetaCyc:CPD-12589; KEGG:M00876; NCBIProtein:BAF68351.1; NCBIProtein:BAF68352.1; NCBIProtein:BAF68354.1; UniProtKB:Q2FW73; UniProtKB:Q2FW72; UniProtKB:Q2FW70; PMID:19138128; PMID:20147287; PMID:19400778; RHEA:11585; RHEA:59137; RHEA:59141; CHEBI:142973; protein-identity-replay.json; protein-reading-receipt.json; draft-reading-receipt.json | supports | Three Newman versioned GenPept proteins and current NCTC 8325 UniProt entries were compared. SfaB and SfaC match exactly; SfaD differs at residue 532. The 2010 Newman ligases retain N-terminal His6 tags, distinct from the cleaved HtsA receptor. Genome organism fields were removed from assay_taxon annotations. |
| primary | MetaCyc:PWY-7990; MetaCyc:ORNITHINE-RACEMASE-RXN; MetaCyc:RXN-19522; MetaCyc:RXN-19521; MetaCyc:MONOMER-20490; MetaCyc:MONOMER-20491; MetaCyc:MONOMER-20492; MetaCyc:ENZRXN-26282; MetaCyc:ENZRXN-26283; MetaCyc:ENZRXN-26284; MetaCyc:L-ORNITHINE; MetaCyc:CPD-217; MetaCyc:CPD-21047; MetaCyc:CPD-12589; KEGG:M00876; NCBIProtein:BAF68351.1; NCBIProtein:BAF68352.1; NCBIProtein:BAF68354.1; UniProtKB:Q2FW73; UniProtKB:Q2FW72; UniProtKB:Q2FW70; PMID:19138128; PMID:20147287; PMID:19400778; RHEA:11585; RHEA:59137; RHEA:59141; CHEBI:142973; Primary-specific main-text, PDF, web and supplement reading receipts; primary-abstract-reading-receipt.json | supports | The inspected Beasley 2009 pages support Newman locus genetics and the putative SfaC assignment, not purified SfaC activity. The Cotton 2009 abstract supports sequential ligations; its RN4220 context is independently reported by Beasley. The complete 2010 main text supports the joint Newman His6 SfaB/D preparation and receptor-bound final-product stereochemistry. SfaC PLP association is now explicitly inferred from the native curated family assignment; current Q2FW73 has no cofactor comment. |
| boundaries | MetaCyc:PWY-7990; MetaCyc:ORNITHINE-RACEMASE-RXN; MetaCyc:RXN-19522; MetaCyc:RXN-19521; MetaCyc:MONOMER-20490; MetaCyc:MONOMER-20491; MetaCyc:MONOMER-20492; MetaCyc:ENZRXN-26282; MetaCyc:ENZRXN-26283; MetaCyc:ENZRXN-26284; MetaCyc:L-ORNITHINE; MetaCyc:CPD-217; MetaCyc:CPD-21047; MetaCyc:CPD-12589; KEGG:M00876; NCBIProtein:BAF68351.1; NCBIProtein:BAF68352.1; NCBIProtein:BAF68354.1; UniProtKB:Q2FW73; UniProtKB:Q2FW72; UniProtKB:Q2FW70; PMID:19138128; PMID:20147287; PMID:19400778; RHEA:11585; RHEA:59137; RHEA:59141; CHEBI:142973; historical-source-gaps.json; bounded source recovery and reading receipts | supports | SfaC ornithine specificity and PLP binding remain inferred. Cotton 2009 full methods were not recovered; Beasley PDF reading is limited to pages 1,3,6 with page 3 visually inspected. Native assembly and free-intermediate stereochemistry are unresolved. The Mg assignments are curated cofactors, not established physiological occupancy or binding counts. |
| projection | data/pathways/staphyloferrin-a-biosynthesis.yaml; pages/records/MetaCyc_PWY-7990.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 31 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/staphyloferrin-a-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- SfaC ornithine-racemase activity and PLP binding remain inferred rather than directly assayed.
- Cotton 2009 methods were not obtained; the RN4220 context is reported by the inspected Beasley 2009 paper.
- Native assemblies and free-intermediate stereochemistry remain unresolved; chemical authority conventions and receptor-bound final-product evidence stay distinct.
- SfaC ornithine specificity and PLP binding remain inferred. Cotton 2009 full methods were not recovered; Beasley PDF reading is limited to pages 1,3,6 with page 3 visually inspected. Native assembly and free-intermediate stereochemistry are unresolved. The Mg assignments are curated cofactors, not established physiological occupancy or binding counts.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 104 edges retain local endpoints and traceable evidence. Fifty-six material coefficients, ten balanced equations, two dimer counts and ten shared-intermediate connections were independently checked. The obsolete automatic SfaC PLP assertion and unrecovered thesis evidence were replaced with explicitly bounded support. New SbnA cysteine inhibition is restricted to the measured recombinant preparation. Native sequence identity, engineered constructs, conditional regulation and linear/cyclic chemical forms remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T160835Z-staphyloferrin-a-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of staphyloferrin A biosynthesis
started_at: '2026-12-13T15:22:06Z'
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
summary: 31 source-scoped microbial pathway edges retain verified chemistry and distinguish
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
  - path: data/pathways/staphyloferrin-a-biosynthesis.yaml
    sha256: b4f5b33140b5608b8ef4624e632c44e429d8296b97e5ebf681141211ee7faf24
    role: target
  - path: research/causal_graphs/2026-12-10/ninety-second-batch-authority-additions.json
    sha256: 0ad3fed58891effd510f6697b4dc78c423a0c1e97ba442e5b78a9b3be302c417
    role: context
  - path: research/causal_graphs/2026-12-10/staphyloferrin-a-sources.json
    sha256: 6adbff7d920c92ece2d7eaec0e3d541c52bb9f2a99aa5b41d58b235102a2149d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-7990
  path: data/pathways/staphyloferrin-a-biosynthesis.yaml
  label: staphyloferrin A biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/staphyloferrin-a-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-7990
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7990
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7990
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7990
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7990
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7990
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) ===========
  target_ids:
  - MetaCyc:PWY-7990
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-7990
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-7990
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-7990
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch92/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch92/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 31 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-7990
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-7990
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-7990; MetaCyc:ORNITHINE-RACEMASE-RXN; MetaCyc:RXN-19522;
    MetaCyc:RXN-19521; MetaCyc:MONOMER-20490; MetaCyc:MONOMER-20491; MetaCyc:MONOMER-20492;
    MetaCyc:ENZRXN-26282; MetaCyc:ENZRXN-26283; MetaCyc:ENZRXN-26284; MetaCyc:L-ORNITHINE;
    MetaCyc:CPD-217; MetaCyc:CPD-21047; MetaCyc:CPD-12589; KEGG:M00876; NCBIProtein:BAF68351.1;
    NCBIProtein:BAF68352.1; NCBIProtein:BAF68354.1; UniProtKB:Q2FW73; UniProtKB:Q2FW72;
    UniProtKB:Q2FW70; PMID:19138128; PMID:20147287; PMID:19400778; RHEA:11585; RHEA:59137;
    RHEA:59141; CHEBI:142973
  locator: rhea-replay.json; chemical-selected-statements.json; native-source-index.json;
    source-specific reading receipts
  summary: Three directed Rhea equations balance independently by elements and charge.
    Sixteen material coefficients and two exact shared-intermediate handoffs are verified.
    Native unspecified citryl centers are not exact equivalents of the selected ChEBI
    S/R structures. The final receptor-bound stereochemistry is supported independently
    from the free-intermediate convention.
  accessed_at: '2026-12-13T16:08:35Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: MetaCyc:PWY-7990; MetaCyc:ORNITHINE-RACEMASE-RXN; MetaCyc:RXN-19522;
    MetaCyc:RXN-19521; MetaCyc:MONOMER-20490; MetaCyc:MONOMER-20491; MetaCyc:MONOMER-20492;
    MetaCyc:ENZRXN-26282; MetaCyc:ENZRXN-26283; MetaCyc:ENZRXN-26284; MetaCyc:L-ORNITHINE;
    MetaCyc:CPD-217; MetaCyc:CPD-21047; MetaCyc:CPD-12589; KEGG:M00876; NCBIProtein:BAF68351.1;
    NCBIProtein:BAF68352.1; NCBIProtein:BAF68354.1; UniProtKB:Q2FW73; UniProtKB:Q2FW72;
    UniProtKB:Q2FW70; PMID:19138128; PMID:20147287; PMID:19400778; RHEA:11585; RHEA:59137;
    RHEA:59141; CHEBI:142973
  locator: protein-identity-replay.json; protein-reading-receipt.json; draft-reading-receipt.json
  summary: Three Newman versioned GenPept proteins and current NCTC 8325 UniProt entries
    were compared. SfaB and SfaC match exactly; SfaD differs at residue 532. The 2010
    Newman ligases retain N-terminal His6 tags, distinct from the cleaved HtsA receptor.
    Genome organism fields were removed from assay_taxon annotations.
  accessed_at: '2026-12-13T16:08:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-7990; MetaCyc:ORNITHINE-RACEMASE-RXN; MetaCyc:RXN-19522;
    MetaCyc:RXN-19521; MetaCyc:MONOMER-20490; MetaCyc:MONOMER-20491; MetaCyc:MONOMER-20492;
    MetaCyc:ENZRXN-26282; MetaCyc:ENZRXN-26283; MetaCyc:ENZRXN-26284; MetaCyc:L-ORNITHINE;
    MetaCyc:CPD-217; MetaCyc:CPD-21047; MetaCyc:CPD-12589; KEGG:M00876; NCBIProtein:BAF68351.1;
    NCBIProtein:BAF68352.1; NCBIProtein:BAF68354.1; UniProtKB:Q2FW73; UniProtKB:Q2FW72;
    UniProtKB:Q2FW70; PMID:19138128; PMID:20147287; PMID:19400778; RHEA:11585; RHEA:59137;
    RHEA:59141; CHEBI:142973
  locator: Primary-specific main-text, PDF, web and supplement reading receipts; primary-abstract-reading-receipt.json
  summary: The inspected Beasley 2009 pages support Newman locus genetics and the
    putative SfaC assignment, not purified SfaC activity. The Cotton 2009 abstract
    supports sequential ligations; its RN4220 context is independently reported by
    Beasley. The complete 2010 main text supports the joint Newman His6 SfaB/D preparation
    and receptor-bound final-product stereochemistry. SfaC PLP association is now
    explicitly inferred from the native curated family assignment; current Q2FW73
    has no cofactor comment.
  accessed_at: '2026-12-13T16:08:35Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: MetaCyc:PWY-7990; MetaCyc:ORNITHINE-RACEMASE-RXN; MetaCyc:RXN-19522;
    MetaCyc:RXN-19521; MetaCyc:MONOMER-20490; MetaCyc:MONOMER-20491; MetaCyc:MONOMER-20492;
    MetaCyc:ENZRXN-26282; MetaCyc:ENZRXN-26283; MetaCyc:ENZRXN-26284; MetaCyc:L-ORNITHINE;
    MetaCyc:CPD-217; MetaCyc:CPD-21047; MetaCyc:CPD-12589; KEGG:M00876; NCBIProtein:BAF68351.1;
    NCBIProtein:BAF68352.1; NCBIProtein:BAF68354.1; UniProtKB:Q2FW73; UniProtKB:Q2FW72;
    UniProtKB:Q2FW70; PMID:19138128; PMID:20147287; PMID:19400778; RHEA:11585; RHEA:59137;
    RHEA:59141; CHEBI:142973
  locator: historical-source-gaps.json; bounded source recovery and reading receipts
  summary: SfaC ornithine specificity and PLP binding remain inferred. Cotton 2009
    full methods were not recovered; Beasley PDF reading is limited to pages 1,3,6
    with page 3 visually inspected. Native assembly and free-intermediate stereochemistry
    are unresolved. The Mg assignments are curated cofactors, not established physiological
    occupancy or binding counts.
  search_scope: Named microbial pathway claims and exact selected objects. Historical-object
    recovery included hidden and ignored files; bounded failures are not claims of
    global absence.
  accessed_at: '2026-12-13T16:08:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/staphyloferrin-a-biosynthesis.yaml; pages/records/MetaCyc_PWY-7990.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T16:08:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 31 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/staphyloferrin-a-sources.json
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
  summary: Three Newman versioned GenPept proteins and current NCTC 8325 UniProt entries
    were compared. SfaB and SfaC match exactly; SfaD differs at residue 532. The 2010
    Newman ligases retain N-terminal His6 tags, distinct from the cleaved HtsA receptor.
    Genome organism fields were removed from assay_taxon annotations.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7990
- assessment_id: material
  area: graph
  topic: Balanced chemistry and intermediate connections
  outcome: supported
  summary: Three directed Rhea equations balance independently by elements and charge.
    Sixteen material coefficients and two exact shared-intermediate handoffs are verified.
    Native unspecified citryl centers are not exact equivalents of the selected ChEBI
    S/R structures. The final receptor-bound stereochemistry is supported independently
    from the free-intermediate convention.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7990
- assessment_id: causality
  area: evidence
  topic: Experimental catalysis and conditional inhibition
  outcome: supported
  summary: The inspected Beasley 2009 pages support Newman locus genetics and the
    putative SfaC assignment, not purified SfaC activity. The Cotton 2009 abstract
    supports sequential ligations; its RN4220 context is independently reported by
    Beasley. The complete 2010 main text supports the joint Newman His6 SfaB/D preparation
    and receptor-bound final-product stereochemistry. SfaC PLP association is now
    explicitly inferred from the native curated family assignment; current Q2FW73
    has no cofactor comment.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7990
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source and graph coverage
  outcome: supported
  summary: All 31 baseline edges retain explicit dispositions and local endpoints.
    Obsolete automatic PLP support is replaced, source-organism labels are not treated
    as assay strains, and every updated source snapshot retains its historical provenance.
    All baseline scalars, changed draft values, native source objects and selected
    primary scopes were read.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Three Newman versioned GenPept proteins and current NCTC 8325 UniProt entries
      were compared. SfaB and SfaC match exactly; SfaD differs at residue 532. The
      2010 Newman ligases retain N-terminal His6 tags, distinct from the cleaved HtsA
      receptor. Genome organism fields were removed from assay_taxon annotations.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: SfaC ornithine specificity and PLP binding remain inferred. Cotton 2009
      full methods were not recovered; Beasley PDF reading is limited to pages 1,3,6
      with page 3 visually inspected. Native assembly and free-intermediate stereochemistry
      are unresolved. The Mg assignments are curated cofactors, not established physiological
      occupancy or binding counts.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Three directed Rhea equations balance independently by elements and charge.
      Sixteen material coefficients and two exact shared-intermediate handoffs are
      verified. Native unspecified citryl centers are not exact equivalents of the
      selected ChEBI S/R structures. The final receptor-bound stereochemistry is supported
      independently from the free-intermediate convention.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: The inspected Beasley 2009 pages support Newman locus genetics and the
      putative SfaC assignment, not purified SfaC activity. The Cotton 2009 abstract
      supports sequential ligations; its RN4220 context is independently reported
      by Beasley. The complete 2010 main text supports the joint Newman His6 SfaB/D
      preparation and receptor-bound final-product stereochemistry. SfaC PLP association
      is now explicitly inferred from the native curated family assignment; current
      Q2FW73 has no cofactor comment.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-7990
- assessment_id: limits
  area: evidence
  topic: Remaining experimental and access limits
  outcome: unknown
  summary: SfaC ornithine specificity and PLP binding remain inferred. Cotton 2009
    full methods were not recovered; Beasley PDF reading is limited to pages 1,3,6
    with page 3 visually inspected. Native assembly and free-intermediate stereochemistry
    are unresolved. The Mg assignments are curated cofactors, not established physiological
    occupancy or binding counts.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-7990
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-7990
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- SfaC ornithine-racemase activity and PLP binding remain inferred rather than directly
  assayed.
- Cotton 2009 methods were not obtained; the RN4220 context is reported by the inspected
  Beasley 2009 paper.
- Native assemblies and free-intermediate stereochemistry remain unresolved; chemical
  authority conventions and receptor-bound final-product evidence stay distinct.
- SfaC ornithine specificity and PLP binding remain inferred. Cotton 2009 full methods
  were not recovered; Beasley PDF reading is limited to pages 1,3,6 with page 3 visually
  inspected. Native assembly and free-intermediate stereochemistry are unresolved.
  The Mg assignments are curated cofactors, not established physiological occupancy
  or binding counts.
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
