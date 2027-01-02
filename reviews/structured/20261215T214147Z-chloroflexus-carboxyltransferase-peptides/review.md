# Scientific successor review of carbon fixation by 3-hydroxypropionate cycle

- Review: 20261215T214147Z-chloroflexus-carboxyltransferase-peptides
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Peptide maps identify both recombinant J-10-fl carboxyltransferase chains in the preparation that made malonyl-CoA. The exact α-chain boundary remains unresolved. The succinate dehydrogenase assignment and two proposed cofactors carry prediction labels.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0043427 | data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml | maintained | carbon fixation by 3-hydroxypropionate cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | GO:0043427 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | GO:0043427 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | GO:0043427 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | GO:0043427 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | GO:0043427 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | GO:0043427 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | GO:0043427 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | GO:0043427 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | GO:0043427 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | GO:0043427 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | GO:0043427 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: GO:0043427.

Peptide maps identify both recombinant J-10-fl carboxyltransferase chains in the preparation that made malonyl-CoA. The exact α-chain boundary remains unresolved. The succinate dehydrogenase assignment and two proposed cofactors carry prediction labels.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: GO:0043427.

The supplement identifies Caur_1647/A9WBQ8 as CTα and Caur_1648/A9WBQ9 as CTβ in the copurified material. Main Figure 5 directly measures forward acetyl-CoA carboxylation with the pair and biotinylated BC1. Residue matches resolve the locus-name swap in Methods. The α peptide map includes residues beyond the stated construct terminus. Whole-complex turnover and peptide identification support joint CT function. Figure 1 distinguishes the measured BC1 biotin site from the β-chain zinc annotation.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: GO:0043427.

The predecessor had no open formal findings. The present graph and review identify each experimental preparation and mark the remaining inferred assignments.

### Native and generated graph agreement

representation: supported. Targets: GO:0043427.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 121 top-level edges, 0 detailed contexts, and 59 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T032917Z-hydroxypropionate-bicycle-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The predecessor had no open formal findings. The present graph and review identify each experimental preparation and mark the remaining inferred assignments. |
| projection | Final generated record page and KGX export for GO:0043427; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The supplement identifies Caur_1647/A9WBQ8 as CTα and Caur_1648/A9WBQ9 as CTβ in the copurified material. Main Figure 5 directly measures forward acetyl-CoA carboxylation with the pair and biotinylated BC1. |
| ct-alpha-peptide-map | PMID:38572988; Supporting information, Figure S2F, CTα grid, rows 1, 51 and 251. File mbio.03414-23-s0001.docx. | supports | The CTα map shows detected residues in the reference sequence of A9WBQ8 (Caur_1647), including its N-terminal stretch and residues 251–260. The latter extend past the Asp253 terminus stated for the construct in Methods. |
| ct-beta-peptide-map | PMID:38572988; Supporting information, Figure S2E–F, CTβ copurification and peptide map, rows 51 and 301. | supports | The CTβ grid maps detected residues within A9WBQ9 (Caur_1648), including the segment beginning at residue 51 and the terminal PQPIM sequence. The two polypeptides were recovered together in the recombinant preparation. |
| two-chain-construct-provenance | PMID:38572988; Materials and Methods, Protein expression and purification, locus list and construct boundaries. Figure S2F identifies the sequenced preparations. | supports | Methods reverses the current locus-to-chain assignments and describes CTβ residues 24–305 and CTα residues 1–253. Peptide mapping identifies both proteins in the preparation, while the stated α endpoint conflicts with the detected C-terminal residues. |
| forward-carboxylation-readout | PMID:38572988; Main Figure 5A–C, chromatograms and mass spectra for BC1Bio + CTβ–CTα + acetyl-CoA. | supports | With biotinylated BC1, both transferase chains and acetyl-CoA, the reaction produced the early malonyl-CoA peak. The corresponding spectrum has a positive ion at m/z 853.96. The unbiotinylated and BC1 K553A control traces lack this product peak. |
| bc1-biotin-control | PMID:38572988; Figure 1C and F, intact-mass comparison of the BirA-treated BC1 carrier domain and its K553A variant. | supports | BirA treatment produced a biotinylated BC1 carrier domain. The Lys553Ala comparison lacked the biotinylated product. |

## Limits And Additional Notes

- The exact α-chain C terminus is uncertain because Figure S2F includes detected residues beyond the reported boundary.
- The preparation establishes joint transferase activity. Single-chain sufficiency and native whole-ACC stoichiometry remain unresolved.
- The physiological quinone, native FAD occupancy and exact OK-70-fl/J-10-fl SDH equivalence remain uncertain.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-chloroflexus-carboxyltransferase-peptides
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of carbon fixation by 3-hydroxypropionate cycle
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
summary: Peptide maps identify both recombinant J-10-fl carboxyltransferase chains
  in the preparation that made malonyl-CoA. The exact α-chain boundary remains unresolved.
  The succinate dehydrogenase assignment and two proposed cofactors carry prediction
  labels.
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
  - path: data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml
    sha256: 635d69b91adaa9017b5a84198750160d3944f4a0e1b185406cf078a9515c6623
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261214T032917Z-hydroxypropionate-bicycle-causal-graph/review.yaml
    sha256: c4b5f59116afcb5ea49abff9b15e712498f1b28a8682cff24b781b19c1143b6e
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
- target_id: GO:0043427
  path: data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml
  label: carbon fixation by 3-hydroxypropionate cycle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0043427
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
  - GO:0043427
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0043427
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0043427
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0043427
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0043427
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0043427
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0043427
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0043427
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0043427
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - GO:0043427
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0043427
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 635d69b91adaa9017b5a84198750160d3944f4a0e1b185406cf078a9515c6623
  summary: The current native record has 121 top-level edges, 0 detailed contexts,
    and 59 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T032917Z-hydroxypropionate-bicycle-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: c4b5f59116afcb5ea49abff9b15e712498f1b28a8682cff24b781b19c1143b6e
  summary: The predecessor had no open formal findings. The present graph and review
    identify each experimental preparation and mark the remaining inferred assignments.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for GO:0043427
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
  summary: The supplement identifies Caur_1647/A9WBQ8 as CTα and Caur_1648/A9WBQ9
    as CTβ in the copurified material. Main Figure 5 directly measures forward acetyl-CoA
    carboxylation with the pair and biotinylated BC1.
- evidence_id: ct-alpha-peptide-map
  kind: primary_source
  reference: PMID:38572988
  locator: Supporting information, Figure S2F, CTα grid, rows 1, 51 and 251. File
    mbio.03414-23-s0001.docx.
  summary: The CTα map shows detected residues in the reference sequence of A9WBQ8
    (Caur_1647), including its N-terminal stretch and residues 251–260. The latter
    extend past the Asp253 terminus stated for the construct in Methods.
  snapshot_sha256: 527033bc16a578171deb26b791f1514815ff011c607f9ee28cc3695f9e4e6424
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ct-beta-peptide-map
  kind: primary_source
  reference: PMID:38572988
  locator: Supporting information, Figure S2E–F, CTβ copurification and peptide map,
    rows 51 and 301.
  summary: The CTβ grid maps detected residues within A9WBQ9 (Caur_1648), including
    the segment beginning at residue 51 and the terminal PQPIM sequence. The two polypeptides
    were recovered together in the recombinant preparation.
  snapshot_sha256: 527033bc16a578171deb26b791f1514815ff011c607f9ee28cc3695f9e4e6424
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: two-chain-construct-provenance
  kind: primary_source
  reference: PMID:38572988
  locator: Materials and Methods, Protein expression and purification, locus list
    and construct boundaries. Figure S2F identifies the sequenced preparations.
  summary: Methods reverses the current locus-to-chain assignments and describes CTβ
    residues 24–305 and CTα residues 1–253. Peptide mapping identifies both proteins
    in the preparation, while the stated α endpoint conflicts with the detected C-terminal
    residues.
  snapshot_sha256: 295a1d41613b3b1d028ae5c1fd82e4b6044f8fa3f7010e376a9ce0290af233bd
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: forward-carboxylation-readout
  kind: primary_source
  reference: PMID:38572988
  locator: Main Figure 5A–C, chromatograms and mass spectra for BC1Bio + CTβ–CTα +
    acetyl-CoA.
  summary: With biotinylated BC1, both transferase chains and acetyl-CoA, the reaction
    produced the early malonyl-CoA peak. The corresponding spectrum has a positive
    ion at m/z 853.96. The unbiotinylated and BC1 K553A control traces lack this product
    peak.
  snapshot_sha256: c8a83ab6397a3fac790661484dbb7624e1513024dc2fbce35d6a94c2805a3333
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bc1-biotin-control
  kind: primary_source
  reference: PMID:38572988
  locator: Figure 1C and F, intact-mass comparison of the BirA-treated BC1 carrier
    domain and its K553A variant.
  summary: BirA treatment produced a biotinylated BC1 carrier domain. The Lys553Ala
    comparison lacked the biotinylated product.
  snapshot_sha256: 295a1d41613b3b1d028ae5c1fd82e4b6044f8fa3f7010e376a9ce0290af233bd
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Peptide maps identify both recombinant J-10-fl carboxyltransferase chains
    in the preparation that made malonyl-CoA. The exact α-chain boundary remains unresolved.
    The succinate dehydrogenase assignment and two proposed cofactors carry prediction
    labels.
  target_ids:
  - GO:0043427
  evidence_ids:
  - native
  - ct-alpha-peptide-map
  - ct-beta-peptide-map
  - two-chain-construct-provenance
  - forward-carboxylation-readout
  - bc1-biotin-control
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The supplement identifies Caur_1647/A9WBQ8 as CTα and Caur_1648/A9WBQ9
    as CTβ in the copurified material. Main Figure 5 directly measures forward acetyl-CoA
    carboxylation with the pair and biotinylated BC1. Residue matches resolve the
    locus-name swap in Methods. The α peptide map includes residues beyond the stated
    construct terminus. Whole-complex turnover and peptide identification support
    joint CT function. Figure 1 distinguishes the measured BC1 biotin site from the
    β-chain zinc annotation.
  target_ids:
  - GO:0043427
  evidence_ids:
  - native
  - ct-alpha-peptide-map
  - ct-beta-peptide-map
  - two-chain-construct-provenance
  - forward-carboxylation-readout
  - bc1-biotin-control
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The predecessor had no open formal findings. The present graph and review
    identify each experimental preparation and mark the remaining inferred assignments.
  target_ids:
  - GO:0043427
  evidence_ids:
  - native
  - ct-alpha-peptide-map
  - ct-beta-peptide-map
  - two-chain-construct-provenance
  - forward-carboxylation-readout
  - bc1-biotin-control
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - GO:0043427
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- The exact α-chain C terminus is uncertain because Figure S2F includes detected residues
  beyond the reported boundary.
- The preparation establishes joint transferase activity. Single-chain sufficiency
  and native whole-ACC stoichiometry remain unresolved.
- The physiological quinone, native FAD occupancy and exact OK-70-fl/J-10-fl SDH equivalence
  remain uncertain.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T032917Z-hydroxypropionate-bicycle-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
