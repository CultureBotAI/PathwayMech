# Scientific successor review of Dicarboxylate-hydroxybutyrate cycle

- Review: 20261215T214147Z-thermoproteales-carbon-fixation-proteins
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The fourteen DC/4HB reactions are supported in the thermophilic archaeon. Comparative proteomics identifies eight relevant soluble proteins. The exact catalytic roles of twelve protein–reaction pairs and five specific cofactor assignments remain predictions.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| KEGG:M00374 | data/pathways/dicarboxylate-hydroxybutyrate-cycle.yaml | maintained | Dicarboxylate-hydroxybutyrate cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | KEGG:M00374 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | KEGG:M00374 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | KEGG:M00374 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | KEGG:M00374 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | KEGG:M00374 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | KEGG:M00374 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | KEGG:M00374 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | KEGG:M00374 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | KEGG:M00374 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | KEGG:M00374 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | KEGG:M00374 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: KEGG:M00374.

The fourteen DC/4HB reactions are supported in the thermophilic archaeon. Comparative proteomics identifies eight relevant soluble proteins. The exact catalytic roles of twelve protein–reaction pairs and five specific cofactor assignments remain predictions.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: KEGG:M00374.

DSM 2338 extracts showed condition-specific fumarate hydratase, fumarate reductase and succinyl-CoA synthetase activities. Peptide fingerprinting identified the two synthetase subunits and the candidate Tneu_0541 fusion. Exact substrate and donor assignments retain their preparation-specific evidence. The records distinguish primary peptide mass fingerprints from activity measurements and from inferred roles of protein domains. The original Figure 3 gel and gene map show junction transcription. Molecular activity and cofactor binding are supported at their own experimental or annotation levels.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: KEGG:M00374.

The predecessor had no open formal findings. Source-specific projections now distinguish all twelve proposed protein assignments and five proposed cofactors while retaining the previously validated cellular reactions and four assayed expressed proteins.

### Native and generated graph agreement

representation: supported. Targets: KEGG:M00374.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/dicarboxylate-hydroxybutyrate-cycle.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 116 top-level edges, 0 detailed contexts, and 42 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T032902Z-dicarboxylate-hydroxybutyrate-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The predecessor had no open formal findings. Source-specific projections now distinguish all twelve proposed protein assignments and five proposed cofactors while retaining the previously validated cellular reactions and four assayed expressed proteins. |
| projection | Final generated record page and KGX export for KEGG:M00374; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | DSM 2338 extracts showed condition-specific fumarate hydratase, fumarate reductase and succinyl-CoA synthetase activities. Peptide fingerprinting identified the two synthetase subunits and the candidate Tneu_0541 fusion. Exact substrate and donor assignments retain their preparation-specific evidence. |
| spot-1204 | PMID:20693323; Table 2, Tneu_1204 row, with Results, identification of autotrophically upregulated proteins. The reported coverage refers to the peptide fingerprint. | supports | Tryptic peptide mass fingerprinting of soluble gel spot 2 identified Tneu_1204 with 55% sequence coverage and protein score 301. The authors detected the PEP synthase and PEP carboxylase proteins in acetate-grown cells as well. |
| spot-0418 | PMID:20693323; Table 2, Tneu_0418 row, with Results, identification of autotrophically upregulated proteins. The reported coverage refers to the peptide fingerprint. | supports | Tryptic peptide mass fingerprinting of soluble gel spot 3 identified Tneu_0418 with 65% sequence coverage and protein score 209. The authors detected the PEP synthase and PEP carboxylase proteins in acetate-grown cells as well. |
| spot-1509 | PMID:20693323; Table 2, Tneu_1509 row, with Results, identification of autotrophically upregulated proteins. The reported coverage refers to the peptide fingerprint. | supports | Tryptic peptide mass fingerprinting of soluble gel spot 4 identified Tneu_1509 with 70% sequence coverage and protein score 185. |
| spot-1463 | PMID:20693323; Table 2, Tneu_1463 row, with Results, identification of autotrophically upregulated proteins. The reported coverage refers to the peptide fingerprint. | supports | Tryptic peptide mass fingerprinting of soluble gel spot 6 identified Tneu_1463 with 58% sequence coverage and protein score 164. |
| spot-1464 | PMID:20693323; Table 2, Tneu_1464 row, with Results, identification of autotrophically upregulated proteins. The reported coverage refers to the peptide fingerprint. | supports | Tryptic peptide mass fingerprinting of soluble gel spot 5 identified Tneu_1464 with 81% sequence coverage and protein score 184. |
| spot-0420 | PMID:20693323; Table 2, Tneu_0420 row, with Results, identification of autotrophically upregulated proteins. The reported coverage refers to the peptide fingerprint. | supports | Tryptic peptide mass fingerprinting of soluble gel spot 7 identified Tneu_0420 with 58% sequence coverage and protein score 263. |
| spot-0422 | PMID:20693323; Table 2, Tneu_0422 row, with Results, identification of autotrophically upregulated proteins. The reported coverage refers to the peptide fingerprint. | supports | Tryptic peptide mass fingerprinting of soluble gel spot 8 identified Tneu_0422 with 57% sequence coverage and protein score 198. |
| spot-0541 | PMID:20693323; Table 2, Tneu_0541 row, with Results, identification of autotrophically upregulated proteins. The reported coverage refers to the peptide fingerprint. | supports | Tryptic peptide mass fingerprinting of soluble gel spot 9 identified Tneu_0541 with 66% sequence coverage and protein score 350. One spot identifies the fusion protein. The two catalytic activities were assayed separately in extracts. |
| frd-transcription | PMID:20693323; Figure 3A–D. Fragments F2 and F5 span the 4hbd–frdA junction and F3 spans frdA–frdB. Genomic templates and isocitrate dehydrogenase provided controls. | supports | cDNA yielded products spanning the dehydratase and fumarate reductase gene junctions. The 4hbd–frd and scr–4hbl transcripts were about tenfold lower in acetate-grown cells. The isocitrate dehydrogenase transcript was similar across conditions. |
| extract-tneu-1334 | PMID:20693323; Table 1, Fumarate hydratase row, 65 °C. The first and second growth columns compare no added organic cosubstrate and acetate. | supports | Extract fumarate hydratase activities were 500 and &lt;10 nmol/min/mg protein in the no-cosubstrate and acetate-grown cultures, respectively. These rates apply to extract from each culture. |
| extract-tneu-0423 | PMID:20693323; Table 1, Fumarate reductase (reduced methyl viologen) row, 65 °C. The first and second growth columns compare no added organic cosubstrate and acetate. | supports | Extract fumarate reductase with reduced methyl viologen activities were 130 and &lt;10 nmol/min/mg protein in the no-cosubstrate and acetate-grown cultures, respectively. These rates apply to extract from each culture. |
| extract-tneu-1463 | PMID:20693323; Table 1, Succinyl-CoA synthetase row, 65 °C. The first and second growth columns compare no added organic cosubstrate and acetate. | supports | Extract succinyl-CoA synthetase activities were 280 and 20 nmol/min/mg protein in the no-cosubstrate and acetate-grown cultures, respectively. These rates apply to extract from each culture. |
| archaeal-extract-activities | PMID:19411323; Table 1, measured extract activities and separate putative-gene column, especially Tneu_0541. | supports | The two Tneu_0541-associated activities were measured with substrate-specific assays in cellular extracts. The final column lists candidate genes. |
| archaeal-preparation-identity | PMID:21169482; Table 1 and enzyme characterization Results, Tneu_0421, Tneu_0419, Tneu_0420, Tneu_0249 and Msed_0399 preparations. | supports | Direct assays support four expressed T. neutrophilus proteins, with partial purification of Tneu_0420. The purified hydratase/dehydrogenase fusion studied in this paper came from M. sedula. |
| archaeal-junction-image | PMID:20693323; Original Figure 3A–D, gene orientation, junction products in B, genomic controls in C and cDNA dilution series in D. | supports | Adjacent cDNA products cover the dehydratase–frdA and frdA–frdB junctions. The no-organic-substrate samples retain visible product at higher dilution for the regulated transcripts, while control PC is similar. The figure measures transcription. |

## Limits And Additional Notes

- Physiological electron partners and the complete pyruvate synthase assembly remain unresolved.
- Extract assays establish reaction activity and direction under the assay conditions. They cannot assign each reaction to an isolated protein. Protein detection by peptide fingerprinting and transcript evidence for adjacent genes support the proposed functions.
- A shared fusion protein from another archaeon provides comparative evidence. The measured T. neutrophilus reactions, named candidate protein and directly characterized M. sedula protein remain distinct.
- Automated UniProt metal and flavin assignments do not determine occupancy of the native proteins.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-thermoproteales-carbon-fixation-proteins
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Dicarboxylate-hydroxybutyrate cycle
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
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
summary: The fourteen DC/4HB reactions are supported in the thermophilic archaeon.
  Comparative proteomics identifies eight relevant soluble proteins. The exact catalytic
  roles of twelve protein–reaction pairs and five specific cofactor assignments remain
  predictions.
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
  - path: data/pathways/dicarboxylate-hydroxybutyrate-cycle.yaml
    sha256: fec9a988b91f9f1badf8f3fe6e3b8c7ad1df7a6c056e8e7a03b4f85fe10555a2
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261214T032902Z-dicarboxylate-hydroxybutyrate-causal-graph/review.yaml
    sha256: fbe0cdaa200ec30816bc955bdafb02239a5823dbf39854d69949e5125ca92c03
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
- target_id: KEGG:M00374
  path: data/pathways/dicarboxylate-hydroxybutyrate-cycle.yaml
  label: Dicarboxylate-hydroxybutyrate cycle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dicarboxylate-hydroxybutyrate-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - KEGG:M00374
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
  - KEGG:M00374
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - KEGG:M00374
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - KEGG:M00374
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - KEGG:M00374
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - KEGG:M00374
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - KEGG:M00374
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - KEGG:M00374
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - KEGG:M00374
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - KEGG:M00374
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - KEGG:M00374
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - KEGG:M00374
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/dicarboxylate-hydroxybutyrate-cycle.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: fec9a988b91f9f1badf8f3fe6e3b8c7ad1df7a6c056e8e7a03b4f85fe10555a2
  summary: The current native record has 116 top-level edges, 0 detailed contexts,
    and 42 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T032902Z-dicarboxylate-hydroxybutyrate-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: fbe0cdaa200ec30816bc955bdafb02239a5823dbf39854d69949e5125ca92c03
  summary: The predecessor had no open formal findings. Source-specific projections
    now distinguish all twelve proposed protein assignments and five proposed cofactors
    while retaining the previously validated cellular reactions and four assayed expressed
    proteins.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for KEGG:M00374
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
  summary: DSM 2338 extracts showed condition-specific fumarate hydratase, fumarate
    reductase and succinyl-CoA synthetase activities. Peptide fingerprinting identified
    the two synthetase subunits and the candidate Tneu_0541 fusion. Exact substrate
    and donor assignments retain their preparation-specific evidence.
- evidence_id: spot-1204
  kind: primary_source
  reference: PMID:20693323
  locator: Table 2, Tneu_1204 row, with Results, identification of autotrophically
    upregulated proteins. The reported coverage refers to the peptide fingerprint.
  summary: Tryptic peptide mass fingerprinting of soluble gel spot 2 identified Tneu_1204
    with 55% sequence coverage and protein score 301. The authors detected the PEP
    synthase and PEP carboxylase proteins in acetate-grown cells as well.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: spot-0418
  kind: primary_source
  reference: PMID:20693323
  locator: Table 2, Tneu_0418 row, with Results, identification of autotrophically
    upregulated proteins. The reported coverage refers to the peptide fingerprint.
  summary: Tryptic peptide mass fingerprinting of soluble gel spot 3 identified Tneu_0418
    with 65% sequence coverage and protein score 209. The authors detected the PEP
    synthase and PEP carboxylase proteins in acetate-grown cells as well.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: spot-1509
  kind: primary_source
  reference: PMID:20693323
  locator: Table 2, Tneu_1509 row, with Results, identification of autotrophically
    upregulated proteins. The reported coverage refers to the peptide fingerprint.
  summary: Tryptic peptide mass fingerprinting of soluble gel spot 4 identified Tneu_1509
    with 70% sequence coverage and protein score 185.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: spot-1463
  kind: primary_source
  reference: PMID:20693323
  locator: Table 2, Tneu_1463 row, with Results, identification of autotrophically
    upregulated proteins. The reported coverage refers to the peptide fingerprint.
  summary: Tryptic peptide mass fingerprinting of soluble gel spot 6 identified Tneu_1463
    with 58% sequence coverage and protein score 164.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: spot-1464
  kind: primary_source
  reference: PMID:20693323
  locator: Table 2, Tneu_1464 row, with Results, identification of autotrophically
    upregulated proteins. The reported coverage refers to the peptide fingerprint.
  summary: Tryptic peptide mass fingerprinting of soluble gel spot 5 identified Tneu_1464
    with 81% sequence coverage and protein score 184.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: spot-0420
  kind: primary_source
  reference: PMID:20693323
  locator: Table 2, Tneu_0420 row, with Results, identification of autotrophically
    upregulated proteins. The reported coverage refers to the peptide fingerprint.
  summary: Tryptic peptide mass fingerprinting of soluble gel spot 7 identified Tneu_0420
    with 58% sequence coverage and protein score 263.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: spot-0422
  kind: primary_source
  reference: PMID:20693323
  locator: Table 2, Tneu_0422 row, with Results, identification of autotrophically
    upregulated proteins. The reported coverage refers to the peptide fingerprint.
  summary: Tryptic peptide mass fingerprinting of soluble gel spot 8 identified Tneu_0422
    with 57% sequence coverage and protein score 198.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: spot-0541
  kind: primary_source
  reference: PMID:20693323
  locator: Table 2, Tneu_0541 row, with Results, identification of autotrophically
    upregulated proteins. The reported coverage refers to the peptide fingerprint.
  summary: Tryptic peptide mass fingerprinting of soluble gel spot 9 identified Tneu_0541
    with 66% sequence coverage and protein score 350. One spot identifies the fusion
    protein. The two catalytic activities were assayed separately in extracts.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: frd-transcription
  kind: primary_source
  reference: PMID:20693323
  locator: Figure 3A–D. Fragments F2 and F5 span the 4hbd–frdA junction and F3 spans
    frdA–frdB. Genomic templates and isocitrate dehydrogenase provided controls.
  summary: cDNA yielded products spanning the dehydratase and fumarate reductase gene
    junctions. The 4hbd–frd and scr–4hbl transcripts were about tenfold lower in acetate-grown
    cells. The isocitrate dehydrogenase transcript was similar across conditions.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: extract-tneu-1334
  kind: primary_source
  reference: PMID:20693323
  locator: Table 1, Fumarate hydratase row, 65 °C. The first and second growth columns
    compare no added organic cosubstrate and acetate.
  summary: Extract fumarate hydratase activities were 500 and <10 nmol/min/mg protein
    in the no-cosubstrate and acetate-grown cultures, respectively. These rates apply
    to extract from each culture.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: extract-tneu-0423
  kind: primary_source
  reference: PMID:20693323
  locator: Table 1, Fumarate reductase (reduced methyl viologen) row, 65 °C. The first
    and second growth columns compare no added organic cosubstrate and acetate.
  summary: Extract fumarate reductase with reduced methyl viologen activities were
    130 and <10 nmol/min/mg protein in the no-cosubstrate and acetate-grown cultures,
    respectively. These rates apply to extract from each culture.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: extract-tneu-1463
  kind: primary_source
  reference: PMID:20693323
  locator: Table 1, Succinyl-CoA synthetase row, 65 °C. The first and second growth
    columns compare no added organic cosubstrate and acetate.
  summary: Extract succinyl-CoA synthetase activities were 280 and 20 nmol/min/mg
    protein in the no-cosubstrate and acetate-grown cultures, respectively. These
    rates apply to extract from each culture.
  snapshot_sha256: 14464b79304045f4bcd5908f3ccb7678a16e41da10c0ddde23fac70660092b36
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: archaeal-extract-activities
  kind: primary_source
  reference: PMID:19411323
  locator: Table 1, measured extract activities and separate putative-gene column,
    especially Tneu_0541.
  summary: The two Tneu_0541-associated activities were measured with substrate-specific
    assays in cellular extracts. The final column lists candidate genes.
  snapshot_sha256: f6db30b04f4e445c6aa59fcb34f594ab461aa273ec10bb3363ed7b754a129b31
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: archaeal-preparation-identity
  kind: primary_source
  reference: PMID:21169482
  locator: Table 1 and enzyme characterization Results, Tneu_0421, Tneu_0419, Tneu_0420,
    Tneu_0249 and Msed_0399 preparations.
  summary: Direct assays support four expressed T. neutrophilus proteins, with partial
    purification of Tneu_0420. The purified hydratase/dehydrogenase fusion studied
    in this paper came from M. sedula.
  snapshot_sha256: 52d9cc1281d62b832b90c0e4ea3c7af5286a662c5142773271388935f9cb7353
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: archaeal-junction-image
  kind: primary_source
  reference: PMID:20693323
  locator: Original Figure 3A–D, gene orientation, junction products in B, genomic
    controls in C and cDNA dilution series in D.
  summary: Adjacent cDNA products cover the dehydratase–frdA and frdA–frdB junctions.
    The no-organic-substrate samples retain visible product at higher dilution for
    the regulated transcripts, while control PC is similar. The figure measures transcription.
  snapshot_sha256: 1b6ec0806b876a1f659f79f2f222fc91dbd97313d39ec348958ad299854b9a93
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The fourteen DC/4HB reactions are supported in the thermophilic archaeon.
    Comparative proteomics identifies eight relevant soluble proteins. The exact catalytic
    roles of twelve protein–reaction pairs and five specific cofactor assignments
    remain predictions.
  target_ids:
  - KEGG:M00374
  evidence_ids:
  - native
  - spot-1204
  - spot-0418
  - spot-1509
  - spot-1463
  - spot-1464
  - spot-0420
  - spot-0422
  - spot-0541
  - frd-transcription
  - extract-tneu-1334
  - extract-tneu-0423
  - extract-tneu-1463
  - archaeal-extract-activities
  - archaeal-preparation-identity
  - archaeal-junction-image
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: DSM 2338 extracts showed condition-specific fumarate hydratase, fumarate
    reductase and succinyl-CoA synthetase activities. Peptide fingerprinting identified
    the two synthetase subunits and the candidate Tneu_0541 fusion. Exact substrate
    and donor assignments retain their preparation-specific evidence. The records
    distinguish primary peptide mass fingerprints from activity measurements and from
    inferred roles of protein domains. The original Figure 3 gel and gene map show
    junction transcription. Molecular activity and cofactor binding are supported
    at their own experimental or annotation levels.
  target_ids:
  - KEGG:M00374
  evidence_ids:
  - native
  - spot-1204
  - spot-0418
  - spot-1509
  - spot-1463
  - spot-1464
  - spot-0420
  - spot-0422
  - spot-0541
  - frd-transcription
  - extract-tneu-1334
  - extract-tneu-0423
  - extract-tneu-1463
  - archaeal-extract-activities
  - archaeal-preparation-identity
  - archaeal-junction-image
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The predecessor had no open formal findings. Source-specific projections
    now distinguish all twelve proposed protein assignments and five proposed cofactors
    while retaining the previously validated cellular reactions and four assayed expressed
    proteins.
  target_ids:
  - KEGG:M00374
  evidence_ids:
  - native
  - spot-1204
  - spot-0418
  - spot-1509
  - spot-1463
  - spot-1464
  - spot-0420
  - spot-0422
  - spot-0541
  - frd-transcription
  - extract-tneu-1334
  - extract-tneu-0423
  - extract-tneu-1463
  - archaeal-extract-activities
  - archaeal-preparation-identity
  - archaeal-junction-image
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - KEGG:M00374
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Physiological electron partners and the complete pyruvate synthase assembly remain
  unresolved.
- Extract assays establish reaction activity and direction under the assay conditions.
  They cannot assign each reaction to an isolated protein. Protein detection by peptide
  fingerprinting and transcript evidence for adjacent genes support the proposed functions.
- A shared fusion protein from another archaeon provides comparative evidence. The
  measured T. neutrophilus reactions, named candidate protein and directly characterized
  M. sedula protein remain distinct.
- Automated UniProt metal and flavin assignments do not determine occupancy of the
  native proteins.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T032902Z-dicarboxylate-hydroxybutyrate-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
