# Scientific successor review of L-homoserine biosynthesis

- Review: 20261215T214147Z-homoserine-thra-tir8-inhibition
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The published Tir 8 enzyme preparation supplies direct signed threonine inhibition evidence for both aspartokinase I and homoserine dehydrogenase I. The graph consolidates the generic regulator annotation into the existing inhibition relation, identifies four direction-specific assay reagents and retains all three signed reaction equations.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:HOMOSERSYN-PWY | data/pathways/l-homoserine-biosynthesis.yaml | maintained | L-homoserine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:HOMOSERSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:HOMOSERSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:HOMOSERSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:HOMOSERSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:HOMOSERSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:HOMOSERSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:HOMOSERSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:HOMOSERSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:HOMOSERSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:HOMOSERSYN-PWY | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:HOMOSERSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:HOMOSERSYN-PWY.

The published Tir 8 enzyme preparation supplies direct signed threonine inhibition evidence for both aspartokinase I and homoserine dehydrogenase I. The graph consolidates the generic regulator annotation into the existing inhibition relation, identifies four direction-specific assay reagents and retains all three signed reaction equations.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:HOMOSERSYN-PWY.

One inhibition edge preserves the reviewed UniProt annotation and separates two experimentally different preparations. The 1976 Tir 8 enzyme was endogenous and homogeneous by the authors’ SDS-gel criterion. The cooperative concentration-response curves apply to the alkaline, dithiothreitol-stabilized preparation. The 2021 assay reports inhibition of recombinant wild-type BW38029 kinase. Both preparations remain identifiable in the object qualifier. The enzyme assays on p. 485 provide distinct substrate/cofactor pairs and pH conditions for biosynthetic and reverse dehydrogenase activity. The original Fig. 6 labels the two enzymatic activities and does not identify the dehydrogenase curve by direction. Fig. 5 and the associated Results distinguish native, DTT- and homoserine-stabilized preparations. A partial-inhibition coefficient from a separate mixed-extract study and the MetaCyc sign-field conflict retain their original scope.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:HOMOSERSYN-PWY.

The immediate scientific predecessor has no formal findings or actions. Retain its pass_with_limitations verdict. The new experimental coverage narrows the published regulatory and preparation limitations without creating a historical occurrence or a new experimental obligation.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:HOMOSERSYN-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-homoserine-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 36 top-level edges, 0 detailed contexts, and 16 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261210T172556Z-homoserine-ecoli-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The immediate scientific predecessor has no formal findings or actions. Retain its pass_with_limitations verdict. The new experimental coverage narrows the published regulatory and preparation limitations without creating a historical occurrence or a new experimental obligation. |
| projection | Final generated record page and KGX export for MetaCyc:HOMOSERSYN-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | One inhibition edge preserves the reviewed UniProt annotation and separates two experimentally different preparations. The 1976 Tir 8 enzyme was endogenous and homogeneous by the authors’ SDS-gel criterion. The cooperative concentration-response curves apply to the alkaline, dithiothreitol-stabilized preparation. The 2021 assay reports inhibition of recombinant wild-type BW38029 kinase. Both preparations remain identifiable in the object qualifier. |
| tir8-primary | PMID:4302; DOI:10.1111/j.1432-1033.1976.tb10182.x; Published pp. 485–486, Tir 8 enzyme, forward/reverse dehydrogenase assays and incubation with and without L-threonine; pp. 487–490, Figures 3, 5A–C and 6A–B. | supports | Figure 6A and B report concentration-dependent inhibition of both activities after incubation with 5 mM DTT in pH 9 buffer; the Hill coefficients were 1.9 for kinase and 2.0 for dehydrogenase. The 11.3 S native preparation and 8 S alkaline species have different preparation histories. L-homoserine-stabilized dimer retained insensitive dehydrogenase but lost kinase. |
| reviewed-p00561 | UniProtKB:P00561; Reviewed protein entry, comments/5/texts and catalytic activity comments. | supports | The entry identifies allosteric regulation of the bifunctional protein by threonine. The native issuer annotation supplies regulator identity while the primary assays supply the sign. |
| isogai-kinase | PMID:34455479; Original article XML, expression/purification methods and wild-type kinase feedback experiment. | supports | Independent recombinant BW38029 ThrA was expressed in BL21(DE3) and purified by nickel affinity. The wild-type kinase activity decreased with threonine. Dehydrogenase was measured in reverse. |
| chassagnole-extract | PMID:11368768; Previously retained indexed primary paper; p. 417 crude-extract methods and kinetic results pp. 417–421. | supports | Tir 8 crude-extract assays of total activity and phenomenological isozyme fits remain distinct from the 1976 purified preparation. The 0.097 mM fitted inhibition parameter is not a measurement on the purified DTT-stabilized dimer. |
| metacyc-sign | MetaCyc:HOMOSERDEHYDROGI-ENZRXN; Selected native enzymatic-reaction frame, regulatory records and final rate comment. | supports | The issuer frame contains a signed activation assertion and an inhibition comment for threonine. Its conflict was identified in the predecessor; the independent signed experiment supports inhibition. |

## Limits And Additional Notes

- The 1976 Tir 8 preparation lacks an independently verified allele sequence. Its two Hill slopes describe a defined alkaline-DTT preparation. The paper cites earlier tetrameric reference values. It gives two dehydrogenase assay directions but does not state which was used for Figure 6B.
- Substrates in the independent 1976 forward and reverse assay mixtures do not establish the ionic state of the material, chemically identify products or measure intracellular direction, proton stoichiometry or flux. The 2021 recombinant study measured dehydrogenase in reverse. Its protein tag topology and full sequence remain independently unverified.
- In the distinct Chassagnole mixed Tir 8 extracts, isozyme allocation is modeled. The MetaCyc positive sign for one dehydrogenase regulator conflicts with its inhibition comment and with the measured sign; positive activation is excluded from the graph. Other limitations on MetL assembly, channeling and NAD(P) specificity remain.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-homoserine-thra-tir8-inhibition
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-homoserine biosynthesis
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
verdict: pass_with_limitations
scientific_review: true
summary: The published Tir 8 enzyme preparation supplies direct signed threonine inhibition
  evidence for both aspartokinase I and homoserine dehydrogenase I. The graph consolidates
  the generic regulator annotation into the existing inhibition relation, identifies
  four direction-specific assay reagents and retains all three signed reaction equations.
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
  - path: data/pathways/l-homoserine-biosynthesis.yaml
    sha256: 8b33234df3b696c0eee8c92006083ccf3ab37dea4141b3e08d17a59c6d5125e5
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261210T172556Z-homoserine-ecoli-causal-graph/review.yaml
    sha256: c3c01b1778e66a0b38eece550bf072af611515fec4c5ecb7481470d74640f984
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
- target_id: MetaCyc:HOMOSERSYN-PWY
  path: data/pathways/l-homoserine-biosynthesis.yaml
  label: L-homoserine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-homoserine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:HOMOSERSYN-PWY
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
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-homoserine-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 8b33234df3b696c0eee8c92006083ccf3ab37dea4141b3e08d17a59c6d5125e5
  summary: The current native record has 36 top-level edges, 0 detailed contexts,
    and 16 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261210T172556Z-homoserine-ecoli-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: c3c01b1778e66a0b38eece550bf072af611515fec4c5ecb7481470d74640f984
  summary: The immediate scientific predecessor has no formal findings or actions.
    Retain its pass_with_limitations verdict. The new experimental coverage narrows
    the published regulatory and preparation limitations without creating a historical
    occurrence or a new experimental obligation.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:HOMOSERSYN-PWY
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
  summary: One inhibition edge preserves the reviewed UniProt annotation and separates
    two experimentally different preparations. The 1976 Tir 8 enzyme was endogenous
    and homogeneous by the authors’ SDS-gel criterion. The cooperative concentration-response
    curves apply to the alkaline, dithiothreitol-stabilized preparation. The 2021
    assay reports inhibition of recombinant wild-type BW38029 kinase. Both preparations
    remain identifiable in the object qualifier.
- evidence_id: tir8-primary
  kind: primary_source
  reference: PMID:4302; DOI:10.1111/j.1432-1033.1976.tb10182.x
  locator: Published pp. 485–486, Tir 8 enzyme, forward/reverse dehydrogenase assays
    and incubation with and without L-threonine; pp. 487–490, Figures 3, 5A–C and
    6A–B.
  support: supports
  snapshot_sha256: 286b2e0f93e6f56e9f3c3d14bd8dfe1df8eb0ed8a3219714f789e70fa96c6bb2
  summary: Figure 6A and B report concentration-dependent inhibition of both activities
    after incubation with 5 mM DTT in pH 9 buffer; the Hill coefficients were 1.9
    for kinase and 2.0 for dehydrogenase. The 11.3 S native preparation and 8 S alkaline
    species have different preparation histories. L-homoserine-stabilized dimer retained
    insensitive dehydrogenase but lost kinase.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: reviewed-p00561
  kind: database
  reference: UniProtKB:P00561
  locator: Reviewed protein entry, comments/5/texts and catalytic activity comments.
  support: supports
  snapshot_sha256: b5508bd92bc2a0e73c181725e6610cfa2aefd9d2f072ec39793d22dd447071f6
  summary: The entry identifies allosteric regulation of the bifunctional protein
    by threonine. The native issuer annotation supplies regulator identity while the
    primary assays supply the sign.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: isogai-kinase
  kind: primary_source
  reference: PMID:34455479
  locator: Original article XML, expression/purification methods and wild-type kinase
    feedback experiment.
  support: supports
  snapshot_sha256: 8c5ec08408b31129e2a205eb4960b6d4945d89080ffaa3953a1f5237520f7688
  summary: Independent recombinant BW38029 ThrA was expressed in BL21(DE3) and purified
    by nickel affinity. The wild-type kinase activity decreased with threonine. Dehydrogenase
    was measured in reverse.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: chassagnole-extract
  kind: primary_source
  reference: PMID:11368768
  locator: Previously retained indexed primary paper; p. 417 crude-extract methods
    and kinetic results pp. 417–421.
  support: supports
  snapshot_sha256: 29f4c1d8ca44158ac83dc0305fdf21c5002b3d450d933a411cce8e50826ebaa4
  summary: Tir 8 crude-extract assays of total activity and phenomenological isozyme
    fits remain distinct from the 1976 purified preparation. The 0.097 mM fitted inhibition
    parameter is not a measurement on the purified DTT-stabilized dimer.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: metacyc-sign
  kind: database
  reference: MetaCyc:HOMOSERDEHYDROGI-ENZRXN
  locator: Selected native enzymatic-reaction frame, regulatory records and final
    rate comment.
  support: supports
  snapshot_sha256: fd3fa5b75bf49cf565a8ac6b7f354d23d7c8edbeabb0008a5c668815b9cc1a0b
  summary: The issuer frame contains a signed activation assertion and an inhibition
    comment for threonine. Its conflict was identified in the predecessor; the independent
    signed experiment supports inhibition.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The published Tir 8 enzyme preparation supplies direct signed threonine
    inhibition evidence for both aspartokinase I and homoserine dehydrogenase I. The
    graph consolidates the generic regulator annotation into the existing inhibition
    relation, identifies four direction-specific assay reagents and retains all three
    signed reaction equations.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
  evidence_ids:
  - native
  - tir8-primary
  - reviewed-p00561
  - isogai-kinase
  - chassagnole-extract
  - metacyc-sign
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: One inhibition edge preserves the reviewed UniProt annotation and separates
    two experimentally different preparations. The 1976 Tir 8 enzyme was endogenous
    and homogeneous by the authors’ SDS-gel criterion. The cooperative concentration-response
    curves apply to the alkaline, dithiothreitol-stabilized preparation. The 2021
    assay reports inhibition of recombinant wild-type BW38029 kinase. Both preparations
    remain identifiable in the object qualifier. The enzyme assays on p. 485 provide
    distinct substrate/cofactor pairs and pH conditions for biosynthetic and reverse
    dehydrogenase activity. The original Fig. 6 labels the two enzymatic activities
    and does not identify the dehydrogenase curve by direction. Fig. 5 and the associated
    Results distinguish native, DTT- and homoserine-stabilized preparations. A partial-inhibition
    coefficient from a separate mixed-extract study and the MetaCyc sign-field conflict
    retain their original scope.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
  evidence_ids:
  - native
  - tir8-primary
  - reviewed-p00561
  - isogai-kinase
  - chassagnole-extract
  - metacyc-sign
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The immediate scientific predecessor has no formal findings or actions.
    Retain its pass_with_limitations verdict. The new experimental coverage narrows
    the published regulatory and preparation limitations without creating a historical
    occurrence or a new experimental obligation.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
  evidence_ids:
  - native
  - tir8-primary
  - reviewed-p00561
  - isogai-kinase
  - chassagnole-extract
  - metacyc-sign
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:HOMOSERSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- The 1976 Tir 8 preparation lacks an independently verified allele sequence. Its
  two Hill slopes describe a defined alkaline-DTT preparation. The paper cites earlier
  tetrameric reference values. It gives two dehydrogenase assay directions but does
  not state which was used for Figure 6B.
- Substrates in the independent 1976 forward and reverse assay mixtures do not establish
  the ionic state of the material, chemically identify products or measure intracellular
  direction, proton stoichiometry or flux. The 2021 recombinant study measured dehydrogenase
  in reverse. Its protein tag topology and full sequence remain independently unverified.
- In the distinct Chassagnole mixed Tir 8 extracts, isozyme allocation is modeled.
  The MetaCyc positive sign for one dehydrogenase regulator conflicts with its inhibition
  comment and with the measured sign; positive activation is excluded from the graph.
  Other limitations on MetL assembly, channeling and NAD(P) specificity remain.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261210T172556Z-homoserine-ecoli-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
