# Scientific successor review of methanogenesis from acetate

- Review: 20261215T214147Z-acetate-metal-and-presumed-mtr
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The original acetate-grown preparation contained zinc. Allocation as a catalytic cofactor of α2ε2 remains a prediction. MetaCyc separately presumes a thermophila tetrahydrosarcinapterin-specific methyltransferase. Both the activity assignment and the directed reaction assignment of CPLX-481 are predictions. The barkeri genetic and methyl-H4MPT analog measurements retain their own preparation scope.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METH-ACETATE-PWY | data/pathways/methanogenesis-from-acetate.yaml | maintained | methanogenesis from acetate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:METH-ACETATE-PWY | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:METH-ACETATE-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:METH-ACETATE-PWY.

The original acetate-grown preparation contained zinc. Allocation as a catalytic cofactor of α2ε2 remains a prediction. MetaCyc separately presumes a thermophila tetrahydrosarcinapterin-specific methyltransferase. Both the activity assignment and the directed reaction assignment of CPLX-481 are predictions. The barkeri genetic and methyl-H4MPT analog measurements retain their own preparation scope.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:METH-ACETATE-PWY.

Primary titration, chromatographic pterin measurements, sequencing, peptide identification and native structures support distinct steps and preparations. All six source reactions retain their material roles and all 37 native coefficients. MetaCyc projects Zn2+ from activity ENZRXN-18980 onto the α2ε2 CODH component. The biochemical preparation contained the entire five-polypeptide enzyme and yielded 6.1 Zn atoms per minimum relative mass of 297,000 using Bradford protein quantitation. That measurement supports zinc in the preparation; its allocation to α2ε2 as a catalytic cofactor is a prediction. The original acetate-grown preparation contained zinc. Allocation as a catalytic cofactor of α2ε2 remains a prediction. MetaCyc separately presumes a thermophila tetrahydrosarcinapterin-specific methyltransferase. Both the activity assignment and the directed reaction assignment of CPLX-481 are predictions. The barkeri genetic and methyl-H4MPT analog measurements retain their own preparation scope. Historical and revised GenBank translations were compared residue by residue. The current deposition and assembly contents were independently read from the structures. The 1996 reverse titration was performed with sarcinapterin in a proteolyzed ACDS fraction. The modern whole-complex assay used a soluble corrinoid donor. Neither study identifies the terminal CoM methyltransferase.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:METH-ACETATE-PWY.

Resolve the beta-construct equivalence finding by documenting the distinct source lineages, the single historical residue ambiguity in the assayed segment and experimental boundaries. Retain the two organism- and preparation-specific methyltransferase and cofactor findings. The relevant projected edge explicitly marks the untested molecular assignment as a prediction. The additional two source-level assignments retain their endpoints and are explicitly marked as predictions.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:METH-ACETATE-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### sarcinapterin-mtr: Confirm turnover of chemically identified methyl-H4SPT by a matched Methanosarcina Mtr preparation

major / open / confirmed; issue key: methanogenesis-from-acetate-20261212-sarcinapterin-mtr.

Fusaro DSM 804 genetics implicate mtrECDBAFGH in CoM methylation and acetate growth. Direct radiochemical transfer in a Fusaro membrane preparation used methyl-H4MPT from a different methanogen. The pterin intermediate in the Fusaro genetic assay was generated in crude extract and its chemical form was inferred. A matched H4SPT assay for Fusaro and direct experimental support for the presumed thermophila catalyst remain unresolved.

### cdh-cofactor-assignment: Resolve cdh cofactor assignment

major / open / confirmed; issue key: methanogenesis-from-acetate-20261212-cdh-cofactor-assignment.

Historical thermophila delta factor-III and gamma Fe-S annotations conflict. The barkeri methyltransfer experiment localized activity to a gamma/delta fraction. The 2024 thermophila reconstructions exclude gamma/delta. The 2026 acetivorans preprint used a bacterial template for the CdhE cofactor positions. The identity and site of the native thermophila cofactor remain unresolved.

### beta-construct-equivalence: Distinguish the AF173830 experimental beta from pathway-linked P72021

minor / resolved / confirmed; issue key: methanogenesis-from-acetate-20261212-beta-construct-equivalence.

The experimental construction and the native structural beta trace to the AF173830 lineage. The 469-residue U66032/P72021 source pointer is a different protein. The historical and current AF173830 translations differ at one site in the assayed segment. Surrogate-donor synthesis, partial acetyl transfer, intact-complex exchange and physiological forward cleavage are independently scoped.

Disposition: The 2003 construction paper identifies the AF173830 parent, and the 2005 preparation and native TM-1 structures independently support that lineage. U66032/P72021 differs across the sequence. The mechanistic edges now restrict functional observations to the assayed preparations and preserve the within-lineage version ambiguity.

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

Verified the construction, compared the experimental source locus to the pathway’s U66032/P72021 sequence and modern Q9V2Z4, and separated measurements for isolated beta and the intact complex. Preserve the historical position-283 uncertainty and the lack of a direct isolated P72021 forward-cleavage measurement.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/methanogenesis-from-acetate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 90 top-level edges, 0 detailed contexts, and 127 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-acetate-methanogenesis-mtr-preparations/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Resolve the beta-construct equivalence finding by documenting the distinct source lineages, the single historical residue ambiguity in the assayed segment and experimental boundaries. Retain the two organism- and preparation-specific methyltransferase and cofactor findings. The relevant projected edge explicitly marks the untested molecular assignment as a prediction. The additional two source-level assignments retain their endpoints and are explicitly marked as predictions. |
| projection | Final generated record page and KGX export for MetaCyc:METH-ACETATE-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Primary titration, chromatographic pterin measurements, sequencing, peptide identification and native structures support distinct steps and preparations. All six source reactions retain their material roles and all 37 native coefficients. MetaCyc projects Zn2+ from activity ENZRXN-18980 onto the α2ε2 CODH component. The biochemical preparation contained the entire five-polypeptide enzyme and yielded 6.1 Zn atoms per minimum relative mass of 297,000 using Bradford protein quantitation. That measurement supports zinc in the preparation; its allocation to α2ε2 as a catalytic cofactor is a prediction. The original acetate-grown preparation contained zinc. Allocation as a catalytic cofactor of α2ε2 remains a prediction. MetaCyc separately presumes a thermophila tetrahydrosarcinapterin-specific methyltransferase. Both the activity assignment and the directed reaction assignment of CPLX-481 are predictions. The barkeri genetic and methyl-H4MPT analog measurements retain their own preparation scope. |
| fusaro-operon | PMID:16024727 https://www.pnas.org/doi/pdf/10.1073/pnas.0502623102; Original PNAS p. 10666, Preparation of Cell Extracts, Methyltransferase Assays, results and Table 1. Hash identifies derived page text. | supports | Original publisher-PDF page 10666 with retained derived rendering. Fusaro DSM 804 wild-type and mtrECDBAFGH deletion crude extracts harvested from methanol plus acetate. Formaldehyde, H2, CoM and BES were supplied. Loss of free CoM thiol by the DTNB assay gave 27.7 ± 0.1 vs 0.4 ± 0.2 nmol/min/mg extract. Methanol-CoM activity persisted in the mutant. The methyl-pterin was inferred. Table 1 separately reports acetate-grown doubling time 60.1 ± 7.9 h wild type, no growth for the deletion in six months and 67.1 ± 9.8 h in the chromosomally complemented strain. Enzymatic complementation was not measured. |
| fusaro-membrane | PMID:1444718 https://link.springer.com/content/pdf/10.1007/BF00290817.pdf; Original Springer pp. 209–211, growth and reagents, direct assay, Fig. 1 and localization in acetate-grown cells. | supports | Publisher PDF pp. 209–211 and Fig. 1. Fusaro DSM 804. The [14C]methyl-H4MPT donor was made using H4MPT isolated from M. thermoautotrophicum and methanol-grown Fusaro extract. Added CoM accepted the methyl group. Radiochemical product separation by Dowex and the donor decrease report direct transfer. Acetate-grown Fusaro dense membrane fraction, 608 mU/mg versus 43 mU/mg before fractionation. Multiple polypeptides remained, with nearly complete activity recovery. Fig. 1 and localization results were distinguished from methanol-grown fractionation Table 1. The study included other organisms and preparations. |
| strain-ms-pterin | DOI:10.1007/BF00416607 https://link.springer.com/article/10.1007/BF00416607; Original Springer pp. 459–463, introduction distinguishing H4MPT/H4SPT, source of coenzymes and extract strain on p. 460, Figs. 2–4 and opening Discussion. | context_only | M. barkeri strain MS, DSM 800, acetate-grown native extracts freed of small molecules by Sephadex G-25. The supplied H4MPT was isolated from M. thermoautotrophicum Marburg DSM 2133. Acetyl-CoA supported methyl-H4MPT accumulation when CoM was omitted. Fig. 4 HPLC identifies methylation of that added cofactor. The authors explicitly distinguish H4SPT in the introduction. This is an independent system-level pterin-intermediate experiment, not an isolated H4SPT-Mtr assay. |
| mazei-transport-comparator | PMID:8774736 https://doi.org/10.1111/j.1432-1033.1996.0857u.x; Original Wiley pp. 857–859 and 861–862, reagent preparation and Fig. 3A/B. | context_only | Original Wiley PDF, pp. 857–859 and 861–862, Fig. 3. The enzyme was purified from acetate-grown M. mazei Gö1 DSM 3647 and reconstituted in its ether lipids. The cofactor prepared as H4MPT came from barkeri Fusaro DSM 804. The methods use formaldehyde followed by reduction in a mazei extract; the specific glutamyl state of the assay lot was not analytically established. The authors measured 1.70 ± 0.25 Na per methyl transferred at 21 °C and 0.7–0.8 at 37 °C. This is a cross-species comparator; its transport stoichiometry is not a Fusaro or thermophila measurement. |
| barkeri-metacyc-activity | MetaCyc:ENZRXN-362 https://biocyc.org/META/NEW-IMAGE?type=ENZRXN&amp;object=ENZRXN-362; Original PGDB activity enzyme, reaction, direction and comment nodes. | supports | The native association links CPLX-322 to the reversible ENZRXN-362 and MTRMBARK-RXN, with incomplete experimental characterization. |
| barkeri-interconversion | PMID:8626532; Printed pp. 8353–8357, Methods, reaction 3, Figures 4–7. | supports | The proteolyzed M. barkeri fraction with intact gamma and delta fragments exchanged methyl between its cobamide and H4SPt. Pterin HPLC and cobamide spectra provided separate measurements. The acetyltransferase assay and loss of whole-complex synthesis had distinct endpoints. |
| tm1-experimental-lineage | PMID:12464601; pp. 6102–6104, Scheme 2, cloning and purification; Figure 6. | supports | The source operon is AF173830. The authors verified their expression constructs by sequencing. The full-length and shortened proteins contain 472 and 397 residues respectively. Their 2010 study explicitly traces its shortened beta to this paper. |
| ocm12-operon-and-peptides | PMID:16044263; Table 1 and Figures 1–5, pp. 34–38, including the OCM 12 stock comparison. | supports | The studied TM-1 stock yielded one detected ACDS operon. The investigators identified CdhC among the acetate-grown and methanol-grown ACDS peptides and reported 88.8% identity between the two published CdhC proteins. |
| tm1-ordered-codh-acs | PMID:39361653; Primary article Methods and Figures 1–7; SI Figures S14, S17, S20 and Table S1; original deposited compositions. | supports | Native acetate-grown TM-1 material contained high-mass ACDS. The reconstructions contain alpha/epsilon with zero, one or two beta chains. They show metal-center geometry and support a calculated cavity. The preparation’s activity does not identify transit through the cavity or isolated P72021 turnover. |
| current-structural-beta | UniProtKB:Q9V2Z4; UniProtKB ACDB2_METTE entry 94, sequence version 3, EMBL and PDB cross-references. | supports | This 472-residue AF173830-linked beta sequence matches the deposited TM-1 polymer in 9C0S/E and 9C0T/E,F. Current P72021 has 469 residues and a different sequence. |
| published-era-cdhc | NCBIProtein:AAD51814.2; ENA AF173830.3, cdhC CDS, AAD51814.2 translation. | supports | The published-era translation contains Asp283 and Gly412. Comparing the entire historical and current amino-acid sequences identifies a single difference within the first 397 residues. |
| revised-cdhc | NCBIProtein:AAD51814.3; GenPept AAD51814.3, DBSOURCE AF173830.4 and ORIGIN, independently checked against the nucleotide CDS. | supports | The revised sequence contains Val283 and Glu412. Current sequence records and the earlier genomic version agree on the distinct AF173830 lineage; the genomic comparison cannot establish which residue was in the historical experimental plasmid. |
| acetivorans-preprint-template | DOI:10.64898/2026.07.07.736967; 8 July 2026 bioRxiv v1, Figures 2C and 4, model construction on p. 13. Whole complex EMD-58600, CODH coordinates 31OX and template 2YCL. | context_only | CdhC–CdhD crosslinks in M. acetivorans support physical association. The deposited CODH coordinates lack CdhD, CdhE and cobalt. The corrinoid and iron–sulfur sites in the CdhE model were placed by superposition of a bacterial template. Its assay used added methylcobinamide. |
| state-or-assignment-observation | PMID:3023296; Printed p. 1055, Results, metal analysis of the complete acetate-grown complex; relative mass of 297,000 and Bradford protein determination. | supports | Whole-enzyme elemental analysis gave 6.1 Zn atoms per minimum relative mass of 297,000. It did not locate Zn on either α or ε. |
| explicit-source-predictions | MetaCyc:ENZRXN-541; MetaCyc ENZRXN-541 comment, enzyme and reaction fields. | supports | The enzyme assigned to this thermophila activity is explicitly presumed by the issuer. Activity and chemical-reaction projections retain that point. |

## Limits And Additional Notes

- The deletion removes an operon. Loss of indirect activity and growth rescue do not identify an isolated subunit or structurally characterize the endogenous pterin.
- The purified membrane fraction retains multiple polypeptides. The original radiochemical experiment measured labeled methyl-H4MPT turnover. The pterin from a strain MS HPLC experiment was supplied from Marburg.
- The sodium-coupling values and ether-lipid system belong to M. mazei Gö1 DSM 3647. The Fusaro experiments do not assign sodium stoichiometry, membrane side or transport to the M. thermophila association.
- The 2005 selected snapshot is derived from text of printed page 10666 of the original paper, with available line locations. The preserved original bytes for the 1989, 1992 and 1996 studies are PDFs.
- The exact residue at position 283 in the experimental plasmid remains unverified against the public sequence versions. The restored 2003 methods identify the source lineage. The current cryo-EM polymer sequence supplies an independent comparison.
- Modeled CO and the calculated carbonyl path have structural support. Its transit, nickel redox states, the native thermophila gamma/delta cofactor distribution, and turnover of chemically identified methyl-H4SPt by the terminal Mtr remain separate experimental questions.
- The 2026 M. acetivorans work is a preprint. Its crosslinks, low-resolution whole-complex map and homolog-based placements have different evidentiary scope from direct native thermophila cofactor measurements.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-acetate-metal-and-presumed-mtr
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of methanogenesis from acetate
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
summary: The original acetate-grown preparation contained zinc. Allocation as a catalytic
  cofactor of α2ε2 remains a prediction. MetaCyc separately presumes a thermophila
  tetrahydrosarcinapterin-specific methyltransferase. Both the activity assignment
  and the directed reaction assignment of CPLX-481 are predictions. The barkeri genetic
  and methyl-H4MPT analog measurements retain their own preparation scope.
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
  - path: data/pathways/methanogenesis-from-acetate.yaml
    sha256: 2a7294a06e94d49f9bfb64c1725477bc3d01c976ffeee15e6146d20e14f5d68f
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-acetate-methanogenesis-mtr-preparations/review.yaml
    sha256: 9e229082b80b53dd6fb5b574ab65f2bb6f604c88a10d04ec718b608244591490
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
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
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 2a7294a06e94d49f9bfb64c1725477bc3d01c976ffeee15e6146d20e14f5d68f
  summary: The current native record has 90 top-level edges, 0 detailed contexts,
    and 127 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-acetate-methanogenesis-mtr-preparations/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 9e229082b80b53dd6fb5b574ab65f2bb6f604c88a10d04ec718b608244591490
  summary: Resolve the beta-construct equivalence finding by documenting the distinct
    source lineages, the single historical residue ambiguity in the assayed segment
    and experimental boundaries. Retain the two organism- and preparation-specific
    methyltransferase and cofactor findings. The relevant projected edge explicitly
    marks the untested molecular assignment as a prediction. The additional two source-level
    assignments retain their endpoints and are explicitly marked as predictions.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:METH-ACETATE-PWY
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
  summary: Primary titration, chromatographic pterin measurements, sequencing, peptide
    identification and native structures support distinct steps and preparations.
    All six source reactions retain their material roles and all 37 native coefficients.
    MetaCyc projects Zn2+ from activity ENZRXN-18980 onto the α2ε2 CODH component.
    The biochemical preparation contained the entire five-polypeptide enzyme and yielded
    6.1 Zn atoms per minimum relative mass of 297,000 using Bradford protein quantitation.
    That measurement supports zinc in the preparation; its allocation to α2ε2 as a
    catalytic cofactor is a prediction. The original acetate-grown preparation contained
    zinc. Allocation as a catalytic cofactor of α2ε2 remains a prediction. MetaCyc
    separately presumes a thermophila tetrahydrosarcinapterin-specific methyltransferase.
    Both the activity assignment and the directed reaction assignment of CPLX-481
    are predictions. The barkeri genetic and methyl-H4MPT analog measurements retain
    their own preparation scope.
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: barkeri-metacyc-activity
  kind: database
  reference: MetaCyc:ENZRXN-362 https://biocyc.org/META/NEW-IMAGE?type=ENZRXN&object=ENZRXN-362
  locator: Original PGDB activity enzyme, reaction, direction and comment nodes.
  support: supports
  snapshot_sha256: 5aa0761465972304b9472a5940e471c409806ea697720e908d75ae1eaa952b2d
  summary: The native association links CPLX-322 to the reversible ENZRXN-362 and
    MTRMBARK-RXN, with incomplete experimental characterization.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: barkeri-interconversion
  kind: primary_source
  reference: PMID:8626532
  locator: Printed pp. 8353–8357, Methods, reaction 3, Figures 4–7.
  support: supports
  snapshot_sha256: 7e25e35c66ff682fd460ffec0755bb1a771ed6faa22afd3862e626b86d1bf58a
  summary: The proteolyzed M. barkeri fraction with intact gamma and delta fragments
    exchanged methyl between its cobamide and H4SPt. Pterin HPLC and cobamide spectra
    provided separate measurements. The acetyltransferase assay and loss of whole-complex
    synthesis had distinct endpoints.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tm1-experimental-lineage
  kind: primary_source
  reference: PMID:12464601
  locator: pp. 6102–6104, Scheme 2, cloning and purification; Figure 6.
  support: supports
  snapshot_sha256: d59b0b6dbb7e413415a8c4c22dd7599923d6a3afeb6c236e60966ad722a78df5
  summary: The source operon is AF173830. The authors verified their expression constructs
    by sequencing. The full-length and shortened proteins contain 472 and 397 residues
    respectively. Their 2010 study explicitly traces its shortened beta to this paper.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ocm12-operon-and-peptides
  kind: primary_source
  reference: PMID:16044263
  locator: Table 1 and Figures 1–5, pp. 34–38, including the OCM 12 stock comparison.
  support: supports
  snapshot_sha256: 265fdf72853ab0eb5aa9afc479cfbb4102e68a6aac4131efeedfbd3d9fb42a8b
  summary: The studied TM-1 stock yielded one detected ACDS operon. The investigators
    identified CdhC among the acetate-grown and methanol-grown ACDS peptides and reported
    88.8% identity between the two published CdhC proteins.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tm1-ordered-codh-acs
  kind: primary_source
  reference: PMID:39361653
  locator: Primary article Methods and Figures 1–7; SI Figures S14, S17, S20 and Table
    S1; original deposited compositions.
  support: supports
  snapshot_sha256: 8547e63fa7fb71fe5d196b6cc6e1e2b4a82b5f998e2c7b19bf33d1db2d5220ef
  summary: Native acetate-grown TM-1 material contained high-mass ACDS. The reconstructions
    contain alpha/epsilon with zero, one or two beta chains. They show metal-center
    geometry and support a calculated cavity. The preparation’s activity does not
    identify transit through the cavity or isolated P72021 turnover.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: current-structural-beta
  kind: database
  reference: UniProtKB:Q9V2Z4
  locator: UniProtKB ACDB2_METTE entry 94, sequence version 3, EMBL and PDB cross-references.
  support: supports
  snapshot_sha256: c6d7dc78be8a46c7f758fda15e5f294ab2d1ce2e978d576519fe0032dabb836c
  summary: This 472-residue AF173830-linked beta sequence matches the deposited TM-1
    polymer in 9C0S/E and 9C0T/E,F. Current P72021 has 469 residues and a different
    sequence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: published-era-cdhc
  kind: database
  reference: NCBIProtein:AAD51814.2
  locator: ENA AF173830.3, cdhC CDS, AAD51814.2 translation.
  support: supports
  snapshot_sha256: da14b229b5d9e9c6328b04e001bafb9952be4774169ae5f8d79098e511d46724
  summary: The published-era translation contains Asp283 and Gly412. Comparing the
    entire historical and current amino-acid sequences identifies a single difference
    within the first 397 residues.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: revised-cdhc
  kind: database
  reference: NCBIProtein:AAD51814.3
  locator: GenPept AAD51814.3, DBSOURCE AF173830.4 and ORIGIN, independently checked
    against the nucleotide CDS.
  support: supports
  snapshot_sha256: 4c774500ce46cdff4b429585f22ac52b19975b99d1a9fd39f27804888a169c6b
  summary: The revised sequence contains Val283 and Glu412. Current sequence records
    and the earlier genomic version agree on the distinct AF173830 lineage; the genomic
    comparison cannot establish which residue was in the historical experimental plasmid.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: acetivorans-preprint-template
  kind: primary_source
  reference: DOI:10.64898/2026.07.07.736967
  locator: 8 July 2026 bioRxiv v1, Figures 2C and 4, model construction on p. 13.
    Whole complex EMD-58600, CODH coordinates 31OX and template 2YCL.
  support: context_only
  snapshot_sha256: 7524389426ce0e2b801c78fe201644b4d9ca99a3d6428fffc8a53de57eac2548
  summary: CdhC–CdhD crosslinks in M. acetivorans support physical association. The
    deposited CODH coordinates lack CdhD, CdhE and cobalt. The corrinoid and iron–sulfur
    sites in the CdhE model were placed by superposition of a bacterial template.
    Its assay used added methylcobinamide.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: state-or-assignment-observation
  kind: primary_source
  reference: PMID:3023296
  locator: Printed p. 1055, Results, metal analysis of the complete acetate-grown
    complex; relative mass of 297,000 and Bradford protein determination.
  summary: Whole-enzyme elemental analysis gave 6.1 Zn atoms per minimum relative
    mass of 297,000. It did not locate Zn on either α or ε.
  snapshot_sha256: 416429a8f4ad1856e6e54e4d32c31de63470da71e50f58fb72805d39bfe821ae
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: explicit-source-predictions
  kind: database
  reference: MetaCyc:ENZRXN-541
  locator: MetaCyc ENZRXN-541 comment, enzyme and reaction fields.
  summary: The enzyme assigned to this thermophila activity is explicitly presumed
    by the issuer. Activity and chemical-reaction projections retain that point.
  snapshot_sha256: 46f494f56caacf13ce0e35a46031b4dd6fa64e297eace8e6021442e023946093
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The original acetate-grown preparation contained zinc. Allocation as a
    catalytic cofactor of α2ε2 remains a prediction. MetaCyc separately presumes a
    thermophila tetrahydrosarcinapterin-specific methyltransferase. Both the activity
    assignment and the directed reaction assignment of CPLX-481 are predictions. The
    barkeri genetic and methyl-H4MPT analog measurements retain their own preparation
    scope.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - barkeri-interconversion
  - tm1-experimental-lineage
  - ocm12-operon-and-peptides
  - tm1-ordered-codh-acs
  - current-structural-beta
  - published-era-cdhc
  - revised-cdhc
  - acetivorans-preprint-template
  - state-or-assignment-observation
  - explicit-source-predictions
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Primary titration, chromatographic pterin measurements, sequencing, peptide
    identification and native structures support distinct steps and preparations.
    All six source reactions retain their material roles and all 37 native coefficients.
    MetaCyc projects Zn2+ from activity ENZRXN-18980 onto the α2ε2 CODH component.
    The biochemical preparation contained the entire five-polypeptide enzyme and yielded
    6.1 Zn atoms per minimum relative mass of 297,000 using Bradford protein quantitation.
    That measurement supports zinc in the preparation; its allocation to α2ε2 as a
    catalytic cofactor is a prediction. The original acetate-grown preparation contained
    zinc. Allocation as a catalytic cofactor of α2ε2 remains a prediction. MetaCyc
    separately presumes a thermophila tetrahydrosarcinapterin-specific methyltransferase.
    Both the activity assignment and the directed reaction assignment of CPLX-481
    are predictions. The barkeri genetic and methyl-H4MPT analog measurements retain
    their own preparation scope. Historical and revised GenBank translations were
    compared residue by residue. The current deposition and assembly contents were
    independently read from the structures. The 1996 reverse titration was performed
    with sarcinapterin in a proteolyzed ACDS fraction. The modern whole-complex assay
    used a soluble corrinoid donor. Neither study identifies the terminal CoM methyltransferase.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - barkeri-interconversion
  - tm1-experimental-lineage
  - ocm12-operon-and-peptides
  - tm1-ordered-codh-acs
  - current-structural-beta
  - published-era-cdhc
  - revised-cdhc
  - acetivorans-preprint-template
  - state-or-assignment-observation
  - explicit-source-predictions
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Resolve the beta-construct equivalence finding by documenting the distinct
    source lineages, the single historical residue ambiguity in the assayed segment
    and experimental boundaries. Retain the two organism- and preparation-specific
    methyltransferase and cofactor findings. The relevant projected edge explicitly
    marks the untested molecular assignment as a prediction. The additional two source-level
    assignments retain their endpoints and are explicitly marked as predictions.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - barkeri-interconversion
  - tm1-experimental-lineage
  - ocm12-operon-and-peptides
  - tm1-ordered-codh-acs
  - current-structural-beta
  - published-era-cdhc
  - revised-cdhc
  - acetivorans-preprint-template
  - state-or-assignment-observation
  - explicit-source-predictions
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
  - barkeri-interconversion
  - tm1-experimental-lineage
  - ocm12-operon-and-peptides
  - tm1-ordered-codh-acs
  - current-structural-beta
  - published-era-cdhc
  - revised-cdhc
  - acetivorans-preprint-template
  - state-or-assignment-observation
  - explicit-source-predictions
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-acetate-methanogenesis-mtr-preparations
    finding_id: sarcinapterin-mtr
- finding_id: cdh-cofactor-assignment
  issue_key: methanogenesis-from-acetate-20261212-cdh-cofactor-assignment
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve cdh cofactor assignment
  description: Historical thermophila delta factor-III and gamma Fe-S annotations
    conflict. The barkeri methyltransfer experiment localized activity to a gamma/delta
    fraction. The 2024 thermophila reconstructions exclude gamma/delta. The 2026 acetivorans
    preprint used a bacterial template for the CdhE cofactor positions. The identity
    and site of the native thermophila cofactor remain unresolved.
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
  - barkeri-interconversion
  - tm1-experimental-lineage
  - ocm12-operon-and-peptides
  - tm1-ordered-codh-acs
  - current-structural-beta
  - published-era-cdhc
  - revised-cdhc
  - acetivorans-preprint-template
  - state-or-assignment-observation
  - explicit-source-predictions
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-acetate-methanogenesis-mtr-preparations
    finding_id: cdh-cofactor-assignment
- finding_id: beta-construct-equivalence
  issue_key: methanogenesis-from-acetate-20261212-beta-construct-equivalence
  category: evidence
  severity: minor
  status: resolved
  certainty: confirmed
  title: Distinguish the AF173830 experimental beta from pathway-linked P72021
  description: The experimental construction and the native structural beta trace
    to the AF173830 lineage. The 469-residue U66032/P72021 source pointer is a different
    protein. The historical and current AF173830 translations differ at one site in
    the assayed segment. Surrogate-donor synthesis, partial acetyl transfer, intact-complex
    exchange and physiological forward cleavage are independently scoped.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[id=native-050]
  - mechanistic_edges[id=native-051]
  - mechanistic_edges[id=native-073]
  evidence_ids:
  - native
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - barkeri-interconversion
  - tm1-experimental-lineage
  - ocm12-operon-and-peptides
  - tm1-ordered-codh-acs
  - current-structural-beta
  - published-era-cdhc
  - revised-cdhc
  - acetivorans-preprint-template
  - state-or-assignment-observation
  - explicit-source-predictions
  - predecessor
  normalization_reason: A documented difference in source lineage resolves the proposed
    equivalence and precludes transferring the assay to P72021.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001121Z-methanogenesis-acetate-causal-graph
    finding_id: beta-construct-equivalence
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-acetate-methanogenesis-mtr-preparations
    finding_id: beta-construct-equivalence
  disposition_reason: The 2003 construction paper identifies the AF173830 parent,
    and the 2005 preparation and native TM-1 structures independently support that
    lineage. U66032/P72021 differs across the sequence. The mechanistic edges now
    restrict functional observations to the assayed preparations and preserve the
    within-lineage version ambiguity.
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
  description: Verified the construction, compared the experimental source locus to
    the pathway’s U66032/P72021 sequence and modern Q9V2Z4, and separated measurements
    for isolated beta and the intact complex. Preserve the historical position-283
    uncertainty and the lack of a direct isolated P72021 forward-cleavage measurement.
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
- The 2005 selected snapshot is derived from text of printed page 10666 of the original
  paper, with available line locations. The preserved original bytes for the 1989,
  1992 and 1996 studies are PDFs.
- The exact residue at position 283 in the experimental plasmid remains unverified
  against the public sequence versions. The restored 2003 methods identify the source
  lineage. The current cryo-EM polymer sequence supplies an independent comparison.
- Modeled CO and the calculated carbonyl path have structural support. Its transit,
  nickel redox states, the native thermophila gamma/delta cofactor distribution, and
  turnover of chemically identified methyl-H4SPt by the terminal Mtr remain separate
  experimental questions.
- The 2026 M. acetivorans work is a preprint. Its crosslinks, low-resolution whole-complex
  map and homolog-based placements have different evidentiary scope from direct native
  thermophila cofactor measurements.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-acetate-methanogenesis-mtr-preparations
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
