# Scientific successor review of mannose degradation

- Review: 20261215T214147Z-mannose-commercial-pii-kinetics
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The commercial Sigma PII enzyme yielded quantitative mannose and mannose 6-phosphate kinetics with different nucleotide readouts. A separately fractionated G-517 glucokinase had a reported mannose Km and a two-isomerase coupling assay. The single-isozyme growth and strain-rate experiments remain distinct. Purified Hxk1 mannose kinetics remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1743 | data/pathways/mannose-degradation.yaml | maintained | mannose degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1743 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1743 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The commercial Sigma PII enzyme yielded quantitative mannose and mannose 6-phosphate kinetics with different nucleotide readouts. A separately fractionated G-517 glucokinase had a reported mannose Km and a two-isomerase coupling assay. The single-isozyme growth and strain-rate experiments remain distinct. Purified Hxk1 mannose kinetics remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Viola et al. measured forward ADP and reverse ATP with the commercial C-302 preparation. Bianconi identifies C-302 as PII/Hxk2 and C-301 as PI/Hxk1. Fernández et al. specify the coupled assay and ATP-omission blank for their historical G-517 fractions. Their quantified mannose result belongs to glucokinase. The original 1982 Tables I–II give distinct direction-specific maximum-rate references and constants. The forward experiment measured ADP formation and the reverse assay used D-mannose 6-phosphate as the supplied substrate. Neither separately identified the new sugar product. The 2003 original establishes commercial type; its own calorimetry used glucose. The five-page original of the 1985 study verifies the authors’ assay, glucokinase mannose result, Figure 1 and Table 1. The 1989 Hxk2 assay has its own preparation and coupling limits.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-1743.

Carry the previous hexokinase-mannose-assays finding forward as open. The commercial PII measurements clarify one preparation’s nucleotide-side readouts. Neither those data nor the G-517 glucokinase fraction provide purified Hxk1 mannose turnover or fill the separate 1989 Hxk2 product-detection gap.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### hexokinase-mannose-assays: Purified Hxk1 mannose kinetics and product verification in specific Hxk2 preparations remain unresolved

major / open / confirmed; issue key: mannose-yeast-20261212-hexokinase-mannose.

The 1982 commercial PII study gives forward and reverse kinetics with explicit nucleotide-side readouts. It supplies no independent identification of the newly formed sugar products. The detailed 1985 G-517 mannose result applies only to glucokinase. The 1977 strain ranking and mannose growth experiments do not provide Hxk1 protein kinetics. The distinct 1989 Hxk2 preparations retain their unsolved mannose-specific coupling and product question.

## Recommended Actions And Acceptance Checks

### inspect-hexokinase-mannose-assays

Seek direct purified Hxk1 mannose turnover with preparation, donor, kinetic values and product detection. Inspect the separate 1977 strain phosphorylation source and establish the mannose-specific detection and product controls used with the 1989 Hxk2 preparations.

- Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate, controls and experimental conditions.
- Update through native curation/history, regenerate projections, pass required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/mannose-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 41 top-level edges, 0 detailed contexts, and 19 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T184330Z-mannose-isoenzyme-segregant-growth/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Carry the previous hexokinase-mannose-assays finding forward as open. The commercial PII measurements clarify one preparation’s nucleotide-side readouts. Neither those data nor the G-517 glucokinase fraction provide purified Hxk1 mannose turnover or fill the separate 1989 Hxk2 product-detection gap. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Viola et al. measured forward ADP and reverse ATP with the commercial C-302 preparation. Bianconi identifies C-302 as PII/Hxk2 and C-301 as PI/Hxk1. Fernández et al. specify the coupled assay and ATP-omission blank for their historical G-517 fractions. Their quantified mannose result belongs to glucokinase. |
| 1977-genetics-growth | PMID:17248750; Publisher PDF, printed pp. 727–730, Tables 1–2 and their legends, and pp. 742–743, reversion results. DOI 10.1093/genetics/86.4.727. | supports | P1+ P2− GK− and P1− P2+ GK− segregants and the glucokinase-positive double-hexokinase mutant D308 each had confluent growth on mannose-supplemented YEP agar in two days. The strain deficient for all three tested activities grew on galactose and showed no visible growth on mannose after seven days. HXK1 and HXK2 encode P1 and P2, respectively, in the authors’ genetic interpretation. |
| 1977-isozyme-strains | PMID:332086; Indian Academy of Sciences item 31314, archived authors’ abstract, single-enzyme genetic crosses and P1 versus P2 strain result. DOI 10.1016/0003-9861(77)90544-6. | supports | The abstract reports the mannose phosphorylation ranking for strains carrying one hexokinase. The partially purified enzyme ratios concern fructose relative to glucose. Quantitative mannose kinetics and assay conditions are unavailable from the inspected source. |
| 1989-hxk2-assay-recheck | PMID:2674934; Original publisher PDF, printed p. 220 assay Methods, pp. 221–222, Table II with footnotes, Table IV and its footnote. | supports | Table II gives mannose Km and activity for purified wild-type Hxk2 and the first-15-residue deletion. Table IV uses fructose for the activity measurements even for cells grown on mannose. The stated assay method does not specify how mannose 6-phosphate enters the reported glucose-6-phosphate detection system. |
| 1982-c302-mannose | PMID:7041974; Printed pp. 1295–1297, Methods, Tables I–II and footnotes. | supports | Table II reports forward mannose Km 0.091 ± 0.005 mM and 42% relative velocity (glucose reference), with ADP measured via pyruvate kinase/lactate dehydrogenase. The reverse mannose-6-phosphate row has Km 0.66 ± 0.10 mM and 95% relative velocity (glucose-6-phosphate reference) with ATP detected via glycerol kinase/glycerophosphate dehydrogenase. |
| 2003-sigma-type | PMID:12611889; Printed pp. 18709–18710, abstract and Experimental Procedures, Materials. | supports | The two Sigma preparations are explicitly identified as C-301/PI and C-302/PII. The paper’s own quantitative calorimetric experiments used glucose. |
| 1985-native-glucokinase | PMID:3906028; Original publisher PDF, pp. 2706–2707, Methods, Results, Fig. 1 and Table 1. | supports | G-517 glucokinase showed a mannose Km of 0.04 mM using a phosphomannose isomerase/phosphoglucose isomerase/glucose-6-phosphate dehydrogenase assay. PI/PII were recognized according to fructose/glucose activity. Fig. 1 measured those two sugars. Table 1 gives percentages of total glucose-phosphorylating activity. |

## Limits And Additional Notes

- The 1982 commercial C-302 lot, strain, complete sequence and N-terminal state were unspecified. The independent commercial type mapping does not identify the assayed material as sequence-confirmed S288C protein. Forward and reverse rates had different reference substrates. The assay measured ADP or ATP and did not independently identify its sugar product or select a named anomer.
- The 1985 G-517/CECT 1317 glucokinase fraction was partially purified. Its coupled sugar-phosphate readout supplies no independent structural product identification and does not supply the missing 1989 Hxk2 readout.
- The single-isozyme growth genetics, the preserved abstract for the separate 1977 phosphorylation comparison, transcribed-gene measurements in DBY1315 and the two 1989 Hxk2 preparations retain their own experimental scopes. Purified Hxk1 mannose kinetics, exact historical alleles, endogenous Emi2 contribution and individual branch fluxes remain unmeasured.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-mannose-commercial-pii-kinetics
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of mannose degradation
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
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
summary: The commercial Sigma PII enzyme yielded quantitative mannose and mannose
  6-phosphate kinetics with different nucleotide readouts. A separately fractionated
  G-517 glucokinase had a reported mannose Km and a two-isomerase coupling assay.
  The single-isozyme growth and strain-rate experiments remain distinct. Purified
  Hxk1 mannose kinetics remain open.
source:
  git_revision: 7e93a88214a2a1c81f38f44eff803bf5368e6e35
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: c495577457528ccae271d3648fed8d33a6f695d29c10f37876f6f9ab7cb02a39
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 18d280aa3c0d9dc6d5b7c49419e117bc7b524739a0deba7835ab42a7b8ee80c2
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 01dac66c338590c04b9cdb43d6a148ceae7e189c0d6e703bfea5cad34f99b1b9
    role: context
  - path: data/pathways/mannose-degradation.yaml
    sha256: 6b7ae5726b48e005fb2de8b2ea454c5ad22bb244657d99d69eb04b3c214a4a1e
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T184330Z-mannose-isoenzyme-segregant-growth/review.yaml
    sha256: 9fcf8dff7ce6638acbb5f3350b36c8b59c2a1c8a7afa26f309baa17346c044b5
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: d74a41ee95659b8c2beab578e29f63568b8dfe761f050faabde27c1c4a9f9856
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 6bb972fb00127699599edb26c21c5b5115dc5bbb8e20597e218c0e34fa5fba17
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: d34c1af555125f17f65b91beb47fd16d3ecf69cbaa7ebda5acbacf0d1d28077b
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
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
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 6b7ae5726b48e005fb2de8b2ea454c5ad22bb244657d99d69eb04b3c214a4a1e
  summary: The current native record has 41 top-level edges, 0 detailed contexts,
    and 19 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T184330Z-mannose-isoenzyme-segregant-growth/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 9fcf8dff7ce6638acbb5f3350b36c8b59c2a1c8a7afa26f309baa17346c044b5
  summary: Carry the previous hexokinase-mannose-assays finding forward as open. The
    commercial PII measurements clarify one preparation’s nucleotide-side readouts.
    Neither those data nor the G-517 glucokinase fraction provide purified Hxk1 mannose
    turnover or fill the separate 1989 Hxk2 product-detection gap.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
  summary: Viola et al. measured forward ADP and reverse ATP with the commercial C-302
    preparation. Bianconi identifies C-302 as PII/Hxk2 and C-301 as PI/Hxk1. Fernández
    et al. specify the coupled assay and ATP-omission blank for their historical G-517
    fractions. Their quantified mannose result belongs to glucokinase.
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1982-c302-mannose
  kind: primary_source
  reference: PMID:7041974
  locator: Printed pp. 1295–1297, Methods, Tables I–II and footnotes.
  support: supports
  snapshot_sha256: 3e9893ea662248cbaa8e5af57ceba5c5b0fd1ec2b28de0b506b6294893d2cbab
  summary: Table II reports forward mannose Km 0.091 ± 0.005 mM and 42% relative velocity
    (glucose reference), with ADP measured via pyruvate kinase/lactate dehydrogenase.
    The reverse mannose-6-phosphate row has Km 0.66 ± 0.10 mM and 95% relative velocity
    (glucose-6-phosphate reference) with ATP detected via glycerol kinase/glycerophosphate
    dehydrogenase.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 2003-sigma-type
  kind: primary_source
  reference: PMID:12611889
  locator: Printed pp. 18709–18710, abstract and Experimental Procedures, Materials.
  support: supports
  snapshot_sha256: 6e43633dd67c62a2a19016224f587aa85d48d2130f8d58dd701c24fdbfe67540
  summary: The two Sigma preparations are explicitly identified as C-301/PI and C-302/PII.
    The paper’s own quantitative calorimetric experiments used glucose.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1985-native-glucokinase
  kind: primary_source
  reference: PMID:3906028
  locator: Original publisher PDF, pp. 2706–2707, Methods, Results, Fig. 1 and Table
    1.
  support: supports
  snapshot_sha256: 1eef199f6a203e5949010cb62847c5efad9a66ce2b3c477ef8c6aebf5aa14f7e
  summary: G-517 glucokinase showed a mannose Km of 0.04 mM using a phosphomannose
    isomerase/phosphoglucose isomerase/glucose-6-phosphate dehydrogenase assay. PI/PII
    were recognized according to fructose/glucose activity. Fig. 1 measured those
    two sugars. Table 1 gives percentages of total glucose-phosphorylating activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The commercial Sigma PII enzyme yielded quantitative mannose and mannose
    6-phosphate kinetics with different nucleotide readouts. A separately fractionated
    G-517 glucokinase had a reported mannose Km and a two-isomerase coupling assay.
    The single-isozyme growth and strain-rate experiments remain distinct. Purified
    Hxk1 mannose kinetics remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - 1977-genetics-growth
  - 1977-isozyme-strains
  - 1989-hxk2-assay-recheck
  - 1982-c302-mannose
  - 2003-sigma-type
  - 1985-native-glucokinase
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Viola et al. measured forward ADP and reverse ATP with the commercial C-302
    preparation. Bianconi identifies C-302 as PII/Hxk2 and C-301 as PI/Hxk1. Fernández
    et al. specify the coupled assay and ATP-omission blank for their historical G-517
    fractions. Their quantified mannose result belongs to glucokinase. The original
    1982 Tables I–II give distinct direction-specific maximum-rate references and
    constants. The forward experiment measured ADP formation and the reverse assay
    used D-mannose 6-phosphate as the supplied substrate. Neither separately identified
    the new sugar product. The 2003 original establishes commercial type; its own
    calorimetry used glucose. The five-page original of the 1985 study verifies the
    authors’ assay, glucokinase mannose result, Figure 1 and Table 1. The 1989 Hxk2
    assay has its own preparation and coupling limits.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - 1977-genetics-growth
  - 1977-isozyme-strains
  - 1989-hxk2-assay-recheck
  - 1982-c302-mannose
  - 2003-sigma-type
  - 1985-native-glucokinase
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Carry the previous hexokinase-mannose-assays finding forward as open. The
    commercial PII measurements clarify one preparation’s nucleotide-side readouts.
    Neither those data nor the G-517 glucokinase fraction provide purified Hxk1 mannose
    turnover or fill the separate 1989 Hxk2 product-detection gap.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - 1977-genetics-growth
  - 1977-isozyme-strains
  - 1989-hxk2-assay-recheck
  - 1982-c302-mannose
  - 2003-sigma-type
  - 1985-native-glucokinase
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
  title: Purified Hxk1 mannose kinetics and product verification in specific Hxk2
    preparations remain unresolved
  description: The 1982 commercial PII study gives forward and reverse kinetics with
    explicit nucleotide-side readouts. It supplies no independent identification of
    the newly formed sugar products. The detailed 1985 G-517 mannose result applies
    only to glucokinase. The 1977 strain ranking and mannose growth experiments do
    not provide Hxk1 protein kinetics. The distinct 1989 Hxk2 preparations retain
    their unsolved mannose-specific coupling and product question.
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
  - 1982-c302-mannose
  - 2003-sigma-type
  - 1985-native-glucokinase
  - predecessor
  normalization_reason: The persisted occurrence remains open and distinguishes preparation-specific
    nucleotide turnover, enzyme-coupled sugar detection, commercial type identity
    and whole-cell growth.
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-mannose-isoenzyme-segregant-growth
    finding_id: hexokinase-mannose-assays
actions:
- action_id: inspect-hexokinase-mannose-assays
  description: Seek direct purified Hxk1 mannose turnover with preparation, donor,
    kinetic values and product detection. Inspect the separate 1977 strain phosphorylation
    source and establish the mannose-specific detection and product controls used
    with the 1989 Hxk2 preparations.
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
- The 1982 commercial C-302 lot, strain, complete sequence and N-terminal state were
  unspecified. The independent commercial type mapping does not identify the assayed
  material as sequence-confirmed S288C protein. Forward and reverse rates had different
  reference substrates. The assay measured ADP or ATP and did not independently identify
  its sugar product or select a named anomer.
- The 1985 G-517/CECT 1317 glucokinase fraction was partially purified. Its coupled
  sugar-phosphate readout supplies no independent structural product identification
  and does not supply the missing 1989 Hxk2 readout.
- The single-isozyme growth genetics, the preserved abstract for the separate 1977
  phosphorylation comparison, transcribed-gene measurements in DBY1315 and the two
  1989 Hxk2 preparations retain their own experimental scopes. Purified Hxk1 mannose
  kinetics, exact historical alleles, endogenous Emi2 contribution and individual
  branch fluxes remain unmeasured.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T184330Z-mannose-isoenzyme-segregant-growth
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
