# Scientific successor review of Riboneogenesis

- Review: 20261215T214147Z-yeast-riboneogenesis-tkl2-and-epimerase
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The chemically resolved riboneogenic route retains its cellular support. Yeast extract genetics establish one Tkl2 substrate pair and Rpe1 epimerization in the direction opposite the displayed route. Ten remaining isozyme or cofactor transfers are marked as predictions.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002406 | data/pathways/riboneogenesis.yaml | maintained | Riboneogenesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | PathBank:SMP0002406 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | PathBank:SMP0002406 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | PathBank:SMP0002406 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | PathBank:SMP0002406 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | PathBank:SMP0002406 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002406 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002406 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002406 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | PathBank:SMP0002406 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | PathBank:SMP0002406 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | PathBank:SMP0002406 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: PathBank:SMP0002406.

The chemically resolved riboneogenic route retains its cellular support. Yeast extract genetics establish one Tkl2 substrate pair and Rpe1 epimerization in the direction opposite the displayed route. Ten remaining isozyme or cofactor transfers are marked as predictions.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: PathBank:SMP0002406.

The 1993 extract assay supplies xylulose 5-phosphate and ribose 5-phosphate and measures glyceraldehyde 3-phosphate. Multicopy TKL2 restored measurable activity in TKL1-deficient yeast. Independent RPE1 deletion and rescue establish epimerase activity, and native yeast aldolase preparations contained zinc. The BY4741 Fba1 assay and BY4742 tagged site comparisons establish functional zinc dependence. Zinc restored the aldolase activity of EDTA-treated permeabilized cells grown under replete conditions. The 1993 author-deposited paper, 1996 epimerase study and 1962 zinc analyses identify their strain or material, assay readout and controls. The route study uses a double transketolase deletion, and issuer evidence identifies the Tkl1 and human RPE origins of the transferred cofactor assignments. The 2018 author manuscript distinguishes corrected Fba1 abundance, recovery of catalysis and indirect detection of site-dependent conformational change. Its Figures 8 and 9 use distinct yeast preparations.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: PathBank:SMP0002406.

The predecessor had no formal findings. The ten predictions retain the source hypotheses at their documented levels. The population flux, mixed-complex and supplementary-source limitations remain at their previous scope.

### Native and generated graph agreement

representation: supported. Targets: PathBank:SMP0002406.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/riboneogenesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 57 top-level edges, 0 detailed contexts, and 18 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T094317Z-riboneogenesis-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The predecessor had no formal findings. The ten predictions retain the source hypotheses at their documented levels. The population flux, mixed-complex and supplementary-source limitations remain at their previous scope. |
| projection | Final generated record page and KGX export for PathBank:SMP0002406; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The 1993 extract assay supplies xylulose 5-phosphate and ribose 5-phosphate and measures glyceraldehyde 3-phosphate. Multicopy TKL2 restored measurable activity in TKL1-deficient yeast. Independent RPE1 deletion and rescue establish epimerase activity, and native yeast aldolase preparations contained zinc. The BY4741 Fba1 assay and BY4742 tagged site comparisons establish functional zinc dependence. Zinc restored the aldolase activity of EDTA-treated permeabilized cells grown under replete conditions. |
| yeast-tkl2-substrates | PMID:7916691; Transketolase enzyme assay, p. 488. Table 1 and Figure 3, p. 490. Multicopy expression and Figure 5, p. 491. | supports | The coupled assay detected glyceraldehyde 3-phosphate from xylulose 5-phosphate and ribose 5-phosphate. IS117-derived tkl1 and tkl1 tkl2 mutants carrying multicopy TKL2 gave 15–40 mU versus approximately 100 mU for wild type. The estimated detection limit was 3 mU/mg protein. |
| yeast-tkl2-growth | PMID:7916691; Figure 3 and Table 1, p. 490, and multicopy expression, p. 491. | supports | IS117-derived tkl1 and tkl2 single mutants grew without aromatic amino acid supplementation. The double mutant required supplementation and regained growth with multicopy TKL2. This whole-cell observation supports a source of erythrose 4-phosphate without a substrate-resolved assay of the fructose 6-phosphate reaction. |
| yeast-tkl2-thdp | PMID:7916691; Discussion, p. 491, scope of parameter variation in yeast extract assays. | supports | The authors varied thiamine pyrophosphate concentration, pH and substrate concentrations without increasing the measured activity. Individual measurements and bound-cofactor occupancy were not reported. |
| yeast-rpe1-rescue | PMID:8929392; Enzyme assays and Figure 1, pp. 405–406, and specific Rpe1 activity Results, pp. 407–408. | supports | With ribulose 5-phosphate as substrate, haploid CEN.PK wild type gave 1,881 mU/mg, the rpe1 deletion TMY87 gave less than 5 mU/mg, and YEplac181-RPE1 restored activity up to 21,430 mU/mg. The coupled assay detected xylulose 5-phosphate formation through NADH oxidation. |
| yeast-rpe1-metals | PMID:8929392; Enzyme assays and coupling scheme, Figure 1, pp. 405–406. | supports | The crude-extract reaction mixture contained magnesium chloride and EDTA, together with transketolase and downstream coupling activities. The study measured RPE1-dependent epimerization without testing this alternative metal on isolated Rpe1. |
| yeast-aldolase-zinc | PMID:13924711; Isolation and crystallization, p. 2096, Table II, p. 2097, and Discussion, p. 2098. | supports | Two bakers’ yeast aldolase preparations gave 512 and 643 μg Zn/g protein after acid treatment. Wet combustion of the second preparation gave 465 μg/g. Using an estimated molecular mass of 75 kDa, the authors calculated approximately 0.6 atom of zinc per enzyme molecule. |
| fba1-zinc-reconstitution | PMID:30358795; Figure 8A–D and Fba1 aldolase assay Methods. Permeabilized yeast cells, fructose 1,6-bisphosphate cleavage coupled to NADH formation. | supports | BY4741-derived fba1-DAmP cells retained about one quarter of wild-type Fba1 and a corresponding fraction of aldolase activity. In permeabilized zinc-replete cells, EDTA lowered activity and zinc add-back restored it to the untreated level. The same add-back did not recover the replete activity in zinc-deficient cells. |
| fba1-zinc-site-control | PMID:30358795; Figure 9C–F, cysteine-labeling assay in BY4742 expressing Fba1-3×HA or its variants. | supports | The H111A variant lost the zinc-dependent labeling response, whereas inactive E183A retained it. In permeabilized replete cells, zinc reversed the effect of EDTA on Fba1 labeling and aldolase activity. These readouts support a functional zinc site without counting ions per subunit. |

## Limits And Additional Notes

- The complementation experiments measure extracts from TKL2 multicopy transformants and do not measure native Tkl2 abundance, isolated homodimer occupancy or isozyme-specific riboneogenic flux.
- Nine transferred cofactors remain predictions. The separate aldolase elemental analysis used commercial bakers’ yeast and left active-site stoichiometry unresolved.
- The yeast riboneogenesis paper groups TKL1 and TKL2 in its route assignment and uses their double knockout in the cellular flux assay.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-yeast-riboneogenesis-tkl2-and-epimerase
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Riboneogenesis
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
summary: The chemically resolved riboneogenic route retains its cellular support.
  Yeast extract genetics establish one Tkl2 substrate pair and Rpe1 epimerization
  in the direction opposite the displayed route. Ten remaining isozyme or cofactor
  transfers are marked as predictions.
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
  - path: data/pathways/riboneogenesis.yaml
    sha256: d052672f44853fbd49a957ba944526da48ac7d1aa8125eecb95b4366ddd0259f
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261214T094317Z-riboneogenesis-yeast-causal-graph/review.yaml
    sha256: f0dac76f8134ca3e97a49dc3ecb7f523996b343d21c5883394b900a58346458e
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
- target_id: PathBank:SMP0002406
  path: data/pathways/riboneogenesis.yaml
  label: Riboneogenesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/riboneogenesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002406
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
  - PathBank:SMP0002406
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002406
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - PathBank:SMP0002406
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002406
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/riboneogenesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: d052672f44853fbd49a957ba944526da48ac7d1aa8125eecb95b4366ddd0259f
  summary: The current native record has 57 top-level edges, 0 detailed contexts,
    and 18 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T094317Z-riboneogenesis-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: f0dac76f8134ca3e97a49dc3ecb7f523996b343d21c5883394b900a58346458e
  summary: The predecessor had no formal findings. The ten predictions retain the
    source hypotheses at their documented levels. The population flux, mixed-complex
    and supplementary-source limitations remain at their previous scope.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for PathBank:SMP0002406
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
  summary: The 1993 extract assay supplies xylulose 5-phosphate and ribose 5-phosphate
    and measures glyceraldehyde 3-phosphate. Multicopy TKL2 restored measurable activity
    in TKL1-deficient yeast. Independent RPE1 deletion and rescue establish epimerase
    activity, and native yeast aldolase preparations contained zinc. The BY4741 Fba1
    assay and BY4742 tagged site comparisons establish functional zinc dependence.
    Zinc restored the aldolase activity of EDTA-treated permeabilized cells grown
    under replete conditions.
- evidence_id: yeast-tkl2-substrates
  kind: primary_source
  reference: PMID:7916691
  locator: Transketolase enzyme assay, p. 488. Table 1 and Figure 3, p. 490. Multicopy
    expression and Figure 5, p. 491.
  summary: The coupled assay detected glyceraldehyde 3-phosphate from xylulose 5-phosphate
    and ribose 5-phosphate. IS117-derived tkl1 and tkl1 tkl2 mutants carrying multicopy
    TKL2 gave 15–40 mU versus approximately 100 mU for wild type. The estimated detection
    limit was 3 mU/mg protein.
  snapshot_sha256: 7ea72f11c84db8b8baab99ee341d722cd66512a1c39c2ffa4682749e17e406f4
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-tkl2-growth
  kind: primary_source
  reference: PMID:7916691
  locator: Figure 3 and Table 1, p. 490, and multicopy expression, p. 491.
  summary: IS117-derived tkl1 and tkl2 single mutants grew without aromatic amino
    acid supplementation. The double mutant required supplementation and regained
    growth with multicopy TKL2. This whole-cell observation supports a source of erythrose
    4-phosphate without a substrate-resolved assay of the fructose 6-phosphate reaction.
  snapshot_sha256: 7ea72f11c84db8b8baab99ee341d722cd66512a1c39c2ffa4682749e17e406f4
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-tkl2-thdp
  kind: primary_source
  reference: PMID:7916691
  locator: Discussion, p. 491, scope of parameter variation in yeast extract assays.
  summary: The authors varied thiamine pyrophosphate concentration, pH and substrate
    concentrations without increasing the measured activity. Individual measurements
    and bound-cofactor occupancy were not reported.
  snapshot_sha256: 7ea72f11c84db8b8baab99ee341d722cd66512a1c39c2ffa4682749e17e406f4
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-rpe1-rescue
  kind: primary_source
  reference: PMID:8929392
  locator: Enzyme assays and Figure 1, pp. 405–406, and specific Rpe1 activity Results,
    pp. 407–408.
  summary: With ribulose 5-phosphate as substrate, haploid CEN.PK wild type gave 1,881
    mU/mg, the rpe1 deletion TMY87 gave less than 5 mU/mg, and YEplac181-RPE1 restored
    activity up to 21,430 mU/mg. The coupled assay detected xylulose 5-phosphate formation
    through NADH oxidation.
  snapshot_sha256: 44babcd66e360ce619c1428a34dfbe79294056f568aecefa7634b3b31102a76c
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-rpe1-metals
  kind: primary_source
  reference: PMID:8929392
  locator: Enzyme assays and coupling scheme, Figure 1, pp. 405–406.
  summary: The crude-extract reaction mixture contained magnesium chloride and EDTA,
    together with transketolase and downstream coupling activities. The study measured
    RPE1-dependent epimerization without testing this alternative metal on isolated
    Rpe1.
  snapshot_sha256: 44babcd66e360ce619c1428a34dfbe79294056f568aecefa7634b3b31102a76c
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-aldolase-zinc
  kind: primary_source
  reference: PMID:13924711
  locator: Isolation and crystallization, p. 2096, Table II, p. 2097, and Discussion,
    p. 2098.
  summary: Two bakers’ yeast aldolase preparations gave 512 and 643 μg Zn/g protein
    after acid treatment. Wet combustion of the second preparation gave 465 μg/g.
    Using an estimated molecular mass of 75 kDa, the authors calculated approximately
    0.6 atom of zinc per enzyme molecule.
  snapshot_sha256: 19f069c22588e1be5afb62a3cb64c90e0a5aa006e7189f7ce00e3de086aa203a
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fba1-zinc-reconstitution
  kind: primary_source
  reference: PMID:30358795
  locator: Figure 8A–D and Fba1 aldolase assay Methods. Permeabilized yeast cells,
    fructose 1,6-bisphosphate cleavage coupled to NADH formation.
  summary: BY4741-derived fba1-DAmP cells retained about one quarter of wild-type
    Fba1 and a corresponding fraction of aldolase activity. In permeabilized zinc-replete
    cells, EDTA lowered activity and zinc add-back restored it to the untreated level.
    The same add-back did not recover the replete activity in zinc-deficient cells.
  snapshot_sha256: ac889e6204742b199a6ef25c3aa60d68442767e3a760c600e4d8ee0a39733e66
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fba1-zinc-site-control
  kind: primary_source
  reference: PMID:30358795
  locator: Figure 9C–F, cysteine-labeling assay in BY4742 expressing Fba1-3×HA or
    its variants.
  summary: The H111A variant lost the zinc-dependent labeling response, whereas inactive
    E183A retained it. In permeabilized replete cells, zinc reversed the effect of
    EDTA on Fba1 labeling and aldolase activity. These readouts support a functional
    zinc site without counting ions per subunit.
  snapshot_sha256: ac889e6204742b199a6ef25c3aa60d68442767e3a760c600e4d8ee0a39733e66
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The chemically resolved riboneogenic route retains its cellular support.
    Yeast extract genetics establish one Tkl2 substrate pair and Rpe1 epimerization
    in the direction opposite the displayed route. Ten remaining isozyme or cofactor
    transfers are marked as predictions.
  target_ids:
  - PathBank:SMP0002406
  evidence_ids:
  - native
  - yeast-tkl2-substrates
  - yeast-tkl2-growth
  - yeast-tkl2-thdp
  - yeast-rpe1-rescue
  - yeast-rpe1-metals
  - yeast-aldolase-zinc
  - fba1-zinc-reconstitution
  - fba1-zinc-site-control
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The 1993 extract assay supplies xylulose 5-phosphate and ribose 5-phosphate
    and measures glyceraldehyde 3-phosphate. Multicopy TKL2 restored measurable activity
    in TKL1-deficient yeast. Independent RPE1 deletion and rescue establish epimerase
    activity, and native yeast aldolase preparations contained zinc. The BY4741 Fba1
    assay and BY4742 tagged site comparisons establish functional zinc dependence.
    Zinc restored the aldolase activity of EDTA-treated permeabilized cells grown
    under replete conditions. The 1993 author-deposited paper, 1996 epimerase study
    and 1962 zinc analyses identify their strain or material, assay readout and controls.
    The route study uses a double transketolase deletion, and issuer evidence identifies
    the Tkl1 and human RPE origins of the transferred cofactor assignments. The 2018
    author manuscript distinguishes corrected Fba1 abundance, recovery of catalysis
    and indirect detection of site-dependent conformational change. Its Figures 8
    and 9 use distinct yeast preparations.
  target_ids:
  - PathBank:SMP0002406
  evidence_ids:
  - native
  - yeast-tkl2-substrates
  - yeast-tkl2-growth
  - yeast-tkl2-thdp
  - yeast-rpe1-rescue
  - yeast-rpe1-metals
  - yeast-aldolase-zinc
  - fba1-zinc-reconstitution
  - fba1-zinc-site-control
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The predecessor had no formal findings. The ten predictions retain the
    source hypotheses at their documented levels. The population flux, mixed-complex
    and supplementary-source limitations remain at their previous scope.
  target_ids:
  - PathBank:SMP0002406
  evidence_ids:
  - native
  - yeast-tkl2-substrates
  - yeast-tkl2-growth
  - yeast-tkl2-thdp
  - yeast-rpe1-rescue
  - yeast-rpe1-metals
  - yeast-aldolase-zinc
  - fba1-zinc-reconstitution
  - fba1-zinc-site-control
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - PathBank:SMP0002406
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- The complementation experiments measure extracts from TKL2 multicopy transformants
  and do not measure native Tkl2 abundance, isolated homodimer occupancy or isozyme-specific
  riboneogenic flux.
- Nine transferred cofactors remain predictions. The separate aldolase elemental analysis
  used commercial bakers’ yeast and left active-site stoichiometry unresolved.
- The yeast riboneogenesis paper groups TKL1 and TKL2 in its route assignment and
  uses their double knockout in the cellular flux assay.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T094317Z-riboneogenesis-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
