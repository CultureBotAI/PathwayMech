# Scientific successor review of methanogenesis from H2 and CO2

- Review: 20261215T214147Z-factor-iii-redox-state
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Kengen’s ΔH MTa fraction contained factor III. Methyl-factor III was identified by HPLC and UV-visible comparison after adding methyl-H4MPT and Ti(III) citrate. Those experiments establish the corrinoid family and its methylation. Assignment of the exact Co(I) factor III state to the intact Mtr enzyme in this directed edge remains a prediction.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METHANOGENESIS-PWY | data/pathways/methanogenesis-from-h2-and-co2.yaml | maintained | methanogenesis from H2 and CO2 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:METHANOGENESIS-PWY | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:METHANOGENESIS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

Kengen’s ΔH MTa fraction contained factor III. Methyl-factor III was identified by HPLC and UV-visible comparison after adding methyl-H4MPT and Ti(III) citrate. Those experiments establish the corrinoid family and its methylation. Assignment of the exact Co(I) factor III state to the intact Mtr enzyme in this directed edge remains a prediction.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The six deposited reactions retain their native directions and material coefficients. Fusaro enzyme assays, Marburg source materials and strain 227 cell extracts each have explicit roles. The retained Mtr activity evidence preserves the issuer disagreement and separate physical cofactor observations. Kengen’s ΔH MTa fraction contained factor III. Methyl-factor III was identified by HPLC and UV-visible comparison after adding methyl-H4MPT and Ti(III) citrate. Those experiments establish the corrinoid family and its methylation. Assignment of the exact Co(I) factor III state to the intact Mtr enzyme in this directed edge remains a prediction. Six original papers establish the preparation, assay direction, substrate, measured product or reporter and limits on transfer between strains. Fusaro Fmd directly released CO2 on oxidation. Methanofuran formed carbamate in solution. Strain 227 and ΔH extracts converted carrier-bound carbon to methane. Extracted Fusaro cofactor yielded GMP and alkylated molybdopterin. Bulk elemental measurements and molybdenum EPR have different resolution. Cyanide susceptibility depended on strain and metal. The original Marburg Mtr and ΔH factor III sources retain their separate evidence.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:METHANOGENESIS-PWY.

Both predecessor findings remain open. Removing the unverified Mtr-to-FeS assignment corrects the graph. Fmd assays and downstream methane production do not resolve either the exact ΔH Mtr cofactor or the remaining Mch preparation and activity mapping. The relevant projected edge explicitly marks the untested molecular assignment as a prediction.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### mch-direction: Match purified Mch dehydration to the exact native activity and preparation

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mch-direction.

In the original 1986 two-enzyme reconstitution, donor-provided highly purified Mch converted Ftr-generated 5-formyl-H4MPT to methenyl-H4MPT at pH 7. The 1985 fraction assay cites a protocol that can now be traced to ΔH. The 1986 reconstitution does not identify the Mch batch or sequence or provide reverse kinetic constants. ENZRXN-662 and ENZRXN-4121 still describe hydrolytic activities. Original 1985 figure pixels and OCR-ambiguous numerical rates remain unverified. Keep the 1986 hydrolysis-specific regulation at its measured direction.

### mtr-cofactor-strain: The FeS annotation is confined to the source activity and the exact ΔH cofactor and transport measurements remain unresolved

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain.

ENZRXN-702 lists a generic iron–sulfur cluster, while CPLX-643 names the cobamide as its only prosthetic group. The Marburg enzyme preparation had a spectrum consistent with FeS and contained non-heme iron and acid-labile sulfur. Subunit-specific analysis in the same paper localized cobalt. The ΔH fraction experiments identified factor III and its methylation. These observations support preserving the source disagreement on the enzyme-to-activity relation. The ΔH iron–sulfur assignment, the state and site of the organic cofactor, copies of bound components, and same-preparation sodium coupling remain unresolved.

Disposition: The graph representation of the FeS claim is corrected. The broader predecessor issue remains open because the exact ΔH physical cofactor state, site, stoichiometry and vectorial sodium measurement remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-mch-direction

Recover the original 1985 article figures and evaluate the numerical data with the subsequent 5-formyl extinction-coefficient correction. Seek an exact batch or sequence link for the gifted Fig. 5 Mch, authenticated native activity identity, and direct quantitative reverse kinetics. Preserve the positive purified Fig. 5 dehydration result and the distinct hydrolysis-specific regulation.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-mtr-cofactor-strain

Keep the two issuer claims on their specific source frames and preserve the Marburg elemental observations. Establish whether the ΔH assembly uses an iron–sulfur cluster using a strain-identified preparation. Resolve the exact organic cofactor state, subunit and copy assignments and vectorial sodium coupling with same-preparation evidence.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/methanogenesis-from-h2-and-co2.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 124 top-level edges, 0 detailed contexts, and 159 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T184330Z-mch-ftr-deltah-mtr/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Both predecessor findings remain open. Removing the unverified Mtr-to-FeS assignment corrects the graph. Fmd assays and downstream methane production do not resolve either the exact ΔH Mtr cofactor or the remaining Mch preparation and activity mapping. The relevant projected edge explicitly marks the untested molecular assignment as a prediction. |
| projection | Final generated record page and KGX export for MetaCyc:METHANOGENESIS-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The six deposited reactions retain their native directions and material coefficients. Fusaro enzyme assays, Marburg source materials and strain 227 cell extracts each have explicit roles. The retained Mtr activity evidence preserves the issuer disagreement and separate physical cofactor observations. Kengen’s ΔH MTa fraction contained factor III. Methyl-factor III was identified by HPLC and UV-visible comparison after adding methyl-H4MPT and Ti(III) citrate. Those experiments establish the corrinoid family and its methylation. Assignment of the exact Co(I) factor III state to the intact Mtr enzyme in this directed edge remains a prediction. |
| deltah-coupled-product | hdl:2066/113827, https://hdl.handle.net/2066/113827; Original author thesis (1990), chapters 2–5. Printed pp. 44–46, Fig. 1, pp. 78–81, Figs. 2–3, and pp. 93–112, chapter 5 Tables 1–3, Figs. 5–7. Chapters 3 and 5 overlap the journal studies. | supports | The ΔH DSM 1053 extract assay reported methyl-CoM identification by isotachophoresis. Fig. 1 plots HS-CoM and formaldehyde depletion and the response to oxygen and hydrogen. Individual complementary fractions were inactive in the coupled assay. Adding both restored 198 nmol/min/mg in Table 1. The separate free methylcobalamin assay retained activity in both fractions. In Fig. 6 the enriched MTa fraction plus 5-methyl-H4MPT and titanium(III) citrate yielded methyl-factor III, with a distinct HPLC peak at 18.6 min and characteristic UV-visible spectrum, absent under both individual omission controls. The S-400 preparation contained 2.01 nmol corrinoid/mg. Chapter 5 Fig. 7 distinguishes a heat-labile ATP activation requirement from chemical reductant bypass. |
| deltah-atp-activation | DOI:10.1007/BF00408315, https://doi.org/10.1007/BF00408315; Original Kengen et al. 1988 publisher PDF, printed pp. 405–412, Methods pp. 406–407, Table 1 and Figs. 1–4 pp. 407–408; paper also presented in thesis chapter 3. | supports | ATP stimulates reductive activation in ΔH extracts during a coupled formaldehyde assay. The nucleotide comparison and titanium(III) citrate substitution delimit the result. No per-turnover ATP ratio or current-displacement measurement follows. |
| deltah-mta-report | PMID:1737047, https://pubmed.ncbi.nlm.nih.gov/1737047/; Original NLM XML containing the author abstract. Enriched MTa, oxygen response, corrinoid and electrophoresis. | supports | The authors report an oxygen-sensitive MTa preparation, three 35-, 33- and 31-kDa electrophoretic bands, a 100-kDa native PAGE species and 2.01 nmol factor III/mg. They report methylation with 5-methyl-H4MPT and titanium(III) citrate. The abstract provides neither a sequence assignment to these bands nor the binding subunit. |
| deltah-mt2-reading | PMID:1737047, https://doi.org/10.1016/0167-4838(92)90282-I; Source-bound reading of the coauthor-hosted original article text. Printed pp. 254–259, Tables I–II, Fig. 5A and Figs. 6–8. The retained hash identifies the derived reading. | supports | The published article calls the free methylcobalamin-to-CoM activity MT2. It was oxygen stable, partitioned about 54%/46% between precipitate and supernatant and was recovered at about 35 kDa as well as in the MTa void fraction after gel filtration. The authors explicitly permit dissociation from MTa. The 135-kDa comparator belongs to M. bryantii. The journal page text interleaves columns. Direct thesis figure images corroborate the shared experiments. |
| donnelly-wolfe-ftr-mch | PMID:3097011 https://doi.org/10.1016/S0021-9258(18)66615-3; Original JBC publisher reprint, archived 2019-10-21. Printed pp. 16653–16659 including the miniprint Methods. See pp. 16654–16656, Table I, Figs. 2–5, p. 16657 acknowledgments and p. 16659 Figs. 10–11. | supports | In Fig. 5 homogeneous formyltransferase produces 5-formyl-H4MPT from formyl-MFR and H4MPT. Once the first trace plateaus, a switch to 335 nm and addition of highly purified Mch produces an immediate rise at the methenyl-H4MPT maximum. The pH 7 sequential experiment directly supports dehydration by the supplied preparation. Figs. 3–4 identify the Ftr product by spectrum and HPLC separately from the 10-formyl and methenyl forms. Table I measures 539 μmol/min/mg for the Mono Q preparation, and Figs. 10–11 support a tetramer with approximately 41 kDa subunits. The paper credits Tony DiMarco for providing the Mch, with no exact allele or batch identity. Ref. 13 is the 1985 paper. The sample amount and reverse kinetic constants for Mch are unspecified. |
| escalante1984-extract-method | PMID:6547718 https://doi.org/10.1016/S0021-9258(17)42721-9; Original archived JBC reprint. Printed pp. 9447–9448, preparation of ammonium sulfate-treated extracts and Other Procedures, with ref. 9 on p. 9455. This is ref. 8 of the 1985 Mch paper. | supports | The authors describe the dialyzed supernatant of the 70% ammonium sulfate treatment and refer to Leigh and Wolfe 1983 for cell and G-25 extracts. This is direct documentation of the procedure used in the 1985 paper’s cited method. Its 1984 H4MPT/methenyl/methylene experiments did not independently assay N5-formyl cyclization. |
| leigh-wolfe1983-culture | PMID:6408076 https://doi.org/10.1016/S0021-9258(18)32210-5; Original JBC paper, printed p. 7536. Experimental Procedures, Cells and Cell Extracts and Preparation of Assay Components. The DOI and publicly displayed five-page article were inspected; the retained artifact is a derived reading of the Methods. | supports | The study names strain ΔH for the original culture/extract procedure and details the G-25 fraction. The 1984 cited method refers here for extract preparation. The 1986 Ftr paper also cites this original directly in its miniprint methods. Protocol lineage provides a documented strain context but does not certify the exact 1985 sample or the 1986 donor-provided Mch batch. |
| activity-fes-slot | MetaCyc:ENZRXN-702; META 27.0. Enzymatic-Reaction ENZRXN-702, first cofactor slot, generic class and linked-comment citation to Harms95. | supports | The activity frame specifies FeS-Centers. Its comment reports eight irons and eight acid-labile sulfurs per mol enzyme and cites the 1995 paper. |
| complex-prosthetic-group | MetaCyc:CPLX-643; META 27.0. Protein CPLX-643, comment field, paragraph beginning Primary structure analysis. | supports | The linked physical-complex frame identifies a cobamide as its only prosthetic group. The statement and its native taxon pointers are retained. |
| marburg-elemental | PMID:8477726; Print pp. 537–538 and 540–541, Cofactor content, Tables 3 and 4. | supports | The Marburg preparation had spectral evidence for iron–sulfur clusters. Table 3 gives 54.8 nmol non-heme iron and 50.6 nmol acid-labile sulfur per mg. Table 4 traces cobalt to an apparent 23-kDa band. |
| marburg-recalculation | PMID:7737157; Discussion, p. 646, metal-content paragraph and its 1993 citation. | supports | The 1995 article cites the 1993 elemental data on an assumed 160-kDa basis. Its independent subunit characterization did not localize an iron–sulfur cluster in ΔH. |
| marburg-mechanism | PMID:8001564; Introduction, p. 465, and Discussion, p. 471. | supports | The 1994 paper cites the earlier Marburg iron–sulfur estimate using an assumed 155-kDa mass. Its corrinoid and activity results have their own direct experimental basis. |
| fusaro-co2-exchange | PMID:9342247; Printed pp. 919–922, Fusaro/Marburg source materials, Figures 3A–C and 4A–B. | supports | Carbonic anhydrase accelerated initial acidification during oxidation without changing benzylviologen reduction. The separate radiocarbon experiment measured formyl-group exchange and HPLC detected free methanofuran. |
| solution-mfr-carbamate | PMID:10824097; Printed pp. 3132–3135, methods, Tables 2–3. | supports | Authentic methanofuran showed reversible solution carbamate formation. The pH 7.0 kinetics in Table 2 are for furfurylamine. Table 3 compares matched native-methanofuran tubes with and without added protein. |
| extract-carbon-endpoints | PMID:3924891; Printed pp. 127–129, methods and Tables 1–3. | supports | Strain ΔH and strain 227 extracts converted added formyl-labeled methanofuran to gaseous methane. Both also used methyl-H4MPT in separate endpoint assays. The downstream endpoint does not assign a purified Ftr or Mtr. |
| fusaro-bulk-elemental | PMID:2125267; Printed pp. 368–370, Fusaro preparation, Figure 2, Table 2 and pterin quantification. | supports | Purified Fusaro protein contained non-heme iron, acid-labile sulfur, molybdenum and pterin on a specified protein mass basis. The bands and bulk totals do not yield iron–sulfur cluster sites or counts. |
| fusaro-mgd-extract | PMID:2253782; FEBS Letters, printed pp. 49–51, Figures 2–5 and matching standards. | supports | Nucleotide pyrophosphatase treatment of the purified, alkylated Fusaro derivative gave GMP and a molybdopterin derivative. Phosphatase treatment supplied independent chromatographic comparisons. The studies identify the ligand moiety. |
| fmd-metals-cyanide | PMID:8125106; Printed pp. 478–482, organism source, Tables 1–3, Figures 1–2 and radiolabeled cyanide control. | supports | Separate Fusaro and Marburg Mo enzymes lost activity with KCN under their recorded conditions. Under matching Marburg conditions, changing the metal changed the response. Partial recovery concerned the Marburg Mo enzyme. |
| state-or-assignment-observation | hdl:2066/113827; Kengen, ch. 5, printed pp. 108–109, Figs. 6–7, cofactor extraction, product retention time, UV-visible spectrum and separate substrate/reductant omissions. | supports | The MTa preparation yielded methyl-factor III with methyl-H4MPT and Ti(III) citrate. Those analyses identified a methylated derivative; they did not measure occupancy of exact cob(I)amide in intact CPLX-643. |

## Limits And Additional Notes

- The original journal PDF for 1992 was unavailable. The full article was inspected through coauthor-hosted text, and the shared experiments were checked against images of the earlier author thesis.
- The coupled extract product identification was reported without the isotachopherogram. The defined-donor half-reaction identifies methyl-factor III but does not establish every step of net methyl-CoM formation in purified MTa.
- A 2.01 nmol/mg content for an enriched preparation neither determines the stoichiometry of the intact complex nor identifies the binding subunit or the exact physiological cob(I) state.
- An ATP activation requirement supplies no transport or per-cycle ATP coefficient. Marburg elemental assignments and M. mazei Go1 transport cannot be transferred to ΔH.
- The primary figure caption and text agree that the first enzyme makes 5-formyl-H4MPT and the second produces methenyl-H4MPT at pH 7. The printed prose and legend differ on buffer details and first-channel labeling; neither discrepancy affects the observed order. The shared experiment is used only at its supported resolution.
- The historical coauthor-hosted 1985 text remains available. The article-level 1985 journal PDF, figure pixels and ambiguous rates were not recovered in this followup. The 1986 paper states that the earlier 5-formyl extinction coefficients were overestimated. Any later recovery of the 1985 rates must take that correction into account.
- The Ftr purification and cross-linking concern isolated native protein without a sequence. The Fig. 5 Mch was highly purified and supplied by Tony DiMarco. The source neither names its strain and allele nor demonstrates that it was the same batch as the hydrolysis study. Mg, Mn and 10-formyl regulation remain attached to the hydrolysis assays.
- Fig. 5 is a sequential in vitro chemical handoff. It supplies no reverse Km or kcat, physical channeling or whole-cell flux. Table II reports partial Ftr-dependent rescue of methane formation in a different depleted-extract assay. It is not a direct Mch assay.
- The two MetaCyc 27.0 statements remain publicly traceable. Removal of the ΔH/species-level FeS edge is agnostic about its physical presence. Marburg component measurements and the separate M. mazei structural preprint do not identify a cluster in the ΔH preparation.
- The Fmd reaction is drawn in the biosynthetic direction. The 1997 Fusaro experiment measured oxidation and isotope exchange with an artificial acceptor in the oxidation assay. Proton-exchange NMR identified a solution carbamate. No enzyme-bound intermediate, physiological electron-partner sequence or native proton coefficient was measured in those experiments.
- Whole-extract tracer endpoints include steps downstream of methyl-CoM. The 1990 cofactor extraction did not measure the ligand multiplicity at an intact metal site. The Marburg cyanide recovery experiment and W comparator retain their own strain and metal identities.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-factor-iii-redox-state
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of methanogenesis from H2 and CO2
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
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
summary: Kengen’s ΔH MTa fraction contained factor III. Methyl-factor III was identified
  by HPLC and UV-visible comparison after adding methyl-H4MPT and Ti(III) citrate.
  Those experiments establish the corrinoid family and its methylation. Assignment
  of the exact Co(I) factor III state to the intact Mtr enzyme in this directed edge
  remains a prediction.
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
  - path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    sha256: bdec0ab7393c9623f8d6ecf4f5d4be6152ee9cefc04cd5dde32a0b5f0f613430
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T184330Z-mch-ftr-deltah-mtr/review.yaml
    sha256: c22689104c21ba1b936a93acc7c18a8fb9c8dd0b97e01cdeab9742e225a36b58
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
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
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: bdec0ab7393c9623f8d6ecf4f5d4be6152ee9cefc04cd5dde32a0b5f0f613430
  summary: The current native record has 124 top-level edges, 0 detailed contexts,
    and 159 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T184330Z-mch-ftr-deltah-mtr/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: c22689104c21ba1b936a93acc7c18a8fb9c8dd0b97e01cdeab9742e225a36b58
  summary: Both predecessor findings remain open. Removing the unverified Mtr-to-FeS
    assignment corrects the graph. Fmd assays and downstream methane production do
    not resolve either the exact ΔH Mtr cofactor or the remaining Mch preparation
    and activity mapping. The relevant projected edge explicitly marks the untested
    molecular assignment as a prediction.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:METHANOGENESIS-PWY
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
  summary: The six deposited reactions retain their native directions and material
    coefficients. Fusaro enzyme assays, Marburg source materials and strain 227 cell
    extracts each have explicit roles. The retained Mtr activity evidence preserves
    the issuer disagreement and separate physical cofactor observations. Kengen’s
    ΔH MTa fraction contained factor III. Methyl-factor III was identified by HPLC
    and UV-visible comparison after adding methyl-H4MPT and Ti(III) citrate. Those
    experiments establish the corrinoid family and its methylation. Assignment of
    the exact Co(I) factor III state to the intact Mtr enzyme in this directed edge
    remains a prediction.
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: activity-fes-slot
  kind: database
  reference: MetaCyc:ENZRXN-702
  locator: META 27.0. Enzymatic-Reaction ENZRXN-702, first cofactor slot, generic
    class and linked-comment citation to Harms95.
  support: supports
  snapshot_sha256: 43654a4f9da9163dfae76762d43835870b96f429b0e37def284e515b8f1c732e
  summary: The activity frame specifies FeS-Centers. Its comment reports eight irons
    and eight acid-labile sulfurs per mol enzyme and cites the 1995 paper.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: complex-prosthetic-group
  kind: database
  reference: MetaCyc:CPLX-643
  locator: META 27.0. Protein CPLX-643, comment field, paragraph beginning Primary
    structure analysis.
  support: supports
  snapshot_sha256: d3db4bbc5f7a75aff77bc50278c3ff24094e715a9333efc31f2daa541e7df78e
  summary: The linked physical-complex frame identifies a cobamide as its only prosthetic
    group. The statement and its native taxon pointers are retained.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: marburg-elemental
  kind: primary_source
  reference: PMID:8477726
  locator: Print pp. 537–538 and 540–541, Cofactor content, Tables 3 and 4.
  support: supports
  snapshot_sha256: 12c8e806da9c2c953e2437e1427e917e2a2f690d2c0f72b7aa11120d0cea42b9
  summary: The Marburg preparation had spectral evidence for iron–sulfur clusters.
    Table 3 gives 54.8 nmol non-heme iron and 50.6 nmol acid-labile sulfur per mg.
    Table 4 traces cobalt to an apparent 23-kDa band.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: marburg-recalculation
  kind: primary_source
  reference: PMID:7737157
  locator: Discussion, p. 646, metal-content paragraph and its 1993 citation.
  support: supports
  snapshot_sha256: df61232246cddaa4ca6a4439fe6ee887579085bd5753e6c1e8e10ec65cc35c08
  summary: The 1995 article cites the 1993 elemental data on an assumed 160-kDa basis.
    Its independent subunit characterization did not localize an iron–sulfur cluster
    in ΔH.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: marburg-mechanism
  kind: primary_source
  reference: PMID:8001564
  locator: Introduction, p. 465, and Discussion, p. 471.
  support: supports
  snapshot_sha256: 962d62537ded2c5d4c7fb5bc595b98f7473faf310a308b9ec7602717214f50a1
  summary: The 1994 paper cites the earlier Marburg iron–sulfur estimate using an
    assumed 155-kDa mass. Its corrinoid and activity results have their own direct
    experimental basis.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fusaro-co2-exchange
  kind: primary_source
  reference: PMID:9342247
  locator: Printed pp. 919–922, Fusaro/Marburg source materials, Figures 3A–C and
    4A–B.
  support: supports
  snapshot_sha256: 459248ab6de8e15d3d225dbf1972089b0c3af6e936c3446002f5492b6fbf253d
  summary: Carbonic anhydrase accelerated initial acidification during oxidation without
    changing benzylviologen reduction. The separate radiocarbon experiment measured
    formyl-group exchange and HPLC detected free methanofuran.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: solution-mfr-carbamate
  kind: primary_source
  reference: PMID:10824097
  locator: Printed pp. 3132–3135, methods, Tables 2–3.
  support: supports
  snapshot_sha256: 90e28a30ffcf1e51e0828506994a1402762b6ef85992d9bdfc0ce3056b40512d
  summary: Authentic methanofuran showed reversible solution carbamate formation.
    The pH 7.0 kinetics in Table 2 are for furfurylamine. Table 3 compares matched
    native-methanofuran tubes with and without added protein.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: extract-carbon-endpoints
  kind: primary_source
  reference: PMID:3924891
  locator: Printed pp. 127–129, methods and Tables 1–3.
  support: supports
  snapshot_sha256: 896f0717c5227636d3f3a236e99d0c22455cb753fb9e4aba50c22a7aadbaa2cd
  summary: Strain ΔH and strain 227 extracts converted added formyl-labeled methanofuran
    to gaseous methane. Both also used methyl-H4MPT in separate endpoint assays. The
    downstream endpoint does not assign a purified Ftr or Mtr.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fusaro-bulk-elemental
  kind: primary_source
  reference: PMID:2125267
  locator: Printed pp. 368–370, Fusaro preparation, Figure 2, Table 2 and pterin quantification.
  support: supports
  snapshot_sha256: 97769a85b642801bcb64b2f8f041c6881ebb26e36c18a6367375fca512f38e37
  summary: Purified Fusaro protein contained non-heme iron, acid-labile sulfur, molybdenum
    and pterin on a specified protein mass basis. The bands and bulk totals do not
    yield iron–sulfur cluster sites or counts.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fusaro-mgd-extract
  kind: primary_source
  reference: PMID:2253782
  locator: FEBS Letters, printed pp. 49–51, Figures 2–5 and matching standards.
  support: supports
  snapshot_sha256: ec87fc6f9af34ab7d172399ac4129f37ef13b3aab857eae57d7deff9e5c189a4
  summary: Nucleotide pyrophosphatase treatment of the purified, alkylated Fusaro
    derivative gave GMP and a molybdopterin derivative. Phosphatase treatment supplied
    independent chromatographic comparisons. The studies identify the ligand moiety.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fmd-metals-cyanide
  kind: primary_source
  reference: PMID:8125106
  locator: Printed pp. 478–482, organism source, Tables 1–3, Figures 1–2 and radiolabeled
    cyanide control.
  support: supports
  snapshot_sha256: c8f4b5060b1dfb0771a6a793088e58ade56850ad779f809ff73275c73705b833
  summary: Separate Fusaro and Marburg Mo enzymes lost activity with KCN under their
    recorded conditions. Under matching Marburg conditions, changing the metal changed
    the response. Partial recovery concerned the Marburg Mo enzyme.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: state-or-assignment-observation
  kind: primary_source
  reference: hdl:2066/113827
  locator: Kengen, ch. 5, printed pp. 108–109, Figs. 6–7, cofactor extraction, product
    retention time, UV-visible spectrum and separate substrate/reductant omissions.
  summary: The MTa preparation yielded methyl-factor III with methyl-H4MPT and Ti(III)
    citrate. Those analyses identified a methylated derivative; they did not measure
    occupancy of exact cob(I)amide in intact CPLX-643.
  snapshot_sha256: 6dff64a86325bad01b4dd7d850c9c4240c2cfb2ab9d7a28725c3c73e753d934b
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Kengen’s ΔH MTa fraction contained factor III. Methyl-factor III was identified
    by HPLC and UV-visible comparison after adding methyl-H4MPT and Ti(III) citrate.
    Those experiments establish the corrinoid family and its methylation. Assignment
    of the exact Co(I) factor III state to the intact Mtr enzyme in this directed
    edge remains a prediction.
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
  - activity-fes-slot
  - complex-prosthetic-group
  - marburg-elemental
  - marburg-recalculation
  - marburg-mechanism
  - fusaro-co2-exchange
  - solution-mfr-carbamate
  - extract-carbon-endpoints
  - fusaro-bulk-elemental
  - fusaro-mgd-extract
  - fmd-metals-cyanide
  - state-or-assignment-observation
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The six deposited reactions retain their native directions and material
    coefficients. Fusaro enzyme assays, Marburg source materials and strain 227 cell
    extracts each have explicit roles. The retained Mtr activity evidence preserves
    the issuer disagreement and separate physical cofactor observations. Kengen’s
    ΔH MTa fraction contained factor III. Methyl-factor III was identified by HPLC
    and UV-visible comparison after adding methyl-H4MPT and Ti(III) citrate. Those
    experiments establish the corrinoid family and its methylation. Assignment of
    the exact Co(I) factor III state to the intact Mtr enzyme in this directed edge
    remains a prediction. Six original papers establish the preparation, assay direction,
    substrate, measured product or reporter and limits on transfer between strains.
    Fusaro Fmd directly released CO2 on oxidation. Methanofuran formed carbamate in
    solution. Strain 227 and ΔH extracts converted carrier-bound carbon to methane.
    Extracted Fusaro cofactor yielded GMP and alkylated molybdopterin. Bulk elemental
    measurements and molybdenum EPR have different resolution. Cyanide susceptibility
    depended on strain and metal. The original Marburg Mtr and ΔH factor III sources
    retain their separate evidence.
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
  - activity-fes-slot
  - complex-prosthetic-group
  - marburg-elemental
  - marburg-recalculation
  - marburg-mechanism
  - fusaro-co2-exchange
  - solution-mfr-carbamate
  - extract-carbon-endpoints
  - fusaro-bulk-elemental
  - fusaro-mgd-extract
  - fmd-metals-cyanide
  - state-or-assignment-observation
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Both predecessor findings remain open. Removing the unverified Mtr-to-FeS
    assignment corrects the graph. Fmd assays and downstream methane production do
    not resolve either the exact ΔH Mtr cofactor or the remaining Mch preparation
    and activity mapping. The relevant projected edge explicitly marks the untested
    molecular assignment as a prediction.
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
  - activity-fes-slot
  - complex-prosthetic-group
  - marburg-elemental
  - marburg-recalculation
  - marburg-mechanism
  - fusaro-co2-exchange
  - solution-mfr-carbamate
  - extract-carbon-endpoints
  - fusaro-bulk-elemental
  - fusaro-mgd-extract
  - fmd-metals-cyanide
  - state-or-assignment-observation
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
  - mechanistic_edges[id=native-ne003]
  - mechanistic_edges[id=native-ne010]
  - mechanistic_edges[id=native-ne024]
  - mechanistic_edges[id=native-ne027]
  - mechanistic_edges[id=native-ne049]
  - mechanistic_edges[id=native-ne122]
  - mechanistic_edges[id=native-ne124]
  - mechanistic_edges[id=native-ne125]
  evidence_ids:
  - native
  - deltah-coupled-product
  - deltah-atp-activation
  - deltah-mta-report
  - deltah-mt2-reading
  - donnelly-wolfe-ftr-mch
  - escalante1984-extract-method
  - leigh-wolfe1983-culture
  - activity-fes-slot
  - complex-prosthetic-group
  - marburg-elemental
  - marburg-recalculation
  - marburg-mechanism
  - fusaro-co2-exchange
  - solution-mfr-carbamate
  - extract-carbon-endpoints
  - fusaro-bulk-elemental
  - fusaro-mgd-extract
  - fmd-metals-cyanide
  - state-or-assignment-observation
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-mch-ftr-deltah-mtr
    finding_id: mch-direction
- finding_id: mtr-cofactor-strain
  issue_key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The FeS annotation is confined to the source activity and the exact ΔH cofactor
    and transport measurements remain unresolved
  description: ENZRXN-702 lists a generic iron–sulfur cluster, while CPLX-643 names
    the cobamide as its only prosthetic group. The Marburg enzyme preparation had
    a spectrum consistent with FeS and contained non-heme iron and acid-labile sulfur.
    Subunit-specific analysis in the same paper localized cobalt. The ΔH fraction
    experiments identified factor III and its methylation. These observations support
    preserving the source disagreement on the enzyme-to-activity relation. The ΔH
    iron–sulfur assignment, the state and site of the organic cofactor, copies of
    bound components, and same-preparation sodium coupling remain unresolved.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  field_paths:
  - mechanistic_edges[id=native-ne052]
  - mechanistic_edges[id=native-ne053]
  - mechanistic_edges[id=native-ne108]
  - mechanistic_edges[id=native-ne123]
  evidence_ids:
  - native
  - activity-fes-slot
  - complex-prosthetic-group
  - marburg-elemental
  - marburg-recalculation
  - marburg-mechanism
  - deltah-coupled-product
  - deltah-mta-report
  - predecessor
  normalization_reason: Assigning the activity’s disputed FeS slot directly to the
    physical species-level complex created a positive relation across discordant issuer
    records and strain preparations. The activity-specific evidence and the directly
    observed corrinoid chemistry are now represented separately.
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-mch-ftr-deltah-mtr
    finding_id: mtr-cofactor-strain
  disposition_reason: The graph representation of the FeS claim is corrected. The
    broader predecessor issue remains open because the exact ΔH physical cofactor
    state, site, stoichiometry and vectorial sodium measurement remain unresolved.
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
  description: Keep the two issuer claims on their specific source frames and preserve
    the Marburg elemental observations. Establish whether the ΔH assembly uses an
    iron–sulfur cluster using a strain-identified preparation. Resolve the exact organic
    cofactor state, subunit and copy assignments and vectorial sodium coupling with
    same-preparation evidence.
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
- The two MetaCyc 27.0 statements remain publicly traceable. Removal of the ΔH/species-level
  FeS edge is agnostic about its physical presence. Marburg component measurements
  and the separate M. mazei structural preprint do not identify a cluster in the ΔH
  preparation.
- The Fmd reaction is drawn in the biosynthetic direction. The 1997 Fusaro experiment
  measured oxidation and isotope exchange with an artificial acceptor in the oxidation
  assay. Proton-exchange NMR identified a solution carbamate. No enzyme-bound intermediate,
  physiological electron-partner sequence or native proton coefficient was measured
  in those experiments.
- Whole-extract tracer endpoints include steps downstream of methyl-CoM. The 1990
  cofactor extraction did not measure the ligand multiplicity at an intact metal site.
  The Marburg cyanide recovery experiment and W comparator retain their own strain
  and metal identities.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T184330Z-mch-ftr-deltah-mtr
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
