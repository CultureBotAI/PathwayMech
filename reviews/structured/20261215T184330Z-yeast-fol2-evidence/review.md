# Scientific successor review of 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I

- Review: 20261215T184330Z-yeast-fol2-evidence
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T18:43:15.650707Z
- Finished UTC: 2026-12-15T18:43:30.030763Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Gene disruption, sequence identity, heterologous complementation and pterin salvage support the yeast Fol2 entry reaction. The graph distinguishes the two localization datasets and the different strains and source categories. Both intermediate phosphatase catalysts remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8d16bfe68a3c27297fe81cd5b11a8676d5192330.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-6147 | data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml | maintained | 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-6147 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-6147 | 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-6147 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-6147.

Gene disruption, sequence identity, heterologous complementation and pterin salvage support the yeast Fol2 entry reaction. The graph distinguishes the two localization datasets and the different strains and source categories. Both intermediate phosphatase catalysts remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-6147.

The native controller edge carries primary evidence for gene-dependent activity loss, independent heterologous rescue and downstream metabolite rescue. Three construct-qualified protein location edges preserve the cytoplasm and nucleus classifications from Huh et al. and the cytosol assignment from LoQAtE. All 22 coefficients and five source reactions are retained. The FY1679 CDS and complete reviewed S288C sequence were compared residue by residue. Original Figure 7, the deposited Huh target row and microscopy crop, Huh GFP construction methods and the producer LoQAtE workbook row and methods were inspected. Source-specific strain, construct and readout limitations remain explicit.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY-6147.

Keep the predecessor’s major phosphatase-catalysts finding open. The new information constrains the upstream enzyme and its protein localization only. None of the experiments assigns either independent intervening hydrolysis.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-6147.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### phosphatase-catalysts: Two pterin phosphatase catalysts remain anonymous

major / open / confirmed; issue key: pterin-diphosphate-yeast-20261212-phosphatase-catalysts.

The first GTP-dependent reaction now has direct yeast FOL2 disruption and supporting rescue data. The intervening triphosphate pyrophosphohydrolase and monophosphate phosphatase remain anonymous in the model. Protein localization and pterin-dependent growth do not distinguish their physiological S288C catalysts.

## Recommended Actions And Acceptance Checks

### resolve-phosphatase-catalysts

Seek organism-specific primary experiments that identify the S288C catalyst for each intermediate pterin hydrolysis. Keep the two controllers anonymous while evidence concerns the initiating Fol2 reaction, downstream salvage or broad phosphatase activity.

- Inspect exact original-source evidence and preserve organism, chemical and construct scope.
- Save supported changes through native history and a successor scientific assessment; do not infer source absence from failed retrieval.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 44 top-level edges, 0 detailed contexts, and 19 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261213T202311Z-pterin-diphosphate-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the predecessor’s major phosphatase-catalysts finding open. The new information constrains the upstream enzyme and its protein localization only. None of the experiments assigns either independent intervening hydrolysis. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-6147; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The native controller edge carries primary evidence for gene-dependent activity loss, independent heterologous rescue and downstream metabolite rescue. Three construct-qualified protein location edges preserve the cytoplasm and nucleus classifications from Huh et al. and the cytosol assignment from LoQAtE. All 22 coefficients and five source reactions are retained. |
| fol2-disruption-1996 | PMID:8573145; Nardese et al., original author abstract in Europe PMC core result 0, gene replacement results. | supports | The yeast FOL2 knockout lost detectable specific enzymatic activity and showed recessive folinic-acid auxotrophy. The author abstract leaves the knockout parent unspecified. |
| fol2-fy1679-deposit | GenBank:X94314.1 and NCBIProtein:CAA63975.1; Original X94314.1 chromosome VII record, references and source/CDS features. | supports | The clone was from FY1679. Its 243-residue translation is identical to S288C P51601 and the CDS cross-references the model SGD locus. The clone background and the 1996 knockout parent are distinct provenance questions. |
| fol2-complementation-1999 | PMID:10049741; Mancini et al. NLM-deposited author abstract, wild-type E. coli and human complementation and folE-3x controls. | supports | Bacterial folE and human GTP cyclohydrolase I cDNA restored folate prototrophy. The bacterial triple-mutant allele did not complement. These are heterologous rescue data in yeast. |
| fol2-pterin-rescue | PMID:17220358; Original article, yeast genotypes in Materials and Methods, yeast Results and Figure 7. | supports | Compared with WT 971/6c, 971/6a fol2:HIS3 lost sustained growth without supplements. Downstream dihydropterins supported growth, and 6-hydroxymethylpterin was the only oxidized pterin to do so consistently. This whole-cell endpoint cannot identify downstream phosphatases. |
| huh-fol2-record | Huh et al., DOI 10.1038/nature02026, YGR267C original gene record; Yeast GFP Fusion Localization Database, initial and final assignments for cytoplasm and nucleus; empty colocalization row. | supports | The 2003 screen scored both cytoplasm and nucleus for FOL2-GFP. Both assigned positions link to the same microscopy crop. The site lists no independent RFP confirmation for this ORF. |
| huh-strain-construct | PMID:14562095; Complete original article pp. 690–691, GFP fusion collection construction and imaging methods. | supports | The genomic C-terminal GFP libraries were constructed in the ATCC 201388 parent. The different parent used for the red marker collection cannot be substituted for this GFP strain. |
| loqate-experiment | Breker et al. LoQAtE, PMID:24150937; Original summary workbook, Sheet1 row 949, header row 1 and columns F, K, P, U, V, AA. | supports | LoQAtE scored cytosol for tagged YGR267C in its control, three stress conditions and two genetic backgrounds. The control median intensity was 52.81. These measurements come from a different screen than the Huh cytoplasm/nucleus calls. |
| loqate-construct | DOI:10.1093/nar/gkt933; Original atlas paper p. D726 on library design; screening and localization classification. | supports | The atlas screened C-terminal GFP constructs expressed from natural yeast promoters. Fluorescence alone cannot locate the GTP cyclohydrolase reaction. |

## Limits And Additional Notes

- The 1996 and 1999 primary evidence inspected for knockout and rescue comes from the complete author abstracts. The FY1679 accession documents the cloned genomic sequence. It does not establish which strain supplied the knockout cells.
- The 2007 971/6a fol2:HIS3 rescue experiment measures growth after alternative pterin supply. It does not identify the protein responsible for a salvage reaction or either model phosphatase.
- The 2003 ATCC 201388 study scored cytoplasm and nucleus for the chromosomal Fol2-GFP fusion. The separate LoQAtE study scored cytosol in its own backgrounds. The observations locate tagged protein, while upstream reaction compartments in the model remain computational.
- The two native S288C phosphatase controllers remain anonymous. The existing uncertainty about the Fol1 catalytic compartments, mitochondrial membrane side and transport also persists.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T184330Z-yeast-fol2-evidence
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of 6-hydroxymethyl-dihydropterin diphosphate biosynthesis
  I
started_at: '2026-12-15T18:43:15.650707Z'
finished_at: '2026-12-15T18:43:30.030763Z'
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
summary: Gene disruption, sequence identity, heterologous complementation and pterin
  salvage support the yeast Fol2 entry reaction. The graph distinguishes the two localization
  datasets and the different strains and source categories. Both intermediate phosphatase
  catalysts remain unresolved.
source:
  git_revision: 8d16bfe68a3c27297fe81cd5b11a8676d5192330
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: c3b70421a052a02991122088f236e35bd4766cdbc5e3a7b6b7c0f6c5f81921d7
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    sha256: 84de0ce7fe192c7ebc1d88919ea0524b6624054eed08688512e38536fe58eb72
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
    sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
    role: context
  - path: reviews/structured/20261213T202311Z-pterin-diphosphate-yeast-causal-graph/review.yaml
    sha256: 6373c2e863219087998fdc7636b026825b524346d3d17ccd24b7503f33486875
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 6b405883e9f4acc68a659cc2f880510cf522294f664a2fcfe1d513af97851484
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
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
  summary: 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36)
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
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: 84de0ce7fe192c7ebc1d88919ea0524b6624054eed08688512e38536fe58eb72
  summary: The current native record has 44 top-level edges, 0 detailed contexts,
    and 19 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261213T202311Z-pterin-diphosphate-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: context_only
  snapshot_sha256: 6373c2e863219087998fdc7636b026825b524346d3d17ccd24b7503f33486875
  summary: Keep the predecessor’s major phosphatase-catalysts finding open. The new
    information constrains the upstream enzyme and its protein localization only.
    None of the experiments assigns either independent intervening hydrolysis.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-6147
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
  summary: The native controller edge carries primary evidence for gene-dependent
    activity loss, independent heterologous rescue and downstream metabolite rescue.
    Three construct-qualified protein location edges preserve the cytoplasm and nucleus
    classifications from Huh et al. and the cytosol assignment from LoQAtE. All 22
    coefficients and five source reactions are retained.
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
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: fol2-fy1679-deposit
  kind: database
  reference: GenBank:X94314.1 and NCBIProtein:CAA63975.1
  locator: Original X94314.1 chromosome VII record, references and source/CDS features.
  summary: The clone was from FY1679. Its 243-residue translation is identical to
    S288C P51601 and the CDS cross-references the model SGD locus. The clone background
    and the 1996 knockout parent are distinct provenance questions.
  snapshot_sha256: 3673f605861a55b3071c69b4d12f6b61e844aa4804c2101c31103aea1eed7bfb
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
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
  accessed_at: '2026-12-15T18:43:30.030763Z'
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
  accessed_at: '2026-12-15T18:43:30.030763Z'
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
  accessed_at: '2026-12-15T18:43:30.030763Z'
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
  accessed_at: '2026-12-15T18:43:30.030763Z'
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
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: loqate-construct
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Original atlas paper p. D726 on library design; screening and localization
    classification.
  summary: The atlas screened C-terminal GFP constructs expressed from natural yeast
    promoters. Fluorescence alone cannot locate the GTP cyclohydrolase reaction.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Gene disruption, sequence identity, heterologous complementation and pterin
    salvage support the yeast Fol2 entry reaction. The graph distinguishes the two
    localization datasets and the different strains and source categories. Both intermediate
    phosphatase catalysts remain unresolved.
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
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The native controller edge carries primary evidence for gene-dependent
    activity loss, independent heterologous rescue and downstream metabolite rescue.
    Three construct-qualified protein location edges preserve the cytoplasm and nucleus
    classifications from Huh et al. and the cytosol assignment from LoQAtE. All 22
    coefficients and five source reactions are retained. The FY1679 CDS and complete
    reviewed S288C sequence were compared residue by residue. Original Figure 7, the
    deposited Huh target row and microscopy crop, Huh GFP construction methods and
    the producer LoQAtE workbook row and methods were inspected. Source-specific strain,
    construct and readout limitations remain explicit.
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
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Keep the predecessor’s major phosphatase-catalysts finding open. The new
    information constrains the upstream enzyme and its protein localization only.
    None of the experiments assigns either independent intervening hydrolysis.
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
  title: Two pterin phosphatase catalysts remain anonymous
  description: The first GTP-dependent reaction now has direct yeast FOL2 disruption
    and supporting rescue data. The intervening triphosphate pyrophosphohydrolase
    and monophosphate phosphatase remain anonymous in the model. Protein localization
    and pterin-dependent growth do not distinguish their physiological S288C catalysts.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - predecessor
  - fol2-disruption-1996
  - fol2-pterin-rescue
  normalization_reason: Retain the historical major finding because the two requested
    substrate-specific hydrolysis assignments still lack physiological protein identities.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T202311Z-pterin-diphosphate-yeast-causal-graph
    finding_id: phosphatase-catalysts
actions:
- action_id: resolve-phosphatase-catalysts
  description: Seek organism-specific primary experiments that identify the S288C
    catalyst for each intermediate pterin hydrolysis. Keep the two controllers anonymous
    while evidence concerns the initiating Fol2 reaction, downstream salvage or broad
    phosphatase activity.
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
- The two native S288C phosphatase controllers remain anonymous. The existing uncertainty
  about the Fol1 catalytic compartments, mitochondrial membrane side and transport
  also persists.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T202311Z-pterin-diphosphate-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
