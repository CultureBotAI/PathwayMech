# Scientific successor review of L-isoleucine biosynthesis I (from threonine)

- Review: 20261215T214147Z-isoleucine-k12-ahas-cofactor-assays
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Purified K-12 IlvB showed concentration-dependent responses to Mg²⁺, ThDP and FAD in the pyruvate assay. The AHAS III extract and reconstituted subunits support complex-level cofactor effects. The assigned IlvI sites and IlvD magnesium occupancy remain predicted. Independent bacterial spectroscopy and iron/sulfide measurements support [4Fe–4S] and preparation-dependent loading.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:ILEUSYN-PWY | data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml | maintained | L-isoleucine biosynthesis I (from threonine) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:ILEUSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:ILEUSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:ILEUSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:ILEUSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:ILEUSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:ILEUSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:ILEUSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:ILEUSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:ILEUSYN-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:ILEUSYN-PWY | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:ILEUSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:ILEUSYN-PWY.

Purified K-12 IlvB showed concentration-dependent responses to Mg²⁺, ThDP and FAD in the pyruvate assay. The AHAS III extract and reconstituted subunits support complex-level cofactor effects. The assigned IlvI sites and IlvD magnesium occupancy remain predicted. Independent bacterial spectroscopy and iron/sulfide measurements support [4Fe–4S] and preparation-dependent loading.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:ILEUSYN-PWY.

The purified recombinant K-12 IlvB catalytic subunit gave pyruvate-dependent acetolactate formation, read after conversion to acetoin. Figure 3 and Table 1 report apparent activity Km values of 4.15 mM pyruvate, 1.26 mM Mg²⁺, 0.2 mM thiamine diphosphate and 0.61 µM FAD. The assay did not measure cofactor stoichiometry or equilibrium binding. Separately isolated IlvI (62 kDa, at least 95% pure) showed about 5% of holoenzyme activity with qualitatively similar cofactor dependence. Separately purified IlvH was 17 kDa. Size-exclusion HPLC indicated largely monomeric isolated subunits and FAD-dependent formation of a 150–160 kDa 2:2 holoenzyme. This readout does not locate FAD on one subunit. UV-visible, EPR, magnetic circular dichroism and resonance Raman measurements identified a [4Fe–4S] cluster in IlvD purified from E. coli JA221/pRL50. The two-iron enzyme used for comparison was from spinach. The K-12 P05791 two-iron annotation derives from HAMAP MF_00012. IlvD purified after expression in aerobically grown parental MC4100 contained 1.6 ± 0.4 mol iron and 1.4 ± 0.3 mol sulfide per mol protein (n=3). The authors interpret these means as about 40% intact [4Fe–4S] occupancy. Figure 2A–C distinguishes activity, expression levels and the approximately 415 nm feature in the purified parental preparation. Original Figure 3 and Table 1 distinguish activity constants from site binding. The MJ164 rows in the 1982 paper and the separately reconstituted complex in the 1996 author abstract distinguish two different flavin comparisons.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:ILEUSYN-PWY.

The published predecessor had no open findings or actions. The qualified cofactor assignments retain the pass-with-limitations disposition.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:ILEUSYN-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 109 top-level edges, 0 detailed contexts, and 73 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261210T193835Z-isoleucine-ecoli-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The published predecessor had no open findings or actions. The qualified cofactor assignments retain the pass-with-limitations disposition. |
| projection | Final generated record page and KGX export for MetaCyc:ILEUSYN-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The purified recombinant K-12 IlvB catalytic subunit gave pyruvate-dependent acetolactate formation, read after conversion to acetoin. Figure 3 and Table 1 report apparent activity Km values of 4.15 mM pyruvate, 1.26 mM Mg²⁺, 0.2 mM thiamine diphosphate and 0.61 µM FAD. The assay did not measure cofactor stoichiometry or equilibrium binding. Separately isolated IlvI (62 kDa, at least 95% pure) showed about 5% of holoenzyme activity with qualitatively similar cofactor dependence. Separately purified IlvH was 17 kDa. Size-exclusion HPLC indicated largely monomeric isolated subunits and FAD-dependent formation of a 150–160 kDa 2:2 holoenzyme. This readout does not locate FAD on one subunit. UV-visible, EPR, magnetic circular dichroism and resonance Raman measurements identified a [4Fe–4S] cluster in IlvD purified from E. coli JA221/pRL50. The two-iron enzyme used for comparison was from spinach. The K-12 P05791 two-iron annotation derives from HAMAP MF_00012. IlvD purified after expression in aerobically grown parental MC4100 contained 1.6 ± 0.4 mol iron and 1.4 ± 0.3 mol sulfide per mol protein (n=3). The authors interpret these means as about 40% intact [4Fe–4S] occupancy. Figure 2A–C distinguishes activity, expression levels and the approximately 415 nm feature in the purified parental preparation. |
| ilvb-three-cofactor-response | PMID:21071847; Chien et al., printed pp. 2282–2284, purification and discontinuous acetolactate activity assay, Figure 1, Figure 3 and Table 1, E. coli K12 row. | supports | The purified recombinant K-12 IlvB catalytic subunit gave pyruvate-dependent acetolactate formation, read after conversion to acetoin. Figure 3 and Table 1 report apparent activity Km values of 4.15 mM pyruvate, 1.26 mM Mg²⁺, 0.2 mM thiamine diphosphate and 0.61 µM FAD. The assay did not measure cofactor stoichiometry or equilibrium binding. |
| ilvhi-mj164-cofactor-activity | PMID:7050630; Robinson and Jackson, printed p. 244, dependence on cofactors and Table 5, III (MJ164), ilvHI row and footnote. The other row is isozyme IV in MJ133. | supports | Dialysis without added magnesium inactivated the MJ164 K-12 AHAS III extract. Adding 10 mM Mg²⁺ restored activity 7.5-fold. The authors did not determine a magnesium activation constant. Dialysis removed thiamine diphosphate and inactivated the MJ164 AHAS III preparation. Table 5 lists a 10 µM ThDP dissociation parameter for isozyme III from the activity experiments. The 400 µM value belongs to isozyme IV. |
| ilvhi-fad-reconstitution | PMID:8756689; Vyazmensky et al., original author abstract in NCBI PubMed, separately purified E. coli IlvI and IlvH, catalytic activity comparison and size-exclusion HPLC reconstitution. | supports | Separately isolated IlvI (62 kDa, at least 95% pure) showed about 5% of holoenzyme activity with qualitatively similar cofactor dependence. Separately purified IlvH was 17 kDa. Size-exclusion HPLC indicated largely monomeric isolated subunits and FAD-dependent formation of a 150–160 kDa 2:2 holoenzyme. This readout does not locate FAD on one subunit. |
| ilvd-hamap-magnesium | UniProtKB:P05791; P05791 COFACTOR entry, magnesium, HAMAP rule MF_00012. | supports | The reviewed E. coli IlvD record assigns Mg²⁺ using HAMAP rule MF_00012 (ECO:0000255). The spectroscopic Fe–S evidence concerns a different cofactor. The rule does not establish magnesium occupancy in the K-12 protein. |
| ilvd-spectroscopic-cluster | PMID:8325851; Flint et al., DOI 10.1016/S0021-9258(18)82394-8, Methods p. 14733, Results (Tables I–III; Figures 1–2 and spectroscopic characterization), and Discussion. Full publisher text inspected; source hash identifies retained PubMed abstract. | supports | UV-visible, EPR, magnetic circular dichroism and resonance Raman measurements identified a [4Fe–4S] cluster in IlvD purified from E. coli JA221/pRL50. The two-iron enzyme used for comparison was from spinach. The K-12 P05791 two-iron annotation derives from HAMAP MF_00012. Five purified JA221/pRL50 IlvD preparations contained 0.9–1.9 mol nonheme iron and 0.9–1.7 mol acid-labile sulfur per mol monomer. The authors considered partial cluster degradation during purification and a possible single cluster per dimer. These measurements do not establish one [4Fe–4S] per monomer. The E. coli JA221/pRL50 IlvD preparation had an apparent 66 kDa subunit by SDS electrophoresis, 125 kDa by native electrophoresis and 115 kDa by gel filtration. The authors interpreted these results as a dimer. No fixed cellular assembly fraction was measured. |
| ilvd-aerobic-cluster-occupancy | PMID:19309314; Tan et al., Figure 2A–C and immediately adjoining Results, acid-labile iron and sulfide analyses of purified IlvD. The quantities are in the text, not plotted in the figure. | supports | IlvD purified after expression in aerobically grown parental MC4100 contained 1.6 ± 0.4 mol iron and 1.4 ± 0.3 mol sulfide per mol protein (n=3). The authors interpret these means as about 40% intact [4Fe–4S] occupancy. Figure 2A–C distinguishes activity, expression levels and the approximately 415 nm feature in the purified parental preparation. |

## Limits And Additional Notes

- A second software agent independently checked the revised scientific claims and graph projection.
- Threonine component representations differ from native MetaCyc in protonation and enamine E/Z specificity; they are not exact chemical mappings.
- TdcB is retained only as alternative catabolic capacity; neither a required nor a major biosynthetic contribution is asserted.
- Historical full construct sequences remain unresolved. IlvE partial sequence differs from modern P0AB80; its substrate mixture does not directly resolve the exact S-isomer reaction.
- Ratzkin assays are extract activity; full readout details refer to an earlier method, and Table 3 strain labels conflict. No atomic mechanism, channeling, or isoleucinosome is inferred.
- Complex stoichiometry and cofactor annotations do not establish invariant cellular occupancy.
- Only explicitly successful library receipts establish shared publication.
- Separate E. coli RidA assays were not inspected. Flint et al. assayed the racemic valine-branch substrate rather than the isoleucine-branch substrate.
- Chien et al. assayed pyruvate-to-acetolactate activity of the isolated large subunit. The assay does not directly test 2-ketobutyrate acceptance, cellular occupancy, or equilibrium cofactor binding.
- The 1993 full publisher article was read online and is represented by a curator-derived observation ledger alongside the original author abstract. The 2009 complete publication and Figure 2 are separately retained.
- The MJ164 ThDP value is an activity-derived parameter for dialyzed extract. FAD-dependent 2:2 reconstitution was reported in the 1996 author abstract. Individual IlvI cofactor sites and K-12 IlvD magnesium occupancy remain predicted.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-isoleucine-k12-ahas-cofactor-assays
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-isoleucine biosynthesis I (from threonine)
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
summary: Purified K-12 IlvB showed concentration-dependent responses to Mg²⁺, ThDP
  and FAD in the pyruvate assay. The AHAS III extract and reconstituted subunits support
  complex-level cofactor effects. The assigned IlvI sites and IlvD magnesium occupancy
  remain predicted. Independent bacterial spectroscopy and iron/sulfide measurements
  support [4Fe–4S] and preparation-dependent loading.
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
  - path: data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml
    sha256: d05a629a62fb654080eccc41e4ce2a806fbecb4f012350d887196ae72c5066a7
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261210T193835Z-isoleucine-ecoli-causal-graph/review.yaml
    sha256: a9dbb1711eca792ed6482759028a5ba0f2bdf1f1c0766abb770984ba7c9c754b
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
- target_id: MetaCyc:ILEUSYN-PWY
  path: data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml
  label: L-isoleucine biosynthesis I (from threonine)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:ILEUSYN-PWY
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
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:ILEUSYN-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: d05a629a62fb654080eccc41e4ce2a806fbecb4f012350d887196ae72c5066a7
  summary: The current native record has 109 top-level edges, 0 detailed contexts,
    and 73 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261210T193835Z-isoleucine-ecoli-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: a9dbb1711eca792ed6482759028a5ba0f2bdf1f1c0766abb770984ba7c9c754b
  summary: The published predecessor had no open findings or actions. The qualified
    cofactor assignments retain the pass-with-limitations disposition.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:ILEUSYN-PWY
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
  summary: The purified recombinant K-12 IlvB catalytic subunit gave pyruvate-dependent
    acetolactate formation, read after conversion to acetoin. Figure 3 and Table 1
    report apparent activity Km values of 4.15 mM pyruvate, 1.26 mM Mg²⁺, 0.2 mM thiamine
    diphosphate and 0.61 µM FAD. The assay did not measure cofactor stoichiometry
    or equilibrium binding. Separately isolated IlvI (62 kDa, at least 95% pure) showed
    about 5% of holoenzyme activity with qualitatively similar cofactor dependence.
    Separately purified IlvH was 17 kDa. Size-exclusion HPLC indicated largely monomeric
    isolated subunits and FAD-dependent formation of a 150–160 kDa 2:2 holoenzyme.
    This readout does not locate FAD on one subunit. UV-visible, EPR, magnetic circular
    dichroism and resonance Raman measurements identified a [4Fe–4S] cluster in IlvD
    purified from E. coli JA221/pRL50. The two-iron enzyme used for comparison was
    from spinach. The K-12 P05791 two-iron annotation derives from HAMAP MF_00012.
    IlvD purified after expression in aerobically grown parental MC4100 contained
    1.6 ± 0.4 mol iron and 1.4 ± 0.3 mol sulfide per mol protein (n=3). The authors
    interpret these means as about 40% intact [4Fe–4S] occupancy. Figure 2A–C distinguishes
    activity, expression levels and the approximately 415 nm feature in the purified
    parental preparation.
- evidence_id: ilvb-three-cofactor-response
  kind: primary_source
  reference: PMID:21071847
  locator: Chien et al., printed pp. 2282–2284, purification and discontinuous acetolactate
    activity assay, Figure 1, Figure 3 and Table 1, E. coli K12 row.
  snapshot_sha256: d960f5210f854e58e2674f6b706e86c649bcfab5ba7fa465326425847fda650b
  support: supports
  summary: The purified recombinant K-12 IlvB catalytic subunit gave pyruvate-dependent
    acetolactate formation, read after conversion to acetoin. Figure 3 and Table 1
    report apparent activity Km values of 4.15 mM pyruvate, 1.26 mM Mg²⁺, 0.2 mM thiamine
    diphosphate and 0.61 µM FAD. The assay did not measure cofactor stoichiometry
    or equilibrium binding.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ilvhi-mj164-cofactor-activity
  kind: primary_source
  reference: PMID:7050630
  locator: Robinson and Jackson, printed p. 244, dependence on cofactors and Table
    5, III (MJ164), ilvHI row and footnote. The other row is isozyme IV in MJ133.
  snapshot_sha256: b8a486fb0e06e6331ddadf5731b341420f51640cdb9d209644a7c78e90fbe189
  support: supports
  summary: Dialysis without added magnesium inactivated the MJ164 K-12 AHAS III extract.
    Adding 10 mM Mg²⁺ restored activity 7.5-fold. The authors did not determine a
    magnesium activation constant. Dialysis removed thiamine diphosphate and inactivated
    the MJ164 AHAS III preparation. Table 5 lists a 10 µM ThDP dissociation parameter
    for isozyme III from the activity experiments. The 400 µM value belongs to isozyme
    IV.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ilvhi-fad-reconstitution
  kind: primary_source
  reference: PMID:8756689
  locator: Vyazmensky et al., original author abstract in NCBI PubMed, separately
    purified E. coli IlvI and IlvH, catalytic activity comparison and size-exclusion
    HPLC reconstitution.
  snapshot_sha256: ff80d7dfed4f7bdc1d46cb112c85ba3abd67b6f20bc113c93d90aa29e96286cb
  support: supports
  summary: Separately isolated IlvI (62 kDa, at least 95% pure) showed about 5% of
    holoenzyme activity with qualitatively similar cofactor dependence. Separately
    purified IlvH was 17 kDa. Size-exclusion HPLC indicated largely monomeric isolated
    subunits and FAD-dependent formation of a 150–160 kDa 2:2 holoenzyme. This readout
    does not locate FAD on one subunit.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ilvd-hamap-magnesium
  kind: database
  reference: UniProtKB:P05791
  locator: P05791 COFACTOR entry, magnesium, HAMAP rule MF_00012.
  snapshot_sha256: d13d336e27e1b0660814b20c31e012629c7394f363f8e85b7af6d2ad30de29b9
  support: supports
  summary: The reviewed E. coli IlvD record assigns Mg²⁺ using HAMAP rule MF_00012
    (ECO:0000255). The spectroscopic Fe–S evidence concerns a different cofactor.
    The rule does not establish magnesium occupancy in the K-12 protein.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ilvd-spectroscopic-cluster
  kind: primary_source
  reference: PMID:8325851
  locator: Flint et al., DOI 10.1016/S0021-9258(18)82394-8, Methods p. 14733, Results
    (Tables I–III; Figures 1–2 and spectroscopic characterization), and Discussion.
    Full publisher text inspected; source hash identifies retained PubMed abstract.
  snapshot_sha256: 781f8ca89e4b4425ba88ebbffeb0307d031b591f8c6f0abf3130111294647575
  support: supports
  summary: UV-visible, EPR, magnetic circular dichroism and resonance Raman measurements
    identified a [4Fe–4S] cluster in IlvD purified from E. coli JA221/pRL50. The two-iron
    enzyme used for comparison was from spinach. The K-12 P05791 two-iron annotation
    derives from HAMAP MF_00012. Five purified JA221/pRL50 IlvD preparations contained
    0.9–1.9 mol nonheme iron and 0.9–1.7 mol acid-labile sulfur per mol monomer. The
    authors considered partial cluster degradation during purification and a possible
    single cluster per dimer. These measurements do not establish one [4Fe–4S] per
    monomer. The E. coli JA221/pRL50 IlvD preparation had an apparent 66 kDa subunit
    by SDS electrophoresis, 125 kDa by native electrophoresis and 115 kDa by gel filtration.
    The authors interpreted these results as a dimer. No fixed cellular assembly fraction
    was measured.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ilvd-aerobic-cluster-occupancy
  kind: primary_source
  reference: PMID:19309314
  locator: Tan et al., Figure 2A–C and immediately adjoining Results, acid-labile
    iron and sulfide analyses of purified IlvD. The quantities are in the text, not
    plotted in the figure.
  snapshot_sha256: 35d3757e31e8c9f2f4e29435d0350b7b2b41ad1a5bfa4d6c463852b424895ba1
  support: supports
  summary: IlvD purified after expression in aerobically grown parental MC4100 contained
    1.6 ± 0.4 mol iron and 1.4 ± 0.3 mol sulfide per mol protein (n=3). The authors
    interpret these means as about 40% intact [4Fe–4S] occupancy. Figure 2A–C distinguishes
    activity, expression levels and the approximately 415 nm feature in the purified
    parental preparation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Purified K-12 IlvB showed concentration-dependent responses to Mg²⁺, ThDP
    and FAD in the pyruvate assay. The AHAS III extract and reconstituted subunits
    support complex-level cofactor effects. The assigned IlvI sites and IlvD magnesium
    occupancy remain predicted. Independent bacterial spectroscopy and iron/sulfide
    measurements support [4Fe–4S] and preparation-dependent loading.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
  evidence_ids:
  - native
  - ilvb-three-cofactor-response
  - ilvhi-mj164-cofactor-activity
  - ilvhi-fad-reconstitution
  - ilvd-hamap-magnesium
  - ilvd-spectroscopic-cluster
  - ilvd-aerobic-cluster-occupancy
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The purified recombinant K-12 IlvB catalytic subunit gave pyruvate-dependent
    acetolactate formation, read after conversion to acetoin. Figure 3 and Table 1
    report apparent activity Km values of 4.15 mM pyruvate, 1.26 mM Mg²⁺, 0.2 mM thiamine
    diphosphate and 0.61 µM FAD. The assay did not measure cofactor stoichiometry
    or equilibrium binding. Separately isolated IlvI (62 kDa, at least 95% pure) showed
    about 5% of holoenzyme activity with qualitatively similar cofactor dependence.
    Separately purified IlvH was 17 kDa. Size-exclusion HPLC indicated largely monomeric
    isolated subunits and FAD-dependent formation of a 150–160 kDa 2:2 holoenzyme.
    This readout does not locate FAD on one subunit. UV-visible, EPR, magnetic circular
    dichroism and resonance Raman measurements identified a [4Fe–4S] cluster in IlvD
    purified from E. coli JA221/pRL50. The two-iron enzyme used for comparison was
    from spinach. The K-12 P05791 two-iron annotation derives from HAMAP MF_00012.
    IlvD purified after expression in aerobically grown parental MC4100 contained
    1.6 ± 0.4 mol iron and 1.4 ± 0.3 mol sulfide per mol protein (n=3). The authors
    interpret these means as about 40% intact [4Fe–4S] occupancy. Figure 2A–C distinguishes
    activity, expression levels and the approximately 415 nm feature in the purified
    parental preparation. Original Figure 3 and Table 1 distinguish activity constants
    from site binding. The MJ164 rows in the 1982 paper and the separately reconstituted
    complex in the 1996 author abstract distinguish two different flavin comparisons.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
  evidence_ids:
  - native
  - ilvb-three-cofactor-response
  - ilvhi-mj164-cofactor-activity
  - ilvhi-fad-reconstitution
  - ilvd-hamap-magnesium
  - ilvd-spectroscopic-cluster
  - ilvd-aerobic-cluster-occupancy
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The published predecessor had no open findings or actions. The qualified
    cofactor assignments retain the pass-with-limitations disposition.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
  evidence_ids:
  - native
  - ilvb-three-cofactor-response
  - ilvhi-mj164-cofactor-activity
  - ilvhi-fad-reconstitution
  - ilvd-hamap-magnesium
  - ilvd-spectroscopic-cluster
  - ilvd-aerobic-cluster-occupancy
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:ILEUSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- A second software agent independently checked the revised scientific claims and
  graph projection.
- Threonine component representations differ from native MetaCyc in protonation and
  enamine E/Z specificity; they are not exact chemical mappings.
- TdcB is retained only as alternative catabolic capacity; neither a required nor
  a major biosynthetic contribution is asserted.
- Historical full construct sequences remain unresolved. IlvE partial sequence differs
  from modern P0AB80; its substrate mixture does not directly resolve the exact S-isomer
  reaction.
- Ratzkin assays are extract activity; full readout details refer to an earlier method,
  and Table 3 strain labels conflict. No atomic mechanism, channeling, or isoleucinosome
  is inferred.
- Complex stoichiometry and cofactor annotations do not establish invariant cellular
  occupancy.
- Only explicitly successful library receipts establish shared publication.
- Separate E. coli RidA assays were not inspected. Flint et al. assayed the racemic
  valine-branch substrate rather than the isoleucine-branch substrate.
- Chien et al. assayed pyruvate-to-acetolactate activity of the isolated large subunit.
  The assay does not directly test 2-ketobutyrate acceptance, cellular occupancy,
  or equilibrium cofactor binding.
- The 1993 full publisher article was read online and is represented by a curator-derived
  observation ledger alongside the original author abstract. The 2009 complete publication
  and Figure 2 are separately retained.
- The MJ164 ThDP value is an activity-derived parameter for dialyzed extract. FAD-dependent
  2:2 reconstitution was reported in the 1996 author abstract. Individual IlvI cofactor
  sites and K-12 IlvD magnesium occupancy remain predicted.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261210T193835Z-isoleucine-ecoli-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
