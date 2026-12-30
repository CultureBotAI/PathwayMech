# Scientific successor review of mannose degradation

- Review: 20261215T184330Z-mannose-isoenzyme-segregant-growth
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T18:43:15.650707Z
- Finished UTC: 2026-12-15T18:43:30.030763Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Original plate phenotypes strengthen each of the three historical yeast kinase branches. Table 2 identifies separate P1-only and P2-only segregants and a glucokinase-positive double-hexokinase mutant that grew on mannose. A derivative deficient for all three tested activities failed to grow on mannose. Purified Hxk1 mannose activity, details of the separate historical phosphorylation comparison and the Hxk2 mannose assay coupling remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8d16bfe68a3c27297fe81cd5b11a8676d5192330.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1743 | data/pathways/mannose-degradation.yaml | maintained | mannose degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1743 | 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1743 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Original plate phenotypes strengthen each of the three historical yeast kinase branches. Table 2 identifies separate P1-only and P2-only segregants and a glucokinase-positive double-hexokinase mutant that grew on mannose. A derivative deficient for all three tested activities failed to grow on mannose. Purified Hxk1 mannose activity, details of the separate historical phosphorylation comparison and the Hxk2 mannose assay coupling remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The table distinguishes the three enzyme phenotypes by name and identifies mannose explicitly. Its legend resolves the two-day confluent growth and seven-day negative endpoint at 30 °C. D308 is assigned hxk1-2 hxk2-2 in Table 1. In the Discussion the authors associate restoration of either hexokinase or glucokinase activity with restored growth on mannose in revertants. Independent data include a strain-level phosphorylation ranking and, for Hxk2, purified-protein mannose kinetic values. The 18-page Genetics paper supplies the original plate and genotype tables, genetic assignments, growth conditions and reversion interpretation. The different Archives of Biochemistry and Biophysics paper is represented by its archived author abstract. Its partially purified fructose-to-glucose activity ratios cannot be used as purified mannose rates. Table II in the 1989 Hxk2 paper supplies a separate protein-level kinetic endpoint. Its Methods describe glucose-6-phosphate dehydrogenase and add phosphoglucose isomerase for fructose, leaving the mannose-specific coupling and product confirmation unresolved.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-1743.

Carry the previous hexokinase-mannose-assays finding and its action forward as open. Genetic discrimination of mannose growth now rests on Table 2. Isolated Hxk1 turnover and the details of the other study’s strain-level phosphorylation measurements require additional evidence.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### hexokinase-mannose-assays: Purified Hxk1 mannose chemistry and assay-specific coupling remain unresolved

major / open / confirmed; issue key: mannose-yeast-20261212-hexokinase-mannose.

Table 2 in the 1977 Genetics paper shows mannose growth by a P1-only segregant, a P2-only segregant and D308 retaining glucokinase. The plate scores identify whole-cell phenotypes. The distinct 1977 strain comparison reports faster mannose phosphorylation in P1-bearing strains but leaves the mannose assay design and purified rates unresolved. The 1989 Hxk2 measurements supply kinetic values for two protein constructs. Their mannose-specific coupling step and independent phosphate-product identification remain unverified.

## Recommended Actions And Acceptance Checks

### inspect-hexokinase-mannose-assays

Inspect the original Archives of Biochemistry and Biophysics mannose phosphorylation comparison (PMID:332086) or a direct, individually identified Hxk1 mannose turnover experiment. Establish strain or preparation, co-substrates, quantitative rates, normalization, product and coupling controls. Seek a preparation-specific description of the mannose readout for the 1989 Hxk2 measurements.

- Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate, controls and experimental conditions.
- Update through native curation/history, regenerate projections, pass required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/mannose-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 41 top-level edges, 0 detailed contexts, and 17 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-mannose-historical-isozyme-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Carry the previous hexokinase-mannose-assays finding and its action forward as open. Genetic discrimination of mannose growth now rests on Table 2. Isolated Hxk1 turnover and the details of the other study’s strain-level phosphorylation measurements require additional evidence. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The table distinguishes the three enzyme phenotypes by name and identifies mannose explicitly. Its legend resolves the two-day confluent growth and seven-day negative endpoint at 30 °C. D308 is assigned hxk1-2 hxk2-2 in Table 1. In the Discussion the authors associate restoration of either hexokinase or glucokinase activity with restored growth on mannose in revertants. Independent data include a strain-level phosphorylation ranking and, for Hxk2, purified-protein mannose kinetic values. |
| 1977-genetics-growth | PMID:17248750; Publisher PDF, printed pp. 727–730, Tables 1–2 and their legends, and pp. 742–743, reversion results. DOI 10.1093/genetics/86.4.727. | supports | P1+ P2− GK− and P1− P2+ GK− segregants and the glucokinase-positive double-hexokinase mutant D308 each had confluent growth on mannose-supplemented YEP agar in two days. The strain deficient for all three tested activities grew on galactose and showed no visible growth on mannose after seven days. HXK1 and HXK2 encode P1 and P2, respectively, in the authors’ genetic interpretation. |
| 1977-isozyme-strains | PMID:332086; Indian Academy of Sciences item 31314, archived authors’ abstract, single-enzyme genetic crosses and P1 versus P2 strain result. DOI 10.1016/0003-9861(77)90544-6. | supports | The abstract reports the mannose phosphorylation ranking for strains carrying one hexokinase. The partially purified enzyme ratios concern fructose relative to glucose. Quantitative mannose kinetics and assay conditions are unavailable from the inspected source. |
| 1989-hxk2-assay-recheck | PMID:2674934; Original publisher PDF, printed p. 220 assay Methods, pp. 221–222, Table II with footnotes, Table IV and its footnote. | supports | Table II gives mannose Km and activity for purified wild-type Hxk2 and the first-15-residue deletion. Table IV uses fructose for the activity measurements even for cells grown on mannose. The stated assay method does not specify how mannose 6-phosphate enters the reported glucose-6-phosphate detection system. |

## Limits And Additional Notes

- Table 2 identifies the P1+ P2− GK− and P1− P2+ GK− strains only as segregants. Their exact reference alleles, catalytic rates, intracellular fluxes and phosphate products cannot be reconstructed from the plate scores. The three tested historical activities do not exhaust every kinase under other conditions.
- The 1977 ranking and purified fructose/glucose comparisons remain bounded to the separate IAS abstract. The 1989 Hxk2 product-coupling question, native Emi2 contribution and endogenous branch fluxes remain open.
- This is a prospective agent assessment of the current thirty-record native baseline. Its actual canonical predecessor review and pushed revision must be verified at group preparation.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T184330Z-mannose-isoenzyme-segregant-growth
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of mannose degradation
started_at: '2026-12-15T18:43:15.650707Z'
finished_at: '2026-12-15T18:43:30.030763Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: Original plate phenotypes strengthen each of the three historical yeast kinase
  branches. Table 2 identifies separate P1-only and P2-only segregants and a glucokinase-positive
  double-hexokinase mutant that grew on mannose. A derivative deficient for all three
  tested activities failed to grow on mannose. Purified Hxk1 mannose activity, details
  of the separate historical phosphorylation comparison and the Hxk2 mannose assay
  coupling remain open.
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
  - path: data/pathways/mannose-degradation.yaml
    sha256: c4cf8cdde67a60b2befd7034e7a094192ac1bf29f38cca6af4178cb129ab4577
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
    sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
    role: context
  - path: reviews/structured/20261215T143113Z-mannose-historical-isozyme-followup/review.yaml
    sha256: 9b370277799bea1148d41b4fa2ef18f2909d580bc1880a6daf21a5618ba25e86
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
- target_id: gomodel:YeastPathways_PWY3O-1743
  path: data/pathways/mannose-degradation.yaml
  label: mannose degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-1743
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
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36)
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/mannose-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: c4cf8cdde67a60b2befd7034e7a094192ac1bf29f38cca6af4178cb129ab4577
  summary: The current native record has 41 top-level edges, 0 detailed contexts,
    and 17 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-mannose-historical-isozyme-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: context_only
  snapshot_sha256: 9b370277799bea1148d41b4fa2ef18f2909d580bc1880a6daf21a5618ba25e86
  summary: Carry the previous hexokinase-mannose-assays finding and its action forward
    as open. Genetic discrimination of mannose growth now rests on Table 2. Isolated
    Hxk1 turnover and the details of the other study’s strain-level phosphorylation
    measurements require additional evidence.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743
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
  summary: The table distinguishes the three enzyme phenotypes by name and identifies
    mannose explicitly. Its legend resolves the two-day confluent growth and seven-day
    negative endpoint at 30 °C. D308 is assigned hxk1-2 hxk2-2 in Table 1. In the
    Discussion the authors associate restoration of either hexokinase or glucokinase
    activity with restored growth on mannose in revertants. Independent data include
    a strain-level phosphorylation ranking and, for Hxk2, purified-protein mannose
    kinetic values.
- evidence_id: 1977-genetics-growth
  kind: primary_source
  reference: PMID:17248750
  locator: Publisher PDF, printed pp. 727–730, Tables 1–2 and their legends, and pp.
    742–743, reversion results. DOI 10.1093/genetics/86.4.727.
  support: supports
  snapshot_sha256: b3092269762ca857af20c1f9271d29ec3d699abf738556d165b0ddd5c74d5201
  summary: P1+ P2− GK− and P1− P2+ GK− segregants and the glucokinase-positive double-hexokinase
    mutant D308 each had confluent growth on mannose-supplemented YEP agar in two
    days. The strain deficient for all three tested activities grew on galactose and
    showed no visible growth on mannose after seven days. HXK1 and HXK2 encode P1
    and P2, respectively, in the authors’ genetic interpretation.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: 1977-isozyme-strains
  kind: primary_source
  reference: PMID:332086
  locator: Indian Academy of Sciences item 31314, archived authors’ abstract, single-enzyme
    genetic crosses and P1 versus P2 strain result. DOI 10.1016/0003-9861(77)90544-6.
  support: supports
  snapshot_sha256: a64be2f6587950ed14b97238728159e42bc6bcc783d4dd491551e65ea3a0d6c5
  summary: The abstract reports the mannose phosphorylation ranking for strains carrying
    one hexokinase. The partially purified enzyme ratios concern fructose relative
    to glucose. Quantitative mannose kinetics and assay conditions are unavailable
    from the inspected source.
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: 1989-hxk2-assay-recheck
  kind: primary_source
  reference: PMID:2674934
  locator: Original publisher PDF, printed p. 220 assay Methods, pp. 221–222, Table
    II with footnotes, Table IV and its footnote.
  support: supports
  snapshot_sha256: e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  summary: Table II gives mannose Km and activity for purified wild-type Hxk2 and
    the first-15-residue deletion. Table IV uses fructose for the activity measurements
    even for cells grown on mannose. The stated assay method does not specify how
    mannose 6-phosphate enters the reported glucose-6-phosphate detection system.
  accessed_at: '2026-12-15T18:43:30.030763Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Original plate phenotypes strengthen each of the three historical yeast
    kinase branches. Table 2 identifies separate P1-only and P2-only segregants and
    a glucokinase-positive double-hexokinase mutant that grew on mannose. A derivative
    deficient for all three tested activities failed to grow on mannose. Purified
    Hxk1 mannose activity, details of the separate historical phosphorylation comparison
    and the Hxk2 mannose assay coupling remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - 1977-genetics-growth
  - 1977-isozyme-strains
  - 1989-hxk2-assay-recheck
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The table distinguishes the three enzyme phenotypes by name and identifies
    mannose explicitly. Its legend resolves the two-day confluent growth and seven-day
    negative endpoint at 30 °C. D308 is assigned hxk1-2 hxk2-2 in Table 1. In the
    Discussion the authors associate restoration of either hexokinase or glucokinase
    activity with restored growth on mannose in revertants. Independent data include
    a strain-level phosphorylation ranking and, for Hxk2, purified-protein mannose
    kinetic values. The 18-page Genetics paper supplies the original plate and genotype
    tables, genetic assignments, growth conditions and reversion interpretation. The
    different Archives of Biochemistry and Biophysics paper is represented by its
    archived author abstract. Its partially purified fructose-to-glucose activity
    ratios cannot be used as purified mannose rates. Table II in the 1989 Hxk2 paper
    supplies a separate protein-level kinetic endpoint. Its Methods describe glucose-6-phosphate
    dehydrogenase and add phosphoglucose isomerase for fructose, leaving the mannose-specific
    coupling and product confirmation unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - 1977-genetics-growth
  - 1977-isozyme-strains
  - 1989-hxk2-assay-recheck
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Carry the previous hexokinase-mannose-assays finding and its action forward
    as open. Genetic discrimination of mannose growth now rests on Table 2. Isolated
    Hxk1 turnover and the details of the other study’s strain-level phosphorylation
    measurements require additional evidence.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - 1977-genetics-growth
  - 1977-isozyme-strains
  - 1989-hxk2-assay-recheck
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - projection
findings:
- finding_id: hexokinase-mannose-assays
  issue_key: mannose-yeast-20261212-hexokinase-mannose
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Purified Hxk1 mannose chemistry and assay-specific coupling remain unresolved
  description: Table 2 in the 1977 Genetics paper shows mannose growth by a P1-only
    segregant, a P2-only segregant and D308 retaining glucokinase. The plate scores
    identify whole-cell phenotypes. The distinct 1977 strain comparison reports faster
    mannose phosphorylation in P1-bearing strains but leaves the mannose assay design
    and purified rates unresolved. The 1989 Hxk2 measurements supply kinetic values
    for two protein constructs. Their mannose-specific coupling step and independent
    phosphate-product identification remain unverified.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  field_paths:
  - mechanistic_edges[edge-009]
  - mechanistic_edges[edge-023]
  - mechanistic_edges[edge-027]
  evidence_ids:
  - native
  - 1977-genetics-growth
  - 1977-isozyme-strains
  - 1989-hxk2-assay-recheck
  - predecessor
  normalization_reason: Whole-cell growth, comparative phosphorylation rates in historical
    strains and kinetic measurements in isolated protein are separate experimental
    endpoints. Preserve each finding occurrence and the relevant experimental scope.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101442Z-mannose-yeast-causal-graph
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-mannose-evidence-followup
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-mannose-primary-followup
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-mannose-historical-isozyme-followup
    finding_id: hexokinase-mannose-assays
actions:
- action_id: inspect-hexokinase-mannose-assays
  description: Inspect the original Archives of Biochemistry and Biophysics mannose
    phosphorylation comparison (PMID:332086) or a direct, individually identified
    Hxk1 mannose turnover experiment. Establish strain or preparation, co-substrates,
    quantitative rates, normalization, product and coupling controls. Seek a preparation-specific
    description of the mannose readout for the 1989 Hxk2 measurements.
  finding_ids:
  - hexokinase-mannose-assays
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate,
    controls and experimental conditions.
  - Update through native curation/history, regenerate projections, pass required
    checks and save a successor scientific assessment.
limitations:
- Table 2 identifies the P1+ P2− GK− and P1− P2+ GK− strains only as segregants. Their
  exact reference alleles, catalytic rates, intracellular fluxes and phosphate products
  cannot be reconstructed from the plate scores. The three tested historical activities
  do not exhaust every kinase under other conditions.
- The 1977 ranking and purified fructose/glucose comparisons remain bounded to the
  separate IAS abstract. The 1989 Hxk2 product-coupling question, native Emi2 contribution
  and endogenous branch fluxes remain open.
- This is a prospective agent assessment of the current thirty-record native baseline.
  Its actual canonical predecessor review and pushed revision must be verified at
  group preparation.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-mannose-historical-isozyme-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
