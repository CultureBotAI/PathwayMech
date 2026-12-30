# Scientific successor review of glutathione biosynthesis

- Review: 20261215T214147Z-ecoli-gshb-metal-preparations
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The E. coli B GshB crystal structure directly identifies the two magnesium sites in its ligand-bound state. A separate purified protein preparation supports catalytic activity in the presence of magnesium or manganese.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GLUTATHIONESYN-PWY | data/pathways/glutathione-biosynthesis.yaml | maintained | glutathione biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:GLUTATHIONESYN-PWY | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:GLUTATHIONESYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:GLUTATHIONESYN-PWY.

The E. coli B GshB crystal structure directly identifies the two magnesium sites in its ligand-bound state. A separate purified protein preparation supports catalytic activity in the presence of magnesium or manganese.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:GLUTATHIONESYN-PWY.

The 316-residue deposited polypeptide matches P04425 throughout. The deposited ligands, the primary structural interpretation and independently reported purified-enzyme activity support the magnesium relationship. The manganese relationship is supported at functional-assay scope. E. coli C600 was the expression host for the E. coli B gene in the biochemical study. The structural deposit and its primary paper identify a ligand-bound E. coli B enzyme. Reported ion-dependent activity and the crystallographic occupation of two magnesium positions concern different preparations.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:GLUTATHIONESYN-PWY.

The predecessor recorded no open formal findings. The revised graph separates two directly modeled magnesium ions from manganese-dependent activity and preserves the remaining preparation and pathway limitations.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:GLUTATHIONESYN-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/glutathione-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 35 top-level edges, 0 detailed contexts, and 29 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261210T214934Z-gsh-ecoli-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The predecessor recorded no open formal findings. The revised graph separates two directly modeled magnesium ions from manganese-dependent activity and preserves the remaining preparation and pathway limitations. |
| projection | Final generated record page and KGX export for MetaCyc:GLUTATHIONESYN-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The 316-residue deposited polypeptide matches P04425 throughout. The deposited ligands, the primary structural interpretation and independently reported purified-enzyme activity support the magnesium relationship. The manganese relationship is supported at functional-assay scope. |
| gshb-metal-activity | PMID:6389479; Published abstract, purified recombinant E. coli B GshB expressed in E. coli C600, final assay characterization. | supports | Purified glutathione synthetase from the E. coli B gene showed a divalent-cation requirement. The authors report Mg²⁺, Mn²⁺ and Co²⁺ as supporting activity. The measurements do not quantify manganese bound to the protein. |
| gshb-mg-coordinates | DOI:10.2210/pdb1gsa/pdb; DBREF chain A residues 1–316 and HETATM records for Mg A319 and A320, ADP A317, GSH A318 and sulfate A400. | supports | The E. coli B chain matches the P04425 reference sequence across all 316 residues. The two crystallographic magnesium ions flank ADP and sulfate in this bound complex. Asp273 and Glu281 oxygens lie within 2.1 Å of Mg A319. |
| gshb-complex-interpretation | PMID:8810901; Published abstract, 2.0 Å quaternary complex with ADP, glutathione and sulfate. | supports | The authors describe a model of a reverse-reaction substrate complex, using sulfate as a phosphate analogue, and attribute the two bound magnesium ions to this preparation. |

## Limits And Additional Notes

- Neither the magnesium count in 1GSA nor the earlier activity result gives the in vivo metal count per enzyme molecule. The manganese assay does not determine a native manganese site.
- The purified-enzyme activity comparisons in the 1983 study were accessible through the published abstract. The 1996 atomic coordinates were inspected directly.
- Huang1988 standard assays use aminobutyrate; cysteine kinetic support is distinguished from direct alternative-product analysis.
- YbdK assays read ATP turnover rather than directly identified gamma-glutamylcysteine; physiological substrate/pathway contribution and biological oligomer remain unresolved.
- No fixed metal occupancy, GshA/GshB channel, uniquely resolved feedback-binding site or covalent BSO adduct is asserted.
- Hibi structural preparation used four surface Cys-to-Ser changes; inhibitor-bound Mg occupancies are not wild-type cellular stoichiometry.
- Daws abstract construct labels conflict with Methods/Table1/Figure1; the body is used. Figure3 blot pixels cannot independently resolve the reported hybridization.
- The live native G6326-MONOMER fetch returned404; its exact UniProt BioCyc cross-reference is retained only as a source-scoped mapping.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-ecoli-gshb-metal-preparations
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of glutathione biosynthesis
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
summary: The E. coli B GshB crystal structure directly identifies the two magnesium
  sites in its ligand-bound state. A separate purified protein preparation supports
  catalytic activity in the presence of magnesium or manganese.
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
  - path: data/pathways/glutathione-biosynthesis.yaml
    sha256: b31b0575411658a6753f9b88f3888482b9b41811d7d3a8f034fda3f2f1fe2a22
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261210T214934Z-gsh-ecoli-causal-graph/review.yaml
    sha256: 9980f92964aa48371ee3f45fe4ddd4f2c18f2bfef2f3e62001ed695ced01f129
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
- target_id: MetaCyc:GLUTATHIONESYN-PWY
  path: data/pathways/glutathione-biosynthesis.yaml
  label: glutathione biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutathione-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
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
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/glutathione-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: b31b0575411658a6753f9b88f3888482b9b41811d7d3a8f034fda3f2f1fe2a22
  summary: The current native record has 35 top-level edges, 0 detailed contexts,
    and 29 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261210T214934Z-gsh-ecoli-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 9980f92964aa48371ee3f45fe4ddd4f2c18f2bfef2f3e62001ed695ced01f129
  summary: The predecessor recorded no open formal findings. The revised graph separates
    two directly modeled magnesium ions from manganese-dependent activity and preserves
    the remaining preparation and pathway limitations.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:GLUTATHIONESYN-PWY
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
  summary: The 316-residue deposited polypeptide matches P04425 throughout. The deposited
    ligands, the primary structural interpretation and independently reported purified-enzyme
    activity support the magnesium relationship. The manganese relationship is supported
    at functional-assay scope.
- evidence_id: gshb-metal-activity
  kind: primary_source
  reference: PMID:6389479
  locator: Published abstract, purified recombinant E. coli B GshB expressed in E.
    coli C600, final assay characterization.
  summary: Purified glutathione synthetase from the E. coli B gene showed a divalent-cation
    requirement. The authors report Mg²⁺, Mn²⁺ and Co²⁺ as supporting activity. The
    measurements do not quantify manganese bound to the protein.
  snapshot_sha256: 8f9b0a641c07e04f3702d6be3e18f927229ddd66bd5e410aa7e87f1c8af2c212
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gshb-mg-coordinates
  kind: primary_source
  reference: DOI:10.2210/pdb1gsa/pdb
  locator: DBREF chain A residues 1–316 and HETATM records for Mg A319 and A320, ADP
    A317, GSH A318 and sulfate A400.
  summary: The E. coli B chain matches the P04425 reference sequence across all 316
    residues. The two crystallographic magnesium ions flank ADP and sulfate in this
    bound complex. Asp273 and Glu281 oxygens lie within 2.1 Å of Mg A319.
  snapshot_sha256: 4481a6397ad245f9268a89d5cf26d04f3368d94d625085c2fa1b1ac9497b2970
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gshb-complex-interpretation
  kind: primary_source
  reference: PMID:8810901
  locator: Published abstract, 2.0 Å quaternary complex with ADP, glutathione and
    sulfate.
  summary: The authors describe a model of a reverse-reaction substrate complex, using
    sulfate as a phosphate analogue, and attribute the two bound magnesium ions to
    this preparation.
  snapshot_sha256: dabc8ee8dfdbee08adbd834097457db44be6614d44b1e7ddd9f70ce3297c93db
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The E. coli B GshB crystal structure directly identifies the two magnesium
    sites in its ligand-bound state. A separate purified protein preparation supports
    catalytic activity in the presence of magnesium or manganese.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
  evidence_ids:
  - native
  - gshb-metal-activity
  - gshb-mg-coordinates
  - gshb-complex-interpretation
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The 316-residue deposited polypeptide matches P04425 throughout. The deposited
    ligands, the primary structural interpretation and independently reported purified-enzyme
    activity support the magnesium relationship. The manganese relationship is supported
    at functional-assay scope. E. coli C600 was the expression host for the E. coli
    B gene in the biochemical study. The structural deposit and its primary paper
    identify a ligand-bound E. coli B enzyme. Reported ion-dependent activity and
    the crystallographic occupation of two magnesium positions concern different preparations.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
  evidence_ids:
  - native
  - gshb-metal-activity
  - gshb-mg-coordinates
  - gshb-complex-interpretation
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The predecessor recorded no open formal findings. The revised graph separates
    two directly modeled magnesium ions from manganese-dependent activity and preserves
    the remaining preparation and pathway limitations.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
  evidence_ids:
  - native
  - gshb-metal-activity
  - gshb-mg-coordinates
  - gshb-complex-interpretation
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Neither the magnesium count in 1GSA nor the earlier activity result gives the in
  vivo metal count per enzyme molecule. The manganese assay does not determine a native
  manganese site.
- The purified-enzyme activity comparisons in the 1983 study were accessible through
  the published abstract. The 1996 atomic coordinates were inspected directly.
- Huang1988 standard assays use aminobutyrate; cysteine kinetic support is distinguished
  from direct alternative-product analysis.
- YbdK assays read ATP turnover rather than directly identified gamma-glutamylcysteine;
  physiological substrate/pathway contribution and biological oligomer remain unresolved.
- No fixed metal occupancy, GshA/GshB channel, uniquely resolved feedback-binding
  site or covalent BSO adduct is asserted.
- Hibi structural preparation used four surface Cys-to-Ser changes; inhibitor-bound
  Mg occupancies are not wild-type cellular stoichiometry.
- Daws abstract construct labels conflict with Methods/Table1/Figure1; the body is
  used. Figure3 blot pixels cannot independently resolve the reported hybridization.
- The live native G6326-MONOMER fetch returned404; its exact UniProt BioCyc cross-reference
  is retained only as a source-scoped mapping.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261210T214934Z-gsh-ecoli-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
