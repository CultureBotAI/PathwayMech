# Scientific successor review of 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I

- Review: 20261215T214147Z-yeast-folate-anonymous-phosphatase-predictions
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The two anonymous GO-CAM catalyst assignments, both proposed cytosolic activity locations and three handoffs are identified as predictions. All five source transformations and their formal material coefficients are preserved. The observations on Fol2 and Fol1 establish the flanking reactions.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-6147 | data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml | maintained | 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-6147 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-6147 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-6147.

The two anonymous GO-CAM catalyst assignments, both proposed cytosolic activity locations and three handoffs are identified as predictions. All five source transformations and their formal material coefficients are preserved. The observations on Fol2 and Fol1 establish the flanking reactions.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-6147.

The seven machine-readable prediction labels identify which organism-specific mechanistic claims are reconstructed. Direct Fol2 genetic activity and the Fol1 experiment with free dihydroneopterin retain their primary evidence and their existing knowledge level. The SGD pathway-hole report, converted GO-CAM facts, two oriented Rhea equations and BiGG iMM904 differ in what they establish. The original Figure 1 and Table 3 locate the transition from proposed phosphate removal to measured downstream substrate use. GO-CAM fact 4 gives the order. Facts 22 and 5 identify the upstream Fol2 assignment and the anonymous receiving protein. The P53848 magnesium assignment is transferred from the E. coli FolP protein. The deposited yeast HPPK–DHPS fragment shows two pterin monophosphate ligands and no modeled magnesium.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY-6147.

Carry forward phosphatase-catalysts as open: the prediction tags represent the evidential boundary without closing the missing core mechanism. The curation action still requires an organism-scoped measurement distinguishing the phosphorylated substrates, phosphate-release products and possible catalyst count.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-6147.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### phosphatase-catalysts: The yeast phosphate-removal sequence and its physiological catalyst assignment remain unresolved

major / open / confirmed; issue key: pterin-diphosphate-yeast-20261212-phosphatase-catalysts.

The GO-CAM predicts two anonymous enzymes, cytosolic locations and a monophosphate-mediated sequence. Güldener et al. depicted one unresolved interval and assayed an upstream-dephosphorylated substrate for Fol1. The separate iMM904 model assigns PHO8 to a net release of three Pi. These sources do not identify the native yeast catalysts, their number, the physiological phosphate products or reaction order.

Disposition: Converted assertions and model equations support a source-scoped formal route. Neither matched organism-specific primary source measures native phosphate products or identifies the responsible catalyst. The downstream assay establishes the receiving material and product readout only.

## Recommended Actions And Acceptance Checks

### resolve-phosphatase-catalysts

Seek organism-scoped measurements starting from the phosphorylated pterin and distinguishing the free product, monophosphate and phosphate-release products. Evaluate catalyst or spontaneous interpretations using appropriately controlled yeast preparations. Preserve unresolved catalyst count and sequence until those claims have empirical support.

- Inspect exact original-source evidence and preserve organism, chemical and construct scope.
- Save supported changes through native history and a successor scientific assessment; do not infer source absence from failed retrieval.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 44 top-level edges, 0 detailed contexts, and 21 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T184330Z-yeast-fol2-evidence/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Carry forward phosphatase-catalysts as open: the prediction tags represent the evidential boundary without closing the missing core mechanism. The curation action still requires an organism-scoped measurement distinguishing the phosphorylated substrates, phosphate-release products and possible catalyst count. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-6147; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The seven machine-readable prediction labels identify which organism-specific mechanistic claims are reconstructed. Direct Fol2 genetic activity and the Fol1 experiment with free dihydroneopterin retain their primary evidence and their existing knowledge level. |
| fol2-disruption-1996 | PMID:8573145; Nardese et al., original author abstract in Europe PMC core result 0, gene replacement results. | supports | The yeast FOL2 knockout lost detectable specific enzymatic activity and showed recessive folinic-acid auxotrophy. The author abstract leaves the knockout parent unspecified. |
| fol2-fy1679-deposit | GenBank:X94314.1 and NCBIProtein:CAA63975.1; Original X94314.1 chromosome VII record, references and source/CDS features. | supports | The clone was from FY1679. Its 243-residue translation is identical to S288C P51601 and the CDS cross-references the model SGD locus. The clone background and the 1996 knockout parent are distinct provenance questions. |
| fol2-complementation-1999 | PMID:10049741; Mancini et al. NLM-deposited author abstract, wild-type E. coli and human complementation and folE-3x controls. | supports | Bacterial folE and human GTP cyclohydrolase I cDNA restored folate prototrophy. The bacterial triple-mutant allele did not complement. These are heterologous rescue data in yeast. |
| fol2-pterin-rescue | PMID:17220358; Original article, yeast genotypes in Materials and Methods, yeast Results and Figure 7. | supports | Compared with WT 971/6c, 971/6a fol2:HIS3 lost sustained growth without supplements. Downstream dihydropterins supported growth, and 6-hydroxymethylpterin was the only oxidized pterin to do so consistently. This whole-cell endpoint cannot identify downstream phosphatases. |
| huh-fol2-record | Huh et al., DOI 10.1038/nature02026, YGR267C original gene record; Yeast GFP Fusion Localization Database, initial and final assignments for cytoplasm and nucleus; empty colocalization row. | supports | The 2003 screen scored both cytoplasm and nucleus for FOL2-GFP. Both assigned positions link to the same microscopy crop. The site lists no independent RFP confirmation for this ORF. |
| huh-strain-construct | PMID:14562095; Complete original article pp. 690–691, GFP fusion collection construction and imaging methods. | supports | The genomic C-terminal GFP libraries were constructed in the ATCC 201388 parent. The different parent used for the red marker collection cannot be substituted for this GFP strain. |
| loqate-experiment | Breker et al. LoQAtE, PMID:24150937; Original summary workbook, Sheet1 row 949, header row 1 and columns F, K, P, U, V, AA. | supports | LoQAtE scored cytosol for tagged YGR267C in its control, three stress conditions and two genetic backgrounds. The control median intensity was 52.81. These measurements come from a different screen than the Huh cytoplasm/nucleus calls. |
| loqate-construct | DOI:10.1093/nar/gkt933; Original atlas paper p. D726 on library design; screening and localization classification. | supports | The atlas screened C-terminal GFP constructs expressed from natural yeast promoters. Fluorescence alone cannot locate the GTP cyclohydrolase reaction. |
| yeast-model-conversion | gomodel:YeastPathways_PWY-6147; Noctua JSON archive member YeastPathways_PWY-6147.json, zero-based facts 3, 5 and 20, typed individuals and evidence instances. | supports | One computationally sourced handoff and two controller assertions derive from SGD_PWY:PWY-6147, GO_REF:0000123 and ECO:0000245. Each controller has the generic PR:000000001 type. Their model identifiers do not enumerate distinct physiological proteins. |
| sgd-phosphatase-holes | SGD, PWY-6147 pathway holes; Current Pathway Holes report, consecutive rows for dihydroneopterin 3′-triphosphate pyrophosphohydrolase and dihydroneopterin 3′-phosphate phosphatase. | supports | SGD lists both transformations as pathway holes under 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I. The issuer describes pathway holes as reactions inferred to occur without an identified enzyme. |
| yeast-fol1-schematic | PMID:15169867; Original Güldener et al. Figure 1. First phosphate-removal arrow between triphosphorylated and free 7,8-dihydroneopterin, labeled Pase with a boxed question mark. Legend in the original article. | supports | A single schematic arrow spans the entire interval. Its caption allows one or more phosphatases and suggests PHO8. The figure provides neither intermediate measurements nor catalytic stoichiometry. |
| yeast-fol1-downstream-assay | PMID:15169867; Materials and Methods, Assay of 7,8-Dihydroneopterin Aldolase. Table 3 DHNA column, three Saccharomyces rows, units and detection-limit footnote. Figure 1 legend. | supports | With 100 μM purchased free 7,8-dihydro-D-neopterin, extract activities were 6.0 ± 1 for CEN.PK2-1C, below 1.0 for YUG1 fol1Δ and 61.7 ± 20 for YUG3 FOL1 overexpression in nmol per mg protein per hour. HPLC detected the oxidized hydroxymethylpterin derivative. The assay bypassed release of the free substrate from its phosphates. |
| pterin-directional-rhea | RHEA:25302 and RHEA:25306; Rhea RDF, oriented RHEA:25303 and RHEA:25308. The monophosphate species CHEBI:58762 cancels when the two native reactions are added. | supports | The formal net equation consumes two waters and dihydroneopterin triphosphate(4−) and produces free dihydroneopterin, one diphosphate(3−), one hydrogenphosphate and one proton. Rhea supplies reaction chemistry independent of the yeast pathway assignment. |
| pterin-bigg-net | BiGG:AKP1 in iMM904; Model-specific BiGG API, signed metabolites[].stoichiometry, results[0].reaction_string, gene_reaction_rule and genes. | supports | The iMM904 reaction uses three waters and yields three orthophosphates, two protons and free dihydroneopterin. It attaches PHO8 to the lumped conversion. The formal phosphate products differ from the native split model by diphosphate hydrolysis. The gene rule supplies reconstruction provenance. |
| fol2-to-anonymous-hydrolase | gomodel:YeastPathways_PWY-6147; NOCTUA YeastPathways_PWY-6147.json, zero-based facts 4, 5 and 22, with endpoint types in individuals 19 and 21. | supports | The modeled cyclohydrolase supplies the first anonymous phosphate-removal activity. The downstream Fol1 aldolase consumes free dihydroneopterin. |
| yeast-fol1-coordinate-magnesium | PMID:15826662; Associated deposited structure 2BMB, chain A DBREF and HETATM records; PDBe nonpolymer ligand inventory, author residues 1865 and 1866. | supports | The recombinant HPPK–DHPS fragment spans yeast Fol1 residues 337–864. The two deposited ligands are pterin-6-yl-methyl-monophosphate. The coordinates contain water and no modeled magnesium. They do not determine metal occupancy on native Fol1. |

## Limits And Additional Notes

- The 1996 and 1999 primary evidence inspected for knockout and rescue comes from the complete author abstracts. The FY1679 accession documents the cloned genomic sequence. It does not establish which strain supplied the knockout cells.
- The 2007 971/6a fol2:HIS3 rescue experiment measures growth after alternative pterin supply. It does not identify the protein responsible for a salvage reaction or either model phosphatase.
- The 2003 ATCC 201388 study scored cytoplasm and nucleus for the chromosomal Fol2-GFP fusion. The separate LoQAtE study scored cytosol in its own backgrounds. The observations locate tagged protein, while upstream reaction compartments in the model remain computational.
- The measured Fol1 reaction used a free, purchased substrate in extracts. It does not establish endogenous production, transfer to Fol1, a hydrolytic compartment or a physiological phosphate-product spectrum.
- No yeast measurement in the reviewed material establishes the reduced monophosphate, the order of release, the number of proteins, spontaneous hydrolysis, or a substrate-specific PHO8 or GET3 assignment. A single pathway arrow or lumped net reaction leaves all of these questions open.
- The earlier uncertainty about Fol1 activity compartments, mitochondrial membrane side and transport persists.
- Yeast Fol1 magnesium occupancy and any module-specific metal requirement remain unresolved. Absence of a metal in 2BMB does not exclude activity with magnesium.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-yeast-folate-anonymous-phosphatase-predictions
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of 6-hydroxymethyl-dihydropterin diphosphate biosynthesis
  I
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
summary: The two anonymous GO-CAM catalyst assignments, both proposed cytosolic activity
  locations and three handoffs are identified as predictions. All five source transformations
  and their formal material coefficients are preserved. The observations on Fol2 and
  Fol1 establish the flanking reactions.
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
  - path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    sha256: c1e0135b0273f4f31b3d4893c8902f29fa204431e7d1cf5b290ebfd295f1068a
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T184330Z-yeast-fol2-evidence/review.yaml
    sha256: 7f27f2a861f0cdb9faa2e4dfdc674125d977fc4565256661cb01a6d4875d2018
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
- target_id: gomodel:YeastPathways_PWY-6147
  path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
  label: 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-6147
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
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: c1e0135b0273f4f31b3d4893c8902f29fa204431e7d1cf5b290ebfd295f1068a
  summary: The current native record has 44 top-level edges, 0 detailed contexts,
    and 21 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T184330Z-yeast-fol2-evidence/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 7f27f2a861f0cdb9faa2e4dfdc674125d977fc4565256661cb01a6d4875d2018
  summary: 'Carry forward phosphatase-catalysts as open: the prediction tags represent
    the evidential boundary without closing the missing core mechanism. The curation
    action still requires an organism-scoped measurement distinguishing the phosphorylated
    substrates, phosphate-release products and possible catalyst count.'
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-6147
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
  summary: The seven machine-readable prediction labels identify which organism-specific
    mechanistic claims are reconstructed. Direct Fol2 genetic activity and the Fol1
    experiment with free dihydroneopterin retain their primary evidence and their
    existing knowledge level.
- evidence_id: fol2-disruption-1996
  kind: primary_source
  reference: PMID:8573145
  locator: Nardese et al., original author abstract in Europe PMC core result 0, gene
    replacement results.
  summary: The yeast FOL2 knockout lost detectable specific enzymatic activity and
    showed recessive folinic-acid auxotrophy. The author abstract leaves the knockout
    parent unspecified.
  snapshot_sha256: 46a8f06212799be2c75918068336fd1689211f0ab4078c7d80096c721efc1780
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fol2-fy1679-deposit
  kind: database
  reference: GenBank:X94314.1 and NCBIProtein:CAA63975.1
  locator: Original X94314.1 chromosome VII record, references and source/CDS features.
  summary: The clone was from FY1679. Its 243-residue translation is identical to
    S288C P51601 and the CDS cross-references the model SGD locus. The clone background
    and the 1996 knockout parent are distinct provenance questions.
  snapshot_sha256: 3673f605861a55b3071c69b4d12f6b61e844aa4804c2101c31103aea1eed7bfb
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fol2-complementation-1999
  kind: primary_source
  reference: PMID:10049741
  locator: Mancini et al. NLM-deposited author abstract, wild-type E. coli and human
    complementation and folE-3x controls.
  summary: Bacterial folE and human GTP cyclohydrolase I cDNA restored folate prototrophy.
    The bacterial triple-mutant allele did not complement. These are heterologous
    rescue data in yeast.
  snapshot_sha256: 7e570759be9689c51e338f3252783edd00285ea118dd95d326cd172cb19e72ab
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fol2-pterin-rescue
  kind: primary_source
  reference: PMID:17220358
  locator: Original article, yeast genotypes in Materials and Methods, yeast Results
    and Figure 7.
  summary: Compared with WT 971/6c, 971/6a fol2:HIS3 lost sustained growth without
    supplements. Downstream dihydropterins supported growth, and 6-hydroxymethylpterin
    was the only oxidized pterin to do so consistently. This whole-cell endpoint cannot
    identify downstream phosphatases.
  snapshot_sha256: 3efb86e2722d1c5a5075a8d4370c95c1f6cb71596d09e6f4d7f5d7409439927e
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: huh-fol2-record
  kind: primary_source
  reference: Huh et al., DOI 10.1038/nature02026, YGR267C original gene record
  locator: Yeast GFP Fusion Localization Database, initial and final assignments for
    cytoplasm and nucleus; empty colocalization row.
  summary: The 2003 screen scored both cytoplasm and nucleus for FOL2-GFP. Both assigned
    positions link to the same microscopy crop. The site lists no independent RFP
    confirmation for this ORF.
  snapshot_sha256: 2b360ddaa25980db350966357c3d6cc4d2dbb332bac83d7d8948ec65500f9e06
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: huh-strain-construct
  kind: primary_source
  reference: PMID:14562095
  locator: Complete original article pp. 690–691, GFP fusion collection construction
    and imaging methods.
  summary: The genomic C-terminal GFP libraries were constructed in the ATCC 201388
    parent. The different parent used for the red marker collection cannot be substituted
    for this GFP strain.
  snapshot_sha256: 664a4205db1726d46b115fa5a856b3683da811f2a0112ba26d4bada34d40f65c
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: loqate-experiment
  kind: primary_source
  reference: Breker et al. LoQAtE, PMID:24150937
  locator: Original summary workbook, Sheet1 row 949, header row 1 and columns F,
    K, P, U, V, AA.
  summary: LoQAtE scored cytosol for tagged YGR267C in its control, three stress conditions
    and two genetic backgrounds. The control median intensity was 52.81. These measurements
    come from a different screen than the Huh cytoplasm/nucleus calls.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: loqate-construct
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Original atlas paper p. D726 on library design; screening and localization
    classification.
  summary: The atlas screened C-terminal GFP constructs expressed from natural yeast
    promoters. Fluorescence alone cannot locate the GTP cyclohydrolase reaction.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-model-conversion
  kind: database
  reference: gomodel:YeastPathways_PWY-6147
  locator: Noctua JSON archive member YeastPathways_PWY-6147.json, zero-based facts
    3, 5 and 20, typed individuals and evidence instances.
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: One computationally sourced handoff and two controller assertions derive
    from SGD_PWY:PWY-6147, GO_REF:0000123 and ECO:0000245. Each controller has the
    generic PR:000000001 type. Their model identifiers do not enumerate distinct physiological
    proteins.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sgd-phosphatase-holes
  kind: database
  reference: SGD, PWY-6147 pathway holes
  locator: Current Pathway Holes report, consecutive rows for dihydroneopterin 3′-triphosphate
    pyrophosphohydrolase and dihydroneopterin 3′-phosphate phosphatase.
  snapshot_sha256: 8f25aab25c4e60208c0c6018b970c9a587a671955184fb50f5ac42272975bd68
  support: supports
  summary: SGD lists both transformations as pathway holes under 6-hydroxymethyl-dihydropterin
    diphosphate biosynthesis I. The issuer describes pathway holes as reactions inferred
    to occur without an identified enzyme.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-fol1-schematic
  kind: primary_source
  reference: PMID:15169867
  locator: Original Güldener et al. Figure 1. First phosphate-removal arrow between
    triphosphorylated and free 7,8-dihydroneopterin, labeled Pase with a boxed question
    mark. Legend in the original article.
  snapshot_sha256: 6dd98dba9208ce5bc87f8682e4a227aa90357bd0a8f42d690b8d65c49a201739
  support: supports
  summary: A single schematic arrow spans the entire interval. Its caption allows
    one or more phosphatases and suggests PHO8. The figure provides neither intermediate
    measurements nor catalytic stoichiometry.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-fol1-downstream-assay
  kind: primary_source
  reference: PMID:15169867
  locator: Materials and Methods, Assay of 7,8-Dihydroneopterin Aldolase. Table 3
    DHNA column, three Saccharomyces rows, units and detection-limit footnote. Figure
    1 legend.
  snapshot_sha256: 5303b1a517fdf4b6fa0e80173641c7a9d97e30c338b9009b661c8f8dac1267a8
  support: supports
  summary: With 100 μM purchased free 7,8-dihydro-D-neopterin, extract activities
    were 6.0 ± 1 for CEN.PK2-1C, below 1.0 for YUG1 fol1Δ and 61.7 ± 20 for YUG3 FOL1
    overexpression in nmol per mg protein per hour. HPLC detected the oxidized hydroxymethylpterin
    derivative. The assay bypassed release of the free substrate from its phosphates.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pterin-directional-rhea
  kind: database
  reference: RHEA:25302 and RHEA:25306
  locator: Rhea RDF, oriented RHEA:25303 and RHEA:25308. The monophosphate species
    CHEBI:58762 cancels when the two native reactions are added.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The formal net equation consumes two waters and dihydroneopterin triphosphate(4−)
    and produces free dihydroneopterin, one diphosphate(3−), one hydrogenphosphate
    and one proton. Rhea supplies reaction chemistry independent of the yeast pathway
    assignment.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pterin-bigg-net
  kind: database
  reference: BiGG:AKP1 in iMM904
  locator: Model-specific BiGG API, signed metabolites[].stoichiometry, results[0].reaction_string,
    gene_reaction_rule and genes.
  snapshot_sha256: cd48cfae46b2219672a794693158471f983e6e9a016ff6e49a6f19dcd0d8818b
  support: supports
  summary: The iMM904 reaction uses three waters and yields three orthophosphates,
    two protons and free dihydroneopterin. It attaches PHO8 to the lumped conversion.
    The formal phosphate products differ from the native split model by diphosphate
    hydrolysis. The gene rule supplies reconstruction provenance.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fol2-to-anonymous-hydrolase
  kind: database
  reference: gomodel:YeastPathways_PWY-6147
  locator: NOCTUA YeastPathways_PWY-6147.json, zero-based facts 4, 5 and 22, with
    endpoint types in individuals 19 and 21.
  snapshot_sha256: a62f1d63d3fee78025af07c36718a06a4e6cb4244fb0718a5d688923e2925de9
  support: supports
  summary: The modeled cyclohydrolase supplies the first anonymous phosphate-removal
    activity. The downstream Fol1 aldolase consumes free dihydroneopterin.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-fol1-coordinate-magnesium
  kind: primary_source
  reference: PMID:15826662
  locator: Associated deposited structure 2BMB, chain A DBREF and HETATM records;
    PDBe nonpolymer ligand inventory, author residues 1865 and 1866.
  summary: The recombinant HPPK–DHPS fragment spans yeast Fol1 residues 337–864. The
    two deposited ligands are pterin-6-yl-methyl-monophosphate. The coordinates contain
    water and no modeled magnesium. They do not determine metal occupancy on native
    Fol1.
  snapshot_sha256: 2f3933ea6617d7bb16030d0a7eaf412aa61e9a950d1fbf2a24c7d2dd5b3d2c74
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The two anonymous GO-CAM catalyst assignments, both proposed cytosolic
    activity locations and three handoffs are identified as predictions. All five
    source transformations and their formal material coefficients are preserved. The
    observations on Fol2 and Fol1 establish the flanking reactions.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - native
  - fol2-disruption-1996
  - fol2-fy1679-deposit
  - fol2-complementation-1999
  - fol2-pterin-rescue
  - huh-fol2-record
  - huh-strain-construct
  - loqate-experiment
  - loqate-construct
  - yeast-model-conversion
  - sgd-phosphatase-holes
  - yeast-fol1-schematic
  - yeast-fol1-downstream-assay
  - pterin-directional-rhea
  - pterin-bigg-net
  - fol2-to-anonymous-hydrolase
  - yeast-fol1-coordinate-magnesium
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The seven machine-readable prediction labels identify which organism-specific
    mechanistic claims are reconstructed. Direct Fol2 genetic activity and the Fol1
    experiment with free dihydroneopterin retain their primary evidence and their
    existing knowledge level. The SGD pathway-hole report, converted GO-CAM facts,
    two oriented Rhea equations and BiGG iMM904 differ in what they establish. The
    original Figure 1 and Table 3 locate the transition from proposed phosphate removal
    to measured downstream substrate use. GO-CAM fact 4 gives the order. Facts 22
    and 5 identify the upstream Fol2 assignment and the anonymous receiving protein.
    The P53848 magnesium assignment is transferred from the E. coli FolP protein.
    The deposited yeast HPPK–DHPS fragment shows two pterin monophosphate ligands
    and no modeled magnesium.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - native
  - fol2-disruption-1996
  - fol2-fy1679-deposit
  - fol2-complementation-1999
  - fol2-pterin-rescue
  - huh-fol2-record
  - huh-strain-construct
  - loqate-experiment
  - loqate-construct
  - yeast-model-conversion
  - sgd-phosphatase-holes
  - yeast-fol1-schematic
  - yeast-fol1-downstream-assay
  - pterin-directional-rhea
  - pterin-bigg-net
  - fol2-to-anonymous-hydrolase
  - yeast-fol1-coordinate-magnesium
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: 'Carry forward phosphatase-catalysts as open: the prediction tags represent
    the evidential boundary without closing the missing core mechanism. The curation
    action still requires an organism-scoped measurement distinguishing the phosphorylated
    substrates, phosphate-release products and possible catalyst count.'
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - native
  - fol2-disruption-1996
  - fol2-fy1679-deposit
  - fol2-complementation-1999
  - fol2-pterin-rescue
  - huh-fol2-record
  - huh-strain-construct
  - loqate-experiment
  - loqate-construct
  - yeast-model-conversion
  - sgd-phosphatase-holes
  - yeast-fol1-schematic
  - yeast-fol1-downstream-assay
  - pterin-directional-rhea
  - pterin-bigg-net
  - fol2-to-anonymous-hydrolase
  - yeast-fol1-coordinate-magnesium
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - projection
findings:
- finding_id: phosphatase-catalysts
  issue_key: pterin-diphosphate-yeast-20261212-phosphatase-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The yeast phosphate-removal sequence and its physiological catalyst assignment
    remain unresolved
  description: The GO-CAM predicts two anonymous enzymes, cytosolic locations and
    a monophosphate-mediated sequence. Güldener et al. depicted one unresolved interval
    and assayed an upstream-dephosphorylated substrate for Fol1. The separate iMM904
    model assigns PHO8 to a net release of three Pi. These sources do not identify
    the native yeast catalysts, their number, the physiological phosphate products
    or reaction order.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  field_paths:
  - mechanistic_edges[id=edge-004]
  - mechanistic_edges[id=edge-006]
  - mechanistic_edges[id=edge-021]
  - mechanistic_edges[id=edge-035]
  - mechanistic_edges[id=edge-040]
  evidence_ids:
  - native
  - predecessor
  - yeast-model-conversion
  - sgd-phosphatase-holes
  - yeast-fol1-schematic
  - yeast-fol1-downstream-assay
  - pterin-directional-rhea
  - pterin-bigg-net
  normalization_reason: The organism-specific inferred assignments are now labeled
    predictions. The unresolved conversion remains internal to the selected route.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T202311Z-pterin-diphosphate-yeast-causal-graph
    finding_id: phosphatase-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-fol2-evidence
    finding_id: phosphatase-catalysts
  disposition_reason: Converted assertions and model equations support a source-scoped
    formal route. Neither matched organism-specific primary source measures native
    phosphate products or identifies the responsible catalyst. The downstream assay
    establishes the receiving material and product readout only.
actions:
- action_id: resolve-phosphatase-catalysts
  description: Seek organism-scoped measurements starting from the phosphorylated
    pterin and distinguishing the free product, monophosphate and phosphate-release
    products. Evaluate catalyst or spontaneous interpretations using appropriately
    controlled yeast preparations. Preserve unresolved catalyst count and sequence
    until those claims have empirical support.
  finding_ids:
  - phosphatase-catalysts
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact original-source evidence and preserve organism, chemical and construct
    scope.
  - Save supported changes through native history and a successor scientific assessment;
    do not infer source absence from failed retrieval.
limitations:
- The 1996 and 1999 primary evidence inspected for knockout and rescue comes from
  the complete author abstracts. The FY1679 accession documents the cloned genomic
  sequence. It does not establish which strain supplied the knockout cells.
- The 2007 971/6a fol2:HIS3 rescue experiment measures growth after alternative pterin
  supply. It does not identify the protein responsible for a salvage reaction or either
  model phosphatase.
- The 2003 ATCC 201388 study scored cytoplasm and nucleus for the chromosomal Fol2-GFP
  fusion. The separate LoQAtE study scored cytosol in its own backgrounds. The observations
  locate tagged protein, while upstream reaction compartments in the model remain
  computational.
- The measured Fol1 reaction used a free, purchased substrate in extracts. It does
  not establish endogenous production, transfer to Fol1, a hydrolytic compartment
  or a physiological phosphate-product spectrum.
- No yeast measurement in the reviewed material establishes the reduced monophosphate,
  the order of release, the number of proteins, spontaneous hydrolysis, or a substrate-specific
  PHO8 or GET3 assignment. A single pathway arrow or lumped net reaction leaves all
  of these questions open.
- The earlier uncertainty about Fol1 activity compartments, mitochondrial membrane
  side and transport persists.
- Yeast Fol1 magnesium occupancy and any module-specific metal requirement remain
  unresolved. Absence of a metal in 2BMB does not exclude activity with magnesium.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T184330Z-yeast-fol2-evidence
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
