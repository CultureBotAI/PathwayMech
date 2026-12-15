# Scientific successor review of NAD phosphorylation and dephosphorylation

- Review: 20261215T143113Z-nad-tyrr-stha-table-s4
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 104-edge E. coli NAD pathway now grounds the TyrR contribution to sthA promoter activity in the original supplemental table. At mid-exponential growth with glucose and all 20 amino acids, the tyrR deletion had lower reporter activity than wild-type BW25113. The historical source-recovery finding is resolved for this quantitative result.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:NADPHOS-DEPHOS-PWY | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml | maintained | NAD phosphorylation and dephosphorylation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The 104-edge E. coli NAD pathway now grounds the TyrR contribution to sthA promoter activity in the original supplemental table. At mid-exponential growth with glucose and all 20 amino acids, the tyrR deletion had lower reporter activity than wild-type BW25113. The historical source-recovery finding is resolved for this quantitative result.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

Table S4 describes two biological replicates in M9 with 5 g/L glucose and a 20-amino-acid supplement. The udhA reporter rows give mean activity 801.20 in wild type and 332.83 in the tyrR deletion, with reported deviations 167.35 and 14.09. Wild-type growth rate was 1.24 with deviation 0.09. The TyrR row gives growth rate 1.16 with deviation 0.00. The measured decrease supports a positive contribution of TyrR to this promoter reporter under the tested conditions. The complete 18-page PDFKit text projection and both selected table images reproduce the historical checksums. Page 14 identifies the experiment and replicate count. The lower table on page 16 labels the udhA promoter-activity and growth-rate columns and shows the wild-type values. The penultimate row on page 18 contains the TyrR values. The main article describes the deletion library and reporter construct. Its Figure 4a summarizes the mixture screen, with ArcA and Lrp identified on the udhA axis. The numerical TyrR result comes from the supplement.

### Explicit predecessor finding reassessment

completeness: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The preceding review closed the five provisional ArcA regulatory-object dependencies using the 2014 expression and occupancy results and recovered the exact PathBank member. Its one outstanding dependency was the TyrR comparison. The recovered table projections independently establish that comparison. The original publisher PDF container remains unavailable and its historical SHA-256 is retained as provenance. The physiological cytosolic NADP phosphatase remains unassigned.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### historical-source-gaps: Recovered Table S4 pages verify the final historical regulatory comparison

major / resolved / confirmed; issue key: nad-phosphorylation-ecoli-20261213-source-recovery.

The hash-matched 18-page supplemental text and the original page-16 and page-18 images verify the sthA wild-type and tyrR deletion activities and deviations. The preceding ArcA and PathBank corrections remain intact.

Disposition: The recovered Table S4 header and wild-type and tyrR rows reproduce the remaining reporter comparison on nad-082. The predecessor already verified the independent ArcA and PathBank dependencies. The missing historical PDF container remains an archival limitation.

## Recommended Actions And Acceptance Checks

### resolve-source-gaps

The original text projection and both original table renderings have been recovered and checked against their historical hashes. Preserve the reporter condition, separate promoter activity from growth rate, and retain the PDF-container limitation.

- Verify selected original identity, version and source locations rather than assuming equivalent bytes.
- Do not infer physiological flux or direct binding from an isolated enzyme assay or expression response.
- Apply supported corrections through native history, run required gates, read generated projections and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 104 top-level edges, 0 detailed contexts, and 92 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T030600Z-nad-arca-pathbank-source-correction/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The preceding review closed the five provisional ArcA regulatory-object dependencies using the 2014 expression and occupancy results and recovered the exact PathBank member. Its one outstanding dependency was the TyrR comparison. The recovered table projections independently establish that comparison. The original publisher PDF container remains unavailable and its historical SHA-256 is retained as provenance. The physiological cytosolic NADP phosphatase remains unassigned. |
| projection | Final generated record page and KGX export for MetaCyc:NADPHOS-DEPHOS-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Table S4 describes two biological replicates in M9 with 5 g/L glucose and a 20-amino-acid supplement. The udhA reporter rows give mean activity 801.20 in wild type and 332.83 in the tyrR deletion, with reported deviations 167.35 and 14.09. Wild-type growth rate was 1.24 with deviation 0.09. The TyrR row gives growth rate 1.16 with deviation 0.00. The measured decrease supports a positive contribution of TyrR to this promoter reporter under the tested conditions. |
| supplement-text | DOI:10.1099/mic.0.000346; Complete 18-page publisher supplement PDFKit text projection. Table S4, pp. 14–18: conditions, replicates, and absolute versus deviation columns. | supports | The frozen projection identifies the BW25113 assay, the 20-amino-acid condition and the two biological replicates. |
| s4-wild-type | DOI:10.1099/mic.0.000346; Original p. 16 image, lower udhA block, Wild type row, absolute and deviation promoter-activity columns. | supports | The correctly headed Wild type row shows activity 801.20 and deviation 167.35, adjacent to separate growth-rate cells. |
| s4-tyrr | DOI:10.1099/mic.0.000346; Original p. 18 image, TyrR row between TrpR and YdeO, second and fourth numeric columns. | supports | The TyrR reporter activity is 332.83 with deviation 14.09. Its growth-rate entries are 1.16 and 0.00. |
| screen-methods | PMID:27488847; Main article, printed pp. 1673–1674 for assay design; pp. 1675–1676, Results and Fig. 4a. | supports | The article identifies the BW25113 deletion-library reporter design and the glucose/amino-acid screen. The gene-specific quantitative result is traced to Table S4. |

## Limits And Additional Notes

- This scientific self-review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- The publisher PDF container remains unavailable. The current source binding identifies the complete original 18-page text projection. The two named pages were also checked visually.
- Two biological replicates support a conditional promoter expression comparison. The experiment did not test TyrR promoter occupancy, oligomeric state or the corresponding cellular flux.
- The physiological cytosolic NADP-dephosphorylation route remains unidentified. ArcA phosphorylation and occupancy, Lrp processed-data peak-to-region assignments, preparation-specific PhoA/CysQ activities and the published SthA adenylate discrepancy retain their previous evidence limits.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-nad-tyrr-stha-table-s4
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of NAD phosphorylation and dephosphorylation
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
verdict: pass_with_limitations
scientific_review: true
summary: The 104-edge E. coli NAD pathway now grounds the TyrR contribution to sthA
  promoter activity in the original supplemental table. At mid-exponential growth
  with glucose and all 20 amino acids, the tyrR deletion had lower reporter activity
  than wild-type BW25113. The historical source-recovery finding is resolved for this
  quantitative result.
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
  - path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    sha256: 0353c0e1dadf2ddf4a0da32594d27167f662db610a0d141cf0356fc48b5eb610
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261215T030600Z-nad-arca-pathbank-source-correction/review.yaml
    sha256: 290ed6cc66e5d961adbe35b38566fc7459fae406d6e392e718e1f45b82dba2b7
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
- target_id: MetaCyc:NADPHOS-DEPHOS-PWY
  path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
  label: NAD phosphorylation and dephosphorylation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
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
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 0353c0e1dadf2ddf4a0da32594d27167f662db610a0d141cf0356fc48b5eb610
  summary: The current native record has 104 top-level edges, 0 detailed contexts,
    and 92 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T030600Z-nad-arca-pathbank-source-correction/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 290ed6cc66e5d961adbe35b38566fc7459fae406d6e392e718e1f45b82dba2b7
  summary: The preceding review closed the five provisional ArcA regulatory-object
    dependencies using the 2014 expression and occupancy results and recovered the
    exact PathBank member. Its one outstanding dependency was the TyrR comparison.
    The recovered table projections independently establish that comparison. The original
    publisher PDF container remains unavailable and its historical SHA-256 is retained
    as provenance. The physiological cytosolic NADP phosphatase remains unassigned.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:NADPHOS-DEPHOS-PWY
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
  summary: Table S4 describes two biological replicates in M9 with 5 g/L glucose and
    a 20-amino-acid supplement. The udhA reporter rows give mean activity 801.20 in
    wild type and 332.83 in the tyrR deletion, with reported deviations 167.35 and
    14.09. Wild-type growth rate was 1.24 with deviation 0.09. The TyrR row gives
    growth rate 1.16 with deviation 0.00. The measured decrease supports a positive
    contribution of TyrR to this promoter reporter under the tested conditions.
- evidence_id: supplement-text
  kind: primary_source
  reference: DOI:10.1099/mic.0.000346
  locator: 'Complete 18-page publisher supplement PDFKit text projection. Table S4,
    pp. 14–18: conditions, replicates, and absolute versus deviation columns.'
  support: supports
  snapshot_sha256: c8c84e4b0e6c316a767d2806c996193601e9d4192fd8befe4aea33e46847124a
  summary: The frozen projection identifies the BW25113 assay, the 20-amino-acid condition
    and the two biological replicates.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: s4-wild-type
  kind: primary_source
  reference: DOI:10.1099/mic.0.000346
  locator: Original p. 16 image, lower udhA block, Wild type row, absolute and deviation
    promoter-activity columns.
  support: supports
  snapshot_sha256: fd0056fa322a7d86f8337a1ae79f043f9883ee5ae45732eb55ba13f057b82125
  summary: The correctly headed Wild type row shows activity 801.20 and deviation
    167.35, adjacent to separate growth-rate cells.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: s4-tyrr
  kind: primary_source
  reference: DOI:10.1099/mic.0.000346
  locator: Original p. 18 image, TyrR row between TrpR and YdeO, second and fourth
    numeric columns.
  support: supports
  snapshot_sha256: bea8b8098e49a8acdae348365e168d6a19061a98b67abc07a5d604fafabef5b2
  summary: The TyrR reporter activity is 332.83 with deviation 14.09. Its growth-rate
    entries are 1.16 and 0.00.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: screen-methods
  kind: primary_source
  reference: PMID:27488847
  locator: Main article, printed pp. 1673–1674 for assay design; pp. 1675–1676, Results
    and Fig. 4a.
  support: supports
  snapshot_sha256: 57b310575777fd080eaecbd1cee961005fc9b6019017d60dfd78b8e3a92c5a31
  summary: The article identifies the BW25113 deletion-library reporter design and
    the glucose/amino-acid screen. The gene-specific quantitative result is traced
    to Table S4.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 104-edge E. coli NAD pathway now grounds the TyrR contribution to sthA
    promoter activity in the original supplemental table. At mid-exponential growth
    with glucose and all 20 amino acids, the tyrR deletion had lower reporter activity
    than wild-type BW25113. The historical source-recovery finding is resolved for
    this quantitative result.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - native
  - supplement-text
  - s4-wild-type
  - s4-tyrr
  - screen-methods
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Table S4 describes two biological replicates in M9 with 5 g/L glucose and
    a 20-amino-acid supplement. The udhA reporter rows give mean activity 801.20 in
    wild type and 332.83 in the tyrR deletion, with reported deviations 167.35 and
    14.09. Wild-type growth rate was 1.24 with deviation 0.09. The TyrR row gives
    growth rate 1.16 with deviation 0.00. The measured decrease supports a positive
    contribution of TyrR to this promoter reporter under the tested conditions. The
    complete 18-page PDFKit text projection and both selected table images reproduce
    the historical checksums. Page 14 identifies the experiment and replicate count.
    The lower table on page 16 labels the udhA promoter-activity and growth-rate columns
    and shows the wild-type values. The penultimate row on page 18 contains the TyrR
    values. The main article describes the deletion library and reporter construct.
    Its Figure 4a summarizes the mixture screen, with ArcA and Lrp identified on the
    udhA axis. The numerical TyrR result comes from the supplement.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - native
  - supplement-text
  - s4-wild-type
  - s4-tyrr
  - screen-methods
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The preceding review closed the five provisional ArcA regulatory-object
    dependencies using the 2014 expression and occupancy results and recovered the
    exact PathBank member. Its one outstanding dependency was the TyrR comparison.
    The recovered table projections independently establish that comparison. The original
    publisher PDF container remains unavailable and its historical SHA-256 is retained
    as provenance. The physiological cytosolic NADP phosphatase remains unassigned.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - native
  - supplement-text
  - s4-wild-type
  - s4-tyrr
  - screen-methods
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - projection
findings:
- finding_id: historical-source-gaps
  issue_key: nad-phosphorylation-ecoli-20261213-source-recovery
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Recovered Table S4 pages verify the final historical regulatory comparison
  description: The hash-matched 18-page supplemental text and the original page-16
    and page-18 images verify the sthA wild-type and tyrR deletion activities and
    deviations. The preceding ArcA and PathBank corrections remain intact.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    role: maintained pathway record
  field_paths:
  - references
  - mechanistic_edges
  - description
  evidence_ids:
  - native
  - supplement-text
  - s4-wild-type
  - s4-tyrr
  - predecessor
  normalization_reason: The source table, headings and precise row/column identities
    now substantiate the endpoint and direction recorded on nad-082. Recovery of the
    PDF package is a separate archival limitation.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph
    finding_id: historical-source-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-nad-primary-followup
    finding_id: historical-source-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T021209Z-nad-lrp-source-correction
    finding_id: historical-source-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T030600Z-nad-arca-pathbank-source-correction
    finding_id: historical-source-gaps
  disposition_reason: The recovered Table S4 header and wild-type and tyrR rows reproduce
    the remaining reporter comparison on nad-082. The predecessor already verified
    the independent ArcA and PathBank dependencies. The missing historical PDF container
    remains an archival limitation.
actions:
- action_id: resolve-source-gaps
  description: The original text projection and both original table renderings have
    been recovered and checked against their historical hashes. Preserve the reporter
    condition, separate promoter activity from growth rate, and retain the PDF-container
    limitation.
  finding_ids:
  - historical-source-gaps
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify selected original identity, version and source locations rather than assuming
    equivalent bytes.
  - Do not infer physiological flux or direct binding from an isolated enzyme assay
    or expression response.
  - Apply supported corrections through native history, run required gates, read generated
    projections and save a successor scientific assessment.
limitations:
- This scientific self-review used the applied record. The regenerated pathway page
  and KGX export were checked, and the required repository checks passed.
- The publisher PDF container remains unavailable. The current source binding identifies
  the complete original 18-page text projection. The two named pages were also checked
  visually.
- Two biological replicates support a conditional promoter expression comparison.
  The experiment did not test TyrR promoter occupancy, oligomeric state or the corresponding
  cellular flux.
- The physiological cytosolic NADP-dephosphorylation route remains unidentified. ArcA
  phosphorylation and occupancy, Lrp processed-data peak-to-region assignments, preparation-specific
  PhoA/CysQ activities and the published SthA adenylate discrepancy retain their previous
  evidence limits.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T030600Z-nad-arca-pathbank-source-correction
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
