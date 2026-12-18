# Scientific successor review of inosine-5'-phosphate biosynthesis II

- Review: 20261218T112621Z-yeast-imp-downstream-activities
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T11:26:14.991885Z
- Finished UTC: 2026-12-18T11:26:21.790853Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast Ade1, Ade13, Ade16 and Ade17 support four steps from CAIR to IMP. The two terminal activities have separate purified enzyme measurements. The role of Ade13 rests on annotation and cellular metabolite evidence. The prior bacterial gap remains open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 20a177d263f1bd5ffc66de9f7e24ea7ffd8b4f0c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6124 | data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml | maintained | inosine-5'-phosphate biosynthesis II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/kgx | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6124 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-6124 | 8448 passed, 3 skipped, 22 warnings in 7209.77s (2:00:09) |
| git diff --check | passed | True | MetaCyc:PWY-6124 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-6124.

Yeast Ade1, Ade13, Ade16 and Ade17 support four steps from CAIR to IMP. The two terminal activities have separate purified enzyme measurements. The role of Ade13 rests on annotation and cellular metabolite evidence. The prior bacterial gap remains open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-6124.

The gene and enzyme studies support yeast SAICAR formation. AIR and AICAR inhibit the purified activity. Cellular comparisons support Ade13 involvement. The protein preparations support both terminal reactions and yeast microscopy supports cytosolic localization. The graph distinguishes the forward and reverse observations, the folate mixture and the Rhea species, and the different gene expression constructs. The S288C protein assignments do not imply all preparations were from that background.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-6124.

Retain the unresolved organism-specific finding. The yeast studies establish a microbial eukaryotic example downstream of CAIR. They cannot resolve the original bacterial assignment or establish the same entry mechanism in yeast.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-6124.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### bacterial-downstream-evidence-gap: Yeast downstream evidence leaves the earlier organism-specific gap open

major / open / confirmed; issue key: imp-20261211-treponema-downstream-scope.

The source explicitly lists yeast. The new measurements support all four downstream reaction assignments in yeast to different degrees. Yeast evidence cannot establish these activities or complete pathway flux in the bacterial example. The original unresolved finding remains open.

## Recommended Actions And Acceptance Checks

### verify-bacterial-downstream-route

Keep the unresolved organism-specific assignment explicit. Require matching evidence before changing the original finding. Keep the yeast observations separate.

- Distinguish exact Treponema strain/protein evidence from generic reaction classes and eukaryotic native source taxonomy.
- Inspect primary methods and source identity for any claimed downstream enzyme or pathway-level evidence.
- Reassess native graph, regenerate projections, pass required checks and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 47 top-level edges and 32 references. Yeast assessments cover four downstream reactions beginning with CAIR consumption. They do not establish the same entry reaction in yeast. |
| predecessor | reviews/structured/20261214T120535Z-imp-pure-primary-supplement-evidence-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the unresolved organism-specific finding. The yeast studies establish a microbial eukaryotic example downstream of CAIR. They cannot resolve the original bacterial assignment or establish the same entry mechanism in yeast. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-6124; .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-and-putida-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The gene and enzyme studies support yeast SAICAR formation. AIR and AICAR inhibit the purified activity. Cellular comparisons support Ade13 involvement. The protein preparations support both terminal reactions and yeast microscopy supports cytosolic localization. |
| yeast-scope | MetaCyc:PWY-6124; MetaCyc 22.5 native pathway, species TAX-4932, range and ADE16/ADE17 discussion. | supports | The source names Saccharomyces cerevisiae and both bifunctional enzymes. It defines a shared route downstream of CAIR. Its species list alone cannot establish the yeast carboxylation mechanism. |
| ade2-annotation | UniProtKB:P21264; UniProtKB 2026_04, results[4], comments[0] and [3] and cross-references 56, 60 and 62. | supports | The reaction annotation is RHEA:10792 without an experimental code. The same entry has ATP-grasp, PurK and class I PurE signatures. The reaction annotation alone cannot distinguish the two routes. |
| ade2-abstract | https://ipae.uran.ru/sites/default/files/publications/ipae/1384_2000_ModernProblemsRadiobiologyRadioecologyEvolution.pdf#page=84; Tribunskih and Alenin (2000), printed p. 83, original proceedings PDF page 84, central paragraph. | supports | The authors report an ATP- and bicarbonate-dependent yeast K domain and identify its product as N⁵-carboxy-AIR. They infer a PurE-like C-terminal activity. This abstract supplies no detailed data table. No single-step carboxylation is assigned to yeast. |
| ade1-reference | UniProtKB:P27616; UniProtKB 2026_04, results[2], YAR015W, 306 residues, comments[0] and [1]. | supports | The gene product is mapped to RHEA:22628. The catalytic annotation cites the gene paper with ECO:0000269. The two sources are related. |
| ade1-expression | PMID:1756975; Indexed abstract in the MED reply, result[2], coding sequence and expression. | supports | The complemented ADE1 gene encodes 306 residues. Expression under the PHO5 promoter produced yeast SAICAR synthetase. This source supports identity and expression. It does not provide the constants used here. |
| saicar-enzyme | PMID:2684279; Indexed abstract in the substrate study collection, result[1], sentences 2–4. | supports | The purified yeast preparation gave separate CAIR, ATP and aspartic acid constants. AIR and AICAR were competitive inhibitors. The abstract leaves the source strain, inhibition constants and cellular effect unspecified. |
| saicar-analogues | PMID:1420588; Indexed abstract in the substrate study collection, result[0], analogue results. | supports | Activity with a deoxy substrate and aspartate analogues is distinct from any proposed use of malate in cells. The record retains the canonical substrates. |
| ade13-reference | UniProtKB:Q05911; UniProtKB 2026_04, results[3], YLR359W, comments[0], [1] and [3]. | supports | Separate catalytic annotations identify adenylosuccinate cleavage and SAICAR cleavage. The assignment for SAICAR lacks a reaction-specific experimental code. Its protein edge uses enables. |
| ade13-pools | PMID:19528318; Figs. 1A and 2A–C, pp. 1400–1401 and chromatography on p. 1405. | supports | Four ade13 alleles gave increasing SAICAR pools while AICAR was undetectable. The combined blocks and histidine branch complicate any flux interpretation. The measurements support involvement of Ade13 without isolating its forward turnover. |
| ade13-reverse | PMID:30478173; Figs. 1A–C and 2B–F, pp. 806–807. | supports | Douillet et al. label these nucleotides ZMP and SZMP. Loss of ADE13 prevented detectable SZMP after riboside feeding. Loss of FUM1 increased fumarate and SZMP while lowering ZMP. These are reverse-direction comparisons in a distinct genetic background. |
| ade16-reference | UniProtKB:P54113; UniProtKB 2026_04, results[0], YLR028C, comments[1], [2] and [8]. | supports | The 591-residue S288C protein has both catalytic annotations. Both assignments and its cytosolic annotation cite the same 2000 article. |
| ade17-reference | UniProtKB:P38009; UniProtKB 2026_04, results[1], YMR120C, comments[1], [2], [8] and [9]. | supports | The 592-residue S288C protein has both catalytic annotations and the cytosolic and adenine response annotations. These describe different kinds of evidence from the 2000 paper. |
| isozyme-disruption | PMID:9143321; Indexed abstract in the MED reply, result[1], lengths and disruption phenotype. | supports | Either gene supported growth without adenine. The double disruptant lacked detectable IMP production in the assay. The 1997 paper proposed the cyclohydrolase function. |
| terminal-assays | PMID:10877846; Materials, p. 20920. Fig. 1 and Enzyme Assays, p. 20921. Fig. 2 and Results, p. 20923. Table III, p. 20924. | supports | The 2000 study separates formyl transfer and IMP formation from FAICAR. The 298 nm assay used mixed (6R,6S) donor. The 248 nm assay established cyclization for both proteins. Table III and the text reverse their numerical rate assignments. |
| terminal-preparations | PMID:10877846; Table I and Figs. 2–3, pp. 20922–20924. | supports | His fusions from DAY4 sequences were purified from heterologous expression. GroEL and GroES coexpression applied to Ade16. Cross-linking supports homodimers in the preparations. Yeast complementation was separate. |
| terminal-localization | PMID:10877846; Table I and Figs. 5–8, pp. 20922 and 20925–20926. Results on p. 20924. | supports | Use the .1 strain suffix for the coupled fraction assays. ATY4 and ATY5 contained the c-Myc constructs for microscopy and immunoblotting. Adenine reduced tagged Ade17 abundance. The assays do not establish inhibition of enzyme activity by adenine. |

## Limits And Additional Notes

- This is an agent self-review. It carries no independent or human approval.
- The yeast evidence starts at CAIR consumption. The conference abstract on yeast Ade2 is a scope check. It does not supply detailed measurements for both domains.
- The indexed SAICAR synthetase abstracts describe distinct preparations. In vitro competitive inhibition does not establish regulation in living yeast. The Ade13 studies measure metabolite pools in cells. They do not directly quantify forward cleavage by purified enzyme.
- The mixed folate preparation does not establish the exclusive physiological stereoisomer or chain length. Table III and the Results disagree about which purified isozyme gave each cyclohydrolase rate.
- S288C identifiers represent gene products. The gene expression, activity, fractionation, microscopy and mutant studies used different strains and constructs. No complete strain-specific flux or interspecies transfer of evidence is implied.
- The yeast results use different genetic backgrounds. Protein identifiers alone cannot establish the provenance of every preparation.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T112621Z-yeast-imp-downstream-activities
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of inosine-5'-phosphate biosynthesis II
started_at: '2026-12-18T11:26:14.991885Z'
finished_at: '2026-12-18T11:26:21.790853Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: Yeast Ade1, Ade13, Ade16 and Ade17 support four steps from CAIR to IMP. The
  two terminal activities have separate purified enzyme measurements. The role of
  Ade13 rests on annotation and cellular metabolite evidence. The prior bacterial
  gap remains open.
source:
  git_revision: 20a177d263f1bd5ffc66de9f7e24ea7ffd8b4f0c
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1b6c475515b490d015093509f9ffa311fc52b427a0bfe7ddab5ac8705c9eaf69
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bd41ecbd195143d3960e11d95c8009ce35f54eba09aed7656cb0f85dd4764890
    role: context
  - path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    sha256: 6b57e70dd6a1a84161b51ba488389a673bc16e722fbc8fcf6f05403b328b45f2
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-and-putida-application.json
    sha256: df425ceed74ac4509cb6a15bfda7fbc1ffad543f048a7fa94004bafb54257d5f
    role: context
  - path: reviews/structured/20261214T120535Z-imp-pure-primary-supplement-evidence-followup/review.yaml
    sha256: 1e8ba3ef705fa08a5eb11cfc8edf2061859ea91a7909d56fc52f8b9044c5415c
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
- target_id: MetaCyc:PWY-6124
  path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
  label: inosine-5'-phosphate biosynthesis II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6124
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
  - MetaCyc:PWY-6124
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7209.77s (2:00:09)
  target_ids:
  - MetaCyc:PWY-6124
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6124
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: supports
  snapshot_sha256: 6b57e70dd6a1a84161b51ba488389a673bc16e722fbc8fcf6f05403b328b45f2
  summary: The record has 47 top-level edges and 32 references. Yeast assessments
    cover four downstream reactions beginning with CAIR consumption. They do not establish
    the same entry reaction in yeast.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T120535Z-imp-pure-primary-supplement-evidence-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: context_only
  snapshot_sha256: 1e8ba3ef705fa08a5eb11cfc8edf2061859ea91a7909d56fc52f8b9044c5415c
  summary: Retain the unresolved organism-specific finding. The yeast studies establish
    a microbial eukaryotic example downstream of CAIR. They cannot resolve the original
    bacterial assignment or establish the same entry mechanism in yeast.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-6124
  locator: .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-output-checks.json
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-and-putida-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: supports
  snapshot_sha256: df425ceed74ac4509cb6a15bfda7fbc1ffad543f048a7fa94004bafb54257d5f
  summary: The gene and enzyme studies support yeast SAICAR formation. AIR and AICAR
    inhibit the purified activity. Cellular comparisons support Ade13 involvement.
    The protein preparations support both terminal reactions and yeast microscopy
    supports cytosolic localization.
- evidence_id: yeast-scope
  kind: database
  reference: MetaCyc:PWY-6124
  locator: MetaCyc 22.5 native pathway, species TAX-4932, range and ADE16/ADE17 discussion.
  snapshot_sha256: 969176738687da57e6302f686b8e791bc28f3d82e47e77c8815011fcd1b2c322
  support: supports
  summary: The source names Saccharomyces cerevisiae and both bifunctional enzymes.
    It defines a shared route downstream of CAIR. Its species list alone cannot establish
    the yeast carboxylation mechanism.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade2-annotation
  kind: database
  reference: UniProtKB:P21264
  locator: UniProtKB 2026_04, results[4], comments[0] and [3] and cross-references
    56, 60 and 62.
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: The reaction annotation is RHEA:10792 without an experimental code. The
    same entry has ATP-grasp, PurK and class I PurE signatures. The reaction annotation
    alone cannot distinguish the two routes.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade2-abstract
  kind: primary_source
  reference: https://ipae.uran.ru/sites/default/files/publications/ipae/1384_2000_ModernProblemsRadiobiologyRadioecologyEvolution.pdf#page=84
  locator: Tribunskih and Alenin (2000), printed p. 83, original proceedings PDF page
    84, central paragraph.
  snapshot_sha256: c553b5fc339c0617e2e56d25a1583db460df146e777c705cb11c9035807cfca9
  support: supports
  summary: The authors report an ATP- and bicarbonate-dependent yeast K domain and
    identify its product as N⁵-carboxy-AIR. They infer a PurE-like C-terminal activity.
    This abstract supplies no detailed data table. No single-step carboxylation is
    assigned to yeast.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade1-reference
  kind: database
  reference: UniProtKB:P27616
  locator: UniProtKB 2026_04, results[2], YAR015W, 306 residues, comments[0] and [1].
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: The gene product is mapped to RHEA:22628. The catalytic annotation cites
    the gene paper with ECO:0000269. The two sources are related.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade1-expression
  kind: primary_source
  reference: PMID:1756975
  locator: Indexed abstract in the MED reply, result[2], coding sequence and expression.
  snapshot_sha256: 53d8ab2bf8dcc33d95e13f84a5fe5c304de4a8824c990a418e5f125a2812ad5a
  support: supports
  summary: The complemented ADE1 gene encodes 306 residues. Expression under the PHO5
    promoter produced yeast SAICAR synthetase. This source supports identity and expression.
    It does not provide the constants used here.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: saicar-enzyme
  kind: primary_source
  reference: PMID:2684279
  locator: Indexed abstract in the substrate study collection, result[1], sentences
    2–4.
  snapshot_sha256: b9c5fb827abf28f91644f4110448bdd57de0de1fb7df4a796bc2a2a795789078
  support: supports
  summary: The purified yeast preparation gave separate CAIR, ATP and aspartic acid
    constants. AIR and AICAR were competitive inhibitors. The abstract leaves the
    source strain, inhibition constants and cellular effect unspecified.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: saicar-analogues
  kind: primary_source
  reference: PMID:1420588
  locator: Indexed abstract in the substrate study collection, result[0], analogue
    results.
  snapshot_sha256: b9c5fb827abf28f91644f4110448bdd57de0de1fb7df4a796bc2a2a795789078
  support: supports
  summary: Activity with a deoxy substrate and aspartate analogues is distinct from
    any proposed use of malate in cells. The record retains the canonical substrates.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade13-reference
  kind: database
  reference: UniProtKB:Q05911
  locator: UniProtKB 2026_04, results[3], YLR359W, comments[0], [1] and [3].
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: Separate catalytic annotations identify adenylosuccinate cleavage and SAICAR
    cleavage. The assignment for SAICAR lacks a reaction-specific experimental code.
    Its protein edge uses enables.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade13-pools
  kind: primary_source
  reference: PMID:19528318
  locator: Figs. 1A and 2A–C, pp. 1400–1401 and chromatography on p. 1405.
  snapshot_sha256: dcf96bd5c93d5417e2c3b580d5fb4df87383515e0468792ae7467403946e9744
  support: supports
  summary: Four ade13 alleles gave increasing SAICAR pools while AICAR was undetectable.
    The combined blocks and histidine branch complicate any flux interpretation. The
    measurements support involvement of Ade13 without isolating its forward turnover.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade13-reverse
  kind: primary_source
  reference: PMID:30478173
  locator: Figs. 1A–C and 2B–F, pp. 806–807.
  snapshot_sha256: 3876ba9a93d8fff6ea600695a9282c11c9115c727e865792d5ce55c85435b02b
  support: supports
  summary: Douillet et al. label these nucleotides ZMP and SZMP. Loss of ADE13 prevented
    detectable SZMP after riboside feeding. Loss of FUM1 increased fumarate and SZMP
    while lowering ZMP. These are reverse-direction comparisons in a distinct genetic
    background.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade16-reference
  kind: database
  reference: UniProtKB:P54113
  locator: UniProtKB 2026_04, results[0], YLR028C, comments[1], [2] and [8].
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: The 591-residue S288C protein has both catalytic annotations. Both assignments
    and its cytosolic annotation cite the same 2000 article.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: ade17-reference
  kind: database
  reference: UniProtKB:P38009
  locator: UniProtKB 2026_04, results[1], YMR120C, comments[1], [2], [8] and [9].
  snapshot_sha256: f652f5f1598ff9e2e1d436600f507adc4d36c939701cc364f46f725367313ab9
  support: supports
  summary: The 592-residue S288C protein has both catalytic annotations and the cytosolic
    and adenine response annotations. These describe different kinds of evidence from
    the 2000 paper.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: isozyme-disruption
  kind: primary_source
  reference: PMID:9143321
  locator: Indexed abstract in the MED reply, result[1], lengths and disruption phenotype.
  snapshot_sha256: 53d8ab2bf8dcc33d95e13f84a5fe5c304de4a8824c990a418e5f125a2812ad5a
  support: supports
  summary: Either gene supported growth without adenine. The double disruptant lacked
    detectable IMP production in the assay. The 1997 paper proposed the cyclohydrolase
    function.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: terminal-assays
  kind: primary_source
  reference: PMID:10877846
  locator: Materials, p. 20920. Fig. 1 and Enzyme Assays, p. 20921. Fig. 2 and Results,
    p. 20923. Table III, p. 20924.
  snapshot_sha256: 09b40c81288c9cb13b8673aa34c95ef735efd8193bf716a074ce7194397ad0cd
  support: supports
  summary: The 2000 study separates formyl transfer and IMP formation from FAICAR.
    The 298 nm assay used mixed (6R,6S) donor. The 248 nm assay established cyclization
    for both proteins. Table III and the text reverse their numerical rate assignments.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: terminal-preparations
  kind: primary_source
  reference: PMID:10877846
  locator: Table I and Figs. 2–3, pp. 20922–20924.
  snapshot_sha256: 09b40c81288c9cb13b8673aa34c95ef735efd8193bf716a074ce7194397ad0cd
  support: supports
  summary: His fusions from DAY4 sequences were purified from heterologous expression.
    GroEL and GroES coexpression applied to Ade16. Cross-linking supports homodimers
    in the preparations. Yeast complementation was separate.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: terminal-localization
  kind: primary_source
  reference: PMID:10877846
  locator: Table I and Figs. 5–8, pp. 20922 and 20925–20926. Results on p. 20924.
  snapshot_sha256: 09b40c81288c9cb13b8673aa34c95ef735efd8193bf716a074ce7194397ad0cd
  support: supports
  summary: Use the .1 strain suffix for the coupled fraction assays. ATY4 and ATY5
    contained the c-Myc constructs for microscopy and immunoblotting. Adenine reduced
    tagged Ade17 abundance. The assays do not establish inhibition of enzyme activity
    by adenine.
  accessed_at: '2026-12-18T11:26:21.790853Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast Ade1, Ade13, Ade16 and Ade17 support four steps from CAIR to IMP.
    The two terminal activities have separate purified enzyme measurements. The role
    of Ade13 rests on annotation and cellular metabolite evidence. The prior bacterial
    gap remains open.
  target_ids:
  - MetaCyc:PWY-6124
  evidence_ids:
  - native
  - yeast-scope
  - ade2-annotation
  - ade2-abstract
  - ade1-reference
  - ade1-expression
  - saicar-enzyme
  - saicar-analogues
  - ade13-reference
  - ade13-pools
  - ade13-reverse
  - ade16-reference
  - ade17-reference
  - isozyme-disruption
  - terminal-assays
  - terminal-preparations
  - terminal-localization
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The gene and enzyme studies support yeast SAICAR formation. AIR and AICAR
    inhibit the purified activity. Cellular comparisons support Ade13 involvement.
    The protein preparations support both terminal reactions and yeast microscopy
    supports cytosolic localization. The graph distinguishes the forward and reverse
    observations, the folate mixture and the Rhea species, and the different gene
    expression constructs. The S288C protein assignments do not imply all preparations
    were from that background.
  target_ids:
  - MetaCyc:PWY-6124
  evidence_ids:
  - native
  - yeast-scope
  - ade2-annotation
  - ade2-abstract
  - ade1-reference
  - ade1-expression
  - saicar-enzyme
  - saicar-analogues
  - ade13-reference
  - ade13-pools
  - ade13-reverse
  - ade16-reference
  - ade17-reference
  - isozyme-disruption
  - terminal-assays
  - terminal-preparations
  - terminal-localization
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the unresolved organism-specific finding. The yeast studies establish
    a microbial eukaryotic example downstream of CAIR. They cannot resolve the original
    bacterial assignment or establish the same entry mechanism in yeast.
  target_ids:
  - MetaCyc:PWY-6124
  evidence_ids:
  - native
  - yeast-scope
  - ade2-annotation
  - ade2-abstract
  - ade1-reference
  - ade1-expression
  - saicar-enzyme
  - saicar-analogues
  - ade13-reference
  - ade13-pools
  - ade13-reverse
  - ade16-reference
  - ade17-reference
  - isozyme-disruption
  - terminal-assays
  - terminal-preparations
  - terminal-localization
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:PWY-6124
  evidence_ids:
  - projection
findings:
- finding_id: bacterial-downstream-evidence-gap
  issue_key: imp-20261211-treponema-downstream-scope
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Yeast downstream evidence leaves the earlier organism-specific gap open
  description: The source explicitly lists yeast. The new measurements support all
    four downstream reaction assignments in yeast to different degrees. Yeast evidence
    cannot establish these activities or complete pathway flux in the bacterial example.
    The original unresolved finding remains open.
  target_ids:
  - MetaCyc:PWY-6124
  field_paths:
  - taxa
  - mechanistic_edges
  evidence_ids:
  - native
  - predecessor
  - source-bindings
  - yeast-scope
  - ade2-annotation
  - ade2-abstract
  - ade1-reference
  - ade1-expression
  - saicar-enzyme
  - saicar-analogues
  - ade13-reference
  - ade13-pools
  - ade13-reverse
  - ade16-reference
  - ade17-reference
  - isozyme-disruption
  - terminal-assays
  - terminal-preparations
  - terminal-localization
  normalization_reason: A directly verified first enzyme and formally valid pathway
    chemistry do not complete the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261211T231435Z-imp-bacteria-ii-causal-graph
    finding_id: bacterial-downstream-evidence-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T043718Z-imp-entry-evidence-evidence-followup
    finding_id: bacterial-downstream-evidence-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-imp-pure-primary-supplement-evidence-followup
    finding_id: bacterial-downstream-evidence-gap
actions:
- action_id: verify-bacterial-downstream-route
  description: Keep the unresolved organism-specific assignment explicit. Require
    matching evidence before changing the original finding. Keep the yeast observations
    separate.
  finding_ids:
  - bacterial-downstream-evidence-gap
  target_ids:
  - MetaCyc:PWY-6124
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish exact Treponema strain/protein evidence from generic reaction classes
    and eukaryotic native source taxonomy.
  - Inspect primary methods and source identity for any claimed downstream enzyme
    or pathway-level evidence.
  - Reassess native graph, regenerate projections, pass required checks and save a
    successor scientific review.
limitations:
- This is an agent self-review. It carries no independent or human approval.
- The yeast evidence starts at CAIR consumption. The conference abstract on yeast
  Ade2 is a scope check. It does not supply detailed measurements for both domains.
- The indexed SAICAR synthetase abstracts describe distinct preparations. In vitro
  competitive inhibition does not establish regulation in living yeast. The Ade13
  studies measure metabolite pools in cells. They do not directly quantify forward
  cleavage by purified enzyme.
- The mixed folate preparation does not establish the exclusive physiological stereoisomer
  or chain length. Table III and the Results disagree about which purified isozyme
  gave each cyclohydrolase rate.
- S288C identifiers represent gene products. The gene expression, activity, fractionation,
  microscopy and mutant studies used different strains and constructs. No complete
  strain-specific flux or interspecies transfer of evidence is implied.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T120535Z-imp-pure-primary-supplement-evidence-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The yeast results use different genetic backgrounds. Protein identifiers alone cannot
  establish the provenance of every preparation.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
