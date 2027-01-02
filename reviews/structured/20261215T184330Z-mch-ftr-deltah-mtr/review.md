# Scientific successor review of methanogenesis from H2 and CO2

- Review: 20261215T184330Z-mch-ftr-deltah-mtr
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T18:43:15.650707Z
- Finished UTC: 2026-12-15T18:43:30.030763Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The original Donnelly–Wolfe reconstitution demonstrates use of Ftr-generated 5-formyl-H4MPT by highly purified Mch in the selected dehydration direction. ΔH MTa independently establishes factor III methylation. Both historical findings continue at narrower scopes.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8d16bfe68a3c27297fe81cd5b11a8676d5192330.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METHANOGENESIS-PWY | data/pathways/methanogenesis-from-h2-and-co2.yaml | maintained | methanogenesis from H2 and CO2 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:METHANOGENESIS-PWY | 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36) |
| git diff --check | passed | True | MetaCyc:METHANOGENESIS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The original Donnelly–Wolfe reconstitution demonstrates use of Ftr-generated 5-formyl-H4MPT by highly purified Mch in the selected dehydration direction. ΔH MTa independently establishes factor III methylation. Both historical findings continue at narrower scopes.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

Add Ftr product and purified Mch dehydration evidence from successive additions, source-specific Ftr tetramer evidence, ΔH extraction-method lineage and ΔH Mtr factor III, extract activation and coupled turnover. Retain the two historical findings at exact activity, cofactor and ion-transport scope. The original seven-page JBC reprint records the sequential pH 7 reconstitution, Ftr intermediates, tetramer characterization and a separate depleted-extract rescue. Primary 1983/1984 Methods resolve the strain context of the historical protocol. The 1988 publisher PDF and Radboud author thesis supply inspectable data and figures. A single original NLM author abstract and the coauthor-hosted 1992 article text independently establish what the published report says about MT2. The journal study and thesis overlap experimentally.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:METHANOGENESIS-PWY.

Narrow mch-direction to exact native activity/sample lineage, quantitative reverse kinetic characterization and the outstanding 1985 source-image check. Preserve the prior ΔH preparation-level Mtr finding and limits.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### mch-direction: Match purified Mch dehydration to the exact native activity and preparation

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mch-direction.

In the original 1986 two-enzyme reconstitution, donor-provided highly purified Mch converted Ftr-generated 5-formyl-H4MPT to methenyl-H4MPT at pH 7. The 1985 fraction assay cites a protocol that can now be traced to ΔH. The 1986 reconstitution does not identify the Mch batch or sequence or provide reverse kinetic constants. ENZRXN-662 and ENZRXN-4121 still describe hydrolytic activities. Original 1985 figure pixels and OCR-ambiguous numerical rates remain unverified. Keep the 1986 hydrolysis-specific regulation at its measured direction.

### mtr-cofactor-strain: Resolve ΔH Mtr cofactor state, component identity and ion stoichiometry

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain.

ΔH DSM 1053 MTa carries factor III and accepts the methyl group from 5-methyl-H4MPT. The coupled extracts yield methyl-CoM and require reductive activation. The free methylcobalamin-to-CoM activity can arise from dissociated MTa. These results leave the source complex’s only-cobamide versus FeS-plus-cobamide conflict, the exact CPD-7162 state, native binding component, copy number and sodium ratio unresolved. The Marburg elemental and M. mazei transport measurements retain their own scopes.

## Recommended Actions And Acceptance Checks

### resolve-mch-direction

Recover the original 1985 article figures and evaluate the numerical data with the subsequent 5-formyl extinction-coefficient correction. Seek an exact batch or sequence link for the gifted Fig. 5 Mch, authenticated native activity identity, and direct quantitative reverse kinetics. Preserve the positive purified Fig. 5 dehydration result and the distinct hydrolysis-specific regulation.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-mtr-cofactor-strain

Match the ΔH DSM 1053 factor III preparation to native sequenced components, establish cofactor sites, oxidation state, stoichiometry and Fe/S assignment, and obtain same-preparation vectorial sodium measurements. Retain the artificial free methylcobalamin assay and the Marburg and M. mazei results at their own scopes.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/methanogenesis-from-h2-and-co2.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 125 top-level edges, 0 detailed contexts, and 156 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T011152Z-mtr-primary-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Narrow mch-direction to exact native activity/sample lineage, quantitative reverse kinetic characterization and the outstanding 1985 source-image check. Preserve the prior ΔH preparation-level Mtr finding and limits. |
| projection | Final generated record page and KGX export for MetaCyc:METHANOGENESIS-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Add Ftr product and purified Mch dehydration evidence from successive additions, source-specific Ftr tetramer evidence, ΔH extraction-method lineage and ΔH Mtr factor III, extract activation and coupled turnover. Retain the two historical findings at exact activity, cofactor and ion-transport scope. |
| deltah-coupled-product | hdl:2066/113827, https://hdl.handle.net/2066/113827; Original author thesis (1990), chapters 2–5. Printed pp. 44–46, Fig. 1, pp. 78–81, Figs. 2–3, and pp. 93–112, chapter 5 Tables 1–3, Figs. 5–7. Chapters 3 and 5 overlap the journal studies. | supports | The ΔH DSM 1053 extract assay reported methyl-CoM identification by isotachophoresis. Fig. 1 plots HS-CoM and formaldehyde depletion and the response to oxygen and hydrogen. Individual complementary fractions were inactive in the coupled assay. Adding both restored 198 nmol/min/mg in Table 1. The separate free methylcobalamin assay retained activity in both fractions. In Fig. 6 the enriched MTa fraction plus 5-methyl-H4MPT and titanium(III) citrate yielded methyl-factor III, with a distinct HPLC peak at 18.6 min and characteristic UV-visible spectrum, absent under both individual omission controls. The S-400 preparation contained 2.01 nmol corrinoid/mg. Chapter 5 Fig. 7 distinguishes a heat-labile ATP activation requirement from chemical reductant bypass. |
| deltah-atp-activation | DOI:10.1007/BF00408315, https://doi.org/10.1007/BF00408315; Original Kengen et al. 1988 publisher PDF, printed pp. 405–412, Methods pp. 406–407, Table 1 and Figs. 1–4 pp. 407–408; paper also presented in thesis chapter 3. | supports | ATP stimulates reductive activation in ΔH extracts during a coupled formaldehyde assay. The nucleotide comparison and titanium(III) citrate substitution delimit the result. No per-turnover ATP ratio or current-displacement measurement follows. |
| deltah-mta-report | PMID:1737047, https://pubmed.ncbi.nlm.nih.gov/1737047/; Original NLM XML containing the author abstract. Enriched MTa, oxygen response, corrinoid and electrophoresis. | supports | The authors report an oxygen-sensitive MTa preparation, three 35-, 33- and 31-kDa electrophoretic bands, a 100-kDa native PAGE species and 2.01 nmol factor III/mg. They report methylation with 5-methyl-H4MPT and titanium(III) citrate. The abstract provides neither a sequence assignment to these bands nor the binding subunit. |
| deltah-mt2-reading | PMID:1737047, https://doi.org/10.1016/0167-4838(92)90282-I; Source-bound reading of the coauthor-hosted original article text. Printed pp. 254–259, Tables I–II, Fig. 5A and Figs. 6–8. The retained hash identifies the derived reading. | supports | The published article calls the free methylcobalamin-to-CoM activity MT2. It was oxygen stable, partitioned about 54%/46% between precipitate and supernatant and was recovered at about 35 kDa as well as in the MTa void fraction after gel filtration. The authors explicitly permit dissociation from MTa. The 135-kDa comparator belongs to M. bryantii. The journal page text interleaves columns. Direct thesis figure images corroborate the shared experiments. |
| donnelly-wolfe-ftr-mch | PMID:3097011 https://doi.org/10.1016/S0021-9258(18)66615-3; Original JBC publisher reprint, archived 2019-10-21. Printed pp. 16653–16659 including the miniprint Methods. See pp. 16654–16656, Table I, Figs. 2–5, p. 16657 acknowledgments and p. 16659 Figs. 10–11. | supports | In Fig. 5 homogeneous formyltransferase produces 5-formyl-H4MPT from formyl-MFR and H4MPT. Once the first trace plateaus, a switch to 335 nm and addition of highly purified Mch produces an immediate rise at the methenyl-H4MPT maximum. The pH 7 sequential experiment directly supports dehydration by the supplied preparation. Figs. 3–4 identify the Ftr product by spectrum and HPLC separately from the 10-formyl and methenyl forms. Table I measures 539 μmol/min/mg for the Mono Q preparation, and Figs. 10–11 support a tetramer with approximately 41 kDa subunits. The paper credits Tony DiMarco for providing the Mch, with no exact allele or batch identity. Ref. 13 is the 1985 paper. The sample amount and reverse kinetic constants for Mch are unspecified. |
| escalante1984-extract-method | PMID:6547718 https://doi.org/10.1016/S0021-9258(17)42721-9; Original archived JBC reprint. Printed pp. 9447–9448, preparation of ammonium sulfate-treated extracts and Other Procedures, with ref. 9 on p. 9455. This is ref. 8 of the 1985 Mch paper. | supports | The authors describe the dialyzed supernatant of the 70% ammonium sulfate treatment and refer to Leigh and Wolfe 1983 for cell and G-25 extracts. This is direct documentation of the procedure used in the 1985 paper’s cited method. Its 1984 H4MPT/methenyl/methylene experiments did not independently assay N5-formyl cyclization. |
| leigh-wolfe1983-culture | PMID:6408076 https://doi.org/10.1016/S0021-9258(18)32210-5; Original JBC paper, printed p. 7536. Experimental Procedures, Cells and Cell Extracts and Preparation of Assay Components. The DOI and publicly displayed five-page article were inspected; the retained artifact is a derived reading of the Methods. | supports | The study names strain ΔH for the original culture/extract procedure and details the G-25 fraction. The 1984 cited method refers here for extract preparation. The 1986 Ftr paper also cites this original directly in its miniprint methods. Protocol lineage provides a documented strain context but does not certify the exact 1985 sample or the 1986 donor-provided Mch batch. |

## Limits And Additional Notes

- The original journal PDF for 1992 was unavailable. The full article was inspected through coauthor-hosted text, and the shared experiments were checked against images of the earlier author thesis.
- The coupled extract product identification was reported without the isotachopherogram. The defined-donor half-reaction identifies methyl-factor III but does not establish every step of net methyl-CoM formation in purified MTa.
- A 2.01 nmol/mg content for an enriched preparation neither determines the stoichiometry of the intact complex nor identifies the binding subunit or the exact physiological cob(I) state.
- An ATP activation requirement supplies no transport or per-cycle ATP coefficient. Marburg elemental assignments and M. mazei Go1 transport cannot be transferred to ΔH.
- The primary figure caption and text agree that the first enzyme makes 5-formyl-H4MPT and the second produces methenyl-H4MPT at pH 7. The printed prose and legend differ on buffer details and first-channel labeling; neither discrepancy affects the observed order. The shared experiment is used only at its supported resolution.
- The historical coauthor-hosted 1985 text remains available. The article-level 1985 journal PDF, figure pixels and ambiguous rates were not recovered in this followup. The 1986 paper states that the earlier 5-formyl extinction coefficients were overestimated. Any later recovery of the 1985 rates must take that correction into account.
- The Ftr purification and cross-linking concern isolated native protein without a sequence. The Fig. 5 Mch was highly purified and supplied by Tony DiMarco. The source neither names its strain and allele nor demonstrates that it was the same batch as the hydrolysis study. Mg, Mn and 10-formyl regulation remain attached to the hydrolysis assays.
- Fig. 5 is a sequential in vitro chemical handoff. It supplies no reverse Km or kcat, physical channeling or whole-cell flux. Table II reports partial Ftr-dependent rescue of methane formation in a different depleted-extract assay. It is not a direct Mch assay.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T184330Z-mch-ftr-deltah-mtr
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of methanogenesis from H2 and CO2
started_at: '2026-12-15T18:43:15.650707Z'
finished_at: '2026-12-15T18:43:30.030763Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The original Donnelly–Wolfe reconstitution demonstrates use of Ftr-generated
  5-formyl-H4MPT by highly purified Mch in the selected dehydration direction. ΔH
  MTa independently establishes factor III methylation. Both historical findings continue
  at narrower scopes.
source:
  git_revision: 8d16bfe68a3c27297fe81cd5b11a8676d5192330
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: c3b70421a052a02991122088f236e35bd4766cdbc5e3a7b6b7c0f6c5f81921d7
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    sha256: 88bf89960abf6731f9054e662c181c917b73d451905ca24172acb5a2faf74399
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
    sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
    role: context
  - path: reviews/structured/20261215T011152Z-mtr-primary-followup/review.yaml
    sha256: 849309b84f5d1ed3db94bd79e4797afca8da634abe7fe2580c84a53071f0fb1b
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
- target_id: MetaCyc:METHANOGENESIS-PWY
  path: data/pathways/methanogenesis-from-h2-and-co2.yaml
  label: methanogenesis from H2 and CO2
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:METHANOGENESIS-PWY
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
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36)
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/methanogenesis-from-h2-and-co2.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: 88bf89960abf6731f9054e662c181c917b73d451905ca24172acb5a2faf74399
  summary: The current native record has 125 top-level edges, 0 detailed contexts,
    and 156 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T011152Z-mtr-primary-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: context_only
  snapshot_sha256: 849309b84f5d1ed3db94bd79e4797afca8da634abe7fe2580c84a53071f0fb1b
  summary: Narrow mch-direction to exact native activity/sample lineage, quantitative
    reverse kinetic characterization and the outstanding 1985 source-image check.
    Preserve the prior ΔH preparation-level Mtr finding and limits.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:METHANOGENESIS-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
  summary: Add Ftr product and purified Mch dehydration evidence from successive additions,
    source-specific Ftr tetramer evidence, ΔH extraction-method lineage and ΔH Mtr
    factor III, extract activation and coupled turnover. Retain the two historical
    findings at exact activity, cofactor and ion-transport scope.
- evidence_id: deltah-coupled-product
  kind: primary_source
  reference: hdl:2066/113827, https://hdl.handle.net/2066/113827
  locator: Original author thesis (1990), chapters 2–5. Printed pp. 44–46, Fig. 1,
    pp. 78–81, Figs. 2–3, and pp. 93–112, chapter 5 Tables 1–3, Figs. 5–7. Chapters
    3 and 5 overlap the journal studies.
  summary: The ΔH DSM 1053 extract assay reported methyl-CoM identification by isotachophoresis.
    Fig. 1 plots HS-CoM and formaldehyde depletion and the response to oxygen and
    hydrogen. Individual complementary fractions were inactive in the coupled assay.
    Adding both restored 198 nmol/min/mg in Table 1. The separate free methylcobalamin
    assay retained activity in both fractions. In Fig. 6 the enriched MTa fraction
    plus 5-methyl-H4MPT and titanium(III) citrate yielded methyl-factor III, with
    a distinct HPLC peak at 18.6 min and characteristic UV-visible spectrum, absent
    under both individual omission controls. The S-400 preparation contained 2.01
    nmol corrinoid/mg. Chapter 5 Fig. 7 distinguishes a heat-labile ATP activation
    requirement from chemical reductant bypass.
  snapshot_sha256: 6dff64a86325bad01b4dd7d850c9c4240c2cfb2ab9d7a28725c3c73e753d934b
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: deltah-atp-activation
  kind: primary_source
  reference: DOI:10.1007/BF00408315, https://doi.org/10.1007/BF00408315
  locator: Original Kengen et al. 1988 publisher PDF, printed pp. 405–412, Methods
    pp. 406–407, Table 1 and Figs. 1–4 pp. 407–408; paper also presented in thesis
    chapter 3.
  summary: ATP stimulates reductive activation in ΔH extracts during a coupled formaldehyde
    assay. The nucleotide comparison and titanium(III) citrate substitution delimit
    the result. No per-turnover ATP ratio or current-displacement measurement follows.
  snapshot_sha256: 7a2a17aa4d92ca7f297e4715bc529cf50dff28b151f1a8e37411ff1dbfff7178
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: deltah-mta-report
  kind: primary_source
  reference: PMID:1737047, https://pubmed.ncbi.nlm.nih.gov/1737047/
  locator: Original NLM XML containing the author abstract. Enriched MTa, oxygen response,
    corrinoid and electrophoresis.
  summary: The authors report an oxygen-sensitive MTa preparation, three 35-, 33-
    and 31-kDa electrophoretic bands, a 100-kDa native PAGE species and 2.01 nmol
    factor III/mg. They report methylation with 5-methyl-H4MPT and titanium(III) citrate.
    The abstract provides neither a sequence assignment to these bands nor the binding
    subunit.
  snapshot_sha256: 3b0b9243a6bf2653ceb24b37d306a45e76f9804bd6c039d24e3afd90b8e9c701
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: deltah-mt2-reading
  kind: primary_source
  reference: PMID:1737047, https://doi.org/10.1016/0167-4838(92)90282-I
  locator: Source-bound reading of the coauthor-hosted original article text. Printed
    pp. 254–259, Tables I–II, Fig. 5A and Figs. 6–8. The retained hash identifies
    the derived reading.
  summary: The published article calls the free methylcobalamin-to-CoM activity MT2.
    It was oxygen stable, partitioned about 54%/46% between precipitate and supernatant
    and was recovered at about 35 kDa as well as in the MTa void fraction after gel
    filtration. The authors explicitly permit dissociation from MTa. The 135-kDa comparator
    belongs to M. bryantii. The journal page text interleaves columns. Direct thesis
    figure images corroborate the shared experiments.
  snapshot_sha256: 711f8bd6a59c24439c89b5417f1cce1709329a26c23870a39df189a4962e4194
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: donnelly-wolfe-ftr-mch
  kind: primary_source
  reference: PMID:3097011 https://doi.org/10.1016/S0021-9258(18)66615-3
  locator: Original JBC publisher reprint, archived 2019-10-21. Printed pp. 16653–16659
    including the miniprint Methods. See pp. 16654–16656, Table I, Figs. 2–5, p. 16657
    acknowledgments and p. 16659 Figs. 10–11.
  summary: In Fig. 5 homogeneous formyltransferase produces 5-formyl-H4MPT from formyl-MFR
    and H4MPT. Once the first trace plateaus, a switch to 335 nm and addition of highly
    purified Mch produces an immediate rise at the methenyl-H4MPT maximum. The pH
    7 sequential experiment directly supports dehydration by the supplied preparation.
    Figs. 3–4 identify the Ftr product by spectrum and HPLC separately from the 10-formyl
    and methenyl forms. Table I measures 539 μmol/min/mg for the Mono Q preparation,
    and Figs. 10–11 support a tetramer with approximately 41 kDa subunits. The paper
    credits Tony DiMarco for providing the Mch, with no exact allele or batch identity.
    Ref. 13 is the 1985 paper. The sample amount and reverse kinetic constants for
    Mch are unspecified.
  snapshot_sha256: 364ca57a613ee0f851faa842f276814877acdca7b9c1c3f0e83dbf2ae2aeff1e
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: escalante1984-extract-method
  kind: primary_source
  reference: PMID:6547718 https://doi.org/10.1016/S0021-9258(17)42721-9
  locator: Original archived JBC reprint. Printed pp. 9447–9448, preparation of ammonium
    sulfate-treated extracts and Other Procedures, with ref. 9 on p. 9455. This is
    ref. 8 of the 1985 Mch paper.
  summary: The authors describe the dialyzed supernatant of the 70% ammonium sulfate
    treatment and refer to Leigh and Wolfe 1983 for cell and G-25 extracts. This is
    direct documentation of the procedure used in the 1985 paper’s cited method. Its
    1984 H4MPT/methenyl/methylene experiments did not independently assay N5-formyl
    cyclization.
  snapshot_sha256: 8603e7d8c5b4b480bd6b4f002a03c4a04e3db14fe3e1c3bda4828f30b2a05355
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: leigh-wolfe1983-culture
  kind: primary_source
  reference: PMID:6408076 https://doi.org/10.1016/S0021-9258(18)32210-5
  locator: Original JBC paper, printed p. 7536. Experimental Procedures, Cells and
    Cell Extracts and Preparation of Assay Components. The DOI and publicly displayed
    five-page article were inspected; the retained artifact is a derived reading of
    the Methods.
  summary: The study names strain ΔH for the original culture/extract procedure and
    details the G-25 fraction. The 1984 cited method refers here for extract preparation.
    The 1986 Ftr paper also cites this original directly in its miniprint methods.
    Protocol lineage provides a documented strain context but does not certify the
    exact 1985 sample or the 1986 donor-provided Mch batch.
  snapshot_sha256: e30f0e00d972176db8c7e6fc6607245bc9d6dcf2f5cc306e334a5dc64a237d79
  support: supports
  accessed_at: '2026-12-15T18:43:30.030763Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The original Donnelly–Wolfe reconstitution demonstrates use of Ftr-generated
    5-formyl-H4MPT by highly purified Mch in the selected dehydration direction. ΔH
    MTa independently establishes factor III methylation. Both historical findings
    continue at narrower scopes.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - native
  - deltah-coupled-product
  - deltah-atp-activation
  - deltah-mta-report
  - deltah-mt2-reading
  - donnelly-wolfe-ftr-mch
  - escalante1984-extract-method
  - leigh-wolfe1983-culture
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Add Ftr product and purified Mch dehydration evidence from successive additions,
    source-specific Ftr tetramer evidence, ΔH extraction-method lineage and ΔH Mtr
    factor III, extract activation and coupled turnover. Retain the two historical
    findings at exact activity, cofactor and ion-transport scope. The original seven-page
    JBC reprint records the sequential pH 7 reconstitution, Ftr intermediates, tetramer
    characterization and a separate depleted-extract rescue. Primary 1983/1984 Methods
    resolve the strain context of the historical protocol. The 1988 publisher PDF
    and Radboud author thesis supply inspectable data and figures. A single original
    NLM author abstract and the coauthor-hosted 1992 article text independently establish
    what the published report says about MT2. The journal study and thesis overlap
    experimentally.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - native
  - deltah-coupled-product
  - deltah-atp-activation
  - deltah-mta-report
  - deltah-mt2-reading
  - donnelly-wolfe-ftr-mch
  - escalante1984-extract-method
  - leigh-wolfe1983-culture
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Narrow mch-direction to exact native activity/sample lineage, quantitative
    reverse kinetic characterization and the outstanding 1985 source-image check.
    Preserve the prior ΔH preparation-level Mtr finding and limits.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - native
  - deltah-coupled-product
  - deltah-atp-activation
  - deltah-mta-report
  - deltah-mt2-reading
  - donnelly-wolfe-ftr-mch
  - escalante1984-extract-method
  - leigh-wolfe1983-culture
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - projection
findings:
- finding_id: mch-direction
  issue_key: methanogenesis-from-h2-and-co2-20261212-mch-direction
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Match purified Mch dehydration to the exact native activity and preparation
  description: In the original 1986 two-enzyme reconstitution, donor-provided highly
    purified Mch converted Ftr-generated 5-formyl-H4MPT to methenyl-H4MPT at pH 7.
    The 1985 fraction assay cites a protocol that can now be traced to ΔH. The 1986
    reconstitution does not identify the Mch batch or sequence or provide reverse
    kinetic constants. ENZRXN-662 and ENZRXN-4121 still describe hydrolytic activities.
    Original 1985 figure pixels and OCR-ambiguous numerical rates remain unverified.
    Keep the 1986 hydrolysis-specific regulation at its measured direction.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  field_paths:
  - mechanistic_edges[native-ne003]
  - mechanistic_edges[native-ne010]
  - mechanistic_edges[native-ne024]
  - mechanistic_edges[native-ne027]
  - mechanistic_edges[native-ne049]
  - mechanistic_edges[native-ne122]
  - mechanistic_edges[native-ne124]
  - mechanistic_edges[native-ne125]
  evidence_ids:
  - native
  - deltah-coupled-product
  - deltah-atp-activation
  - deltah-mta-report
  - deltah-mt2-reading
  - donnelly-wolfe-ftr-mch
  - escalante1984-extract-method
  - leigh-wolfe1983-culture
  - predecessor
  normalization_reason: The direct purified-preparation direction is established.
    The Figure 5 donor, procedural strain lineage, sequence mapping and kinetic measurements
    have different evidentiary scopes. The exact native activity discrepancy therefore
    persists.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001121Z-methanogenesis-hydrogen-causal-graph
    finding_id: mch-direction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup
    finding_id: mch-direction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-mtr-primary-followup
    finding_id: mch-direction
- finding_id: mtr-cofactor-strain
  issue_key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve ΔH Mtr cofactor state, component identity and ion stoichiometry
  description: ΔH DSM 1053 MTa carries factor III and accepts the methyl group from
    5-methyl-H4MPT. The coupled extracts yield methyl-CoM and require reductive activation.
    The free methylcobalamin-to-CoM activity can arise from dissociated MTa. These
    results leave the source complex’s only-cobamide versus FeS-plus-cobamide conflict,
    the exact CPD-7162 state, native binding component, copy number and sodium ratio
    unresolved. The Marburg elemental and M. mazei transport measurements retain their
    own scopes.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  field_paths:
  - mechanistic_edges[native-ne052]
  - mechanistic_edges[native-ne107]
  - mechanistic_edges[native-ne108]
  - mechanistic_edges[native-ne123]
  evidence_ids:
  - native
  - deltah-coupled-product
  - deltah-atp-activation
  - deltah-mta-report
  - deltah-mt2-reading
  - donnelly-wolfe-ftr-mch
  - escalante1984-extract-method
  - leigh-wolfe1983-culture
  - predecessor
  normalization_reason: The matched ΔH preparation resolves the former lack of direct
    strain-specific activity and factor III evidence. The native assembly, precise
    cofactor form and transport stoichiometry require different measurements.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001121Z-methanogenesis-hydrogen-causal-graph
    finding_id: mtr-cofactor-strain
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup
    finding_id: mtr-cofactor-strain
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-mtr-primary-followup
    finding_id: mtr-cofactor-strain
actions:
- action_id: resolve-mch-direction
  description: Recover the original 1985 article figures and evaluate the numerical
    data with the subsequent 5-formyl extinction-coefficient correction. Seek an exact
    batch or sequence link for the gifted Fig. 5 Mch, authenticated native activity
    identity, and direct quantitative reverse kinetics. Preserve the positive purified
    Fig. 5 dehydration result and the distinct hydrolysis-specific regulation.
  finding_ids:
  - mch-direction
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
- action_id: resolve-mtr-cofactor-strain
  description: Match the ΔH DSM 1053 factor III preparation to native sequenced components,
    establish cofactor sites, oxidation state, stoichiometry and Fe/S assignment,
    and obtain same-preparation vectorial sodium measurements. Retain the artificial
    free methylcobalamin assay and the Marburg and M. mazei results at their own scopes.
  finding_ids:
  - mtr-cofactor-strain
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
limitations:
- The original journal PDF for 1992 was unavailable. The full article was inspected
  through coauthor-hosted text, and the shared experiments were checked against images
  of the earlier author thesis.
- The coupled extract product identification was reported without the isotachopherogram.
  The defined-donor half-reaction identifies methyl-factor III but does not establish
  every step of net methyl-CoM formation in purified MTa.
- A 2.01 nmol/mg content for an enriched preparation neither determines the stoichiometry
  of the intact complex nor identifies the binding subunit or the exact physiological
  cob(I) state.
- An ATP activation requirement supplies no transport or per-cycle ATP coefficient.
  Marburg elemental assignments and M. mazei Go1 transport cannot be transferred to
  ΔH.
- The primary figure caption and text agree that the first enzyme makes 5-formyl-H4MPT
  and the second produces methenyl-H4MPT at pH 7. The printed prose and legend differ
  on buffer details and first-channel labeling; neither discrepancy affects the observed
  order. The shared experiment is used only at its supported resolution.
- The historical coauthor-hosted 1985 text remains available. The article-level 1985
  journal PDF, figure pixels and ambiguous rates were not recovered in this followup.
  The 1986 paper states that the earlier 5-formyl extinction coefficients were overestimated.
  Any later recovery of the 1985 rates must take that correction into account.
- The Ftr purification and cross-linking concern isolated native protein without a
  sequence. The Fig. 5 Mch was highly purified and supplied by Tony DiMarco. The source
  neither names its strain and allele nor demonstrates that it was the same batch
  as the hydrolysis study. Mg, Mn and 10-formyl regulation remain attached to the
  hydrolysis assays.
- Fig. 5 is a sequential in vitro chemical handoff. It supplies no reverse Km or kcat,
  physical channeling or whole-cell flux. Table II reports partial Ftr-dependent rescue
  of methane formation in a different depleted-extract assay. It is not a direct Mch
  assay.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T011152Z-mtr-primary-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
