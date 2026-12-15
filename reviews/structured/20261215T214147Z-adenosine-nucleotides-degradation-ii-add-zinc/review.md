# Scientific successor review of adenosine nucleotides degradation II

- Review: 20261215T214147Z-adenosine-nucleotides-degradation-ii-add-zinc
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

EcoCyc proposes three subunits of XdhABC. The disruption, feeding and construct experiments establish a genetic contribution under specified conditions and leave the composition of the active complex unresolved. XdhA genetics supports purine metabolism. The MG1655 construct resembled the empty-vector control in the reported hypoxanthine-feeding assay. Neither whole-cell experiment measured electron-acceptor specificity of the complex. Specific assignments of Mo-MPT, FAD and iron-sulfur clusters to individual subunits are source inferences. Published molybdenum-cofactor phenotypes also leave the bound chemical identity unresolved. The individual E. coli Add zinc assignment is marked as a prediction.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:SALVADEHYPOX-PWY | data/pathways/adenosine-nucleotides-degradation-ii.yaml | maintained | adenosine nucleotides degradation II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:SALVADEHYPOX-PWY | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:SALVADEHYPOX-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

EcoCyc proposes three subunits of XdhABC. The disruption, feeding and construct experiments establish a genetic contribution under specified conditions and leave the composition of the active complex unresolved. XdhA genetics supports purine metabolism. The MG1655 construct resembled the empty-vector control in the reported hypoxanthine-feeding assay. Neither whole-cell experiment measured electron-acceptor specificity of the complex. Specific assignments of Mo-MPT, FAD and iron-sulfur clusters to individual subunits are source inferences. Published molybdenum-cofactor phenotypes also leave the bound chemical identity unresolved. The individual E. coli Add zinc assignment is marked as a prediction.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

Zhang et al. identify MG1655 as the gene donor and BW25113(F′) as the whole-cell assay host. The three test constructs with little conversion gave 63.6–75.0 mg/L xanthine against an empty-vector result of 68.7 mg/L. The authors report appreciable urate production for the KT2440 comparator alone. These observations bound the assigned E. coli activities without identifying an individual enzyme rate. The 2022 experiment starts with hypoxanthine. The earlier W3110 genetics, the 2025 native MG1655 xanthine-feeding deletion comparison, and the MocA cofactor genetics in the predecessor answer different questions. The source-defined oxidative equations retain their exact material roles. One study measured colorimetric interference and the other supplied zinc during recombinant expression. Neither study reports direct zinc-to-protein stoichiometry.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:SALVADEHYPOX-PWY.

The pathway page and KGX export now distinguish 9 indirect assignments, including the individual Add zinc annotation, as predictions. Keep the prior XdhABC issue open. The controlled feeding assay supplies comparative strain-level evidence for one plausible route and does not resolve acceptor preference, complex assembly or cofactor identity.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### xdhabc-physiological-support: Physiological acceptor and cofactor of E. coli XdhABC remain unresolved

major / open / confirmed; issue key: adenosine-degradation-bacteria-20261213-xdhabc-physiological-support.

Evidence now distinguishes a negative whole-cell MG1655-gene construct comparison in hypoxanthine-fed BW25113(F′) from positive xdhA-dependent xanthine consumption in anaerobic MG1655. Neither isolates the active complex, tests its electron acceptor or establishes its bound molybdenum cofactor.

## Recommended Actions And Acceptance Checks

### resolve-xdhabc-physiological-support

Find a direct acceptor or cofactor measurement on native or verified reconstituted E. coli XdhABC. Keep strain, input substrate and readout explicit when comparing purified-protein, feeding and deletion experiments.

- Retain exact inspected source bytes, claim-specific locators and preparation or structure identity.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/adenosine-nucleotides-degradation-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 106 top-level edges, 0 detailed contexts, and 52 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-adenosine-xdhabc-strain-feeding/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The pathway page and KGX export now distinguish 9 indirect assignments, including the individual Add zinc annotation, as predictions. Keep the prior XdhABC issue open. The controlled feeding assay supplies comparative strain-level evidence for one plausible route and does not resolve acceptor preference, complex assembly or cofactor identity. |
| projection | Final generated record page and KGX export for MetaCyc:SALVADEHYPOX-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Zhang et al. identify MG1655 as the gene donor and BW25113(F′) as the whole-cell assay host. The three test constructs with little conversion gave 63.6–75.0 mg/L xanthine against an empty-vector result of 68.7 mg/L. The authors report appreciable urate production for the KT2440 comparator alone. These observations bound the assigned E. coli activities without identifying an individual enzyme rate. |
| mg1655-feeding | PMID:35488433; DOI:10.1002/bit.28126; Wiley original publisher PDF, Methods §§2.2–2.3, strain and plasmid entries in Table 1, Results §3.1 on pp. 2523–2524, and original Figure 3 pixels. | supports | The MG1655 xdhABC construct gave control-level xanthine in a whole-cell hypoxanthine-feeding assay. The positive comparator used P. putida genes. The overall readout did not isolate the second reaction or test the physiological electron acceptor. |
| add-zinc-source-1 | PMID:25580842; Figure 1, expression and purification of ADA, and Table 2 including the absorbance normalization footnote. | supports | The Add gene came from E. coli 1655 and was expressed in BL21(DE3). Purified enzyme showed 15.5 U/mg. Adding 10 mM ZnCl₂ gave 124.5% of the complete color assay signal for 2 mM adenosine in water. The authors measured medium interference, without determining zinc occupancy or the activity of metal-depleted Add. |
| add-zinc-source-2 | PMID:42352227; Methods, purification of E. coli AdeC and Add; Figure 4B (Add preparation), Figure 5B (TLC) and Figure 6B (HPLC). | supports | A recombinant E. coli Add preparation obtained after zinc sulfate addition to the expression culture converted adenosine and N6-methyladenosine into inosine. TLC and HPLC distinguished these substrates from the dimethyl compound. The experiment did not compare zinc depletion and reconstitution of purified Add. |

## Limits And Additional Notes

- Scientific self-review. Supplementary Figure S4 was not available for direct inspection. The range for the three constructs comes from the main text, so an individual value is not assigned to ZFJ13.
- The whole-cell experiment did not assay purified XdhABC, an isolated xanthine-fed second step, assembly, cofactors, NAD preference or a physiological electron partner.
- The 2022 result does not measure all culture conditions. Protein and cofactor assignments in the immutable predecessor retain their original evidence grades.
- The E. coli Add zinc cofactor and one-ion-per-subunit assignment are predicted by HAMAP MF_00540. Zinc affected a coupled color readout in one study and was supplied to the expression culture in another. These experiments establish adenosine deamination but leave the native metal and its occupancy unresolved.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-adenosine-nucleotides-degradation-ii-add-zinc
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of adenosine nucleotides degradation II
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
summary: EcoCyc proposes three subunits of XdhABC. The disruption, feeding and construct
  experiments establish a genetic contribution under specified conditions and leave
  the composition of the active complex unresolved. XdhA genetics supports purine
  metabolism. The MG1655 construct resembled the empty-vector control in the reported
  hypoxanthine-feeding assay. Neither whole-cell experiment measured electron-acceptor
  specificity of the complex. Specific assignments of Mo-MPT, FAD and iron-sulfur
  clusters to individual subunits are source inferences. Published molybdenum-cofactor
  phenotypes also leave the bound chemical identity unresolved. The individual E.
  coli Add zinc assignment is marked as a prediction.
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
  - path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    sha256: 64f6182f1c9cc3acdad65b32e762b2273f7ac4e046b46e7f1566ae436c0bb38b
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-adenosine-xdhabc-strain-feeding/review.yaml
    sha256: 630e3375cd6cca3e5c3b04b04615bbd8af519e27180283c02f3ac16f2229ae1e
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
- target_id: MetaCyc:SALVADEHYPOX-PWY
  path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
  label: adenosine nucleotides degradation II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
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
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/adenosine-nucleotides-degradation-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 64f6182f1c9cc3acdad65b32e762b2273f7ac4e046b46e7f1566ae436c0bb38b
  summary: The current native record has 106 top-level edges, 0 detailed contexts,
    and 52 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-adenosine-xdhabc-strain-feeding/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 630e3375cd6cca3e5c3b04b04615bbd8af519e27180283c02f3ac16f2229ae1e
  summary: The pathway page and KGX export now distinguish 9 indirect assignments,
    including the individual Add zinc annotation, as predictions. Keep the prior XdhABC
    issue open. The controlled feeding assay supplies comparative strain-level evidence
    for one plausible route and does not resolve acceptor preference, complex assembly
    or cofactor identity.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:SALVADEHYPOX-PWY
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
  summary: Zhang et al. identify MG1655 as the gene donor and BW25113(F′) as the whole-cell
    assay host. The three test constructs with little conversion gave 63.6–75.0 mg/L
    xanthine against an empty-vector result of 68.7 mg/L. The authors report appreciable
    urate production for the KT2440 comparator alone. These observations bound the
    assigned E. coli activities without identifying an individual enzyme rate.
- evidence_id: mg1655-feeding
  kind: primary_source
  reference: PMID:35488433; DOI:10.1002/bit.28126
  snapshot_sha256: 60a8afafb8f2c0ba830e7294cb9e0bf0f888c559368a7943be61a8288e68dc9c
  locator: Wiley original publisher PDF, Methods §§2.2–2.3, strain and plasmid entries
    in Table 1, Results §3.1 on pp. 2523–2524, and original Figure 3 pixels.
  support: supports
  summary: The MG1655 xdhABC construct gave control-level xanthine in a whole-cell
    hypoxanthine-feeding assay. The positive comparator used P. putida genes. The
    overall readout did not isolate the second reaction or test the physiological
    electron acceptor.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: add-zinc-source-1
  kind: primary_source
  reference: PMID:25580842
  locator: Figure 1, expression and purification of ADA, and Table 2 including the
    absorbance normalization footnote.
  summary: The Add gene came from E. coli 1655 and was expressed in BL21(DE3). Purified
    enzyme showed 15.5 U/mg. Adding 10 mM ZnCl₂ gave 124.5% of the complete color
    assay signal for 2 mM adenosine in water. The authors measured medium interference,
    without determining zinc occupancy or the activity of metal-depleted Add.
  snapshot_sha256: 9fd2aa4fa935686079ffc3f84c4d48dbf5088930ee2d7fbc9f79c48d84848ffa
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: add-zinc-source-2
  kind: primary_source
  reference: PMID:42352227
  locator: Methods, purification of E. coli AdeC and Add; Figure 4B (Add preparation),
    Figure 5B (TLC) and Figure 6B (HPLC).
  summary: A recombinant E. coli Add preparation obtained after zinc sulfate addition
    to the expression culture converted adenosine and N6-methyladenosine into inosine.
    TLC and HPLC distinguished these substrates from the dimethyl compound. The experiment
    did not compare zinc depletion and reconstitution of purified Add.
  snapshot_sha256: acb460eefd64678cd421f064b0d1ac364bf34087e78c42423d54141679ddc2ae
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: EcoCyc proposes three subunits of XdhABC. The disruption, feeding and construct
    experiments establish a genetic contribution under specified conditions and leave
    the composition of the active complex unresolved. XdhA genetics supports purine
    metabolism. The MG1655 construct resembled the empty-vector control in the reported
    hypoxanthine-feeding assay. Neither whole-cell experiment measured electron-acceptor
    specificity of the complex. Specific assignments of Mo-MPT, FAD and iron-sulfur
    clusters to individual subunits are source inferences. Published molybdenum-cofactor
    phenotypes also leave the bound chemical identity unresolved. The individual E.
    coli Add zinc assignment is marked as a prediction.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - mg1655-feeding
  - add-zinc-source-1
  - add-zinc-source-2
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Zhang et al. identify MG1655 as the gene donor and BW25113(F′) as the whole-cell
    assay host. The three test constructs with little conversion gave 63.6–75.0 mg/L
    xanthine against an empty-vector result of 68.7 mg/L. The authors report appreciable
    urate production for the KT2440 comparator alone. These observations bound the
    assigned E. coli activities without identifying an individual enzyme rate. The
    2022 experiment starts with hypoxanthine. The earlier W3110 genetics, the 2025
    native MG1655 xanthine-feeding deletion comparison, and the MocA cofactor genetics
    in the predecessor answer different questions. The source-defined oxidative equations
    retain their exact material roles. One study measured colorimetric interference
    and the other supplied zinc during recombinant expression. Neither study reports
    direct zinc-to-protein stoichiometry.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - mg1655-feeding
  - add-zinc-source-1
  - add-zinc-source-2
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The pathway page and KGX export now distinguish 9 indirect assignments,
    including the individual Add zinc annotation, as predictions. Keep the prior XdhABC
    issue open. The controlled feeding assay supplies comparative strain-level evidence
    for one plausible route and does not resolve acceptor preference, complex assembly
    or cofactor identity.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - mg1655-feeding
  - add-zinc-source-1
  - add-zinc-source-2
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - projection
findings:
- finding_id: xdhabc-physiological-support
  issue_key: adenosine-degradation-bacteria-20261213-xdhabc-physiological-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Physiological acceptor and cofactor of E. coli XdhABC remain unresolved
  description: Evidence now distinguishes a negative whole-cell MG1655-gene construct
    comparison in hypoxanthine-fed BW25113(F′) from positive xdhA-dependent xanthine
    consumption in anaerobic MG1655. Neither isolates the active complex, tests its
    electron acceptor or establishes its bound molybdenum cofactor.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - mg1655-feeding
  - add-zinc-source-1
  - add-zinc-source-2
  - predecessor
  normalization_reason: A strain-level product readout cannot determine turnover,
    acceptor identity or cofactor occupancy for the purified complex.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000111Z-adenosine-degradation-bacteria-causal-graph
    finding_id: xdhabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-adenosine-xdhabc-strain-feeding
    finding_id: xdhabc-physiological-support
actions:
- action_id: resolve-xdhabc-physiological-support
  description: Find a direct acceptor or cofactor measurement on native or verified
    reconstituted E. coli XdhABC. Keep strain, input substrate and readout explicit
    when comparing purified-protein, feeding and deletion experiments.
  finding_ids:
  - xdhabc-physiological-support
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected source bytes, claim-specific locators and preparation or
    structure identity.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- Scientific self-review. Supplementary Figure S4 was not available for direct inspection.
  The range for the three constructs comes from the main text, so an individual value
  is not assigned to ZFJ13.
- The whole-cell experiment did not assay purified XdhABC, an isolated xanthine-fed
  second step, assembly, cofactors, NAD preference or a physiological electron partner.
- The 2022 result does not measure all culture conditions. Protein and cofactor assignments
  in the immutable predecessor retain their original evidence grades.
- The E. coli Add zinc cofactor and one-ion-per-subunit assignment are predicted by
  HAMAP MF_00540. Zinc affected a coupled color readout in one study and was supplied
  to the expression culture in another. These experiments establish adenosine deamination
  but leave the native metal and its occupancy unresolved.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-adenosine-xdhabc-strain-feeding
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
