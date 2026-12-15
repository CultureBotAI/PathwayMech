# Scientific self-review of fatty acid oxidation pathway

- Review: 20261215T000329Z-fao-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T23:17:06Z
- Finished UTC: 2026-12-15T00:03:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 121-edge microbial graph represents the conditional direct dienoyl-isomerization-to-Fox2 route and the parallel Sps19-Eci1-Fox2 reductase route with exact chemistry and experimental constructs. Upstream generation of the dienoyl-isomerization substrate remains incomplete. Sps19 product trans geometry is database-assigned and unresolved by the 1997 primary experiment; Eci1 trans-substrate purification used an M25I construct. Conditional downstream routes do not establish obligatory or quantitative native S288C flux. The 1999 DCI1-overexpression extracts showed C20/C6 diene activity, whereas the 2009 purified MBP-Yor180c preparation lacked detectable C8 activity and deletion lysates retained it. These assays differ in preparation, strain and substrate. The unqualified native catalyst and inferred reaction-location edges were withdrawn; formal chemistry, protein localization and both studies remain. The responsible native catalyst is unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 883c9f39848def85955b6fd1e14c25b887eb9e61.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-FAO-PWY | data/pathways/fatty-acid-oxidation-pathway.yaml | maintained | fatty acid oxidation pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) =========== |
| just lint | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | All thirteen exact source mappings and all other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch128/kgx | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | All 121 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Source and protein identity

identity: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

All 41 references bind exact retained files, with original or derived representation labeled. All 10 original source mappings and existing organism scopes remain unchanged. Source organism is not treated as an experimental assay taxon.

### Reaction identity and material coefficients

graph: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

Issued Pox1, Pot1, Eci1 and Fat1 reactions replace ambiguous activity chemistry. Exact ionic species and 26 material roles, plus16 shared activation cosubstrate/product coefficients, are checked against oriented Rhea chemistry. Thiolysis returns conditionally to oxidation; Eci1 supplies Fox2 hydration. Four false activation returns are removed. Seven additional material coefficients preserve Sps19 reduction and Eci1 trans-3 isomerization.

### Causal and experimental scope

evidence: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

Original Pot1 and Faa2 localization/purification PDFs distinguish endogenous yeast strains, tagged targeting experiments and possible purification-related processing. Faa2 activity is peroxisomal under tested conditions. Indexed primary abstracts qualify Faa1/2/3 preferences, Fox2 truncation, Eci1 targeting and Dci1 discrepancies. The separate UniProt cytoplasmic Faa2 annotation cites an uninspected older paper. Sps19 and Eci1 catalytic endpoints identify the actual experimental preparations. The withdrawn pex8 image is explicitly excluded from support; the correction’s written replacement result is separately scoped.

### Remaining mechanistic coverage

completeness: unknown. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

Upstream generation of the dienoyl-isomerization substrate remains incomplete. Sps19 product trans geometry is database-assigned and unresolved by the 1997 primary experiment; Eci1 trans-substrate purification used an M25I construct. Conditional downstream routes do not establish obligatory or quantitative native S288C flux.

### Disputed native DCI1 catalyst assignment

evidence: unknown. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The 1999 DCI1-overexpression extracts showed C20/C6 diene activity, whereas the 2009 purified MBP-Yor180c preparation lacked detectable C8 activity and deletion lysates retained it. These assays differ in preparation, strain and substrate. The unqualified native catalyst and inferred reaction-location edges were withdrawn; formal chemistry, protein localization and both studies remain. The responsible native catalyst is unresolved.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### dci1-branch-continuity: Resolve upstream diene substrate entry

major / open / confirmed; issue key: fao-yeast-20261213-dci1-branch-continuity.

Upstream generation of the dienoyl-isomerization substrate remains incomplete. Sps19 product trans geometry is database-assigned and unresolved by the 1997 primary experiment; Eci1 trans-substrate purification used an M25I construct. Conditional downstream routes do not establish obligatory or quantitative native S288C flux.

### dci1-catalyst-assignment: Resolve the yeast dienoyl-CoA isomerase catalyst

major / open / confirmed; issue key: fao-yeast-20261214-dci1-catalyst-assignment.

The 1999 DCI1-overexpression extracts showed C20/C6 diene activity, whereas the 2009 purified MBP-Yor180c preparation lacked detectable C8 activity and deletion lysates retained it. These assays differ in preparation, strain and substrate. The unqualified native catalyst and inferred reaction-location edges were withdrawn; formal chemistry, protein localization and both studies remain. The responsible native catalyst is unresolved.

## Recommended Actions And Acceptance Checks

### resolve-dci1-branch-continuity

Resolve the exact upstream reactions generating the dienoyl-isomerization substrate with microbial evidence. Preserve both supported conditional downstream routes and the unresolved Sps19 product geometry, historical allele and native-flux boundaries.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

### resolve-dci1-catalyst-assignment

Identify the catalyst with matched preparation, substrate and strain evidence before restoring a native protein/activity edge or deriving its activity compartment. Preserve both historical experiments and their limits.

- Inspect primary evidence that directly establishes the protein responsible for the declared dienoyl-isomerization reaction, with exact construct and substrate scope.
- Do not transfer heterologous complementation, crude-lysate activity or a negative tagged-protein assay to an unqualified native-protein claim.
- Apply supported corrections through managed history and save a linked scientific successor.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact retained GO-CAM or MetaCyc, UniProt, Rhea and sequence identity objects; Original source manifest and binding receipts, plus research/causal_graphs/2026-12-10/dci1-assignment-conflict-curation.json with41 final reference hashes | supports | All 41 references bind exact retained files, with original or derived representation labeled. All 10 original source mappings and existing organism scopes remain unchanged. Source organism is not treated as an experimental assay taxon. |
| chemistry | Oriented Rhea142 reactions and independent ChEBI255 identities; draft-formal-chemistry-check.json; rhea-roles-reading.txt; chemical-properties.json; cycn-identity-check.json | supports | Issued Pox1, Pot1, Eci1 and Fat1 reactions replace ambiguous activity chemistry. Exact ionic species and 26 material roles, plus16 shared activation cosubstrate/product coefficients, are checked against oriented Rhea chemistry. Thiolysis returns conditionally to oxidation; Eci1 supplies Fox2 hydration. Four false activation returns are removed. Seven additional material coefficients describe Sps19 reduction and the distinct Eci1 trans-3 reaction. |
| primary | Claim-specific original scientific texts and separately identified indexed abstracts; Source-specific primary reading receipts and exact original source files | supports | Original Pot1 and Faa2 localization/purification PDFs distinguish endogenous yeast strains, tagged targeting experiments and possible purification-related processing. Faa2 activity is peroxisomal under tested conditions. Indexed primary abstracts qualify Faa1/2/3 preferences, Fox2 truncation, Eci1 targeting and Dci1 discrepancies. The separate UniProt cytoplasmic Faa2 annotation cites an uninspected older paper. |
| boundaries | Current graph and explicit scientific evidence gaps; Draft descriptions, qualifiers and source versions | supports | Upstream generation of the dienoyl-isomerization substrate remains incomplete. Sps19 product trans geometry is database-assigned and unresolved by the 1997 primary experiment; Eci1 trans-substrate purification used an M25I construct. Conditional downstream routes do not establish obligatory or quantitative native S288C flux. |
| dci1-handoff | PMID:11032827; PMID:15904873; dci1-product-to-fox2-hydration; source-specific abstract responses and selected 2001 Methods/Table I/results/discussion text windows | supports | The 2001 yeast experiments distinguish BJ1991-derived deletion backgrounds and UTL-7A complementation. The 2005 abstract reports both direct and reductase-dependent routes in PHA-reporter yeast. Native allele equivalence and obligatory Dci1 flux are not inferred. |
| dci1-chemistry | ChEBI255; CHEBI:85111, CHEBI:85101 and CHEBI:58856; chemical-class-check.json; selected rdfs:subClassOf statements and verified original database hash | supports | The exact two-hop subclass relation establishes that the declared dienoyl-isomerization product belongs to the declared Fox2 substrate class. Chemical-class inclusion itself does not measure enzyme specificity or in vivo flux. |
| sps19-eci1-primary | PMID:9268358; PMID:9813046; DOI:10.1016/s0021-9258(19)60658-7; Selected article excerpts, purification and assay Methods, product-geometry Discussion, and 2005 Additions and Corrections p13203 | supports | Sps19 purified from oleate-induced yAG162/pJC18 produced a 3-enoyl product whose trans geometry remained uncertain. Recombinant Eci1 trans-substrate assays used BL21(DE3)pLysS/pET3a::ECI1 carrying M25I; yeast extract and physiological experiments remain separately scoped. The 2005 correction withdraws one pex8 image from the independent PMID9837886 paper and supplies replacement localization evidence; it does not retract the paper. |
| sps19-eci1-chemistry | Rhea142; ChEBI255; UniProtKB:P32573 and Q05871; sps19-eci1-chemical-class-check.json; exact oriented RHEA45913 and45229 roles; original UniProt entries | supports | Formal chemistry and exact class inclusions support conditional dienoyl-isomerization-to-Sps19, Sps19-to-Eci1 and Eci1-to-Fox2 handoffs. Database trans-product geometry remains distinct from direct experimental resolution; class inclusion does not measure substrate specificity or native flux. |
| dci1-assignment-conflict | PMID:10455114; PMID:19830908; 1999 Methods p24515, Results/Figure5 caption p24519; 2009 Methods2.5-2.6, Results3.3/Table2 and Discussion; research/causal_graphs/2026-12-10/dci1-assignment-conflict-curation.json | supports | The 1999 DCI1-overexpression extracts showed C20/C6 diene activity, whereas the 2009 purified MBP-Yor180c preparation lacked detectable C8 activity and deletion lysates retained it. These assays differ in preparation, strain and substrate. The unqualified native catalyst and inferred reaction-location edges were withdrawn; formal chemistry, protein localization and both studies remain. The responsible native catalyst is unresolved. The 1999 provider-selected evidence and original 2009 author-manuscript HTML are individually hash-bound; this evidence supports the documented conflict, not a native catalytic assignment. |
| projection | data/pathways/fatty-acid-oxidation-pathway.yaml; pages/records/gomodel_YeastPathways_YEAST-FAO-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 121 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fao-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Upstream generation of the dienoyl-isomerization substrate remains incomplete. Sps19 product trans geometry is database-assigned and unresolved by the 1997 primary experiment; Eci1 trans-substrate purification used an M25I construct. Conditional downstream routes do not establish obligatory or quantitative native S288C flux.
- Faa1/2/3/4 activation activities remain native source-class representations, not exhaustive substrate-range models; transport across the peroxisomal membrane is not modeled.
- Most older enzyme papers remain abstract-scoped; the 7754706 and8670886 original PDFs were recovered and selected pages visually inspected.
- Reference S288C identifiers do not turn X2180-1A, UTL7A, BJ1991 or heterologous bacterial preparations into S288C experiments.
- Sps19 and Eci1 provider-rendered full texts and the relevant correction text were read; local original PDF bytes and figure pixels were not acquired.
- Purified MBP-Yor180c inactivity on the tested C8 substrate is not universal inactivity of all constructs or chain lengths. The unassigned lysate activity does not establish a different protein or its compartment.
- The 1999 DCI1 provider article text and 2009 original author-manuscript HTML were inspected; figure pixels for the catalytic assays were not inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify exact yeast reaction identities,104 material coefficients across both graphs and CycN sequence identity; correct beta-oxidation continuity and Faa2 compartment, qualify primary constructs, and retain Dci1 and nicotine mechanistic gaps.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T000329Z-fao-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of fatty acid oxidation pathway
started_at: '2026-12-14T23:17:06Z'
finished_at: '2026-12-15T00:03:29Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The 121-edge microbial graph represents the conditional direct dienoyl-isomerization-to-Fox2
  route and the parallel Sps19-Eci1-Fox2 reductase route with exact chemistry and
  experimental constructs. Upstream generation of the dienoyl-isomerization substrate
  remains incomplete. Sps19 product trans geometry is database-assigned and unresolved
  by the 1997 primary experiment; Eci1 trans-substrate purification used an M25I construct.
  Conditional downstream routes do not establish obligatory or quantitative native
  S288C flux. The 1999 DCI1-overexpression extracts showed C20/C6 diene activity,
  whereas the 2009 purified MBP-Yor180c preparation lacked detectable C8 activity
  and deletion lysates retained it. These assays differ in preparation, strain and
  substrate. The unqualified native catalyst and inferred reaction-location edges
  were withdrawn; formal chemistry, protein localization and both studies remain.
  The responsible native catalyst is unresolved.
source:
  git_revision: 883c9f39848def85955b6fd1e14c25b887eb9e61
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 12b516a9f9d5ba968a92378be8e1d69c566810fd774d9dc9540ce86c8a775e91
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c85b8f813102596f36881bc6f377bdedca2c5c8db492e4904a3603954d60c292
    role: context
  - path: data/pathways/fatty-acid-oxidation-pathway.yaml
    sha256: fe30c2286ec5296de051e79e08d5d949078e8d11d525471435cf8156d63405fe
    role: target
  - path: research/causal_graphs/2026-12-10/dci1-assignment-conflict-curation.json
    sha256: 3adefb22902234ff67f90a83a5a185c4e28f07a9fa2e30bb9077e08242f79b51
    role: context
  - path: research/causal_graphs/2026-12-10/fao-yeast-sources.json
    sha256: ca1886719c79546a84de8222a97952f0b54f59966d74abe28b4f254d8d224e8d
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-eighth-batch-authority-additions.json
    sha256: 2023638b7ac2e17b81c4bc2f389168769f4bfa1cf718555f1dacda80bcf064a6
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: gomodel:YeastPathways_YEAST-FAO-PWY
  path: data/pathways/fatty-acid-oxidation-pathway.yaml
  label: fatty acid oxidation pathway
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) ===========
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All thirteen exact source mappings and all other parsed export rows preserved.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch128/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch128/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 121 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Exact retained GO-CAM or MetaCyc, UniProt, Rhea and sequence identity
    objects
  locator: Original source manifest and binding receipts, plus research/causal_graphs/2026-12-10/dci1-assignment-conflict-curation.json
    with41 final reference hashes
  summary: All 41 references bind exact retained files, with original or derived representation
    labeled. All 10 original source mappings and existing organism scopes remain unchanged.
    Source organism is not treated as an experimental assay taxon.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Oriented Rhea142 reactions and independent ChEBI255 identities
  locator: draft-formal-chemistry-check.json; rhea-roles-reading.txt; chemical-properties.json;
    cycn-identity-check.json
  summary: Issued Pox1, Pot1, Eci1 and Fat1 reactions replace ambiguous activity chemistry.
    Exact ionic species and 26 material roles, plus16 shared activation cosubstrate/product
    coefficients, are checked against oriented Rhea chemistry. Thiolysis returns conditionally
    to oxidation; Eci1 supplies Fox2 hydration. Four false activation returns are
    removed. Seven additional material coefficients describe Sps19 reduction and the
    distinct Eci1 trans-3 reaction.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Claim-specific original scientific texts and separately identified indexed
    abstracts
  locator: Source-specific primary reading receipts and exact original source files
  summary: Original Pot1 and Faa2 localization/purification PDFs distinguish endogenous
    yeast strains, tagged targeting experiments and possible purification-related
    processing. Faa2 activity is peroxisomal under tested conditions. Indexed primary
    abstracts qualify Faa1/2/3 preferences, Fox2 truncation, Eci1 targeting and Dci1
    discrepancies. The separate UniProt cytoplasmic Faa2 annotation cites an uninspected
    older paper.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: boundaries
  kind: record_content
  reference: Current graph and explicit scientific evidence gaps
  locator: Draft descriptions, qualifiers and source versions
  summary: Upstream generation of the dienoyl-isomerization substrate remains incomplete.
    Sps19 product trans geometry is database-assigned and unresolved by the 1997 primary
    experiment; Eci1 trans-substrate purification used an M25I construct. Conditional
    downstream routes do not establish obligatory or quantitative native S288C flux.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: dci1-handoff
  kind: primary_source
  reference: PMID:11032827; PMID:15904873
  locator: dci1-product-to-fox2-hydration; source-specific abstract responses and
    selected 2001 Methods/Table I/results/discussion text windows
  summary: The 2001 yeast experiments distinguish BJ1991-derived deletion backgrounds
    and UTL-7A complementation. The 2005 abstract reports both direct and reductase-dependent
    routes in PHA-reporter yeast. Native allele equivalence and obligatory Dci1 flux
    are not inferred.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: dci1-chemistry
  kind: authority
  reference: ChEBI255; CHEBI:85111, CHEBI:85101 and CHEBI:58856
  locator: chemical-class-check.json; selected rdfs:subClassOf statements and verified
    original database hash
  summary: The exact two-hop subclass relation establishes that the declared dienoyl-isomerization
    product belongs to the declared Fox2 substrate class. Chemical-class inclusion
    itself does not measure enzyme specificity or in vivo flux.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: sps19-eci1-primary
  kind: primary_source
  reference: PMID:9268358; PMID:9813046; DOI:10.1016/s0021-9258(19)60658-7
  locator: Selected article excerpts, purification and assay Methods, product-geometry
    Discussion, and 2005 Additions and Corrections p13203
  summary: Sps19 purified from oleate-induced yAG162/pJC18 produced a 3-enoyl product
    whose trans geometry remained uncertain. Recombinant Eci1 trans-substrate assays
    used BL21(DE3)pLysS/pET3a::ECI1 carrying M25I; yeast extract and physiological
    experiments remain separately scoped. The 2005 correction withdraws one pex8 image
    from the independent PMID9837886 paper and supplies replacement localization evidence;
    it does not retract the paper.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: sps19-eci1-chemistry
  kind: authority
  reference: Rhea142; ChEBI255; UniProtKB:P32573 and Q05871
  locator: sps19-eci1-chemical-class-check.json; exact oriented RHEA45913 and45229
    roles; original UniProt entries
  summary: Formal chemistry and exact class inclusions support conditional dienoyl-isomerization-to-Sps19,
    Sps19-to-Eci1 and Eci1-to-Fox2 handoffs. Database trans-product geometry remains
    distinct from direct experimental resolution; class inclusion does not measure
    substrate specificity or native flux.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: dci1-assignment-conflict
  kind: primary_source
  reference: PMID:10455114; PMID:19830908
  locator: 1999 Methods p24515, Results/Figure5 caption p24519; 2009 Methods2.5-2.6,
    Results3.3/Table2 and Discussion; research/causal_graphs/2026-12-10/dci1-assignment-conflict-curation.json
  summary: The 1999 DCI1-overexpression extracts showed C20/C6 diene activity, whereas
    the 2009 purified MBP-Yor180c preparation lacked detectable C8 activity and deletion
    lysates retained it. These assays differ in preparation, strain and substrate.
    The unqualified native catalyst and inferred reaction-location edges were withdrawn;
    formal chemistry, protein localization and both studies remain. The responsible
    native catalyst is unresolved. The 1999 provider-selected evidence and original
    2009 author-manuscript HTML are individually hash-bound; this evidence supports
    the documented conflict, not a native catalytic assignment.
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/fatty-acid-oxidation-pathway.yaml; pages/records/gomodel_YeastPathways_YEAST-FAO-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 121 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fao-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-15T00:03:29Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Source and protein identity
  outcome: supported
  summary: All 41 references bind exact retained files, with original or derived representation
    labeled. All 10 original source mappings and existing organism scopes remain unchanged.
    Source organism is not treated as an experimental assay taxon.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- assessment_id: chemistry
  area: graph
  topic: Reaction identity and material coefficients
  outcome: supported
  summary: Issued Pox1, Pot1, Eci1 and Fat1 reactions replace ambiguous activity chemistry.
    Exact ionic species and 26 material roles, plus16 shared activation cosubstrate/product
    coefficients, are checked against oriented Rhea chemistry. Thiolysis returns conditionally
    to oxidation; Eci1 supplies Fox2 hydration. Four false activation returns are
    removed. Seven additional material coefficients preserve Sps19 reduction and Eci1
    trans-3 isomerization.
  evidence_ids:
  - chemistry
  - native
  - sps19-eci1-chemistry
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- assessment_id: causality
  area: evidence
  topic: Causal and experimental scope
  outcome: supported
  summary: Original Pot1 and Faa2 localization/purification PDFs distinguish endogenous
    yeast strains, tagged targeting experiments and possible purification-related
    processing. Faa2 activity is peroxisomal under tested conditions. Indexed primary
    abstracts qualify Faa1/2/3 preferences, Fox2 truncation, Eci1 targeting and Dci1
    discrepancies. The separate UniProt cytoplasmic Faa2 annotation cites an uninspected
    older paper. Sps19 and Eci1 catalytic endpoints identify the actual experimental
    preparations. The withdrawn pex8 image is explicitly excluded from support; the
    correction’s written replacement result is separately scoped.
  evidence_ids:
  - primary
  - native
  - sps19-eci1-primary
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- assessment_id: coverage
  area: completeness
  topic: Remaining mechanistic coverage
  outcome: unknown
  summary: Upstream generation of the dienoyl-isomerization substrate remains incomplete.
    Sps19 product trans geometry is database-assigned and unresolved by the 1997 primary
    experiment; Eci1 trans-substrate purification used an M25I construct. Conditional
    downstream routes do not establish obligatory or quantitative native S288C flux.
  evidence_ids:
  - boundaries
  - primary
  - native
  - dci1-handoff
  - dci1-chemistry
  - sps19-eci1-primary
  - sps19-eci1-chemistry
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- assessment_id: dci1-assignment
  area: evidence
  topic: Disputed native DCI1 catalyst assignment
  outcome: unknown
  summary: The 1999 DCI1-overexpression extracts showed C20/C6 diene activity, whereas
    the 2009 purified MBP-Yor180c preparation lacked detectable C8 activity and deletion
    lysates retained it. These assays differ in preparation, strain and substrate.
    The unqualified native catalyst and inferred reaction-location edges were withdrawn;
    formal chemistry, protein localization and both studies remain. The responsible
    native catalyst is unresolved.
  evidence_ids:
  - dci1-assignment-conflict
  - native
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - projection
findings:
- finding_id: dci1-branch-continuity
  issue_key: fao-yeast-20261213-dci1-branch-continuity
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve upstream diene substrate entry
  description: Upstream generation of the dienoyl-isomerization substrate remains
    incomplete. Sps19 product trans geometry is database-assigned and unresolved by
    the 1997 primary experiment; Eci1 trans-substrate purification used an M25I construct.
    Conditional downstream routes do not establish obligatory or quantitative native
    S288C flux.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - boundaries
  - dci1-handoff
  - dci1-chemistry
  - sps19-eci1-primary
  - sps19-eci1-chemistry
  normalization_reason: Retaining an explicitly limited source assertion does not
    resolve its missing mechanistic support.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
- finding_id: dci1-catalyst-assignment
  issue_key: fao-yeast-20261214-dci1-catalyst-assignment
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve the yeast dienoyl-CoA isomerase catalyst
  description: The 1999 DCI1-overexpression extracts showed C20/C6 diene activity,
    whereas the 2009 purified MBP-Yor180c preparation lacked detectable C8 activity
    and deletion lysates retained it. These assays differ in preparation, strain and
    substrate. The unqualified native catalyst and inferred reaction-location edges
    were withdrawn; formal chemistry, protein localization and both studies remain.
    The responsible native catalyst is unresolved.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - dci1-assignment-conflict
  - native
  normalization_reason: The conflicting primary experiments and their scope are established;
    the identity of the native catalyst remains unresolved. Withdrawing the unsupported
    assignment does not identify its replacement.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
actions:
- action_id: resolve-dci1-branch-continuity
  description: Resolve the exact upstream reactions generating the dienoyl-isomerization
    substrate with microbial evidence. Preserve both supported conditional downstream
    routes and the unresolved Sps19 product geometry, historical allele and native-flux
    boundaries.
  finding_ids:
  - dci1-branch-continuity
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: resolve-dci1-catalyst-assignment
  description: Identify the catalyst with matched preparation, substrate and strain
    evidence before restoring a native protein/activity edge or deriving its activity
    compartment. Preserve both historical experiments and their limits.
  finding_ids:
  - dci1-catalyst-assignment
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect primary evidence that directly establishes the protein responsible for
    the declared dienoyl-isomerization reaction, with exact construct and substrate
    scope.
  - Do not transfer heterologous complementation, crude-lysate activity or a negative
    tagged-protein assay to an unqualified native-protein claim.
  - Apply supported corrections through managed history and save a linked scientific
    successor.
limitations:
- Agent self-review, not independent or human approval.
- Upstream generation of the dienoyl-isomerization substrate remains incomplete. Sps19
  product trans geometry is database-assigned and unresolved by the 1997 primary experiment;
  Eci1 trans-substrate purification used an M25I construct. Conditional downstream
  routes do not establish obligatory or quantitative native S288C flux.
- Faa1/2/3/4 activation activities remain native source-class representations, not
  exhaustive substrate-range models; transport across the peroxisomal membrane is
  not modeled.
- Most older enzyme papers remain abstract-scoped; the 7754706 and8670886 original
  PDFs were recovered and selected pages visually inspected.
- Reference S288C identifiers do not turn X2180-1A, UTL7A, BJ1991 or heterologous
  bacterial preparations into S288C experiments.
- Sps19 and Eci1 provider-rendered full texts and the relevant correction text were
  read; local original PDF bytes and figure pixels were not acquired.
- Purified MBP-Yor180c inactivity on the tested C8 substrate is not universal inactivity
  of all constructs or chain lengths. The unassigned lysate activity does not establish
  a different protein or its compartment.
- The 1999 DCI1 provider article text and 2009 original author-manuscript HTML were
  inspected; figure pixels for the catalytic assays were not inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify exact yeast reaction
  identities,104 material coefficients across both graphs and CycN sequence identity;
  correct beta-oxidation continuity and Faa2 compartment, qualify primary constructs,
  and retain Dci1 and nicotine mechanistic gaps.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
