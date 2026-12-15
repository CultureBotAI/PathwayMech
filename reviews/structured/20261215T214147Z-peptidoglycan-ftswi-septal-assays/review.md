# Scientific successor review of Peptidoglycan cytoplasmic synthesis and recycling pathways

- Review: 20261215T214147Z-peptidoglycan-ftswi-septal-assays
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

FtsW has primary evidence for a septal glycan contribution in living E. coli; purified-complex assays distinguish lipid II binding from lack of detectable polymer. Microscopy locates both native FtsI and FtsW at the MC4100 division site. The imported, unreviewed MrdA accession is identified as a prediction. Both predecessor findings remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP5060 | data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml | maintained | Peptidoglycan cytoplasmic synthesis and recycling pathways |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP5060 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | WikiPathways:WP5060 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP5060.

FtsW has primary evidence for a septal glycan contribution in living E. coli; purified-complex assays distinguish lipid II binding from lack of detectable polymer. Microscopy locates both native FtsI and FtsW at the MC4100 division site. The imported, unreviewed MrdA accession is identified as a prediction. Both predecessor findings remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP5060.

The original whole-cell experiment isolates FtsW and PBP1B contributions to glycan labeling. Untagged FtsI and FtsW were observed by independent antibody stains at the division plane. The K-12 UniProt records and QuickGO bind that interpretation. The previously supported PBP1B and MltA evidence and all coefficients are retained. The 1998 study used native MC4100 protein and antibody controls. Yang et al. measured a glycan-derived signal in living BW25113 and comparison strains. The Li study measured NBD-lipid II binding by a purified tagged complex, and Leclercq reported the product chromatograms in Fig. 5A. These preparation-specific outcomes are recorded separately.

### Explicit predecessor finding reassessment

completeness: concern. Targets: WikiPathways:WP5060.

Carry both immediate predecessor findings forward as open. The septal experiments materially narrow periplasmic-assembly-remodeling. They do not identify the remaining aggregate steps, the NagB sugar handoff or all MurP phosphotransfer partners.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP5060.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### periplasmic-assembly-remodeling: Periplasmic assembly and remodeling retain aggregate boundaries despite measured septal glycan synthesis

major / open / confirmed; issue key: peptidoglycan-wikipathways-20261213-periplasmic-assembly-remodeling.

The d89b1 aggregate still combines flipping, glycan polymerization and peptide cross-linking. The intact-cell assay establishes a septal glycan contribution from FtsW. Separate purified preparations bound lipid II or yielded no detectable polymer. The two cell-division-site localizations describe the proteins. Prior PBP1B and MltA product measurements remain in place. Complete in vivo polymer turnover and an elementary bond-level sequence for this source event remain unresolved.

Disposition: The new experiments distinguish a cellular biosynthetic contribution, isolated-complex binding and protein localization. These do not resolve all the elementary operations within the issued aggregate.

### sugar-and-pts-handoffs: Sugar-state and phosphotransfer connections remain unresolved

major / open / confirmed; issue key: peptidoglycan-wikipathways-20261213-sugar-and-pts-handoffs.

NagB alpha/beta-specific chemical states and MurP beta-muramate phosphate differ from neighboring broader sugar classes. The new MltA and PBP1B experiments do not establish a connecting mutarotation step or identify all physiological partners and transfers behind the generic MurP phosphohistidyl carrier.

Disposition: The new periplasmic evidence does not address the independent sugar-state and PTS-chain gaps.

## Recommended Actions And Acceptance Checks

### resolve-periplasmic-assembly-remodeling

Preserve the newly supported, construct-qualified MltA and PBP1B roles. Resolve source-specific flipping, glycan elongation, cross-linking and wall-cleavage contexts with exact molecular states and edge-local evidence; distinguish proposed catalytic intermediates from observed products. Preserve issued source events when adding supported detailed contexts.

- Bind exact source files with edge-specific support, construct and compartment scope.
- Validate chemical roles and identities, regenerate projections, and save a successor scientific assessment through native history.

### resolve-sugar-and-pts-handoffs

Inspect exact E. coli sugar-state and PTS-transfer evidence before connecting anomer-specific and broader pools or replacing generic histidyl carrier states. Keep physiological MurP-dependent growth evidence distinct from direct phosphate-transfer measurements.

- Bind exact source files with edge-specific support, construct and compartment scope.
- Validate chemical roles and identities, regenerate projections, and save a successor scientific assessment through native history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 215 top-level edges, 0 detailed contexts, and 142 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T110447Z-mlta-pbp1b-primary-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Carry both immediate predecessor findings forward as open. The septal experiments materially narrow periplasmic-assembly-remodeling. They do not identify the remaining aggregate steps, the NagB sugar handoff or all MurP phosphotransfer partners. |
| projection | Final generated record page and KGX export for WikiPathways:WP5060; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The original whole-cell experiment isolates FtsW and PBP1B contributions to glycan labeling. Untagged FtsI and FtsW were observed by independent antibody stains at the division plane. The K-12 UniProt records and QuickGO bind that interpretation. The previously supported PBP1B and MltA evidence and all coefficients are retained. |
| mc4100-microscopy | PMID:9603865; Figures 1–3 (FtsI) and 8–10 (FtsW); Methods, immunofluorescence and western analysis; Results, the two localization subsections. | supports | In exponentially growing MC4100, indirect immunofluorescence of the endogenous proteins produced midcell bands in approximately 50% (FtsI) or more than 50% (FtsW) of cells. Fig. 1B shows the blocking-peptide control. Figs. 2–3 and 9–10 use independent depletion and immunoblot controls. Occasional polar staining and less clear patterns were reported for FtsW. Neither colocalization with FtsZ, ring membership, protein interactions, wall incorporation, direction of catalysis nor whole-event location is measured by these images. |
| septal-glycan-in-cells | PMID:33495624; PMC-deposited author manuscript, Fig. 1a–c and legend; Results, FtsW is an essential septal PGTase in vivo. | supports | Alkyne-NAM labels newly made glycan chains in live E. coli. In the FtsW comparison, septa labeled fell from 34 ± 4% (970 cells) to 22 ± 4% (723 cells) after selective inactivation. Median intensity in labeled cells was 70 ± 4% of untreated. The estimated reduction in total septal signal was about 55%; errors are SEM, three experiments. BW25113 WT retained a robust signal under both conditions. A separate background testing PBP1B gave 32 ± 1% to 14 ± 3% labeled septa and about 72% total signal loss. The dual FtsW/PBP1B condition approached the MurJ control background. This supports septal glycan assembly in cells. It neither measures an elementary isolated-enzyme rate nor identifies the full polymer distribution. |
| purified-ftswi-binding | PMID:34986161; Published PLOS XML; Figs. 9–10, WT W3 row and adjoining Results; Methods, expression/purification of FtsW-FtsI/PBP3 and fluorescence anisotropy. | supports | His-FtsW and untagged FtsI from E. coli were coexpressed in C43(DE3) and purified from detergent-solubilized membranes. Fluorescence anisotropy for the WT complex gave a fitted Kd of 0.13 µM with NBD-lipid II; the plotted anisotropies are means ± SD of triplicates. No uncertainty for the fitted WT Kd is tabulated. The authors reported no detectable enzymatic activity for their WT complex. These are distinct binding and product observations. The assay does not identify the contacted subunit or establish catalysis by the purified preparation. |
| purified-ftswi-products | PMID:28233869; Published Scientific Reports XML; Fig. 2, FtsW/PBP3 association; Fig. 5A and accompanying Results; Fig. 5B control-lane scope. | supports | The E. coli FtsW and FtsW–PBP3 chromatograms in Fig. 5A retain the PentaP peak and the authors report no polymerization under the stated conditions. Figure 5B is a different TLC experiment with no-protein and PBP1b controls; its other test lanes are orthologues. The reconstitution outcome has no negative implication for the separate intact-cell measurement. |
| division-plane-definition | GO:0032153; QuickGO results[0] id, name, aspect, definition and exact synonym; paired P0AD68 and P0ABG4 issuer GO cross-references. | supports | The active cellular component is the plane of division, generally at midcell in bacteria. Both exact K-12 accessions carry IDA:EcoliWiki for this term. The recorded evidence supports spatial localization of each protein. The separate GO:0030428 source defines a peptidoglycan-containing wall structure and its synonym septum is broad. Neither the wall structure nor membership of a specific septal ring or polymerizing assembly is assigned from the immunofluorescence. |
| mrda-species-inference | UniProtKB:Q2TL65; Original UniProt entry, organism, FUNCTION and CAUTION comments. | supports | Taxon 562, unreviewed Q2TL65. The role comes from the HAMAP rule MF_02081 and the record notes missing conserved residues for propagation of feature annotation. |

## Limits And Additional Notes

- The native diagram combines several distinct material transformations. Septal alkyne-NAM incorporation and a purified ligand-binding curve do not determine complete native polymer turnover, chain length, exact stoichiometry or a reconstituted E. coli FtsW product. The simple wild-type FtsW complex was inactive under the two inspected purified assay conditions.
- The 1998 localization is protein- and cell-state-specific. The division-plane identifier does not assign the material to the septal wall or a specific ring, or localize every other controller of d89b1.
- Q2TL65 remains a predicted source-diagram assignment at species scope. No K-12 construct is matched to that accession. The predecessor sugar-state and PTS-transfer limitations also remain.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-peptidoglycan-ftswi-septal-assays
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Peptidoglycan cytoplasmic synthesis and recycling
  pathways
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The assessment uses the primary-source readings and curation
    performed within the same Codex session.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: FtsW has primary evidence for a septal glycan contribution in living E. coli;
  purified-complex assays distinguish lipid II binding from lack of detectable polymer.
  Microscopy locates both native FtsI and FtsW at the MC4100 division site. The imported,
  unreviewed MrdA accession is identified as a prediction. Both predecessor findings
  remain open.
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
  - path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    sha256: 9629fac4287f4b38dc5ad23c3db5bc85c97ef6bed03c9dc4a344e8e806d1b1b0
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T110447Z-mlta-pbp1b-primary-followup/review.yaml
    sha256: 84a433be68d3806a76782ff3c353e8ec6d9e226e58657f5d165ffe4bed40b17c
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
- target_id: WikiPathways:WP5060
  path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
  label: Peptidoglycan cytoplasmic synthesis and recycling pathways
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP5060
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
  - WikiPathways:WP5060
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - WikiPathways:WP5060
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP5060
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 9629fac4287f4b38dc5ad23c3db5bc85c97ef6bed03c9dc4a344e8e806d1b1b0
  summary: The current native record has 215 top-level edges, 0 detailed contexts,
    and 142 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T110447Z-mlta-pbp1b-primary-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 84a433be68d3806a76782ff3c353e8ec6d9e226e58657f5d165ffe4bed40b17c
  summary: Carry both immediate predecessor findings forward as open. The septal experiments
    materially narrow periplasmic-assembly-remodeling. They do not identify the remaining
    aggregate steps, the NagB sugar handoff or all MurP phosphotransfer partners.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP5060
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
  summary: The original whole-cell experiment isolates FtsW and PBP1B contributions
    to glycan labeling. Untagged FtsI and FtsW were observed by independent antibody
    stains at the division plane. The K-12 UniProt records and QuickGO bind that interpretation.
    The previously supported PBP1B and MltA evidence and all coefficients are retained.
- evidence_id: mc4100-microscopy
  kind: primary_source
  reference: PMID:9603865
  locator: Figures 1–3 (FtsI) and 8–10 (FtsW); Methods, immunofluorescence and western
    analysis; Results, the two localization subsections.
  summary: In exponentially growing MC4100, indirect immunofluorescence of the endogenous
    proteins produced midcell bands in approximately 50% (FtsI) or more than 50% (FtsW)
    of cells. Fig. 1B shows the blocking-peptide control. Figs. 2–3 and 9–10 use independent
    depletion and immunoblot controls. Occasional polar staining and less clear patterns
    were reported for FtsW. Neither colocalization with FtsZ, ring membership, protein
    interactions, wall incorporation, direction of catalysis nor whole-event location
    is measured by these images.
  support: supports
  snapshot_sha256: 1c889db8a6f9b237693394282461e56a5d7bdd0705994c9daaba2b4c664e80b7
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: septal-glycan-in-cells
  kind: primary_source
  reference: PMID:33495624
  locator: PMC-deposited author manuscript, Fig. 1a–c and legend; Results, FtsW is
    an essential septal PGTase in vivo.
  summary: Alkyne-NAM labels newly made glycan chains in live E. coli. In the FtsW
    comparison, septa labeled fell from 34 ± 4% (970 cells) to 22 ± 4% (723 cells)
    after selective inactivation. Median intensity in labeled cells was 70 ± 4% of
    untreated. The estimated reduction in total septal signal was about 55%; errors
    are SEM, three experiments. BW25113 WT retained a robust signal under both conditions.
    A separate background testing PBP1B gave 32 ± 1% to 14 ± 3% labeled septa and
    about 72% total signal loss. The dual FtsW/PBP1B condition approached the MurJ
    control background. This supports septal glycan assembly in cells. It neither
    measures an elementary isolated-enzyme rate nor identifies the full polymer distribution.
  support: supports
  snapshot_sha256: a56462ade5ce40ed5360a2636d846ce567d2bdc59effbf19b68189aaea5606d9
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-ftswi-binding
  kind: primary_source
  reference: PMID:34986161
  locator: Published PLOS XML; Figs. 9–10, WT W3 row and adjoining Results; Methods,
    expression/purification of FtsW-FtsI/PBP3 and fluorescence anisotropy.
  summary: His-FtsW and untagged FtsI from E. coli were coexpressed in C43(DE3) and
    purified from detergent-solubilized membranes. Fluorescence anisotropy for the
    WT complex gave a fitted Kd of 0.13 µM with NBD-lipid II; the plotted anisotropies
    are means ± SD of triplicates. No uncertainty for the fitted WT Kd is tabulated.
    The authors reported no detectable enzymatic activity for their WT complex. These
    are distinct binding and product observations. The assay does not identify the
    contacted subunit or establish catalysis by the purified preparation.
  support: supports
  snapshot_sha256: f483f2b17ba3cb4fb635849279a4b940e062f93027d39c41863cdb3b89610c5c
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-ftswi-products
  kind: primary_source
  reference: PMID:28233869
  locator: Published Scientific Reports XML; Fig. 2, FtsW/PBP3 association; Fig. 5A
    and accompanying Results; Fig. 5B control-lane scope.
  summary: The E. coli FtsW and FtsW–PBP3 chromatograms in Fig. 5A retain the PentaP
    peak and the authors report no polymerization under the stated conditions. Figure
    5B is a different TLC experiment with no-protein and PBP1b controls; its other
    test lanes are orthologues. The reconstitution outcome has no negative implication
    for the separate intact-cell measurement.
  support: supports
  snapshot_sha256: 1bcac61e5634eb2e6ae7d4678779b3aeb713846282493a0a16c05e0300bf0f52
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: division-plane-definition
  kind: database
  reference: GO:0032153
  locator: QuickGO results[0] id, name, aspect, definition and exact synonym; paired
    P0AD68 and P0ABG4 issuer GO cross-references.
  summary: The active cellular component is the plane of division, generally at midcell
    in bacteria. Both exact K-12 accessions carry IDA:EcoliWiki for this term. The
    recorded evidence supports spatial localization of each protein. The separate
    GO:0030428 source defines a peptidoglycan-containing wall structure and its synonym
    septum is broad. Neither the wall structure nor membership of a specific septal
    ring or polymerizing assembly is assigned from the immunofluorescence.
  support: supports
  snapshot_sha256: 2488b76a166c17d9721dba8697cd6111c9120b5663960fd8c3414377b6f41de9
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: mrda-species-inference
  kind: database
  reference: UniProtKB:Q2TL65
  locator: Original UniProt entry, organism, FUNCTION and CAUTION comments.
  summary: Taxon 562, unreviewed Q2TL65. The role comes from the HAMAP rule MF_02081
    and the record notes missing conserved residues for propagation of feature annotation.
  snapshot_sha256: 4dcb72b8eeb84d0f947b8f902e36fb6f33d64d35c702eae8f0b27abefd30f99d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: FtsW has primary evidence for a septal glycan contribution in living E.
    coli; purified-complex assays distinguish lipid II binding from lack of detectable
    polymer. Microscopy locates both native FtsI and FtsW at the MC4100 division site.
    The imported, unreviewed MrdA accession is identified as a prediction. Both predecessor
    findings remain open.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - native
  - mc4100-microscopy
  - septal-glycan-in-cells
  - purified-ftswi-binding
  - purified-ftswi-products
  - division-plane-definition
  - mrda-species-inference
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The original whole-cell experiment isolates FtsW and PBP1B contributions
    to glycan labeling. Untagged FtsI and FtsW were observed by independent antibody
    stains at the division plane. The K-12 UniProt records and QuickGO bind that interpretation.
    The previously supported PBP1B and MltA evidence and all coefficients are retained.
    The 1998 study used native MC4100 protein and antibody controls. Yang et al. measured
    a glycan-derived signal in living BW25113 and comparison strains. The Li study
    measured NBD-lipid II binding by a purified tagged complex, and Leclercq reported
    the product chromatograms in Fig. 5A. These preparation-specific outcomes are
    recorded separately.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - native
  - mc4100-microscopy
  - septal-glycan-in-cells
  - purified-ftswi-binding
  - purified-ftswi-products
  - division-plane-definition
  - mrda-species-inference
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Carry both immediate predecessor findings forward as open. The septal experiments
    materially narrow periplasmic-assembly-remodeling. They do not identify the remaining
    aggregate steps, the NagB sugar handoff or all MurP phosphotransfer partners.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - native
  - mc4100-microscopy
  - septal-glycan-in-cells
  - purified-ftswi-binding
  - purified-ftswi-products
  - division-plane-definition
  - mrda-species-inference
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - projection
findings:
- finding_id: periplasmic-assembly-remodeling
  issue_key: peptidoglycan-wikipathways-20261213-periplasmic-assembly-remodeling
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Periplasmic assembly and remodeling retain aggregate boundaries despite measured
    septal glycan synthesis
  description: The d89b1 aggregate still combines flipping, glycan polymerization
    and peptide cross-linking. The intact-cell assay establishes a septal glycan contribution
    from FtsW. Separate purified preparations bound lipid II or yielded no detectable
    polymer. The two cell-division-site localizations describe the proteins. Prior
    PBP1B and MltA product measurements remain in place. Complete in vivo polymer
    turnover and an elementary bond-level sequence for this source event remain unresolved.
  target_ids:
  - WikiPathways:WP5060
  field_paths:
  - reactions
  - mechanistic_edges[causal-review-95]
  - mechanistic_edges[causal-review-43]
  - mechanistic_edges[causal-review-44]
  - participants
  - mechanistic_edges[mlta-2013-sacculus-assay]
  - mechanistic_edges[causal-review-64]
  - mechanistic_edges[causal-review-94]
  - mechanistic_edges[septal-location-ftsi]
  - mechanistic_edges[septal-location-ftsw]
  evidence_ids:
  - native
  - mc4100-microscopy
  - septal-glycan-in-cells
  - purified-ftswi-binding
  - purified-ftswi-products
  - division-plane-definition
  - mrda-species-inference
  - predecessor
  normalization_reason: The new experiments distinguish a cellular biosynthetic contribution,
    isolated-complex binding and protein localization. These do not resolve all the
    elementary operations within the issued aggregate.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000813Z-peptidoglycan-wikipathways-causal-graph
    finding_id: periplasmic-assembly-remodeling
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-murp-primary-followup
    finding_id: periplasmic-assembly-remodeling
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T110447Z-mlta-pbp1b-primary-followup
    finding_id: periplasmic-assembly-remodeling
  disposition_reason: The new experiments distinguish a cellular biosynthetic contribution,
    isolated-complex binding and protein localization. These do not resolve all the
    elementary operations within the issued aggregate.
- finding_id: sugar-and-pts-handoffs
  issue_key: peptidoglycan-wikipathways-20261213-sugar-and-pts-handoffs
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Sugar-state and phosphotransfer connections remain unresolved
  description: NagB alpha/beta-specific chemical states and MurP beta-muramate phosphate
    differ from neighboring broader sugar classes. The new MltA and PBP1B experiments
    do not establish a connecting mutarotation step or identify all physiological
    partners and transfers behind the generic MurP phosphohistidyl carrier.
  target_ids:
  - WikiPathways:WP5060
  field_paths:
  - mechanistic_edges
  - reactions
  - participants
  evidence_ids:
  - native
  - mc4100-microscopy
  - septal-glycan-in-cells
  - purified-ftswi-binding
  - purified-ftswi-products
  - division-plane-definition
  - mrda-species-inference
  - predecessor
  normalization_reason: The new periplasmic evidence does not address the independent
    sugar-state and PTS-chain gaps.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000813Z-peptidoglycan-wikipathways-causal-graph
    finding_id: sugar-and-pts-handoffs
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-murp-primary-followup
    finding_id: sugar-and-pts-handoffs
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T110447Z-mlta-pbp1b-primary-followup
    finding_id: sugar-and-pts-handoffs
  disposition_reason: The new periplasmic evidence does not address the independent
    sugar-state and PTS-chain gaps.
actions:
- action_id: resolve-periplasmic-assembly-remodeling
  description: Preserve the newly supported, construct-qualified MltA and PBP1B roles.
    Resolve source-specific flipping, glycan elongation, cross-linking and wall-cleavage
    contexts with exact molecular states and edge-local evidence; distinguish proposed
    catalytic intermediates from observed products. Preserve issued source events
    when adding supported detailed contexts.
  finding_ids:
  - periplasmic-assembly-remodeling
  target_ids:
  - WikiPathways:WP5060
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  acceptance_checks:
  - Bind exact source files with edge-specific support, construct and compartment
    scope.
  - Validate chemical roles and identities, regenerate projections, and save a successor
    scientific assessment through native history.
- action_id: resolve-sugar-and-pts-handoffs
  description: Inspect exact E. coli sugar-state and PTS-transfer evidence before
    connecting anomer-specific and broader pools or replacing generic histidyl carrier
    states. Keep physiological MurP-dependent growth evidence distinct from direct
    phosphate-transfer measurements.
  finding_ids:
  - sugar-and-pts-handoffs
  target_ids:
  - WikiPathways:WP5060
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  acceptance_checks:
  - Bind exact source files with edge-specific support, construct and compartment
    scope.
  - Validate chemical roles and identities, regenerate projections, and save a successor
    scientific assessment through native history.
limitations:
- The native diagram combines several distinct material transformations. Septal alkyne-NAM
  incorporation and a purified ligand-binding curve do not determine complete native
  polymer turnover, chain length, exact stoichiometry or a reconstituted E. coli FtsW
  product. The simple wild-type FtsW complex was inactive under the two inspected
  purified assay conditions.
- The 1998 localization is protein- and cell-state-specific. The division-plane identifier
  does not assign the material to the septal wall or a specific ring, or localize
  every other controller of d89b1.
- Q2TL65 remains a predicted source-diagram assignment at species scope. No K-12 construct
  is matched to that accession. The predecessor sugar-state and PTS-transfer limitations
  also remain.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T110447Z-mlta-pbp1b-primary-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
