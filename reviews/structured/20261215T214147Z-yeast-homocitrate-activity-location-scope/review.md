# Scientific successor review of L-lysine biosynthesis IV

- Review: 20261215T214147Z-yeast-homocitrate-activity-location-scope
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The source model records a cytosolic homocitrate-synthesis assignment. The positive yeast graph retains the measured locations of Lys20 and Lys21 and the functional rescue by Lys20 targeting variants, while the reaction compartment remains unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | data/pathways/l-lysine-biosynthesis-iv.yaml | maintained | L-lysine biosynthesis IV |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The source model records a cytosolic homocitrate-synthesis assignment. The positive yeast graph retains the measured locations of Lys20 and Lys21 and the functional rescue by Lys20 targeting variants, while the reaction compartment remains unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Independent expression clones connect Lys20 and Lys21 to the 47- and 49-kDa nuclear-fraction bands. A separate mitochondrial proteome shows depletion of both proteins on purification. The LoQAtE data retain distinct Lys20 and Lys21 reporter responses. Double-deletion complementation by two mislocalized Lys20 variants supplies a pathway readout, with empty-vector and catalytic-mutant comparisons. Chen et al. separate shared antibody reactivity, isoform-specific clone mobilities and biochemical fractionation. The proteomics and LoQAtE source workbooks identify both systematic loci. The Scott and Pillus strain and plasmid table distinguishes the two localization constructs and the two substitutions. Exact provenance and preparation scope remain explicit for the earlier Odc studies.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The unsupported cytosolic homocitrate-synthesis relation has been removed. Native enzyme distributions, lysine rescue and reconstituted Odc1/Odc2 exchange retain their distinct evidence. The physiological intermediate transfer question remains open.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### compartment-transport-gaps: Lys20/Lys21 localization and Odc exchange constrain lysine synthesis, while the native intermediate transfers remain open

major / open / confirmed; issue key: lysine-yeast-20261213-compartment-transport.

The nuclear enrichment of untagged Lys20 and Lys21 and the lysine rescue by Lys20 targeting variants narrow the homocitrate question. The separate Odc experiments establish 2-oxoadipate/2-oxoglutarate exchange in reconstituted vesicles. The producing compartment for native homocitrate, its subsequent passage, physiological Odc counter-substrates and saccharopine access to Lys1 remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-compartment-transfers

Retain the measured Lys20/Lys21 distributions and the Odc carrier exchange. Seek compartment-resolved wild-type homocitrate synthesis and transfer, physiological Odc counter-substrates and saccharopine passage to Lys1. New isoform-specific evidence would be needed to assert a native mitochondrial Lys21 pool.

- Preserve tag, promoter, strain, assay direction and inferred annotation scope.
- Support each new transfer with an inspected primary or traceable structured assertion; shared chemical identity alone is insufficient.
- Save supported changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-lysine-biosynthesis-iv.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 109 top-level edges, 0 detailed contexts, and 39 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-lysine-yeast-odc-counterexchange/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The unsupported cytosolic homocitrate-synthesis relation has been removed. Native enzyme distributions, lysine rescue and reconstituted Odc1/Odc2 exchange retain their distinct evidence. The physiological intermediate transfer question remains open. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Independent expression clones connect Lys20 and Lys21 to the 47- and 49-kDa nuclear-fraction bands. A separate mitochondrial proteome shows depletion of both proteins on purification. The LoQAtE data retain distinct Lys20 and Lys21 reporter responses. Double-deletion complementation by two mislocalized Lys20 variants supplies a pathway readout, with empty-vector and catalytic-mutant comparisons. |
| odc-reconstitution | PMID:11013234 https://doi.org/10.1074/jbc.M004332200; Methods pp. 1916–1917, Fig. 3 and Table I p. 1918, Fig. 4 and Table II p. 1919, Table IV p. 1920. | supports | Separate His6-tagged carriers purified from yeast mitochondria each supported uptake of labeled oxoglutarate when oxoadipate was inside. The two preparations gave 85.0 and 22.1 mmol/min/g protein, versus 0.4 and 0.2 without internal organic substrate. Inhibition constants specifically describe competition with external oxoglutarate. |
| odc-compartment | PMID:11013234 https://doi.org/10.1074/jbc.M004332200; Native mitochondrial immunoblot, Fig. 1 and Fig. 2 with Aac2p and mitochondrial Hsp70 fractionation controls, pp. 1917–1918. | supports | Antibody detection and fractionation establish native inner-membrane localization in YPH499. The same study distinguishes the proteins purified from individual expression plasmids. |
| yeast-growth-rescue | PMID:28784321 https://pubmed.ncbi.nlm.nih.gov/28784321/; NCBI PubMed XML, author abstract, conditional growth on 2% glucose in lysine-prototroph YPH499 derivatives. | supports | Combined loss of YHM2, ODC1 and ODC2 caused a lysine growth defect, whereas the single yhm2 and double odc1 odc2 genotypes retained growth. Lysine rescued the triple mutant and 2-aminoadipate was partially effective. |
| s288c-odc1 | UniProtKB:Q03028; Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence and FUNCTION/SUBCELLULAR LOCATION. | supports | ODC1 maps to YPL134C and the S288C reference protein is 310 residues. |
| s288c-odc2 | UniProtKB:Q99297; Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence and FUNCTION/SUBCELLULAR LOCATION. | supports | ODC2 maps to YOR222W and the S288C reference protein is 307 residues. |
| transport-process | GO:1990551 https://www.ebi.ac.uk/QuickGO/term/GO:1990551; Original QuickGO definition and PMID:11013234 definition xref. | supports | The process term includes movement into or out of a mitochondrion. The term alone does not determine net flux. |
| transport-function | GO:0005310 https://www.ebi.ac.uk/QuickGO/term/GO:0005310; Original QuickGO name, definition and term status. | supports | Dicarboxylic acid transmembrane transporter activity specifies movement across a membrane. Vesicle measurements identify the particular substrates in this record. |
| hcs-native-fractions | PMID:9099739; Primary publisher PDF, pp. 10840–10845. Figures 1 and 3–8. Nuclear lanes, expression clones 9 and 20, DAPI and membrane/nuclear fractions. | supports | The 47- and 49-kDa bands corresponding to Lys20 and Lys21 were predominantly nuclear. Antibodies had differing selectivities, and the high-density membrane fraction could contain nuclear fragments. |
| lys20-targeting-rescue | PMID:20810648; Primary publisher PDF, pp. 1907–1908, Figures 4C and 5A/B. Microscopy and plasmid methods on pp. 1910–1911. | supports | Cytoplasm-enriched ΔC10 and NES Lys20 constructs supported lysine-independent growth, as did wild-type Lys20. The separate R31A and E155A variants and empty-vector control did not rescue growth. |
| lys20-genotypes | PMID:20810648, Supplemental Table S1; Publisher Word document. Strain LPY11411, complementing transformants LPY13837, LPY15138 and LPY15227, and pRS202 derivative rows. | supports | The W303 double-deletion strain received distinct plasmids carrying the wild-type, ΔC10 or NES Lys20 constructs. The two active-site variants are separately cataloged. |
| hcs-mito-purification | DOI:10.1016/j.celrep.2017.06.014; Original Table S1, Results - Summary of Study, rows 1082 and 1137, columns AT, AV, AW and independent profiling in AO–AR. | supports | Mean log2 purified/crude mitochondrial ratios were −1.83045 for Lys21 and −1.71312 for Lys20 across four replicates. Both were Class 3, with no high-confidence mitochondrial assignment. |
| hcs-gfp-conditions | DOI:10.1093/nar/gkt933; LoQAtE laboratory Proteome Summary workbook, Sheet1, rows 240 and 3729, including the six localization columns. | supports | The Lys20 reporter was nuclear in all six conditions. The Lys21 reporter was cytosolic after DTT, peroxide or starvation and below threshold in the other three conditions. |
| lys21-issuer-inference | UniProtKB:Q12122; Version 205, SUBCELLULAR LOCATION /comments/5/subcellularLocations/0, and GO cross-references for nucleus and mitochondrion. | supports | The reviewed mitochondrial annotation uses curator inference ECO:0000305. The GO mitochondrion IEA is derived from UniProtKB-SubCell. The quantitative mitochondrial fractionation and nuclear data have separate provenance. |

## Limits And Additional Notes

- Reconstituted transport measured labeled 2-oxoglutarate with the unlabelled partner inside. The data do not quantify individual native oxoadipate export rates.
- The 2017 experiment was inspected as an indexed author abstract. The 2001 study used a lys2-801 parent and did not directly test lysine synthesis by that strain.
- The experimentally amplified donor allele sequences were not reported. S288C accessions identify the orthologous reference proteins, and the His6 tags are explicit.
- The 49-kDa native band is connected to Lys21 through an expression clone. Shared antibody reactivity limits assignment of fluorescence in individual cells. The mitochondrial depletion ratio leaves a minor or condition-specific pool possible.
- The GFP rows are reporter measurements under defined conditions. The Lys20 growth comparisons establish rescue in a deletion background. Neither experiment places native chemical turnover in a specific compartment.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-yeast-homocitrate-activity-location-scope
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-lysine biosynthesis IV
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
verdict: needs_curation
scientific_review: true
summary: The source model records a cytosolic homocitrate-synthesis assignment. The
  positive yeast graph retains the measured locations of Lys20 and Lys21 and the functional
  rescue by Lys20 targeting variants, while the reaction compartment remains unresolved.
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
  - path: data/pathways/l-lysine-biosynthesis-iv.yaml
    sha256: 3ba9579cb744ce3e9696c53f0efbdafbb90cf3d7a003eb4f510f7f42d9ec2352
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-lysine-yeast-odc-counterexchange/review.yaml
    sha256: 012326c504c0bc6c707f5886e865e771dcd5c28a1033017ae8122dd6ecb99b85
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
- target_id: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  path: data/pathways/l-lysine-biosynthesis-iv.yaml
  label: L-lysine biosynthesis IV
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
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
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-lysine-biosynthesis-iv.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 3ba9579cb744ce3e9696c53f0efbdafbb90cf3d7a003eb4f510f7f42d9ec2352
  summary: The current native record has 109 top-level edges, 0 detailed contexts,
    and 39 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-lysine-yeast-odc-counterexchange/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 012326c504c0bc6c707f5886e865e771dcd5c28a1033017ae8122dd6ecb99b85
  summary: The unsupported cytosolic homocitrate-synthesis relation has been removed.
    Native enzyme distributions, lysine rescue and reconstituted Odc1/Odc2 exchange
    retain their distinct evidence. The physiological intermediate transfer question
    remains open.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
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
  summary: Independent expression clones connect Lys20 and Lys21 to the 47- and 49-kDa
    nuclear-fraction bands. A separate mitochondrial proteome shows depletion of both
    proteins on purification. The LoQAtE data retain distinct Lys20 and Lys21 reporter
    responses. Double-deletion complementation by two mislocalized Lys20 variants
    supplies a pathway readout, with empty-vector and catalytic-mutant comparisons.
- evidence_id: odc-reconstitution
  kind: primary_source
  reference: PMID:11013234 https://doi.org/10.1074/jbc.M004332200
  locator: Methods pp. 1916–1917, Fig. 3 and Table I p. 1918, Fig. 4 and Table II
    p. 1919, Table IV p. 1920.
  snapshot_sha256: 21b98239de95cf3bdee686f74c3fb354292f69b5bd9d1f940e1fdf4de291ef0c
  support: supports
  summary: Separate His6-tagged carriers purified from yeast mitochondria each supported
    uptake of labeled oxoglutarate when oxoadipate was inside. The two preparations
    gave 85.0 and 22.1 mmol/min/g protein, versus 0.4 and 0.2 without internal organic
    substrate. Inhibition constants specifically describe competition with external
    oxoglutarate.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: odc-compartment
  kind: primary_source
  reference: PMID:11013234 https://doi.org/10.1074/jbc.M004332200
  locator: Native mitochondrial immunoblot, Fig. 1 and Fig. 2 with Aac2p and mitochondrial
    Hsp70 fractionation controls, pp. 1917–1918.
  snapshot_sha256: 21b98239de95cf3bdee686f74c3fb354292f69b5bd9d1f940e1fdf4de291ef0c
  support: supports
  summary: Antibody detection and fractionation establish native inner-membrane localization
    in YPH499. The same study distinguishes the proteins purified from individual
    expression plasmids.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-growth-rescue
  kind: primary_source
  reference: PMID:28784321 https://pubmed.ncbi.nlm.nih.gov/28784321/
  locator: NCBI PubMed XML, author abstract, conditional growth on 2% glucose in lysine-prototroph
    YPH499 derivatives.
  snapshot_sha256: 342f24b113739acdb27c3947012a2f799f5dd6124b471734ced56188afcbcddf
  support: supports
  summary: Combined loss of YHM2, ODC1 and ODC2 caused a lysine growth defect, whereas
    the single yhm2 and double odc1 odc2 genotypes retained growth. Lysine rescued
    the triple mutant and 2-aminoadipate was partially effective.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-odc1
  kind: database
  reference: UniProtKB:Q03028
  locator: Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence
    and FUNCTION/SUBCELLULAR LOCATION.
  snapshot_sha256: e892f65eed92d690f0fc62e3fe4f4e14947103297e0fc227df4a55cc3a7e592b
  support: supports
  summary: ODC1 maps to YPL134C and the S288C reference protein is 310 residues.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-odc2
  kind: database
  reference: UniProtKB:Q99297
  locator: Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence
    and FUNCTION/SUBCELLULAR LOCATION.
  snapshot_sha256: 50737edfac5b74ae8016befbf238894434810ac6355220c20e9b24ec0bc275d6
  support: supports
  summary: ODC2 maps to YOR222W and the S288C reference protein is 307 residues.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: transport-process
  kind: database
  reference: GO:1990551 https://www.ebi.ac.uk/QuickGO/term/GO:1990551
  locator: Original QuickGO definition and PMID:11013234 definition xref.
  snapshot_sha256: 86e3b2e97962f332df8968d8857f12e78b62b86f436abf9b727b8e0fe95544d3
  support: supports
  summary: The process term includes movement into or out of a mitochondrion. The
    term alone does not determine net flux.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: transport-function
  kind: database
  reference: GO:0005310 https://www.ebi.ac.uk/QuickGO/term/GO:0005310
  locator: Original QuickGO name, definition and term status.
  snapshot_sha256: 946d81ea4192e8f34aa840cfbb8066d0524582ba2244309ce1dfe8115fcb78cc
  support: supports
  summary: Dicarboxylic acid transmembrane transporter activity specifies movement
    across a membrane. Vesicle measurements identify the particular substrates in
    this record.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: hcs-native-fractions
  kind: primary_source
  reference: PMID:9099739
  locator: Primary publisher PDF, pp. 10840–10845. Figures 1 and 3–8. Nuclear lanes,
    expression clones 9 and 20, DAPI and membrane/nuclear fractions.
  support: supports
  snapshot_sha256: 65be38dbe9d2b8a71579e1183af806c5d9e44d44f3d382767e5167629035e270
  summary: The 47- and 49-kDa bands corresponding to Lys20 and Lys21 were predominantly
    nuclear. Antibodies had differing selectivities, and the high-density membrane
    fraction could contain nuclear fragments.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lys20-targeting-rescue
  kind: primary_source
  reference: PMID:20810648
  locator: Primary publisher PDF, pp. 1907–1908, Figures 4C and 5A/B. Microscopy and
    plasmid methods on pp. 1910–1911.
  support: supports
  snapshot_sha256: 133f349f3d6263951cca048c3fb08b980c53e4eddc0c2bf4a22badbe7d884049
  summary: Cytoplasm-enriched ΔC10 and NES Lys20 constructs supported lysine-independent
    growth, as did wild-type Lys20. The separate R31A and E155A variants and empty-vector
    control did not rescue growth.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lys20-genotypes
  kind: primary_source
  reference: PMID:20810648, Supplemental Table S1
  locator: Publisher Word document. Strain LPY11411, complementing transformants LPY13837,
    LPY15138 and LPY15227, and pRS202 derivative rows.
  support: supports
  snapshot_sha256: a12d9e0a3d5a7ddf745bf175278c632adfa35f6f4e2b5312baf6f53e20d09b18
  summary: The W303 double-deletion strain received distinct plasmids carrying the
    wild-type, ΔC10 or NES Lys20 constructs. The two active-site variants are separately
    cataloged.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: hcs-mito-purification
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Original Table S1, Results - Summary of Study, rows 1082 and 1137, columns
    AT, AV, AW and independent profiling in AO–AR.
  support: supports
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  summary: Mean log2 purified/crude mitochondrial ratios were −1.83045 for Lys21 and
    −1.71312 for Lys20 across four replicates. Both were Class 3, with no high-confidence
    mitochondrial assignment.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: hcs-gfp-conditions
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: LoQAtE laboratory Proteome Summary workbook, Sheet1, rows 240 and 3729,
    including the six localization columns.
  support: supports
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  summary: The Lys20 reporter was nuclear in all six conditions. The Lys21 reporter
    was cytosolic after DTT, peroxide or starvation and below threshold in the other
    three conditions.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lys21-issuer-inference
  kind: database
  reference: UniProtKB:Q12122
  locator: Version 205, SUBCELLULAR LOCATION /comments/5/subcellularLocations/0, and
    GO cross-references for nucleus and mitochondrion.
  support: supports
  snapshot_sha256: 113b7d1a4351ecc8b4e054f4ce99a2a83101fa3088b9f7cca631f4c20e5aae5b
  summary: The reviewed mitochondrial annotation uses curator inference ECO:0000305.
    The GO mitochondrion IEA is derived from UniProtKB-SubCell. The quantitative mitochondrial
    fractionation and nuclear data have separate provenance.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The source model records a cytosolic homocitrate-synthesis assignment.
    The positive yeast graph retains the measured locations of Lys20 and Lys21 and
    the functional rescue by Lys20 targeting variants, while the reaction compartment
    remains unresolved.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - odc-reconstitution
  - odc-compartment
  - yeast-growth-rescue
  - s288c-odc1
  - s288c-odc2
  - transport-process
  - transport-function
  - hcs-native-fractions
  - lys20-targeting-rescue
  - lys20-genotypes
  - hcs-mito-purification
  - hcs-gfp-conditions
  - lys21-issuer-inference
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Independent expression clones connect Lys20 and Lys21 to the 47- and 49-kDa
    nuclear-fraction bands. A separate mitochondrial proteome shows depletion of both
    proteins on purification. The LoQAtE data retain distinct Lys20 and Lys21 reporter
    responses. Double-deletion complementation by two mislocalized Lys20 variants
    supplies a pathway readout, with empty-vector and catalytic-mutant comparisons.
    Chen et al. separate shared antibody reactivity, isoform-specific clone mobilities
    and biochemical fractionation. The proteomics and LoQAtE source workbooks identify
    both systematic loci. The Scott and Pillus strain and plasmid table distinguishes
    the two localization constructs and the two substitutions. Exact provenance and
    preparation scope remain explicit for the earlier Odc studies.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - odc-reconstitution
  - odc-compartment
  - yeast-growth-rescue
  - s288c-odc1
  - s288c-odc2
  - transport-process
  - transport-function
  - hcs-native-fractions
  - lys20-targeting-rescue
  - lys20-genotypes
  - hcs-mito-purification
  - hcs-gfp-conditions
  - lys21-issuer-inference
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The unsupported cytosolic homocitrate-synthesis relation has been removed.
    Native enzyme distributions, lysine rescue and reconstituted Odc1/Odc2 exchange
    retain their distinct evidence. The physiological intermediate transfer question
    remains open.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - odc-reconstitution
  - odc-compartment
  - yeast-growth-rescue
  - s288c-odc1
  - s288c-odc2
  - transport-process
  - transport-function
  - hcs-native-fractions
  - lys20-targeting-rescue
  - lys20-genotypes
  - hcs-mito-purification
  - hcs-gfp-conditions
  - lys21-issuer-inference
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - projection
findings:
- finding_id: compartment-transport-gaps
  issue_key: lysine-yeast-20261213-compartment-transport
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Lys20/Lys21 localization and Odc exchange constrain lysine synthesis, while
    the native intermediate transfers remain open
  description: The nuclear enrichment of untagged Lys20 and Lys21 and the lysine rescue
    by Lys20 targeting variants narrow the homocitrate question. The separate Odc
    experiments establish 2-oxoadipate/2-oxoglutarate exchange in reconstituted vesicles.
    The producing compartment for native homocitrate, its subsequent passage, physiological
    Odc counter-substrates and saccharopine access to Lys1 remain unresolved.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges[id=curated-nuclear-001]
  - mechanistic_edges[id=curated-nuclear-002]
  - mechanistic_edges[id=lys21-stress-cytosol]
  - mechanistic_edges[id=edge-062]
  - references[id=UniProtKB:Q12122]
  - references[id=gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2]
  evidence_ids:
  - native
  - predecessor
  - odc-reconstitution
  - odc-compartment
  - yeast-growth-rescue
  - s288c-odc1
  - s288c-odc2
  - transport-process
  - transport-function
  - hcs-native-fractions
  - lys20-targeting-rescue
  - lys20-genotypes
  - hcs-mito-purification
  - hcs-gfp-conditions
  - lys21-issuer-inference
  normalization_reason: Retain WT reaction location and intermediate transfer as open.
    The imported cytosolic activity claim is tracked in source provenance, while measurements
    remain on their relevant physical protein, functional and transport edges.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T172753Z-lysine-yeast-causal-graph
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-lysine-primary-followup
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-lysine-yeast-odc-counterexchange
    finding_id: compartment-transport-gaps
actions:
- action_id: resolve-compartment-transfers
  description: Retain the measured Lys20/Lys21 distributions and the Odc carrier exchange.
    Seek compartment-resolved wild-type homocitrate synthesis and transfer, physiological
    Odc counter-substrates and saccharopine passage to Lys1. New isoform-specific
    evidence would be needed to assert a native mitochondrial Lys21 pool.
  finding_ids:
  - compartment-transport-gaps
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve tag, promoter, strain, assay direction and inferred annotation scope.
  - Support each new transfer with an inspected primary or traceable structured assertion;
    shared chemical identity alone is insufficient.
  - Save supported changes through native history, run required gates, inspect generated
    projections and persist a successor scientific assessment.
limitations:
- Reconstituted transport measured labeled 2-oxoglutarate with the unlabelled partner
  inside. The data do not quantify individual native oxoadipate export rates.
- The 2017 experiment was inspected as an indexed author abstract. The 2001 study
  used a lys2-801 parent and did not directly test lysine synthesis by that strain.
- The experimentally amplified donor allele sequences were not reported. S288C accessions
  identify the orthologous reference proteins, and the His6 tags are explicit.
- The 49-kDa native band is connected to Lys21 through an expression clone. Shared
  antibody reactivity limits assignment of fluorescence in individual cells. The mitochondrial
  depletion ratio leaves a minor or condition-specific pool possible.
- The GFP rows are reporter measurements under defined conditions. The Lys20 growth
  comparisons establish rescue in a deletion background. Neither experiment places
  native chemical turnover in a specific compartment.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-lysine-yeast-odc-counterexchange
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
