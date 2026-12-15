# Scientific successor review of Calvin-Benson-Bassham cycle

- Review: 20261215T214147Z-calvin-cycle-tpi-tkta-and-pentose-assays
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 13-member cycle now carries direct forward TPI kinetics from a full-length sequence-matched preparation and a source-scoped TktA response to AMP. The native model retains both canonical transketolase reactions. Eleven molecular assignments are explicitly predicted. The earlier aldolase finding remains resolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CALVIN-PWY | data/pathways/calvin-cycle.yaml | maintained | Calvin-Benson-Bassham cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:CALVIN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:CALVIN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:CALVIN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:CALVIN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:CALVIN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CALVIN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:CALVIN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:CALVIN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:CALVIN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:CALVIN-PWY | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:CALVIN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:CALVIN-PWY.

The 13-member cycle now carries direct forward TPI kinetics from a full-length sequence-matched preparation and a source-scoped TktA response to AMP. The native model retains both canonical transketolase reactions. Eleven molecular assignments are explicitly predicted. The earlier aldolase finding remains resolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:CALVIN-PWY.

The 242-residue GT-S TPI sequence matches Q59994, and the assay used the graph direction. A second original separates the TktA AMP response from the canonical pairs and from the other species. The RPI fraction assays and deposited RPE structure now support their individual claims at their actual experimental scope. The 2018 WT kinetic table, the 2023 original AMP figure and table, the 2009 microscopy/fraction tables, two author coordinate deposits, two GenPept sequences, the historical gene frame and the retained original RPE report were reconciled to their individual edges.

### Explicit predecessor finding reassessment

completeness: supported. Targets: MetaCyc:CALVIN-PWY.

The only predecessor finding was already resolved by narrowing the aldolase mapping and activity scope. Its historical source limitations are carried forward. The new experiments refine four other catalysts.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:CALVIN-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### aldolase-source-recovery: Recover the historical aldolase complex and accession sources

major / resolved / confirmed; issue key: calvin-cycle-20261213-aldolase-source-recovery.

The maintained graph withholds the two unsupported historical aldolase complexes, their membership assertions and two exact mappings. Four activity associations are scoped to inspected current annotation links, older activity frames and primary cleavage assays. The four original historical bodies remain unrecovered.

Disposition: The earlier aldolase normalization remains in force. The native graph still withholds both historical aldolase assemblies and the two unsupported exact mappings. The new TPI, TktA, RPI and RPE evidence does not alter that disposition.

## Recommended Actions And Acceptance Checks

### recover-aldolase-sources

Recover and inspect the four exact historical bodies or a current authoritative replacement; reconcile components, coefficients, enzyme links and UniProt accessions before treating these edges and mappings as fully verified.

- Retain the historical hashes and acquisition failures.
- Inspect exact complex component coefficients and monomer accession links with strain scope.
- Update dependent edges and mappings through native curation history; rerun required gates and scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/calvin-cycle.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 117 top-level edges, 0 detailed contexts, and 113 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T120535Z-calvin-aldolase-scope-evidence-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The only predecessor finding was already resolved by narrowing the aldolase mapping and activity scope. Its historical source limitations are carried forward. The new experiments refine four other catalysts. |
| projection | Final generated record page and KGX export for MetaCyc:CALVIN-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The 242-residue GT-S TPI sequence matches Q59994, and the assay used the graph direction. A second original separates the TktA AMP response from the canonical pairs and from the other species. The RPI fraction assays and deposited RPE structure now support their individual claims at their actual experimental scope. |
| sytpi-kinetics | PMID:30538993; WT SyTPI (Table 1); Methods, enzyme activity, cloning and purification; Fig. 1B. | supports | G3P to DHAP was measured with a racemic glyceraldehyde 3-phosphate reagent and an α-glycerophosphate dehydrogenase/NADH coupling reaction. WT parameters were Km 0.80 ± 0.02 mM and kcat 1848 ± 43 s−1. WT gel filtration gave an apparent 54-kDa dimer. |
| sytpi-source | NCBIProtein:BAK50928.1; VERSION, GT-S source, SYNGTS_2180 and ORIGIN. | supports | The synthetic coding sequence came from GT-S BAK50928.1. The complete 242 residues match Kazusa Q59994. The cloned preparation retained three expression residues before that sequence. |
| sytpi-assembly | DOI:10.2210/pdb6bve/pdb; _struct_ref_seq, _struct_ref_seq_dif, assembly 1 and PGA coordinates. | supports | Both author chains align positions 4–245 to Q59994 residues 1–242. The dimeric deposit contains 2-phosphoglycolic acid in each chain. This compound is an analog in a crystal preparation. |
| tkt-source-gene | MetaCyc:G-404; Gene[@frameid=G-404], product and common-name, MetaCyc release 22.5. | supports | The historical gene names tktA and points to TKTASYN-MONOMER. It contains no sequence or UniProt accession. Current P73282 maps BAA17310.1 and KEGG sll1070. |
| tkt-reference-protein | NCBIProtein:BAA17310.1; VERSION, CDS coded_by and ORIGIN, complete 670-residue translation. | supports | The deposited BAA17310.1 reference matches every P73282 amino acid. The full 2023 expression-clone sequence is unavailable in the inspected source; the organism-level tktA product is used for the new measured inhibitor relation. |
| tkt-surrogate | PMID:37723200; Methods, cloning, purification, in vitro kinetic assays of transketolase with metabolite effectors; Results paragraph on syn-TKT and cn-TKT. | supports | Purified PCC 6803 genomic tktA was assayed with L-erythrulose and ribose 5-phosphate. Alcohol dehydrogenase-dependent NADH loss reported glycolaldehyde. The mixture contained magnesium and thiamine pyrophosphate. The reaction did not directly test either native canonical substrate pair or cofactor occupancy. |
| tkt-amp-control | DOI:10.1038/s42003-023-05318-8; Original supplement Fig. S18 pp. 21–22, middle AMP panel and paired control; Table S4 p. 36, Synechocystis tktA AMP row. | supports | At 1 mM AMP the fitted R5P Km was 620 ± 80 µM (mean ± SD; P=0.02 versus the no-AMP control assayed in parallel) and the Vmax comparison had P=0.53. The AMP curve falls below control at subsaturating R5P. Fig. S18 specifies eight substrate concentrations in triplicate and the S4 header specifies four replicate assays; these describe different reporting levels. |
| rpi-linked-fractions | PMID:19529819; Tables 1–2, RPI and 150-k rows, Figs. 2B and 3B, Methods and Table 2 footnotes. | supports | The rabbit polyclonal signal for RPI in whole PCC 6803 labeled 72.8 ± 2.1% at thylakoids. Preimmune serum and Western blots checked antibody specificity. 150-k fraction R5P-dependent GAPDH activity was 5.4 ± 1.2 µmol mg chlorophyll−1 h−1, with the R5P-free reaction used as blank. The linked activities resolve neither individual turnover nor a specific Kazusa protein allele. |
| rpe-structure | DOI:10.2210/pdb1tqj/pdb; Deposited assembly 1, P74061 reference mapping and all nonpolymer coordinate rows. | supports | Six P74061-mapped protein copies and water are modeled in 1TQJ. No zinc or other divalent metal is modeled. The deposited assembly is hexameric. |
| rpe-zinc-comparison | PMID:15333955; Printed p. 1689, active-site comparison, separate zinc-grown crystals. | supports | The authors reported that zinc-grown Synechocystis RPE crystals contained active-site zinc, data not shown. They did not measure a native catalytic metal occupancy or directional turnover. |

## Limits And Additional Notes

- The L-erythrulose donor is a surrogate. A no-AMP control resolves an in vitro response; native flux, a cellular AMP concentration-response and the exact sequence of the assay clone remain undetermined. The two formal transketolase pairs retain their issuer support.
- The 2018 TPI assay measured G3P to DHAP with racemic reagent in a coupled detection system. Its recombinant dimer and the separate Q59994 sequence match do not identify the historical mouse-linked TPIASYN monomer.
- PCC 6803 fraction assays contain several enzymes. The 1TQJ assembly contains no modeled divalent metal; zinc in a separate zinc-grown RPE crystal is a crystallization-condition observation. The per-subunit RPE/TktA cofactor annotations remain predicted.
- The two historical aldolase complex identifiers and four source bodies remain unavailable under the already resolved predecessor disposition.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-calvin-cycle-tpi-tkta-and-pentose-assays
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Calvin-Benson-Bassham cycle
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
verdict: pass_with_limitations
scientific_review: true
summary: The 13-member cycle now carries direct forward TPI kinetics from a full-length
  sequence-matched preparation and a source-scoped TktA response to AMP. The native
  model retains both canonical transketolase reactions. Eleven molecular assignments
  are explicitly predicted. The earlier aldolase finding remains resolved.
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
  - path: data/pathways/calvin-cycle.yaml
    sha256: 411bcb2b8e59fac154dd4462adca2ab0e640148917f4f4049c9b8c4cf25bbed2
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261214T120535Z-calvin-aldolase-scope-evidence-followup/review.yaml
    sha256: 295744beedbce7345b4b62674a98308ce9970844403682c04a60874482ab3dd5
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
- target_id: MetaCyc:CALVIN-PWY
  path: data/pathways/calvin-cycle.yaml
  label: Calvin-Benson-Bassham cycle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/calvin-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CALVIN-PWY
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
  - MetaCyc:CALVIN-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:CALVIN-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CALVIN-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/calvin-cycle.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 411bcb2b8e59fac154dd4462adca2ab0e640148917f4f4049c9b8c4cf25bbed2
  summary: The current native record has 117 top-level edges, 0 detailed contexts,
    and 113 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T120535Z-calvin-aldolase-scope-evidence-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 295744beedbce7345b4b62674a98308ce9970844403682c04a60874482ab3dd5
  summary: The only predecessor finding was already resolved by narrowing the aldolase
    mapping and activity scope. Its historical source limitations are carried forward.
    The new experiments refine four other catalysts.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:CALVIN-PWY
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
  summary: The 242-residue GT-S TPI sequence matches Q59994, and the assay used the
    graph direction. A second original separates the TktA AMP response from the canonical
    pairs and from the other species. The RPI fraction assays and deposited RPE structure
    now support their individual claims at their actual experimental scope.
- evidence_id: sytpi-kinetics
  kind: primary_source
  reference: PMID:30538993
  locator: WT SyTPI (Table 1); Methods, enzyme activity, cloning and purification;
    Fig. 1B.
  support: supports
  snapshot_sha256: 4b35484a6cb9f06f0f2626a28ba773e16e412d22b0c827171c2dcf07c46bfcc6
  summary: G3P to DHAP was measured with a racemic glyceraldehyde 3-phosphate reagent
    and an α-glycerophosphate dehydrogenase/NADH coupling reaction. WT parameters
    were Km 0.80 ± 0.02 mM and kcat 1848 ± 43 s−1. WT gel filtration gave an apparent
    54-kDa dimer.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sytpi-source
  kind: database
  reference: NCBIProtein:BAK50928.1
  locator: VERSION, GT-S source, SYNGTS_2180 and ORIGIN.
  support: supports
  snapshot_sha256: 593f0843651f92e48c29a63ea52caecb18f6d882a472945ded926e84f5967a69
  summary: The synthetic coding sequence came from GT-S BAK50928.1. The complete 242
    residues match Kazusa Q59994. The cloned preparation retained three expression
    residues before that sequence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sytpi-assembly
  kind: primary_source
  reference: DOI:10.2210/pdb6bve/pdb
  locator: _struct_ref_seq, _struct_ref_seq_dif, assembly 1 and PGA coordinates.
  support: supports
  snapshot_sha256: 3b955bbe5f44432ff66d3166e20f2a2c0007e5ff86894d3488f5f3992ed03d0d
  summary: Both author chains align positions 4–245 to Q59994 residues 1–242. The
    dimeric deposit contains 2-phosphoglycolic acid in each chain. This compound is
    an analog in a crystal preparation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tkt-source-gene
  kind: database
  reference: MetaCyc:G-404
  locator: Gene[@frameid=G-404], product and common-name, MetaCyc release 22.5.
  support: supports
  snapshot_sha256: 5e45eb1bab056e8f26a113860cada5e65fcca970ff8dd3f125c0946b2b5150fb
  summary: The historical gene names tktA and points to TKTASYN-MONOMER. It contains
    no sequence or UniProt accession. Current P73282 maps BAA17310.1 and KEGG sll1070.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tkt-reference-protein
  kind: database
  reference: NCBIProtein:BAA17310.1
  locator: VERSION, CDS coded_by and ORIGIN, complete 670-residue translation.
  support: supports
  snapshot_sha256: 4a076614b2b43f2d5d5fee66bb2e74ba5442176035afe3e17a465e1513b9cd0d
  summary: The deposited BAA17310.1 reference matches every P73282 amino acid. The
    full 2023 expression-clone sequence is unavailable in the inspected source; the
    organism-level tktA product is used for the new measured inhibitor relation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tkt-surrogate
  kind: primary_source
  reference: PMID:37723200
  locator: Methods, cloning, purification, in vitro kinetic assays of transketolase
    with metabolite effectors; Results paragraph on syn-TKT and cn-TKT.
  support: supports
  snapshot_sha256: 9ade2e2a7ed3147e85b0c5200610e1058f11aed1c8b5e4ec136872432aa40a22
  summary: Purified PCC 6803 genomic tktA was assayed with L-erythrulose and ribose
    5-phosphate. Alcohol dehydrogenase-dependent NADH loss reported glycolaldehyde.
    The mixture contained magnesium and thiamine pyrophosphate. The reaction did not
    directly test either native canonical substrate pair or cofactor occupancy.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tkt-amp-control
  kind: primary_source
  reference: DOI:10.1038/s42003-023-05318-8
  locator: Original supplement Fig. S18 pp. 21–22, middle AMP panel and paired control;
    Table S4 p. 36, Synechocystis tktA AMP row.
  support: supports
  snapshot_sha256: 9fdf5707e5d45194ba119957864e2085a604beb4fda0692a44df1ff3e04bf522
  summary: At 1 mM AMP the fitted R5P Km was 620 ± 80 µM (mean ± SD; P=0.02 versus
    the no-AMP control assayed in parallel) and the Vmax comparison had P=0.53. The
    AMP curve falls below control at subsaturating R5P. Fig. S18 specifies eight substrate
    concentrations in triplicate and the S4 header specifies four replicate assays;
    these describe different reporting levels.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: rpi-linked-fractions
  kind: primary_source
  reference: PMID:19529819
  locator: Tables 1–2, RPI and 150-k rows, Figs. 2B and 3B, Methods and Table 2 footnotes.
  support: supports
  snapshot_sha256: 8bb34c53b15c2c3c0dfd4cb087506d38d8db33d114857a966b34aa5fa713a128
  summary: The rabbit polyclonal signal for RPI in whole PCC 6803 labeled 72.8 ± 2.1%
    at thylakoids. Preimmune serum and Western blots checked antibody specificity.
    150-k fraction R5P-dependent GAPDH activity was 5.4 ± 1.2 µmol mg chlorophyll−1
    h−1, with the R5P-free reaction used as blank. The linked activities resolve neither
    individual turnover nor a specific Kazusa protein allele.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: rpe-structure
  kind: primary_source
  reference: DOI:10.2210/pdb1tqj/pdb
  locator: Deposited assembly 1, P74061 reference mapping and all nonpolymer coordinate
    rows.
  support: supports
  snapshot_sha256: 82634fa68bc743e07e6aa904266b60740c5d0fb0f95a7cbe7798d85f197bff1a
  summary: Six P74061-mapped protein copies and water are modeled in 1TQJ. No zinc
    or other divalent metal is modeled. The deposited assembly is hexameric.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: rpe-zinc-comparison
  kind: primary_source
  reference: PMID:15333955
  locator: Printed p. 1689, active-site comparison, separate zinc-grown crystals.
  support: supports
  snapshot_sha256: 8d8a288e2d1dfd545e5a6658f21e7bce524d133f069e316293de82a4e0fc531f
  summary: The authors reported that zinc-grown Synechocystis RPE crystals contained
    active-site zinc, data not shown. They did not measure a native catalytic metal
    occupancy or directional turnover.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 13-member cycle now carries direct forward TPI kinetics from a full-length
    sequence-matched preparation and a source-scoped TktA response to AMP. The native
    model retains both canonical transketolase reactions. Eleven molecular assignments
    are explicitly predicted. The earlier aldolase finding remains resolved.
  target_ids:
  - MetaCyc:CALVIN-PWY
  evidence_ids:
  - native
  - sytpi-kinetics
  - sytpi-source
  - sytpi-assembly
  - tkt-source-gene
  - tkt-reference-protein
  - tkt-surrogate
  - tkt-amp-control
  - rpi-linked-fractions
  - rpe-structure
  - rpe-zinc-comparison
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The 242-residue GT-S TPI sequence matches Q59994, and the assay used the
    graph direction. A second original separates the TktA AMP response from the canonical
    pairs and from the other species. The RPI fraction assays and deposited RPE structure
    now support their individual claims at their actual experimental scope. The 2018
    WT kinetic table, the 2023 original AMP figure and table, the 2009 microscopy/fraction
    tables, two author coordinate deposits, two GenPept sequences, the historical
    gene frame and the retained original RPE report were reconciled to their individual
    edges.
  target_ids:
  - MetaCyc:CALVIN-PWY
  evidence_ids:
  - native
  - sytpi-kinetics
  - sytpi-source
  - sytpi-assembly
  - tkt-source-gene
  - tkt-reference-protein
  - tkt-surrogate
  - tkt-amp-control
  - rpi-linked-fractions
  - rpe-structure
  - rpe-zinc-comparison
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The only predecessor finding was already resolved by narrowing the aldolase
    mapping and activity scope. Its historical source limitations are carried forward.
    The new experiments refine four other catalysts.
  target_ids:
  - MetaCyc:CALVIN-PWY
  evidence_ids:
  - native
  - sytpi-kinetics
  - sytpi-source
  - sytpi-assembly
  - tkt-source-gene
  - tkt-reference-protein
  - tkt-surrogate
  - tkt-amp-control
  - rpi-linked-fractions
  - rpe-structure
  - rpe-zinc-comparison
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:CALVIN-PWY
  evidence_ids:
  - projection
findings:
- finding_id: aldolase-source-recovery
  issue_key: calvin-cycle-20261213-aldolase-source-recovery
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Recover the historical aldolase complex and accession sources
  description: The maintained graph withholds the two unsupported historical aldolase
    complexes, their membership assertions and two exact mappings. Four activity associations
    are scoped to inspected current annotation links, older activity frames and primary
    cleavage assays. The four original historical bodies remain unrecovered.
  target_ids:
  - MetaCyc:CALVIN-PWY
  field_paths:
  - source_mappings[4]
  - source_mappings[5]
  - mechanistic_edges[calvin-edge-085]
  - mechanistic_edges[calvin-edge-086]
  - mechanistic_edges[calvin-edge-092]
  - mechanistic_edges[calvin-edge-093]
  - mechanistic_edges[calvin-edge-094]
  - mechanistic_edges[calvin-edge-095]
  evidence_ids:
  - native
  - sytpi-kinetics
  - sytpi-source
  - sytpi-assembly
  - tkt-source-gene
  - tkt-reference-protein
  - tkt-surrogate
  - tkt-amp-control
  - rpi-linked-fractions
  - rpe-structure
  - rpe-zinc-comparison
  - predecessor
  normalization_reason: Unavailable source bytes are not replaced with older frames
    that do not contain the claimed assertion.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/calvin-cycle.yaml
    role: maintained pathway record
  disposition_reason: The earlier aldolase normalization remains in force. The native
    graph still withholds both historical aldolase assemblies and the two unsupported
    exact mappings. The new TPI, TktA, RPI and RPE evidence does not alter that disposition.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T032932Z-calvin-cycle-causal-graph
    finding_id: aldolase-source-recovery
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-calvin-aldolase-scope-evidence-followup
    finding_id: aldolase-source-recovery
actions:
- action_id: recover-aldolase-sources
  description: Recover and inspect the four exact historical bodies or a current authoritative
    replacement; reconcile components, coefficients, enzyme links and UniProt accessions
    before treating these edges and mappings as fully verified.
  finding_ids:
  - aldolase-source-recovery
  target_ids:
  - MetaCyc:CALVIN-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/calvin-cycle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain the historical hashes and acquisition failures.
  - Inspect exact complex component coefficients and monomer accession links with
    strain scope.
  - Update dependent edges and mappings through native curation history; rerun required
    gates and scientific review.
limitations:
- The L-erythrulose donor is a surrogate. A no-AMP control resolves an in vitro response;
  native flux, a cellular AMP concentration-response and the exact sequence of the
  assay clone remain undetermined. The two formal transketolase pairs retain their
  issuer support.
- The 2018 TPI assay measured G3P to DHAP with racemic reagent in a coupled detection
  system. Its recombinant dimer and the separate Q59994 sequence match do not identify
  the historical mouse-linked TPIASYN monomer.
- PCC 6803 fraction assays contain several enzymes. The 1TQJ assembly contains no
  modeled divalent metal; zinc in a separate zinc-grown RPE crystal is a crystallization-condition
  observation. The per-subunit RPE/TktA cofactor annotations remain predicted.
- The two historical aldolase complex identifiers and four source bodies remain unavailable
  under the already resolved predecessor disposition.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T120535Z-calvin-aldolase-scope-evidence-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
