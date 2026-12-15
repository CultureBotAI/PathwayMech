# Scientific successor review of L-threonine degradation III (to methylglyoxal)

- Review: 20261215T214147Z-threonine-k12-amine-oxidase-metals
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The EcoCyc hypothesis places aminoacetone oxidation downstream of the measured threonine branch. The K-12 medium accumulated aminoacetone and the terminal conversion to methylglyoxal was not observed in these experiments. The correction replaces the homology-only zinc cofactor assignment with evidence of zinc inhibition in the purified preparation. The native copper and calcium results remain distinct from manganese supplementation and inferred manganese occupancy.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:THRDLCTCAT-PWY | data/pathways/l-threonine-degradation-iii.yaml | maintained | L-threonine degradation III (to methylglyoxal) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:THRDLCTCAT-PWY | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:THRDLCTCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

The EcoCyc hypothesis places aminoacetone oxidation downstream of the measured threonine branch. The K-12 medium accumulated aminoacetone and the terminal conversion to methylglyoxal was not observed in these experiments. The correction replaces the homology-only zinc cofactor assignment with evidence of zinc inhibition in the purified preparation. The native copper and calcium results remain distinct from manganese supplementation and inferred manganese occupancy.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

Two chemical perturbations now target the TdcC threonine-uptake process. SstT activity evidence separately identifies the serine substrate, sodium gradient, ionophores, threonine competitor and expression conditions. The source-defined terminal oxidation retains its existing evidence boundary. Purified E. coli amine oxidase expressed in JM109 was assayed with β-phenylethylamine and coupled peroxide detection. Zn-substituted enzyme showed no detectable turnover (kcat detection limit 1.2 × 10⁻⁵ s⁻¹). Table 1 reports 1.05 ± 0.01 Cu per wild-type subunit. The Results report Zn inactivity. Tables 1 and 2 give no Zn stoichiometry or Zn rate row. Excess manganese, calcium, magnesium or strontium restored substantial activity and abolished the lag in EDTA-treated enzyme. Figure 5 compares 3 mM additions with untreated and EDTA-treated enzyme. The authors assign calcium to the two peripheral sites in native enzyme. Their supplementation assay does not establish the proposed one manganese per untreated subunit. The original p. 4291 TdcC preparation measured L-threonine uptake after energy perturbations. Kim et al. Figure 7 measured radiolabeled serine uptake in His8-SstT vesicles. Ogawa et al. described culture-dependent expression and serine-uptake changes. Each statement identifies its strain and experimental endpoint. The E. coli enzyme study, its Figure 5 metal comparison and the individual P46883 cofactor annotations distinguish activity from occupancy.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:THRDLCTCAT-PWY.

The pathway page and KGX export now distinguish 3 indirect assignments as predictions. The major terminal-pathway finding remains open. The new observations establish threonine-associated aminoacetone production and extracellular occurrence in the mutant. An identified E. coli oxidase, direct relevant product measurements, and substrate transfer to the periplasm remain unresolved.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### terminal-pathway-evidence: The source-defined terminal step remains experimentally unverified in E. coli

major / open / confirmed; issue key: threonine-degradation-iii-terminal-evidence-20261213.

The affirmative TynA catalyst triple is removed, and EcoCyc’s hypothesis and evidence code remain attached to the terminal reaction’s membership. The SBD-76 medium accumulated a small aminoacetone pool during threonine consumption. W-1485 and mutant growth and extract experiments provide no direct TynA substrate, oxidation product or periplasmic-transfer measurement. The complete terminal route remains unresolved.

Disposition: The direct metal study measured β-phenylethylamine turnover in a defined TynA preparation. It did not identify a catalyst for the terminal aminoacetone transformation.

## Recommended Actions And Acceptance Checks

### resolve-terminal-step

Seek a strain-identified E. coli enzyme/substrate assay with directly measured terminal products and evidence of substrate delivery. Preserve both the measured SBD-76 observations and the EcoCyc hypothesis at their actual scopes.

- Verify exact organism, enzyme identity, substrate/product measurement and preparation.
- Distinguish named enzyme activity from washed-cell oxygen consumption in another organism.
- Resolve or explicitly retain the compartment-transfer gap.
- Repeat native curation, required gates and scientific review after any supported change.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-threonine-degradation-iii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 108 top-level edges, 0 detailed contexts, and 85 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T184330Z-threonine-sbd76-aminoacetone/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The pathway page and KGX export now distinguish 3 indirect assignments as predictions. The major terminal-pathway finding remains open. The new observations establish threonine-associated aminoacetone production and extracellular occurrence in the mutant. An identified E. coli oxidase, direct relevant product measurements, and substrate transfer to the periplasm remain unresolved. |
| projection | Final generated record page and KGX export for MetaCyc:THRDLCTCAT-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Two chemical perturbations now target the TdcC threonine-uptake process. SstT activity evidence separately identifies the serine substrate, sodium gradient, ionophores, threonine competitor and expression conditions. The source-defined terminal oxidation retains its existing evidence boundary. Purified E. coli amine oxidase expressed in JM109 was assayed with β-phenylethylamine and coupled peroxide detection. Zn-substituted enzyme showed no detectable turnover (kcat detection limit 1.2 × 10⁻⁵ s⁻¹). Table 1 reports 1.05 ± 0.01 Cu per wild-type subunit. The Results report Zn inactivity. Tables 1 and 2 give no Zn stoichiometry or Zn rate row. Excess manganese, calcium, magnesium or strontium restored substantial activity and abolished the lag in EDTA-treated enzyme. Figure 5 compares 3 mM additions with untreated and EDTA-treated enzyme. The authors assign calcium to the two peripheral sites in native enzyme. Their supplementation assay does not establish the proposed one manganese per untreated subunit. |
| sbd-p273 | PMID:6413491; Printed p. 273, abstract and bacterial strains. | supports | SBD-76 was selected from K-12 W-1485. The authors describe its extracellular aminoacetone observation separately from their extract conversion measurements. |
| sbd-p276 | PMID:6413491; Printed p. 276, Results and Table 3. | supports | SBD-76 culture media under two threonine conditions contained aminoacetone. The separate time-course narrative reports micromolar aminoacetone and millimolar glycine. |
| sbd-p277 | PMID:6413491; Printed p. 277, Fig. 1 caption, aminoacetone-utilization Results and Table 4. | supports | Figure 1 explicitly measures material in the medium. The separate parent and mutant preparations showed no detectable aminoacetone depletion. Omitting CoA from a mutant extract shifted product formation towards aminoacetone. |
| sbd-p278 | PMID:6413491; Printed p. 278, Discussion, threonine catabolism in SBD-76. | supports | The authors interpret the growth and extract results as evidence that aminoacetone accumulated as a by-product of threonine catabolism under the tested conditions. |
| sbd-correction | DOI:10.1128/jb.158.1.396-396.1984; Authors’ correction, p. 396, complete notice. | supports | The authors distinguish their mutant and quantitative extract assay from the separately derived cells in the earlier study. |
| sbd-enz | EcoCyc:AMACETOXID-ENZRXN; Enzymatic-Reaction/enzyme and evidence code EV-AS-NAS. | supports | EcoCyc records the TynA association as a hypothesis. This source assertion is retained on the pathway-membership edge. |
| sbd-pw | EcoCyc:THRDLCTCAT-PWY; Pathway/comment and AMACETOXID-RXN reaction entry. | supports | The source includes the terminal reaction in the proposed route and explicitly qualifies its E. coli enzyme assignment. |
| tdcc-cell-energetics | PMID:2115866; Printed p. 4291, Characterization of transport system, energy-coupling paragraph. | supports | CCCP and KCN reduced threonine uptake in whole cells. The measured process was sensitive to changes in cellular energetics. |
| sstt-transport-energetics | PMID:12097162; Pp. 72–73, WAT9 constructs and assays. Pp. 75–76, Figures 6–8 and corresponding results. | supports | The His8 preparation transported serine under an imposed sodium gradient. Valinomycin enhanced uptake through a membrane-potential effect, monensin dissipated the gradient, and threonine competed for the serine signal. |
| sstt-growth-expression | PMID:9852024; Results, Effect of tryptophan on expression of sstT, including the uptake and Northern observations reported as data not shown. | supports | Tryptophan in the growth medium lowered serine transport in WAT9/pMST3 and sstT expression in W3133-2 and WAT9/pMST321. The paper leaves open whether tryptophan or a metabolite mediates repression. |
| tyna-metal-substitution | PMID:20052994 https://pmc.ncbi.nlm.nih.gov/articles/PMC2817917/; Experimental Procedures, enzyme purification and activity assays; Results, copper removal and reconstitution, text immediately before Tables 1 and 2; Conclusions. | supports | Purified E. coli amine oxidase expressed in JM109 was assayed with β-phenylethylamine and coupled peroxide detection. Zn-substituted enzyme showed no detectable turnover (kcat detection limit 1.2 × 10⁻⁵ s⁻¹). Table 1 reports 1.05 ± 0.01 Cu per wild-type subunit. The Results report Zn inactivity. Tables 1 and 2 give no Zn stoichiometry or Zn rate row. |
| tyna-peripheral-metal-controls | PMID:20052994 https://pmc.ncbi.nlm.nih.gov/articles/PMC2817917/; Results, Roles of Peripheral Metal Sites, Solution Studies, Figure 5; Crystallographic Studies, Figure 6; Discussion of 1OAC and the two peripheral metal sites. | supports | Excess manganese, calcium, magnesium or strontium restored substantial activity and abolished the lag in EDTA-treated enzyme. Figure 5 compares 3 mM additions with untreated and EDTA-treated enzyme. The authors assign calcium to the two peripheral sites in native enzyme. Their supplementation assay does not establish the proposed one manganese per untreated subunit. At 3 mM added zinc, Figure 5 shows loss of detectable β-phenylethylamine oxidation. The peripheral-metal experiment did not localize bound zinc. The authors proposed binding near the active-site base as one possible explanation. Reoxidation of chemically reduced TPQ in Zn-substituted enzyme was a separate readout without sustained amine turnover. |

## Limits And Additional Notes

- The aminoacetone measurements do not resolve protonation state, a transporter or the periplasmic pool. The charged chemical term comes from the formal Rhea equations.
- The negative growth and colorimetric extract results are limited to the tested material and conditions. They do not measure purified TynA activity.
- The complete E. coli route to methylglyoxal is source-defined and still lacks direct terminal enzymology.
- The TdcC assays leave the proton-to-substrate ratio unresolved. The purified SstT experiment measured serine uptake and threonine competition. The growth-medium experiment does not identify the effector underlying the sstT expression response.
- Figure 5 compares supplemented purified enzyme. Its zinc inhibition does not establish a peripheral zinc site, and its manganese rescue does not establish native manganese stoichiometry. The assay did not use aminoacetone.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-threonine-k12-amine-oxidase-metals
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-threonine degradation III (to methylglyoxal)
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
summary: The EcoCyc hypothesis places aminoacetone oxidation downstream of the measured
  threonine branch. The K-12 medium accumulated aminoacetone and the terminal conversion
  to methylglyoxal was not observed in these experiments. The correction replaces
  the homology-only zinc cofactor assignment with evidence of zinc inhibition in the
  purified preparation. The native copper and calcium results remain distinct from
  manganese supplementation and inferred manganese occupancy.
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
  - path: data/pathways/l-threonine-degradation-iii.yaml
    sha256: 3fff93cbdc45bf74e18e3ee2710c7338f226667f0f084c5e697dd954d58e01c6
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T184330Z-threonine-sbd76-aminoacetone/review.yaml
    sha256: 72fd6240cb745c407e3e560aa662b6350e670e92badc2ea02a7c0e0a60c41570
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
- target_id: MetaCyc:THRDLCTCAT-PWY
  path: data/pathways/l-threonine-degradation-iii.yaml
  label: L-threonine degradation III (to methylglyoxal)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:THRDLCTCAT-PWY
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
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-threonine-degradation-iii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 3fff93cbdc45bf74e18e3ee2710c7338f226667f0f084c5e697dd954d58e01c6
  summary: The current native record has 108 top-level edges, 0 detailed contexts,
    and 85 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T184330Z-threonine-sbd76-aminoacetone/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 72fd6240cb745c407e3e560aa662b6350e670e92badc2ea02a7c0e0a60c41570
  summary: The pathway page and KGX export now distinguish 3 indirect assignments
    as predictions. The major terminal-pathway finding remains open. The new observations
    establish threonine-associated aminoacetone production and extracellular occurrence
    in the mutant. An identified E. coli oxidase, direct relevant product measurements,
    and substrate transfer to the periplasm remain unresolved.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:THRDLCTCAT-PWY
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
  summary: Two chemical perturbations now target the TdcC threonine-uptake process.
    SstT activity evidence separately identifies the serine substrate, sodium gradient,
    ionophores, threonine competitor and expression conditions. The source-defined
    terminal oxidation retains its existing evidence boundary. Purified E. coli amine
    oxidase expressed in JM109 was assayed with β-phenylethylamine and coupled peroxide
    detection. Zn-substituted enzyme showed no detectable turnover (kcat detection
    limit 1.2 × 10⁻⁵ s⁻¹). Table 1 reports 1.05 ± 0.01 Cu per wild-type subunit. The
    Results report Zn inactivity. Tables 1 and 2 give no Zn stoichiometry or Zn rate
    row. Excess manganese, calcium, magnesium or strontium restored substantial activity
    and abolished the lag in EDTA-treated enzyme. Figure 5 compares 3 mM additions
    with untreated and EDTA-treated enzyme. The authors assign calcium to the two
    peripheral sites in native enzyme. Their supplementation assay does not establish
    the proposed one manganese per untreated subunit.
- evidence_id: sbd-p273
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 273, abstract and bacterial strains.
  summary: SBD-76 was selected from K-12 W-1485. The authors describe its extracellular
    aminoacetone observation separately from their extract conversion measurements.
  support: supports
  snapshot_sha256: eb47b1920a2f3114860209ce63416e1b2a141d795718dc88dd48b4e514f8d8bb
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-p276
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 276, Results and Table 3.
  summary: SBD-76 culture media under two threonine conditions contained aminoacetone.
    The separate time-course narrative reports micromolar aminoacetone and millimolar
    glycine.
  support: supports
  snapshot_sha256: dfc3a688f9f7c4f8554e1cf9f958a67574843a27a4016219b38837263cd357b0
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-p277
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 277, Fig. 1 caption, aminoacetone-utilization Results and Table
    4.
  summary: Figure 1 explicitly measures material in the medium. The separate parent
    and mutant preparations showed no detectable aminoacetone depletion. Omitting
    CoA from a mutant extract shifted product formation towards aminoacetone.
  support: supports
  snapshot_sha256: 9d22c6d3409d808e83165ea01b3a06749a418df3325f9050c3185054e999adc6
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-p278
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 278, Discussion, threonine catabolism in SBD-76.
  summary: The authors interpret the growth and extract results as evidence that aminoacetone
    accumulated as a by-product of threonine catabolism under the tested conditions.
  support: supports
  snapshot_sha256: 21c04478709c33d67c1437fbd3c0993d4424f4d832ca55dcf8a394c05e14d7b0
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-correction
  kind: primary_source
  reference: DOI:10.1128/jb.158.1.396-396.1984
  locator: Authors’ correction, p. 396, complete notice.
  summary: The authors distinguish their mutant and quantitative extract assay from
    the separately derived cells in the earlier study.
  support: supports
  snapshot_sha256: 41a73c7c7a8e28bcc7f27fb9aeb1a5083ba8bc9dcc2197e0c36e6f92061d4f95
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-enz
  kind: database
  reference: EcoCyc:AMACETOXID-ENZRXN
  locator: Enzymatic-Reaction/enzyme and evidence code EV-AS-NAS.
  summary: EcoCyc records the TynA association as a hypothesis. This source assertion
    is retained on the pathway-membership edge.
  support: supports
  snapshot_sha256: 97bbbc8306cb29a7d719b868b2a190ae6bfc6d23363fcfcd1b6ffa3c1d4f7717
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-pw
  kind: database
  reference: EcoCyc:THRDLCTCAT-PWY
  locator: Pathway/comment and AMACETOXID-RXN reaction entry.
  summary: The source includes the terminal reaction in the proposed route and explicitly
    qualifies its E. coli enzyme assignment.
  support: supports
  snapshot_sha256: f42b5687ed3db643d4005f398107a2d1c6736963010bb8d53ead9934d9d65f0d
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tdcc-cell-energetics
  kind: primary_source
  reference: PMID:2115866
  locator: Printed p. 4291, Characterization of transport system, energy-coupling
    paragraph.
  snapshot_sha256: aeb2925f3f3f459c0f6eee56ab50cb649f418a79dc0315edfb953584089e9f2f
  support: supports
  summary: CCCP and KCN reduced threonine uptake in whole cells. The measured process
    was sensitive to changes in cellular energetics.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sstt-transport-energetics
  kind: primary_source
  reference: PMID:12097162
  locator: Pp. 72–73, WAT9 constructs and assays. Pp. 75–76, Figures 6–8 and corresponding
    results.
  snapshot_sha256: 17ffea616538780bbf63beef2e731bc5a2dd04ec5d6b7694446b8d95307eebc4
  support: supports
  summary: The His8 preparation transported serine under an imposed sodium gradient.
    Valinomycin enhanced uptake through a membrane-potential effect, monensin dissipated
    the gradient, and threonine competed for the serine signal.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sstt-growth-expression
  kind: primary_source
  reference: PMID:9852024
  locator: Results, Effect of tryptophan on expression of sstT, including the uptake
    and Northern observations reported as data not shown.
  snapshot_sha256: 183e565ea24389f4244ca53d63f9dbdfbed81989a2e148fa0918101e7716f83c
  support: supports
  summary: Tryptophan in the growth medium lowered serine transport in WAT9/pMST3
    and sstT expression in W3133-2 and WAT9/pMST321. The paper leaves open whether
    tryptophan or a metabolite mediates repression.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tyna-metal-substitution
  kind: primary_source
  reference: PMID:20052994 https://pmc.ncbi.nlm.nih.gov/articles/PMC2817917/
  locator: Experimental Procedures, enzyme purification and activity assays; Results,
    copper removal and reconstitution, text immediately before Tables 1 and 2; Conclusions.
  support: supports
  snapshot_sha256: ff8f3fc06dc9c829a5228a6a87ead08aa19d52254e6e9ac3ebd702febe6beda7
  summary: Purified E. coli amine oxidase expressed in JM109 was assayed with β-phenylethylamine
    and coupled peroxide detection. Zn-substituted enzyme showed no detectable turnover
    (kcat detection limit 1.2 × 10⁻⁵ s⁻¹). Table 1 reports 1.05 ± 0.01 Cu per wild-type
    subunit. The Results report Zn inactivity. Tables 1 and 2 give no Zn stoichiometry
    or Zn rate row.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tyna-peripheral-metal-controls
  kind: primary_source
  reference: PMID:20052994 https://pmc.ncbi.nlm.nih.gov/articles/PMC2817917/
  locator: Results, Roles of Peripheral Metal Sites, Solution Studies, Figure 5; Crystallographic
    Studies, Figure 6; Discussion of 1OAC and the two peripheral metal sites.
  support: supports
  snapshot_sha256: ff8f3fc06dc9c829a5228a6a87ead08aa19d52254e6e9ac3ebd702febe6beda7
  summary: Excess manganese, calcium, magnesium or strontium restored substantial
    activity and abolished the lag in EDTA-treated enzyme. Figure 5 compares 3 mM
    additions with untreated and EDTA-treated enzyme. The authors assign calcium to
    the two peripheral sites in native enzyme. Their supplementation assay does not
    establish the proposed one manganese per untreated subunit. At 3 mM added zinc,
    Figure 5 shows loss of detectable β-phenylethylamine oxidation. The peripheral-metal
    experiment did not localize bound zinc. The authors proposed binding near the
    active-site base as one possible explanation. Reoxidation of chemically reduced
    TPQ in Zn-substituted enzyme was a separate readout without sustained amine turnover.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The EcoCyc hypothesis places aminoacetone oxidation downstream of the measured
    threonine branch. The K-12 medium accumulated aminoacetone and the terminal conversion
    to methylglyoxal was not observed in these experiments. The correction replaces
    the homology-only zinc cofactor assignment with evidence of zinc inhibition in
    the purified preparation. The native copper and calcium results remain distinct
    from manganese supplementation and inferred manganese occupancy.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - native
  - sbd-p273
  - sbd-p276
  - sbd-p277
  - sbd-p278
  - sbd-correction
  - sbd-enz
  - sbd-pw
  - tdcc-cell-energetics
  - sstt-transport-energetics
  - sstt-growth-expression
  - tyna-metal-substitution
  - tyna-peripheral-metal-controls
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Two chemical perturbations now target the TdcC threonine-uptake process.
    SstT activity evidence separately identifies the serine substrate, sodium gradient,
    ionophores, threonine competitor and expression conditions. The source-defined
    terminal oxidation retains its existing evidence boundary. Purified E. coli amine
    oxidase expressed in JM109 was assayed with β-phenylethylamine and coupled peroxide
    detection. Zn-substituted enzyme showed no detectable turnover (kcat detection
    limit 1.2 × 10⁻⁵ s⁻¹). Table 1 reports 1.05 ± 0.01 Cu per wild-type subunit. The
    Results report Zn inactivity. Tables 1 and 2 give no Zn stoichiometry or Zn rate
    row. Excess manganese, calcium, magnesium or strontium restored substantial activity
    and abolished the lag in EDTA-treated enzyme. Figure 5 compares 3 mM additions
    with untreated and EDTA-treated enzyme. The authors assign calcium to the two
    peripheral sites in native enzyme. Their supplementation assay does not establish
    the proposed one manganese per untreated subunit. The original p. 4291 TdcC preparation
    measured L-threonine uptake after energy perturbations. Kim et al. Figure 7 measured
    radiolabeled serine uptake in His8-SstT vesicles. Ogawa et al. described culture-dependent
    expression and serine-uptake changes. Each statement identifies its strain and
    experimental endpoint. The E. coli enzyme study, its Figure 5 metal comparison
    and the individual P46883 cofactor annotations distinguish activity from occupancy.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - native
  - sbd-p273
  - sbd-p276
  - sbd-p277
  - sbd-p278
  - sbd-correction
  - sbd-enz
  - sbd-pw
  - tdcc-cell-energetics
  - sstt-transport-energetics
  - sstt-growth-expression
  - tyna-metal-substitution
  - tyna-peripheral-metal-controls
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The pathway page and KGX export now distinguish 3 indirect assignments
    as predictions. The major terminal-pathway finding remains open. The new observations
    establish threonine-associated aminoacetone production and extracellular occurrence
    in the mutant. An identified E. coli oxidase, direct relevant product measurements,
    and substrate transfer to the periplasm remain unresolved.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - native
  - sbd-p273
  - sbd-p276
  - sbd-p277
  - sbd-p278
  - sbd-correction
  - sbd-enz
  - sbd-pw
  - tdcc-cell-energetics
  - sstt-transport-energetics
  - sstt-growth-expression
  - tyna-metal-substitution
  - tyna-peripheral-metal-controls
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - projection
findings:
- finding_id: terminal-pathway-evidence
  issue_key: threonine-degradation-iii-terminal-evidence-20261213
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The source-defined terminal step remains experimentally unverified in E.
    coli
  description: The affirmative TynA catalyst triple is removed, and EcoCyc’s hypothesis
    and evidence code remain attached to the terminal reaction’s membership. The SBD-76
    medium accumulated a small aminoacetone pool during threonine consumption. W-1485
    and mutant growth and extract experiments provide no direct TynA substrate, oxidation
    product or periplasmic-transfer measurement. The complete terminal route remains
    unresolved.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  field_paths:
  - mechanistic_edges[thr-iii-026]
  - mechanistic_edges[thr-iii-028]
  - description
  evidence_ids:
  - native
  - sbd-p273
  - sbd-p276
  - sbd-p277
  - sbd-p278
  - sbd-correction
  - sbd-enz
  - sbd-pw
  - tdcc-cell-energetics
  - sstt-transport-energetics
  - sstt-growth-expression
  - tyna-metal-substitution
  - tyna-peripheral-metal-controls
  - predecessor
  normalization_reason: The experimental pool and direct edit resolve the inaccurate
    affirmative catalyst representation. Source-defined reaction chemistry remains
    traceable, while native terminal oxidation and substrate delivery still require
    direct evidence.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T094359Z-threonine-degradation-iii-bacteria-causal-graph
    finding_id: terminal-pathway-evidence
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-threonine-sbd76-aminoacetone
    finding_id: terminal-pathway-evidence
  disposition_reason: The direct metal study measured β-phenylethylamine turnover
    in a defined TynA preparation. It did not identify a catalyst for the terminal
    aminoacetone transformation.
actions:
- action_id: resolve-terminal-step
  description: Seek a strain-identified E. coli enzyme/substrate assay with directly
    measured terminal products and evidence of substrate delivery. Preserve both the
    measured SBD-76 observations and the EcoCyc hypothesis at their actual scopes.
  finding_ids:
  - terminal-pathway-evidence
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact organism, enzyme identity, substrate/product measurement and preparation.
  - Distinguish named enzyme activity from washed-cell oxygen consumption in another
    organism.
  - Resolve or explicitly retain the compartment-transfer gap.
  - Repeat native curation, required gates and scientific review after any supported
    change.
limitations:
- The aminoacetone measurements do not resolve protonation state, a transporter or
  the periplasmic pool. The charged chemical term comes from the formal Rhea equations.
- The negative growth and colorimetric extract results are limited to the tested material
  and conditions. They do not measure purified TynA activity.
- The complete E. coli route to methylglyoxal is source-defined and still lacks direct
  terminal enzymology.
- The TdcC assays leave the proton-to-substrate ratio unresolved. The purified SstT
  experiment measured serine uptake and threonine competition. The growth-medium experiment
  does not identify the effector underlying the sstT expression response.
- Figure 5 compares supplemented purified enzyme. Its zinc inhibition does not establish
  a peripheral zinc site, and its manganese rescue does not establish native manganese
  stoichiometry. The assay did not use aminoacetone.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T184330Z-threonine-sbd76-aminoacetone
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
