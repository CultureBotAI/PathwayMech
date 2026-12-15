# Scientific successor review of myo-inositol biosynthesis

- Review: 20261215T143113Z-inositol-yeast-source-stereochemistry
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Both substrate edges now cite the exact D-3 chemical reaction. The imported molecular-function class specifies D-1. The underlying YeastPathways records cite the same papers for the two paralogs. The INM1 dual-enantiomer observation supports that branch, while the duplicate activity retains formal hydrolysis with unassigned catalyst.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-2301 | data/pathways/myo-inositol-biosynthesis.yaml | maintained | myo-inositol biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-2301 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-2301 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-2301.

Both substrate edges now cite the exact D-3 chemical reaction. The imported molecular-function class specifies D-1. The underlying YeastPathways records cite the same papers for the two paralogs. The INM1 dual-enantiomer observation supports that branch, while the duplicate activity retains formal hydrolysis with unassigned catalyst.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-2301.

RHEA:30740 independently establishes one CHEBI:58401 as material input. The GO model fact records this same input for both issued activities. Model types, term history, upstream enzyme records and S288C GO annotations were compared at their native identifiers. All 26 edges, exact endpoints, ten material coefficients and existing experimental qualifiers persist. Source-native Rhea triples and GO revision history distinguish the chemistry from its typed activity. SGD and YeastPathways resolve the citation lineage. Published assays distinguish the tested paralogs and enantiomers. The 2003 abstract is physiological context only.

### Explicit predecessor finding reassessment

completeness: supported. Targets: gomodel:YeastPathways_PWY-2301.

The unsupported positive INM2 catalyst assertion was resolved in the predecessor. Its history is now traceable to both YeastPathways 22.5 enzymatic-reaction records, the S288C-specific SGD annotation, and the ontology definition change that exposes the source-class/input mismatch. No experiment establishes INM2 L-1/D-3 turnover.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-2301.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### inm2-stereospecific-substrate: The shared substrate citation and imported GO class are resolved at source level

major / resolved / confirmed; issue key: inositol-yeast-20261212-inm2-l1-d3.

The unsupported positive INM2 catalyst assertion was resolved in the predecessor. Its history is now traceable to both YeastPathways 22.5 enzymatic-reaction records, the S288C-specific SGD annotation, and the ontology definition change that exposes the source-class/input mismatch. No experiment establishes INM2 L-1/D-3 turnover.

Disposition: The sole INM2 biosynthetic catalyst edge is removed through native curation history, its source assertion remains traceable, and its experimental qualifier is preserved on the supported D-1-assay magnesium observation. A complete supported INO1-to-INM1 chemical route remains; no unsupported INM2-specific branch is asserted.

## Recommended Actions And Acceptance Checks

### resolve-inm2-substrate-evidence

The present representation satisfies the predecessor action at its existing scope. Restoring the INM2 catalyst relation would require a preparation-specific experiment with the L-1/D-3 substrate, product detection, conditions and appropriate controls.

- Verify yeast protein identity, preparation, substrate stereochemistry, product detection, controls and conditions; distinguish generic D-1 activity from the biosynthetic L-1/D-3 reaction.
- Update through native curation/history, regenerate projections, pass required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/myo-inositol-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 26 top-level edges, 0 detailed contexts, and 14 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T054254Z-inm2-biosynthetic-substrate-scope-correction/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The unsupported positive INM2 catalyst assertion was resolved in the predecessor. Its history is now traceable to both YeastPathways 22.5 enzymatic-reaction records, the S288C-specific SGD annotation, and the ontology definition change that exposes the source-class/input mismatch. No experiment establishes INM2 L-1/D-3 turnover. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-2301; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | RHEA:30740 independently establishes one CHEBI:58401 as material input. The GO model fact records this same input for both issued activities. Model types, term history, upstream enzyme records and S288C GO annotations were compared at their native identifiers. All 26 edges, exact endpoints, ten material coefficients and existing experimental qualifiers persist. |
| model-stereo | gomodel:YeastPathways_PWY-2301; Original GO-CAM /facts/3 and /facts/6, /individuals/6/type/0/id, /individuals/20/type/0/id, /individuals/4/type/0/id and /facts/17. | supports | Both activities have GO:0008934 as their molecular function, while the modeled material input is CHEBI:58401. The historical INM2 catalyst fact remains withdrawn. |
| go-definition-history | GO:0008934; QuickGO ontology history /results/0/history, 2011-11-30 XREF deletion and 2024-09-02 DEFINITION addition and deletion. | supports | GO removed the historical reaction cross-reference in 2011. In 2024 it replaced a stereochemically unspecified definition with D-1-phosphate hydrolysis. |
| go-exact-class | GO:0052832; QuickGO /results/0/definition/text and /results/0/definition/xrefs. | supports | The 3-phosphatase class specifies 1D-myo-inositol 3-phosphate and cites RHEA:30739. This identifies the matching chemical activity without assigning a catalyst. |
| rhea-exact-substrate | RHEA:30740; Rhea SPARQL response: 30740 substrates 30739_L; contains1 Participant_30739_compound_3368; compound Compound_3368; chebi CHEBI_58401. 30740 rdfs:subClassOf 24057. | supports | The hydrolytic reaction contains the exact D-3 substrate and water with unit coefficients, and myo-inositol and phosphate on the products side. |
| sgd-inm2-history | SGD:S000002695; Locus annotation IDs 10595111, 10557232, 10557225, 10557229 and 10452471. | supports | The pathway-derived RCA row specifies no inositol phosphate in its input extensions. The 1999 direct-assay row has no substrate extension. The 2003 evidence for molecular function is genetic and the biosynthetic-process annotation is electronic. |
| yp-inm2 | YEAST:ENZRXN3O-29; YeastPathways 22.5 /ptools-xml/Enzymatic-Reaction: citation/Publication/pubmed-id, enzyme/Protein and reaction/Reaction. | supports | The INM2 catalytic record for MONOMER3O-11 cites both primary papers, including the INM1-specific 2000 paper. |
| yp-inm1 | YEAST:ENZRXN3O-1218; YeastPathways 22.5 /ptools-xml/Enzymatic-Reaction: citation/Publication/pubmed-id, enzyme/Protein and reaction/Reaction. | supports | The YHR046C-MONOMER INM1 catalytic record cites exactly the same two primary publications and the same reaction. |
| recombinant-inm2 | PMID:10096091; Original Wiley PDF, printed p. 1257 and p. 1262, Mg dependence, expression and IMPase assays. | supports | For the recombinant yeast preparation, the assay substrate was D-myo-inositol 1-monophosphate. This does not assay the enantiomer used by the modeled pathway. |
| recombinant-inm1 | PMID:10844654; Original Wiley PDF, printed p. 652 in the section on purified inositol monophosphatase, p. 658 preparation and assay. | supports | Hydrolysis of both enantiomers is reported for purified INM1. The comparison is stated as data not shown. |
| 2003-genetics | PMID:12593845; Primary authors’ indexed abstract, /resultList/result/0/abstractText; complete abstract inspected. | supports | The double-null mutant and IMP2 overexpression alter inositol monophosphate and trisphosphate pools. These are cellular pool measurements that cannot identify isolated INM2 stereospecificity. |

## Limits And Additional Notes

- This scientific self-review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- Yeast INM2 turnover on the L-1/D-3 substrate is unresolved. The formal reaction authority and converted GO-CAM and SGD annotations cannot resolve enzyme-level catalysis.
- The 2000 INM1 dual-enantiomer comparison is reported as data not shown. The 2003 study is abstract-scoped and its metabolic pool changes do not isolate stereospecific turnover.
- The predecessor limitations on the INM1 donor and fusion boundaries, historical IMPase correspondence, INO1 structural-access scope and physiological flux persist.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-inositol-yeast-source-stereochemistry
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of myo-inositol biosynthesis
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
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
summary: Both substrate edges now cite the exact D-3 chemical reaction. The imported
  molecular-function class specifies D-1. The underlying YeastPathways records cite
  the same papers for the two paralogs. The INM1 dual-enantiomer observation supports
  that branch, while the duplicate activity retains formal hydrolysis with unassigned
  catalyst.
source:
  git_revision: 55efc0b5d23d60b71dfcc3681438f9ff54771012
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e51da6a8a7b52f3eb58b316a5f4ce1e3582dad89180e97674028061bd132f2c0
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/myo-inositol-biosynthesis.yaml
    sha256: 966c161e749082ea8c926c4e4c293a4c253dba84461ab59c4ad372740f40c7c2
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261215T054254Z-inm2-biosynthetic-substrate-scope-correction/review.yaml
    sha256: 96995f981fbfb6cf4419d6e85659711df98e5e73a00a53e02d7b0a8f76152d6b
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
- target_id: gomodel:YeastPathways_PWY-2301
  path: data/pathways/myo-inositol-biosynthesis.yaml
  label: myo-inositol biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myo-inositol-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-2301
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
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/myo-inositol-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 966c161e749082ea8c926c4e4c293a4c253dba84461ab59c4ad372740f40c7c2
  summary: The current native record has 26 top-level edges, 0 detailed contexts,
    and 14 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T054254Z-inm2-biosynthetic-substrate-scope-correction/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 96995f981fbfb6cf4419d6e85659711df98e5e73a00a53e02d7b0a8f76152d6b
  summary: The unsupported positive INM2 catalyst assertion was resolved in the predecessor.
    Its history is now traceable to both YeastPathways 22.5 enzymatic-reaction records,
    the S288C-specific SGD annotation, and the ontology definition change that exposes
    the source-class/input mismatch. No experiment establishes INM2 L-1/D-3 turnover.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-2301
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
  summary: RHEA:30740 independently establishes one CHEBI:58401 as material input.
    The GO model fact records this same input for both issued activities. Model types,
    term history, upstream enzyme records and S288C GO annotations were compared at
    their native identifiers. All 26 edges, exact endpoints, ten material coefficients
    and existing experimental qualifiers persist.
- evidence_id: model-stereo
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-2301
  locator: Original GO-CAM /facts/3 and /facts/6, /individuals/6/type/0/id, /individuals/20/type/0/id,
    /individuals/4/type/0/id and /facts/17.
  support: supports
  snapshot_sha256: 0bf2d377b5e97cbb44672a273ff85280487903b981e67d8e7d93cf9d1bfc6b4a
  summary: Both activities have GO:0008934 as their molecular function, while the
    modeled material input is CHEBI:58401. The historical INM2 catalyst fact remains
    withdrawn.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: go-definition-history
  kind: primary_source
  reference: GO:0008934
  locator: QuickGO ontology history /results/0/history, 2011-11-30 XREF deletion and
    2024-09-02 DEFINITION addition and deletion.
  support: supports
  snapshot_sha256: 59e6f082b1ca0d2f8f0f34bf9c093a35aab226c452f025400581155ee18e1e45
  summary: GO removed the historical reaction cross-reference in 2011. In 2024 it
    replaced a stereochemically unspecified definition with D-1-phosphate hydrolysis.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: go-exact-class
  kind: primary_source
  reference: GO:0052832
  locator: QuickGO /results/0/definition/text and /results/0/definition/xrefs.
  support: supports
  snapshot_sha256: d88d78dc36000a36d30ff3c4ab81f7206b463b452ae321d0be37e39bf8488f0f
  summary: The 3-phosphatase class specifies 1D-myo-inositol 3-phosphate and cites
    RHEA:30739. This identifies the matching chemical activity without assigning a
    catalyst.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: rhea-exact-substrate
  kind: primary_source
  reference: RHEA:30740
  locator: 'Rhea SPARQL response: 30740 substrates 30739_L; contains1 Participant_30739_compound_3368;
    compound Compound_3368; chebi CHEBI_58401. 30740 rdfs:subClassOf 24057.'
  support: supports
  snapshot_sha256: 20029cce191949c64c3c73e2ec4ac8ce8766e38622c9c6f001203ac291a42697
  summary: The hydrolytic reaction contains the exact D-3 substrate and water with
    unit coefficients, and myo-inositol and phosphate on the products side.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: sgd-inm2-history
  kind: primary_source
  reference: SGD:S000002695
  locator: Locus annotation IDs 10595111, 10557232, 10557225, 10557229 and 10452471.
  support: supports
  snapshot_sha256: 1a50e8aabc6af40491fc7bfff0e3f1b258a2bce270b0bdce7d305e3c280c2115
  summary: The pathway-derived RCA row specifies no inositol phosphate in its input
    extensions. The 1999 direct-assay row has no substrate extension. The 2003 evidence
    for molecular function is genetic and the biosynthetic-process annotation is electronic.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: yp-inm2
  kind: primary_source
  reference: YEAST:ENZRXN3O-29
  locator: 'YeastPathways 22.5 /ptools-xml/Enzymatic-Reaction: citation/Publication/pubmed-id,
    enzyme/Protein and reaction/Reaction.'
  support: supports
  snapshot_sha256: 750303d7c516b66e8c623d2539cfd93bf2e3b5b1c60fa45c33a7ba0bd933302a
  summary: The INM2 catalytic record for MONOMER3O-11 cites both primary papers, including
    the INM1-specific 2000 paper.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: yp-inm1
  kind: primary_source
  reference: YEAST:ENZRXN3O-1218
  locator: 'YeastPathways 22.5 /ptools-xml/Enzymatic-Reaction: citation/Publication/pubmed-id,
    enzyme/Protein and reaction/Reaction.'
  support: supports
  snapshot_sha256: cb6c1e5afb6f4ebb75ebc6b637030a16ae349d31453118e2ba7642ed3337a900
  summary: The YHR046C-MONOMER INM1 catalytic record cites exactly the same two primary
    publications and the same reaction.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: recombinant-inm2
  kind: primary_source
  reference: PMID:10096091
  locator: Original Wiley PDF, printed p. 1257 and p. 1262, Mg dependence, expression
    and IMPase assays.
  support: supports
  snapshot_sha256: 32800876569fbfc6f8ade3bba9195d93f8b3dd5e0a08bdd0e5ec56724ae7dc64
  summary: For the recombinant yeast preparation, the assay substrate was D-myo-inositol
    1-monophosphate. This does not assay the enantiomer used by the modeled pathway.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: recombinant-inm1
  kind: primary_source
  reference: PMID:10844654
  locator: Original Wiley PDF, printed p. 652 in the section on purified inositol
    monophosphatase, p. 658 preparation and assay.
  support: supports
  snapshot_sha256: 0813aa3623fb68160e6a407fedffe42cc41a3dfcab39d2a95199029ba33007d1
  summary: Hydrolysis of both enantiomers is reported for purified INM1. The comparison
    is stated as data not shown.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: 2003-genetics
  kind: primary_source
  reference: PMID:12593845
  locator: Primary authors’ indexed abstract, /resultList/result/0/abstractText; complete
    abstract inspected.
  support: supports
  snapshot_sha256: 7b681bdccbb12c7dfd02fba3c888b7daf50665302daf9b8b10029b2e607ff515
  summary: The double-null mutant and IMP2 overexpression alter inositol monophosphate
    and trisphosphate pools. These are cellular pool measurements that cannot identify
    isolated INM2 stereospecificity.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Both substrate edges now cite the exact D-3 chemical reaction. The imported
    molecular-function class specifies D-1. The underlying YeastPathways records cite
    the same papers for the two paralogs. The INM1 dual-enantiomer observation supports
    that branch, while the duplicate activity retains formal hydrolysis with unassigned
    catalyst.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
  evidence_ids:
  - native
  - model-stereo
  - go-definition-history
  - go-exact-class
  - rhea-exact-substrate
  - sgd-inm2-history
  - yp-inm2
  - yp-inm1
  - recombinant-inm2
  - recombinant-inm1
  - 2003-genetics
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: RHEA:30740 independently establishes one CHEBI:58401 as material input.
    The GO model fact records this same input for both issued activities. Model types,
    term history, upstream enzyme records and S288C GO annotations were compared at
    their native identifiers. All 26 edges, exact endpoints, ten material coefficients
    and existing experimental qualifiers persist. Source-native Rhea triples and GO
    revision history distinguish the chemistry from its typed activity. SGD and YeastPathways
    resolve the citation lineage. Published assays distinguish the tested paralogs
    and enantiomers. The 2003 abstract is physiological context only.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
  evidence_ids:
  - native
  - model-stereo
  - go-definition-history
  - go-exact-class
  - rhea-exact-substrate
  - sgd-inm2-history
  - yp-inm2
  - yp-inm1
  - recombinant-inm2
  - recombinant-inm1
  - 2003-genetics
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The unsupported positive INM2 catalyst assertion was resolved in the predecessor.
    Its history is now traceable to both YeastPathways 22.5 enzymatic-reaction records,
    the S288C-specific SGD annotation, and the ontology definition change that exposes
    the source-class/input mismatch. No experiment establishes INM2 L-1/D-3 turnover.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
  evidence_ids:
  - native
  - model-stereo
  - go-definition-history
  - go-exact-class
  - rhea-exact-substrate
  - sgd-inm2-history
  - yp-inm2
  - yp-inm1
  - recombinant-inm2
  - recombinant-inm1
  - 2003-genetics
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
  evidence_ids:
  - projection
findings:
- finding_id: inm2-stereospecific-substrate
  issue_key: inositol-yeast-20261212-inm2-l1-d3
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The shared substrate citation and imported GO class are resolved at source
    level
  description: The unsupported positive INM2 catalyst assertion was resolved in the
    predecessor. Its history is now traceable to both YeastPathways 22.5 enzymatic-reaction
    records, the S288C-specific SGD annotation, and the ontology definition change
    that exposes the source-class/input mismatch. No experiment establishes INM2 L-1/D-3
    turnover.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - predecessor
  - model-stereo
  - go-definition-history
  - go-exact-class
  - rhea-exact-substrate
  - sgd-inm2-history
  - yp-inm2
  - yp-inm1
  - recombinant-inm2
  - recombinant-inm1
  - 2003-genetics
  normalization_reason: Keep the existing INM2 edge withdrawal. Distinguish the exact
    formal D-3 chemical input, D-1 activity class and primary measurements in each
    paralog.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myo-inositol-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T122911Z-inositol-yeast-causal-graph
    finding_id: inm2-stereospecific-substrate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-inositol-evidence-format-evidence-followup
    finding_id: inm2-stereospecific-substrate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T054254Z-inm2-biosynthetic-substrate-scope-correction
    finding_id: inm2-stereospecific-substrate
  disposition_reason: The sole INM2 biosynthetic catalyst edge is removed through
    native curation history, its source assertion remains traceable, and its experimental
    qualifier is preserved on the supported D-1-assay magnesium observation. A complete
    supported INO1-to-INM1 chemical route remains; no unsupported INM2-specific branch
    is asserted.
actions:
- action_id: resolve-inm2-substrate-evidence
  description: The present representation satisfies the predecessor action at its
    existing scope. Restoring the INM2 catalyst relation would require a preparation-specific
    experiment with the L-1/D-3 substrate, product detection, conditions and appropriate
    controls.
  finding_ids:
  - inm2-stereospecific-substrate
  target_ids:
  - gomodel:YeastPathways_PWY-2301
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myo-inositol-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify yeast protein identity, preparation, substrate stereochemistry, product
    detection, controls and conditions; distinguish generic D-1 activity from the
    biosynthetic L-1/D-3 reaction.
  - Update through native curation/history, regenerate projections, pass required
    checks and save a successor scientific assessment.
limitations:
- This scientific self-review used the applied record. The regenerated pathway page
  and KGX export were checked, and the required repository checks passed.
- Yeast INM2 turnover on the L-1/D-3 substrate is unresolved. The formal reaction
  authority and converted GO-CAM and SGD annotations cannot resolve enzyme-level catalysis.
- The 2000 INM1 dual-enantiomer comparison is reported as data not shown. The 2003
  study is abstract-scoped and its metabolic pool changes do not isolate stereospecific
  turnover.
- The predecessor limitations on the INM1 donor and fusion boundaries, historical
  IMPase correspondence, INO1 structural-access scope and physiological flux persist.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T054254Z-inm2-biosynthetic-substrate-scope-correction
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
