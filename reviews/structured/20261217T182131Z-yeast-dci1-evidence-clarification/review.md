# Yeast fatty acid oxidation and Dci1 evidence

- Review: 20261217T182131Z-yeast-dci1-evidence-clarification
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-17T18:21:15.244652Z
- Finished UTC: 2026-12-17T18:21:31.560980Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast fatty acid oxidation graph separates Pox1 and Eci1 pathway participation from their enzyme assignments. Dci1 localization now has direct experimental support. The native catalyst for the 3,5-diene reaction remains unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One yeast fatty acid oxidation record. The review checks the attribution of evidence for both findings after the Pox1, Eci1 and Dci1 update.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 365181f3a91aef54ffc5a4a05e6f85bd229f2757.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-FAO-PWY | data/pathways/fatty-acid-oxidation-pathway.yaml | maintained | fatty acid oxidation pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-dci1-primary-1217/kgx | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | 8422 passed, 3 skipped, 22 warnings in 7297.62s (2:01:37) |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-FAO-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The yeast fatty acid oxidation graph separates Pox1 and Eci1 pathway participation from their enzyme assignments. Dci1 localization now has direct experimental support. The native catalyst for the 3,5-diene reaction remains unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The Pox1 and Eci1 phenotypes place their activities in fatty acid use. The cis-C8 conversion provides substrate-specific evidence for Eci1. The oxidase assignment combines gene identity and the upstream step in a coupled lysate assay. The Dci1 fluorescent fusion and matrix protein identification support peroxisomal location. The separate Eci1 import studies support the compartment while leaving reporter and receptor dependence conditional.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The earlier upstream C20 finding stays resolved. The targeted observations identify the location of Dci1 and its conditional effects on oleate use. The positive C20 extract assay and the negative C8 fusion assay still lack a matched native protein and substrate comparison.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-FAO-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### dci1-branch-continuity: The C20 assay establishes an upstream route to the diene substrate

major / resolved / confirmed; issue key: fao-yeast-20261213-dci1-branch-continuity.

Endogenous oxidase activity in yeast lysate and a Δ2-to-Δ3 isomerization generate a C20 3,5-diene for the added reporter. The graph now connects the upstream steps to the chemically defined C20 and class-level substrates. The two downstream alternatives retain their existing construct and geometry limits.

Disposition: The coupled assay connects endogenous oxidation to the C20 diene substrate, with a rat reporter downstream. The Pox1 and Eci1 colony counts add physiological context. They do not alter the supported upstream sequence or establish direct transfer in vivo.

### dci1-catalyst-assignment: The native catalyst for the yeast diene isomerization remains unresolved

major / open / confirmed; issue key: fao-yeast-20261214-dci1-catalyst-assignment.

The purified C8 negative result and the positive C20 enriched-extract result concern distinct substrates and preparations. The 2005 PHA reporter retained substantial signal after DCI1 deletion with rumenic acid. Its C12 intermediate has different geometry and the reporter does not isolate a catalyst. The matrix identification, GFP signal and BJ1991 colony counts do not isolate this catalytic activity.

Disposition: Microscopy and matrix protein identification locate Dci1 in peroxisomes. The BJ1991 colony counts do not identify an enzyme for the diene reaction. The C20 extract and C8 fusion experiments still differ in substrate and preparation, so the native catalyst remains unassigned.

## Recommended Actions And Acceptance Checks

### resolve-dci1-branch-continuity

The C20 upstream sequence, material coefficients and connection to the formal diene-substrate class are now explicit. Retain the mixed preparation, reporter enzyme and lack of measured native flux.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

### resolve-dci1-catalyst-assignment

Seek a matched native or purified yeast preparation with controlled C20 and C8 substrates and structural product identification to resolve the enzyme assignment. Keep the independent PHA, growth and coupled-assay readouts distinct.

- Inspect primary evidence that directly establishes the protein responsible for the declared dienoyl-isomerization reaction, with exact construct and substrate scope.
- Do not transfer heterologous complementation, crude-lysate activity or a negative tagged-protein assay to an unqualified native-protein claim.
- Apply supported corrections through managed history and save a linked scientific successor.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/fatty-acid-oxidation-pathway.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 128 top-level edges and 50 references. The fifteen reactions and two predicted transfers retain their scope. Protein location and oleate phenotypes are recorded separately from substrate-specific catalytic observations. |
| predecessor | reviews/structured/20261217T173303Z-yeast-fatty-acid-oxidation-and-targeting/review.yaml; Both findings and their disposition reasons in the first assessment of this curation revision. | context_only | The predecessor correctly separates peroxisomal localization from catalytic activity. Its disposition reasons describe earlier Faa2 work as current. The Pox1, Eci1 and Dci1 observations are the evidence added in this revision. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_YEAST-FAO-PWY; .temp/causal-graphs-2026-12-10/yeast-dci1-primary-1217/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-dci1-primary-1217/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-dci1-import-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The Pox1 and Eci1 phenotypes place their activities in fatty acid use. The cis-C8 conversion provides substrate-specific evidence for Eci1. The oxidase assignment combines gene identity and the upstream step in a coupled lysate assay. |
| dci-matrix | PMID:10381339; Geisbrecht et al. 1999, indexed abstract, second and third sentences and later import observation. | supports | The authors report PEX8-dependent GFP targeting and mass spectrometric detection in a peroxisomal matrix preparation. They report impaired Eci1 import following YOR180C deletion. |
| dci-fig2c | PMID:10455114; Gurvitz et al., Table I and Experimental Procedures, p. 24515, Results p. 24517 and Figure 2C, p. 24518. | supports | The reporter appears punctate in BJ1991 and diffuse in the pex6 deletion strain. The Figure 2C caption and Methods agree on GFP-Dci1. The plasmid names in Table I reverse the order. This establishes localization of the tested fusion. |
| dci-survival | PMID:10455114; Gurvitz et al., Results p. 24518, Figure 4 and Table III, p. 24519. | supports | The BJ1991 derivatives lacking DCI1, ECI1 or POX1 gave 110%, 18% and 9% of the wild-type colony count, respectively. The comparison measures viability in an oleate experiment. |
| pox-phenotype | PMID:2189786; Dmochowska et al., indexed abstract, gene identification and disruption phenotype. | supports | The study identified POX1 by homology and reported reduced growth on oleate after disruption. The genetic observation supports physiological involvement without identifying a purified enzyme product. |
| eci-activity | PMID:9837886; Geisbrecht et al. 1998, indexed abstract, growth, loss of activity and bacterially expressed enzyme. | supports | YLR284C loss eliminated detectable isomerase activity. The expressed enzyme converted a cis-3 C8 substrate to the trans-2 product. The corrected fluorescence panel is excluded from this evidence. |
| eci-targeting | PMID:11302517; Yang et al., indexed abstract, GFP fusion and terminal HRL comparisons. | supports | The GFP fusion required Dci1. An exposed HRL could instead support targeting when Dci1 was absent. This limits generalization to all forms of Eci1. |
| dci-eci-location | PMID:10639339; Karpichev and Small, indexed abstract, localization and receptor comparisons. | supports | Both proteins were reported in peroxisomes. The receptor comparisons differ from the dependencies reported for other constructs. The indexed abstract does not permit a matched comparison of the constructs. |
| coupled-c20-entry | PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514; Original JBC Table I and Enzyme Assays p. 24515; Results below Fig. 5 on p. 24519. | supports | In oleate-grown BJ1991 eci1-deletion lysates, endogenous Pox1 supplied the 2,5 intermediate and the DCI1-enriched extract supported formation of the 3,5 intermediate. The reporter reaction used excess purified recombinant rat di-isomerase. |
| c20-extract-traces | PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514; Original Fig. 5A–C, Table III and accompanying Results p. 24519. | supports | The C20 diene assay in the dci1-deletion background showed a flat vector trace, an A300 increase in the enriched yAG851 soluble extract at 6 nmol/min/mg and a separate rat positive control. Wild-type-like growth in the single dci1 deletion did not establish an obligatory native reaction. |
| fox2-utilization | PMID:11032827 https://doi.org/10.1074/jbc.M003305200; Original JBC Fig. 5 p. 900 and Figs. 6–7 p. 901, accompanying Results and strain table. | supports | The clearing assays compare two substrate geometries, deletion backgrounds, and native and rat complementation constructs. They support a possible direct downstream route in the reported yeast context. |
| rumenic-reporter | PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003; Original published article reproduced in UFRGS dissertation, pp. 205, 208–211; Fig. 5, especially the values beneath each histogram. | supports | After rumenic acid feeding, the PHA reporter gave 16.1 ± 2.4 in wild type, 8.2 ± 1.1 in dci1Δ and 11.8 ± 1.7 in dci1Δ sps19Δ, in the figure’s PHA/dry-weight units × 10⁻⁴. The proposed 3Z,5E C12 intermediate is distinct from the C20 3E,5Z substrate. |
| c20-chemical-roles | Rhea release 142, RHEA:45230 and RHEA:45225; Directional and master RDF objects, substrate and product side URIs and contains1 participants. | supports | The approved Δ2-to-Δ3 and C20 di-isomerization equations identify the formal material roles. The first is oriented right-to-left relative to its master, and the second left-to-right. |
| c20-class | CHEBI:85090 https://www.ebi.ac.uk/chebi/CHEBI:85090; Public compound, default_structure, chemical_data and outgoing is-a relation to CHEBI:85110. | supports | The 3E,5Z C20 pentaenoyl-CoA is an explicit member of the formal 3E,5Z-dienoyl substrate class. |
| c20-input-stereochemistry | CHEBI:233774 https://www.ebi.ac.uk/chebi/CHEBI:233774; Public compound ascii_name, default_structure.standard_inchi and chemical_data; comparison with release 255. | supports | The 2E,5Z,8Z,11Z,14Z intermediate has five double bonds. The issued ChEBI ion and the original study anchor its identity; neither its exact chemical structure nor the first two steps depend on a preliminary reaction name. |
| rhea-family-status | Rhea SPARQL endpoint https://sparql.rhea-db.org/sparql; Issuer results for master accessions 84859, 84503, 45224 and 45228. | supports | Rhea returned preliminary status for the first two specific C20 families. The selected class and C20 di-isomerization masters were approved, in agreement with the release RDF. |
| faa2-issuer-locations | UniProtKB:P39518; Entry version 194, SUBCELLULAR LOCATION, two location terms, their ECO-linked publications, topology, orientation and PTS1 import note. | supports | The reviewed entry assigns broad cytoplasm from the 1994 paper and peripheral, matrix-side peroxisomal membrane from the 1996 paper. |
| faa2-fragment-import | PMID:7988550; Original p. 5531 abstract, pp. 5535–5536 Results, Figure 6 p. 5536 and import Methods p. 5537. | supports | Only the extended N-terminal suppressor fragment entered isolated mitochondria in the in vitro test. Proteinase K and valinomycin distinguished import. Wild-type full-length cytosolic location was a hypothesis. |
| faa2-membrane-location | PMID:8670886; Results pp. 3815–3817, Figure 5A–B p. 3816, Figures 6 and 7B p. 3817 and construct methods p. 3820. | supports | In oleate-grown BJ1991-derived cells, the full-length N-terminally tagged construct with its native terminus cofractionated with the peroxisomal markers and localized to the membrane by immunogold microscopy. Detergent-dependent protease protection established the inner orientation. A C-terminal lysine extension disrupted targeting while retaining lysate activity. |
| faa2-screen-design | DOI:10.1083/jcb.201301120; Original 2013 JCB pp. 839–840, Figure 1a–b and Methods pp. 847–848. | supports | The stress screen used C-terminal GFP, condition-matched autofluorescence thresholds from a strain without GFP and constitutive mCherry for cell segmentation. Manual image inspection assigned compartments. DTT, hydrogen peroxide and nitrogen starvation were sampled after 3 h, 60 min and 15 h, respectively. |
| faa2-workbook | PMID:24150937, LoQAtE Proteome Summary; Original worksheet Sheet1, header row 1 and YER015W/FAA2 row 3080. Localization fields F/K/P/U, abundance flags J/O/T and separate genetic conditions V/AA. | supports | The GFP fusion was below threshold in the control and scored cytosolic in the three environmental stress conditions. The separate abundance flags were zero. These data cannot establish movement of untagged Faa2 or the site of enzymatic activity. |

## Limits And Additional Notes

- The upstream assay used yeast lysate plus a rat reporter and did not resolve the individual endogenous isomerase.
- The 3,5 intermediate was inferred through the coupled assay. The A300 measurement is a conjugated-diene readout and does not independently identify all five double-bond geometries.
- The rumenic-acid PHA reporter samples a differently configured C12 branch and does not quantify C20 native flux.
- The historical Sps19 product-geometry and Eci1 preparation limitations remain in force.
- The 1994 mitochondrial experiment did not measure the location of full-length wild-type Faa2 in intact cells. The 1996 full-length localization experiment used an N-terminal tag under an oleate-inducible promoter.
- The LoQAtE Faa2 fusion places GFP after the protein’s native C terminus. The 1996 extra-lysine control establishes sensitivity to one specific C-terminal extension. A matched comparison is needed to establish the effect of GFP on Faa2 targeting.
- The fluorescence baseline was below threshold, so the stress calls do not establish redistribution. Localization of the untagged protein or its catalytic activity under those conditions was not measured.
- The 1999 Gurvitz publisher PDF was inspected directly. The Geisbrecht, Yang, Dmochowska and Karpichev comparisons added here use their indexed abstracts. The latter do not support a complete comparison of reporter designs or strain backgrounds.
- The BJ1991 Table III percentages describe one colony count comparison. They do not measure metabolic flux or identify the native diene isomerase.
- The preceding review carried forward two sentences about the earlier Faa2 work. The present assessment concerns Pox1, Eci1 and Dci1. It rechecks both findings against the same pathway revision.
- The BJ1991 colony counts, GFP fusions and separate lysate measurements retain their individual experimental scopes.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T182131Z-yeast-dci1-evidence-clarification
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast fatty acid oxidation and Dci1 evidence
started_at: '2026-12-17T18:21:15.244652Z'
finished_at: '2026-12-17T18:21:31.560980Z'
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
summary: The yeast fatty acid oxidation graph separates Pox1 and Eci1 pathway participation
  from their enzyme assignments. Dci1 localization now has direct experimental support.
  The native catalyst for the 3,5-diene reaction remains unresolved.
source:
  git_revision: 365181f3a91aef54ffc5a4a05e6f85bd229f2757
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
  - path: data/pathways/fatty-acid-oxidation-pathway.yaml
    sha256: fe1559ee5cbc05bf02133f1d3cc70a458a09c34df2587ff31b74fac92f259a7c
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-dci1-import-application.json
    sha256: c20d3058ba62af5529ad4b0b4d0ac1775d0732e4d5f9926a0d4dbe04d26d22ab
    role: context
  - path: reviews/structured/20261215T214147Z-fatty-acid-oxidation-pathway-knowledge-level/review.yaml
    sha256: 2c1fb2ce0f2c0670dbfe1838a6c9fb9d386002e06fcbc0612af24048442613f9
    role: context
  - path: reviews/structured/20261217T173303Z-yeast-fatty-acid-oxidation-and-targeting/review.yaml
    sha256: db0093b72613eb41621046d1aefcadba10e8c272546770d5d6b3e3f4f418f43f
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
- target_id: gomodel:YeastPathways_YEAST-FAO-PWY
  path: data/pathways/fatty-acid-oxidation-pathway.yaml
  label: fatty acid oxidation pathway
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One yeast fatty acid oxidation record. The review checks the attribution
    of evidence for both findings after the Pox1, Eci1 and Dci1 update.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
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
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-dci1-primary-1217/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-dci1-primary-1217/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8422 passed, 3 skipped, 22 warnings in 7297.62s (2:01:37)
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/fatty-acid-oxidation-pathway.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-17T17:33:03.470308Z'
  support: supports
  snapshot_sha256: fe1559ee5cbc05bf02133f1d3cc70a458a09c34df2587ff31b74fac92f259a7c
  summary: The record has 128 top-level edges and 50 references. The fifteen reactions
    and two predicted transfers retain their scope. Protein location and oleate phenotypes
    are recorded separately from substrate-specific catalytic observations.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261217T173303Z-yeast-fatty-acid-oxidation-and-targeting/review.yaml
  locator: Both findings and their disposition reasons in the first assessment of
    this curation revision.
  accessed_at: '2026-12-17T18:21:31.560980Z'
  support: context_only
  snapshot_sha256: db0093b72613eb41621046d1aefcadba10e8c272546770d5d6b3e3f4f418f43f
  summary: The predecessor correctly separates peroxisomal localization from catalytic
    activity. Its disposition reasons describe earlier Faa2 work as current. The Pox1,
    Eci1 and Dci1 observations are the evidence added in this revision.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_YEAST-FAO-PWY
  locator: .temp/causal-graphs-2026-12-10/yeast-dci1-primary-1217/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-dci1-primary-1217/final-output-checks.json
  accessed_at: '2026-12-17T17:33:03.470308Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-dci1-import-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-17T17:33:03.470308Z'
  support: supports
  snapshot_sha256: c20d3058ba62af5529ad4b0b4d0ac1775d0732e4d5f9926a0d4dbe04d26d22ab
  summary: The Pox1 and Eci1 phenotypes place their activities in fatty acid use.
    The cis-C8 conversion provides substrate-specific evidence for Eci1. The oxidase
    assignment combines gene identity and the upstream step in a coupled lysate assay.
- evidence_id: dci-matrix
  kind: primary_source
  reference: PMID:10381339
  locator: Geisbrecht et al. 1999, indexed abstract, second and third sentences and
    later import observation.
  snapshot_sha256: b8b7b245b02c04732d1d565174e7d066d9a89dbe6fdfda1ec5d8548e1eeacf7a
  support: supports
  summary: The authors report PEX8-dependent GFP targeting and mass spectrometric
    detection in a peroxisomal matrix preparation. They report impaired Eci1 import
    following YOR180C deletion.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: dci-fig2c
  kind: primary_source
  reference: PMID:10455114
  locator: Gurvitz et al., Table I and Experimental Procedures, p. 24515, Results
    p. 24517 and Figure 2C, p. 24518.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: The reporter appears punctate in BJ1991 and diffuse in the pex6 deletion
    strain. The Figure 2C caption and Methods agree on GFP-Dci1. The plasmid names
    in Table I reverse the order. This establishes localization of the tested fusion.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: dci-survival
  kind: primary_source
  reference: PMID:10455114
  locator: Gurvitz et al., Results p. 24518, Figure 4 and Table III, p. 24519.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: The BJ1991 derivatives lacking DCI1, ECI1 or POX1 gave 110%, 18% and 9%
    of the wild-type colony count, respectively. The comparison measures viability
    in an oleate experiment.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: pox-phenotype
  kind: primary_source
  reference: PMID:2189786
  locator: Dmochowska et al., indexed abstract, gene identification and disruption
    phenotype.
  snapshot_sha256: b28ead499cf49c0eafcc6c485657b45371466c83aca2ac3234a8cbb4a3ce1cb3
  support: supports
  summary: The study identified POX1 by homology and reported reduced growth on oleate
    after disruption. The genetic observation supports physiological involvement without
    identifying a purified enzyme product.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: eci-activity
  kind: primary_source
  reference: PMID:9837886
  locator: Geisbrecht et al. 1998, indexed abstract, growth, loss of activity and
    bacterially expressed enzyme.
  snapshot_sha256: 14ff0890e91ca802c23bbdf2b9a0c8d2ccce7b8032a979f73d2d91bbb35a0273
  support: supports
  summary: YLR284C loss eliminated detectable isomerase activity. The expressed enzyme
    converted a cis-3 C8 substrate to the trans-2 product. The corrected fluorescence
    panel is excluded from this evidence.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: eci-targeting
  kind: primary_source
  reference: PMID:11302517
  locator: Yang et al., indexed abstract, GFP fusion and terminal HRL comparisons.
  snapshot_sha256: 33e9a7a39016c1e1500aa64319bad2bcacc7bf4401e7e29ecdcf2fd16962dad2
  support: supports
  summary: The GFP fusion required Dci1. An exposed HRL could instead support targeting
    when Dci1 was absent. This limits generalization to all forms of Eci1.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: dci-eci-location
  kind: primary_source
  reference: PMID:10639339
  locator: Karpichev and Small, indexed abstract, localization and receptor comparisons.
  snapshot_sha256: 10db6b720ffe4a58f75e8d1d4cc73d49213cf58e155b0fee4735638ecfe4b780
  support: supports
  summary: Both proteins were reported in peroxisomes. The receptor comparisons differ
    from the dependencies reported for other constructs. The indexed abstract does
    not permit a matched comparison of the constructs.
  accessed_at: '2026-12-17T17:33:03.470308Z'
- evidence_id: coupled-c20-entry
  kind: primary_source
  reference: PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514
  locator: Original JBC Table I and Enzyme Assays p. 24515; Results below Fig. 5 on
    p. 24519.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: In oleate-grown BJ1991 eci1-deletion lysates, endogenous Pox1 supplied
    the 2,5 intermediate and the DCI1-enriched extract supported formation of the
    3,5 intermediate. The reporter reaction used excess purified recombinant rat di-isomerase.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: c20-extract-traces
  kind: primary_source
  reference: PMID:10455114 https://doi.org/10.1074/jbc.274.35.24514
  locator: Original Fig. 5A–C, Table III and accompanying Results p. 24519.
  snapshot_sha256: 072ce8a0693c6d1d8502f60a515efa412618a5563a7a09a1f7573a836eb036d8
  support: supports
  summary: The C20 diene assay in the dci1-deletion background showed a flat vector
    trace, an A300 increase in the enriched yAG851 soluble extract at 6 nmol/min/mg
    and a separate rat positive control. Wild-type-like growth in the single dci1
    deletion did not establish an obligatory native reaction.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fox2-utilization
  kind: primary_source
  reference: PMID:11032827 https://doi.org/10.1074/jbc.M003305200
  locator: Original JBC Fig. 5 p. 900 and Figs. 6–7 p. 901, accompanying Results and
    strain table.
  snapshot_sha256: ff498cdaf8508c48889f575a8663206884ee86eb6c2d40a00fb15c260d3c22a0
  support: supports
  summary: The clearing assays compare two substrate geometries, deletion backgrounds,
    and native and rat complementation constructs. They support a possible direct
    downstream route in the reported yeast context.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: rumenic-reporter
  kind: primary_source
  reference: PMID:16040271 https://doi.org/10.1016/j.bbalip.2005.06.003
  locator: Original published article reproduced in UFRGS dissertation, pp. 205, 208–211;
    Fig. 5, especially the values beneath each histogram.
  snapshot_sha256: 4e135d25b8816d131542fa8b3f959eff1de8fa360e9d9160bc74d38c5400f9ac
  support: supports
  summary: After rumenic acid feeding, the PHA reporter gave 16.1 ± 2.4 in wild type,
    8.2 ± 1.1 in dci1Δ and 11.8 ± 1.7 in dci1Δ sps19Δ, in the figure’s PHA/dry-weight
    units × 10⁻⁴. The proposed 3Z,5E C12 intermediate is distinct from the C20 3E,5Z
    substrate.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: c20-chemical-roles
  kind: authority
  reference: Rhea release 142, RHEA:45230 and RHEA:45225
  locator: Directional and master RDF objects, substrate and product side URIs and
    contains1 participants.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved Δ2-to-Δ3 and C20 di-isomerization equations identify the formal
    material roles. The first is oriented right-to-left relative to its master, and
    the second left-to-right.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: c20-class
  kind: database
  reference: CHEBI:85090 https://www.ebi.ac.uk/chebi/CHEBI:85090
  locator: Public compound, default_structure, chemical_data and outgoing is-a relation
    to CHEBI:85110.
  snapshot_sha256: 4c746dd147ea7cc4123f61fdfe8e0f6b9785fcc6ad82cf1a808bef197fc01047
  support: supports
  summary: The 3E,5Z C20 pentaenoyl-CoA is an explicit member of the formal 3E,5Z-dienoyl
    substrate class.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: c20-input-stereochemistry
  kind: database
  reference: CHEBI:233774 https://www.ebi.ac.uk/chebi/CHEBI:233774
  locator: Public compound ascii_name, default_structure.standard_inchi and chemical_data;
    comparison with release 255.
  snapshot_sha256: e086198748e9dfdb87d0faeeecff299c43d1577a51cf4ae8d7f8a430665aab3a
  support: supports
  summary: The 2E,5Z,8Z,11Z,14Z intermediate has five double bonds. The issued ChEBI
    ion and the original study anchor its identity; neither its exact chemical structure
    nor the first two steps depend on a preliminary reaction name.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: rhea-family-status
  kind: database
  reference: Rhea SPARQL endpoint https://sparql.rhea-db.org/sparql
  locator: Issuer results for master accessions 84859, 84503, 45224 and 45228.
  snapshot_sha256: c958268537c82a156d03cb20d64bcad35027b755792a32ce9fdeff9c6f16d53c
  support: supports
  summary: Rhea returned preliminary status for the first two specific C20 families.
    The selected class and C20 di-isomerization masters were approved, in agreement
    with the release RDF.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: faa2-issuer-locations
  kind: database
  reference: UniProtKB:P39518
  locator: Entry version 194, SUBCELLULAR LOCATION, two location terms, their ECO-linked
    publications, topology, orientation and PTS1 import note.
  snapshot_sha256: ae33b49ce1fb631649666837a26d28b90bf92c759eac004097c65a111a764f66
  support: supports
  summary: The reviewed entry assigns broad cytoplasm from the 1994 paper and peripheral,
    matrix-side peroxisomal membrane from the 1996 paper.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: faa2-fragment-import
  kind: primary_source
  reference: PMID:7988550
  locator: Original p. 5531 abstract, pp. 5535–5536 Results, Figure 6 p. 5536 and
    import Methods p. 5537.
  snapshot_sha256: c3c80d813af423da1161e7849c0c827e58a618a16f957d7aff9c4f2015f028a7
  support: supports
  summary: Only the extended N-terminal suppressor fragment entered isolated mitochondria
    in the in vitro test. Proteinase K and valinomycin distinguished import. Wild-type
    full-length cytosolic location was a hypothesis.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: faa2-membrane-location
  kind: primary_source
  reference: PMID:8670886
  locator: Results pp. 3815–3817, Figure 5A–B p. 3816, Figures 6 and 7B p. 3817 and
    construct methods p. 3820.
  snapshot_sha256: 1e2b4c6dce79ea7a2fec31f697564842e55033390b7284ab991dbb9b4691ea46
  support: supports
  summary: In oleate-grown BJ1991-derived cells, the full-length N-terminally tagged
    construct with its native terminus cofractionated with the peroxisomal markers
    and localized to the membrane by immunogold microscopy. Detergent-dependent protease
    protection established the inner orientation. A C-terminal lysine extension disrupted
    targeting while retaining lysate activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: faa2-screen-design
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: Original 2013 JCB pp. 839–840, Figure 1a–b and Methods pp. 847–848.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: The stress screen used C-terminal GFP, condition-matched autofluorescence
    thresholds from a strain without GFP and constitutive mCherry for cell segmentation.
    Manual image inspection assigned compartments. DTT, hydrogen peroxide and nitrogen
    starvation were sampled after 3 h, 60 min and 15 h, respectively.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: faa2-workbook
  kind: primary_source
  reference: PMID:24150937, LoQAtE Proteome Summary
  locator: Original worksheet Sheet1, header row 1 and YER015W/FAA2 row 3080. Localization
    fields F/K/P/U, abundance flags J/O/T and separate genetic conditions V/AA.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The GFP fusion was below threshold in the control and scored cytosolic
    in the three environmental stress conditions. The separate abundance flags were
    zero. These data cannot establish movement of untagged Faa2 or the site of enzymatic
    activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The yeast fatty acid oxidation graph separates Pox1 and Eci1 pathway participation
    from their enzyme assignments. Dci1 localization now has direct experimental support.
    The native catalyst for the 3,5-diene reaction remains unresolved.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - dci-matrix
  - dci-fig2c
  - dci-survival
  - pox-phenotype
  - eci-activity
  - eci-targeting
  - dci-eci-location
  - coupled-c20-entry
  - c20-extract-traces
  - fox2-utilization
  - rumenic-reporter
  - c20-chemical-roles
  - c20-class
  - c20-input-stereochemistry
  - rhea-family-status
  - faa2-issuer-locations
  - faa2-fragment-import
  - faa2-membrane-location
  - faa2-screen-design
  - faa2-workbook
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The Pox1 and Eci1 phenotypes place their activities in fatty acid use.
    The cis-C8 conversion provides substrate-specific evidence for Eci1. The oxidase
    assignment combines gene identity and the upstream step in a coupled lysate assay.
    The Dci1 fluorescent fusion and matrix protein identification support peroxisomal
    location. The separate Eci1 import studies support the compartment while leaving
    reporter and receptor dependence conditional.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - dci-matrix
  - dci-fig2c
  - dci-survival
  - pox-phenotype
  - eci-activity
  - eci-targeting
  - dci-eci-location
  - coupled-c20-entry
  - c20-extract-traces
  - fox2-utilization
  - rumenic-reporter
  - c20-chemical-roles
  - c20-class
  - c20-input-stereochemistry
  - rhea-family-status
  - faa2-issuer-locations
  - faa2-fragment-import
  - faa2-membrane-location
  - faa2-screen-design
  - faa2-workbook
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The earlier upstream C20 finding stays resolved. The targeted observations
    identify the location of Dci1 and its conditional effects on oleate use. The positive
    C20 extract assay and the negative C8 fusion assay still lack a matched native
    protein and substrate comparison.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - native
  - dci-matrix
  - dci-fig2c
  - dci-survival
  - pox-phenotype
  - eci-activity
  - eci-targeting
  - dci-eci-location
  - coupled-c20-entry
  - c20-extract-traces
  - fox2-utilization
  - rumenic-reporter
  - c20-chemical-roles
  - c20-class
  - c20-input-stereochemistry
  - rhea-family-status
  - faa2-issuer-locations
  - faa2-fragment-import
  - faa2-membrane-location
  - faa2-screen-design
  - faa2-workbook
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  evidence_ids:
  - projection
findings:
- finding_id: dci1-branch-continuity
  issue_key: fao-yeast-20261213-dci1-branch-continuity
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The C20 assay establishes an upstream route to the diene substrate
  description: Endogenous oxidase activity in yeast lysate and a Δ2-to-Δ3 isomerization
    generate a C20 3,5-diene for the added reporter. The graph now connects the upstream
    steps to the chemically defined C20 and class-level substrates. The two downstream
    alternatives retain their existing construct and geometry limits.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  field_paths:
  - mechanistic_edges[id=pox1-c20-to-delta2-delta3]
  - mechanistic_edges[id=c20-delta2-delta3-to-specific-diene]
  - mechanistic_edges[id=c20-delta2-delta3-to-formal-diene]
  evidence_ids:
  - native
  - coupled-c20-entry
  - c20-extract-traces
  - c20-chemical-roles
  - c20-class
  - c20-input-stereochemistry
  - dci-survival
  - pox-phenotype
  - eci-activity
  - predecessor
  normalization_reason: The historical action asked for source-specific upstream chemistry
    with the native-flux and catalyst limits retained. The original coupled assay
    and independent ionic and reaction checks supply that missing link.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-fao-yeast-causal-graph
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-fatty-acid-diene-entry
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-fatty-acid-oxidation-pathway-knowledge-level
    finding_id: dci1-branch-continuity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T173303Z-yeast-fatty-acid-oxidation-and-targeting
    finding_id: dci1-branch-continuity
  disposition_reason: The coupled assay connects endogenous oxidation to the C20 diene
    substrate, with a rat reporter downstream. The Pox1 and Eci1 colony counts add
    physiological context. They do not alter the supported upstream sequence or establish
    direct transfer in vivo.
- finding_id: dci1-catalyst-assignment
  issue_key: fao-yeast-20261214-dci1-catalyst-assignment
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The native catalyst for the yeast diene isomerization remains unresolved
  description: The purified C8 negative result and the positive C20 enriched-extract
    result concern distinct substrates and preparations. The 2005 PHA reporter retained
    substantial signal after DCI1 deletion with rumenic acid. Its C12 intermediate
    has different geometry and the reporter does not isolate a catalyst. The matrix
    identification, GFP signal and BJ1991 colony counts do not isolate this catalytic
    activity.
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  field_paths:
  - mechanistic_edges[id=edge-042]
  - mechanistic_edges[id=dci1-product-to-fox2-hydration]
  - mechanistic_edges[id=dci1-product-to-sps19-reduction]
  - mechanistic_edges[id=location-8759024aa2e2]
  evidence_ids:
  - native
  - predecessor
  - c20-extract-traces
  - rumenic-reporter
  - dci-matrix
  - dci-fig2c
  - dci-survival
  - dci-eci-location
  normalization_reason: Separating the original assays rules out a transfer of substrate
    specificity or protein identity between them. A matched native preparation and
    compound-specific product measurement are still required.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-fao-yeast-causal-graph
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-fatty-acid-diene-entry
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-fatty-acid-oxidation-pathway-knowledge-level
    finding_id: dci1-catalyst-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T173303Z-yeast-fatty-acid-oxidation-and-targeting
    finding_id: dci1-catalyst-assignment
  disposition_reason: Microscopy and matrix protein identification locate Dci1 in
    peroxisomes. The BJ1991 colony counts do not identify an enzyme for the diene
    reaction. The C20 extract and C8 fusion experiments still differ in substrate
    and preparation, so the native catalyst remains unassigned.
actions:
- action_id: resolve-dci1-branch-continuity
  description: The C20 upstream sequence, material coefficients and connection to
    the formal diene-substrate class are now explicit. Retain the mixed preparation,
    reporter enzyme and lack of measured native flux.
  finding_ids:
  - dci1-branch-continuity
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: resolve-dci1-catalyst-assignment
  description: Seek a matched native or purified yeast preparation with controlled
    C20 and C8 substrates and structural product identification to resolve the enzyme
    assignment. Keep the independent PHA, growth and coupled-assay readouts distinct.
  finding_ids:
  - dci1-catalyst-assignment
  target_ids:
  - gomodel:YeastPathways_YEAST-FAO-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect primary evidence that directly establishes the protein responsible for
    the declared dienoyl-isomerization reaction, with exact construct and substrate
    scope.
  - Do not transfer heterologous complementation, crude-lysate activity or a negative
    tagged-protein assay to an unqualified native-protein claim.
  - Apply supported corrections through managed history and save a linked scientific
    successor.
limitations:
- The upstream assay used yeast lysate plus a rat reporter and did not resolve the
  individual endogenous isomerase.
- The 3,5 intermediate was inferred through the coupled assay. The A300 measurement
  is a conjugated-diene readout and does not independently identify all five double-bond
  geometries.
- The rumenic-acid PHA reporter samples a differently configured C12 branch and does
  not quantify C20 native flux.
- The historical Sps19 product-geometry and Eci1 preparation limitations remain in
  force.
- The 1994 mitochondrial experiment did not measure the location of full-length wild-type
  Faa2 in intact cells. The 1996 full-length localization experiment used an N-terminal
  tag under an oleate-inducible promoter.
- The LoQAtE Faa2 fusion places GFP after the protein’s native C terminus. The 1996
  extra-lysine control establishes sensitivity to one specific C-terminal extension.
  A matched comparison is needed to establish the effect of GFP on Faa2 targeting.
- The fluorescence baseline was below threshold, so the stress calls do not establish
  redistribution. Localization of the untagged protein or its catalytic activity under
  those conditions was not measured.
- The 1999 Gurvitz publisher PDF was inspected directly. The Geisbrecht, Yang, Dmochowska
  and Karpichev comparisons added here use their indexed abstracts. The latter do
  not support a complete comparison of reporter designs or strain backgrounds.
- The BJ1991 Table III percentages describe one colony count comparison. They do not
  measure metabolic flux or identify the native diene isomerase.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-fatty-acid-oxidation-pathway-knowledge-level
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
- repository: CultureBotAI/PathwayMech
  review_id: 20261217T173303Z-yeast-fatty-acid-oxidation-and-targeting
  relationship: This review corrects the two inherited Faa2 references in the disposition
    reasons and retains both findings and their status.
notes:
- The preceding review carried forward two sentences about the earlier Faa2 work.
  The present assessment concerns Pox1, Eci1 and Dci1. It rechecks both findings against
  the same pathway revision.
- The BJ1991 colony counts, GFP fusions and separate lysate measurements retain their
  individual experimental scopes.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
