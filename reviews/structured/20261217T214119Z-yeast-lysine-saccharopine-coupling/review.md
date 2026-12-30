# Scientific successor review of L-lysine biosynthesis IV

- Review: 20261217T214119Z-yeast-lysine-saccharopine-coupling
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-17T21:41:13.359433Z
- Finished UTC: 2026-12-17T21:41:19.069950Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast graph now connects saccharopine formation to its conversion into lysine. The upstream aconitase and hydratase steps have separate biochemical and genetic evidence. Growth rescue places a limit on the requirement for peroxisomal Lys1 under the tested conditions.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ec0f8e8d2212581ab2bee74db13f189e53f10fb5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | data/pathways/l-lysine-biosynthesis-iv.yaml | maintained | L-lysine biosynthesis IV |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/lysine-scope-1217/kgx | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | 8422 passed, 3 skipped, 22 warnings in 6238.21s (1:43:58) |
| git diff --check | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The yeast graph now connects saccharopine formation to its conversion into lysine. The upstream aconitase and hydratase steps have separate biochemical and genetic evidence. Growth rescue places a limit on the requirement for peroxisomal Lys1 under the tested conditions.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Aconitase supplies homoaconitate to Lys4, whose product feeds Lys12. The article reports the yeast substitutions in the text. Only the separate mixed-species example is plotted. The growth comparisons support contributions from both yeast aconitases. The yeast enzyme studies distinguish NADPH-dependent saccharopine formation from NAD-dependent lysine production. The contrast between the PTS1 and PTS2 import controls and the result with cytosolic Lys1 separate conditional growth rescue from direct evidence of metabolite transport.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Separate assays and yeast mutant phenotypes establish saccharopine as the intermediate between these activities. The mutant metabolite measurements are whole-cell observations. They cannot show how saccharopine reaches peroxisomal Lys1. Homocitrate production and passage in wild-type cells and the physiological counter-substrates for Odc exchange also remain open.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### compartment-transport-gaps: Yeast enzyme assays establish the saccharopine connection while intracellular transfers remain unresolved

major / open / confirmed; issue key: lysine-yeast-20261213-compartment-transport.

Separate assays and yeast mutant phenotypes establish saccharopine as the intermediate between these activities. The mutant metabolite measurements are whole-cell observations. They cannot show how saccharopine reaches peroxisomal Lys1. Homocitrate production and passage in wild-type cells and the physiological counter-substrates for Odc exchange also remain open.

## Recommended Actions And Acceptance Checks

### resolve-compartment-transfers

Seek compartment-resolved measurements of homocitrate synthesis and passage, native Odc exchange partners and saccharopine entry into peroxisomes in yeast. Preserve the reconstituted reaction results, the whole-cell metabolite ratio and the separate growth controls.

- Preserve tag, promoter, strain, assay direction and inferred annotation scope.
- Support each new transfer with an inspected primary or traceable structured assertion; shared chemical identity alone is insufficient.
- Save supported changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-lysine-biosynthesis-iv.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 110 top-level edges and 44 references. The yeast enzyme assays connect the terminal reactions through saccharopine. The cellular route to peroxisomal Lys1 remains open. |
| predecessor | reviews/structured/20261215T214147Z-yeast-homocitrate-activity-location-scope/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Separate assays and yeast mutant phenotypes establish saccharopine as the intermediate between these activities. The mutant metabolite measurements are whole-cell observations. They cannot show how saccharopine reaches peroxisomal Lys1. Homocitrate production and passage in wild-type cells and the physiological counter-substrates for Odc exchange also remain open. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2; .temp/causal-graphs-2026-12-10/lysine-scope-1217/final-projection-reading.json and .temp/causal-graphs-2026-12-10/lysine-scope-1217/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-lysine-saccharopine-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Aconitase supplies homoaconitate to Lys4, whose product feeds Lys12. The article reports the yeast substitutions in the text. Only the separate mixed-species example is plotted. The growth comparisons support contributions from both yeast aconitases. |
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
| aconitase-substitutions | PMID:23106124; Results, sections 6 and 7 of the publisher XML, Table 1, Figure 3 and the paragraph following the figure. See also Experimental procedures, section 26. | supports | Yeast Lys12 served as the reporter for homoisocitrate. The authors report conversion from homocitrate with yeast aconitases and Lys4. The plotted example uses other upstream proteins. |
| aconitase-deletions | PMID:23106124; Results, section 8 of the publisher XML, Figure 4 and the single and double deletion comparisons. | supports | With glutamate supplied, both single mutants grew more slowly without lysine. The effect was greater for aco2. The double mutant required lysine. |
| lys1-redox | PMID:28928432; Results, Role of peroxisomal redox shuttles in lysine biosynthesis, Figure 4B–F and the amino acid analysis methods. | supports | The double mutant lacking MDH3 and GPD1 had a much higher whole-cell saccharopine-to-lysine ratio than either single mutant or wild type. Blocking PTS1 import or tagging the C terminus of Lys1 restored growth without added lysine. Blocking PTS2 import did not restore growth. |
| saccharopine-ii | PMID:14304864; Jones and Broquist (1965), pp. 2533–2535, Tables III–VII, Figure 2 and reactions a and b. | supports | With labeled aminoadipate, ly-1 gave 98% in saccharopine and 0% in lysine under the authors’ L-isomer assumption. Table IV and its accompanying text differ on the label position. The ly-1 and ly-9X extracts had reciprocal activity losses in reverse-direction assays. In a separate experiment, labeled semialdehyde gave a product matching authentic saccharopine by chromatography, electrophoresis and cocrystallization. |
| saccharopine-iii | PMID:4380448; Jones and Broquist (1966), p. 3430, Summary and equation 1, pp. 3432–3433, Figure 2 and Tables II–III. | supports | The yeast reductase used the semialdehyde and glutamate to form saccharopine. Replacing NADPH with NADH reduced the absorbance change from 0.460 to 0.044 per minute. Glutamate label appeared in saccharopine. The text and the Table III legend differ on the enzyme fraction. The Summary links the two reactions through saccharopine, while the reported reductase assays measure one reaction at a time. |
| saccharopine-iv | PMID:4287986; Saunders and Broquist (1966), pp. 3435–3438, equations 1–2, Figure 2, Tables II and IV, and Coenzyme Specificity. | supports | Figure 2 shows lysine formation from saccharopine and a separate reverse reaction. Table II measures reverse consumption of lysine, 2-oxoglutarate and NADH. In Table IV the relative rates of reduction are 100 for NAD and 5 for NADP, although the text says NADP could not substitute. The results establish a preference and leave the small signal unresolved. |
| saccharopine-xu | PMID:17002315; Xu, West and Cook (2006), indexed abstract, first two sentences and inhibition analysis. | supports | The authors infer that the histidine-tagged yeast dehydrogenase binds NAD before saccharopine in the lysine-forming direction. Their discussion of NADH, lysine and 2-oxoglutarate binding concerns the opposite direction. |
| saccharopine-vashishtha | PMID:18416559; Vashishtha, West and Cook (2008), indexed abstract, opening sentences and product inhibition results. | supports | For the histidine-tagged yeast reductase at pH 7, the authors infer that NADPH binds before aminoadipate semialdehyde and then glutamate. Binding of NADP before saccharopine describes the reverse reaction. |

## Limits And Additional Notes

- Historical yeast preparations and mutant labels cannot be assigned to specific S288C sequences from the experiments alone. The protein identifiers are supported separately by curated yeast records.
- The two tagged-enzyme kinetic studies were assessed through their indexed abstracts. The substrate binding orders are kinetic interpretations.
- The change in the whole-cell saccharopine-to-lysine ratio is compatible with impaired lysine production but does not measure peroxisomal flux or luminal NAD availability.
- Historical yeast preparations and mutants, tagged enzymes and cellular redox phenotypes have separate evidence. Their results do not identify a membrane transporter.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T214119Z-yeast-lysine-saccharopine-coupling
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-lysine biosynthesis IV
started_at: '2026-12-17T21:41:13.359433Z'
finished_at: '2026-12-17T21:41:19.069950Z'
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
summary: The yeast graph now connects saccharopine formation to its conversion into
  lysine. The upstream aconitase and hydratase steps have separate biochemical and
  genetic evidence. Growth rescue places a limit on the requirement for peroxisomal
  Lys1 under the tested conditions.
source:
  git_revision: ec0f8e8d2212581ab2bee74db13f189e53f10fb5
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 3a96651751b5a91e17efdc683c503bc1ad53333cfe2a80316a18f1793b01ce07
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: f0d47ab5ae043f0b73ed3e546ba6254938dd8c01ca84830c44f3dc8eedcd39df
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 15f7e5acedd2276d9fdccdc1b22b0734592c5284570bf02cb79da6fbab0e5306
    role: context
  - path: data/pathways/l-lysine-biosynthesis-iv.yaml
    sha256: 25d74faaf458816b4f7a8b39cee07e885db145f0a0bf1e6bc38c93684f436b6a
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-lysine-saccharopine-application.json
    sha256: 738c20cdf3312d322566f4c1901b2a1a6c661a05549bedd8e096b8c8ae6d5209
    role: context
  - path: reviews/structured/20261215T214147Z-yeast-homocitrate-activity-location-scope/review.yaml
    sha256: d4d944eb649c1d5f1499fdbe5abbfe86352b114f8e7dec9ce3a15cac93cf1865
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
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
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
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/lysine-scope-1217/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/lysine-scope-1217/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8422 passed, 3 skipped, 22 warnings in 6238.21s (1:43:58)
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
  accessed_at: '2026-12-17T21:41:19.069950Z'
  support: supports
  snapshot_sha256: 25d74faaf458816b4f7a8b39cee07e885db145f0a0bf1e6bc38c93684f436b6a
  summary: The record has 110 top-level edges and 44 references. The yeast enzyme
    assays connect the terminal reactions through saccharopine. The cellular route
    to peroxisomal Lys1 remains open.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-yeast-homocitrate-activity-location-scope/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-17T21:41:19.069950Z'
  support: context_only
  snapshot_sha256: d4d944eb649c1d5f1499fdbe5abbfe86352b114f8e7dec9ce3a15cac93cf1865
  summary: Separate assays and yeast mutant phenotypes establish saccharopine as the
    intermediate between these activities. The mutant metabolite measurements are
    whole-cell observations. They cannot show how saccharopine reaches peroxisomal
    Lys1. Homocitrate production and passage in wild-type cells and the physiological
    counter-substrates for Odc exchange also remain open.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  locator: .temp/causal-graphs-2026-12-10/lysine-scope-1217/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/lysine-scope-1217/final-output-checks.json
  accessed_at: '2026-12-17T21:41:19.069950Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-lysine-saccharopine-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-17T21:41:19.069950Z'
  support: supports
  snapshot_sha256: 738c20cdf3312d322566f4c1901b2a1a6c661a05549bedd8e096b8c8ae6d5209
  summary: Aconitase supplies homoaconitate to Lys4, whose product feeds Lys12. The
    article reports the yeast substitutions in the text. Only the separate mixed-species
    example is plotted. The growth comparisons support contributions from both yeast
    aconitases.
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
- evidence_id: aconitase-substitutions
  kind: primary_source
  reference: PMID:23106124
  locator: Results, sections 6 and 7 of the publisher XML, Table 1, Figure 3 and the
    paragraph following the figure. See also Experimental procedures, section 26.
  snapshot_sha256: e94acef71d3565c9573458d08d460e98af470a29bd69e63f57d7a716d0f77649
  support: supports
  summary: Yeast Lys12 served as the reporter for homoisocitrate. The authors report
    conversion from homocitrate with yeast aconitases and Lys4. The plotted example
    uses other upstream proteins.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: aconitase-deletions
  kind: primary_source
  reference: PMID:23106124
  locator: Results, section 8 of the publisher XML, Figure 4 and the single and double
    deletion comparisons.
  snapshot_sha256: e94acef71d3565c9573458d08d460e98af470a29bd69e63f57d7a716d0f77649
  support: supports
  summary: With glutamate supplied, both single mutants grew more slowly without lysine.
    The effect was greater for aco2. The double mutant required lysine.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: lys1-redox
  kind: primary_source
  reference: PMID:28928432
  locator: Results, Role of peroxisomal redox shuttles in lysine biosynthesis, Figure
    4B–F and the amino acid analysis methods.
  snapshot_sha256: e7abf4105cdbb396e1dcc8162ea7b383a4c6f7fbb17b92f89f71fe97fa8ccdbc
  support: supports
  summary: The double mutant lacking MDH3 and GPD1 had a much higher whole-cell saccharopine-to-lysine
    ratio than either single mutant or wild type. Blocking PTS1 import or tagging
    the C terminus of Lys1 restored growth without added lysine. Blocking PTS2 import
    did not restore growth.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: saccharopine-ii
  kind: primary_source
  reference: PMID:14304864
  locator: Jones and Broquist (1965), pp. 2533–2535, Tables III–VII, Figure 2 and
    reactions a and b.
  snapshot_sha256: 26ec81b429fa292ba38c5f6e8ad9464e3313aa62fee69bd54e49a705a2d79759
  support: supports
  summary: With labeled aminoadipate, ly-1 gave 98% in saccharopine and 0% in lysine
    under the authors’ L-isomer assumption. Table IV and its accompanying text differ
    on the label position. The ly-1 and ly-9X extracts had reciprocal activity losses
    in reverse-direction assays. In a separate experiment, labeled semialdehyde gave
    a product matching authentic saccharopine by chromatography, electrophoresis and
    cocrystallization.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: saccharopine-iii
  kind: primary_source
  reference: PMID:4380448
  locator: Jones and Broquist (1966), p. 3430, Summary and equation 1, pp. 3432–3433,
    Figure 2 and Tables II–III.
  snapshot_sha256: f0ddfba55388b4306b972057779c9ae6066844d37ab236b1a4cb50293b354a20
  support: supports
  summary: The yeast reductase used the semialdehyde and glutamate to form saccharopine.
    Replacing NADPH with NADH reduced the absorbance change from 0.460 to 0.044 per
    minute. Glutamate label appeared in saccharopine. The text and the Table III legend
    differ on the enzyme fraction. The Summary links the two reactions through saccharopine,
    while the reported reductase assays measure one reaction at a time.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: saccharopine-iv
  kind: primary_source
  reference: PMID:4287986
  locator: Saunders and Broquist (1966), pp. 3435–3438, equations 1–2, Figure 2, Tables
    II and IV, and Coenzyme Specificity.
  snapshot_sha256: 89546d36bd66ddbf28a7bb9dc89e27965c86f5f176ce8bd56213d68d15df6423
  support: supports
  summary: Figure 2 shows lysine formation from saccharopine and a separate reverse
    reaction. Table II measures reverse consumption of lysine, 2-oxoglutarate and
    NADH. In Table IV the relative rates of reduction are 100 for NAD and 5 for NADP,
    although the text says NADP could not substitute. The results establish a preference
    and leave the small signal unresolved.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: saccharopine-xu
  kind: primary_source
  reference: PMID:17002315
  locator: Xu, West and Cook (2006), indexed abstract, first two sentences and inhibition
    analysis.
  snapshot_sha256: a840b279cd8f13c62151384d0a2c4cca63bf8fa29d044071f1027c8af0877d50
  support: supports
  summary: The authors infer that the histidine-tagged yeast dehydrogenase binds NAD
    before saccharopine in the lysine-forming direction. Their discussion of NADH,
    lysine and 2-oxoglutarate binding concerns the opposite direction.
  accessed_at: '2026-12-17T21:41:19.069950Z'
- evidence_id: saccharopine-vashishtha
  kind: primary_source
  reference: PMID:18416559
  locator: Vashishtha, West and Cook (2008), indexed abstract, opening sentences and
    product inhibition results.
  snapshot_sha256: 5cf8697f60aa9f87bea7ee21502744669fe9c68349f59c67cb0b53b86a1352e5
  support: supports
  summary: For the histidine-tagged yeast reductase at pH 7, the authors infer that
    NADPH binds before aminoadipate semialdehyde and then glutamate. Binding of NADP
    before saccharopine describes the reverse reaction.
  accessed_at: '2026-12-17T21:41:19.069950Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The yeast graph now connects saccharopine formation to its conversion into
    lysine. The upstream aconitase and hydratase steps have separate biochemical and
    genetic evidence. Growth rescue places a limit on the requirement for peroxisomal
    Lys1 under the tested conditions.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - aconitase-substitutions
  - aconitase-deletions
  - lys1-redox
  - saccharopine-ii
  - saccharopine-iii
  - saccharopine-iv
  - saccharopine-xu
  - saccharopine-vashishtha
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Aconitase supplies homoaconitate to Lys4, whose product feeds Lys12. The
    article reports the yeast substitutions in the text. Only the separate mixed-species
    example is plotted. The growth comparisons support contributions from both yeast
    aconitases. The yeast enzyme studies distinguish NADPH-dependent saccharopine
    formation from NAD-dependent lysine production. The contrast between the PTS1
    and PTS2 import controls and the result with cytosolic Lys1 separate conditional
    growth rescue from direct evidence of metabolite transport.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - aconitase-substitutions
  - aconitase-deletions
  - lys1-redox
  - saccharopine-ii
  - saccharopine-iii
  - saccharopine-iv
  - saccharopine-xu
  - saccharopine-vashishtha
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Separate assays and yeast mutant phenotypes establish saccharopine as the
    intermediate between these activities. The mutant metabolite measurements are
    whole-cell observations. They cannot show how saccharopine reaches peroxisomal
    Lys1. Homocitrate production and passage in wild-type cells and the physiological
    counter-substrates for Odc exchange also remain open.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - aconitase-substitutions
  - aconitase-deletions
  - lys1-redox
  - saccharopine-ii
  - saccharopine-iii
  - saccharopine-iv
  - saccharopine-xu
  - saccharopine-vashishtha
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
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
  title: Yeast enzyme assays establish the saccharopine connection while intracellular
    transfers remain unresolved
  description: Separate assays and yeast mutant phenotypes establish saccharopine
    as the intermediate between these activities. The mutant metabolite measurements
    are whole-cell observations. They cannot show how saccharopine reaches peroxisomal
    Lys1. Homocitrate production and passage in wild-type cells and the physiological
    counter-substrates for Odc exchange also remain open.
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
  - mechanistic_edges[id=curated-handoff-001]
  - mechanistic_edges[id=curated-handoff-002]
  - mechanistic_edges[id=lysine-saccharopine-handoff]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-059]
  - mechanistic_edges[id=location-acaa91a5e755]
  - mechanistic_edges[id=lysine-odc-odc1p-exchange]
  - mechanistic_edges[id=lysine-odc-odc2p-exchange]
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
  - aconitase-substitutions
  - aconitase-deletions
  - lys1-redox
  - saccharopine-ii
  - saccharopine-iii
  - saccharopine-iv
  - saccharopine-xu
  - saccharopine-vashishtha
  normalization_reason: The graph records the enzyme-level conversion and the separate
    cellular observations. The open finding concerns native compartment transfers,
    including the supply of saccharopine to peroxisomal Lys1.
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-homocitrate-activity-location-scope
    finding_id: compartment-transport-gaps
actions:
- action_id: resolve-compartment-transfers
  description: Seek compartment-resolved measurements of homocitrate synthesis and
    passage, native Odc exchange partners and saccharopine entry into peroxisomes
    in yeast. Preserve the reconstituted reaction results, the whole-cell metabolite
    ratio and the separate growth controls.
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
- Historical yeast preparations and mutant labels cannot be assigned to specific S288C
  sequences from the experiments alone. The protein identifiers are supported separately
  by curated yeast records.
- The two tagged-enzyme kinetic studies were assessed through their indexed abstracts.
  The substrate binding orders are kinetic interpretations.
- The change in the whole-cell saccharopine-to-lysine ratio is compatible with impaired
  lysine production but does not measure peroxisomal flux or luminal NAD availability.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-yeast-homocitrate-activity-location-scope
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- Historical yeast preparations and mutants, tagged enzymes and cellular redox phenotypes
  have separate evidence. Their results do not identify a membrane transporter.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
