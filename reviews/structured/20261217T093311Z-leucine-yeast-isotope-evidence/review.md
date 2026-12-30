# Scientific successor review of leucine degradation

- Review: 20261217T093311Z-leucine-yeast-isotope-evidence
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-17T09:33:09.169661Z
- Finished UTC: 2026-12-17T09:33:11.251621Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Carbon tracing and net conversion in yeast extracts link leucine, α-ketoisocaproate and isoamyl alcohol. Separate extract assays show 3-methylbutanal-dependent consumption of NADH and NADPH. The data leave the individual NADH reductases unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 280896bd70b30554e4e3a18031a8beb1afbfbb91.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4112 | data/pathways/leucine-degradation.yaml | maintained | leucine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/kgx | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4112 | 8422 passed, 3 skipped, 22 warnings in 7120.08s (1:58:40) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4112 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

Carbon tracing and net conversion in yeast extracts link leucine, α-ketoisocaproate and isoamyl alcohol. Separate extract assays show 3-methylbutanal-dependent consumption of NADH and NADPH. The data leave the individual NADH reductases unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

The revised evidence distinguishes the C2-to-C1 carbon trace, the net conversion in extracts and genetic observations on YDR380w. The C1 alcohol signal establishes the terminal product shared by the modeled reactions. It cannot select the cofactor. The two five-gene backgrounds each retain one enzyme within the historical six-gene panel. The study did not exclude all other reductases. Enzyme-specific support for NADPH-dependent reduction therefore remains separate from the NADH assignments. The 1999 comparison measured both donors separately in mixed extracts.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-4112.

The six NADH assignments still lack resolved forward activity and compartmental flux. Alcohol yields in the deletion backgrounds cannot supply those measurements.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### isozyme-aldehyde-reduction: Forward NADH turnover and compartmental flux remain unresolved for the six assigned isozymes

major / open / confirmed; issue key: leucine-20261212-isozyme-aldehyde-reduction.

The six NADH assignments still lack resolved forward activity and compartmental flux. Alcohol yields in the deletion backgrounds cannot supply those measurements. The two five-gene backgrounds each retain one enzyme within the historical six-gene panel. The study did not exclude all other reductases. Enzyme-specific support for NADPH-dependent reduction therefore remains separate from the NADH assignments. The 1999 comparison measured both donors separately in mixed extracts.

Disposition: The biochemical substrate is shared, but the direct Gre2 assay and extract data use a different reducing cofactor. The results leave the predecessor’s question about six distinct NADH-associated isozymes open.

## Recommended Actions And Acceptance Checks

### resolve-aldehyde-reduction

Retain the source-specific Gre2, Adh6 and Adh7 NADPH observations. Continue seeking direct forward 3-methylbutanal/NADH measurements on each unresolved yeast isozyme and independent physiological or compartment-specific flux evidence.

- Distinguish whole-cell genetic support from direct enzyme assays.
- Verify each assigned substrate, cofactor, construct and compartment.
- Do not infer mitochondrial transport from chemical matching.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/leucine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 117 top-level edges and 35 references. The reaction directions, endpoint identities and prediction labels retain their prior scope. The revised evidence distinguishes substrate tracing, product identity and strain-level observations. |
| predecessor | reviews/structured/20261215T214147Z-leucine-degradation-evidence-levels/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The six NADH assignments still lack resolved forward activity and compartmental flux. Alcohol yields in the deletion backgrounds cannot supply those measurements. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4112; .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-ehrlich-isotopes-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The revised evidence distinguishes the C2-to-C1 carbon trace, the net conversion in extracts and genetic observations on YDR380w. The C1 alcohol signal establishes the terminal product shared by the modeled reactions. It cannot select the cofactor. |
| leucine-label | PMID:9341119; Dickinson et al. (1997), Figs. 1–3 and Results, pp. 26872–26875. Table IV on p. 26875. | supports | IWD72 transferred the label from leucine C2 to ketoisocaproate C2 and isoamyl alcohol C1. The lpd1 strain retained the alcohol signal without an isovalerate signal. IWD72 homogenates converted the keto acid to alcohol. The extract experiment did not assign a specific reductase. |
| residual-alcohol | PMID:9341119; Tables I and II, pp. 26872 and 26874. Compare the YSH5.127.-17C, JRD815–1.2 and JRD815–6.1 rows and the carbon-source footnote. | supports | The pdc triple mutant and both quadruple mutants also lacking YDL080c produced isoamyl alcohol. All three used ethanol. The assignment of the major catalytic role to YDL080c in the paper rested on mutant phenotypes. |
| ydr-comparison | PMID:12499363; Dickinson et al. (2003), Table I and first Results subsection, p. 8029. | supports | The additional loss of YDR380w in the quintuple mutant coincided with an undetectable alcohol result. The earlier JRD815–1.2 observation is a comparison with residual alcohol in another strain. Those endpoints cannot partition the flux of a wild-type culture. |
| leucine-panel | PMID:12499363; Table I on p. 8029, Table IV on p. 8033, rows for the six single disruptions, 62.3.17, 66.1.3 and IWD72, and first paragraph on p. 8034. | supports | Each single disruption retained isoamyl alcohol production. With five of the six panel genes disabled, 62.3.17 and 66.1.3 yielded 9.0 and 7.0 µg per million cells. The IWD72 value was 5.4. The mutants retain other possible reductases. The study reports no strain with all six genes disrupted. |
| extract-cofactors | DOI:10.1094/ASBCJ-57-0109; Evellin, Perpète and Collin (1999), pp. 109–112, strain descriptions, Figs. 2–3, Aldehyde Reductase Assay and the four comparison factors below Fig. 7. | supports | The 3-methylbutanal comparisons gave factors of 13.61 with NADPH and 2.04 with NADH across ADH1 backgrounds. The high MC76-T10 NADH bar is the hexanal measurement. Neither donor-specific signal identifies a purified protein. |
| primary | PMID:11742541; PMID:12423374; hdl:10803/3550; Larroy2006 original institutional PDF: complete article reprints PDF49-58 and75-82; Table2/3 pixels on54,80,81; Methods50-51 and76. | supports | Separate purified Adh6 and Adh7 preparations directly support NADPH-dependent 3-methylbutanal reduction with precise donor/expression-host and cofactor conditions. Physiological assignments remain bounded. |
| physiological-comparison | hdl:10803/3550; Original thesis chapterIV PDF103-110 and117-129; Figure9 PDF121 visually inspected; nonquantitative GC-MS method PDF109 and discussion PDF129. | supports | The WT/adh6-deletion volatile comparison under glucose/leucine growth found no detectable difference. Extract activity and purified catalytic capability are not equated with an essential cellular route. |
| source-definition | GO:0052675; RHEA:18525; RHEA:18527; Pinned GO2026-07-26 exact term/definition/xref; original Rhea142 family18525, side/participant/compound nodes; independently checked ChEBI formulas and charges in chemistry.json. | supports | The five exact material terms balance in the NADPH reduction orientation. Chemical identity and balance remain distinct from enzyme attribution and native physiological flux. |
| protein-authorities | UniProtKB:Q04894; UniProtKB:P25377; Paired original authority JSON objects under /Q04894 and /P25377. Original JSON entry versions196/187; identity, genes, sequence, all comments, GO/SGD cross-references and selected exact citation identities. | supports | Reviewed authority identities connect ADH6/ADH7 to the original papers and exact NADPH activity. Adh6 zinc evidence is experimentally attributed; Adh7 is explicitly similarity-based. |
| nadh-figures | PMID:13856344; Printed pp. 568–569 (strain 5 and supplier), 572 (Figs. 2–3, filled circles) and 575 (discussion). Internet Archive microfilm, volume 74, issue 3, leaves 155–163. | supports | At pH 8.8, 3-methylbutanal addition lowered the NADH absorbance signal in two independently specified yeast preparations. The plots measure NADH oxidation. They do not identify an isozyme or directly quantify alcohol product. |
| adh1-oxidation | PMID:8463307; Archived publisher PDF, pp. 7793, 7795–7796. Table V fixes NAD+ and distinguishes wild type from the variants. Table II lists the aldehydes and identifies the provenance of its wild-type column. | supports | Wild-type Adh1 had no measurable oxidation of 3-methyl-1-butanol in the tested concentration range up to 100 mM. The W93A variant oxidized this alcohol. The aldehyde comparison did not supply a wild-type measurement with the branched aldehyde in this record. |
| gre2-reference-protein | UniProtKB:Q12068; Reviewed entry 178, sequence 1, organism 559292, YOL151W, SGD:S000005511, catalytic and physiological Rhea annotations and evidence links. | supports | The 342-residue S288C gene product is assigned 3-methylbutanal/NADPH reduction in direction RHEA:18527. UniProt cites the original yeast extract paper for this activity. |
| gre2-extract-comparison | PMID:16999827; Original Wiley PDF, Table 1 p. 85, enzyme assays p. 86, Results p. 88 and Table 4 p. 89, rightmost column with footnote. | supports | Induced IWD72 extracts gave 11.79 ± 0.1 and 71.1.2 gre2::KANMX4, leu2Δ0 extracts gave 5.19 ± 0.3 mOD/min/mg with isovaleraldehyde and NADPH. This was the mean ± SE of two cultures with duplicate determinations. Substrate-free buffer was used as the spectrophotometric blank. |
| gre2-purified-wt | PMID:34324879; Original Figure 6B reaction schematic and green WT absorption curves in 6C and 6D. Key resources, plasmid construction, protein purification and Gre2p activity assay in the corresponding published paper. | supports | A synthetic S. cerevisiae Gre2 comparator expressed in E. coli BL21 DE3 RIPL showed an A340 decrease with 1.5 mM isovaleraldehyde and 0.25 mM NADPH. The assigned alcohol was shown in the schematic. No product-specific assay was reported for these traces. |
| gre2-wt-specific-activity | PMID:34324879, original Document S1; Supplement PDF p. 8, Table S1 WT row, specific activity column and caption. The original deposited supplement and the selected page are identified by SHA-256. | supports | The WT comparator gave 1,892 ± 294 µmol NADPH min⁻¹ per µmol protein, mean ± SD of three biological replicates. The table heading transposes the letters of NADPH. The caption and the published assay specify the cofactor identity. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |

## Limits And Additional Notes

- Hauser compared extracts of prototrophic IWD72 with the cross-derived gre2::KANMX4, leu2Δ0 segregant 71.1.2 after 5.5 h of isoamyl-alcohol exposure. The 44% residual is the measured total extract activity under that condition. Its enzymatic source was not identified.
- The purified WT comparator expresses a synthetic yeast gene in a bacterial host. The paper identifies the yeast species and does not give a particular yeast donor strain. The reviewed S288C accession identifies the reference protein separately.
- The purified assay follows NADPH depletion at 340 nm. Isoamyl alcohol is the product assigned by the reaction schematic and Rhea equation. The reported optical assay did not directly quantify intracellular or released alcohol.
- The older NADH traces have unresolved isozyme composition. The Adh1 oxidation experiment measured the opposite direction. The respective physiological and compartment-specific contributions of the six separate NADH assignments remain unresolved.
- The extract comparison measures cofactor consumption. The reported factors compare segregant groups for one donor each. They are neither a ratio of intrinsic cofactor preferences nor a protein-specific flux estimate. The authors present their redox interpretation as a model.
- The 1997 keto acid conversion assay measured an overall extract reaction. The authors did not isolate an aldehyde intermediate or identify an enzyme pair in that experiment.
- The leucine comparison on p. 8029 cites an earlier volumetric result. Its approximate percentage differs from the ratio of the cell-normalized values in the original Table II. The two measures are kept separate.
- Whole-cell observations retain their strain backgrounds. Chemical tracing does not assign the individual catalysts or establish transport between compartments.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T093311Z-leucine-yeast-isotope-evidence
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of leucine degradation
started_at: '2026-12-17T09:33:09.169661Z'
finished_at: '2026-12-17T09:33:11.251621Z'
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
summary: Carbon tracing and net conversion in yeast extracts link leucine, α-ketoisocaproate
  and isoamyl alcohol. Separate extract assays show 3-methylbutanal-dependent consumption
  of NADH and NADPH. The data leave the individual NADH reductases unresolved.
source:
  git_revision: 280896bd70b30554e4e3a18031a8beb1afbfbb91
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
  - path: data/pathways/leucine-degradation.yaml
    sha256: fae955bdd56c66e5d29fff3a47b14ce54eee55e64349a3321772e6cc3e2ce489
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-ehrlich-isotopes-application.json
    sha256: 5eb94326f33976c3cdc1bdf34cd02bde29f689c5a95bbf2d60eff9f88f9e4374
    role: context
  - path: reviews/structured/20261215T214147Z-leucine-degradation-evidence-levels/review.yaml
    sha256: c00440080035dce2a3a9f2567ccc7bde0aec41c567eb7d3cbeb1abdf2a3eeb0e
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
- target_id: gomodel:YeastPathways_PWY3O-4112
  path: data/pathways/leucine-degradation.yaml
  label: leucine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4112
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
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8422 passed, 3 skipped, 22 warnings in 7120.08s (1:58:40)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/leucine-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
  snapshot_sha256: fae955bdd56c66e5d29fff3a47b14ce54eee55e64349a3321772e6cc3e2ce489
  summary: The record has 117 top-level edges and 35 references. The reaction directions,
    endpoint identities and prediction labels retain their prior scope. The revised
    evidence distinguishes substrate tracing, product identity and strain-level observations.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-leucine-degradation-evidence-levels/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: context_only
  snapshot_sha256: c00440080035dce2a3a9f2567ccc7bde0aec41c567eb7d3cbeb1abdf2a3eeb0e
  summary: The six NADH assignments still lack resolved forward activity and compartmental
    flux. Alcohol yields in the deletion backgrounds cannot supply those measurements.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4112
  locator: .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-ehrlich-archive-1216/final-output-checks.json
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-ehrlich-isotopes-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
  snapshot_sha256: 5eb94326f33976c3cdc1bdf34cd02bde29f689c5a95bbf2d60eff9f88f9e4374
  summary: The revised evidence distinguishes the C2-to-C1 carbon trace, the net conversion
    in extracts and genetic observations on YDR380w. The C1 alcohol signal establishes
    the terminal product shared by the modeled reactions. It cannot select the cofactor.
- evidence_id: leucine-label
  kind: primary_source
  reference: PMID:9341119
  locator: Dickinson et al. (1997), Figs. 1–3 and Results, pp. 26872–26875. Table
    IV on p. 26875.
  snapshot_sha256: fdd709dd2e7b156c8ff49605f7716e41811f5aaf758e5cf91dff21e554424c2c
  summary: IWD72 transferred the label from leucine C2 to ketoisocaproate C2 and isoamyl
    alcohol C1. The lpd1 strain retained the alcohol signal without an isovalerate
    signal. IWD72 homogenates converted the keto acid to alcohol. The extract experiment
    did not assign a specific reductase.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: residual-alcohol
  kind: primary_source
  reference: PMID:9341119
  locator: Tables I and II, pp. 26872 and 26874. Compare the YSH5.127.-17C, JRD815–1.2
    and JRD815–6.1 rows and the carbon-source footnote.
  snapshot_sha256: fdd709dd2e7b156c8ff49605f7716e41811f5aaf758e5cf91dff21e554424c2c
  summary: The pdc triple mutant and both quadruple mutants also lacking YDL080c produced
    isoamyl alcohol. All three used ethanol. The assignment of the major catalytic
    role to YDL080c in the paper rested on mutant phenotypes.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: ydr-comparison
  kind: primary_source
  reference: PMID:12499363
  locator: Dickinson et al. (2003), Table I and first Results subsection, p. 8029.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: The additional loss of YDR380w in the quintuple mutant coincided with an
    undetectable alcohol result. The earlier JRD815–1.2 observation is a comparison
    with residual alcohol in another strain. Those endpoints cannot partition the
    flux of a wild-type culture.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: leucine-panel
  kind: primary_source
  reference: PMID:12499363
  locator: Table I on p. 8029, Table IV on p. 8033, rows for the six single disruptions,
    62.3.17, 66.1.3 and IWD72, and first paragraph on p. 8034.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: Each single disruption retained isoamyl alcohol production. With five of
    the six panel genes disabled, 62.3.17 and 66.1.3 yielded 9.0 and 7.0 µg per million
    cells. The IWD72 value was 5.4. The mutants retain other possible reductases.
    The study reports no strain with all six genes disrupted.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: extract-cofactors
  kind: primary_source
  reference: DOI:10.1094/ASBCJ-57-0109
  locator: Evellin, Perpète and Collin (1999), pp. 109–112, strain descriptions, Figs.
    2–3, Aldehyde Reductase Assay and the four comparison factors below Fig. 7.
  snapshot_sha256: 0a1cc1cbf91ad2003953ce41ae1fd1b2dbb8c2def57f4c3be12f801f1dd56505
  summary: The 3-methylbutanal comparisons gave factors of 13.61 with NADPH and 2.04
    with NADH across ADH1 backgrounds. The high MC76-T10 NADH bar is the hexanal measurement.
    Neither donor-specific signal identifies a purified protein.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:11742541; PMID:12423374; hdl:10803/3550
  locator: 'Larroy2006 original institutional PDF: complete article reprints PDF49-58
    and75-82; Table2/3 pixels on54,80,81; Methods50-51 and76.'
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: Separate purified Adh6 and Adh7 preparations directly support NADPH-dependent
    3-methylbutanal reduction with precise donor/expression-host and cofactor conditions.
    Physiological assignments remain bounded.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: physiological-comparison
  kind: primary_source
  reference: hdl:10803/3550
  locator: Original thesis chapterIV PDF103-110 and117-129; Figure9 PDF121 visually
    inspected; nonquantitative GC-MS method PDF109 and discussion PDF129.
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: The WT/adh6-deletion volatile comparison under glucose/leucine growth found
    no detectable difference. Extract activity and purified catalytic capability are
    not equated with an essential cellular route.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: source-definition
  kind: database
  reference: GO:0052675; RHEA:18525; RHEA:18527
  locator: Pinned GO2026-07-26 exact term/definition/xref; original Rhea142 family18525,
    side/participant/compound nodes; independently checked ChEBI formulas and charges
    in chemistry.json.
  support: supports
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  summary: The five exact material terms balance in the NADPH reduction orientation.
    Chemical identity and balance remain distinct from enzyme attribution and native
    physiological flux.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: protein-authorities
  kind: database
  reference: UniProtKB:Q04894; UniProtKB:P25377
  locator: Paired original authority JSON objects under /Q04894 and /P25377. Original
    JSON entry versions196/187; identity, genes, sequence, all comments, GO/SGD cross-references
    and selected exact citation identities.
  support: supports
  summary: Reviewed authority identities connect ADH6/ADH7 to the original papers
    and exact NADPH activity. Adh6 zinc evidence is experimentally attributed; Adh7
    is explicitly similarity-based.
  snapshot_sha256: c71a188db6f33495c8347781aba7fb67b7fbd03ead27efbb5c963d00c585dd96
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: nadh-figures
  kind: primary_source
  reference: PMID:13856344
  locator: Printed pp. 568–569 (strain 5 and supplier), 572 (Figs. 2–3, filled circles)
    and 575 (discussion). Internet Archive microfilm, volume 74, issue 3, leaves 155–163.
  support: supports
  snapshot_sha256: 6b30151a540c5ef5a677125d45cf7764559bbc3877b2561bff79540df34c77c7
  summary: At pH 8.8, 3-methylbutanal addition lowered the NADH absorbance signal
    in two independently specified yeast preparations. The plots measure NADH oxidation.
    They do not identify an isozyme or directly quantify alcohol product.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adh1-oxidation
  kind: primary_source
  reference: PMID:8463307
  locator: Archived publisher PDF, pp. 7793, 7795–7796. Table V fixes NAD+ and distinguishes
    wild type from the variants. Table II lists the aldehydes and identifies the provenance
    of its wild-type column.
  support: supports
  snapshot_sha256: ccd1e391c8accaf925680a14b3d872b3b3487ce0c6e0f1abec66221e19bf27a2
  summary: Wild-type Adh1 had no measurable oxidation of 3-methyl-1-butanol in the
    tested concentration range up to 100 mM. The W93A variant oxidized this alcohol.
    The aldehyde comparison did not supply a wild-type measurement with the branched
    aldehyde in this record.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-reference-protein
  kind: database
  reference: UniProtKB:Q12068
  locator: Reviewed entry 178, sequence 1, organism 559292, YOL151W, SGD:S000005511,
    catalytic and physiological Rhea annotations and evidence links.
  support: supports
  snapshot_sha256: 6fd4b20e980363ab0645ff8d83a9fa9d5c529312ffc0dd3e666c17c504f57d88
  summary: The 342-residue S288C gene product is assigned 3-methylbutanal/NADPH reduction
    in direction RHEA:18527. UniProt cites the original yeast extract paper for this
    activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-extract-comparison
  kind: primary_source
  reference: PMID:16999827
  locator: Original Wiley PDF, Table 1 p. 85, enzyme assays p. 86, Results p. 88 and
    Table 4 p. 89, rightmost column with footnote.
  support: supports
  snapshot_sha256: cfafb4b428110ebd2cd3ff4169c581858a14322f5acd5c906e634a9b81be69d8
  summary: Induced IWD72 extracts gave 11.79 ± 0.1 and 71.1.2 gre2::KANMX4, leu2Δ0
    extracts gave 5.19 ± 0.3 mOD/min/mg with isovaleraldehyde and NADPH. This was
    the mean ± SE of two cultures with duplicate determinations. Substrate-free buffer
    was used as the spectrophotometric blank.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-purified-wt
  kind: primary_source
  reference: PMID:34324879
  locator: Original Figure 6B reaction schematic and green WT absorption curves in
    6C and 6D. Key resources, plasmid construction, protein purification and Gre2p
    activity assay in the corresponding published paper.
  support: supports
  snapshot_sha256: 092eb01f1b52b5e5cfe348afbf661e2b8bd5789910288cea2afe1a580ef468d7
  summary: A synthetic S. cerevisiae Gre2 comparator expressed in E. coli BL21 DE3
    RIPL showed an A340 decrease with 1.5 mM isovaleraldehyde and 0.25 mM NADPH. The
    assigned alcohol was shown in the schematic. No product-specific assay was reported
    for these traces.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-wt-specific-activity
  kind: primary_source
  reference: PMID:34324879, original Document S1
  locator: Supplement PDF p. 8, Table S1 WT row, specific activity column and caption.
    The original deposited supplement and the selected page are identified by SHA-256.
  support: supports
  snapshot_sha256: 2f5b1e2c28ebd678453fac59171ec50569da700d11509ae116f114debf83830f
  summary: The WT comparator gave 1,892 ± 294 µmol NADPH min⁻¹ per µmol protein, mean
    ± SD of three biological replicates. The table heading transposes the letters
    of NADPH. The caption and the published assay specify the cofactor identity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pdc5-thdp-extracts
  kind: primary_source
  reference: PMID:2185016
  locator: Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate
    decarboxylase structure”. The discussion reports the ThDP comparison as data not
    shown.
  snapshot_sha256: e437935c3360bcad4aa7dd012d4726fcfce3c61dc43f0c60e17531d966345428
  support: supports
  summary: The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion
    yeast extracts and reported no detectable difference in apparent affinity for
    thiamin diphosphate. They did not give numerical ThDP values or determine bound
    cofactor stoichiometry.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Carbon tracing and net conversion in yeast extracts link leucine, α-ketoisocaproate
    and isoamyl alcohol. Separate extract assays show 3-methylbutanal-dependent consumption
    of NADH and NADPH. The data leave the individual NADH reductases unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - native
  - leucine-label
  - residual-alcohol
  - ydr-comparison
  - leucine-panel
  - extract-cofactors
  - primary
  - physiological-comparison
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - gre2-reference-protein
  - gre2-extract-comparison
  - gre2-purified-wt
  - gre2-wt-specific-activity
  - pdc5-thdp-extracts
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The revised evidence distinguishes the C2-to-C1 carbon trace, the net conversion
    in extracts and genetic observations on YDR380w. The C1 alcohol signal establishes
    the terminal product shared by the modeled reactions. It cannot select the cofactor.
    The two five-gene backgrounds each retain one enzyme within the historical six-gene
    panel. The study did not exclude all other reductases. Enzyme-specific support
    for NADPH-dependent reduction therefore remains separate from the NADH assignments.
    The 1999 comparison measured both donors separately in mixed extracts.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - native
  - leucine-label
  - residual-alcohol
  - ydr-comparison
  - leucine-panel
  - extract-cofactors
  - primary
  - physiological-comparison
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - gre2-reference-protein
  - gre2-extract-comparison
  - gre2-purified-wt
  - gre2-wt-specific-activity
  - pdc5-thdp-extracts
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The six NADH assignments still lack resolved forward activity and compartmental
    flux. Alcohol yields in the deletion backgrounds cannot supply those measurements.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - native
  - leucine-label
  - residual-alcohol
  - ydr-comparison
  - leucine-panel
  - extract-cofactors
  - primary
  - physiological-comparison
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - gre2-reference-protein
  - gre2-extract-comparison
  - gre2-purified-wt
  - gre2-wt-specific-activity
  - pdc5-thdp-extracts
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - projection
findings:
- finding_id: isozyme-aldehyde-reduction
  issue_key: leucine-20261212-isozyme-aldehyde-reduction
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Forward NADH turnover and compartmental flux remain unresolved for the six
    assigned isozymes
  description: The six NADH assignments still lack resolved forward activity and compartmental
    flux. Alcohol yields in the deletion backgrounds cannot supply those measurements.
    The two five-gene backgrounds each retain one enzyme within the historical six-gene
    panel. The study did not exclude all other reductases. Enzyme-specific support
    for NADPH-dependent reduction therefore remains separate from the NADH assignments.
    The 1999 comparison measured both donors separately in mixed extracts.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  field_paths:
  - mechanistic_edges[id=edge-005]
  - mechanistic_edges[id=edge-036]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-054]
  - mechanistic_edges[id=edge-056]
  - mechanistic_edges[id=edge-061]
  - mechanistic_edges[id=edge-046]
  - mechanistic_edges[id=edge-049]
  - mechanistic_edges[id=edge-042]
  - mechanistic_edges[id=adh67-nadph-material-4]
  evidence_ids:
  - native
  - leucine-label
  - leucine-panel
  - extract-cofactors
  - predecessor
  - primary
  - nadh-figures
  - adh1-oxidation
  - gre2-extract-comparison
  - gre2-purified-wt
  - gre2-wt-specific-activity
  normalization_reason: The alcohol persists in cells with one remaining member of
    the six-gene panel. The other possible reductases and mixed genotypes prevent
    attribution to the remaining panel member. The independent Gre2, Adh6 and Adh7
    results concern NADPH.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001018Z-leucine-degradation-yeast-causal-graph
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-leucine-adh67-nadph-followup
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-leucine-degradation-evidence-levels
    finding_id: isozyme-aldehyde-reduction
  disposition_reason: The biochemical substrate is shared, but the direct Gre2 assay
    and extract data use a different reducing cofactor. The results leave the predecessor’s
    question about six distinct NADH-associated isozymes open.
actions:
- action_id: resolve-aldehyde-reduction
  description: Retain the source-specific Gre2, Adh6 and Adh7 NADPH observations.
    Continue seeking direct forward 3-methylbutanal/NADH measurements on each unresolved
    yeast isozyme and independent physiological or compartment-specific flux evidence.
  finding_ids:
  - isozyme-aldehyde-reduction
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish whole-cell genetic support from direct enzyme assays.
  - Verify each assigned substrate, cofactor, construct and compartment.
  - Do not infer mitochondrial transport from chemical matching.
limitations:
- Hauser compared extracts of prototrophic IWD72 with the cross-derived gre2::KANMX4,
  leu2Δ0 segregant 71.1.2 after 5.5 h of isoamyl-alcohol exposure. The 44% residual
  is the measured total extract activity under that condition. Its enzymatic source
  was not identified.
- The purified WT comparator expresses a synthetic yeast gene in a bacterial host.
  The paper identifies the yeast species and does not give a particular yeast donor
  strain. The reviewed S288C accession identifies the reference protein separately.
- The purified assay follows NADPH depletion at 340 nm. Isoamyl alcohol is the product
  assigned by the reaction schematic and Rhea equation. The reported optical assay
  did not directly quantify intracellular or released alcohol.
- The older NADH traces have unresolved isozyme composition. The Adh1 oxidation experiment
  measured the opposite direction. The respective physiological and compartment-specific
  contributions of the six separate NADH assignments remain unresolved.
- The extract comparison measures cofactor consumption. The reported factors compare
  segregant groups for one donor each. They are neither a ratio of intrinsic cofactor
  preferences nor a protein-specific flux estimate. The authors present their redox
  interpretation as a model.
- The 1997 keto acid conversion assay measured an overall extract reaction. The authors
  did not isolate an aldehyde intermediate or identify an enzyme pair in that experiment.
- The leucine comparison on p. 8029 cites an earlier volumetric result. Its approximate
  percentage differs from the ratio of the cell-normalized values in the original
  Table II. The two measures are kept separate.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-leucine-degradation-evidence-levels
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- Whole-cell observations retain their strain backgrounds. Chemical tracing does not
  assign the individual catalysts or establish transport between compartments.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
