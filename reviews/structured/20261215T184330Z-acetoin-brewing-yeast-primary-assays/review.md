# Scientific successor review of pyruvate fermentation to acetoin III

- Review: 20261215T184330Z-acetoin-brewing-yeast-primary-assays
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T18:43:15.650707Z
- Finished UTC: 2026-12-15T18:43:30.030763Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fifteen material edges now distinguish direct assays of acetaldehyde alone from assays with both pyruvate and acetaldehyde. Chromatography verified acetoin, and a commercial preparation yielded an R-enriched product. The separate recombinant Pdc1 mixed-substrate assignment remains supported.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8d16bfe68a3c27297fe81cd5b11a8676d5192330.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-440 | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml | maintained | pyruvate fermentation to acetoin III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-440 | 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-440 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-440.

Fifteen material edges now distinguish direct assays of acetaldehyde alone from assays with both pyruvate and acetaldehyde. Chromatography verified acetoin, and a commercial preparation yielded an R-enriched product. The separate recombinant Pdc1 mixed-substrate assignment remains supported.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The two-substrate and acetaldehyde-only inputs and their product edges carry preparation-specific evidence. Published sample times and chiral measurements distinguish R enantiomeric excess from absolute acetoin yield. The graph retains the formal coefficients, individual activity nodes and stereochemically unspecified chemical. Chen and Jordan compared chromatographic products to authentic acetoin and enzyme-free controls. The original methods identify an ion-exchange-purified brewer’s yeast PDC. Bornemann et al. distinguished commercial yeast and bacterial preparations. The first author’s original Warwick dissertation verifies the commercial preparation and the tabulated determinations. The earlier recombinant, structural and whole-cell evidence retains its individual provenance.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-440.

Carry forward the open isozyme-carboligation finding and its action. The brewing preparations identify the chemistry for both substrate regimes. The only directly supported isozyme and route combination remains recombinant Pdc1 with mixed substrates.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### isozyme-carboligation: Resolve the five remaining isozyme-specific acetoin side reactions

major / open / confirmed; issue key: acetoin-20261212-isozyme-carboligation.

Purified brewer’s yeast PDC and a commercial Saccharomyces preparation produced acetoin in the substrate-discriminating assays. Their gene products were unassigned. The predecessor’s recombinant Pdc1 evidence supports pyruvate plus acetaldehyde. Direct Pdc1 activity with two acetaldehydes and both routes for individually identified Pdc5 and Pdc6 remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-carboligation

Retain the two-acetaldehyde and mixed-substrate evidence for the historical preparations. Find isozyme-identified WT forward assays for Pdc1 with two acetaldehydes and for both acetoin-forming reactions with Pdc5 and Pdc6.

- Separate PDC isozyme decarboxylation from acetoin carboligation evidence.
- Persist justified changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 89 top-level edges, 0 detailed contexts, and 17 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-acetoin-pdc1-mixed-carboligation/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Carry forward the open isozyme-carboligation finding and its action. The brewing preparations identify the chemistry for both substrate regimes. The only directly supported isozyme and route combination remains recombinant Pdc1 with mixed substrates. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-440; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The two-substrate and acetaldehyde-only inputs and their product edges carry preparation-specific evidence. Published sample times and chiral measurements distinguish R enantiomeric excess from absolute acetoin yield. The graph retains the formal coefficients, individual activity nodes and stereochemically unspecified chemical. |
| wt-carboligation | PMID:11412091 https://doi.org/10.1021/bi002856m; Original article pp. 7369–7372 and 7375–7376. Publicly indexed original PDF text read; local artifact is an attributed selection with printed-page and line locators, textual fragments and experimental observations. | supports | The yeast WT reference and E477Q were C-terminal His6 proteins expressed in E. coli BL21 and purified on Talon. A coupled 2,3-butanediol dehydrogenase/NADH assay monitored acetoin. A parallel acetolactate assay additionally used acetolactate decarboxylase. WT formed acetoin with pyruvate and added acetaldehyde. At 100 mM added acetaldehyde the WT acetoin rate increased by about 10%; the authors attribute the product to one pyruvate-derived intermediate and one acetaldehyde. The assay also generates free acetaldehyde from pyruvate. The wild-type preparation is distinct from E477Q, D28A and D28N. |
| wt-gene-lineage | PMID:17182735 https://doi.org/10.1073/pnas.0609973104; Original NIH PMC full article, Materials and Methods, Bacterial Strains and Plasmids, Overexpression and Purification of Proteins, reference 36 and independent Crossref bibliography. | supports | The same laboratory names its His6 enzyme construct pET22b(+)-pdcI and attributes both construction and purification to Liu et al. 2001, DOI 10.1021/bi002855u. The original carboligation study cites that preparation as reference 12. The PNAS paper supplies construct lineage and does not present the acetoin assay. |
| variant-provenance | PMID:19246454 https://doi.org/10.1074/jbc.M806228200; Original NIH PMC full article, Enzyme Purification, data collection, deposited variants and acknowledgments. | context_only | The authors identify the Jordan laboratory as the source of the D28A and E477Q variants and link the structures to deposits 2VK1 and 2VK8. A crystal does not establish turnover of the WT reagent. |
| d28a-coordinates | DOI:10.2210/pdb2vk1/pdb https://doi.org/10.2210/pdb2vk1/pdb; Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq and _struct_ref_seq_dif; complete 563-residue comparison. | context_only | The deposited D28A polymer is assigned to P06169 in four chains. Compared with S288C P06169 the polymer has D28A, A206V, V208D, T336A and I538V. The whole sequence supports the isozyme family while retaining strain-level differences. |
| e477q-coordinates | DOI:10.2210/pdb2vk8/pdb https://doi.org/10.2210/pdb2vk8/pdb; Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq and _struct_ref_seq_dif; complete 563-residue comparison. | context_only | The deposited E477Q polymer is assigned to P06169 in four chains and contains A206V, V208D, E477Q and I538V relative to S288C P06169. Both deposited variant sequences are substantially closer to P06169 than to P16467/P26263. Neither determines the WT assay vial sequence. |
| pdc1-allelic-fermentation | hdl:11388/250639 https://hdl.handle.net/11388/250639; Original Sassari doctoral thesis, chapter 4, Methods pp. 86–90 and results pp. 105–110, Fig. 11 and Fig. 12 A-C pixels. | context_only | CEN.PK111-61A lacked PDC1, PDC5 and PDC6. Wine K1 or flor 2D alleles were inserted separately at PDC1. The flor allele has a PDC5-derived central region. Gas chromatography measured supernatant acetoin during fermentation on modified synthetic must. The two genotypes showed transient, overlapping acetoin profiles across three independent experiments. Aerobic growth in flor medium produced concentrations below quantification. This whole-cell evidence does not distinguish carboligation routes or exclude acetolactate-derived acetoin. |
| brewing-aldehyde | PMID:6383467 https://doi.org/10.1021/bi00311a002; Original printed pp. 3577–3579, GLC controls, Figs. 3/4, Table I; p. 3581 yeast supplier. Selected attributed reading of the indexed print pages. | supports | An ion-exchange-purified brewer’s yeast PDC preparation produced acetoin with acetaldehyde as the sole carbon substrate. The product appeared in the enzyme-containing assay and was compared to authentic acetoin. A separate series measured acetoin with pyruvate and added acetaldehyde. |
| commercial-chiral | DOI:10.1039/p19930000309 https://doi.org/10.1039/P19930000309; Original p. 309, Table 1, acetaldehyde-only and mixed-substrate rows; Methods and footnotes. Selected attributed reading. | supports | After 21 hours the commercial yeast preparation gave 44 ± 4% R enantiomeric excess from acetaldehyde alone and 46 ± 1% from pyruvate plus acetaldehyde. |
| commercial-thesis | University of Warwick, Stephen Bornemann, deposit 110304. https://wrap.warwick.ac.uk/id/eprint/110304/; Original institutional PDF, printed p. 95 Table 2.9 and p. 139 preparation and analytical methods. | supports | The thesis identifies the as-supplied 12 U/mg commercial enzyme, distinct from the additionally gel-filtered stock. The triplicate measurements directly corroborate the later article’s table. |

## Limits And Additional Notes

- The 2001 original publisher-PDF bytes remained unavailable from the checked direct routes. The source artifact binds a selected and attributed reading of publicly indexed original pages. The independently authenticated PNAS original identifies the construct.
- The crystal sequences contain reported and observed changes relative to the current S288C issuer. Historical WT donor strain, full WT assay sequence, and in-vivo flux remain unmeasured.
- CEN.PK whole-cell fermentation includes metabolic alternatives and does not identify which two carbon donors formed the product. The K1 and flor-recombined 2D alleles retain their experimental scopes.
- The two historical brewer’s yeast preparations do not identify their PDC genes. The measured R enantiomeric excess is preparation-, substrate- and time-specific. Native S288C flux, compartmental activity and single-enantiomer formation remain unresolved.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T184330Z-acetoin-brewing-yeast-primary-assays
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of pyruvate fermentation to acetoin III
started_at: '2026-12-15T18:43:15.650707Z'
finished_at: '2026-12-15T18:43:30.030763Z'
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
summary: Fifteen material edges now distinguish direct assays of acetaldehyde alone
  from assays with both pyruvate and acetaldehyde. Chromatography verified acetoin,
  and a commercial preparation yielded an R-enriched product. The separate recombinant
  Pdc1 mixed-substrate assignment remains supported.
source:
  git_revision: 8d16bfe68a3c27297fe81cd5b11a8676d5192330
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: c3b70421a052a02991122088f236e35bd4766cdbc5e3a7b6b7c0f6c5f81921d7
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    sha256: c746ea0a26528a4cb6c3bf74c0ef377190cf9ef29a0d461164eaab6e9482f67d
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
    sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
    role: context
  - path: reviews/structured/20261215T143113Z-acetoin-pdc1-mixed-carboligation/review.yaml
    sha256: 04b77c849d740d45f5af1144ad4a4247d8dada056617c62accead0cb7381828e
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 6b405883e9f4acc68a659cc2f880510cf522294f664a2fcfe1d513af97851484
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-440
  path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
  label: pyruvate fermentation to acetoin III
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-440
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36)
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: c746ea0a26528a4cb6c3bf74c0ef377190cf9ef29a0d461164eaab6e9482f67d
  summary: The current native record has 89 top-level edges, 0 detailed contexts,
    and 17 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-acetoin-pdc1-mixed-carboligation/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: context_only
  snapshot_sha256: 04b77c849d740d45f5af1144ad4a4247d8dada056617c62accead0cb7381828e
  summary: Carry forward the open isozyme-carboligation finding and its action. The
    brewing preparations identify the chemistry for both substrate regimes. The only
    directly supported isozyme and route combination remains recombinant Pdc1 with
    mixed substrates.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-440
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
  summary: The two-substrate and acetaldehyde-only inputs and their product edges
    carry preparation-specific evidence. Published sample times and chiral measurements
    distinguish R enantiomeric excess from absolute acetoin yield. The graph retains
    the formal coefficients, individual activity nodes and stereochemically unspecified
    chemical.
- evidence_id: wt-carboligation
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: Original article pp. 7369–7372 and 7375–7376. Publicly indexed original
    PDF text read; local artifact is an attributed selection with printed-page and
    line locators, textual fragments and experimental observations.
  support: supports
  snapshot_sha256: 63f6bb9a1776eb33f944f7d66050c76dbbfa7a2068a249d28755e6014c939f31
  summary: The yeast WT reference and E477Q were C-terminal His6 proteins expressed
    in E. coli BL21 and purified on Talon. A coupled 2,3-butanediol dehydrogenase/NADH
    assay monitored acetoin. A parallel acetolactate assay additionally used acetolactate
    decarboxylase. WT formed acetoin with pyruvate and added acetaldehyde. At 100
    mM added acetaldehyde the WT acetoin rate increased by about 10%; the authors
    attribute the product to one pyruvate-derived intermediate and one acetaldehyde.
    The assay also generates free acetaldehyde from pyruvate. The wild-type preparation
    is distinct from E477Q, D28A and D28N.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: wt-gene-lineage
  kind: primary_source
  reference: PMID:17182735 https://doi.org/10.1073/pnas.0609973104
  locator: Original NIH PMC full article, Materials and Methods, Bacterial Strains
    and Plasmids, Overexpression and Purification of Proteins, reference 36 and independent
    Crossref bibliography.
  support: supports
  snapshot_sha256: 00923d610f76685f29842e20e9cb57ec96295e130ee2d48a56134c791daada85
  summary: The same laboratory names its His6 enzyme construct pET22b(+)-pdcI and
    attributes both construction and purification to Liu et al. 2001, DOI 10.1021/bi002855u.
    The original carboligation study cites that preparation as reference 12. The PNAS
    paper supplies construct lineage and does not present the acetoin assay.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: variant-provenance
  kind: primary_source
  reference: PMID:19246454 https://doi.org/10.1074/jbc.M806228200
  locator: Original NIH PMC full article, Enzyme Purification, data collection, deposited
    variants and acknowledgments.
  support: context_only
  snapshot_sha256: 06182d62588fcfae1d3c878b066c8b5772e5758b7152e157834af161e89f1586
  summary: The authors identify the Jordan laboratory as the source of the D28A and
    E477Q variants and link the structures to deposits 2VK1 and 2VK8. A crystal does
    not establish turnover of the WT reagent.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: d28a-coordinates
  kind: database
  reference: DOI:10.2210/pdb2vk1/pdb https://doi.org/10.2210/pdb2vk1/pdb
  locator: Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq
    and _struct_ref_seq_dif; complete 563-residue comparison.
  support: context_only
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  summary: The deposited D28A polymer is assigned to P06169 in four chains. Compared
    with S288C P06169 the polymer has D28A, A206V, V208D, T336A and I538V. The whole
    sequence supports the isozyme family while retaining strain-level differences.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: e477q-coordinates
  kind: database
  reference: DOI:10.2210/pdb2vk8/pdb https://doi.org/10.2210/pdb2vk8/pdb
  locator: Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq
    and _struct_ref_seq_dif; complete 563-residue comparison.
  support: context_only
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  summary: The deposited E477Q polymer is assigned to P06169 in four chains and contains
    A206V, V208D, E477Q and I538V relative to S288C P06169. Both deposited variant
    sequences are substantially closer to P06169 than to P16467/P26263. Neither determines
    the WT assay vial sequence.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: pdc1-allelic-fermentation
  kind: primary_source
  reference: hdl:11388/250639 https://hdl.handle.net/11388/250639
  locator: Original Sassari doctoral thesis, chapter 4, Methods pp. 86–90 and results
    pp. 105–110, Fig. 11 and Fig. 12 A-C pixels.
  support: context_only
  snapshot_sha256: e595277c5f39928f0f691b4556a08a47697da00a2b082dd2e62223c38936c4dd
  summary: CEN.PK111-61A lacked PDC1, PDC5 and PDC6. Wine K1 or flor 2D alleles were
    inserted separately at PDC1. The flor allele has a PDC5-derived central region.
    Gas chromatography measured supernatant acetoin during fermentation on modified
    synthetic must. The two genotypes showed transient, overlapping acetoin profiles
    across three independent experiments. Aerobic growth in flor medium produced concentrations
    below quantification. This whole-cell evidence does not distinguish carboligation
    routes or exclude acetolactate-derived acetoin.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: brewing-aldehyde
  kind: primary_source
  reference: PMID:6383467 https://doi.org/10.1021/bi00311a002
  locator: Original printed pp. 3577–3579, GLC controls, Figs. 3/4, Table I; p. 3581
    yeast supplier. Selected attributed reading of the indexed print pages.
  support: supports
  snapshot_sha256: c67254965ee032bedcc3d36b1dee553ce1355136557e3aeea899287c5a66a99e
  summary: An ion-exchange-purified brewer’s yeast PDC preparation produced acetoin
    with acetaldehyde as the sole carbon substrate. The product appeared in the enzyme-containing
    assay and was compared to authentic acetoin. A separate series measured acetoin
    with pyruvate and added acetaldehyde.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: commercial-chiral
  kind: primary_source
  reference: DOI:10.1039/p19930000309 https://doi.org/10.1039/P19930000309
  locator: Original p. 309, Table 1, acetaldehyde-only and mixed-substrate rows; Methods
    and footnotes. Selected attributed reading.
  support: supports
  snapshot_sha256: 4065e5e03b457879a583cf6ce38344552f178d3cd9096f8bcfcd13ad8f841be8
  summary: After 21 hours the commercial yeast preparation gave 44 ± 4% R enantiomeric
    excess from acetaldehyde alone and 46 ± 1% from pyruvate plus acetaldehyde.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: commercial-thesis
  kind: primary_source
  reference: University of Warwick, Stephen Bornemann, deposit 110304. https://wrap.warwick.ac.uk/id/eprint/110304/
  locator: Original institutional PDF, printed p. 95 Table 2.9 and p. 139 preparation
    and analytical methods.
  support: supports
  snapshot_sha256: a11dd662302ea4d5e829b9707883de409306e400107ad98081181f8d28d0b5dd
  summary: The thesis identifies the as-supplied 12 U/mg commercial enzyme, distinct
    from the additionally gel-filtered stock. The triplicate measurements directly
    corroborate the later article’s table.
  accessed_at: '2026-12-15T18:43:30.030763Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Fifteen material edges now distinguish direct assays of acetaldehyde alone
    from assays with both pyruvate and acetaldehyde. Chromatography verified acetoin,
    and a commercial preparation yielded an R-enriched product. The separate recombinant
    Pdc1 mixed-substrate assignment remains supported.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - wt-carboligation
  - wt-gene-lineage
  - variant-provenance
  - d28a-coordinates
  - e477q-coordinates
  - pdc1-allelic-fermentation
  - brewing-aldehyde
  - commercial-chiral
  - commercial-thesis
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The two-substrate and acetaldehyde-only inputs and their product edges
    carry preparation-specific evidence. Published sample times and chiral measurements
    distinguish R enantiomeric excess from absolute acetoin yield. The graph retains
    the formal coefficients, individual activity nodes and stereochemically unspecified
    chemical. Chen and Jordan compared chromatographic products to authentic acetoin
    and enzyme-free controls. The original methods identify an ion-exchange-purified
    brewer’s yeast PDC. Bornemann et al. distinguished commercial yeast and bacterial
    preparations. The first author’s original Warwick dissertation verifies the commercial
    preparation and the tabulated determinations. The earlier recombinant, structural
    and whole-cell evidence retains its individual provenance.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - wt-carboligation
  - wt-gene-lineage
  - variant-provenance
  - d28a-coordinates
  - e477q-coordinates
  - pdc1-allelic-fermentation
  - brewing-aldehyde
  - commercial-chiral
  - commercial-thesis
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Carry forward the open isozyme-carboligation finding and its action. The
    brewing preparations identify the chemistry for both substrate regimes. The only
    directly supported isozyme and route combination remains recombinant Pdc1 with
    mixed substrates.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - wt-carboligation
  - wt-gene-lineage
  - variant-provenance
  - d28a-coordinates
  - e477q-coordinates
  - pdc1-allelic-fermentation
  - brewing-aldehyde
  - commercial-chiral
  - commercial-thesis
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - projection
findings:
- finding_id: isozyme-carboligation
  issue_key: acetoin-20261212-isozyme-carboligation
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve the five remaining isozyme-specific acetoin side reactions
  description: Purified brewer’s yeast PDC and a commercial Saccharomyces preparation
    produced acetoin in the substrate-discriminating assays. Their gene products were
    unassigned. The predecessor’s recombinant Pdc1 evidence supports pyruvate plus
    acetaldehyde. Direct Pdc1 activity with two acetaldehydes and both routes for
    individually identified Pdc5 and Pdc6 remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  field_paths:
  - mechanistic_edges[id=edge-014]
  - mechanistic_edges[id=edge-034]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-056]
  - mechanistic_edges[id=edge-062]
  - mechanistic_edges[id=edge-069]
  evidence_ids:
  - native
  - brewing-aldehyde
  - commercial-chiral
  - commercial-thesis
  - wt-carboligation
  - wt-gene-lineage
  - predecessor
  normalization_reason: The product, controls and substrate regimes strengthen the
    chemical assignments. Yeast supplier, purification, apparent subunit mass and
    stereochemical measurements do not identify the S288C gene product.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T202638Z-pyruvate-acetoin-yeast-causal-graph
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-acetoin-pdc1-mixed-carboligation
    finding_id: isozyme-carboligation
actions:
- action_id: resolve-carboligation
  description: Retain the two-acetaldehyde and mixed-substrate evidence for the historical
    preparations. Find isozyme-identified WT forward assays for Pdc1 with two acetaldehydes
    and for both acetoin-forming reactions with Pdc5 and Pdc6.
  finding_ids:
  - isozyme-carboligation
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Separate PDC isozyme decarboxylation from acetoin carboligation evidence.
  - Persist justified changes through native history and save a successor scientific
    review.
limitations:
- The 2001 original publisher-PDF bytes remained unavailable from the checked direct
  routes. The source artifact binds a selected and attributed reading of publicly
  indexed original pages. The independently authenticated PNAS original identifies
  the construct.
- The crystal sequences contain reported and observed changes relative to the current
  S288C issuer. Historical WT donor strain, full WT assay sequence, and in-vivo flux
  remain unmeasured.
- CEN.PK whole-cell fermentation includes metabolic alternatives and does not identify
  which two carbon donors formed the product. The K1 and flor-recombined 2D alleles
  retain their experimental scopes.
- The two historical brewer’s yeast preparations do not identify their PDC genes.
  The measured R enantiomeric excess is preparation-, substrate- and time-specific.
  Native S288C flux, compartmental activity and single-enantiomer formation remain
  unresolved.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-acetoin-pdc1-mixed-carboligation
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
