# Scientific successor review of methanogenesis from acetate

- Review: 20261215T143113Z-acetate-methanogenesis-mtr-preparations
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fusaro genetic and membrane-fraction studies strengthen the M. barkeri catalyst and location claims. The native methyl-H4SPT reaction and the explicitly presumed thermophila catalyst retain their experimental limits. The graph retains 90 edges and 37 material or assembly coefficients.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METH-ACETATE-PWY | data/pathways/methanogenesis-from-acetate.yaml | maintained | methanogenesis from acetate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:METH-ACETATE-PWY | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | MetaCyc:METH-ACETATE-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:METH-ACETATE-PWY.

Fusaro genetic and membrane-fraction studies strengthen the M. barkeri catalyst and location claims. The native methyl-H4SPT reaction and the explicitly presumed thermophila catalyst retain their experimental limits. The graph retains 90 edges and 37 material or assembly coefficients.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:METH-ACETATE-PWY.

Loss of the Fusaro mtr operon nearly eliminated indirectly measured CoM methylation, and chromosomal complementation rescued growth on acetate alone. Direct radiochemical turnover of labeled methyl-H4MPT and added CoM occurred in an independent acetate-grown Fusaro membrane preparation. The 1989 strain MS system supplied M. thermoautotrophicum Marburg H4MPT and identified methyl-H4MPT accumulation by HPLC. In the 1992 Fusaro membrane experiment the labeled donor was also prepared from M. thermoautotrophicum H4MPT. The 2005 Fusaro extract study identified the mtr operon by loss of activity and growth, with a coupled assay generating its endogenous methyl-pterin. The M. mazei proteoliposome experiment measured sodium transport in a fourth distinct preparation. Its donor was prepared from Fusaro cells and described by the authors as H4MPT. The congener was not analytically established in the inspected methods.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:METH-ACETATE-PWY.

Keep sarcinapterin-mtr open under methanogenesis-from-acetate-20261212-sarcinapterin-mtr. Species-matched Fusaro evidence resolves part of the catalyst question. Chemical verification of methyl-H4SPT in a matched isolated activity remains open. Preserve the independently open cdh-cofactor-assignment and beta-construct-equivalence findings under their existing issue keys, methanogenesis-from-acetate-20261212-cdh-cofactor-assignment and methanogenesis-from-acetate-20261212-beta-construct-equivalence.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:METH-ACETATE-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### sarcinapterin-mtr: Confirm turnover of chemically identified methyl-H4SPT by a matched Methanosarcina Mtr preparation

major / open / confirmed; issue key: methanogenesis-from-acetate-20261212-sarcinapterin-mtr.

Fusaro DSM 804 genetics implicate mtrECDBAFGH in CoM methylation and acetate growth. Direct radiochemical transfer in a Fusaro membrane preparation used methyl-H4MPT from a different methanogen. The pterin intermediate in the Fusaro genetic assay was generated in crude extract and its chemical form was inferred. A matched H4SPT assay for Fusaro and direct experimental support for the presumed thermophila catalyst remain unresolved.

### cdh-cofactor-assignment: Resolve cdh cofactor assignment

major / open / confirmed; issue key: methanogenesis-from-acetate-20261212-cdh-cofactor-assignment.

Native delta factor-III and gamma Fe-S comments conflict with complex and current issuer annotations. Low-occupancy heterologous reconstitution does not identify the physiological factor-III-bearing subunit.

### beta-construct-equivalence: Resolve beta construct equivalence

minor / open / confirmed; issue key: methanogenesis-from-acetate-20261212-beta-construct-equivalence.

The 2010 recombinant beta is reported as 397 amino acids lacking 75 C-terminal residues, whereas the retained P72021 sequence has 469 residues. Exact experimental sequence and full-length native forward-cleavage equivalence remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-sarcinapterin-mtr

Acquire a primary study that chemically verifies the methyl-H4SPT reagent and identifies its turnover to methyl-CoM in a matched M. barkeri or M. thermophila catalyst preparation. Retain species and strain, preparation, donor provenance, analytical readout and catalyst identity. Keep the Fusaro operon phenotype, added-H4MPT fraction assay and separate M. mazei transport data scoped to their original experiments.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-cdh-cofactor-assignment

Inspect primary native thermophila cofactor occupancy or a matched complex structure; reconcile gamma/delta nomenclature and exact sequences. Distinguish hydroxocobalamin reconstitution from factor-III occupancy.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-beta-construct-equivalence

Recover the recombinant sequence and referenced construction methods. Align the actual construct to the issuing sequence and distinguish surrogate-donor synthesis, acetyl transfer, intact-complex exchange and native cleavage.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/methanogenesis-from-acetate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 90 top-level edges, 0 detailed contexts, and 121 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T001121Z-methanogenesis-acetate-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep sarcinapterin-mtr open under methanogenesis-from-acetate-20261212-sarcinapterin-mtr. Species-matched Fusaro evidence resolves part of the catalyst question. Chemical verification of methyl-H4SPT in a matched isolated activity remains open. Preserve the independently open cdh-cofactor-assignment and beta-construct-equivalence findings under their existing issue keys, methanogenesis-from-acetate-20261212-cdh-cofactor-assignment and methanogenesis-from-acetate-20261212-beta-construct-equivalence. |
| projection | Final generated record page and KGX export for MetaCyc:METH-ACETATE-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Loss of the Fusaro mtr operon nearly eliminated indirectly measured CoM methylation, and chromosomal complementation rescued growth on acetate alone. Direct radiochemical turnover of labeled methyl-H4MPT and added CoM occurred in an independent acetate-grown Fusaro membrane preparation. |
| fusaro-operon | PMID:16024727 https://www.pnas.org/doi/pdf/10.1073/pnas.0502623102; Original PNAS p. 10666, Preparation of Cell Extracts, Methyltransferase Assays, results and Table 1. Hash identifies derived page text. | supports | Original publisher-PDF page 10666 with retained derived rendering. Fusaro DSM 804 wild-type and mtrECDBAFGH deletion crude extracts harvested from methanol plus acetate. Formaldehyde, H2, CoM and BES were supplied. Loss of free CoM thiol by the DTNB assay gave 27.7 ± 0.1 vs 0.4 ± 0.2 nmol/min/mg extract. Methanol-CoM activity persisted in the mutant. The methyl-pterin was inferred. Table 1 separately reports acetate-grown doubling time 60.1 ± 7.9 h wild type, no growth for the deletion in six months and 67.1 ± 9.8 h in the chromosomally complemented strain. Enzymatic complementation was not measured. |
| fusaro-membrane | PMID:1444718 https://link.springer.com/content/pdf/10.1007/BF00290817.pdf; Original Springer pp. 209–211, growth and reagents, direct assay, Fig. 1 and localization in acetate-grown cells. | supports | Publisher PDF pp. 209–211 and Fig. 1. Fusaro DSM 804. The [14C]methyl-H4MPT donor was made using H4MPT isolated from M. thermoautotrophicum and methanol-grown Fusaro extract. Added CoM accepted the methyl group. Radiochemical product separation by Dowex and the donor decrease report direct transfer. Acetate-grown Fusaro dense membrane fraction, 608 mU/mg versus 43 mU/mg before fractionation. Multiple polypeptides remained, with nearly complete activity recovery. Fig. 1 and localization results were distinguished from methanol-grown fractionation Table 1. The study included other organisms and preparations. |
| strain-ms-pterin | DOI:10.1007/BF00416607 https://link.springer.com/article/10.1007/BF00416607; Original Springer pp. 459–463, introduction distinguishing H4MPT/H4SPT, source of coenzymes and extract strain on p. 460, Figs. 2–4 and opening Discussion. | context_only | M. barkeri strain MS, DSM 800, acetate-grown native extracts freed of small molecules by Sephadex G-25. The supplied H4MPT was isolated from M. thermoautotrophicum Marburg DSM 2133. Acetyl-CoA supported methyl-H4MPT accumulation when CoM was omitted. Fig. 4 HPLC identifies methylation of that added cofactor. The authors explicitly distinguish H4SPT in the introduction. This is an independent system-level pterin-intermediate experiment, not an isolated H4SPT-Mtr assay. |
| mazei-transport-comparator | PMID:8774736 https://doi.org/10.1111/j.1432-1033.1996.0857u.x; Original Wiley pp. 857–859 and 861–862, reagent preparation and Fig. 3A/B. | context_only | Original Wiley PDF, pp. 857–859 and 861–862, Fig. 3. The enzyme was purified from acetate-grown M. mazei Gö1 DSM 3647 and reconstituted in its ether lipids. The cofactor prepared as H4MPT came from barkeri Fusaro DSM 804. The methods use formaldehyde followed by reduction in a mazei extract; the specific glutamyl state of the assay lot was not analytically established. The authors measured 1.70 ± 0.25 Na per methyl transferred at 21 °C and 0.7–0.8 at 37 °C. This is a cross-species comparator; its transport stoichiometry is not a Fusaro or thermophila measurement. |
| barkeri-metacyc-activity | MetaCyc:ENZRXN-362 https://biocyc.org/META/NEW-IMAGE?type=ENZRXN&amp;object=ENZRXN-362; Original PGDB activity enzyme, reaction, direction and comment nodes. | supports | The native association links CPLX-322 to the reversible ENZRXN-362 and MTRMBARK-RXN, with incomplete experimental characterization. |

## Limits And Additional Notes

- The deletion removes an operon. Loss of indirect activity and growth rescue do not identify an isolated subunit or structurally characterize the endogenous pterin.
- The purified membrane fraction retains multiple polypeptides. The original radiochemical experiment measured labeled methyl-H4MPT turnover. The pterin from a strain MS HPLC experiment was supplied from Marburg.
- The sodium-coupling values and ether-lipid system belong to M. mazei Gö1 DSM 3647. The Fusaro experiments do not assign sodium stoichiometry, membrane side or transport to the M. thermophila association.
- Cdh gamma/delta cofactor allocation and equivalence of the truncated beta construct to native forward acetyl-CoA cleavage remain unresolved. Full native flux, taxon-universal mechanism and an Mcr completion are outside this graph.
- The 2005 selected snapshot is derived from text of printed page 10666 of the original paper, with available line locations. The preserved original bytes for the 1989, 1992 and 1996 studies are PDFs.
- This scientific self-review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-acetate-methanogenesis-mtr-preparations
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of methanogenesis from acetate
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
summary: Fusaro genetic and membrane-fraction studies strengthen the M. barkeri catalyst
  and location claims. The native methyl-H4SPT reaction and the explicitly presumed
  thermophila catalyst retain their experimental limits. The graph retains 90 edges
  and 37 material or assembly coefficients.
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
  - path: data/pathways/methanogenesis-from-acetate.yaml
    sha256: df5248c02fd29a492eaa1dbc73b509ee97aa2ba04b7388c96f2e02f6badb129e
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T001121Z-methanogenesis-acetate-causal-graph/review.yaml
    sha256: e1124182529b84a220613fb91cf597d72aa9d37f636432b2bbf78605e101aee3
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
- target_id: MetaCyc:METH-ACETATE-PWY
  path: data/pathways/methanogenesis-from-acetate.yaml
  label: methanogenesis from acetate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:METH-ACETATE-PWY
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
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/methanogenesis-from-acetate.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: df5248c02fd29a492eaa1dbc73b509ee97aa2ba04b7388c96f2e02f6badb129e
  summary: The current native record has 90 top-level edges, 0 detailed contexts,
    and 121 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T001121Z-methanogenesis-acetate-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: e1124182529b84a220613fb91cf597d72aa9d37f636432b2bbf78605e101aee3
  summary: Keep sarcinapterin-mtr open under methanogenesis-from-acetate-20261212-sarcinapterin-mtr.
    Species-matched Fusaro evidence resolves part of the catalyst question. Chemical
    verification of methyl-H4SPT in a matched isolated activity remains open. Preserve
    the independently open cdh-cofactor-assignment and beta-construct-equivalence
    findings under their existing issue keys, methanogenesis-from-acetate-20261212-cdh-cofactor-assignment
    and methanogenesis-from-acetate-20261212-beta-construct-equivalence.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:METH-ACETATE-PWY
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
  summary: Loss of the Fusaro mtr operon nearly eliminated indirectly measured CoM
    methylation, and chromosomal complementation rescued growth on acetate alone.
    Direct radiochemical turnover of labeled methyl-H4MPT and added CoM occurred in
    an independent acetate-grown Fusaro membrane preparation.
- evidence_id: fusaro-operon
  kind: primary_source
  reference: PMID:16024727 https://www.pnas.org/doi/pdf/10.1073/pnas.0502623102
  locator: Original PNAS p. 10666, Preparation of Cell Extracts, Methyltransferase
    Assays, results and Table 1. Hash identifies derived page text.
  support: supports
  snapshot_sha256: f57582177d0b037c9f8880dd4fb1fd390987ab0d595994231598ce8ab992f13e
  summary: Original publisher-PDF page 10666 with retained derived rendering. Fusaro
    DSM 804 wild-type and mtrECDBAFGH deletion crude extracts harvested from methanol
    plus acetate. Formaldehyde, H2, CoM and BES were supplied. Loss of free CoM thiol
    by the DTNB assay gave 27.7 ± 0.1 vs 0.4 ± 0.2 nmol/min/mg extract. Methanol-CoM
    activity persisted in the mutant. The methyl-pterin was inferred. Table 1 separately
    reports acetate-grown doubling time 60.1 ± 7.9 h wild type, no growth for the
    deletion in six months and 67.1 ± 9.8 h in the chromosomally complemented strain.
    Enzymatic complementation was not measured.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: fusaro-membrane
  kind: primary_source
  reference: PMID:1444718 https://link.springer.com/content/pdf/10.1007/BF00290817.pdf
  locator: Original Springer pp. 209–211, growth and reagents, direct assay, Fig.
    1 and localization in acetate-grown cells.
  support: supports
  snapshot_sha256: d7525620350c501428c7dc0beaae6109042cb3358eec4ea49c7105ab428db422
  summary: Publisher PDF pp. 209–211 and Fig. 1. Fusaro DSM 804. The [14C]methyl-H4MPT
    donor was made using H4MPT isolated from M. thermoautotrophicum and methanol-grown
    Fusaro extract. Added CoM accepted the methyl group. Radiochemical product separation
    by Dowex and the donor decrease report direct transfer. Acetate-grown Fusaro dense
    membrane fraction, 608 mU/mg versus 43 mU/mg before fractionation. Multiple polypeptides
    remained, with nearly complete activity recovery. Fig. 1 and localization results
    were distinguished from methanol-grown fractionation Table 1. The study included
    other organisms and preparations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: strain-ms-pterin
  kind: primary_source
  reference: DOI:10.1007/BF00416607 https://link.springer.com/article/10.1007/BF00416607
  locator: Original Springer pp. 459–463, introduction distinguishing H4MPT/H4SPT,
    source of coenzymes and extract strain on p. 460, Figs. 2–4 and opening Discussion.
  support: context_only
  snapshot_sha256: ac3627d1a99a2090c45bab617f5799b357862ff3a92208f9c93b7f0ba86c1c78
  summary: M. barkeri strain MS, DSM 800, acetate-grown native extracts freed of small
    molecules by Sephadex G-25. The supplied H4MPT was isolated from M. thermoautotrophicum
    Marburg DSM 2133. Acetyl-CoA supported methyl-H4MPT accumulation when CoM was
    omitted. Fig. 4 HPLC identifies methylation of that added cofactor. The authors
    explicitly distinguish H4SPT in the introduction. This is an independent system-level
    pterin-intermediate experiment, not an isolated H4SPT-Mtr assay.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: mazei-transport-comparator
  kind: primary_source
  reference: PMID:8774736 https://doi.org/10.1111/j.1432-1033.1996.0857u.x
  locator: Original Wiley pp. 857–859 and 861–862, reagent preparation and Fig. 3A/B.
  support: context_only
  snapshot_sha256: 9aa1ab49c7868bc4e7302ee08352a0ba37d103e007d74c39c513f269ba973b62
  summary: Original Wiley PDF, pp. 857–859 and 861–862, Fig. 3. The enzyme was purified
    from acetate-grown M. mazei Gö1 DSM 3647 and reconstituted in its ether lipids.
    The cofactor prepared as H4MPT came from barkeri Fusaro DSM 804. The methods use
    formaldehyde followed by reduction in a mazei extract; the specific glutamyl state
    of the assay lot was not analytically established. The authors measured 1.70 ±
    0.25 Na per methyl transferred at 21 °C and 0.7–0.8 at 37 °C. This is a cross-species
    comparator; its transport stoichiometry is not a Fusaro or thermophila measurement.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: barkeri-metacyc-activity
  kind: database
  reference: MetaCyc:ENZRXN-362 https://biocyc.org/META/NEW-IMAGE?type=ENZRXN&object=ENZRXN-362
  locator: Original PGDB activity enzyme, reaction, direction and comment nodes.
  support: supports
  snapshot_sha256: 5aa0761465972304b9472a5940e471c409806ea697720e908d75ae1eaa952b2d
  summary: The native association links CPLX-322 to the reversible ENZRXN-362 and
    MTRMBARK-RXN, with incomplete experimental characterization.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Fusaro genetic and membrane-fraction studies strengthen the M. barkeri
    catalyst and location claims. The native methyl-H4SPT reaction and the explicitly
    presumed thermophila catalyst retain their experimental limits. The graph retains
    90 edges and 37 material or assembly coefficients.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Loss of the Fusaro mtr operon nearly eliminated indirectly measured CoM
    methylation, and chromosomal complementation rescued growth on acetate alone.
    Direct radiochemical turnover of labeled methyl-H4MPT and added CoM occurred in
    an independent acetate-grown Fusaro membrane preparation. The 1989 strain MS system
    supplied M. thermoautotrophicum Marburg H4MPT and identified methyl-H4MPT accumulation
    by HPLC. In the 1992 Fusaro membrane experiment the labeled donor was also prepared
    from M. thermoautotrophicum H4MPT. The 2005 Fusaro extract study identified the
    mtr operon by loss of activity and growth, with a coupled assay generating its
    endogenous methyl-pterin. The M. mazei proteoliposome experiment measured sodium
    transport in a fourth distinct preparation. Its donor was prepared from Fusaro
    cells and described by the authors as H4MPT. The congener was not analytically
    established in the inspected methods.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Keep sarcinapterin-mtr open under methanogenesis-from-acetate-20261212-sarcinapterin-mtr.
    Species-matched Fusaro evidence resolves part of the catalyst question. Chemical
    verification of methyl-H4SPT in a matched isolated activity remains open. Preserve
    the independently open cdh-cofactor-assignment and beta-construct-equivalence
    findings under their existing issue keys, methanogenesis-from-acetate-20261212-cdh-cofactor-assignment
    and methanogenesis-from-acetate-20261212-beta-construct-equivalence.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - projection
findings:
- finding_id: sarcinapterin-mtr
  issue_key: methanogenesis-from-acetate-20261212-sarcinapterin-mtr
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Confirm turnover of chemically identified methyl-H4SPT by a matched Methanosarcina
    Mtr preparation
  description: Fusaro DSM 804 genetics implicate mtrECDBAFGH in CoM methylation and
    acetate growth. Direct radiochemical transfer in a Fusaro membrane preparation
    used methyl-H4MPT from a different methanogen. The pterin intermediate in the
    Fusaro genetic assay was generated in crude extract and its chemical form was
    inferred. A matched H4SPT assay for Fusaro and direct experimental support for
    the presumed thermophila catalyst remain unresolved.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[id=native-052]
  - mechanistic_edges[id=native-053]
  - mechanistic_edges[id=native-054]
  - mechanistic_edges[id=native-055]
  - mechanistic_edges[id=native-074]
  evidence_ids:
  - native
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - predecessor
  normalization_reason: Genetic dependence, direct methyl-H4MPT-to-CoM transfer, membrane
    localization and the true H4SPT donor are independently scoped claims.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001121Z-methanogenesis-acetate-causal-graph
    finding_id: sarcinapterin-mtr
- finding_id: cdh-cofactor-assignment
  issue_key: methanogenesis-from-acetate-20261212-cdh-cofactor-assignment
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve cdh cofactor assignment
  description: Native delta factor-III and gamma Fe-S comments conflict with complex
    and current issuer annotations. Low-occupancy heterologous reconstitution does
    not identify the physiological factor-III-bearing subunit.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[native-067]
  - mechanistic_edges[native-068]
  evidence_ids:
  - native
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - predecessor
  normalization_reason: The remaining evidence gap is explicit; correct identifiers
    and coefficients do not close experimental direction, construct or cofactor questions.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001121Z-methanogenesis-acetate-causal-graph
    finding_id: cdh-cofactor-assignment
- finding_id: beta-construct-equivalence
  issue_key: methanogenesis-from-acetate-20261212-beta-construct-equivalence
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Resolve beta construct equivalence
  description: The 2010 recombinant beta is reported as 397 amino acids lacking 75
    C-terminal residues, whereas the retained P72021 sequence has 469 residues. Exact
    experimental sequence and full-length native forward-cleavage equivalence remain
    unresolved.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[native-050]
  - mechanistic_edges[native-051]
  evidence_ids:
  - native
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - predecessor
  normalization_reason: The remaining evidence gap is explicit; correct identifiers
    and coefficients do not close experimental direction, construct or cofactor questions.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001121Z-methanogenesis-acetate-causal-graph
    finding_id: beta-construct-equivalence
actions:
- action_id: resolve-sarcinapterin-mtr
  description: Acquire a primary study that chemically verifies the methyl-H4SPT reagent
    and identifies its turnover to methyl-CoM in a matched M. barkeri or M. thermophila
    catalyst preparation. Retain species and strain, preparation, donor provenance,
    analytical readout and catalyst identity. Keep the Fusaro operon phenotype, added-H4MPT
    fraction assay and separate M. mazei transport data scoped to their original experiments.
  finding_ids:
  - sarcinapterin-mtr
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
- action_id: resolve-cdh-cofactor-assignment
  description: Inspect primary native thermophila cofactor occupancy or a matched
    complex structure; reconcile gamma/delta nomenclature and exact sequences. Distinguish
    hydroxocobalamin reconstitution from factor-III occupancy.
  finding_ids:
  - cdh-cofactor-assignment
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
- action_id: resolve-beta-construct-equivalence
  description: Recover the recombinant sequence and referenced construction methods.
    Align the actual construct to the issuing sequence and distinguish surrogate-donor
    synthesis, acetyl transfer, intact-complex exchange and native cleavage.
  finding_ids:
  - beta-construct-equivalence
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
limitations:
- The deletion removes an operon. Loss of indirect activity and growth rescue do not
  identify an isolated subunit or structurally characterize the endogenous pterin.
- The purified membrane fraction retains multiple polypeptides. The original radiochemical
  experiment measured labeled methyl-H4MPT turnover. The pterin from a strain MS HPLC
  experiment was supplied from Marburg.
- The sodium-coupling values and ether-lipid system belong to M. mazei Gö1 DSM 3647.
  The Fusaro experiments do not assign sodium stoichiometry, membrane side or transport
  to the M. thermophila association.
- Cdh gamma/delta cofactor allocation and equivalence of the truncated beta construct
  to native forward acetyl-CoA cleavage remain unresolved. Full native flux, taxon-universal
  mechanism and an Mcr completion are outside this graph.
- The 2005 selected snapshot is derived from text of printed page 10666 of the original
  paper, with available line locations. The preserved original bytes for the 1989,
  1992 and 1996 studies are PDFs.
- This scientific self-review used the applied record. The regenerated pathway page
  and KGX export were checked, and the required repository checks passed.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T001121Z-methanogenesis-acetate-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
