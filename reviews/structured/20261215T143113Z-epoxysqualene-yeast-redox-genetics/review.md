# Scientific successor review of epoxysqualene biosynthesis

- Review: 20261215T143113Z-epoxysqualene-yeast-redox-genetics
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Direct oxygen and particulate epoxide assays improve the yeast activity evidence. Re-examination of original CPR complementation and cytochrome b5 work leaves the immediate redox-partner finding open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5670-1 | data/pathways/epoxysqualene-biosynthesis.yaml | maintained | epoxysqualene biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5670-1 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5670-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

Direct oxygen and particulate epoxide assays improve the yeast activity evidence. Re-examination of original CPR complementation and cytochrome b5 work leaves the immediate redox-partner finding open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

Squalene substrate and epoxide product, the requirement for oxygen, and the yield of epoxide in the LK2G12 particulate preparation now have direct primary evidence. Correct the ER-only statement across distinct fractionations. Preserved all five original 1983 NLM scan images, the primary publisher CYP51 reconstitution PDF, two original PMC full bodies and a single NLM author-abstract report of a coupled FPP assay. The remaining genetic papers assessed only as abstracts are excluded from native evidence rows.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY-5670-1.

Retain the predecessor major finding and action. The new sources supply positive reaction evidence and sharpen the exact limits of the published donor candidates.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### erg1-redox-partner: Immediate electron transfer to yeast Erg1 remains unresolved

major / open / confirmed; issue key: epoxysqualene-yeast-20261212-erg1-donor.

LK2G12 particulate material converts squalene to the epoxide as a function of oxygen. CPR disruption/complementation measures downstream ergosterol, CYP51 reconstitution measures 14-demethylation, and CYB5/NCR1 genetics measures neutral-lipid pools. None identifies the direct physiological donor to Erg1 or its redox stoichiometry.

## Recommended Actions And Acceptance Checks

### resolve-erg1-redox-partner

Recover a yeast Erg1-specific donor intervention or purified reconstitution with matched redox proteins, direct squalene-to-epoxide readout, and defined redox states and stoichiometry. Retain today’s distinction between squalene turnover, a coupled FPP pathway and downstream sterol pools.

- Verify exact yeast protein, construct, donor redox states, coefficients and assay conditions against inspected primary evidence.
- Regenerate projections, pass required checks and save a successor scientific assessment preserving this review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/epoxysqualene-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 29 top-level edges, 0 detailed contexts, and 21 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261212T101350Z-epoxysqualene-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the predecessor major finding and action. The new sources supply positive reaction evidence and sharpen the exact limits of the published donor candidates. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-5670-1; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Squalene substrate and epoxide product, the requirement for oxygen, and the yield of epoxide in the LK2G12 particulate preparation now have direct primary evidence. Correct the ER-only statement across distinct fractionations. |
| lk2g12-particulate | PMID:6348021 https://pmc.ncbi.nlm.nih.gov/articles/PMC217714/; Printed pp. 488–492, especially Figs. 2 and 3 and Tables 1 and 2. All five original scan images visually inspected. | supports | LK2G12 total particulate converted endogenous labeled squalene to 2,3-oxidosqualene without added squalene. Fig. 3 gives an apparent oxygen Km of 0.38% by volume; competing particulate oxygen use limits attribution. Table 1 recovered activity in the operational 15,000 and 100,000 × g pellets under both conditions. No localized mitochondrial Erg1 protein or donor identity follows. |
| coupled-fpp | PMID:3307781 https://pubmed.ncbi.nlm.nih.gov/3307781/; Original NLM author abstract only, single-record E-utilities XML. | supports | The microsomal route starting with labeled farnesyl diphosphate yielded squalene, epoxide and lanosterol with NADPH preferred to NADH. This coupled readout has a different scope from a squalene-substrate assay. |
| cpr-complementation | PMID:9661017 https://pmc.ncbi.nlm.nih.gov/articles/PMC105679/; Original full article, Methods and Tables 2 and 4 and Fig. 4. | context_only | JL20 compared with JL20D and the CPR, CYP51 and fusion transformants. Whole-cell ergosterol and cell-free [2-14C]mevalonate incorporation into ergosterol cover several enzymes. The separate microsomal substrate assay isolates CYP51 demethylation. The authors infer complementation of several monooxygenases; the measurements leave the Erg1 donor assignment open. |
| purified-cyp51 | PMID:10622712 https://doi.org/10.1016/S0014-5793(99)01548-3; Original publisher PDF, pp. 284–287, §§2.4–2.6, 3.2 and Fig. 3. | context_only | Purified yeast redox proteins supported 14-demethylation of 24-methylene-24,25-dihydrolanosterol by Candida albicans CYP51. Erg1 and squalene lay outside the reconstitution. |
| cellular-pools | PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/; Original PMC full article, strains and media, neutral lipid analysis and Fig. 5B. | context_only | S. cerevisiae CYB5/NCR1 genetics changes squalene, lanosterol and ergosterol pools. The double mutant has less squalene than wild type or either single mutant. The cellular pool comparison cannot distinguish Erg9 synthesis, Erg1 utilization or compensatory sterol regulation. |

## Limits And Additional Notes

- The 1983 differential pellets do not establish mitochondrial Erg1 localization. Oxygen Km belongs to the crude particulate system, and its chromatography does not identify the product stereochemistry independently.
- The 1987 report was inspected as an author abstract. The full paper was not obtained and its coupled FPP assay cannot identify the immediate donor.
- The 1998 ER/lipid comparison and biochemical activity in a different LK2G12 preparation have distinct fractionation and strain contexts.
- The cited CPR and CYB5 experiments leave the identities and molecular stoichiometry behind the formal H2A/A pair unresolved.
- The review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-epoxysqualene-yeast-redox-genetics
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of epoxysqualene biosynthesis
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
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
summary: Direct oxygen and particulate epoxide assays improve the yeast activity evidence.
  Re-examination of original CPR complementation and cytochrome b5 work leaves the
  immediate redox-partner finding open.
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
  - path: data/pathways/epoxysqualene-biosynthesis.yaml
    sha256: 9e027c53cd1b82cb0b48ffe31d963a6c0d61c839b1e79ea2874b463b4d27fbd5
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261212T101350Z-epoxysqualene-yeast-causal-graph/review.yaml
    sha256: 632f3bdb490efa0c2fdaa76d1ed5b168a1359dd33db8c6ec1bd11df5d9430a86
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
- target_id: gomodel:YeastPathways_PWY-5670-1
  path: data/pathways/epoxysqualene-biosynthesis.yaml
  label: epoxysqualene biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5670-1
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
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/epoxysqualene-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 9e027c53cd1b82cb0b48ffe31d963a6c0d61c839b1e79ea2874b463b4d27fbd5
  summary: The current native record has 29 top-level edges, 0 detailed contexts,
    and 21 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261212T101350Z-epoxysqualene-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 632f3bdb490efa0c2fdaa76d1ed5b168a1359dd33db8c6ec1bd11df5d9430a86
  summary: Retain the predecessor major finding and action. The new sources supply
    positive reaction evidence and sharpen the exact limits of the published donor
    candidates.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-5670-1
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
  summary: Squalene substrate and epoxide product, the requirement for oxygen, and
    the yield of epoxide in the LK2G12 particulate preparation now have direct primary
    evidence. Correct the ER-only statement across distinct fractionations.
- evidence_id: lk2g12-particulate
  kind: primary_source
  reference: PMID:6348021 https://pmc.ncbi.nlm.nih.gov/articles/PMC217714/
  locator: Printed pp. 488–492, especially Figs. 2 and 3 and Tables 1 and 2. All five
    original scan images visually inspected.
  support: supports
  snapshot_sha256: d0a3f508f82d2f1b366cd86b43b82b8863e59a33f3e49e7a5c9be60e812b3d76
  summary: LK2G12 total particulate converted endogenous labeled squalene to 2,3-oxidosqualene
    without added squalene. Fig. 3 gives an apparent oxygen Km of 0.38% by volume;
    competing particulate oxygen use limits attribution. Table 1 recovered activity
    in the operational 15,000 and 100,000 × g pellets under both conditions. No localized
    mitochondrial Erg1 protein or donor identity follows.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: coupled-fpp
  kind: primary_source
  reference: PMID:3307781 https://pubmed.ncbi.nlm.nih.gov/3307781/
  locator: Original NLM author abstract only, single-record E-utilities XML.
  support: supports
  snapshot_sha256: 686a2ffca089de1e9bc7c025dc5e7da29f8e1c7c8577c3e92edce87c018ed92e
  summary: The microsomal route starting with labeled farnesyl diphosphate yielded
    squalene, epoxide and lanosterol with NADPH preferred to NADH. This coupled readout
    has a different scope from a squalene-substrate assay.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: cpr-complementation
  kind: primary_source
  reference: PMID:9661017 https://pmc.ncbi.nlm.nih.gov/articles/PMC105679/
  locator: Original full article, Methods and Tables 2 and 4 and Fig. 4.
  support: context_only
  snapshot_sha256: 1b6d7c7647765fdf011c7773bcb84079c988a6e8152aced39dab25877ae94008
  summary: JL20 compared with JL20D and the CPR, CYP51 and fusion transformants. Whole-cell
    ergosterol and cell-free [2-14C]mevalonate incorporation into ergosterol cover
    several enzymes. The separate microsomal substrate assay isolates CYP51 demethylation.
    The authors infer complementation of several monooxygenases; the measurements
    leave the Erg1 donor assignment open.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: purified-cyp51
  kind: primary_source
  reference: PMID:10622712 https://doi.org/10.1016/S0014-5793(99)01548-3
  locator: Original publisher PDF, pp. 284–287, §§2.4–2.6, 3.2 and Fig. 3.
  support: context_only
  snapshot_sha256: 5bc1c1af094d934d7db21d6afcfaa8108c19d4a063747330e8c89df999772a2b
  summary: Purified yeast redox proteins supported 14-demethylation of 24-methylene-24,25-dihydrolanosterol
    by Candida albicans CYP51. Erg1 and squalene lay outside the reconstitution.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: cellular-pools
  kind: primary_source
  reference: PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/
  locator: Original PMC full article, strains and media, neutral lipid analysis and
    Fig. 5B.
  support: context_only
  snapshot_sha256: 16c3f44550473a286ac81537c078848f808ad1f4dcf4184f0a30d827b4744322
  summary: S. cerevisiae CYB5/NCR1 genetics changes squalene, lanosterol and ergosterol
    pools. The double mutant has less squalene than wild type or either single mutant.
    The cellular pool comparison cannot distinguish Erg9 synthesis, Erg1 utilization
    or compensatory sterol regulation.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Direct oxygen and particulate epoxide assays improve the yeast activity
    evidence. Re-examination of original CPR complementation and cytochrome b5 work
    leaves the immediate redox-partner finding open.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - native
  - lk2g12-particulate
  - coupled-fpp
  - cpr-complementation
  - purified-cyp51
  - cellular-pools
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Squalene substrate and epoxide product, the requirement for oxygen, and
    the yield of epoxide in the LK2G12 particulate preparation now have direct primary
    evidence. Correct the ER-only statement across distinct fractionations. Preserved
    all five original 1983 NLM scan images, the primary publisher CYP51 reconstitution
    PDF, two original PMC full bodies and a single NLM author-abstract report of a
    coupled FPP assay. The remaining genetic papers assessed only as abstracts are
    excluded from native evidence rows.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - native
  - lk2g12-particulate
  - coupled-fpp
  - cpr-complementation
  - purified-cyp51
  - cellular-pools
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the predecessor major finding and action. The new sources supply
    positive reaction evidence and sharpen the exact limits of the published donor
    candidates.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - native
  - lk2g12-particulate
  - coupled-fpp
  - cpr-complementation
  - purified-cyp51
  - cellular-pools
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - projection
findings:
- finding_id: erg1-redox-partner
  issue_key: epoxysqualene-yeast-20261212-erg1-donor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Immediate electron transfer to yeast Erg1 remains unresolved
  description: LK2G12 particulate material converts squalene to the epoxide as a function
    of oxygen. CPR disruption/complementation measures downstream ergosterol, CYP51
    reconstitution measures 14-demethylation, and CYB5/NCR1 genetics measures neutral-lipid
    pools. None identifies the direct physiological donor to Erg1 or its redox stoichiometry.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  field_paths:
  - description
  - mechanistic_edges[id=edge-010]
  - mechanistic_edges[id=edge-022]
  - mechanistic_edges[id=edge-011]
  evidence_ids:
  - native
  - lk2g12-particulate
  - coupled-fpp
  - cpr-complementation
  - purified-cyp51
  - cellular-pools
  - predecessor
  normalization_reason: The activity and cofactor comparisons concern different assay
    substrates. The strong positive measurements of Erg1 activity and of CYP51 electron
    transfer in their respective preparations do not justify a new yeast donor protein
    edge.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101350Z-epoxysqualene-yeast-causal-graph
    finding_id: erg1-redox-partner
actions:
- action_id: resolve-erg1-redox-partner
  description: Recover a yeast Erg1-specific donor intervention or purified reconstitution
    with matched redox proteins, direct squalene-to-epoxide readout, and defined redox
    states and stoichiometry. Retain today’s distinction between squalene turnover,
    a coupled FPP pathway and downstream sterol pools.
  finding_ids:
  - erg1-redox-partner
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, construct, donor redox states, coefficients and assay
    conditions against inspected primary evidence.
  - Regenerate projections, pass required checks and save a successor scientific assessment
    preserving this review.
limitations:
- The 1983 differential pellets do not establish mitochondrial Erg1 localization.
  Oxygen Km belongs to the crude particulate system, and its chromatography does not
  identify the product stereochemistry independently.
- The 1987 report was inspected as an author abstract. The full paper was not obtained
  and its coupled FPP assay cannot identify the immediate donor.
- The 1998 ER/lipid comparison and biochemical activity in a different LK2G12 preparation
  have distinct fractionation and strain contexts.
- The cited CPR and CYB5 experiments leave the identities and molecular stoichiometry
  behind the formal H2A/A pair unresolved.
- The review used the applied record. The regenerated pathway page and KGX export
  were checked, and the required repository checks passed.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T101350Z-epoxysqualene-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
