# Scientific successor review of folate interconversions

- Review: 20261215T214147Z-folate-gcv3-lipoyl-site
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Mitochondrial proteomics identifies lipoylated Lys102 on yeast Gcv3 in the folate-linked glycine cleavage system. A separate genetic and immunoblot study supports the importance of this site in mitochondrial protein lipoylation.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-697 | data/pathways/folate-interconversions.yaml | maintained | folate interconversions |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-697 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-697 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY3O-697 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-697 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-697 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-697 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-697 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-697 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-697 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-697 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-697 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-697.

Mitochondrial proteomics identifies lipoylated Lys102 on yeast Gcv3 in the folate-linked glycine cleavage system. A separate genetic and immunoblot study supports the importance of this site in mitochondrial protein lipoylation.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-697.

The fragment spectrum and supplementary peptide assignments map lipoylation to Lys102 of P39726. The accompanying spot-level protein identifications and the independent mitochondrial extracts support the organelle assignment. The site-localized peptide was recovered from mitochondrial gel spot 8. The reporter strains and mutant controls address protein location and coupling to E2 lipoylation. The reviewed UniProt entry supplies the detailed cofactor stereochemistry by similarity.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-697.

The predecessor recorded no open formal findings. The revised graph adds site-specific primary evidence and preserves the existing limits on carrier stereochemistry, folate forms and flux.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-697.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/folate-interconversions.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 136 top-level edges, 0 detailed contexts, and 36 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261213T202602Z-folate-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The predecessor recorded no open formal findings. The revised graph adds site-specific primary evidence and preserves the existing limits on carrier stereochemistry, folate forms and flux. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-697; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The fragment spectrum and supplementary peptide assignments map lipoylation to Lys102 of P39726. The accompanying spot-level protein identifications and the independent mitochondrial extracts support the organelle assignment. |
| gcv3-spectrum | PMID:25117470; Figure 4D and Results on mitochondrial Gcv3 spots 8 and 15, with Table S4 rows 9–11. | supports | The doubly charged precursor at m/z 837.392 from mitochondrial spot 8 produced fragments locating the lipoyl modification at Lys102 in Gcv3 residues 96–108. Longer peptides map to the same site. |
| gcv3-peptide-rows | PMID:25117470; Supplementary Table S4, lipoylated_peptides, rows 9–11. | supports | All three spot-8 assignments identify P39726. The short doubly charged peptide has 15 of 24 fragment ions matched. Two longer records place the modification on the same lysine. |
| gcv3-mitochondrial-spots | PMID:25117470; Figure 4A, mitochondrial preparation and Supplementary Table S3, spot 8 and spot 15 worksheets, row 2. | supports | BY4741 and its Tet-Sat4 derivative were examined using isolated mitochondria. The gel analysis identified P39726 with eight unique peptides in spot 8 and five in spot 15. |
| gcv3-mutant-immunoblots | PMID:19570983; Results on Gcv3 lipoylation and Figure 5A–B, anti-lipoic acid, anti-GFP and IDH blots of mitochondrial extracts. | supports | The GCV3 deletion removes the native Gcv3 lipoyl signal. Tagged Gcv3 and Kgd2 migrate close together. Removing Kgd2 distinguishes lipoylated Gcv3-GFP. Lys102 substitutions preserved the GFP-reactive protein signal while eliminating detectable lipoylation of the E2 subunits. |

## Limits And Additional Notes

- The mass spectra establish the residue carrying the lipoyl modification. Enantiomer identity derives from the reviewed annotation. Endogenous fractional site occupancy remains unmeasured.
- Mitochondrial extracts provide organelle-level localization. Neither protein abundance nor loss of E2 lipoylation establishes an elementary transfer reaction, a stable complex stoichiometry or folate flux.
- The earlier limitations on physiological folate polyglutamate distributions and compartment-specific flux remain.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-folate-gcv3-lipoyl-site
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of folate interconversions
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
summary: Mitochondrial proteomics identifies lipoylated Lys102 on yeast Gcv3 in the
  folate-linked glycine cleavage system. A separate genetic and immunoblot study supports
  the importance of this site in mitochondrial protein lipoylation.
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
  - path: data/pathways/folate-interconversions.yaml
    sha256: 2e5deb7ea1e8a5a7713f8df170f6289792bb280540d6a4a4bee29920d2537fff
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261213T202602Z-folate-yeast-causal-graph/review.yaml
    sha256: 63c1e719c04198de1dcfbd362bcccd90941e51feaecbae1ba1c6b4c8bde6bc53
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
- target_id: gomodel:YeastPathways_PWY3O-697
  path: data/pathways/folate-interconversions.yaml
  label: folate interconversions
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/folate-interconversions.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-697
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
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/folate-interconversions.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 2e5deb7ea1e8a5a7713f8df170f6289792bb280540d6a4a4bee29920d2537fff
  summary: The current native record has 136 top-level edges, 0 detailed contexts,
    and 36 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261213T202602Z-folate-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 63c1e719c04198de1dcfbd362bcccd90941e51feaecbae1ba1c6b4c8bde6bc53
  summary: The predecessor recorded no open formal findings. The revised graph adds
    site-specific primary evidence and preserves the existing limits on carrier stereochemistry,
    folate forms and flux.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-697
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
  summary: The fragment spectrum and supplementary peptide assignments map lipoylation
    to Lys102 of P39726. The accompanying spot-level protein identifications and the
    independent mitochondrial extracts support the organelle assignment.
- evidence_id: gcv3-spectrum
  kind: primary_source
  reference: PMID:25117470
  locator: Figure 4D and Results on mitochondrial Gcv3 spots 8 and 15, with Table
    S4 rows 9–11.
  summary: The doubly charged precursor at m/z 837.392 from mitochondrial spot 8 produced
    fragments locating the lipoyl modification at Lys102 in Gcv3 residues 96–108.
    Longer peptides map to the same site.
  snapshot_sha256: 85a1030e793949ee0e80b34e92b4f90fadc554dd5904f3ac51131da38f408a65
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gcv3-peptide-rows
  kind: primary_source
  reference: PMID:25117470
  locator: Supplementary Table S4, lipoylated_peptides, rows 9–11.
  summary: All three spot-8 assignments identify P39726. The short doubly charged
    peptide has 15 of 24 fragment ions matched. Two longer records place the modification
    on the same lysine.
  snapshot_sha256: 593ed7bba6f2720780724e199692e8ec1c9e586cf6a14885c9dfe3d0f4d1e5ba
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gcv3-mitochondrial-spots
  kind: primary_source
  reference: PMID:25117470
  locator: Figure 4A, mitochondrial preparation and Supplementary Table S3, spot 8
    and spot 15 worksheets, row 2.
  summary: BY4741 and its Tet-Sat4 derivative were examined using isolated mitochondria.
    The gel analysis identified P39726 with eight unique peptides in spot 8 and five
    in spot 15.
  snapshot_sha256: 6ab140a1530de9d9a4aca95ae603c2929cdf80fd23b31386bc0588eeac5809b9
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gcv3-mutant-immunoblots
  kind: primary_source
  reference: PMID:19570983
  locator: Results on Gcv3 lipoylation and Figure 5A–B, anti-lipoic acid, anti-GFP
    and IDH blots of mitochondrial extracts.
  summary: The GCV3 deletion removes the native Gcv3 lipoyl signal. Tagged Gcv3 and
    Kgd2 migrate close together. Removing Kgd2 distinguishes lipoylated Gcv3-GFP.
    Lys102 substitutions preserved the GFP-reactive protein signal while eliminating
    detectable lipoylation of the E2 subunits.
  snapshot_sha256: c9e3a42b5d29c59105a619d724608d4a05d978fc6c011341fbf908ff019519e6
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Mitochondrial proteomics identifies lipoylated Lys102 on yeast Gcv3 in
    the folate-linked glycine cleavage system. A separate genetic and immunoblot study
    supports the importance of this site in mitochondrial protein lipoylation.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
  evidence_ids:
  - native
  - gcv3-spectrum
  - gcv3-peptide-rows
  - gcv3-mitochondrial-spots
  - gcv3-mutant-immunoblots
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The fragment spectrum and supplementary peptide assignments map lipoylation
    to Lys102 of P39726. The accompanying spot-level protein identifications and the
    independent mitochondrial extracts support the organelle assignment. The site-localized
    peptide was recovered from mitochondrial gel spot 8. The reporter strains and
    mutant controls address protein location and coupling to E2 lipoylation. The reviewed
    UniProt entry supplies the detailed cofactor stereochemistry by similarity.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
  evidence_ids:
  - native
  - gcv3-spectrum
  - gcv3-peptide-rows
  - gcv3-mitochondrial-spots
  - gcv3-mutant-immunoblots
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The predecessor recorded no open formal findings. The revised graph adds
    site-specific primary evidence and preserves the existing limits on carrier stereochemistry,
    folate forms and flux.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
  evidence_ids:
  - native
  - gcv3-spectrum
  - gcv3-peptide-rows
  - gcv3-mitochondrial-spots
  - gcv3-mutant-immunoblots
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-697
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- The mass spectra establish the residue carrying the lipoyl modification. Enantiomer
  identity derives from the reviewed annotation. Endogenous fractional site occupancy
  remains unmeasured.
- Mitochondrial extracts provide organelle-level localization. Neither protein abundance
  nor loss of E2 lipoylation establishes an elementary transfer reaction, a stable
  complex stoichiometry or folate flux.
- The earlier limitations on physiological folate polyglutamate distributions and
  compartment-specific flux remain.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T202602Z-folate-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
