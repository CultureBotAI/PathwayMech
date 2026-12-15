# Scientific successor review of sphingolipid biosynthesis (yeast)

- Review: 20261215T143113Z-sphingolipid-yeast-gene-specific-lipid-assays
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Original figures and a table now distinguish the Ysr3 membrane assay, Ypc1 whole-cell turnover, and the Ydc1 membrane lipid measurement. The combined ceramidase finding remains open for exact direct turnover.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | data/pathways/sphingolipid-biosynthesis-yeast.yaml | maintained | sphingolipid biosynthesis (yeast) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

Original figures and a table now distinguish the Ysr3 membrane assay, Ypc1 whole-cell turnover, and the Ydc1 membrane lipid measurement. The combined ceramidase finding remains open for exact direct turnover.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

The three scoped experimental subjects carry explicit construct qualifiers. Independent graph projections preserve both PHS and DHS Lcb3 comparator edges, formal material roles, coefficients and source gene-assignment facts. The three experimental studies were inspected at original figure or table level. Each protein receives only the directly relevant preparation and readout. No single-molecule cleavage rate was inferred from a cellular pool.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

A gene-specific W303 membrane assay now supports a YSR3-associated increase in PHS-phosphate hydrolysis. The candidate describes endogenous LCB3 and the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C deletion phenotype remains unestablished. A defined hydroxylated phytoceramide band decreases in YPC1-overexpressing cells. The separate YDC1 membrane study reports Phyto-C26-Cer with unspecified acyl hydroxylation. A direct substrate-depletion/free-product experiment on chemically defined (2′R) substrate is outstanding for both paralogs.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### ceramidase-alpha-hydroxy-substrates: Ypc1 cellular evidence narrows the hydroxylated ceramide question; direct paralog-specific cleavage remains open

major / open / confirmed; issue key: sphingolipid-yeast-20261213-ceramidase-alpha-hydroxy-substrates.

A defined hydroxylated phytoceramide band decreases in YPC1-overexpressing cells. The separate YDC1 membrane study reports Phyto-C26-Cer with unspecified acyl hydroxylation. A direct substrate-depletion/free-product experiment on chemically defined (2′R) substrate is outstanding for both paralogs.

### ysr3-phytosphingosine-phosphate: The Ysr3 source assignment now has a PHS-phosphate membrane assay with explicit gene and preparation scope

major / resolved / confirmed; issue key: sphingolipid-yeast-20261213-ysr3-phytosphingosine-phosphate.

A gene-specific W303 membrane assay now supports a YSR3-associated increase in PHS-phosphate hydrolysis. The candidate describes endogenous LCB3 and the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C deletion phenotype remains unestablished.

Disposition: A gene-specific W303 membrane assay now supports a YSR3-associated increase in PHS-phosphate hydrolysis. The candidate describes endogenous LCB3 and the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C deletion phenotype remains unestablished.

## Recommended Actions And Acceptance Checks

### resolve-ceramidase-alpha-hydroxy-substrates

Keep open for direct forward turnover of the defined 2-hydroxy acyl phytoceramide by each separately assayed yeast paralog. Enzyme-independent concentration shifts remain possible.

- Verify enzyme, substrate hydroxylation/base state, organism, construct and assay direction.
- Bind exact inspected source evidence, regenerate outputs and save a successor scientific assessment.

### resolve-ysr3-phytosphingosine-phosphate

The gene-specific W303 membrane assay, exact labeled substrate, Δlbp2 and LBP1 controls support the qualified assignment. Purified protein would be required for a broader isolated-catalyst claim.

- Verify enzyme, substrate hydroxylation/base state, organism, construct and assay direction.
- Bind exact inspected source evidence, regenerate outputs and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/sphingolipid-biosynthesis-yeast.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 217 top-level edges, 0 detailed contexts, and 97 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T001050Z-sphingolipid-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | A gene-specific W303 membrane assay now supports a YSR3-associated increase in PHS-phosphate hydrolysis. The candidate describes endogenous LCB3 and the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C deletion phenotype remains unestablished. A defined hydroxylated phytoceramide band decreases in YPC1-overexpressing cells. The separate YDC1 membrane study reports Phyto-C26-Cer with unspecified acyl hydroxylation. A direct substrate-depletion/free-product experiment on chemically defined (2′R) substrate is outstanding for both paralogs. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The three scoped experimental subjects carry explicit construct qualifiers. Independent graph projections preserve both PHS and DHS Lcb3 comparator edges, formal material roles, coefficients and source gene-assignment facts. |
| mandala-fig3 | PMID:9419344; Original article, pp. 151–152 Methods and Results; p. 153 Figure 3A and p. 154 Figure 5C. | supports | Figure 3A uses labeled PHS-phosphate in log-phase membranes. YEpLBP2 increased activity above WT while Δlbp2 remained near WT. Figure 5C used sphingosine phosphate. |
| ysr3-identity | UniProtKB:P23501; $.genes[0] and $.comments[1].reaction.name, entry 174. | supports | LBP2 and YSR3 identify the same YKR053C gene product. The reviewed catalytic equation gives DHS-phosphate. |
| voynova-fig2 | PMID:26432633; Published PDF, p. 1205, Fig. 2B legend, YPC1-overexpressing cells and free 24:0;1 and 26:0;1 species; p. 1212 discussion of free-fatty-acid interpretation. | supports | Overexpressing cells accumulate free monohydroxylated C24 and C26 fatty acids. Free fatty acids are pool measurements and the authors discuss alternative fates. |
| voynova-figs2 | DOI:10.1128/EC.00117-15; BioStudies S-EPMC4664882, EC.00117-15_zek999094496so1.pdf, Table S1 p. 3 and Fig. S2A/B p. 8, vector lanes 1–2 and YPC1 lanes 7–8. | supports | In untreated cells the PHS-C26OH TLC band accounted for about 4.5% with vector and 1.4% with YPC1. These are plotted estimates of [14C]serine-labeled lipid fractions. Genotype-dependent mobility supported the band assignment. |
| aerts-table1 | PMID:18500447; Original paper, p. 1934 yeast strain and lipid analysis, p. 1935 Table 1, Phyto-C26-Cer column, pYES2 and pYES2-YDC1 rows. | supports | The membrane lipid concentration decreased from 13.74 ± 2.27 to 8.79 ± 0.65 pmol/µmol Pi with YDC1 overexpression. The column gives acyl length and base class but does not specify fatty-acyl 2-hydroxylation. |
| ypc1-record | UniProtKB:P38298; $.comments[3,5].reaction.name, reviewed entry 172. | supports | The explicit N-palmitoyl phytoceramide has an unsubstituted acyl chain. The generic N-acyl reaction is broader. |
| ydc1-record | UniProtKB:Q02896; $.comments[1,2,3].reaction.name, reviewed entry 181. | supports | The three catalytic fields use sphinganine class chemistry; none identifies the exact hydroxy-phytoceramide turnover. |
| source-model | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1; GO-CAM /facts/54, /facts/131, /facts/164 with their typed subject and object individuals. | supports | The three gene assignments derive from three separate source facts. Both original ceramidase material inputs were normalized more specifically in the preceding curation. |
| reverse-comparator | PMID:24866405; Voynova 2014 main PDF, Figs. 5a–c and accompanying text; Supplementary Fig. S4 discussed in the labeling results. | supports | The Ypc1 reverse reaction and double deletion labeling results do not establish direct forward cleavage by either single enzyme. |

## Limits And Additional Notes

- This scientific self-review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- PHS-C26OH identity was assigned from TLC migration against hydroxylase-mutant lipid profiles. The measurements establish cellular labeling changes and do not resolve stereochemistry or direct single-enzyme flux.
- Ysr3 evidence comes from W303 preparations retaining LCB3. Figure 5C is a sphingosine phosphate assay. The 2015 Lcb3 membrane experiment remains scoped to Lcb3.
- The published Ydc1 table leaves fatty-acyl hydroxylation unspecified. The earlier 2014 study measured the reverse reaction or a double-deletion phenotype.
- The predecessor limitations concerning transport boundaries, Scs7 metal occupancy, complex stoichiometry and unavailable historical original sources remain applicable.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-sphingolipid-yeast-gene-specific-lipid-assays
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of sphingolipid biosynthesis (yeast)
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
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
summary: Original figures and a table now distinguish the Ysr3 membrane assay, Ypc1
  whole-cell turnover, and the Ydc1 membrane lipid measurement. The combined ceramidase
  finding remains open for exact direct turnover.
source:
  git_revision: 55efc0b5d23d60b71dfcc3681438f9ff54771012
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e51da6a8a7b52f3eb58b316a5f4ce1e3582dad89180e97674028061bd132f2c0
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    sha256: 3bd0d315df5d0fdbda5d3662115294bda5586f5a40a069b2adb3ce486588cde1
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261215T001050Z-sphingolipid-yeast-causal-graph/review.yaml
    sha256: 50bd26c5e38d319b87d7769d61c9e40e70a18ad448636433bc833c73926416c6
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
- target_id: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
  label: sphingolipid biosynthesis (yeast)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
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
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/sphingolipid-biosynthesis-yeast.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 3bd0d315df5d0fdbda5d3662115294bda5586f5a40a069b2adb3ce486588cde1
  summary: The current native record has 217 top-level edges, 0 detailed contexts,
    and 97 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T001050Z-sphingolipid-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 50bd26c5e38d319b87d7769d61c9e40e70a18ad448636433bc833c73926416c6
  summary: A gene-specific W303 membrane assay now supports a YSR3-associated increase
    in PHS-phosphate hydrolysis. The candidate describes endogenous LCB3 and the near-WT
    Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C deletion
    phenotype remains unestablished. A defined hydroxylated phytoceramide band decreases
    in YPC1-overexpressing cells. The separate YDC1 membrane study reports Phyto-C26-Cer
    with unspecified acyl hydroxylation. A direct substrate-depletion/free-product
    experiment on chemically defined (2′R) substrate is outstanding for both paralogs.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
  summary: The three scoped experimental subjects carry explicit construct qualifiers.
    Independent graph projections preserve both PHS and DHS Lcb3 comparator edges,
    formal material roles, coefficients and source gene-assignment facts.
- evidence_id: mandala-fig3
  kind: primary_source
  reference: PMID:9419344
  locator: Original article, pp. 151–152 Methods and Results; p. 153 Figure 3A and
    p. 154 Figure 5C.
  summary: Figure 3A uses labeled PHS-phosphate in log-phase membranes. YEpLBP2 increased
    activity above WT while Δlbp2 remained near WT. Figure 5C used sphingosine phosphate.
  snapshot_sha256: a39a795a72974f3a45f7ee2593d701cf2b7a53a440a8e4cce9ecef14cb3ac952
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: ysr3-identity
  kind: primary_source
  reference: UniProtKB:P23501
  locator: $.genes[0] and $.comments[1].reaction.name, entry 174.
  summary: LBP2 and YSR3 identify the same YKR053C gene product. The reviewed catalytic
    equation gives DHS-phosphate.
  snapshot_sha256: fdaca8983447dd68131f9e249365cbbfa900cd4eefb7f31fca3503b074c31cc9
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: voynova-fig2
  kind: primary_source
  reference: PMID:26432633
  locator: Published PDF, p. 1205, Fig. 2B legend, YPC1-overexpressing cells and free
    24:0;1 and 26:0;1 species; p. 1212 discussion of free-fatty-acid interpretation.
  summary: Overexpressing cells accumulate free monohydroxylated C24 and C26 fatty
    acids. Free fatty acids are pool measurements and the authors discuss alternative
    fates.
  snapshot_sha256: 63d03f213021f48e233ef4ca8494e8c4eee5903406facae075ff5c6c844e5c69
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: voynova-figs2
  kind: primary_source
  reference: DOI:10.1128/EC.00117-15
  locator: BioStudies S-EPMC4664882, EC.00117-15_zek999094496so1.pdf, Table S1 p.
    3 and Fig. S2A/B p. 8, vector lanes 1–2 and YPC1 lanes 7–8.
  summary: In untreated cells the PHS-C26OH TLC band accounted for about 4.5% with
    vector and 1.4% with YPC1. These are plotted estimates of [14C]serine-labeled
    lipid fractions. Genotype-dependent mobility supported the band assignment.
  snapshot_sha256: 4ecb126716c05c42a950db4286ba28da1d99af7e8e91298235e72f1be9648ae4
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: aerts-table1
  kind: primary_source
  reference: PMID:18500447
  locator: Original paper, p. 1934 yeast strain and lipid analysis, p. 1935 Table
    1, Phyto-C26-Cer column, pYES2 and pYES2-YDC1 rows.
  summary: The membrane lipid concentration decreased from 13.74 ± 2.27 to 8.79 ±
    0.65 pmol/µmol Pi with YDC1 overexpression. The column gives acyl length and base
    class but does not specify fatty-acyl 2-hydroxylation.
  snapshot_sha256: 46cd389ca11bd1f0566a3d76592cfab34add0039891808afc0e1ae6a34226e27
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: ypc1-record
  kind: primary_source
  reference: UniProtKB:P38298
  locator: $.comments[3,5].reaction.name, reviewed entry 172.
  summary: The explicit N-palmitoyl phytoceramide has an unsubstituted acyl chain.
    The generic N-acyl reaction is broader.
  snapshot_sha256: 622aedda169c3a5e78c4241fa418eec8e236da83b165d3f258cd64e7045f1a22
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: ydc1-record
  kind: primary_source
  reference: UniProtKB:Q02896
  locator: $.comments[1,2,3].reaction.name, reviewed entry 181.
  summary: The three catalytic fields use sphinganine class chemistry; none identifies
    the exact hydroxy-phytoceramide turnover.
  snapshot_sha256: 7ede7b4564c0cfae68db5ad2928232ccfbc7e8ac221bbe5a5aa6f0b5978158d9
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: source-model
  kind: primary_source
  reference: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  locator: GO-CAM /facts/54, /facts/131, /facts/164 with their typed subject and object
    individuals.
  summary: The three gene assignments derive from three separate source facts. Both
    original ceramidase material inputs were normalized more specifically in the preceding
    curation.
  snapshot_sha256: 1227bd20f70b90a2d75617ad39e57aee97c0e916af70e54d801b096423686bc2
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: reverse-comparator
  kind: primary_source
  reference: PMID:24866405
  locator: Voynova 2014 main PDF, Figs. 5a–c and accompanying text; Supplementary
    Fig. S4 discussed in the labeling results.
  summary: The Ypc1 reverse reaction and double deletion labeling results do not establish
    direct forward cleavage by either single enzyme.
  snapshot_sha256: 571f45b3f77ef5803705da5e4795fef44df5b0046294029049621b676404e79d
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Original figures and a table now distinguish the Ysr3 membrane assay, Ypc1
    whole-cell turnover, and the Ydc1 membrane lipid measurement. The combined ceramidase
    finding remains open for exact direct turnover.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - mandala-fig3
  - ysr3-identity
  - voynova-fig2
  - voynova-figs2
  - aerts-table1
  - ypc1-record
  - ydc1-record
  - source-model
  - reverse-comparator
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The three scoped experimental subjects carry explicit construct qualifiers.
    Independent graph projections preserve both PHS and DHS Lcb3 comparator edges,
    formal material roles, coefficients and source gene-assignment facts. The three
    experimental studies were inspected at original figure or table level. Each protein
    receives only the directly relevant preparation and readout. No single-molecule
    cleavage rate was inferred from a cellular pool.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - mandala-fig3
  - ysr3-identity
  - voynova-fig2
  - voynova-figs2
  - aerts-table1
  - ypc1-record
  - ydc1-record
  - source-model
  - reverse-comparator
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: A gene-specific W303 membrane assay now supports a YSR3-associated increase
    in PHS-phosphate hydrolysis. The candidate describes endogenous LCB3 and the near-WT
    Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous S288C deletion
    phenotype remains unestablished. A defined hydroxylated phytoceramide band decreases
    in YPC1-overexpressing cells. The separate YDC1 membrane study reports Phyto-C26-Cer
    with unspecified acyl hydroxylation. A direct substrate-depletion/free-product
    experiment on chemically defined (2′R) substrate is outstanding for both paralogs.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - native
  - mandala-fig3
  - ysr3-identity
  - voynova-fig2
  - voynova-figs2
  - aerts-table1
  - ypc1-record
  - ydc1-record
  - source-model
  - reverse-comparator
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - projection
findings:
- finding_id: ceramidase-alpha-hydroxy-substrates
  issue_key: sphingolipid-yeast-20261213-ceramidase-alpha-hydroxy-substrates
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Ypc1 cellular evidence narrows the hydroxylated ceramide question; direct
    paralog-specific cleavage remains open
  description: A defined hydroxylated phytoceramide band decreases in YPC1-overexpressing
    cells. The separate YDC1 membrane study reports Phyto-C26-Cer with unspecified
    acyl hydroxylation. A direct substrate-depletion/free-product experiment on chemically
    defined (2′R) substrate is outstanding for both paralogs.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  field_paths:
  - mechanistic_edges.edge-132
  - mechanistic_edges.edge-165
  - mechanistic_edges.edge-052
  - mechanistic_edges.edge-160
  evidence_ids:
  - native
  - predecessor
  - voynova-fig2
  - voynova-figs2
  - aerts-table1
  - ypc1-record
  - ydc1-record
  - source-model
  - reverse-comparator
  normalization_reason: Retain the source catalytic facts, distinguish the Ypc1-specific
    band from the acyl-unspecified Ydc1 pool, and require paired substrate/product
    measurements for direct turnover.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T001050Z-sphingolipid-yeast-causal-graph
    finding_id: ceramidase-alpha-hydroxy-substrates
- finding_id: ysr3-phytosphingosine-phosphate
  issue_key: sphingolipid-yeast-20261213-ysr3-phytosphingosine-phosphate
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The Ysr3 source assignment now has a PHS-phosphate membrane assay with explicit
    gene and preparation scope
  description: A gene-specific W303 membrane assay now supports a YSR3-associated
    increase in PHS-phosphate hydrolysis. The candidate describes endogenous LCB3
    and the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous
    S288C deletion phenotype remains unestablished.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  field_paths:
  - mechanistic_edges.edge-055
  evidence_ids:
  - native
  - predecessor
  - mandala-fig3
  - ysr3-identity
  - source-model
  normalization_reason: Resolve the active native scope defect under gene-specific
    membrane evidence. Treat isolated-enzyme specificity as an experimental limitation
    outside the qualified assertion.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T001050Z-sphingolipid-yeast-causal-graph
    finding_id: ysr3-phytosphingosine-phosphate
  disposition_reason: A gene-specific W303 membrane assay now supports a YSR3-associated
    increase in PHS-phosphate hydrolysis. The candidate describes endogenous LCB3
    and the near-WT Δlbp2 result. An isolated-Ysr3 activity or a positive endogenous
    S288C deletion phenotype remains unestablished.
actions:
- action_id: resolve-ceramidase-alpha-hydroxy-substrates
  description: Keep open for direct forward turnover of the defined 2-hydroxy acyl
    phytoceramide by each separately assayed yeast paralog. Enzyme-independent concentration
    shifts remain possible.
  finding_ids:
  - ceramidase-alpha-hydroxy-substrates
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme, substrate hydroxylation/base state, organism, construct and assay
    direction.
  - Bind exact inspected source evidence, regenerate outputs and save a successor
    scientific assessment.
- action_id: resolve-ysr3-phytosphingosine-phosphate
  description: The gene-specific W303 membrane assay, exact labeled substrate, Δlbp2
    and LBP1 controls support the qualified assignment. Purified protein would be
    required for a broader isolated-catalyst claim.
  finding_ids:
  - ysr3-phytosphingosine-phosphate
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme, substrate hydroxylation/base state, organism, construct and assay
    direction.
  - Bind exact inspected source evidence, regenerate outputs and save a successor
    scientific assessment.
limitations:
- This scientific self-review used the applied record. The regenerated pathway page
  and KGX export were checked, and the required repository checks passed.
- PHS-C26OH identity was assigned from TLC migration against hydroxylase-mutant lipid
  profiles. The measurements establish cellular labeling changes and do not resolve
  stereochemistry or direct single-enzyme flux.
- Ysr3 evidence comes from W303 preparations retaining LCB3. Figure 5C is a sphingosine
  phosphate assay. The 2015 Lcb3 membrane experiment remains scoped to Lcb3.
- The published Ydc1 table leaves fatty-acyl hydroxylation unspecified. The earlier
  2014 study measured the reverse reaction or a double-deletion phenotype.
- The predecessor limitations concerning transport boundaries, Scs7 metal occupancy,
  complex stoichiometry and unavailable historical original sources remain applicable.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T001050Z-sphingolipid-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
