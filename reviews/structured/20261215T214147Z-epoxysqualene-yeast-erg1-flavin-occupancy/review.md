# Scientific successor review of epoxysqualene biosynthesis

- Review: 20261215T214147Z-epoxysqualene-yeast-erg1-flavin-occupancy
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast microsomes increase squalene epoxidation in response to added FAD. FAD occupancy on the specific yeast Erg1 protein remains predicted from homology and the fraction assay. The immediate electron donor remains unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5670-1 | data/pathways/epoxysqualene-biosynthesis.yaml | maintained | epoxysqualene biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5670-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5670-1 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5670-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

Yeast microsomes increase squalene epoxidation in response to added FAD. FAD occupancy on the specific yeast Erg1 protein remains predicted from homology and the fraction assay. The immediate electron donor remains unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

Squalene substrate and epoxide product, the requirement for oxygen, and the yield of epoxide in the LK2G12 particulate preparation now have direct primary evidence. The record distinguishes the two reported fractionation results. The washed yeast microsomes produced 2,3-oxidosqualene at 21.06 pmol/mg/min with NADPH alone and 27.64 with NADPH plus FAD (76.2% and 100% of the standard assay). FAD alone gave 0.54, and no added cofactor gave 0.23 pmol/mg/min. The authors proposed tight FAD binding to explain activity without added FAD. They assayed microsomal turnover and did not measure flavin occupancy on isolated Erg1. Preserved all five original 1983 NLM scan images, the primary publisher CYP51 reconstitution PDF, two original PMC full bodies and a single NLM author-abstract report of a coupled FPP assay. The remaining genetic papers assessed only as abstracts are excluded from native evidence rows. The reviewed yeast entry assigns FAD (CHEBI:57692) by sequence similarity (ECO:0000250) to human Q14534. Verified the microsomal comparison in the original Table I and the authors’ interpretation on the following printed page.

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

Disposition: The supplement directly affected microsomal activity. Neither that response nor the reviewed homology assignment identifies the immediate electron donor to Erg1.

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
| predecessor | reviews/structured/20261215T143113Z-epoxysqualene-yeast-redox-genetics/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the predecessor major finding and action. The new sources supply positive reaction evidence and sharpen the exact limits of the published donor candidates. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-5670-1; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Squalene substrate and epoxide product, the requirement for oxygen, and the yield of epoxide in the LK2G12 particulate preparation now have direct primary evidence. The record distinguishes the two reported fractionation results. The washed yeast microsomes produced 2,3-oxidosqualene at 21.06 pmol/mg/min with NADPH alone and 27.64 with NADPH plus FAD (76.2% and 100% of the standard assay). FAD alone gave 0.54, and no added cofactor gave 0.23 pmol/mg/min. The authors proposed tight FAD binding to explain activity without added FAD. They assayed microsomal turnover and did not measure flavin occupancy on isolated Erg1. |
| lk2g12-particulate | PMID:6348021 https://pmc.ncbi.nlm.nih.gov/articles/PMC217714/; Printed pp. 488–492, especially Figs. 2 and 3 and Tables 1 and 2. All five original scan images visually inspected. | supports | LK2G12 total particulate converted endogenous labeled squalene to 2,3-oxidosqualene without added squalene. Fig. 3 gives an apparent oxygen Km of 0.38% by volume; competing particulate oxygen use limits attribution. Table 1 recovered activity in the operational 15,000 and 100,000 × g pellets under both conditions. No localized mitochondrial Erg1 protein or donor identity follows. |
| coupled-fpp | PMID:3307781 https://pubmed.ncbi.nlm.nih.gov/3307781/; Original NLM author abstract only, single-record E-utilities XML. | supports | The microsomal route starting with labeled farnesyl diphosphate yielded squalene, epoxide and lanosterol with NADPH preferred to NADH. This coupled readout has a different scope from a squalene-substrate assay. |
| cpr-complementation | PMID:9661017 https://pmc.ncbi.nlm.nih.gov/articles/PMC105679/; Original full article, Methods and Tables 2 and 4 and Fig. 4. | context_only | JL20 compared with JL20D and the CPR, CYP51 and fusion transformants. Whole-cell ergosterol and cell-free [2-14C]mevalonate incorporation into ergosterol cover several enzymes. The separate microsomal substrate assay isolates CYP51 demethylation. The authors infer complementation of several monooxygenases; the measurements leave the Erg1 donor assignment open. |
| purified-cyp51 | PMID:10622712 https://doi.org/10.1016/S0014-5793(99)01548-3; Original publisher PDF, pp. 284–287, §§2.4–2.6, 3.2 and Fig. 3. | context_only | Purified yeast redox proteins supported 14-demethylation of 24-methylene-24,25-dihydrolanosterol by Candida albicans CYP51. Erg1 and squalene lay outside the reconstitution. |
| cellular-pools | PMID:37440478 https://pmc.ncbi.nlm.nih.gov/articles/PMC10471228/; Original PMC full article, strains and media, neutral lipid analysis and Fig. 5B. | context_only | S. cerevisiae CYB5/NCR1 genetics changes squalene, lanosterol and ergosterol pools. The double mutant has less squalene than wild type or either single mutant. The cellular pool comparison cannot distinguish Erg9 synthesis, Erg1 utilization or compensatory sterol regulation. |
| erg1-fad-table | PMID:8358382; Printed p. 350, Table I, yeast microsomal activity by added cofactor, and p. 351, Discussion of the proposed tightly bound FAD. | supports | The washed yeast microsomes produced 2,3-oxidosqualene at 21.06 pmol/mg/min with NADPH alone and 27.64 with NADPH plus FAD (76.2% and 100% of the standard assay). FAD alone gave 0.54, and no added cofactor gave 0.23 pmol/mg/min. The authors proposed tight FAD binding to explain activity without added FAD. They assayed microsomal turnover and did not measure flavin occupancy on isolated Erg1. |
| erg1-fad-inference | UniProtKB:P32476; Reviewed COFACTOR comment, FAD, provenance ECO:0000250 and Q14534. | supports | The reviewed yeast entry assigns FAD (CHEBI:57692) by sequence similarity (ECO:0000250) to human Q14534. |

## Limits And Additional Notes

- The 1983 differential pellets do not establish mitochondrial Erg1 localization. Oxygen Km belongs to the crude particulate system, and its chromatography does not identify the product stereochemistry independently.
- The 1987 report was inspected as an author abstract. The full paper was not obtained and its coupled FPP assay cannot identify the immediate donor.
- The 1998 ER/lipid comparison and biochemical activity in a different LK2G12 preparation have distinct fractionation and strain contexts.
- The cited CPR and CYB5 experiments leave the identities and molecular stoichiometry behind the formal H2A/A pair unresolved.
- The washed microsomal activity response to FAD does not measure protein-bound flavin or the molecular identity and stoichiometry of the immediate electron donor.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-epoxysqualene-yeast-erg1-flavin-occupancy
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of epoxysqualene biosynthesis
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
summary: Yeast microsomes increase squalene epoxidation in response to added FAD.
  FAD occupancy on the specific yeast Erg1 protein remains predicted from homology
  and the fraction assay. The immediate electron donor remains unresolved.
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
  - path: data/pathways/epoxysqualene-biosynthesis.yaml
    sha256: bd1046e854cd5f1d9318471ee8993a489d5c48c3d1c0ffd6bab1eed74ec33d69
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-epoxysqualene-yeast-redox-genetics/review.yaml
    sha256: 07135d6d78310c82966577bf3b000c90d578f29160ee21d4700da2ee9369cd74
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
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
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: bd1046e854cd5f1d9318471ee8993a489d5c48c3d1c0ffd6bab1eed74ec33d69
  summary: The current native record has 29 top-level edges, 0 detailed contexts,
    and 21 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-epoxysqualene-yeast-redox-genetics/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 07135d6d78310c82966577bf3b000c90d578f29160ee21d4700da2ee9369cd74
  summary: Retain the predecessor major finding and action. The new sources supply
    positive reaction evidence and sharpen the exact limits of the published donor
    candidates.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-5670-1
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
  summary: Squalene substrate and epoxide product, the requirement for oxygen, and
    the yield of epoxide in the LK2G12 particulate preparation now have direct primary
    evidence. The record distinguishes the two reported fractionation results. The
    washed yeast microsomes produced 2,3-oxidosqualene at 21.06 pmol/mg/min with NADPH
    alone and 27.64 with NADPH plus FAD (76.2% and 100% of the standard assay). FAD
    alone gave 0.54, and no added cofactor gave 0.23 pmol/mg/min. The authors proposed
    tight FAD binding to explain activity without added FAD. They assayed microsomal
    turnover and did not measure flavin occupancy on isolated Erg1.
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: coupled-fpp
  kind: primary_source
  reference: PMID:3307781 https://pubmed.ncbi.nlm.nih.gov/3307781/
  locator: Original NLM author abstract only, single-record E-utilities XML.
  support: supports
  snapshot_sha256: 686a2ffca089de1e9bc7c025dc5e7da29f8e1c7c8577c3e92edce87c018ed92e
  summary: The microsomal route starting with labeled farnesyl diphosphate yielded
    squalene, epoxide and lanosterol with NADPH preferred to NADH. This coupled readout
    has a different scope from a squalene-substrate assay.
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-cyp51
  kind: primary_source
  reference: PMID:10622712 https://doi.org/10.1016/S0014-5793(99)01548-3
  locator: Original publisher PDF, pp. 284–287, §§2.4–2.6, 3.2 and Fig. 3.
  support: context_only
  snapshot_sha256: 5bc1c1af094d934d7db21d6afcfaa8108c19d4a063747330e8c89df999772a2b
  summary: Purified yeast redox proteins supported 14-demethylation of 24-methylene-24,25-dihydrolanosterol
    by Candida albicans CYP51. Erg1 and squalene lay outside the reconstitution.
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: erg1-fad-table
  kind: primary_source
  reference: PMID:8358382
  locator: Printed p. 350, Table I, yeast microsomal activity by added cofactor, and
    p. 351, Discussion of the proposed tightly bound FAD.
  support: supports
  snapshot_sha256: 490ba689cf321346be174df752147ec1839897dead380b4e0124b1c9d9bd2e4c
  summary: The washed yeast microsomes produced 2,3-oxidosqualene at 21.06 pmol/mg/min
    with NADPH alone and 27.64 with NADPH plus FAD (76.2% and 100% of the standard
    assay). FAD alone gave 0.54, and no added cofactor gave 0.23 pmol/mg/min. The
    authors proposed tight FAD binding to explain activity without added FAD. They
    assayed microsomal turnover and did not measure flavin occupancy on isolated Erg1.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: erg1-fad-inference
  kind: database
  reference: UniProtKB:P32476
  locator: Reviewed COFACTOR comment, FAD, provenance ECO:0000250 and Q14534.
  support: supports
  snapshot_sha256: d6d9440506d919bffbc3d029936b6176c02467cade355e7a2f63984e2ba3ba8f
  summary: The reviewed yeast entry assigns FAD (CHEBI:57692) by sequence similarity
    (ECO:0000250) to human Q14534.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast microsomes increase squalene epoxidation in response to added FAD.
    FAD occupancy on the specific yeast Erg1 protein remains predicted from homology
    and the fraction assay. The immediate electron donor remains unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - native
  - lk2g12-particulate
  - coupled-fpp
  - cpr-complementation
  - purified-cyp51
  - cellular-pools
  - erg1-fad-table
  - erg1-fad-inference
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Squalene substrate and epoxide product, the requirement for oxygen, and
    the yield of epoxide in the LK2G12 particulate preparation now have direct primary
    evidence. The record distinguishes the two reported fractionation results. The
    washed yeast microsomes produced 2,3-oxidosqualene at 21.06 pmol/mg/min with NADPH
    alone and 27.64 with NADPH plus FAD (76.2% and 100% of the standard assay). FAD
    alone gave 0.54, and no added cofactor gave 0.23 pmol/mg/min. The authors proposed
    tight FAD binding to explain activity without added FAD. They assayed microsomal
    turnover and did not measure flavin occupancy on isolated Erg1. Preserved all
    five original 1983 NLM scan images, the primary publisher CYP51 reconstitution
    PDF, two original PMC full bodies and a single NLM author-abstract report of a
    coupled FPP assay. The remaining genetic papers assessed only as abstracts are
    excluded from native evidence rows. The reviewed yeast entry assigns FAD (CHEBI:57692)
    by sequence similarity (ECO:0000250) to human Q14534. Verified the microsomal
    comparison in the original Table I and the authors’ interpretation on the following
    printed page.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - native
  - lk2g12-particulate
  - coupled-fpp
  - cpr-complementation
  - purified-cyp51
  - cellular-pools
  - erg1-fad-table
  - erg1-fad-inference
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
  - erg1-fad-table
  - erg1-fad-inference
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
  - erg1-fad-table
  - erg1-fad-inference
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-epoxysqualene-yeast-redox-genetics
    finding_id: erg1-redox-partner
  disposition_reason: The supplement directly affected microsomal activity. Neither
    that response nor the reviewed homology assignment identifies the immediate electron
    donor to Erg1.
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
- The washed microsomal activity response to FAD does not measure protein-bound flavin
  or the molecular identity and stoichiometry of the immediate electron donor.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-epoxysqualene-yeast-redox-genetics
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
