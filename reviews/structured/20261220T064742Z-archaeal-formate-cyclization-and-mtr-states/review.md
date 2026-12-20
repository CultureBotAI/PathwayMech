# Scientific successor review of methanogenesis from H2 and CO2

- Review: 20261220T064742Z-archaeal-formate-cyclization-and-mtr-states
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T06:47:38.145371Z
- Finished UTC: 2026-12-20T06:47:42.800012Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The six reactions connect CO₂ reduction to methyl-CoM formation. The proposed formate route accounts for the first reaction. Marburg MvhB provides a possible electron path. The chemistry of N5-formyl-H₄MPT cyclization has support from staged assays. The identity of the donated enzyme and the cofactor assignments in intact ΔH Mtr remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d43be58d4df23bb77e2734c4fa28136b65197f7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METHANOGENESIS-PWY | data/pathways/methanogenesis-from-h2-and-co2.yaml | maintained | methanogenesis from H2 and CO2 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:METHANOGENESIS-PWY | 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55) |
| git diff --check | passed | True | MetaCyc:METHANOGENESIS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The six reactions connect CO₂ reduction to methyl-CoM formation. The proposed formate route accounts for the first reaction. Marburg MvhB provides a possible electron path. The chemistry of N5-formyl-H₄MPT cyclization has support from staged assays. The identity of the donated enzyme and the cofactor assignments in intact ΔH Mtr remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

A ΔH fraction accumulated formylmethanofuran. A Marburg fraction incorporated ¹³CO₂ while concurrent product loss limited net accumulation. The MvhB model has eleven four-iron clusters and one three-iron cluster. Marburg Mch peptides, expression and hydrolysis agree. The MS product reassessment favors N5. Methyl transfer to CoM tracks with Marburg membranes. The MtrA polymer sequence matches Marburg in both structures, with coordinates for its C-terminal anchor. The 131 archived MetaCyc XML files specify release 27.0. This corrects 37 evidence locators in the pathway and four release labels in the prior review. The predecessor remains unchanged. Six chemical unifications and three protein unifications agree with the issuers. CPD-7162 matches the factor III anion by full InChI. Its neutral cross-reference differs. Neither N5-formyl target preserves all stereochemical detail. AM1 and ΔH hydrolysis consume water and release a proton. The pathway selects the reverse.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: MetaCyc:METHANOGENESIS-PWY.

Both major findings remain open. The M. barkeri product reassessment does not identify the donated cyclohydrolase. The ΔH MtrA sequence is distinct from the Marburg sequence. The M. mazei structure shows a different associated protein and cofactor state. A sodium site cannot determine the number of ions transported.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### mch-direction: Match purified Mch dehydration to the exact native activity and preparation

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mch-direction.

The 1986 donated cyclohydrolase supported dehydration. A separate, partially purified Marburg fraction converted the Fusaro transferase product. Marburg sequence and expression evidence identifies an enzyme tested for hydrolysis. The ΔH sequence is a candidate for a different historical preparation. The later M. barkeri reassessment supports the N5 product and explains the earlier N10 assignment. The 1985 figures, exact donated aliquot and reverse kinetics remain unresolved.

### mtr-cofactor-strain: The FeS annotation is confined to the source activity and the exact ΔH cofactor and transport measurements remain unresolved

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain.

The Marburg fractions support membrane-associated methyl transfer. The ΔH MtrA differs at two residues outside the resolved anchor. The native anion matches CHEBI:60494. His84 coordination was tested on reconstituted cob(II)alamin. The M. mazei MtrI complex contains a different modeled state. ENZRXN-702 lists an iron–sulfur cofactor while the complex note identifies cobamide alone. The intact ΔH assembly, cofactor occupancy, axial ligation, iron–sulfur site and ion ratio remain uncertain.

Disposition: The labeled Marburg methyl donor and product support the transfer reaction. The assignment of cofactors to particular ΔH sites, their stoichiometry and coupled ion transport still require matched measurements.

## Recommended Actions And Acceptance Checks

### resolve-mch-direction

Check the original 1985 figures against the extinction coefficient correction. Seek a sequence or explicit sample history for the donated Mch and a quantitative dehydration measurement. Distinguish it from the ΔH, MS, Marburg and AM1 hydrolysis studies and the partially purified Marburg fraction.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-mtr-cofactor-strain

Seek matched physical evidence for ΔH Mtr assembly, factor III redox and ligand states, iron–sulfur occupancy and transport per methyl transfer. Check sequence numbering against the constructs and keep MtrI-bound M. mazei distinct from the Marburg preparations.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/methanogenesis-from-h2-and-co2.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 154 top-level edges and 226 references. A ΔH fraction accumulated formylmethanofuran. A Marburg fraction incorporated ¹³CO₂ while concurrent product loss limited net accumulation. The MvhB model has eleven four-iron clusters and one three-iron cluster. Marburg Mch peptides, expression and hydrolysis agree. The MS product reassessment favors N5. Methyl transfer to CoM tracks with Marburg membranes. The MtrA polymer sequence matches Marburg in both structures, with coordinates for its C-terminal anchor. |
| predecessor | reviews/structured/20261219T073148Z-archaeal-formyl-carriers-and-methyl-transfer/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Both major findings remain open. The M. barkeri product reassessment does not identify the donated cyclohydrolase. The ΔH MtrA sequence is distinct from the Marburg sequence. The M. mazei structure shows a different associated protein and cofactor state. A sodium site cannot determine the number of ions transported. |
| projection | Final generated record page and KGX export for MetaCyc:METHANOGENESIS-PWY; .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The SSSOM export preserves the previous mappings and adds 7 ChEBI chemical and 3 UniProtKB protein mappings for this pathway. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | A ΔH fraction accumulated formylmethanofuran. A Marburg fraction incorporated ¹³CO₂ while concurrent product loss limited net accumulation. The MvhB model has eleven four-iron clusters and one three-iron cluster. Marburg Mch peptides, expression and hydrolysis agree. The MS product reassessment favors N5. Methyl transfer to CoM tracks with Marburg membranes. The MtrA polymer sequence matches Marburg in both structures, with coordinates for its C-terminal anchor. |
| carrier-sequence | MetaCyc:METHANOGENESIS-PWY; MetaCyc 27.0, About This Pathway and the six reaction-layout entries, CO2 to methyl-CoM. | supports | The six selected directions connect formylmethanofuran, formyl-H4MPT, methenyl-H4MPT, methylene-H4MPT and methyl-H4MPT. The last input is explicitly inside. The preceding product has no assigned compartment. |
| sequential-dehydration | PMID:3097011; Donnelly and Wolfe, p. 16656, Figure 5, arrows 1 and 2, with Table I and Figures 2–4. | supports | Ftr first formed 5-formyl-H4MPT. The subsequent addition of purified Mch increased absorbance at 335 nm as methenyl-H4MPT formed. The experiment does not identify an exact enzyme batch or allele. |
| hmd-reversibility | DOI:10.1016/0014-5793(90)80649-4; Marburg DSM 2133, pp. 112 and 114–115, Sections 3.3–3.6 and Figures 3–5. | supports | The purified enzyme interconverted methenyl- and methylene-H4MPT with H2 consumption or evolution. The pH response supports proton involvement. Native and denatured migration gave apparent masses of 45 and 43 kDa. The corrected iron estimate is uncertain. |
| hmd-mtd-distinction | PMID:1765081; von Bünau et al., pp. 1206–1207, Table 1, Figure 2 and comparison with reported N-terminal data. | supports | The N terminus of the H2-forming enzyme agrees with the Marburg gene product. The sequence of the F420-reducing dehydrogenase N terminus is absent from that product. |
| hmd-hydrogen | PMID:1521540; Zirngibl et al., pp. 511–517, written equation and Figures 2 and 5–7. | supports | The Marburg enzyme catalyzed both directions. The isotope experiment placed label from hydrogen in the methylene group. The paper describes a homodimer, whereas the database component slot assigns four copies. |
| hmd-component | MetaCyc:CPLX-622; MetaCyc 27.0 Protein, component HMDMAUTO-MONOMER with coefficient four. | supports | The coefficient is an issuer assertion. Neither a single denaturing band nor the Marburg comparison verifies that copy number in ΔH. |
| mer-reduction | PMID:2379499; Ma and Thauer, pp. 189–190, Figures 1 and 3B, equation 4 and donor comparison. | supports | Marburg Mer oxidized one reduced F420 per methylene-H4MPT added and formed methyl-H4MPT identified by HPLC. Alternative donors failed in the assay. The authors inferred a probable tetramer. |
| marburg-methyl-transfer | PMID:8001564; Marburg DSM 2133 material, pp. 466–468, enzyme preparations and Figure 1. | supports | The decrease in labeled methyl-H4MPT accompanied the appearance of labeled methyl-CoM. The turnover and EPR preparations differed. This experiment did not measure vectorial sodium movement. |
| am1-specificity | PMID:10215859; Pomper et al., pp. 477–478, Table 1 and Figures 2–4, product identification and salt comparison. | supports | Purified AM1 Mch yielded the N5-formyl derivative on hydrolysis. Its apparent 33 and 67 kDa masses support a homodimer. Removing NaCl left 15% of the activity. The comparison did not isolate the effect of Na+. |
| am1-ion-scope | MetaCyc:REG-11191; MetaCyc 27.0, regulator NA+, mode +, activity ENZRXN-4121 and citation PUB-10215859. | supports | The source names Na+ as the activator of AM1 hydrolysis. Assigning the salt response to sodium alone requires an inference. |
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
| formyl-pair | PMID:2261993; Pages 226–229, sections 2.1–2.4 and 3.1–3.6, Table I and Figures 1–2. | supports | Fusaro and Marburg transferases gave the N5 product. A separate Marburg fraction converted the Fusaro product to methenyl-H4MPT. The added fraction lacked detectable Ftr and was only partly purified. Fusaro extract used the N5 isomer and failed to use N10. |
| transferase-clone | PMID:2403564; Pages 472–475, sequencing and expression results and Figures 2–4. | supports | The measured N terminus agrees with the first 60 residues of the cloned ΔH transferase. Expression controls support the activity assignment. This match does not identify the donated cyclohydrolase. |
| fusaro-expression | PMID:8593103; Indexed abstract on the cloned M. barkeri gene. | supports | The recombinant enzyme was active. This study and purification from cells give different kinds of evidence for Ftr. |
| fusaro-identity | UniProtKB:P55301; Reviewed entry, genes, reference 1, family annotation, EMBL and PDB links and sequence. | supports | Mbar_A0980 maps to X91143 and the Fusaro entry. Its 297-residue sequence has Phe115. The tetramer annotation relies on a family rule. |
| fusaro-model | DOI:10.2210/pdb1m5s/pdb; 1M5S polymer, source organism, sequence differences and assembly. | supports | The four chains in the M. barkeri structure contain Asp115. The remaining positions match P55301. No bound substrate was modeled. |
| fulgidus-preparation | PMID:8481089; Indexed abstract, native protein purification and comparisons. | supports | The paper describes an active Archaeoglobus formyltransferase and a separate F420-dependent dehydrogenase. The abstract leaves the two transferase candidates unresolved. |
| fulgidus-clone | PMID:12192072; PMC2373594, paragraphs 10–12, 32–33 and 35–37, Table 1. | supports | The authors selected AF2207 for expression and measured N5 product formation. The preparation used for the solution oligomer comparison came from M. barkeri. The general methods and the plotted assay give different pH values. |
| transferase-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC2373594/; Original figure archive with sources.json, Figures 2A–C, 3, 4 and 5A–C. | supports | The M. barkeri series retains a large tetramer fraction over the tested phosphate range. The structures compare different proteins. The A. fulgidus structure cannot establish a solution count for both candidate enzymes. |
| tested-ftr | UniProtKB:O28076; Reviewed AF_2207 entry, function, BioCyc link, sequence and historical conflicts. | supports | The AF_RS11105 protein links to 1M5H. Its functional annotation uses the reverse direction. Earlier N-terminal conflicts differ from the three discrepancies with the structural model. |
| tested-ftr-model | DOI:10.2210/pdb1m5h/pdb; 1M5H assembly generators, polymers and sequence differences. | supports | The two deposited tetramers have Asp115, Gln129 and Ala239 in place of Phe, Glu and Glu in O28076. An active recombinant preparation and this structural sequence are separate observations. |
| alternative-ftr | UniProtKB:O28206; Reviewed AF_2073 entry, name, family, gene and BioCyc links. | supports | The product of AF_RS10430 is transferase-like. The entry assigns family membership without specifying catalytic activity. AF2207 measurements do not establish AF2073 turnover. |
| alternative-link | MetaCyc:ENZRXN26TB-75; MetaCyc 22.5 enzyme and reaction fields. | supports | The frame links AF_RS10430-MONOMER to formyl transfer without a direction or evidence tag. The graph now identifies this relationship as a prediction. |
| deltah-hydrolysis | PMID:3782039; Pages 1372–1376, Table 1, Figures 1–5 and effector comparisons. | supports | ΔH hydrolysis, dimeric size and separation from Ftr were measured. The effect of magnesium depended on the substrate. The 10-formyl assay used a partially purified fraction. Free amethopterin left 74% of control activity. |
| hydrolysis-frame | MetaCyc:ENZRXN-662; MetaCyc 22.5 enzyme, physiological direction and reaction. | supports | The ΔH assignment consumes the methenyl derivative. The pathway layout selects dehydration. The AM1 and ΔH input and output edges describe hydrolysis only. |
| fulgidus-hydrolysis | PMID:8481088; Indexed abstract on cyclohydrolase purification and salt effects. | supports | The authors purified the A. fulgidus enzyme. The thermal stability comparison cannot establish sodium-specific activation of the bacterial AM1 enzyme. |
| mch-reference | UniProtKB:O28344; AF_1935 entry, BioCyc links, function, subunit and sequence. | supports | The reference sequence agrees with 4GVQ. The homodimer assignment differs from the trimeric structural models. |
| mch-comparison | PMID:23013430; Indexed abstract, active-site variants and structures. | supports | The N5 formyl complex used E186Q. Activities of variants support a role of Glu186 and Arg183, without specifying the full proton transfer sequence. |
| mch-carrier | DOI:10.2210/pdb4gvq/pdb; 4GVQ trimer and N4M 401 in A and B. | supports | The reference sequence occurs with unformylated ligand. In each ligand only 23 heavy atoms have unit occupancy. |
| mch-unbound | DOI:10.2210/pdb4gvr/pdb; 4GVR polymers, assembly and modeled species. | supports | The comparison without pterin contains E186Q in all three chains. |
| mch-substrate | DOI:10.2210/pdb4gvs/pdb; 4GVS sequence difference and F4M 401 in chain B, bonds, coordinates and occupancy. | supports | The formyl oxygen lies near Ala95 and Arg183. Thirty ligand atoms have zero occupancy. This E186Q complex does not measure the wild-type dehydration rate. |
| mer-deltah-products | PMID:2298726; Pages 1852–1857, Figures 1–4, Tables I–II and miniprint methods. | supports | The ΔH yields of methyl-H4MPT tracked oxidation of one equivalent of F420H2. The extract assay starting at methenyl included a second F420 reaction. The purified enzyme gave about 35 kDa in both mass measurements. |
| mer-deltah-identity | UniProtKB:O27784; MTH_1752, sequence, function, conflict and BioCyc links. | supports | The ΔH accession links the monomer and purification paper. The position 313 conflict concerns a different historic sequence comparison. |
| mer-marburg-identity | UniProtKB:Q50744; MTBMA_c03270, sequence, X86477, conflict and subunit note. | supports | The Marburg accession cites the original probable tetramer determination. The chain differs from O27784 at positions 191, 196, 197, 213 and 247. |
| mer-translation | NCBIProtein:CAA60203.1; ENA X86477.1, source strain, reference 1, CDS 103..1068 and translation. | supports | The strain is Marburg despite the historical species pointer. All 321 residues match Q50744. The comparison does not explain the different apparent masses. |
| mer-frame-count | MetaCyc:CPLX-641; MetaCyc 22.5 species, component, coefficient and comment. | supports | The four copies refer to the species-level complex. The comment cites Marburg work. ENZRXN-701 cites the ΔH gene study. Treating the count as a prediction preserves that distinction. |
| mtr-recovery | PMID:7813469; Pages 801–807, assay methods, Tables 1–2 and Figures 4–5. | supports | Marburg enzyme depleted both inputs and yielded methyl-CoM and H4MPT in different amounts. Reverse methyl-H4MPT formation was small. Sodium stimulated the free methylcobalamin to CoM reaction. No transport ratio was measured. |
| mtr-separation | PMID:10338124; Pages 165–167, Figure 1 and Table 1 including footnote. | supports | The preparation containing all eight subunit types retained overall transfer. Separated MtrH and the A–G fraction retained complementary partial reactions with exogenous cobalamins. Neither alone showed the overall activity. |
| mtr-edman | PMID:7737157; Pages 641–642, Figure 2 and N-terminal data, and page 646, Table 1 and Discussion. | supports | Three small bands correspond to F, B and G. Historical B and G lengths differ from deposited sequences. The sequence comparison does not localize an iron–sulfur cluster. |
| mtr-sodium | PMID:8001564; Pages 469–470, Figures 4–5 and Tables 1–2. | supports | The 23 kDa component retained label. Extraction identified methyl-factor III. Sodium increased overall Marburg transfer four- to fivefold. Potassium did not substitute. The control still contained sodium. |
| mtr-transport | PMID:8774736; Page 862, left column, Figure 3A–B results and temperature comparison. | supports | The authors report 1.70 ± 0.25 sodium ions per CoM methylated at 21 °C and 0.7–0.8 per methyl-H4MPT at 37 °C for M. mazei proteoliposomes. They consider leakage or less effective coupling. |
| mtra-isotope | PMID:8898900; Pages 149–153, template, reconstitution, Figures 2–5 and correction in the Discussion. | supports | The soluble truncation used cobalamin. Isotope-sensitive EPR supported an axial histidine with Co(II) and revised the earlier base assignment. The authors lacked a functional assay for the construct. |
| mtra-reconstitution | PMID:9461302; Pages 784–786, Table 1, Figure 3 and Discussion. | supports | The three His84 substitutions prevented reconstitution. A construct retaining His84 as its only histidine retained the isotope response. This evidence concerns Co(II). |
| mtra-histidine | PMID:9801157; Pages 401–402, sections 2–3, Edman check and Figure 2. | supports | The verified His35 substitution retained histidine-sensitive splitting. The study supports His84 in truncated reconstituted MtrA1. |
| mtra-homologue | PMID:27324530; Pages 3, 5 and 7, Figure 2 and Cobalamin incorporation. | supports | The cytoplasmic Methanothermus protein binds a substitute corrinoid with His84. A neighboring molecule supplies an artificial contact. This is a distinct preparation. |
| mtr-reconstruction | PMID:38530900; Pages 2–9, Table 1, Figures 1–6 and Methods. | supports | The Marburg reconstructions resolve a threefold membrane core without MtrH or the mobile corrinoid domain. Text and Figure 4B disagree on the position of a CoM contact. The proposed movements use models. |
| mtr-supplement | DOI:10.1073/pnas.2315568121; Supporting Figures S1–S4, S8, S11 and S13–S15 for the same PNAS article. | supports | The peptide table concerns M. wolfeii. The Marburg absorbance does not specify an exact cobalt state. The second ion density could be water. MtrH abundance relative to the core remains open. |
| mtr-unliganded-core | DOI:10.2210/pdb8q3v/pdb; 8Q3V polymer entities 1–7, assembly, residue ranges and sodium positions in author chain E. | supports | Three copies of the A–G core are present. MtrA contributes residues 178–238. The short B, F and G N-terminal comparisons agree with the earlier band assignments. The two modeled ions are distinct from an observed coupling ratio. |
| mtr-bound-core | DOI:10.2210/pdb8q54/pdb; 8Q54 assembly and atom coordinates for CoM 303, MtrE residues 113 and 131, author chains E, e and U. | supports | Across both alternate positions in all three copies, the closest sulfonate oxygen to Arg113 nitrogen distance ranges from 2.37 to 3.30 Å. Gln131 nitrogens lie over 19 Å away. The deposited model supports the article text over the diagram. |
| mtra-issuer | MetaCyc:MTRAMAUTO-MONOMER; MetaCyc 22.5 comment and cofactor pointer. | supports | The monomer note names a C-terminal membrane anchor and the reduced corrinoid CPD-7162. The binding component and redox assignment require different evidence. |
| fixation-direction | MetaCyc:METHANOGENESIS-PWY; /ptools-xml/Pathway[@frameid='METHANOGENESIS-PWY']/*[30][self::reaction-layout] | supports | Root reaction-layout for FORMYLMETHANOFURAN-DEHYDROGENASE-RXN selects R2L; full material terms are taken from its own Reaction original. |
| fmd-dye | PMID:7813470; Pages 812–813, Materials, purification and activity assay, Results and Table 1. / Page 813, HPLC quantification, and p. 814, Figure 1, inset and Results. / Pages 814–816, Results on reversibility, Table 2, Figure 2B and Discussion. | supports | The authors identify Marburg DSM 2133 and the molybdenum isoenzyme. The preparation oxidized reduced tetramethylviologen with CO2 and methanofuran. Omission of either substrate abolished dye oxidation. The reverse reaction reduced the dye with formylmethanofuran. After the methanofuran-dependent reduction of CO2, HPLC separated about 60 µM formylmethanofuran. Reduced tetramethylviologen fell from about 180 to 65 µM. These measurements support two dye equivalents oxidized per product. They do not count ferredoxin molecules. With formylmethanofuran, oxidized tetramethylviologen became partly reduced. Adding methanofuran shifted the dye back toward oxidation. The rate comparison used comparable concentrations, not limiting rates, and the physiological donor remained unknown. |
| fmd-titanium | PMID:8147868; Indexed abstract, cytosolic fraction, omissions and electron donor. | supports | A Marburg preparation enriched 30-fold formed formylmethanofuran from methanofuran and CO2 using titanium(III) citrate. The authors report dependence on all three components and copurification with a hydrogenase. This comparison used a chemical reductant. |
| fmd-energetics | PMID:12492476; Indexed abstract, cellular concentration ratios and estimated free-energy changes. | supports | The authors estimated positive free-energy changes of 10–35 kJ/mol for formylmethanofuran synthesis in M. thermautotrophicus. Their estimate of two to four inward sodium ions follows from comparison with the motive force. It is neither a transport measurement nor the sodium coefficient of Mtr. |
| mvhb-turnover | PMID:38468562; Pages 2452 and 2454–2456, H2-dependent ¹³CO2 reduction, Figure 7A–D and Conclusion. / Page 2452, assay background, pp. 2454–2455, Figure 7A–B and accompanying Results. | supports | The 1 MDa fraction incorporated carbon from ¹³CO2 into formylmethanofuran under H2 with the CoM–CoB heterodisulfide and no external free ferredoxin. Incorporation was faster than in the 0.5 MDa fraction. The authors proposed an internal relay through MvhB. The methanofuran stock already contained about 10% formylmethanofuran. The total formylated pool fell without heterodisulfide and changed little with it. In the complete assay the isotopologue distribution shifted markedly by 120 seconds. This detects turnover despite concurrent loss. |
| mvhb-fractions | PMID:38468562; Pages 2452–2454, Figures 3–5, Table 1, and p. 2456, Materials. | supports | Mass spectrometry detected MvhB in the 1, 0.5 and 0.2 MDa fractions. The 1 MDa fraction contained HdrA and both FmdB and FwdB. The earlier text describes twelve [4Fe-4S] clusters in MvhB. The abundance measurements do not resolve site composition or the active isoenzyme. |
| hdr-partner | PMID:21262829; PMC3041090, Results, opening assay paragraph, Energetic Coupling and Figure 2A–B. Organism in Materials and Methods. / PMC3041090, Results, Stoichiometry of Coupling and Figure 3A–B. | supports | Marburg MvhADG/HdrABC coupled H2 oxidation and heterodisulfide reduction to reduction of a two-cluster Clostridium pasteurianum ferredoxin. The coupled comparison approached complete reduction versus 55% in the separate hydrogenase control. The readout was ferredoxin absorbance. The authors estimated one two-electron assay ferredoxin reduced per heterodisulfide supplied. The limitations of thiol quantification left the exact ratio uncertain. Fmd was outside that coupling assay. |
| hdr-mvhb | PMID:21262829; PMC3041090, Results, Purification of the MvhADG/HdrABC Complex, final paragraph. | supports | The authors identified the six subunits by mass spectrometry and detected MvhB in some preparations. The text describes twelve four-iron clusters. The identification did not determine the composition of individual sites. |
| fmd-composite | PMID:42748252; PMC13580544, Results, first paragraph and Figure 1A–C. Materials and Methods, organism and model building. Data availability, 9SW6. / PMC13580544, Figures 1C, 2B–C and 3 and Results on the tetrameric Fmd subcomplex. | supports | The DSM 2133 preparation contained both Fmd isoenzymes. The authors combined focused maps in a twofold symmetric model with two Mvh–Hdr modules and four Fmd units. Two of the four FmdF chains connect to HdrA through MvhB. The reconstruction shows the Fmd tetramer with a network of iron–sulfur clusters, guanylyl pterin cofactors and dinuclear zinc sites. The paper uses Fmd collectively for the molybdenum and tungsten forms. Its comparison with M. wolfeii concerns another organism. |
| mvhb-path | PMID:42748252; PMC13580544, Figures 7C–G and 8A, with the discussion of possible electron paths. / PMC13580544, Polyferredoxin MvhB and proposed electron pathways, Figure 7A–B. | supports | The authors place MB1 next to HdrA and MB6 next to FmdF and report 9.8 Å for both contacts. They propose a direct path involving four MvhB sites. They leave possible partners for the other branches open. The authors assign eleven [4Fe-4S] sites and one [3Fe-4S] site per MvhB. The three-iron site is MB12 in domain Fd5. The site contains Ile288 in place of a cysteine in the usual binding motif. |
| mvhb-model | DOI:10.2210/pdb9sw6/pdb; PDBx/mmCIF, entity_poly, entity_src_nat, struct_ref_seq row 16, atom_site and assembly 1. Author chain G is label asym P. / atom_site, Fe pairs for SF4 in G versus A and H, using pdbx_struct_oper_list 1 and 2. Distances from Cartesian coordinates in the composite model. / atom_site, G, SF4 503, 501, 508 and 507. Closest pair of cluster atoms at each successive interface. | supports | The sequence of G matches all 412 positions of P60232. Only 393 positions have modeled Cα atoms. Assembly operations 1 and 2 generate two copies. The organism field specifies species 145263. The accompanying paper identifies DSM 2133. The closest Fe pairs are G503 FE1 to A707 FE4 at 9.74 Å and G507 FE1 to H402 FE3 at 9.78 Å. For the latter clusters the shortest distance including sulfide is 9.45 Å. The ligand numbers are distinct from the cluster labels in Figure 7. For the four MvhB sites in order from the HdrA side to the FmdF side, the shortest intervening distances are 9.30, 9.65 and 9.24 Å. These distances describe possible connectivity. The model does not measure the electron-transfer rates. |
| mvhb-site-composition | DOI:10.2210/pdb9sw6/pdb; atom_site, auth_asym_id G, SF4 501–511. Count distinct auth_seq_id and atom names. Check Fe to Cys SG distances within 3 Å. / atom_site, auth_asym_id G, F3S 512, iron and sulfide atom rows and Cys SG neighbors. | supports | Each of the eleven SF4 groups contains four iron and four sulfide atoms at unit modeled occupancy. Four cysteine sulfur atoms lie within 3 Å of iron in each cluster. The count is per MvhB chain. Occupancies in the model do not measure the solution population. F3S 512 has three iron and four sulfide atoms with occupancy 1.00. The nearest cysteine sulfur atoms to the three irons are from residues 285, 291 and 404, each 2.32 Å away. The number 512 identifies a modeled ligand. |
| mvhb-entry | UniProtKB:P60232; UniProtKB 2026_04, entry 98. Organism, genes, sequence and PDB reference 9SW6. / Entry 98, COFACTOR, note and evidence code. | supports | Marburg locus MTBMA_c15160 encodes MvhB. P60232 links chain G in 9SW6 to positions 1–412. Ile288 lies in the region of the three-iron site in the model. The entry assigns 12 [4Fe-4S] clusters with ECO:0000305. This inference conflicts with the composition of site 512 in the linked model. |
| cubane-class | MetaCyc:CPD-7; /ptools-xml/Compound[@frameid="CPD-7"], class, parent, subclass and CML atom array. | supports | CPD-7 is the four-iron, four-sulfur cluster class under FeS-Centers. The source lists different oxidation levels as subclasses. The class does not choose between them. |
| triiron-formula | CHEBI:21137; ChEBI 255, entries.CHEBI:21137, rdfs:label, formula, hasRelatedSynonym and hasDbXref. | supports | The Fe3S4 entry lists [3Fe-4S] cluster as a synonym and cross-references the PDB chemical component F3S. The selected entry specifies no net charge. |
| mgd-contact | DOI:10.2210/pdb9sw6/pdb; atom_site, author chains J and j, MO 504 and MGD 502 and 503. Author chains I and i, ZN 601 and 602. | supports | On each of J and j the model places four sulfurs from two guanylyl pterin ligands 2.69–2.72 Å from molybdenum. Each of I and i has two zinc atoms. These are assignments in a Marburg composite model. The model does not identify the metal in every assayed molecule. |
| formate-proposal | PMID:27846502; Indexed abstract, M. wolfeii Fwd structures, catalytic sites and proposed transfer. | supports | The authors assign CO2 reduction to formate to the FwdB and FwdD site. They propose transfer through a 43 Å tunnel to FwdA, where formate combines with methanofuran. This is a structural interpretation of a tungsten complex from M. wolfeii. |
| electrode-product | PMID:37712590; Pages 2–4, source and metal analysis, Figure 2 and Table 2 with product assay. / Page 2, Figure 1A and discussion of the two sites. Page 3, discussion of substrate retention. | supports | Molybdenum Fmd from Methermicoccus shengliensis produced measurable formate on an electrode in the absence of the formyl carrier. The reported efficiency exceeded 100% and the authors discuss uncertainty in the secondary assay. This result does not track formate in the intact two-step reaction. The 5T5M diagram depicts the tungsten enzyme of M. wolfeii with an internal formate route to the dinuclear site. The electrochemical measurements use a separate molybdenum enzyme from Methermicoccus shengliensis. The authors describe sequestration of formate as a proposal. |
| carbamate-proposal | MetaCyc:Methanofurans; /ptools-xml/Compound[@frameid="Methanofurans"]/comment, first paragraph and list of derivatives. | supports | The class includes different methanofurans. Its comment proposes formation of N-carboxymethanofuran before reduction. This ordering differs from the two-site interpretation of the M. wolfeii structure. Neither intermediate appears in the net equation. |
| formate-identity | CHEBI:15740; ChEBI 255, entries.CHEBI:15740, rdfs:label, chemrof:generalized_empirical_formula, charge and inchi_key_string. | supports | Formate has formula CHO2, net charge −1 and key BDAGIHXWWSANSR-UHFFFAOYSA-M. The anion defines the intermediate in the formal decomposition. Its assignment does not determine protonation within an enzyme channel. |
| fmd-equation | MetaCyc:FORMYLMETHANOFURAN-DEHYDROGENASE-RXN; /ptools-xml/Reaction[@frameid="FORMYLMETHANOFURAN-DEHYDROGENASE-RXN"], left, right and reaction-direction. | supports | The reversible reaction has two oxidized ferredoxin terms, formylmethanofuran and water on the left. The right side has two reduced ferredoxin terms, methanofuran, CO2 and a proton. Only the ferredoxin terms carry coefficients of two. |
| ferredoxin-unit | MetaCyc:Reduced-ferredoxins; /ptools-xml/Protein[@frameid="Reduced-ferredoxins"]/comment, last two paragraphs. | supports | The class note discusses proteins with one or more clusters. It treats one cluster as carrying one extra electron. It identifies the depicted [2Fe-2S] protein as an illustration. The coefficient in the reaction cannot specify a unique ferredoxin sequence. |
| deltah-carbon-assay | PMID:3124103; Page 61, Growth of Cells and Preparation of Cell Extracts, Methane Assay and Formylmethanofuran Assay. Page 62, Figure 2 and Results. / Pages 61–63, Figures 1, 2 and 4, with the opening Results and Discussion. | supports | The authors identify strain ΔH. HPLC detected up to 18 nmol formylmethanofuran from 20 nmol methanofuran in a gel-filtered fraction with H2, CO2 and heterodisulfide. After about five minutes loss exceeded synthesis. The methane assay used a different preparation. The heterodisulfide stimulated CO2 reduction in extracts. The authors distinguished thiol production from continued stimulation. The effect in the gel-filtered fraction required methanofuran and CO2. The measurements do not assign a direct regulatory binding site or identify a particular ferredoxin. |
| n5-reassessment | PMID:1605834; Indexed abstract, purified M. barkeri enzymes and comparison by UV spectroscopy and HPLC. / Indexed abstract, last two sentences on alkaline hydrolysis and subsequent conversion. | supports | The reassessment identifies N5-formyl-H4MPT as the product of both formyl transfer and methenyl hydrolysis. It explicitly disagrees with the N10 assignment. The abstract identifies the species without a strain designation. The authors report rapid conversion of the spontaneously formed N10 isomer to N5. They invoke this conversion to explain the earlier misassignment. The abstract gives no conversion rate for the separate ΔH inhibition mixture. |
| ms-hydrolysis | PMID:2298699; Pages 564–565, organism, substrate source, Figure 1 and enzyme assays. Pages 567–569, Table 1 and Figures 2–3. | supports | The M. barkeri enzyme came from MS DSM 800. The comparison extract and pterin source were M. thermoautotrophicum ΔH. The authors measured disappearance of methenyl-H4MPT at 335 nm. The final MS fraction gave 470 U/mg. The assay carrier differs from the glutamate-bearing derivative in M. barkeri. |
| ms-product-comparison | PMID:2298699; Pages 567–568, product identification, and p. 569, Figures 4A–D and 5A–D. / Page 567, spectral changes, and p. 570, Discussion, final paragraph and comparison with Figure 4C. | supports | Figures 5B and 5D show a 12.02-minute peak after enzymatic hydrolysis by the MS enzyme and in the alkaline comparison. Figure 5C shows an additional 14.94-minute peak in the ΔH extract. The authors inferred an N10 product for MS by comparison with spontaneous hydrolysis. The authors note spectral differences near 282 nm between the enzymatic and spontaneous reactions. The enzymatic spectrum increased there while the spontaneous control at pH 7.8 did not. Similar retention time alone could not settle the original product identity. |
| pterin-difference | PMID:6698019; Pages 359–361 and 364, pterin sources, chromatography, glutamate measurement and structural interpretation. Figures 1–2 and Table 2. | supports | Sarcinapterin from M. barkeri MS yielded one glutamate per molecule. Methanopterin from ΔH lacked that substituent. The parent pterins had identical UV–visible spectra but different retention times, 11.5 and 12.2 min. This comparison is independent of the methyltransferase assays. |
| h4mpt-check | MetaCyc:THMPT; /ptools-xml/Compound[@frameid="THMPT"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="THMPT"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The unification link at child 19 on THMPT names CHEBI:58103. THMPT has formula C30H42N6O16P, charge -3 and InChIKey SCBIBGUJSMHIAI-LHIIQLEZSA-K. The pterin lacks the carbon substituent or bridge on the methylated or cyclized derivatives. |
| h4mpt-anion | CHEBI:58103; ChEBI release 255 selection, entries.CHEBI:58103, rdfs:label and chemrof generalized_empirical_formula, charge, inchi_string and inchi_key_string. | supports | The entry for 5,6,7,8-tetrahydromethanopterin(3-) gives formula C30H42N6O16P, charge -3 and key SCBIBGUJSMHIAI-LHIIQLEZSA-K. The full standard InChI matches THMPT. |
| formyl-stereo | MetaCyc:FORMYL-THMPT; /ptools-xml/Compound[@frameid="FORMYL-THMPT"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="FORMYL-THMPT"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The unification link at child 16 on FORMYL-THMPT names CHEBI:17114. The linked structure differs from the native compound. FORMYL-THMPT has formula C31H42N6O17P, charge -3 and InChIKey RMPHWTMYCVTPKB-ZQPYBXQSSA-K. Carbon 12 is doubly bonded to oxygen 38 and singly bonded to nitrogen 37. That nitrogen has carbon neighbors 22 and 23 in the pterin ring. The full InChI specifies the configuration at position 22 in its stereo layer. |
| formyl-neutral | CHEBI:17114; ChEBI release 255 selection, entries.CHEBI:17114, rdfs:label and chemrof generalized_empirical_formula, charge, inchi_string and inchi_key_string. | supports | The linked N5-formyl entry has formula C31H45N6O17P and charge 0. Its standard InChI leaves position 22 unspecified. Both the protonation and the stereochemical detail differ from FORMYL-THMPT. |
| formyl-anion | CHEBI:58018; ChEBI release 255 selection, entries.CHEBI:58018, rdfs:label and chemrof generalized_empirical_formula, charge, inchi_string and inchi_key_string. | supports | The trianion has formula C31H42N6O17P and charge −3. Its standard InChI still contains 22? in the stereo layer. Its key RMPHWTMYCVTPKB-QZQIFXBMSA-K differs from that of the fully specified native form. |
| formyl-isomer | MetaCyc:CPD-19570; /ptools-xml/Compound[@frameid="CPD-19570"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | CPD-19570 has formula C31H42N6O17P, charge -3 and InChIKey RMLJOXFKWZWZHU-CAFBYHECSA-K. The formyl carbon 12 is attached to nitrogen 37 with carbon neighbors 14 and 16. Its attachment differs from the ring site in FORMYL-THMPT despite identical formula and charge. |
| methenyl-check | MetaCyc:METHENYLTETRAHYDROMETHANOPTERIN; /ptools-xml/Compound[@frameid="METHENYLTETRAHYDROMETHANOPTERIN"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="METHENYLTETRAHYDROMETHANOPTERIN"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The unification link at child 18 on METHENYLTETRAHYDROMETHANOPTERIN names CHEBI:58337. METHENYLTETRAHYDROMETHANOPTERIN has formula C31H41N6O16P, charge -2 and InChIKey RANKJVUGLXUXOL-CAFBYHECSA-L. The carbon bridge at atom 12 has a double bond to positively charged nitrogen 36 and a single bond to nitrogen 37. The net charge differs by one from the methylene form. |
| methenyl-anion | CHEBI:58337; ChEBI release 255 selection, entries.CHEBI:58337, rdfs:label and chemrof generalized_empirical_formula, charge, inchi_string and inchi_key_string. | supports | The entry for 5,10-(methanylylidene)tetrahydromethanopterin(2-) gives formula C31H41N6O16P, charge -2 and key RANKJVUGLXUXOL-CAFBYHECSA-L. The full standard InChI matches METHENYLTETRAHYDROMETHANOPTERIN. |
| methylene-check | MetaCyc:METHYLENETETRAHYDROMETHANOPTERIN; /ptools-xml/Compound[@frameid="METHYLENETETRAHYDROMETHANOPTERIN"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="METHYLENETETRAHYDROMETHANOPTERIN"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The unification link at child 17 on METHYLENETETRAHYDROMETHANOPTERIN names CHEBI:57818. METHYLENETETRAHYDROMETHANOPTERIN has formula C31H42N6O16P, charge -3 and InChIKey GBMIGEWJAPFSQI-CAFBYHECSA-K. Both bonds between carbon 12 and nitrogens 36 and 37 are single. The methenyl form has a double bond to nitrogen 36. |
| methylene-anion | CHEBI:57818; ChEBI release 255 selection, entries.CHEBI:57818, rdfs:label and chemrof generalized_empirical_formula, charge, inchi_string and inchi_key_string. | supports | The entry for 5,10-methylenetetrahydromethanopterin(3-) gives formula C31H42N6O16P, charge -3 and key GBMIGEWJAPFSQI-CAFBYHECSA-K. The full standard InChI matches METHYLENETETRAHYDROMETHANOPTERIN. |
| methyl-check | MetaCyc:METHYL-THMPT; /ptools-xml/Compound[@frameid="METHYL-THMPT"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="METHYL-THMPT"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The unification link at child 18 on METHYL-THMPT names CHEBI:58116. METHYL-THMPT has formula C31H44N6O16P, charge -3 and InChIKey SWBKYDXMQNCIAW-ZQPYBXQSSA-K. Atom 3 is a terminal methyl carbon on nitrogen 37. This nitrogen also bonds to carbons 22 and 23. The short SMILES omits the pterin structure. |
| methyl-anion | CHEBI:58116; ChEBI release 255 selection, entries.CHEBI:58116, rdfs:label and chemrof generalized_empirical_formula, charge, inchi_string and inchi_key_string. | supports | The entry for 5-methyl-5,6,7,8-tetrahydromethanopterin(3-) gives formula C31H44N6O16P, charge -3 and key SWBKYDXMQNCIAW-ZQPYBXQSSA-K. The full standard InChI matches METHYL-THMPT. |
| methyl-com-check | MetaCyc:Me-CoM; /ptools-xml/Compound[@frameid="Me-CoM"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="Me-CoM"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The unification link at child 20 on Me-CoM names CHEBI:58286. Me-CoM has formula C3H7O3S2, charge -1 and InChIKey FGMRHOCVEPGURB-UHFFFAOYSA-M. The terminal methyl carbon 1 bonds to sulfur 7. The short SMILES alone does not identify the methyl acceptor. |
| methyl-com-anion | CHEBI:58286; ChEBI release 255 selection, entries.CHEBI:58286, rdfs:label and chemrof generalized_empirical_formula, charge, inchi_string and inchi_key_string. | supports | The entry for methyl-CoM(1-) gives formula C3H7O3S2, charge -1 and key FGMRHOCVEPGURB-UHFFFAOYSA-M. The full standard InChI matches Me-CoM. |
| com-check | MetaCyc:CoM; /ptools-xml/Compound[@frameid="CoM"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="CoM"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The unification link at child 25 on CoM names CHEBI:58319. CoM has formula C2H5O3S2, charge -1 and InChIKey ZNEWHQLOPFWXOF-UHFFFAOYSA-M. The full structure contains an unmethylated thiol. The placeholder SMILES does not identify this group. |
| com-anion | CHEBI:58319; ChEBI release 255 selection, entries.CHEBI:58319, rdfs:label and chemrof generalized_empirical_formula, charge, inchi_string and inchi_key_string. | supports | The entry for coenzyme M(1-) gives formula C2H5O3S2, charge -1 and key ZNEWHQLOPFWXOF-UHFFFAOYSA-M. The full standard InChI matches CoM. |
| am1-frame-version | MetaCyc:ENZRXN-4121; MetaCyc 27.0, ENZRXN-4121, enzyme, reaction, reaction-direction and evidence | supports | CPLX-3321 is linked to 3.5.4.27-RXN with direction PHYSIOL-LEFT-TO-RIGHT. The entry cites PUB-10215859 with EV-EXP-IDA-PURIFIED-PROTEIN-NH. The selected pathway runs this reaction in the other direction. |
| hydrolysis-frame-version | MetaCyc:ENZRXN-662; MetaCyc 27.0 according to /ptools-xml/metadata/PGDB/@version. MetaCyc 27.0, ENZRXN-662, enzyme, reaction, reaction-direction and evidence | supports | CPLX-601 is linked to 3.5.4.27-RXN with direction PHYSIOL-LEFT-TO-RIGHT. The evidence code is EV-EXP. The physical assignment and activity measurements come from a separate inspection of the ΔH study. The predecessor locator for hydrolysis-frame misidentified this same snapshot as 22.5. |
| cyclization-stages | PMID:3097011; Donnelly and Wolfe, p. 16656, Figure 5, arrows 1 and 2 and accompanying Results. Product assignment in Table I and Figures 2–4. | supports | Formyltransferase first produced 5-formyl-H4MPT from formylmethanofuran and H4MPT. After that reaction finished, addition of purified cyclohydrolase increased absorbance at 335 nm as methenyl-H4MPT formed. |
| cyclization-chemistry | MetaCyc:3.5.4.27-RXN; /ptools-xml/Reaction[@frameid="3.5.4.27-RXN"], dblink for P51616 and O26867, left, right and reaction-direction. / /ptools-xml/Reaction[@frameid="3.5.4.27-RXN"], both left and both right occurrences. | supports | The reversible reaction links P51616 and O26867 as RELATED-TO. These reaction links do not identify the subunits of a specific preparation. Water lies on the methenyl side and the proton on the formyl side. Hydrolysis consumes one methenyl species and water. It releases one formyl species and a proton. Using the native structures, both sides give C31H43N6O17P with charge −2. The pathway uses the reverse of this equation. |
| marburg-peptide-assay | PMID:8617278; Pages 294–295, organism, purification and Table 1. Pages 296–297, identification of mch, Figure 2 and EMBL accession. / Pages 294–295, carrier source, purification and determination of specific activity. | supports | The paper identifies Marburg DSM 2133. It compares six internal peptides from the purified protein and an earlier N terminus with the coding sequence, deposited as X92082. Table 1 flags uncertain and unassigned residues. The authors infer removal of the initial methionine. The 900-fold enriched fraction gave 2900 U/mg and one apparent 37 kDa band. The assay followed the decrease at 340 nm with methenyl-H4MPT. It measured hydrolysis. The experiment did not supply a rate for dehydration of the N5-formyl compound. |
| marburg-expression | PMID:8617278; Page 296, cloned gene comparison, p. 298, Table 2 and p. 299, Figure 5. | supports | The expressed Marburg gene gave 30 U/mg in induced bacterial extract compared with less than 0.001 U/mg in host or vector controls and 2.9 U/mg in Marburg extract. Figure 5 shows a 37 kDa band. The heterologous readout is distinct from the purified native assay. |
| marburg-mch-entry | UniProtKB:P51616; Entry 121, organism, genes, reference 1, EMBL, sequence and FUNCTION. / Entry 121, sequence positions 1–320, compared without gaps with O26867 entry 135. | supports | P51616 is the 320-residue Marburg mch product at MTBMA_c11690. The entry links X92082 to CAA63064.1 and assigns native sequence evidence to PMID 8617278. Its reversible annotation covers both directions. Table 1 peptide 1 matches residues 85–96 and peptide 6 matches 275–282. Marburg Mch differs from the ΔH sequence at positions 6, 18, 25, 54, 118, 136, 138, 154, 162, 163, 274 and 302. The first and sixth internal peptides in Table 1 of PMID 8617278 match both entries. |
| deltah-mch-entry | UniProtKB:O26867; Entry 135, organism, genes, EMBL, reference 1, FUNCTION and evidence code. / Entry 135, sequence positions 1–320, compared without gaps with P51616 entry 121. | supports | The ΔH mch sequence at MTH_773 links AE000666 to AAB85276.1. Its single cited paper reports genome sequencing. UniProtKB assigns reversible activity by similarity with ECO:0000250. No sequence measurement of the 1986 enzyme preparation is identified here. The two proteins match at 308 of 320 positions. ΔH has Leu6, Lys18, Lys25 and Arg274 where the Marburg entry has Ile, Gly, Ser and Lys. Similarity does not assign a historical sample to a strain. |
| mch-subunit-link | MetaCyc:MCHMAUTO-MONOMER; /ptools-xml/Protein[@frameid="MCHMAUTO-MONOMER"], gene, species and dblink. | supports | The protein points to G-353 and species TAX-145262. Its record provides no UniProtKB unification link to either of the two strain sequences. |
| am1-protein-source | MetaCyc:MONOMER-4021; /ptools-xml/Protein[@frameid="MONOMER-4021"]/dblink[dblink-db="UNIPROT" and dblink-relationship="unification"] | supports | The AM1 subunit carries a unification link to O85014. The same protein frame specifies G-3061 and TAX-272630. |
| am1-protein-link | UniProtKB:O85014; Entry 137, organism, genes, sequence, reference 3, BioCyc and SUBUNIT. / CATALYTIC ACTIVITY, reaction name, EC number and Rhea cross-reference. | supports | AM1 mch at MexAM1_META1p1763 encodes a 323-residue subunit. Residues 1–15 exactly match the measured orfZ N terminus in PMID 10215859. The entry identifies a homodimer and links back to MONOMER-4021. The EC 3.5.4.27 annotation links RHEA:19053. Hydrolysis consumes water with methenyl-H4MPT and yields N5-formyl-H4MPT and a proton. The equation does not supply a kinetic measurement or establish exact identity with every stereochemical detail of the native substrate. |
| am1-carriers | PMID:10215859; Page 476, Figure 1, Coenzymes and equation 1. Page 477, Results, last two paragraphs of the right column. / Page 477, Table 1 and Results, paragraph starting with the N-terminal determination. Page 478, Figure 3. | supports | The standard substrate came from Marburg. The endogenous AM1 carrier lacks the hydroxyglutaryl phosphate part. The same protein gave 630 U/mg with the standard substrate and 1470 U/mg with the AM1 dephospho form. The authors distinguish these activities from their maximum velocities. The purified protein had a single 33 kDa polypeptide. The N-terminal sequence MSSNTSAPSLNALAG agreed with the orfZ prediction. It distinguishes this protein from the separate folate activity. |
| marburg-partial-mch | PMID:2261993; Pages 226–227, source strains and section 2.3, through first lines of right column / Page 229, section 3.4, addition of cyclohydrolase to the Fusaro transferase product | supports | The M. thermoautotrophicum cyclohydrolase fraction was enriched 3.5-fold to 5 U/mg and lacked detectable formyltransferase. The study lists Marburg as the strain. This fraction differs from the highly purified gift in the 1986 experiment. The added M. thermoautotrophicum enzyme shifted the Fusaro product spectrum to methenyl-H4MPT with maxima at 335 and 287 nm. Conversion was nearly complete at pH 6.2. The text calls the preparation purified. Section 2.3 specifies partial purification. |
| deltah-mch-separation | PMID:3782039; Pages 1373–1375, Table 1, Figures 1–4 and purification results / Pages 1372–1373, Growth of cells and extract preparation, Enzyme assays and Table 1 / Page 1372, Introduction, page 1374, equilibrium calculations and page 1376, Table 2 footnote | supports | The formyltransferase and dehydrogenase peaks separated from cyclohydrolase in successive steps. Methylreductase component C still appeared in the affinity eluate. The homogeneous sample came after size exclusion. The authors identify the source as ΔH. They measured loss of methenyl-H4MPT absorbance at 335 nm. The last fraction yielded 130 U/mg and 128-fold enrichment. This procedure measures hydrolysis. The enzymatic hydrolysis forms 5-formyl-H4MPT. The slower spontaneous reaction forms the 10-formyl isomer. The authors used earlier extent data for the enzymatic branch. Table 2 gives equilibria for the two isomers, not new dehydration rates. |
| deltah-salt-comparison | PMID:3782039; Page 1376, results immediately under Table 2 and Discussion, magnesium and potassium controls / Page 1376, results immediately under Table 2, and final full Discussion paragraph | supports | With the natural substrate the two magnesium salts enhanced hydrolysis. Potassium acetate did not. Activity remained after adding EDTA. With the synthetic substrate derivative magnesium acetate left 63% activity. An obligatory ion requirement was unresolved. Manganese acetate left 36% of the control rate at 20 mM and 24% at 40 mM. Magnesium acetate increased activity with the same natural substrate. The authors leave the basis of manganese inhibition open. |
| hmd-bridge | MetaCyc:H2-METHYLENE-THMPT-DEHYDRO-RXN; /ptools-xml/Reaction[@frameid="H2-METHYLENE-THMPT-DEHYDRO-RXN"], direction, two left and two right occurrences. | supports | The reversible reaction pairs the methenyl form and H2 with the methylene form and one proton. With the native pterins both sides give C31H43N6O16P and charge −2. The proton on the product side balances the change in bridge charge. |
| mer-hydron | MetaCyc:METHELENE-THMPT-OXI-RXN; /ptools-xml/Reaction[@frameid="METHELENE-THMPT-OXI-RXN"], direction, two right and two left occurrences. | supports | The selected reduction pairs the methylene carrier and reduced factor F420 on the right with the methyl carrier and oxidized F420 on the left. Every coefficient is one. No standalone hydron appears in this frame. The carrier formulas do not define the glutamate chain length of F420. |
| mer-frame-version | MetaCyc:CPLX-641; MetaCyc 27.0 according to /ptools-xml/metadata/PGDB/@version. MetaCyc 27.0, CPLX-641, species, component and comment | supports | TAX-145262 is the species frame. The component count is four. The comment cites the Marburg gene and purification papers PMID 7649177 and PMID 2379499. The citation scope differs from that of the activity. The predecessor locator for mer-frame-count misidentified this same snapshot as 22.5. |
| mer-catalysis-version | MetaCyc:ENZRXN-701; MetaCyc 27.0, ENZRXN-701, enzyme, reaction, reaction-direction, evidence and citation | supports | The entry associates CPLX-641 with reversible METHELENE-THMPT-OXI-RXN and cites PUB-8522533. The evidence field is EV-EXP. This record does not assign a subunit count to the purified ΔH preparation. |
| mer-gene-version | MetaCyc:MERMAUTO-MONOMER; MetaCyc 27.0, MERMAUTO-MONOMER, gene, species and UniProt dblink | supports | The monomer links TAX-145262, G-356 and O27784. The cross-reference does not identify the oligomer assayed for the Marburg report. |
| alternative-link-version | MetaCyc:ENZRXN26TB-75; MetaCyc 27.0 according to /ptools-xml/metadata/PGDB/@version. MetaCyc 27.0, ENZRXN26TB-75, enzyme and reaction | supports | The association names AF_RS10430-MONOMER without a reaction-direction or evidence element. The link alone establishes neither physiological direction nor activity of an isolated chain. The predecessor locator for alternative-link misidentified this same snapshot as 22.5. |
| alternative-subunit-version | MetaCyc:AF_RS10430-MONOMER; MetaCyc 27.0, AF_RS10430-MONOMER, species and dblink to UniProt | supports | AF_RS10430-MONOMER links TAX-224325 to O28206. The corresponding reviewed entry links back to the same MetaCyc frame. |
| transferase-link-version | MetaCyc:ENZRXN26TB-48; MetaCyc 27.0, ENZRXN26TB-48, enzyme and reaction | supports | The association names AF_RS11105-MONOMER without a reaction-direction or evidence element. The link alone establishes neither physiological direction nor activity of an isolated chain. |
| transferase-subunit-version | MetaCyc:AF_RS11105-MONOMER; MetaCyc 27.0, AF_RS11105-MONOMER, species and dblink to UniProt | supports | AF_RS11105-MONOMER links TAX-224325 to O28076. The corresponding reviewed entry links back to the same MetaCyc frame. |
| cyclohydrolase-link-version | MetaCyc:ENZRXN26TB-96; MetaCyc 27.0, ENZRXN26TB-96, enzyme and reaction | supports | The association names AF_RS09720-MONOMER without a reaction-direction or evidence element. The link alone establishes neither physiological direction nor activity of an isolated chain. |
| cyclohydrolase-subunit-version | MetaCyc:AF_RS09720-MONOMER; MetaCyc 27.0, AF_RS09720-MONOMER, species and dblink to UniProt | supports | AF_RS09720-MONOMER links TAX-224325 to O28344. The corresponding reviewed entry links back to the same MetaCyc frame. |
| fulgidus-mer-identity | MetaCyc:AF_RS05405-MONOMER; /ptools-xml/Protein[@frameid="AF_RS05405-MONOMER"], species, gene, comment and UNIPROT dblink. / /ptools-xml/Protein[@frameid="AF_RS05405-MONOMER"]/dblink[dblink-db="UNIPROT" and dblink-relationship="unification"] | supports | The protein frame assigns AF_RS05405 to TAX-224325 and links O29196. The comment describes automated prediction by protein homology. The unification link to O29196 applies to AF_RS05405-MONOMER. It identifies a gene product independently of any presumed direction of methyl carrier conversion. |
| fulgidus-mer-activity | MetaCyc:ENZRXN26TB-273; /ptools-xml/Enzymatic-Reaction[@frameid="ENZRXN26TB-273"], enzyme, reaction and full element. | supports | The association lacks an evidence element and an assigned reaction direction. It does not specify a physiological role in CO2 reduction. |
| fulgidus-mer-equation | UniProtKB:O29196; Entry 129, protein existence, gene, reference 1 and BioCyc cross-reference. / Entry 129, FUNCTION and CATALYTIC ACTIVITY, HAMAP MF_01091. | supports | AF_1066 in A. fulgidus DSM 4304 links back to AF_RS05405-MONOMER. The entry cites genome sequencing and infers protein existence from homology. The rule describes methyl-H4MPT oxidation. Its equation linked to RHEA:21144 specifies polymeric F420 and a proton on the methyl side. MetaCyc uses a carrier class and omits this proton. The annotation does not establish cellular direction. |
| fulgidus-assembly | MetaCyc:CPLX26TB-9; /ptools-xml/Protein[@frameid="CPLX26TB-9"], species, common-name, evidence and components. / /ptools-xml/Protein[@frameid='CPLX26TB-9']/*[9][self::component] / /ptools-xml/Protein[@frameid='CPLX26TB-9']/*[8][self::component] | supports | The eight-component tungsten formylmethanofuran dehydrogenase assignment in TAX-224325 carries EV-COMP-AINF. The component list does not document a measured tungsten content or a purified assembly. Native CPLX26TB-9 component slot identifies AF_RS09685-MONOMER; coefficient unspecified. Native CPLX26TB-9 component slot identifies AF_RS08305-MONOMER; coefficient unspecified. |
| fulgidus-fmd-link | MetaCyc:ENZRXN26TB-100; /ptools-xml/Enzymatic-Reaction[@frameid="ENZRXN26TB-100"], enzyme, reaction and full element. | supports | The association lacks an evidence element and an assigned reaction direction. It does not specify a physiological role in CO2 reduction. |
| fulgidus-first-d | MetaCyc:AF_RS08305-MONOMER; /ptools-xml/Protein[@frameid="AF_RS08305-MONOMER"], gene, species, common-name and comment. | supports | The TAX-224325 protein entry names AF_RS08305 and assigns tungsten formylmethanofuran dehydrogenase, subunit D by automated homology analysis. The annotation does not count chains in the complex. |
| fulgidus-second-d | MetaCyc:AF_RS09685-MONOMER; /ptools-xml/Protein[@frameid="AF_RS09685-MONOMER"], gene, species, common-name and comment. | supports | The TAX-224325 protein entry names AF_RS09685 and assigns tungsten formylmethanofuran dehydrogenase, subunit D by automated homology analysis. The annotation does not count chains in the complex. |
| mtr-proposed-activity | MetaCyc:ENZRXN2065-393; /ptools-xml/Enzymatic-Reaction[@frameid="ENZRXN2065-393"], reaction-direction and evidence. | supports | The record gives PHYSIOL-LEFT-TO-RIGHT and EV-EXP-IPI with PUB-34145392. The paper tested related soluble proteins and proposed a role for membrane Mtr. |
| mtr-proposed-complex | MetaCyc:CPLX2065-6; /ptools-xml/Protein[@frameid="CPLX2065-6"], evidence, species and components. | supports | The TAX-660064 complex carries EV-COMP-AINF. The eight component frames begin with BP07_RS06315-MONOMER. The list does not include BP07_RS03240. |
| mtrh-proposed-chain | MetaCyc:BP07_RS06315-MONOMER; /ptools-xml/Protein[@frameid="BP07_RS06315-MONOMER"], gene, comment and common-name. | supports | The protein assigned to MtrH is BP07_RS06315, annotated by protein homology. This is a different gene from the mtrH-like gene assigned to MtoA in the activity study. |
| mtoa-comparison | PMID:34145392; Pages 3554–3555, Enzyme activity assays. Pages 3559–3560, Figure 4, reaction C, legend and Results. / Pages 3560–3561, methoxydotrophy energy comparison and Figure 5A–B with legend. | supports | The enzyme tested was MtoA, BP07_RS03240. Tetrahydrofolate supported demethylation of MtoC. Coenzyme M did not substitute. The authors infer transfer to H4MPT in vivo and could not report a specific rate with that acceptor. This assay did not test the membrane Mtr complex. The Mtr arrows in M. shengliensis belong to a comparison of calculated energy yields and expression. The authors describe the methyl-H4MPT disproportionation scheme as hypothetical. The figure does not measure sodium movement or turnover by isolated Mtr. |
| mtr-charge | MetaCyc:2.1.1.86-RXN; /ptools-xml/Reaction[@frameid="2.1.1.86-RXN"], all left and right occurrences, compartments and coefficients. | supports | The four organic species are assigned to CCO-IN. Their formulas total C33H49N6O19PS2 with net charge −4 on each side. The reaction separately consumes two inside sodium ions and produces two outside. The molecular balance does not measure the transport ratio. |
| mtr-topology | MetaCyc:CPLX-643; /ptools-xml/Protein[@frameid="CPLX-643"], species, location and comment on topology. | supports | The complex is assigned to CCO-MEMBRANE. The note distinguishes membrane-spanning C, D and E from anchored A, B, F and G and a peripheral H without a membrane anchor. The location alone cannot place the soluble carrier pool of the previous reaction. |
| marburg-pellet | PMID:1444718; Pages 209–210, source strains, donor preparation and radiochemical assay. / Pages 211–212, Localization and partial purification, results for M. thermoautotrophicum. Organism on p. 209. | supports | The authors prepared labeled methyl-H4MPT from M. thermoautotrophicum H4MPT using an M. barkeri extract. They separated the labeled product methyl-CoM from labeled donor on an anion exchanger. The enzyme that made the reagent does not specify its carrier structure. Marburg DSM 2133 extract gave 140 mU/mg. The membrane pellet retained 75–80% of activity, most of which remained particle-associated after resuspension. Table 1 on p. 212 concerns methanol-grown M. barkeri. It does not supply the Marburg values. |
| marburg-corrinoid-cycle | PMID:1444718; Pages 212 and 214–215, Marburg membrane preparation, activation comparison, Table 2 and Figure 6. | supports | The authors report activation of both Marburg and M. barkeri membrane preparations with ATP and titanium(III) in their test. Table 2 concerns a separate M. barkeri experiment with a methylated system. Figure 6 proposes a corrinoid cycle. It does not measure the oxidation state of every bound cofactor. |
| mazei-donor | PMID:41436738; Page 5, Figure 3F–G, caption and discussion of the modeled pterin. | supports | The M. mazei MtrH reconstruction lacks bound pterin. The authors used methylated tetrahydrofolate in a homologous structure to propose a pose. The figure labels H4MPT and the text discusses H4SPT. These alternatives were not resolved by observed ligand density. |
| mazei-ion-site | PMID:41436738; Page 6, Figure 4C–D with legend, p. 7, MtrE pocket and comparison to the Marburg structure, and p. 9, Discussion. | supports | In M. mazei the authors assign sodium near Ser28, Glu60, Asp183 and three waters, and model a water at the proposed second ion position. A coordination site in one structure cannot determine the number of ions transported in a completed methyl transfer. |
| mazei-assembly | PMID:41436738; Pages 2, 4–5 and 9, complex composition, Figures 2 and 3A–C and Strains and plasmids. Pages 11–12, cryo-EM processing. | supports | The M. mazei complex with tagged MtrE contains three A–G cores and three MtrH dimers. The authors place MtrH at MtrB. They used a C1 consensus and applied C3 symmetry to locally refined MtrH in the composite. This is a different species from the Marburg preparations. |
| mazei-state | PMID:41436738; Page 7, Figure 5A–B. Page 8, axial coordination of factor III, and p. 9, interpretation of the oxidation state. / Page 7, Figure 5C–D, p. 8, quantification of MtrI and p. 9, Discussion. | supports | The M. mazei structure places Cys40 of MtrI and His85 of MtrA 2.67 and 2.68 Å from cobalt. The authors infer Co(III) in this state. This differs from the reduced state under discussion and from the reconstituted Co(II) truncation in Methanothermobacter. The MtrI to MtrA intensity ratio was higher after aerobic purification in both comparisons. The authors propose inhibition through the occupied cavity. They measured association by proteomics. This does not measure turnover inhibition or identify the oxygen-sensitive site in Marburg. |
| mtra-issuer-version | MetaCyc:MTRAMAUTO-MONOMER; MetaCyc 27.0 according to /ptools-xml/metadata/PGDB/@version. /ptools-xml/Protein[@frameid="MTRAMAUTO-MONOMER"]/dblink[dblink-db="UNIPROT" and dblink-relationship="unification"] / /ptools-xml/Protein[@frameid='MTRAMAUTO-MONOMER']/comment | supports | The G-334 protein in TAX-145262 unifies with O27227. This link identifies a sequence in ΔH. It does not apply the assay history of other strains to that sequence. The MtrA note links the cobamide-binding subunit directly to CPD-7162. That identifier specifies the hydroxybenzimidazolyl cob(I)amide. The predecessor locator for mtra-issuer misidentified this same snapshot as 22.5. |
| deltah-mtra-sequence | UniProtKB:O27227; Entry 146, organism, gene, sequence version 3, protein existence, reference 1 and BioCyc link. / Entry 146, COFACTOR, residue 84, transmembrane helix and CATALYTIC ACTIVITY, HAMAP MF_01093. | supports | The 238-residue ΔH gene product MTH_1159 links back to MTRAMAUTO-MONOMER. Its sequence has Val39 and Val165, compared with Ile at both positions in Marburg P80184. Its protein existence is inferred from homology. Its one reference is the genome paper. The annotation assigns CHEBI:60494, His84, a transmembrane helix at 219–237 and a two-sodium equation linked to RHEA:53492. These assignments carry ECO:0000255. They do not directly measure ligation, occupancy or coupling in ΔH. |
| marburg-mtra-sequence | UniProtKB:P80184; Entry 140, organism, genes, references 3–5, EMBL and PDB links, sequence version 3. / Entry 140, COFACTOR, CATALYTIC ACTIVITY, transmembrane region and sequence. / Entry 140, sequence, mutagenesis annotations and cofactor binding feature. | supports | The Marburg protein at MTBMA_c15430 has protein-level evidence and links both 8Q3V and 8Q54. The entry associates residues 2–24 with PMID 8477726. X73123 is listed without an annotated coding sequence. The current protein matches the deposited polymer in both structures. The cofactor annotation cites PMID 8477726 and lists CHEBI:60494. The transmembrane helix at residues 219–237 is predicted. The complete Mtr equation includes two sodium ions on each side. That assignment cannot substitute for a measured transport ratio. The sequence has histidines at 35, 84 and 94 and glutamine at 95. Mutagenesis features citing PMID 9461302 use 94 for the third histidine. The binding feature at 84 is an inference. The cofactor annotation does not itself determine axial ligation of Co(I). |
| mtra-first-polymer | DOI:10.2210/pdb8q3v/pdb; 8Q3V mmCIF, entity_poly entity 1, struct_ref and atom_site, author chain A. | supports | The 238-residue MtrA sequence maps to P80184 and matches its full sequence. Positions 39 and 165 differ from O27227. They lie outside the resolved 178–238 segment of chain A. The sequence comparison uses the polymer declaration, independently of coordinate coverage. |
| mtra-second-polymer | DOI:10.2210/pdb8q54/pdb; 8Q54 mmCIF, entity_poly entity 1, struct_ref and atom_site, author chain A. | supports | The 238-residue MtrA sequence maps to P80184 and matches its full sequence. Positions 39 and 165 differ from O27227. They lie outside the resolved 178–238 segment of chain A. The sequence comparison uses the polymer declaration, independently of coordinate coverage. |
| corrinoid-native-charge | MetaCyc:CPD-7162; /ptools-xml/Compound[@frameid="CPD-7162"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="CPD-7162"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The unification link at child 14 on CPD-7162 names CHEBI:17679. The linked structure differs from the native compound. CPD-7162 has formula C60H84CoN13O15P, charge -1 and InChIKey CZOAGDFHXVBGHF-NCVPRIERSA-L. The standard InChI includes the cobalt component and a protonation layer of −2. Its charge and key differ from those of the neutral ChEBI target. The connectivity and charge convention do not locate a ligand on the protein. |
| corrinoid-neutral | CHEBI:17679; ChEBI release 255 selection, entries.CHEBI:17679, rdfs:label and chemrof generalized_empirical_formula, charge, inchi_string and inchi_key_string. | supports | The linked neutral factor III entry has formula C60H85CoN13O15P, charge 0 and key CZOAGDFHXVBGHF-NCVPRIERSA-M. Its protonation layer is −1. It cannot serve as the exact identifier for this anion. |
| corrinoid-anion | CHEBI:60494; ChEBI release 255 selection, entries.CHEBI:60494, rdfs:label and chemrof generalized_empirical_formula, charge, inchi_string and inchi_key_string. | supports | The entry for 5-hydroxybenzimidazolylcob(I)amide(1-) gives formula C60H84CoN13O15P, charge -1 and key CZOAGDFHXVBGHF-NCVPRIERSA-L. The full standard InChI matches CPD-7162. This identification follows the native structure independently of the neutral database link. |
| mtra-numbering | PMID:9461302; Pages 784–786, Table 1, Figure 3, Results and Figure 4. | supports | The authors call the third histidine His95 in the table and double-variant comparison. Their sequence alignment identifies His84 as conserved. The reported third-site number differs from the current 238-residue entry. The cobalt experiment used reconstituted truncated protein. |
| mtra-readout | PMID:9801157; Pages 401–402, Results, Edman comparison below Figure 1, and Figure 2. | supports | The two printed sequences show Ile at aligned position 39, matching Marburg P80184. Positions 2–40 agree with that sequence after accounting for the tested change at 35. The reference row starts with Val and the mutant row with a gap. The paper also calls the third histidine His95. |
| marburg-band-tracer | PMID:8001564; Pages 465 and 469, Table 1, Figure 4 and the two columns of the methylation results / Pages 469–470, Table 2, comparison with no additions and Discussion | supports | After labeled methyl-H4MPT and reductant the washed enzyme retained label in the 23 kDa band. HPLC identified labeled methyl-factor III after extraction. The donor omission gave hydroxo-factor III. These observations do not directly measure the reduced resting species. With HS-CoM less than 5% of the label remained on previously methylated enzyme and the authors detected labeled methyl-CoM by TLC. The no-addition control retained 85%. H4MPT instead yielded labeled methyl-H4MPT. The authors leave kinetic competence open. |
| mtr-structure-limit | PMID:38530900; Pages 2–4, structure determination, Table 1 and Figure 1, and pages 8–9, Methods / Figures 1–2 on pages 4–5 and the description of the stalk | supports | The M. marburgensis DSM 2133 maps without and with added CoM have reported resolutions of 2.08 and 2.39 Å. With C3 symmetry the resolved core has three copies each of MtrA’s anchor and MtrB through MtrG. The authors also studied M. wolfeii separately. MtrA, B, F and G each contribute a membrane-spanning helix to the central stalk. Cryo-EM resolves the C-terminal segment of MtrA. The corrinoid-binding region of MtrA and MtrH lack resolved density. |

## Limits And Additional Notes

- The earlier ΔH MTa review used the coauthor text and thesis figures for the 1992 MTa study. The separate 1992 Hmd paper was inspected in the publisher PDF.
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
- The five links express consecutive chemistry. The Marburg studies use separate preparations, and the isotope experiment on Hmd traces hydrogen. None measures carbon flux through all six steps.
- The Hmd copy number is retained as a MetaCyc assertion. Historical interpretations and apparent masses differ, and the Mer comparison between Marburg and ΔH does not identify Hmd.
- NaCl omission changed both ions and the ionic strength. The AM1 assay establishes hydrolysis, with a separate heat-stability comparison using potassium phosphate.
- The 1990 Ftr sequence comparison covers the first 60 measured residues. The partially purified Marburg Mch and donated Mch were used in different studies. The Fusaro Ftr cloning paper, two early Archaeoglobus characterizations and the Mch variant paper are represented here by indexed abstracts.
- Apparent masses for Mer and Hmd remain preparation-specific. Historical assemblies and the full MtrH count lack matched structural evidence. AF2073 remains a predicted enzyme. Family membership alone cannot establish its catalytic activity.
- EPR of the reconstituted truncation, the cytoplasmic homologue and the Marburg models provide distinct evidence. The sodium rate effect, ion positions and M. mazei transport experiment cannot be combined into a ΔH ion count.
- The proposed formate route combines an indexed structural abstract for M. wolfeii and an independent electrode result for M. shengliensis. The net formula alone cannot distinguish this route from the carbamate proposal. Free-energy estimates and the titanium donor comparison are also limited to abstracts.
- The 2011 full article supersedes an abstract as the evidence snapshot. It tests Mvh–Hdr with bacterial ferredoxin. The later larger fraction contained both Fmd isoenzymes. The composite model revises the MvhB cluster assignment. Distances and modeled occupancies cannot measure rates or identify a sole physiological donor.
- Original page images document the MS assignment by coelution. The indexed abstract of the reassessment reports an unstable comparison isomer. It names the species without identifying a strain. It cannot specify the composition of the historical ΔH inhibitor mixture.
- The Mer equation lacks an explicit proton in MetaCyc. The Archaeoglobus protein annotation uses a polymeric F420 convention. The source does not locate the Mer product. Only Mtr assigns the four organic species to the inside. The five connections do not establish a complete compartment-resolved balance.
- The third histidine in the early reports is numbered 95. Both current MtrA sequences have His94 and Gln95. The printed sequence supports Marburg Ile39 but is not an exact full-length match. The native anchor alone cannot resolve positions 39 and 165.
- The MtoA assay used BP07_RS03240 and a folate surrogate. The MtrH annotation concerns BP07_RS06315. The computational A. fulgidus dehydrogenase complex lists two subunit D loci. Their simultaneous presence is uncertain. Neither comparison establishes methanogenesis by A. fulgidus.
- The formate model retains the issued net reaction and adds two inferred steps with ten local edges. The MvhB cluster counts concern the composite model. The MetaCyc release labels in the successor observations correct the version cited in four inherited locators.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T064742Z-archaeal-formate-cyclization-and-mtr-states
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of methanogenesis from H2 and CO2
started_at: '2026-12-20T06:47:38.145371Z'
finished_at: '2026-12-20T06:47:42.800012Z'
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
summary: The six reactions connect CO₂ reduction to methyl-CoM formation. The proposed
  formate route accounts for the first reaction. Marburg MvhB provides a possible
  electron path. The chemistry of N5-formyl-H₄MPT cyclization has support from staged
  assays. The identity of the donated enzyme and the cofactor assignments in intact
  ΔH Mtr remain open.
source:
  git_revision: d43be58d4df23bb77e2734c4fa28136b65197f7e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 383117d93bf94eb5d99515bfd5ab2d6b5bd545243c2522bc32c87d148821b68b
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 3a9d9d2974346429be8d29f00a4943babd033714ef8045e2af7f996dfe43b42f
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bc1f8e7983457f99581055892e9512f26544fa34786f972207cfde29a4c7d935
    role: context
  - path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    sha256: 5eff56189ac95768f3ecf5c9248d895c76781a1975ad4225ec95385d48a1e244
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
    sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
    role: context
  - path: reviews/structured/20261219T073148Z-archaeal-formyl-carriers-and-methyl-transfer/review.yaml
    sha256: 545e353da0350922f4224634cc1ea0e6b9ada95e8fbf6138487caba61b017273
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
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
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
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55)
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
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 5eff56189ac95768f3ecf5c9248d895c76781a1975ad4225ec95385d48a1e244
  summary: The record has 154 top-level edges and 226 references. A ΔH fraction accumulated
    formylmethanofuran. A Marburg fraction incorporated ¹³CO₂ while concurrent product
    loss limited net accumulation. The MvhB model has eleven four-iron clusters and
    one three-iron cluster. Marburg Mch peptides, expression and hydrolysis agree.
    The MS product reassessment favors N5. Methyl transfer to CoM tracks with Marburg
    membranes. The MtrA polymer sequence matches Marburg in both structures, with
    coordinates for its C-terminal anchor.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261219T073148Z-archaeal-formyl-carriers-and-methyl-transfer/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: context_only
  snapshot_sha256: 545e353da0350922f4224634cc1ea0e6b9ada95e8fbf6138487caba61b017273
  summary: Both major findings remain open. The M. barkeri product reassessment does
    not identify the donated cyclohydrolase. The ΔH MtrA sequence is distinct from
    the Marburg sequence. The M. mazei structure shows a different associated protein
    and cofactor state. A sodium site cannot determine the number of ions transported.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:METHANOGENESIS-PWY
  locator: .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. The SSSOM export preserves the previous mappings and adds 7 ChEBI chemical
    and 3 UniProtKB protein mappings for this pathway. The primary and auxiliary source
    files are distinguished by their checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
  summary: A ΔH fraction accumulated formylmethanofuran. A Marburg fraction incorporated
    ¹³CO₂ while concurrent product loss limited net accumulation. The MvhB model has
    eleven four-iron clusters and one three-iron cluster. Marburg Mch peptides, expression
    and hydrolysis agree. The MS product reassessment favors N5. Methyl transfer to
    CoM tracks with Marburg membranes. The MtrA polymer sequence matches Marburg in
    both structures, with coordinates for its C-terminal anchor.
- evidence_id: carrier-sequence
  kind: database
  reference: MetaCyc:METHANOGENESIS-PWY
  locator: MetaCyc 27.0, About This Pathway and the six reaction-layout entries, CO2
    to methyl-CoM.
  snapshot_sha256: 35e06e69cc42fe911cee1f6e33ddd950628d24bcb45a2807878099dd8dae43c8
  support: supports
  summary: The six selected directions connect formylmethanofuran, formyl-H4MPT, methenyl-H4MPT,
    methylene-H4MPT and methyl-H4MPT. The last input is explicitly inside. The preceding
    product has no assigned compartment.
  accessed_at: '2026-12-17T00:58:13.562777Z'
- evidence_id: sequential-dehydration
  kind: primary_source
  reference: PMID:3097011
  locator: Donnelly and Wolfe, p. 16656, Figure 5, arrows 1 and 2, with Table I and
    Figures 2–4.
  snapshot_sha256: 364ca57a613ee0f851faa842f276814877acdca7b9c1c3f0e83dbf2ae2aeff1e
  support: supports
  summary: Ftr first formed 5-formyl-H4MPT. The subsequent addition of purified Mch
    increased absorbance at 335 nm as methenyl-H4MPT formed. The experiment does not
    identify an exact enzyme batch or allele.
  accessed_at: '2026-12-17T00:58:13.562777Z'
- evidence_id: hmd-reversibility
  kind: primary_source
  reference: DOI:10.1016/0014-5793(90)80649-4
  locator: Marburg DSM 2133, pp. 112 and 114–115, Sections 3.3–3.6 and Figures 3–5.
  snapshot_sha256: 55b609e575aae05ec5fb3696065f4b7fa72dcaa461f045415098a95818f03547
  support: supports
  summary: The purified enzyme interconverted methenyl- and methylene-H4MPT with H2
    consumption or evolution. The pH response supports proton involvement. Native
    and denatured migration gave apparent masses of 45 and 43 kDa. The corrected iron
    estimate is uncertain.
  accessed_at: '2026-12-17T00:58:13.562777Z'
- evidence_id: hmd-mtd-distinction
  kind: primary_source
  reference: PMID:1765081
  locator: von Bünau et al., pp. 1206–1207, Table 1, Figure 2 and comparison with
    reported N-terminal data.
  snapshot_sha256: de725576ab4a2c5c80fb2014e3c82d3f83b8c6cbd910e4b4f56ba8e69559f3aa
  support: supports
  summary: The N terminus of the H2-forming enzyme agrees with the Marburg gene product.
    The sequence of the F420-reducing dehydrogenase N terminus is absent from that
    product.
  accessed_at: '2026-12-17T00:58:13.562777Z'
- evidence_id: hmd-hydrogen
  kind: primary_source
  reference: PMID:1521540
  locator: Zirngibl et al., pp. 511–517, written equation and Figures 2 and 5–7.
  snapshot_sha256: 28eaab243140c83233b096f2e01dbd8719ebefd44dea64d7db6b229fb4f9fee0
  support: supports
  summary: The Marburg enzyme catalyzed both directions. The isotope experiment placed
    label from hydrogen in the methylene group. The paper describes a homodimer, whereas
    the database component slot assigns four copies.
  accessed_at: '2026-12-17T00:58:13.562777Z'
- evidence_id: hmd-component
  kind: database
  reference: MetaCyc:CPLX-622
  locator: MetaCyc 27.0 Protein, component HMDMAUTO-MONOMER with coefficient four.
  snapshot_sha256: c8b5436ab5d2e0b5d096546e92b64d5f3a38d104d25f38fa63b0ada51b3bc554
  support: supports
  summary: The coefficient is an issuer assertion. Neither a single denaturing band
    nor the Marburg comparison verifies that copy number in ΔH.
  accessed_at: '2026-12-17T00:58:13.562777Z'
- evidence_id: mer-reduction
  kind: primary_source
  reference: PMID:2379499
  locator: Ma and Thauer, pp. 189–190, Figures 1 and 3B, equation 4 and donor comparison.
  snapshot_sha256: ddcbe946972a90a500944f7288745359505fce1568e78815600843b143d5a4b9
  support: supports
  summary: Marburg Mer oxidized one reduced F420 per methylene-H4MPT added and formed
    methyl-H4MPT identified by HPLC. Alternative donors failed in the assay. The authors
    inferred a probable tetramer.
  accessed_at: '2026-12-17T00:58:13.562777Z'
- evidence_id: marburg-methyl-transfer
  kind: primary_source
  reference: PMID:8001564
  locator: Marburg DSM 2133 material, pp. 466–468, enzyme preparations and Figure
    1.
  snapshot_sha256: 962d62537ded2c5d4c7fb5bc595b98f7473faf310a308b9ec7602717214f50a1
  support: supports
  summary: The decrease in labeled methyl-H4MPT accompanied the appearance of labeled
    methyl-CoM. The turnover and EPR preparations differed. This experiment did not
    measure vectorial sodium movement.
  accessed_at: '2026-12-17T00:58:13.562777Z'
- evidence_id: am1-specificity
  kind: primary_source
  reference: PMID:10215859
  locator: Pomper et al., pp. 477–478, Table 1 and Figures 2–4, product identification
    and salt comparison.
  snapshot_sha256: 66e39386a930a1ae55e50ae69feab2c757c37302bd92abe33846170fa314e69e
  support: supports
  summary: Purified AM1 Mch yielded the N5-formyl derivative on hydrolysis. Its apparent
    33 and 67 kDa masses support a homodimer. Removing NaCl left 15% of the activity.
    The comparison did not isolate the effect of Na+.
  accessed_at: '2026-12-17T00:58:13.562777Z'
- evidence_id: am1-ion-scope
  kind: database
  reference: MetaCyc:REG-11191
  locator: MetaCyc 27.0, regulator NA+, mode +, activity ENZRXN-4121 and citation
    PUB-10215859.
  snapshot_sha256: dba7fd28c9e12423d3a9024323af3e4738337dcae4fd691c77065f843453e758
  support: supports
  summary: The source names Na+ as the activator of AM1 hydrolysis. Assigning the
    salt response to sodium alone requires an inference.
  accessed_at: '2026-12-17T00:58:13.562777Z'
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
- evidence_id: formyl-pair
  kind: primary_source
  reference: PMID:2261993
  locator: Pages 226–229, sections 2.1–2.4 and 3.1–3.6, Table I and Figures 1–2.
  snapshot_sha256: 4d1bd646175d3a498d50fb41f54d8784d071fe42703f201dc83c5f98e7d33d29
  support: supports
  summary: Fusaro and Marburg transferases gave the N5 product. A separate Marburg
    fraction converted the Fusaro product to methenyl-H4MPT. The added fraction lacked
    detectable Ftr and was only partly purified. Fusaro extract used the N5 isomer
    and failed to use N10.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: transferase-clone
  kind: primary_source
  reference: PMID:2403564
  locator: Pages 472–475, sequencing and expression results and Figures 2–4.
  snapshot_sha256: a6726d65bc515ec30ac5023eb9c5ffa9777d3ddc4592439c691fb1f5c28ff33b
  support: supports
  summary: The measured N terminus agrees with the first 60 residues of the cloned
    ΔH transferase. Expression controls support the activity assignment. This match
    does not identify the donated cyclohydrolase.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fusaro-expression
  kind: primary_source
  reference: PMID:8593103
  locator: Indexed abstract on the cloned M. barkeri gene.
  snapshot_sha256: ce4be51fa7012594838e60f5261dd47260cb65857a84dc256dec793d5494cb48
  support: supports
  summary: The recombinant enzyme was active. This study and purification from cells
    give different kinds of evidence for Ftr.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fusaro-identity
  kind: database
  reference: UniProtKB:P55301
  locator: Reviewed entry, genes, reference 1, family annotation, EMBL and PDB links
    and sequence.
  snapshot_sha256: f45a288494bea9012ebdd62fe15ccfd1d9f91102a7e5521942459b78357088db
  support: supports
  summary: Mbar_A0980 maps to X91143 and the Fusaro entry. Its 297-residue sequence
    has Phe115. The tetramer annotation relies on a family rule.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fusaro-model
  kind: database
  reference: DOI:10.2210/pdb1m5s/pdb
  locator: 1M5S polymer, source organism, sequence differences and assembly.
  snapshot_sha256: 07f24589d9e6be4b18961490365a14e024ec09a4a13e7e7554cf14efca770d93
  support: supports
  summary: The four chains in the M. barkeri structure contain Asp115. The remaining
    positions match P55301. No bound substrate was modeled.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fulgidus-preparation
  kind: primary_source
  reference: PMID:8481089
  locator: Indexed abstract, native protein purification and comparisons.
  snapshot_sha256: 9eb9c45ed632eadb79b83da6deb8c4f9c802643495b3bbb767aba7cd29eb04c6
  support: supports
  summary: The paper describes an active Archaeoglobus formyltransferase and a separate
    F420-dependent dehydrogenase. The abstract leaves the two transferase candidates
    unresolved.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fulgidus-clone
  kind: primary_source
  reference: PMID:12192072
  locator: PMC2373594, paragraphs 10–12, 32–33 and 35–37, Table 1.
  snapshot_sha256: a11fc314c3dbc6a03ad084e48059649f8507efb8166263d5a6c8ff6f8b7c5155
  support: supports
  summary: The authors selected AF2207 for expression and measured N5 product formation.
    The preparation used for the solution oligomer comparison came from M. barkeri.
    The general methods and the plotted assay give different pH values.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: transferase-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2373594/
  locator: Original figure archive with sources.json, Figures 2A–C, 3, 4 and 5A–C.
  snapshot_sha256: b0e5bfb6d5d8ca41959962731f06ddb4eaf7b0aff28094f2bb8a47e9e3e6aeae
  support: supports
  summary: The M. barkeri series retains a large tetramer fraction over the tested
    phosphate range. The structures compare different proteins. The A. fulgidus structure
    cannot establish a solution count for both candidate enzymes.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: tested-ftr
  kind: database
  reference: UniProtKB:O28076
  locator: Reviewed AF_2207 entry, function, BioCyc link, sequence and historical
    conflicts.
  snapshot_sha256: acf5f4d52e8da8034d64e75f2902dc1752e70c1802e887f73cd2d9cb03f59b0f
  support: supports
  summary: The AF_RS11105 protein links to 1M5H. Its functional annotation uses the
    reverse direction. Earlier N-terminal conflicts differ from the three discrepancies
    with the structural model.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: tested-ftr-model
  kind: database
  reference: DOI:10.2210/pdb1m5h/pdb
  locator: 1M5H assembly generators, polymers and sequence differences.
  snapshot_sha256: 2b41891b9624266d11e5ce285fd952bef5c2df1a66773dfdf1923e1656161367
  support: supports
  summary: The two deposited tetramers have Asp115, Gln129 and Ala239 in place of
    Phe, Glu and Glu in O28076. An active recombinant preparation and this structural
    sequence are separate observations.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: alternative-ftr
  kind: database
  reference: UniProtKB:O28206
  locator: Reviewed AF_2073 entry, name, family, gene and BioCyc links.
  snapshot_sha256: 14f53de787b52f6d2d3dc2d4da2d5475b85a3f37227616b6b91191ce9727f750
  support: supports
  summary: The product of AF_RS10430 is transferase-like. The entry assigns family
    membership without specifying catalytic activity. AF2207 measurements do not establish
    AF2073 turnover.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: alternative-link
  kind: database
  reference: MetaCyc:ENZRXN26TB-75
  locator: MetaCyc 22.5 enzyme and reaction fields.
  snapshot_sha256: f9c3aa7f31bd15e7bd7c360312c0fabc20733d96e5534b1b1ab4a08d57ee8229
  support: supports
  summary: The frame links AF_RS10430-MONOMER to formyl transfer without a direction
    or evidence tag. The graph now identifies this relationship as a prediction.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: deltah-hydrolysis
  kind: primary_source
  reference: PMID:3782039
  locator: Pages 1372–1376, Table 1, Figures 1–5 and effector comparisons.
  snapshot_sha256: feb9b099e639604e4578462a8b4bbc353d9438080b4dbeaa670842575771a0a6
  support: supports
  summary: ΔH hydrolysis, dimeric size and separation from Ftr were measured. The
    effect of magnesium depended on the substrate. The 10-formyl assay used a partially
    purified fraction. Free amethopterin left 74% of control activity.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: hydrolysis-frame
  kind: database
  reference: MetaCyc:ENZRXN-662
  locator: MetaCyc 22.5 enzyme, physiological direction and reaction.
  snapshot_sha256: db72c5d6f75ea5628d8dca9c49729b07cd400bcf39caf165cd5b926a7b43346e
  support: supports
  summary: The ΔH assignment consumes the methenyl derivative. The pathway layout
    selects dehydration. The AM1 and ΔH input and output edges describe hydrolysis
    only.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fulgidus-hydrolysis
  kind: primary_source
  reference: PMID:8481088
  locator: Indexed abstract on cyclohydrolase purification and salt effects.
  snapshot_sha256: 04f00122fa58a8ab9bda4f3e5cef213bd0d3c94e4c3158c5eb417dcaea133aeb
  support: supports
  summary: The authors purified the A. fulgidus enzyme. The thermal stability comparison
    cannot establish sodium-specific activation of the bacterial AM1 enzyme.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mch-reference
  kind: database
  reference: UniProtKB:O28344
  locator: AF_1935 entry, BioCyc links, function, subunit and sequence.
  snapshot_sha256: 50a806155be35e6a14074f746e0a8eaf2bbb104775fcd70df1aa5b1c71ba0c89
  support: supports
  summary: The reference sequence agrees with 4GVQ. The homodimer assignment differs
    from the trimeric structural models.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mch-comparison
  kind: primary_source
  reference: PMID:23013430
  locator: Indexed abstract, active-site variants and structures.
  snapshot_sha256: db6b0c727dbf4ef52b53b33a8a2806f2d99dc4d7985205e8f247bc48de71642b
  support: supports
  summary: The N5 formyl complex used E186Q. Activities of variants support a role
    of Glu186 and Arg183, without specifying the full proton transfer sequence.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mch-carrier
  kind: database
  reference: DOI:10.2210/pdb4gvq/pdb
  locator: 4GVQ trimer and N4M 401 in A and B.
  snapshot_sha256: 5567afc0c6fd4e367c07c5123544a6ebc363939d19efdc97cdfec67cc84fbd17
  support: supports
  summary: The reference sequence occurs with unformylated ligand. In each ligand
    only 23 heavy atoms have unit occupancy.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mch-unbound
  kind: database
  reference: DOI:10.2210/pdb4gvr/pdb
  locator: 4GVR polymers, assembly and modeled species.
  snapshot_sha256: 773a19e1f11da95f62c7511d94273a97ab23c6cee182b36326fdec077224a21e
  support: supports
  summary: The comparison without pterin contains E186Q in all three chains.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mch-substrate
  kind: database
  reference: DOI:10.2210/pdb4gvs/pdb
  locator: 4GVS sequence difference and F4M 401 in chain B, bonds, coordinates and
    occupancy.
  snapshot_sha256: cf6c8a325b73b0e893f56970570032b898f29f60860e4a1b9931f1b70790f638
  support: supports
  summary: The formyl oxygen lies near Ala95 and Arg183. Thirty ligand atoms have
    zero occupancy. This E186Q complex does not measure the wild-type dehydration
    rate.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mer-deltah-products
  kind: primary_source
  reference: PMID:2298726
  locator: Pages 1852–1857, Figures 1–4, Tables I–II and miniprint methods.
  snapshot_sha256: 5524d56996a0011fe7def1052d8f051d8e7c1e67b1ec10b0c4b324de8d73edf8
  support: supports
  summary: The ΔH yields of methyl-H4MPT tracked oxidation of one equivalent of F420H2.
    The extract assay starting at methenyl included a second F420 reaction. The purified
    enzyme gave about 35 kDa in both mass measurements.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mer-deltah-identity
  kind: database
  reference: UniProtKB:O27784
  locator: MTH_1752, sequence, function, conflict and BioCyc links.
  snapshot_sha256: a49fe30e12685d27fb7e18a90ce7d108c58396b03b9dae8e8523a08bc6ea07b9
  support: supports
  summary: The ΔH accession links the monomer and purification paper. The position
    313 conflict concerns a different historic sequence comparison.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mer-marburg-identity
  kind: database
  reference: UniProtKB:Q50744
  locator: MTBMA_c03270, sequence, X86477, conflict and subunit note.
  snapshot_sha256: d70bbda2fab859577167110a4f45d59a69cbe8158430aade1a598e9f65b02138
  support: supports
  summary: The Marburg accession cites the original probable tetramer determination.
    The chain differs from O27784 at positions 191, 196, 197, 213 and 247.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mer-translation
  kind: database
  reference: NCBIProtein:CAA60203.1
  locator: ENA X86477.1, source strain, reference 1, CDS 103..1068 and translation.
  snapshot_sha256: aebb0282308dbae0688547f96cc24a85bd391dfd2714193d234ba154f139d533
  support: supports
  summary: The strain is Marburg despite the historical species pointer. All 321 residues
    match Q50744. The comparison does not explain the different apparent masses.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mer-frame-count
  kind: database
  reference: MetaCyc:CPLX-641
  locator: MetaCyc 22.5 species, component, coefficient and comment.
  snapshot_sha256: 50ea751e8b7e2a0b5fd84658190fb24b50188f5078f1bbf3f13c250be6e5897a
  support: supports
  summary: The four copies refer to the species-level complex. The comment cites Marburg
    work. ENZRXN-701 cites the ΔH gene study. Treating the count as a prediction preserves
    that distinction.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtr-recovery
  kind: primary_source
  reference: PMID:7813469
  locator: Pages 801–807, assay methods, Tables 1–2 and Figures 4–5.
  snapshot_sha256: d1d8259ba96c1752cfa5e7a0af18e74c83ef8b97ab140ac20f6371f9a1be9a2a
  support: supports
  summary: Marburg enzyme depleted both inputs and yielded methyl-CoM and H4MPT in
    different amounts. Reverse methyl-H4MPT formation was small. Sodium stimulated
    the free methylcobalamin to CoM reaction. No transport ratio was measured.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtr-separation
  kind: primary_source
  reference: PMID:10338124
  locator: Pages 165–167, Figure 1 and Table 1 including footnote.
  snapshot_sha256: cb37451342967fb92346dbd30ffe312edb44e3a24e5cffd65c27a16e15adfd8a
  support: supports
  summary: The preparation containing all eight subunit types retained overall transfer.
    Separated MtrH and the A–G fraction retained complementary partial reactions with
    exogenous cobalamins. Neither alone showed the overall activity.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtr-edman
  kind: primary_source
  reference: PMID:7737157
  locator: Pages 641–642, Figure 2 and N-terminal data, and page 646, Table 1 and
    Discussion.
  snapshot_sha256: df61232246cddaa4ca6a4439fe6ee887579085bd5753e6c1e8e10ec65cc35c08
  support: supports
  summary: Three small bands correspond to F, B and G. Historical B and G lengths
    differ from deposited sequences. The sequence comparison does not localize an
    iron–sulfur cluster.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtr-sodium
  kind: primary_source
  reference: PMID:8001564
  locator: Pages 469–470, Figures 4–5 and Tables 1–2.
  snapshot_sha256: 962d62537ded2c5d4c7fb5bc595b98f7473faf310a308b9ec7602717214f50a1
  support: supports
  summary: The 23 kDa component retained label. Extraction identified methyl-factor
    III. Sodium increased overall Marburg transfer four- to fivefold. Potassium did
    not substitute. The control still contained sodium.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtr-transport
  kind: primary_source
  reference: PMID:8774736
  locator: Page 862, left column, Figure 3A–B results and temperature comparison.
  snapshot_sha256: 9aa1ab49c7868bc4e7302ee08352a0ba37d103e007d74c39c513f269ba973b62
  support: supports
  summary: The authors report 1.70 ± 0.25 sodium ions per CoM methylated at 21 °C
    and 0.7–0.8 per methyl-H4MPT at 37 °C for M. mazei proteoliposomes. They consider
    leakage or less effective coupling.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtra-isotope
  kind: primary_source
  reference: PMID:8898900
  locator: Pages 149–153, template, reconstitution, Figures 2–5 and correction in
    the Discussion.
  snapshot_sha256: dc59d0b78e035658e5c3ec12aaa975d5902487afd9c149f56e0a41471e798871
  support: supports
  summary: The soluble truncation used cobalamin. Isotope-sensitive EPR supported
    an axial histidine with Co(II) and revised the earlier base assignment. The authors
    lacked a functional assay for the construct.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtra-reconstitution
  kind: primary_source
  reference: PMID:9461302
  locator: Pages 784–786, Table 1, Figure 3 and Discussion.
  snapshot_sha256: b67d2ad1c2566a0a34a28f66c38a6a9a7cc0c3619fbbd1d09594041f459f4732
  support: supports
  summary: The three His84 substitutions prevented reconstitution. A construct retaining
    His84 as its only histidine retained the isotope response. This evidence concerns
    Co(II).
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtra-histidine
  kind: primary_source
  reference: PMID:9801157
  locator: Pages 401–402, sections 2–3, Edman check and Figure 2.
  snapshot_sha256: a12ceb3b83a21c8e10539c1edae6c66f536472940d1134fa79c2a9089b176518
  support: supports
  summary: The verified His35 substitution retained histidine-sensitive splitting.
    The study supports His84 in truncated reconstituted MtrA1.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtra-homologue
  kind: primary_source
  reference: PMID:27324530
  locator: Pages 3, 5 and 7, Figure 2 and Cobalamin incorporation.
  snapshot_sha256: 78f15e40f8f352330314605b45d3309050bb1b780f8d68d8c55bc339f720f3c3
  support: supports
  summary: The cytoplasmic Methanothermus protein binds a substitute corrinoid with
    His84. A neighboring molecule supplies an artificial contact. This is a distinct
    preparation.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtr-reconstruction
  kind: primary_source
  reference: PMID:38530900
  locator: Pages 2–9, Table 1, Figures 1–6 and Methods.
  snapshot_sha256: 1c7eff7c1a9ddc4d5d87c4ed4c7e6edb1376188c3ffc88eab0332585fa0b25f4
  support: supports
  summary: The Marburg reconstructions resolve a threefold membrane core without MtrH
    or the mobile corrinoid domain. Text and Figure 4B disagree on the position of
    a CoM contact. The proposed movements use models.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtr-supplement
  kind: primary_source
  reference: DOI:10.1073/pnas.2315568121
  locator: Supporting Figures S1–S4, S8, S11 and S13–S15 for the same PNAS article.
  snapshot_sha256: 5bc46aa721bb7f95fc195847d8f58df602e649a9c0402d0c980a4ef852de5523
  support: supports
  summary: The peptide table concerns M. wolfeii. The Marburg absorbance does not
    specify an exact cobalt state. The second ion density could be water. MtrH abundance
    relative to the core remains open.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtr-unliganded-core
  kind: database
  reference: DOI:10.2210/pdb8q3v/pdb
  locator: 8Q3V polymer entities 1–7, assembly, residue ranges and sodium positions
    in author chain E.
  snapshot_sha256: 2ac1885e4d44a57d058c81dab962381dc9814004ae2ac4b38f4f40ed433868ad
  support: supports
  summary: Three copies of the A–G core are present. MtrA contributes residues 178–238.
    The short B, F and G N-terminal comparisons agree with the earlier band assignments.
    The two modeled ions are distinct from an observed coupling ratio.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtr-bound-core
  kind: database
  reference: DOI:10.2210/pdb8q54/pdb
  locator: 8Q54 assembly and atom coordinates for CoM 303, MtrE residues 113 and 131,
    author chains E, e and U.
  snapshot_sha256: 18bf235083c95d69f40de585cac87b580d4ccb22de582b163d4c05d045af8fbb
  support: supports
  summary: Across both alternate positions in all three copies, the closest sulfonate
    oxygen to Arg113 nitrogen distance ranges from 2.37 to 3.30 Å. Gln131 nitrogens
    lie over 19 Å away. The deposited model supports the article text over the diagram.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: mtra-issuer
  kind: database
  reference: MetaCyc:MTRAMAUTO-MONOMER
  locator: MetaCyc 22.5 comment and cofactor pointer.
  snapshot_sha256: 0f2434ffd354beefa7ea465dcf9c234ff845e993ae6746229eadacd271ce3fe1
  support: supports
  summary: The monomer note names a C-terminal membrane anchor and the reduced corrinoid
    CPD-7162. The binding component and redox assignment require different evidence.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fixation-direction
  kind: database
  reference: MetaCyc:METHANOGENESIS-PWY
  locator: /ptools-xml/Pathway[@frameid='METHANOGENESIS-PWY']/*[30][self::reaction-layout]
  snapshot_sha256: 35e06e69cc42fe911cee1f6e33ddd950628d24bcb45a2807878099dd8dae43c8
  support: supports
  summary: Root reaction-layout for FORMYLMETHANOFURAN-DEHYDROGENASE-RXN selects R2L;
    full material terms are taken from its own Reaction original.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fmd-dye
  kind: primary_source
  reference: PMID:7813470
  locator: Pages 812–813, Materials, purification and activity assay, Results and
    Table 1. / Page 813, HPLC quantification, and p. 814, Figure 1, inset and Results.
    / Pages 814–816, Results on reversibility, Table 2, Figure 2B and Discussion.
  snapshot_sha256: e492e2cb15f8274c50ee1b9c20ce83275ce5268f4ad8eb2ec6b563523d8dddb5
  support: supports
  summary: The authors identify Marburg DSM 2133 and the molybdenum isoenzyme. The
    preparation oxidized reduced tetramethylviologen with CO2 and methanofuran. Omission
    of either substrate abolished dye oxidation. The reverse reaction reduced the
    dye with formylmethanofuran. After the methanofuran-dependent reduction of CO2,
    HPLC separated about 60 µM formylmethanofuran. Reduced tetramethylviologen fell
    from about 180 to 65 µM. These measurements support two dye equivalents oxidized
    per product. They do not count ferredoxin molecules. With formylmethanofuran,
    oxidized tetramethylviologen became partly reduced. Adding methanofuran shifted
    the dye back toward oxidation. The rate comparison used comparable concentrations,
    not limiting rates, and the physiological donor remained unknown.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fmd-titanium
  kind: primary_source
  reference: PMID:8147868
  locator: Indexed abstract, cytosolic fraction, omissions and electron donor.
  snapshot_sha256: e24dcf4a8f70d199b136fe1bccfb398a499e7b07c56edab4b53b88fcd126a456
  support: supports
  summary: A Marburg preparation enriched 30-fold formed formylmethanofuran from methanofuran
    and CO2 using titanium(III) citrate. The authors report dependence on all three
    components and copurification with a hydrogenase. This comparison used a chemical
    reductant.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fmd-energetics
  kind: primary_source
  reference: PMID:12492476
  locator: Indexed abstract, cellular concentration ratios and estimated free-energy
    changes.
  snapshot_sha256: 61d2f42b6f83c39adf4edfac2816b9ecffe58bdd247e94cd6829405e6116e504
  support: supports
  summary: The authors estimated positive free-energy changes of 10–35 kJ/mol for
    formylmethanofuran synthesis in M. thermautotrophicus. Their estimate of two to
    four inward sodium ions follows from comparison with the motive force. It is neither
    a transport measurement nor the sodium coefficient of Mtr.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mvhb-turnover
  kind: primary_source
  reference: PMID:38468562
  locator: Pages 2452 and 2454–2456, H2-dependent ¹³CO2 reduction, Figure 7A–D and
    Conclusion. / Page 2452, assay background, pp. 2454–2455, Figure 7A–B and accompanying
    Results.
  snapshot_sha256: 73985f26917fb348a67c25e2347c7ca20e0830cbc9f5b72eeaccdaca7c389af9
  support: supports
  summary: The 1 MDa fraction incorporated carbon from ¹³CO2 into formylmethanofuran
    under H2 with the CoM–CoB heterodisulfide and no external free ferredoxin. Incorporation
    was faster than in the 0.5 MDa fraction. The authors proposed an internal relay
    through MvhB. The methanofuran stock already contained about 10% formylmethanofuran.
    The total formylated pool fell without heterodisulfide and changed little with
    it. In the complete assay the isotopologue distribution shifted markedly by 120
    seconds. This detects turnover despite concurrent loss.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mvhb-fractions
  kind: primary_source
  reference: PMID:38468562
  locator: Pages 2452–2454, Figures 3–5, Table 1, and p. 2456, Materials.
  snapshot_sha256: 73985f26917fb348a67c25e2347c7ca20e0830cbc9f5b72eeaccdaca7c389af9
  support: supports
  summary: Mass spectrometry detected MvhB in the 1, 0.5 and 0.2 MDa fractions. The
    1 MDa fraction contained HdrA and both FmdB and FwdB. The earlier text describes
    twelve [4Fe-4S] clusters in MvhB. The abundance measurements do not resolve site
    composition or the active isoenzyme.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hdr-partner
  kind: primary_source
  reference: PMID:21262829
  locator: PMC3041090, Results, opening assay paragraph, Energetic Coupling and Figure
    2A–B. Organism in Materials and Methods. / PMC3041090, Results, Stoichiometry
    of Coupling and Figure 3A–B.
  snapshot_sha256: 9d13180d032124d9f05a0eda526bb8a65dd5669cc907eb6b4612ba12aa4e7bdb
  support: supports
  summary: Marburg MvhADG/HdrABC coupled H2 oxidation and heterodisulfide reduction
    to reduction of a two-cluster Clostridium pasteurianum ferredoxin. The coupled
    comparison approached complete reduction versus 55% in the separate hydrogenase
    control. The readout was ferredoxin absorbance. The authors estimated one two-electron
    assay ferredoxin reduced per heterodisulfide supplied. The limitations of thiol
    quantification left the exact ratio uncertain. Fmd was outside that coupling assay.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hdr-mvhb
  kind: primary_source
  reference: PMID:21262829
  locator: PMC3041090, Results, Purification of the MvhADG/HdrABC Complex, final paragraph.
  snapshot_sha256: 9d13180d032124d9f05a0eda526bb8a65dd5669cc907eb6b4612ba12aa4e7bdb
  support: supports
  summary: The authors identified the six subunits by mass spectrometry and detected
    MvhB in some preparations. The text describes twelve four-iron clusters. The identification
    did not determine the composition of individual sites.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fmd-composite
  kind: primary_source
  reference: PMID:42748252
  locator: PMC13580544, Results, first paragraph and Figure 1A–C. Materials and Methods,
    organism and model building. Data availability, 9SW6. / PMC13580544, Figures 1C,
    2B–C and 3 and Results on the tetrameric Fmd subcomplex.
  snapshot_sha256: 8146dd0d59b919a4b5d6b3dd140eeaa2e4ab159b99f0aeca0fbb2f2ad7c42d56
  support: supports
  summary: The DSM 2133 preparation contained both Fmd isoenzymes. The authors combined
    focused maps in a twofold symmetric model with two Mvh–Hdr modules and four Fmd
    units. Two of the four FmdF chains connect to HdrA through MvhB. The reconstruction
    shows the Fmd tetramer with a network of iron–sulfur clusters, guanylyl pterin
    cofactors and dinuclear zinc sites. The paper uses Fmd collectively for the molybdenum
    and tungsten forms. Its comparison with M. wolfeii concerns another organism.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mvhb-path
  kind: primary_source
  reference: PMID:42748252
  locator: PMC13580544, Figures 7C–G and 8A, with the discussion of possible electron
    paths. / PMC13580544, Polyferredoxin MvhB and proposed electron pathways, Figure
    7A–B.
  snapshot_sha256: 8146dd0d59b919a4b5d6b3dd140eeaa2e4ab159b99f0aeca0fbb2f2ad7c42d56
  support: supports
  summary: The authors place MB1 next to HdrA and MB6 next to FmdF and report 9.8
    Å for both contacts. They propose a direct path involving four MvhB sites. They
    leave possible partners for the other branches open. The authors assign eleven
    [4Fe-4S] sites and one [3Fe-4S] site per MvhB. The three-iron site is MB12 in
    domain Fd5. The site contains Ile288 in place of a cysteine in the usual binding
    motif.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mvhb-model
  kind: primary_source
  reference: DOI:10.2210/pdb9sw6/pdb
  locator: PDBx/mmCIF, entity_poly, entity_src_nat, struct_ref_seq row 16, atom_site
    and assembly 1. Author chain G is label asym P. / atom_site, Fe pairs for SF4
    in G versus A and H, using pdbx_struct_oper_list 1 and 2. Distances from Cartesian
    coordinates in the composite model. / atom_site, G, SF4 503, 501, 508 and 507.
    Closest pair of cluster atoms at each successive interface.
  snapshot_sha256: 45289b0db224997d5d86c411ce0dbbd0d160cc7c95de5eef5b20001dc089953e
  support: supports
  summary: The sequence of G matches all 412 positions of P60232. Only 393 positions
    have modeled Cα atoms. Assembly operations 1 and 2 generate two copies. The organism
    field specifies species 145263. The accompanying paper identifies DSM 2133. The
    closest Fe pairs are G503 FE1 to A707 FE4 at 9.74 Å and G507 FE1 to H402 FE3 at
    9.78 Å. For the latter clusters the shortest distance including sulfide is 9.45
    Å. The ligand numbers are distinct from the cluster labels in Figure 7. For the
    four MvhB sites in order from the HdrA side to the FmdF side, the shortest intervening
    distances are 9.30, 9.65 and 9.24 Å. These distances describe possible connectivity.
    The model does not measure the electron-transfer rates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mvhb-site-composition
  kind: primary_source
  reference: DOI:10.2210/pdb9sw6/pdb
  locator: atom_site, auth_asym_id G, SF4 501–511. Count distinct auth_seq_id and
    atom names. Check Fe to Cys SG distances within 3 Å. / atom_site, auth_asym_id
    G, F3S 512, iron and sulfide atom rows and Cys SG neighbors.
  snapshot_sha256: 45289b0db224997d5d86c411ce0dbbd0d160cc7c95de5eef5b20001dc089953e
  support: supports
  summary: Each of the eleven SF4 groups contains four iron and four sulfide atoms
    at unit modeled occupancy. Four cysteine sulfur atoms lie within 3 Å of iron in
    each cluster. The count is per MvhB chain. Occupancies in the model do not measure
    the solution population. F3S 512 has three iron and four sulfide atoms with occupancy
    1.00. The nearest cysteine sulfur atoms to the three irons are from residues 285,
    291 and 404, each 2.32 Å away. The number 512 identifies a modeled ligand.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mvhb-entry
  kind: authority
  reference: UniProtKB:P60232
  locator: UniProtKB 2026_04, entry 98. Organism, genes, sequence and PDB reference
    9SW6. / Entry 98, COFACTOR, note and evidence code.
  snapshot_sha256: c781a99ffa5df7c56be9f46b293f7ef46b3d1979d7bec0e96f93a1e29f2a1a05
  support: supports
  summary: Marburg locus MTBMA_c15160 encodes MvhB. P60232 links chain G in 9SW6 to
    positions 1–412. Ile288 lies in the region of the three-iron site in the model.
    The entry assigns 12 [4Fe-4S] clusters with ECO:0000305. This inference conflicts
    with the composition of site 512 in the linked model.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cubane-class
  kind: database
  reference: MetaCyc:CPD-7
  locator: /ptools-xml/Compound[@frameid="CPD-7"], class, parent, subclass and CML
    atom array.
  snapshot_sha256: b6ca32e6a37bcb2da163246463e07cf748cd1f5a63e62838fb37312a9b45f177
  support: supports
  summary: CPD-7 is the four-iron, four-sulfur cluster class under FeS-Centers. The
    source lists different oxidation levels as subclasses. The class does not choose
    between them.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: triiron-formula
  kind: authority
  reference: CHEBI:21137
  locator: ChEBI 255, entries.CHEBI:21137, rdfs:label, formula, hasRelatedSynonym
    and hasDbXref.
  snapshot_sha256: 02ade643cdb4f6b9726fe561b1aca11dc8a26add8f355e07b17fd3fd9201ddec
  support: supports
  summary: The Fe3S4 entry lists [3Fe-4S] cluster as a synonym and cross-references
    the PDB chemical component F3S. The selected entry specifies no net charge.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mgd-contact
  kind: primary_source
  reference: DOI:10.2210/pdb9sw6/pdb
  locator: atom_site, author chains J and j, MO 504 and MGD 502 and 503. Author chains
    I and i, ZN 601 and 602.
  snapshot_sha256: 45289b0db224997d5d86c411ce0dbbd0d160cc7c95de5eef5b20001dc089953e
  support: supports
  summary: On each of J and j the model places four sulfurs from two guanylyl pterin
    ligands 2.69–2.72 Å from molybdenum. Each of I and i has two zinc atoms. These
    are assignments in a Marburg composite model. The model does not identify the
    metal in every assayed molecule.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: formate-proposal
  kind: primary_source
  reference: PMID:27846502
  locator: Indexed abstract, M. wolfeii Fwd structures, catalytic sites and proposed
    transfer.
  snapshot_sha256: eb88856f4e599fe11ce190da6c40ad3c03320e4ae41343a3acd3bfa28f27fa60
  support: supports
  summary: The authors assign CO2 reduction to formate to the FwdB and FwdD site.
    They propose transfer through a 43 Å tunnel to FwdA, where formate combines with
    methanofuran. This is a structural interpretation of a tungsten complex from M.
    wolfeii.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: electrode-product
  kind: primary_source
  reference: PMID:37712590
  locator: Pages 2–4, source and metal analysis, Figure 2 and Table 2 with product
    assay. / Page 2, Figure 1A and discussion of the two sites. Page 3, discussion
    of substrate retention.
  snapshot_sha256: d0c7b5ec93eb08c11f42b889e0ca5b1201e75792a7c158f97a83a0c2894f9838
  support: supports
  summary: Molybdenum Fmd from Methermicoccus shengliensis produced measurable formate
    on an electrode in the absence of the formyl carrier. The reported efficiency
    exceeded 100% and the authors discuss uncertainty in the secondary assay. This
    result does not track formate in the intact two-step reaction. The 5T5M diagram
    depicts the tungsten enzyme of M. wolfeii with an internal formate route to the
    dinuclear site. The electrochemical measurements use a separate molybdenum enzyme
    from Methermicoccus shengliensis. The authors describe sequestration of formate
    as a proposal.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: carbamate-proposal
  kind: database
  reference: MetaCyc:Methanofurans
  locator: /ptools-xml/Compound[@frameid="Methanofurans"]/comment, first paragraph
    and list of derivatives.
  snapshot_sha256: 54e31c8282e1e271f2b1710200b683a855fd59e1913d21832d36bd40d8b12fa8
  support: supports
  summary: The class includes different methanofurans. Its comment proposes formation
    of N-carboxymethanofuran before reduction. This ordering differs from the two-site
    interpretation of the M. wolfeii structure. Neither intermediate appears in the
    net equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: formate-identity
  kind: authority
  reference: CHEBI:15740
  locator: ChEBI 255, entries.CHEBI:15740, rdfs:label, chemrof:generalized_empirical_formula,
    charge and inchi_key_string.
  snapshot_sha256: 02ade643cdb4f6b9726fe561b1aca11dc8a26add8f355e07b17fd3fd9201ddec
  support: supports
  summary: Formate has formula CHO2, net charge −1 and key BDAGIHXWWSANSR-UHFFFAOYSA-M.
    The anion defines the intermediate in the formal decomposition. Its assignment
    does not determine protonation within an enzyme channel.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fmd-equation
  kind: database
  reference: MetaCyc:FORMYLMETHANOFURAN-DEHYDROGENASE-RXN
  locator: /ptools-xml/Reaction[@frameid="FORMYLMETHANOFURAN-DEHYDROGENASE-RXN"],
    left, right and reaction-direction.
  snapshot_sha256: 07dd61e1019fe055a650c64e230f4df08cfdbe5716f3903658217537069aeee9
  support: supports
  summary: The reversible reaction has two oxidized ferredoxin terms, formylmethanofuran
    and water on the left. The right side has two reduced ferredoxin terms, methanofuran,
    CO2 and a proton. Only the ferredoxin terms carry coefficients of two.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ferredoxin-unit
  kind: database
  reference: MetaCyc:Reduced-ferredoxins
  locator: /ptools-xml/Protein[@frameid="Reduced-ferredoxins"]/comment, last two paragraphs.
  snapshot_sha256: 8a2567b37766a24b0cc8c184ba662fd6eea555322207753484744c6e6713ed71
  support: supports
  summary: The class note discusses proteins with one or more clusters. It treats
    one cluster as carrying one extra electron. It identifies the depicted [2Fe-2S]
    protein as an illustration. The coefficient in the reaction cannot specify a unique
    ferredoxin sequence.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: deltah-carbon-assay
  kind: primary_source
  reference: PMID:3124103
  locator: Page 61, Growth of Cells and Preparation of Cell Extracts, Methane Assay
    and Formylmethanofuran Assay. Page 62, Figure 2 and Results. / Pages 61–63, Figures
    1, 2 and 4, with the opening Results and Discussion.
  snapshot_sha256: da1372efcdd4bdb617a08bcdfb35af0dd0c20537db998a3d6b1abdbdeb7d3153
  support: supports
  summary: The authors identify strain ΔH. HPLC detected up to 18 nmol formylmethanofuran
    from 20 nmol methanofuran in a gel-filtered fraction with H2, CO2 and heterodisulfide.
    After about five minutes loss exceeded synthesis. The methane assay used a different
    preparation. The heterodisulfide stimulated CO2 reduction in extracts. The authors
    distinguished thiol production from continued stimulation. The effect in the gel-filtered
    fraction required methanofuran and CO2. The measurements do not assign a direct
    regulatory binding site or identify a particular ferredoxin.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: n5-reassessment
  kind: primary_source
  reference: PMID:1605834
  locator: Indexed abstract, purified M. barkeri enzymes and comparison by UV spectroscopy
    and HPLC. / Indexed abstract, last two sentences on alkaline hydrolysis and subsequent
    conversion.
  snapshot_sha256: 0a9df0a4672e1bf02e8cb6ad0f823712106a1e82346e4fbc10eba109f64665cf
  support: supports
  summary: The reassessment identifies N5-formyl-H4MPT as the product of both formyl
    transfer and methenyl hydrolysis. It explicitly disagrees with the N10 assignment.
    The abstract identifies the species without a strain designation. The authors
    report rapid conversion of the spontaneously formed N10 isomer to N5. They invoke
    this conversion to explain the earlier misassignment. The abstract gives no conversion
    rate for the separate ΔH inhibition mixture.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ms-hydrolysis
  kind: primary_source
  reference: PMID:2298699
  locator: Pages 564–565, organism, substrate source, Figure 1 and enzyme assays.
    Pages 567–569, Table 1 and Figures 2–3.
  snapshot_sha256: 4c87ded55610bd7c718dc214e3eb5fafe0cd7452a9885273a21571b831758f0c
  support: supports
  summary: The M. barkeri enzyme came from MS DSM 800. The comparison extract and
    pterin source were M. thermoautotrophicum ΔH. The authors measured disappearance
    of methenyl-H4MPT at 335 nm. The final MS fraction gave 470 U/mg. The assay carrier
    differs from the glutamate-bearing derivative in M. barkeri.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ms-product-comparison
  kind: primary_source
  reference: PMID:2298699
  locator: Pages 567–568, product identification, and p. 569, Figures 4A–D and 5A–D.
    / Page 567, spectral changes, and p. 570, Discussion, final paragraph and comparison
    with Figure 4C.
  snapshot_sha256: 4c87ded55610bd7c718dc214e3eb5fafe0cd7452a9885273a21571b831758f0c
  support: supports
  summary: Figures 5B and 5D show a 12.02-minute peak after enzymatic hydrolysis by
    the MS enzyme and in the alkaline comparison. Figure 5C shows an additional 14.94-minute
    peak in the ΔH extract. The authors inferred an N10 product for MS by comparison
    with spontaneous hydrolysis. The authors note spectral differences near 282 nm
    between the enzymatic and spontaneous reactions. The enzymatic spectrum increased
    there while the spontaneous control at pH 7.8 did not. Similar retention time
    alone could not settle the original product identity.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pterin-difference
  kind: primary_source
  reference: PMID:6698019
  locator: Pages 359–361 and 364, pterin sources, chromatography, glutamate measurement
    and structural interpretation. Figures 1–2 and Table 2.
  snapshot_sha256: 41098e0206ba0db1b6d439fd287afab83a51b1ece2d6f8f66d1bd60429feb76e
  support: supports
  summary: Sarcinapterin from M. barkeri MS yielded one glutamate per molecule. Methanopterin
    from ΔH lacked that substituent. The parent pterins had identical UV–visible spectra
    but different retention times, 11.5 and 12.2 min. This comparison is independent
    of the methyltransferase assays.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: h4mpt-check
  kind: database
  reference: MetaCyc:THMPT
  locator: /ptools-xml/Compound[@frameid="THMPT"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"]
    / /ptools-xml/Compound[@frameid="THMPT"], inchi, inchi-key and cml/molecule, formalCharge,
    formula, atomArray and bondArray.
  snapshot_sha256: a5dfd786e874ef35122448542293887bea7a0155e6c23d52db9b77ab6cefecc4
  support: supports
  summary: The unification link at child 19 on THMPT names CHEBI:58103. THMPT has
    formula C30H42N6O16P, charge -3 and InChIKey SCBIBGUJSMHIAI-LHIIQLEZSA-K. The
    pterin lacks the carbon substituent or bridge on the methylated or cyclized derivatives.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: h4mpt-anion
  kind: authority
  reference: CHEBI:58103
  locator: ChEBI release 255 selection, entries.CHEBI:58103, rdfs:label and chemrof
    generalized_empirical_formula, charge, inchi_string and inchi_key_string.
  snapshot_sha256: 194b276d1ab0f021d41c01d3ff94dc2c77daecab5277f96326e28b4e77f34b7c
  support: supports
  summary: The entry for 5,6,7,8-tetrahydromethanopterin(3-) gives formula C30H42N6O16P,
    charge -3 and key SCBIBGUJSMHIAI-LHIIQLEZSA-K. The full standard InChI matches
    THMPT.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: formyl-stereo
  kind: database
  reference: MetaCyc:FORMYL-THMPT
  locator: /ptools-xml/Compound[@frameid="FORMYL-THMPT"]/dblink[dblink-db="CHEBI"
    and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="FORMYL-THMPT"],
    inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray.
  snapshot_sha256: c1fd7da8a0c2a0616009f5a5846643970a1f925cf9413ec68abf8aa7cdedd07b
  support: supports
  summary: The unification link at child 16 on FORMYL-THMPT names CHEBI:17114. The
    linked structure differs from the native compound. FORMYL-THMPT has formula C31H42N6O17P,
    charge -3 and InChIKey RMPHWTMYCVTPKB-ZQPYBXQSSA-K. Carbon 12 is doubly bonded
    to oxygen 38 and singly bonded to nitrogen 37. That nitrogen has carbon neighbors
    22 and 23 in the pterin ring. The full InChI specifies the configuration at position
    22 in its stereo layer.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: formyl-neutral
  kind: authority
  reference: CHEBI:17114
  locator: ChEBI release 255 selection, entries.CHEBI:17114, rdfs:label and chemrof
    generalized_empirical_formula, charge, inchi_string and inchi_key_string.
  snapshot_sha256: 194b276d1ab0f021d41c01d3ff94dc2c77daecab5277f96326e28b4e77f34b7c
  support: supports
  summary: The linked N5-formyl entry has formula C31H45N6O17P and charge 0. Its standard
    InChI leaves position 22 unspecified. Both the protonation and the stereochemical
    detail differ from FORMYL-THMPT.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: formyl-anion
  kind: authority
  reference: CHEBI:58018
  locator: ChEBI release 255 selection, entries.CHEBI:58018, rdfs:label and chemrof
    generalized_empirical_formula, charge, inchi_string and inchi_key_string.
  snapshot_sha256: 194b276d1ab0f021d41c01d3ff94dc2c77daecab5277f96326e28b4e77f34b7c
  support: supports
  summary: The trianion has formula C31H42N6O17P and charge −3. Its standard InChI
    still contains 22? in the stereo layer. Its key RMPHWTMYCVTPKB-QZQIFXBMSA-K differs
    from that of the fully specified native form.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: formyl-isomer
  kind: database
  reference: MetaCyc:CPD-19570
  locator: /ptools-xml/Compound[@frameid="CPD-19570"], inchi, inchi-key and cml/molecule,
    formalCharge, formula, atomArray and bondArray.
  snapshot_sha256: 0555cb84440ea9b4e1295355020d2152d5322446357dba30b71858c91bd60fc2
  support: supports
  summary: CPD-19570 has formula C31H42N6O17P, charge -3 and InChIKey RMLJOXFKWZWZHU-CAFBYHECSA-K.
    The formyl carbon 12 is attached to nitrogen 37 with carbon neighbors 14 and 16.
    Its attachment differs from the ring site in FORMYL-THMPT despite identical formula
    and charge.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methenyl-check
  kind: database
  reference: MetaCyc:METHENYLTETRAHYDROMETHANOPTERIN
  locator: /ptools-xml/Compound[@frameid="METHENYLTETRAHYDROMETHANOPTERIN"]/dblink[dblink-db="CHEBI"
    and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="METHENYLTETRAHYDROMETHANOPTERIN"],
    inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray.
  snapshot_sha256: 690f3973a72251651ac100c6e3cbf806c74ed617dad2c153dd788d471c7fa5ea
  support: supports
  summary: The unification link at child 18 on METHENYLTETRAHYDROMETHANOPTERIN names
    CHEBI:58337. METHENYLTETRAHYDROMETHANOPTERIN has formula C31H41N6O16P, charge
    -2 and InChIKey RANKJVUGLXUXOL-CAFBYHECSA-L. The carbon bridge at atom 12 has
    a double bond to positively charged nitrogen 36 and a single bond to nitrogen
    37. The net charge differs by one from the methylene form.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methenyl-anion
  kind: authority
  reference: CHEBI:58337
  locator: ChEBI release 255 selection, entries.CHEBI:58337, rdfs:label and chemrof
    generalized_empirical_formula, charge, inchi_string and inchi_key_string.
  snapshot_sha256: 194b276d1ab0f021d41c01d3ff94dc2c77daecab5277f96326e28b4e77f34b7c
  support: supports
  summary: The entry for 5,10-(methanylylidene)tetrahydromethanopterin(2-) gives formula
    C31H41N6O16P, charge -2 and key RANKJVUGLXUXOL-CAFBYHECSA-L. The full standard
    InChI matches METHENYLTETRAHYDROMETHANOPTERIN.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methylene-check
  kind: database
  reference: MetaCyc:METHYLENETETRAHYDROMETHANOPTERIN
  locator: /ptools-xml/Compound[@frameid="METHYLENETETRAHYDROMETHANOPTERIN"]/dblink[dblink-db="CHEBI"
    and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="METHYLENETETRAHYDROMETHANOPTERIN"],
    inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray.
  snapshot_sha256: f24312d9748d62f24b184dc5674e5d9425e5e4c38c71ab99c5b3604d90a98584
  support: supports
  summary: The unification link at child 17 on METHYLENETETRAHYDROMETHANOPTERIN names
    CHEBI:57818. METHYLENETETRAHYDROMETHANOPTERIN has formula C31H42N6O16P, charge
    -3 and InChIKey GBMIGEWJAPFSQI-CAFBYHECSA-K. Both bonds between carbon 12 and
    nitrogens 36 and 37 are single. The methenyl form has a double bond to nitrogen
    36.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methylene-anion
  kind: authority
  reference: CHEBI:57818
  locator: ChEBI release 255 selection, entries.CHEBI:57818, rdfs:label and chemrof
    generalized_empirical_formula, charge, inchi_string and inchi_key_string.
  snapshot_sha256: 194b276d1ab0f021d41c01d3ff94dc2c77daecab5277f96326e28b4e77f34b7c
  support: supports
  summary: The entry for 5,10-methylenetetrahydromethanopterin(3-) gives formula C31H42N6O16P,
    charge -3 and key GBMIGEWJAPFSQI-CAFBYHECSA-K. The full standard InChI matches
    METHYLENETETRAHYDROMETHANOPTERIN.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methyl-check
  kind: database
  reference: MetaCyc:METHYL-THMPT
  locator: /ptools-xml/Compound[@frameid="METHYL-THMPT"]/dblink[dblink-db="CHEBI"
    and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="METHYL-THMPT"],
    inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray.
  snapshot_sha256: 274affee6c40f04b98d0528074234029dbd96e97b00159195e010126f0a558ea
  support: supports
  summary: The unification link at child 18 on METHYL-THMPT names CHEBI:58116. METHYL-THMPT
    has formula C31H44N6O16P, charge -3 and InChIKey SWBKYDXMQNCIAW-ZQPYBXQSSA-K.
    Atom 3 is a terminal methyl carbon on nitrogen 37. This nitrogen also bonds to
    carbons 22 and 23. The short SMILES omits the pterin structure.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methyl-anion
  kind: authority
  reference: CHEBI:58116
  locator: ChEBI release 255 selection, entries.CHEBI:58116, rdfs:label and chemrof
    generalized_empirical_formula, charge, inchi_string and inchi_key_string.
  snapshot_sha256: 194b276d1ab0f021d41c01d3ff94dc2c77daecab5277f96326e28b4e77f34b7c
  support: supports
  summary: The entry for 5-methyl-5,6,7,8-tetrahydromethanopterin(3-) gives formula
    C31H44N6O16P, charge -3 and key SWBKYDXMQNCIAW-ZQPYBXQSSA-K. The full standard
    InChI matches METHYL-THMPT.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methyl-com-check
  kind: database
  reference: MetaCyc:Me-CoM
  locator: /ptools-xml/Compound[@frameid="Me-CoM"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"]
    / /ptools-xml/Compound[@frameid="Me-CoM"], inchi, inchi-key and cml/molecule,
    formalCharge, formula, atomArray and bondArray.
  snapshot_sha256: ea699fb7a269ab90c74d234739fffcea5398f26d6b30efde89d9b11bebbe538c
  support: supports
  summary: The unification link at child 20 on Me-CoM names CHEBI:58286. Me-CoM has
    formula C3H7O3S2, charge -1 and InChIKey FGMRHOCVEPGURB-UHFFFAOYSA-M. The terminal
    methyl carbon 1 bonds to sulfur 7. The short SMILES alone does not identify the
    methyl acceptor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methyl-com-anion
  kind: authority
  reference: CHEBI:58286
  locator: ChEBI release 255 selection, entries.CHEBI:58286, rdfs:label and chemrof
    generalized_empirical_formula, charge, inchi_string and inchi_key_string.
  snapshot_sha256: 194b276d1ab0f021d41c01d3ff94dc2c77daecab5277f96326e28b4e77f34b7c
  support: supports
  summary: The entry for methyl-CoM(1-) gives formula C3H7O3S2, charge -1 and key
    FGMRHOCVEPGURB-UHFFFAOYSA-M. The full standard InChI matches Me-CoM.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: com-check
  kind: database
  reference: MetaCyc:CoM
  locator: /ptools-xml/Compound[@frameid="CoM"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"]
    / /ptools-xml/Compound[@frameid="CoM"], inchi, inchi-key and cml/molecule, formalCharge,
    formula, atomArray and bondArray.
  snapshot_sha256: 13ec2365981e3461517e98be66dd38f84df7b33ef92df55cf722535cb75428e8
  support: supports
  summary: The unification link at child 25 on CoM names CHEBI:58319. CoM has formula
    C2H5O3S2, charge -1 and InChIKey ZNEWHQLOPFWXOF-UHFFFAOYSA-M. The full structure
    contains an unmethylated thiol. The placeholder SMILES does not identify this
    group.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: com-anion
  kind: authority
  reference: CHEBI:58319
  locator: ChEBI release 255 selection, entries.CHEBI:58319, rdfs:label and chemrof
    generalized_empirical_formula, charge, inchi_string and inchi_key_string.
  snapshot_sha256: 194b276d1ab0f021d41c01d3ff94dc2c77daecab5277f96326e28b4e77f34b7c
  support: supports
  summary: The entry for coenzyme M(1-) gives formula C2H5O3S2, charge -1 and key
    ZNEWHQLOPFWXOF-UHFFFAOYSA-M. The full standard InChI matches CoM.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: am1-frame-version
  kind: database
  reference: MetaCyc:ENZRXN-4121
  locator: MetaCyc 27.0, ENZRXN-4121, enzyme, reaction, reaction-direction and evidence
  snapshot_sha256: 65c5d1c5ca396b9867bc27a5d944227a825cae52db8ba714137ca44842540868
  support: supports
  summary: CPLX-3321 is linked to 3.5.4.27-RXN with direction PHYSIOL-LEFT-TO-RIGHT.
    The entry cites PUB-10215859 with EV-EXP-IDA-PURIFIED-PROTEIN-NH. The selected
    pathway runs this reaction in the other direction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hydrolysis-frame-version
  kind: database
  reference: MetaCyc:ENZRXN-662
  locator: MetaCyc 27.0 according to /ptools-xml/metadata/PGDB/@version. MetaCyc 27.0,
    ENZRXN-662, enzyme, reaction, reaction-direction and evidence
  snapshot_sha256: db72c5d6f75ea5628d8dca9c49729b07cd400bcf39caf165cd5b926a7b43346e
  support: supports
  summary: CPLX-601 is linked to 3.5.4.27-RXN with direction PHYSIOL-LEFT-TO-RIGHT.
    The evidence code is EV-EXP. The physical assignment and activity measurements
    come from a separate inspection of the ΔH study. The predecessor locator for hydrolysis-frame
    misidentified this same snapshot as 22.5.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cyclization-stages
  kind: primary_source
  reference: PMID:3097011
  locator: Donnelly and Wolfe, p. 16656, Figure 5, arrows 1 and 2 and accompanying
    Results. Product assignment in Table I and Figures 2–4.
  snapshot_sha256: 364ca57a613ee0f851faa842f276814877acdca7b9c1c3f0e83dbf2ae2aeff1e
  support: supports
  summary: Formyltransferase first produced 5-formyl-H4MPT from formylmethanofuran
    and H4MPT. After that reaction finished, addition of purified cyclohydrolase increased
    absorbance at 335 nm as methenyl-H4MPT formed.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cyclization-chemistry
  kind: database
  reference: MetaCyc:3.5.4.27-RXN
  locator: /ptools-xml/Reaction[@frameid="3.5.4.27-RXN"], dblink for P51616 and O26867,
    left, right and reaction-direction. / /ptools-xml/Reaction[@frameid="3.5.4.27-RXN"],
    both left and both right occurrences.
  snapshot_sha256: bf3886cdb8aa440c33c9d1c65da0cae2308a45a2417882a5d1dd94a91697a181
  support: supports
  summary: The reversible reaction links P51616 and O26867 as RELATED-TO. These reaction
    links do not identify the subunits of a specific preparation. Water lies on the
    methenyl side and the proton on the formyl side. Hydrolysis consumes one methenyl
    species and water. It releases one formyl species and a proton. Using the native
    structures, both sides give C31H43N6O17P with charge −2. The pathway uses the
    reverse of this equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: marburg-peptide-assay
  kind: primary_source
  reference: PMID:8617278
  locator: Pages 294–295, organism, purification and Table 1. Pages 296–297, identification
    of mch, Figure 2 and EMBL accession. / Pages 294–295, carrier source, purification
    and determination of specific activity.
  snapshot_sha256: eb05ddf3ae6eccceaad74ff365528c48a7117bce169ea4ed1fa9110c8203f9ff
  support: supports
  summary: The paper identifies Marburg DSM 2133. It compares six internal peptides
    from the purified protein and an earlier N terminus with the coding sequence,
    deposited as X92082. Table 1 flags uncertain and unassigned residues. The authors
    infer removal of the initial methionine. The 900-fold enriched fraction gave 2900
    U/mg and one apparent 37 kDa band. The assay followed the decrease at 340 nm with
    methenyl-H4MPT. It measured hydrolysis. The experiment did not supply a rate for
    dehydration of the N5-formyl compound.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: marburg-expression
  kind: primary_source
  reference: PMID:8617278
  locator: Page 296, cloned gene comparison, p. 298, Table 2 and p. 299, Figure 5.
  snapshot_sha256: eb05ddf3ae6eccceaad74ff365528c48a7117bce169ea4ed1fa9110c8203f9ff
  support: supports
  summary: The expressed Marburg gene gave 30 U/mg in induced bacterial extract compared
    with less than 0.001 U/mg in host or vector controls and 2.9 U/mg in Marburg extract.
    Figure 5 shows a 37 kDa band. The heterologous readout is distinct from the purified
    native assay.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: marburg-mch-entry
  kind: authority
  reference: UniProtKB:P51616
  locator: Entry 121, organism, genes, reference 1, EMBL, sequence and FUNCTION. /
    Entry 121, sequence positions 1–320, compared without gaps with O26867 entry 135.
  snapshot_sha256: 15041d6194930dd0390c977482d5bfa19cb0c9b1ca0fbeecb4e3b0e80a2197ca
  support: supports
  summary: P51616 is the 320-residue Marburg mch product at MTBMA_c11690. The entry
    links X92082 to CAA63064.1 and assigns native sequence evidence to PMID 8617278.
    Its reversible annotation covers both directions. Table 1 peptide 1 matches residues
    85–96 and peptide 6 matches 275–282. Marburg Mch differs from the ΔH sequence
    at positions 6, 18, 25, 54, 118, 136, 138, 154, 162, 163, 274 and 302. The first
    and sixth internal peptides in Table 1 of PMID 8617278 match both entries.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: deltah-mch-entry
  kind: authority
  reference: UniProtKB:O26867
  locator: Entry 135, organism, genes, EMBL, reference 1, FUNCTION and evidence code.
    / Entry 135, sequence positions 1–320, compared without gaps with P51616 entry
    121.
  snapshot_sha256: 53d4fc46b2f8ccd932298a16b20298f483c72edc5541d6dcb791d944b525ba44
  support: supports
  summary: The ΔH mch sequence at MTH_773 links AE000666 to AAB85276.1. Its single
    cited paper reports genome sequencing. UniProtKB assigns reversible activity by
    similarity with ECO:0000250. No sequence measurement of the 1986 enzyme preparation
    is identified here. The two proteins match at 308 of 320 positions. ΔH has Leu6,
    Lys18, Lys25 and Arg274 where the Marburg entry has Ile, Gly, Ser and Lys. Similarity
    does not assign a historical sample to a strain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mch-subunit-link
  kind: database
  reference: MetaCyc:MCHMAUTO-MONOMER
  locator: /ptools-xml/Protein[@frameid="MCHMAUTO-MONOMER"], gene, species and dblink.
  snapshot_sha256: 5a225e5e15cbc050704ad1d222dd12283eb6b7c95e27e38afe60d30c386904ee
  support: supports
  summary: The protein points to G-353 and species TAX-145262. Its record provides
    no UniProtKB unification link to either of the two strain sequences.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: am1-protein-source
  kind: database
  reference: MetaCyc:MONOMER-4021
  locator: /ptools-xml/Protein[@frameid="MONOMER-4021"]/dblink[dblink-db="UNIPROT"
    and dblink-relationship="unification"]
  snapshot_sha256: 36e4dfd3f1ac5a99037798a410ab60b7b44aa3ddad0aeb4c0ecd491596f947df
  support: supports
  summary: The AM1 subunit carries a unification link to O85014. The same protein
    frame specifies G-3061 and TAX-272630.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: am1-protein-link
  kind: authority
  reference: UniProtKB:O85014
  locator: Entry 137, organism, genes, sequence, reference 3, BioCyc and SUBUNIT.
    / CATALYTIC ACTIVITY, reaction name, EC number and Rhea cross-reference.
  snapshot_sha256: 215a62406481f4a7e4621082738a8246d868a35ab110614beaf3bc9df2378c9c
  support: supports
  summary: AM1 mch at MexAM1_META1p1763 encodes a 323-residue subunit. Residues 1–15
    exactly match the measured orfZ N terminus in PMID 10215859. The entry identifies
    a homodimer and links back to MONOMER-4021. The EC 3.5.4.27 annotation links RHEA:19053.
    Hydrolysis consumes water with methenyl-H4MPT and yields N5-formyl-H4MPT and a
    proton. The equation does not supply a kinetic measurement or establish exact
    identity with every stereochemical detail of the native substrate.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: am1-carriers
  kind: primary_source
  reference: PMID:10215859
  locator: Page 476, Figure 1, Coenzymes and equation 1. Page 477, Results, last two
    paragraphs of the right column. / Page 477, Table 1 and Results, paragraph starting
    with the N-terminal determination. Page 478, Figure 3.
  snapshot_sha256: 66e39386a930a1ae55e50ae69feab2c757c37302bd92abe33846170fa314e69e
  support: supports
  summary: The standard substrate came from Marburg. The endogenous AM1 carrier lacks
    the hydroxyglutaryl phosphate part. The same protein gave 630 U/mg with the standard
    substrate and 1470 U/mg with the AM1 dephospho form. The authors distinguish these
    activities from their maximum velocities. The purified protein had a single 33
    kDa polypeptide. The N-terminal sequence MSSNTSAPSLNALAG agreed with the orfZ
    prediction. It distinguishes this protein from the separate folate activity.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: marburg-partial-mch
  kind: primary_source
  reference: PMID:2261993
  locator: Pages 226–227, source strains and section 2.3, through first lines of right
    column / Page 229, section 3.4, addition of cyclohydrolase to the Fusaro transferase
    product
  snapshot_sha256: 4d1bd646175d3a498d50fb41f54d8784d071fe42703f201dc83c5f98e7d33d29
  support: supports
  summary: The M. thermoautotrophicum cyclohydrolase fraction was enriched 3.5-fold
    to 5 U/mg and lacked detectable formyltransferase. The study lists Marburg as
    the strain. This fraction differs from the highly purified gift in the 1986 experiment.
    The added M. thermoautotrophicum enzyme shifted the Fusaro product spectrum to
    methenyl-H4MPT with maxima at 335 and 287 nm. Conversion was nearly complete at
    pH 6.2. The text calls the preparation purified. Section 2.3 specifies partial
    purification.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: deltah-mch-separation
  kind: primary_source
  reference: PMID:3782039
  locator: Pages 1373–1375, Table 1, Figures 1–4 and purification results / Pages
    1372–1373, Growth of cells and extract preparation, Enzyme assays and Table 1
    / Page 1372, Introduction, page 1374, equilibrium calculations and page 1376,
    Table 2 footnote
  snapshot_sha256: feb9b099e639604e4578462a8b4bbc353d9438080b4dbeaa670842575771a0a6
  support: supports
  summary: The formyltransferase and dehydrogenase peaks separated from cyclohydrolase
    in successive steps. Methylreductase component C still appeared in the affinity
    eluate. The homogeneous sample came after size exclusion. The authors identify
    the source as ΔH. They measured loss of methenyl-H4MPT absorbance at 335 nm. The
    last fraction yielded 130 U/mg and 128-fold enrichment. This procedure measures
    hydrolysis. The enzymatic hydrolysis forms 5-formyl-H4MPT. The slower spontaneous
    reaction forms the 10-formyl isomer. The authors used earlier extent data for
    the enzymatic branch. Table 2 gives equilibria for the two isomers, not new dehydration
    rates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: deltah-salt-comparison
  kind: primary_source
  reference: PMID:3782039
  locator: Page 1376, results immediately under Table 2 and Discussion, magnesium
    and potassium controls / Page 1376, results immediately under Table 2, and final
    full Discussion paragraph
  snapshot_sha256: feb9b099e639604e4578462a8b4bbc353d9438080b4dbeaa670842575771a0a6
  support: supports
  summary: With the natural substrate the two magnesium salts enhanced hydrolysis.
    Potassium acetate did not. Activity remained after adding EDTA. With the synthetic
    substrate derivative magnesium acetate left 63% activity. An obligatory ion requirement
    was unresolved. Manganese acetate left 36% of the control rate at 20 mM and 24%
    at 40 mM. Magnesium acetate increased activity with the same natural substrate.
    The authors leave the basis of manganese inhibition open.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hmd-bridge
  kind: database
  reference: MetaCyc:H2-METHYLENE-THMPT-DEHYDRO-RXN
  locator: /ptools-xml/Reaction[@frameid="H2-METHYLENE-THMPT-DEHYDRO-RXN"], direction,
    two left and two right occurrences.
  snapshot_sha256: 7cbdcf5cf751be19b6a0c37d6b4104b46efbbcf9812fdd68027f5bee24bae35c
  support: supports
  summary: The reversible reaction pairs the methenyl form and H2 with the methylene
    form and one proton. With the native pterins both sides give C31H43N6O16P and
    charge −2. The proton on the product side balances the change in bridge charge.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mer-hydron
  kind: database
  reference: MetaCyc:METHELENE-THMPT-OXI-RXN
  locator: /ptools-xml/Reaction[@frameid="METHELENE-THMPT-OXI-RXN"], direction, two
    right and two left occurrences.
  snapshot_sha256: dd2120662ae4bcdb2057705ace60e7c197af2a8104d03dfd61aef965a0957116
  support: supports
  summary: The selected reduction pairs the methylene carrier and reduced factor F420
    on the right with the methyl carrier and oxidized F420 on the left. Every coefficient
    is one. No standalone hydron appears in this frame. The carrier formulas do not
    define the glutamate chain length of F420.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mer-frame-version
  kind: database
  reference: MetaCyc:CPLX-641
  locator: MetaCyc 27.0 according to /ptools-xml/metadata/PGDB/@version. MetaCyc 27.0,
    CPLX-641, species, component and comment
  snapshot_sha256: 50ea751e8b7e2a0b5fd84658190fb24b50188f5078f1bbf3f13c250be6e5897a
  support: supports
  summary: TAX-145262 is the species frame. The component count is four. The comment
    cites the Marburg gene and purification papers PMID 7649177 and PMID 2379499.
    The citation scope differs from that of the activity. The predecessor locator
    for mer-frame-count misidentified this same snapshot as 22.5.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mer-catalysis-version
  kind: database
  reference: MetaCyc:ENZRXN-701
  locator: MetaCyc 27.0, ENZRXN-701, enzyme, reaction, reaction-direction, evidence
    and citation
  snapshot_sha256: fd636a13ca60640f5db777a6ad9b0f5a84ff60d934833efbccf627f40a369701
  support: supports
  summary: The entry associates CPLX-641 with reversible METHELENE-THMPT-OXI-RXN and
    cites PUB-8522533. The evidence field is EV-EXP. This record does not assign a
    subunit count to the purified ΔH preparation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mer-gene-version
  kind: database
  reference: MetaCyc:MERMAUTO-MONOMER
  locator: MetaCyc 27.0, MERMAUTO-MONOMER, gene, species and UniProt dblink
  snapshot_sha256: 787f2eea1ed35b21f8068558baa1bc84ef50005c5b1a6216b7ac50abebbdd5e0
  support: supports
  summary: The monomer links TAX-145262, G-356 and O27784. The cross-reference does
    not identify the oligomer assayed for the Marburg report.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: alternative-link-version
  kind: database
  reference: MetaCyc:ENZRXN26TB-75
  locator: MetaCyc 27.0 according to /ptools-xml/metadata/PGDB/@version. MetaCyc 27.0,
    ENZRXN26TB-75, enzyme and reaction
  snapshot_sha256: f9c3aa7f31bd15e7bd7c360312c0fabc20733d96e5534b1b1ab4a08d57ee8229
  support: supports
  summary: The association names AF_RS10430-MONOMER without a reaction-direction or
    evidence element. The link alone establishes neither physiological direction nor
    activity of an isolated chain. The predecessor locator for alternative-link misidentified
    this same snapshot as 22.5.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: alternative-subunit-version
  kind: database
  reference: MetaCyc:AF_RS10430-MONOMER
  locator: MetaCyc 27.0, AF_RS10430-MONOMER, species and dblink to UniProt
  snapshot_sha256: 70a57d5a308f8f3223c4ba7a9fa5779829541c2caf359604b4fa14364442d5b8
  support: supports
  summary: AF_RS10430-MONOMER links TAX-224325 to O28206. The corresponding reviewed
    entry links back to the same MetaCyc frame.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: transferase-link-version
  kind: database
  reference: MetaCyc:ENZRXN26TB-48
  locator: MetaCyc 27.0, ENZRXN26TB-48, enzyme and reaction
  snapshot_sha256: debbd2900505254a4ab8542d8e4f0c13ea1e7d7421e02547df872ab8f2c259d9
  support: supports
  summary: The association names AF_RS11105-MONOMER without a reaction-direction or
    evidence element. The link alone establishes neither physiological direction nor
    activity of an isolated chain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: transferase-subunit-version
  kind: database
  reference: MetaCyc:AF_RS11105-MONOMER
  locator: MetaCyc 27.0, AF_RS11105-MONOMER, species and dblink to UniProt
  snapshot_sha256: e5dbac70535d07eac4953026cfcce7b741dfccc9940555e452451277696ef2d3
  support: supports
  summary: AF_RS11105-MONOMER links TAX-224325 to O28076. The corresponding reviewed
    entry links back to the same MetaCyc frame.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cyclohydrolase-link-version
  kind: database
  reference: MetaCyc:ENZRXN26TB-96
  locator: MetaCyc 27.0, ENZRXN26TB-96, enzyme and reaction
  snapshot_sha256: ab682a0033e9a9eea1a93bc39c6caa2c449bb5681b96031e0dbdb53fb80152aa
  support: supports
  summary: The association names AF_RS09720-MONOMER without a reaction-direction or
    evidence element. The link alone establishes neither physiological direction nor
    activity of an isolated chain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cyclohydrolase-subunit-version
  kind: database
  reference: MetaCyc:AF_RS09720-MONOMER
  locator: MetaCyc 27.0, AF_RS09720-MONOMER, species and dblink to UniProt
  snapshot_sha256: 3060915a391869a2e6b9681e3fbaf8b3af4170d643ad6c5b2cb483110da7e114
  support: supports
  summary: AF_RS09720-MONOMER links TAX-224325 to O28344. The corresponding reviewed
    entry links back to the same MetaCyc frame.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fulgidus-mer-identity
  kind: database
  reference: MetaCyc:AF_RS05405-MONOMER
  locator: /ptools-xml/Protein[@frameid="AF_RS05405-MONOMER"], species, gene, comment
    and UNIPROT dblink. / /ptools-xml/Protein[@frameid="AF_RS05405-MONOMER"]/dblink[dblink-db="UNIPROT"
    and dblink-relationship="unification"]
  snapshot_sha256: 794b86ea8202570220d6c65e9731934a9bc3b139862d8b34159a8f0c8d36e1ec
  support: supports
  summary: The protein frame assigns AF_RS05405 to TAX-224325 and links O29196. The
    comment describes automated prediction by protein homology. The unification link
    to O29196 applies to AF_RS05405-MONOMER. It identifies a gene product independently
    of any presumed direction of methyl carrier conversion.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fulgidus-mer-activity
  kind: database
  reference: MetaCyc:ENZRXN26TB-273
  locator: /ptools-xml/Enzymatic-Reaction[@frameid="ENZRXN26TB-273"], enzyme, reaction
    and full element.
  snapshot_sha256: 999098da0f6cf78a95740f9fbd5b5254105150aa531503a5d48b4903527f06d6
  support: supports
  summary: The association lacks an evidence element and an assigned reaction direction.
    It does not specify a physiological role in CO2 reduction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fulgidus-mer-equation
  kind: authority
  reference: UniProtKB:O29196
  locator: Entry 129, protein existence, gene, reference 1 and BioCyc cross-reference.
    / Entry 129, FUNCTION and CATALYTIC ACTIVITY, HAMAP MF_01091.
  snapshot_sha256: b70f5a97fdbc07f6b59bda86027c1b603f79eaf950d554da08b0a965f748f3c0
  support: supports
  summary: AF_1066 in A. fulgidus DSM 4304 links back to AF_RS05405-MONOMER. The entry
    cites genome sequencing and infers protein existence from homology. The rule describes
    methyl-H4MPT oxidation. Its equation linked to RHEA:21144 specifies polymeric
    F420 and a proton on the methyl side. MetaCyc uses a carrier class and omits this
    proton. The annotation does not establish cellular direction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fulgidus-assembly
  kind: database
  reference: MetaCyc:CPLX26TB-9
  locator: /ptools-xml/Protein[@frameid="CPLX26TB-9"], species, common-name, evidence
    and components. / /ptools-xml/Protein[@frameid='CPLX26TB-9']/*[9][self::component]
    / /ptools-xml/Protein[@frameid='CPLX26TB-9']/*[8][self::component]
  snapshot_sha256: 21a336350d1c52fe78663d1e4a2b4def58118832303d9ac894b34279103ad2bf
  support: supports
  summary: The eight-component tungsten formylmethanofuran dehydrogenase assignment
    in TAX-224325 carries EV-COMP-AINF. The component list does not document a measured
    tungsten content or a purified assembly. Native CPLX26TB-9 component slot identifies
    AF_RS09685-MONOMER; coefficient unspecified. Native CPLX26TB-9 component slot
    identifies AF_RS08305-MONOMER; coefficient unspecified.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fulgidus-fmd-link
  kind: database
  reference: MetaCyc:ENZRXN26TB-100
  locator: /ptools-xml/Enzymatic-Reaction[@frameid="ENZRXN26TB-100"], enzyme, reaction
    and full element.
  snapshot_sha256: d5928e8ec8ebbf7a32190d367ab437316d8993be4638d8f7d20c7f588d765476
  support: supports
  summary: The association lacks an evidence element and an assigned reaction direction.
    It does not specify a physiological role in CO2 reduction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fulgidus-first-d
  kind: database
  reference: MetaCyc:AF_RS08305-MONOMER
  locator: /ptools-xml/Protein[@frameid="AF_RS08305-MONOMER"], gene, species, common-name
    and comment.
  snapshot_sha256: fc605efe47204cde29da7d8066c6f038f552ea1cf1989164fa43d0bfd8733cba
  support: supports
  summary: The TAX-224325 protein entry names AF_RS08305 and assigns tungsten formylmethanofuran
    dehydrogenase, subunit D by automated homology analysis. The annotation does not
    count chains in the complex.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fulgidus-second-d
  kind: database
  reference: MetaCyc:AF_RS09685-MONOMER
  locator: /ptools-xml/Protein[@frameid="AF_RS09685-MONOMER"], gene, species, common-name
    and comment.
  snapshot_sha256: 21c60e23a1cd21c55fda19f7e7af4ab231719d76a88c7ae7a3ab1810f4ae24e6
  support: supports
  summary: The TAX-224325 protein entry names AF_RS09685 and assigns tungsten formylmethanofuran
    dehydrogenase, subunit D by automated homology analysis. The annotation does not
    count chains in the complex.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtr-proposed-activity
  kind: database
  reference: MetaCyc:ENZRXN2065-393
  locator: /ptools-xml/Enzymatic-Reaction[@frameid="ENZRXN2065-393"], reaction-direction
    and evidence.
  snapshot_sha256: 519357250586d9535caa16812c592ea517b527b501a04cc775e75fbf27988083
  support: supports
  summary: The record gives PHYSIOL-LEFT-TO-RIGHT and EV-EXP-IPI with PUB-34145392.
    The paper tested related soluble proteins and proposed a role for membrane Mtr.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtr-proposed-complex
  kind: database
  reference: MetaCyc:CPLX2065-6
  locator: /ptools-xml/Protein[@frameid="CPLX2065-6"], evidence, species and components.
  snapshot_sha256: 89ea9c9284bae3127633813b505583159ca89d4fa758d29f1332843c6a923504
  support: supports
  summary: The TAX-660064 complex carries EV-COMP-AINF. The eight component frames
    begin with BP07_RS06315-MONOMER. The list does not include BP07_RS03240.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtrh-proposed-chain
  kind: database
  reference: MetaCyc:BP07_RS06315-MONOMER
  locator: /ptools-xml/Protein[@frameid="BP07_RS06315-MONOMER"], gene, comment and
    common-name.
  snapshot_sha256: d46e7cde2f43ec2a6cd4e10529d1649ba4f325a186f9fb31cc5ca29926172c7a
  support: supports
  summary: The protein assigned to MtrH is BP07_RS06315, annotated by protein homology.
    This is a different gene from the mtrH-like gene assigned to MtoA in the activity
    study.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtoa-comparison
  kind: primary_source
  reference: PMID:34145392
  locator: Pages 3554–3555, Enzyme activity assays. Pages 3559–3560, Figure 4, reaction
    C, legend and Results. / Pages 3560–3561, methoxydotrophy energy comparison and
    Figure 5A–B with legend.
  snapshot_sha256: f15d78d1ccca763d30f0ba74eb5f1867688623a4e6833c05373ff056811d008b
  support: supports
  summary: The enzyme tested was MtoA, BP07_RS03240. Tetrahydrofolate supported demethylation
    of MtoC. Coenzyme M did not substitute. The authors infer transfer to H4MPT in
    vivo and could not report a specific rate with that acceptor. This assay did not
    test the membrane Mtr complex. The Mtr arrows in M. shengliensis belong to a comparison
    of calculated energy yields and expression. The authors describe the methyl-H4MPT
    disproportionation scheme as hypothetical. The figure does not measure sodium
    movement or turnover by isolated Mtr.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtr-charge
  kind: database
  reference: MetaCyc:2.1.1.86-RXN
  locator: /ptools-xml/Reaction[@frameid="2.1.1.86-RXN"], all left and right occurrences,
    compartments and coefficients.
  snapshot_sha256: 5ccba94366d7b434b0ca8c0bf6a0dbfc7bccbaa5a377bc56af74ff048e3fd35a
  support: supports
  summary: The four organic species are assigned to CCO-IN. Their formulas total C33H49N6O19PS2
    with net charge −4 on each side. The reaction separately consumes two inside sodium
    ions and produces two outside. The molecular balance does not measure the transport
    ratio.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtr-topology
  kind: database
  reference: MetaCyc:CPLX-643
  locator: /ptools-xml/Protein[@frameid="CPLX-643"], species, location and comment
    on topology.
  snapshot_sha256: d3db4bbc5f7a75aff77bc50278c3ff24094e715a9333efc31f2daa541e7df78e
  support: supports
  summary: The complex is assigned to CCO-MEMBRANE. The note distinguishes membrane-spanning
    C, D and E from anchored A, B, F and G and a peripheral H without a membrane anchor.
    The location alone cannot place the soluble carrier pool of the previous reaction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: marburg-pellet
  kind: primary_source
  reference: PMID:1444718
  locator: Pages 209–210, source strains, donor preparation and radiochemical assay.
    / Pages 211–212, Localization and partial purification, results for M. thermoautotrophicum.
    Organism on p. 209.
  snapshot_sha256: d7525620350c501428c7dc0beaae6109042cb3358eec4ea49c7105ab428db422
  support: supports
  summary: The authors prepared labeled methyl-H4MPT from M. thermoautotrophicum H4MPT
    using an M. barkeri extract. They separated the labeled product methyl-CoM from
    labeled donor on an anion exchanger. The enzyme that made the reagent does not
    specify its carrier structure. Marburg DSM 2133 extract gave 140 mU/mg. The membrane
    pellet retained 75–80% of activity, most of which remained particle-associated
    after resuspension. Table 1 on p. 212 concerns methanol-grown M. barkeri. It does
    not supply the Marburg values.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: marburg-corrinoid-cycle
  kind: primary_source
  reference: PMID:1444718
  locator: Pages 212 and 214–215, Marburg membrane preparation, activation comparison,
    Table 2 and Figure 6.
  snapshot_sha256: d7525620350c501428c7dc0beaae6109042cb3358eec4ea49c7105ab428db422
  support: supports
  summary: The authors report activation of both Marburg and M. barkeri membrane preparations
    with ATP and titanium(III) in their test. Table 2 concerns a separate M. barkeri
    experiment with a methylated system. Figure 6 proposes a corrinoid cycle. It does
    not measure the oxidation state of every bound cofactor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mazei-donor
  kind: primary_source
  reference: PMID:41436738
  locator: Page 5, Figure 3F–G, caption and discussion of the modeled pterin.
  snapshot_sha256: 7ff9cb932739ba895cc13bba670c722bcbc3d31754b30ce6a3dccd3edd3f6e49
  support: supports
  summary: The M. mazei MtrH reconstruction lacks bound pterin. The authors used methylated
    tetrahydrofolate in a homologous structure to propose a pose. The figure labels
    H4MPT and the text discusses H4SPT. These alternatives were not resolved by observed
    ligand density.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mazei-ion-site
  kind: primary_source
  reference: PMID:41436738
  locator: Page 6, Figure 4C–D with legend, p. 7, MtrE pocket and comparison to the
    Marburg structure, and p. 9, Discussion.
  snapshot_sha256: 7ff9cb932739ba895cc13bba670c722bcbc3d31754b30ce6a3dccd3edd3f6e49
  support: supports
  summary: In M. mazei the authors assign sodium near Ser28, Glu60, Asp183 and three
    waters, and model a water at the proposed second ion position. A coordination
    site in one structure cannot determine the number of ions transported in a completed
    methyl transfer.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mazei-assembly
  kind: primary_source
  reference: PMID:41436738
  locator: Pages 2, 4–5 and 9, complex composition, Figures 2 and 3A–C and Strains
    and plasmids. Pages 11–12, cryo-EM processing.
  snapshot_sha256: 7ff9cb932739ba895cc13bba670c722bcbc3d31754b30ce6a3dccd3edd3f6e49
  support: supports
  summary: The M. mazei complex with tagged MtrE contains three A–G cores and three
    MtrH dimers. The authors place MtrH at MtrB. They used a C1 consensus and applied
    C3 symmetry to locally refined MtrH in the composite. This is a different species
    from the Marburg preparations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mazei-state
  kind: primary_source
  reference: PMID:41436738
  locator: Page 7, Figure 5A–B. Page 8, axial coordination of factor III, and p. 9,
    interpretation of the oxidation state. / Page 7, Figure 5C–D, p. 8, quantification
    of MtrI and p. 9, Discussion.
  snapshot_sha256: 7ff9cb932739ba895cc13bba670c722bcbc3d31754b30ce6a3dccd3edd3f6e49
  support: supports
  summary: The M. mazei structure places Cys40 of MtrI and His85 of MtrA 2.67 and
    2.68 Å from cobalt. The authors infer Co(III) in this state. This differs from
    the reduced state under discussion and from the reconstituted Co(II) truncation
    in Methanothermobacter. The MtrI to MtrA intensity ratio was higher after aerobic
    purification in both comparisons. The authors propose inhibition through the occupied
    cavity. They measured association by proteomics. This does not measure turnover
    inhibition or identify the oxygen-sensitive site in Marburg.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtra-issuer-version
  kind: database
  reference: MetaCyc:MTRAMAUTO-MONOMER
  locator: MetaCyc 27.0 according to /ptools-xml/metadata/PGDB/@version. /ptools-xml/Protein[@frameid="MTRAMAUTO-MONOMER"]/dblink[dblink-db="UNIPROT"
    and dblink-relationship="unification"] / /ptools-xml/Protein[@frameid='MTRAMAUTO-MONOMER']/comment
  snapshot_sha256: 0f2434ffd354beefa7ea465dcf9c234ff845e993ae6746229eadacd271ce3fe1
  support: supports
  summary: The G-334 protein in TAX-145262 unifies with O27227. This link identifies
    a sequence in ΔH. It does not apply the assay history of other strains to that
    sequence. The MtrA note links the cobamide-binding subunit directly to CPD-7162.
    That identifier specifies the hydroxybenzimidazolyl cob(I)amide. The predecessor
    locator for mtra-issuer misidentified this same snapshot as 22.5.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: deltah-mtra-sequence
  kind: authority
  reference: UniProtKB:O27227
  locator: Entry 146, organism, gene, sequence version 3, protein existence, reference
    1 and BioCyc link. / Entry 146, COFACTOR, residue 84, transmembrane helix and
    CATALYTIC ACTIVITY, HAMAP MF_01093.
  snapshot_sha256: 36704e16028feb0c62b65a28b356d4da7ec99f8ca7940f869336b18e7dfaa6ac
  support: supports
  summary: The 238-residue ΔH gene product MTH_1159 links back to MTRAMAUTO-MONOMER.
    Its sequence has Val39 and Val165, compared with Ile at both positions in Marburg
    P80184. Its protein existence is inferred from homology. Its one reference is
    the genome paper. The annotation assigns CHEBI:60494, His84, a transmembrane helix
    at 219–237 and a two-sodium equation linked to RHEA:53492. These assignments carry
    ECO:0000255. They do not directly measure ligation, occupancy or coupling in ΔH.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: marburg-mtra-sequence
  kind: authority
  reference: UniProtKB:P80184
  locator: Entry 140, organism, genes, references 3–5, EMBL and PDB links, sequence
    version 3. / Entry 140, COFACTOR, CATALYTIC ACTIVITY, transmembrane region and
    sequence. / Entry 140, sequence, mutagenesis annotations and cofactor binding
    feature.
  snapshot_sha256: 1fa4c6bf7c9f2739dcb91aeea3dcd5a33b1f2643819b5f8271b9dbbbb8cb624b
  support: supports
  summary: The Marburg protein at MTBMA_c15430 has protein-level evidence and links
    both 8Q3V and 8Q54. The entry associates residues 2–24 with PMID 8477726. X73123
    is listed without an annotated coding sequence. The current protein matches the
    deposited polymer in both structures. The cofactor annotation cites PMID 8477726
    and lists CHEBI:60494. The transmembrane helix at residues 219–237 is predicted.
    The complete Mtr equation includes two sodium ions on each side. That assignment
    cannot substitute for a measured transport ratio. The sequence has histidines
    at 35, 84 and 94 and glutamine at 95. Mutagenesis features citing PMID 9461302
    use 94 for the third histidine. The binding feature at 84 is an inference. The
    cofactor annotation does not itself determine axial ligation of Co(I).
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtra-first-polymer
  kind: primary_source
  reference: DOI:10.2210/pdb8q3v/pdb
  locator: 8Q3V mmCIF, entity_poly entity 1, struct_ref and atom_site, author chain
    A.
  snapshot_sha256: 2ac1885e4d44a57d058c81dab962381dc9814004ae2ac4b38f4f40ed433868ad
  support: supports
  summary: The 238-residue MtrA sequence maps to P80184 and matches its full sequence.
    Positions 39 and 165 differ from O27227. They lie outside the resolved 178–238
    segment of chain A. The sequence comparison uses the polymer declaration, independently
    of coordinate coverage.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtra-second-polymer
  kind: primary_source
  reference: DOI:10.2210/pdb8q54/pdb
  locator: 8Q54 mmCIF, entity_poly entity 1, struct_ref and atom_site, author chain
    A.
  snapshot_sha256: 18bf235083c95d69f40de585cac87b580d4ccb22de582b163d4c05d045af8fbb
  support: supports
  summary: The 238-residue MtrA sequence maps to P80184 and matches its full sequence.
    Positions 39 and 165 differ from O27227. They lie outside the resolved 178–238
    segment of chain A. The sequence comparison uses the polymer declaration, independently
    of coordinate coverage.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: corrinoid-native-charge
  kind: database
  reference: MetaCyc:CPD-7162
  locator: /ptools-xml/Compound[@frameid="CPD-7162"]/dblink[dblink-db="CHEBI" and
    dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="CPD-7162"],
    inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray.
  snapshot_sha256: 931ce928fb5f996de98209971f6bac47f3abbbe126b2662720a7bec30c046e51
  support: supports
  summary: The unification link at child 14 on CPD-7162 names CHEBI:17679. The linked
    structure differs from the native compound. CPD-7162 has formula C60H84CoN13O15P,
    charge -1 and InChIKey CZOAGDFHXVBGHF-NCVPRIERSA-L. The standard InChI includes
    the cobalt component and a protonation layer of −2. Its charge and key differ
    from those of the neutral ChEBI target. The connectivity and charge convention
    do not locate a ligand on the protein.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: corrinoid-neutral
  kind: authority
  reference: CHEBI:17679
  locator: ChEBI release 255 selection, entries.CHEBI:17679, rdfs:label and chemrof
    generalized_empirical_formula, charge, inchi_string and inchi_key_string.
  snapshot_sha256: 194b276d1ab0f021d41c01d3ff94dc2c77daecab5277f96326e28b4e77f34b7c
  support: supports
  summary: The linked neutral factor III entry has formula C60H85CoN13O15P, charge
    0 and key CZOAGDFHXVBGHF-NCVPRIERSA-M. Its protonation layer is −1. It cannot
    serve as the exact identifier for this anion.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: corrinoid-anion
  kind: authority
  reference: CHEBI:60494
  locator: ChEBI release 255 selection, entries.CHEBI:60494, rdfs:label and chemrof
    generalized_empirical_formula, charge, inchi_string and inchi_key_string.
  snapshot_sha256: 194b276d1ab0f021d41c01d3ff94dc2c77daecab5277f96326e28b4e77f34b7c
  support: supports
  summary: The entry for 5-hydroxybenzimidazolylcob(I)amide(1-) gives formula C60H84CoN13O15P,
    charge -1 and key CZOAGDFHXVBGHF-NCVPRIERSA-L. The full standard InChI matches
    CPD-7162. This identification follows the native structure independently of the
    neutral database link.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtra-numbering
  kind: primary_source
  reference: PMID:9461302
  locator: Pages 784–786, Table 1, Figure 3, Results and Figure 4.
  snapshot_sha256: b67d2ad1c2566a0a34a28f66c38a6a9a7cc0c3619fbbd1d09594041f459f4732
  support: supports
  summary: The authors call the third histidine His95 in the table and double-variant
    comparison. Their sequence alignment identifies His84 as conserved. The reported
    third-site number differs from the current 238-residue entry. The cobalt experiment
    used reconstituted truncated protein.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtra-readout
  kind: primary_source
  reference: PMID:9801157
  locator: Pages 401–402, Results, Edman comparison below Figure 1, and Figure 2.
  snapshot_sha256: a12ceb3b83a21c8e10539c1edae6c66f536472940d1134fa79c2a9089b176518
  support: supports
  summary: The two printed sequences show Ile at aligned position 39, matching Marburg
    P80184. Positions 2–40 agree with that sequence after accounting for the tested
    change at 35. The reference row starts with Val and the mutant row with a gap.
    The paper also calls the third histidine His95.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: marburg-band-tracer
  kind: primary_source
  reference: PMID:8001564
  locator: Pages 465 and 469, Table 1, Figure 4 and the two columns of the methylation
    results / Pages 469–470, Table 2, comparison with no additions and Discussion
  snapshot_sha256: 962d62537ded2c5d4c7fb5bc595b98f7473faf310a308b9ec7602717214f50a1
  support: supports
  summary: After labeled methyl-H4MPT and reductant the washed enzyme retained label
    in the 23 kDa band. HPLC identified labeled methyl-factor III after extraction.
    The donor omission gave hydroxo-factor III. These observations do not directly
    measure the reduced resting species. With HS-CoM less than 5% of the label remained
    on previously methylated enzyme and the authors detected labeled methyl-CoM by
    TLC. The no-addition control retained 85%. H4MPT instead yielded labeled methyl-H4MPT.
    The authors leave kinetic competence open.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mtr-structure-limit
  kind: primary_source
  reference: PMID:38530900
  locator: Pages 2–4, structure determination, Table 1 and Figure 1, and pages 8–9,
    Methods / Figures 1–2 on pages 4–5 and the description of the stalk
  snapshot_sha256: 1c7eff7c1a9ddc4d5d87c4ed4c7e6edb1376188c3ffc88eab0332585fa0b25f4
  support: supports
  summary: The M. marburgensis DSM 2133 maps without and with added CoM have reported
    resolutions of 2.08 and 2.39 Å. With C3 symmetry the resolved core has three copies
    each of MtrA’s anchor and MtrB through MtrG. The authors also studied M. wolfeii
    separately. MtrA, B, F and G each contribute a membrane-spanning helix to the
    central stalk. Cryo-EM resolves the C-terminal segment of MtrA. The corrinoid-binding
    region of MtrA and MtrH lack resolved density.
  accessed_at: '2026-12-20T06:47:42.800012Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The six reactions connect CO₂ reduction to methyl-CoM formation. The proposed
    formate route accounts for the first reaction. Marburg MvhB provides a possible
    electron path. The chemistry of N5-formyl-H₄MPT cyclization has support from staged
    assays. The identity of the donated enzyme and the cofactor assignments in intact
    ΔH Mtr remain open.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - native
  - fixation-direction
  - fmd-dye
  - fmd-titanium
  - fmd-energetics
  - mvhb-turnover
  - mvhb-fractions
  - hdr-partner
  - hdr-mvhb
  - fmd-composite
  - mvhb-path
  - mvhb-model
  - mvhb-site-composition
  - mvhb-entry
  - cubane-class
  - triiron-formula
  - mgd-contact
  - formate-proposal
  - electrode-product
  - carbamate-proposal
  - formate-identity
  - fmd-equation
  - ferredoxin-unit
  - deltah-carbon-assay
  - n5-reassessment
  - ms-hydrolysis
  - ms-product-comparison
  - pterin-difference
  - h4mpt-check
  - h4mpt-anion
  - formyl-stereo
  - formyl-neutral
  - formyl-anion
  - formyl-isomer
  - methenyl-check
  - methenyl-anion
  - methylene-check
  - methylene-anion
  - methyl-check
  - methyl-anion
  - methyl-com-check
  - methyl-com-anion
  - com-check
  - com-anion
  - am1-frame-version
  - hydrolysis-frame-version
  - cyclization-stages
  - cyclization-chemistry
  - marburg-peptide-assay
  - marburg-expression
  - marburg-mch-entry
  - deltah-mch-entry
  - mch-subunit-link
  - am1-protein-source
  - am1-protein-link
  - am1-carriers
  - marburg-partial-mch
  - deltah-mch-separation
  - deltah-salt-comparison
  - hmd-bridge
  - mer-hydron
  - mer-frame-version
  - mer-catalysis-version
  - mer-gene-version
  - alternative-link-version
  - alternative-subunit-version
  - transferase-link-version
  - transferase-subunit-version
  - cyclohydrolase-link-version
  - cyclohydrolase-subunit-version
  - fulgidus-mer-identity
  - fulgidus-mer-activity
  - fulgidus-mer-equation
  - fulgidus-assembly
  - fulgidus-fmd-link
  - fulgidus-first-d
  - fulgidus-second-d
  - mtr-proposed-activity
  - mtr-proposed-complex
  - mtrh-proposed-chain
  - mtoa-comparison
  - mtr-charge
  - mtr-topology
  - marburg-pellet
  - marburg-corrinoid-cycle
  - mazei-donor
  - mazei-ion-site
  - mazei-assembly
  - mazei-state
  - mtra-issuer-version
  - deltah-mtra-sequence
  - marburg-mtra-sequence
  - mtra-first-polymer
  - mtra-second-polymer
  - corrinoid-native-charge
  - corrinoid-neutral
  - corrinoid-anion
  - mtra-numbering
  - mtra-readout
  - marburg-band-tracer
  - mtr-structure-limit
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: A ΔH fraction accumulated formylmethanofuran. A Marburg fraction incorporated
    ¹³CO₂ while concurrent product loss limited net accumulation. The MvhB model has
    eleven four-iron clusters and one three-iron cluster. Marburg Mch peptides, expression
    and hydrolysis agree. The MS product reassessment favors N5. Methyl transfer to
    CoM tracks with Marburg membranes. The MtrA polymer sequence matches Marburg in
    both structures, with coordinates for its C-terminal anchor. The 131 archived
    MetaCyc XML files specify release 27.0. This corrects 37 evidence locators in
    the pathway and four release labels in the prior review. The predecessor remains
    unchanged. Six chemical unifications and three protein unifications agree with
    the issuers. CPD-7162 matches the factor III anion by full InChI. Its neutral
    cross-reference differs. Neither N5-formyl target preserves all stereochemical
    detail. AM1 and ΔH hydrolysis consume water and release a proton. The pathway
    selects the reverse.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - native
  - fixation-direction
  - fmd-dye
  - fmd-titanium
  - fmd-energetics
  - mvhb-turnover
  - mvhb-fractions
  - hdr-partner
  - hdr-mvhb
  - fmd-composite
  - mvhb-path
  - mvhb-model
  - mvhb-site-composition
  - mvhb-entry
  - cubane-class
  - triiron-formula
  - mgd-contact
  - formate-proposal
  - electrode-product
  - carbamate-proposal
  - formate-identity
  - fmd-equation
  - ferredoxin-unit
  - deltah-carbon-assay
  - n5-reassessment
  - ms-hydrolysis
  - ms-product-comparison
  - pterin-difference
  - h4mpt-check
  - h4mpt-anion
  - formyl-stereo
  - formyl-neutral
  - formyl-anion
  - formyl-isomer
  - methenyl-check
  - methenyl-anion
  - methylene-check
  - methylene-anion
  - methyl-check
  - methyl-anion
  - methyl-com-check
  - methyl-com-anion
  - com-check
  - com-anion
  - am1-frame-version
  - hydrolysis-frame-version
  - cyclization-stages
  - cyclization-chemistry
  - marburg-peptide-assay
  - marburg-expression
  - marburg-mch-entry
  - deltah-mch-entry
  - mch-subunit-link
  - am1-protein-source
  - am1-protein-link
  - am1-carriers
  - marburg-partial-mch
  - deltah-mch-separation
  - deltah-salt-comparison
  - hmd-bridge
  - mer-hydron
  - mer-frame-version
  - mer-catalysis-version
  - mer-gene-version
  - alternative-link-version
  - alternative-subunit-version
  - transferase-link-version
  - transferase-subunit-version
  - cyclohydrolase-link-version
  - cyclohydrolase-subunit-version
  - fulgidus-mer-identity
  - fulgidus-mer-activity
  - fulgidus-mer-equation
  - fulgidus-assembly
  - fulgidus-fmd-link
  - fulgidus-first-d
  - fulgidus-second-d
  - mtr-proposed-activity
  - mtr-proposed-complex
  - mtrh-proposed-chain
  - mtoa-comparison
  - mtr-charge
  - mtr-topology
  - marburg-pellet
  - marburg-corrinoid-cycle
  - mazei-donor
  - mazei-ion-site
  - mazei-assembly
  - mazei-state
  - mtra-issuer-version
  - deltah-mtra-sequence
  - marburg-mtra-sequence
  - mtra-first-polymer
  - mtra-second-polymer
  - corrinoid-native-charge
  - corrinoid-neutral
  - corrinoid-anion
  - mtra-numbering
  - mtra-readout
  - marburg-band-tracer
  - mtr-structure-limit
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Both major findings remain open. The M. barkeri product reassessment does
    not identify the donated cyclohydrolase. The ΔH MtrA sequence is distinct from
    the Marburg sequence. The M. mazei structure shows a different associated protein
    and cofactor state. A sodium site cannot determine the number of ions transported.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - native
  - fixation-direction
  - fmd-dye
  - fmd-titanium
  - fmd-energetics
  - mvhb-turnover
  - mvhb-fractions
  - hdr-partner
  - hdr-mvhb
  - fmd-composite
  - mvhb-path
  - mvhb-model
  - mvhb-site-composition
  - mvhb-entry
  - cubane-class
  - triiron-formula
  - mgd-contact
  - formate-proposal
  - electrode-product
  - carbamate-proposal
  - formate-identity
  - fmd-equation
  - ferredoxin-unit
  - deltah-carbon-assay
  - n5-reassessment
  - ms-hydrolysis
  - ms-product-comparison
  - pterin-difference
  - h4mpt-check
  - h4mpt-anion
  - formyl-stereo
  - formyl-neutral
  - formyl-anion
  - formyl-isomer
  - methenyl-check
  - methenyl-anion
  - methylene-check
  - methylene-anion
  - methyl-check
  - methyl-anion
  - methyl-com-check
  - methyl-com-anion
  - com-check
  - com-anion
  - am1-frame-version
  - hydrolysis-frame-version
  - cyclization-stages
  - cyclization-chemistry
  - marburg-peptide-assay
  - marburg-expression
  - marburg-mch-entry
  - deltah-mch-entry
  - mch-subunit-link
  - am1-protein-source
  - am1-protein-link
  - am1-carriers
  - marburg-partial-mch
  - deltah-mch-separation
  - deltah-salt-comparison
  - hmd-bridge
  - mer-hydron
  - mer-frame-version
  - mer-catalysis-version
  - mer-gene-version
  - alternative-link-version
  - alternative-subunit-version
  - transferase-link-version
  - transferase-subunit-version
  - cyclohydrolase-link-version
  - cyclohydrolase-subunit-version
  - fulgidus-mer-identity
  - fulgidus-mer-activity
  - fulgidus-mer-equation
  - fulgidus-assembly
  - fulgidus-fmd-link
  - fulgidus-first-d
  - fulgidus-second-d
  - mtr-proposed-activity
  - mtr-proposed-complex
  - mtrh-proposed-chain
  - mtoa-comparison
  - mtr-charge
  - mtr-topology
  - marburg-pellet
  - marburg-corrinoid-cycle
  - mazei-donor
  - mazei-ion-site
  - mazei-assembly
  - mazei-state
  - mtra-issuer-version
  - deltah-mtra-sequence
  - marburg-mtra-sequence
  - mtra-first-polymer
  - mtra-second-polymer
  - corrinoid-native-charge
  - corrinoid-neutral
  - corrinoid-anion
  - mtra-numbering
  - mtra-readout
  - marburg-band-tracer
  - mtr-structure-limit
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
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
  description: The 1986 donated cyclohydrolase supported dehydration. A separate,
    partially purified Marburg fraction converted the Fusaro transferase product.
    Marburg sequence and expression evidence identifies an enzyme tested for hydrolysis.
    The ΔH sequence is a candidate for a different historical preparation. The later
    M. barkeri reassessment supports the N5 product and explains the earlier N10 assignment.
    The 1985 figures, exact donated aliquot and reverse kinetics remain unresolved.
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
  - mechanistic_edges[id=native-ne042]
  - mechanistic_edges[id=native-ne060]
  - mechanistic_edges[id=native-ne121]
  - mechanistic_edges[id=ftr-to-mch]
  - mechanistic_edges[id=mch-to-hmd]
  - mechanistic_edges[id=native-ne002]
  - mechanistic_edges[id=native-ne022]
  - mechanistic_edges[id=native-ne025]
  - mechanistic_edges[id=native-ne026]
  - mechanistic_edges[id=native-ne048]
  - mechanistic_edges[id=native-ne059]
  - mechanistic_edges[id=native-ne075]
  - mechanistic_edges[id=am1-mch-methenyl]
  - mechanistic_edges[id=am1-mch-formyl]
  - mechanistic_edges[id=delta-h-mch-methenyl]
  - mechanistic_edges[id=delta-h-mch-formyl]
  - mechanistic_edges[id=delta-h-mch-methotrexate]
  - mechanistic_edges[id=fusaro-ftr]
  - mechanistic_edges[id=marburg-mch-hydrolysis]
  - mechanistic_edges[id=delta-h-mch-sequence]
  - mechanistic_edges[id=am1-mch-water]
  - mechanistic_edges[id=am1-mch-proton]
  - mechanistic_edges[id=delta-h-mch-water]
  - mechanistic_edges[id=delta-h-mch-proton]
  evidence_ids:
  - native
  - sequential-dehydration
  - carrier-sequence
  - am1-specificity
  - am1-ion-scope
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
  - source-bindings
  - formyl-pair
  - transferase-clone
  - fusaro-expression
  - fusaro-identity
  - fusaro-model
  - deltah-hydrolysis
  - hydrolysis-frame
  - fulgidus-hydrolysis
  - mch-reference
  - mch-comparison
  - mch-carrier
  - mch-unbound
  - mch-substrate
  - n5-reassessment
  - ms-hydrolysis
  - ms-product-comparison
  - pterin-difference
  - h4mpt-check
  - h4mpt-anion
  - formyl-stereo
  - formyl-neutral
  - formyl-anion
  - formyl-isomer
  - methenyl-check
  - methenyl-anion
  - am1-frame-version
  - hydrolysis-frame-version
  - cyclization-stages
  - cyclization-chemistry
  - marburg-peptide-assay
  - marburg-expression
  - marburg-mch-entry
  - deltah-mch-entry
  - mch-subunit-link
  - am1-protein-source
  - am1-protein-link
  - am1-carriers
  - marburg-partial-mch
  - deltah-mch-separation
  - deltah-salt-comparison
  - alternative-link-version
  - cyclohydrolase-link-version
  - cyclohydrolase-subunit-version
  normalization_reason: The direct Ftr-to-Mch experiment supports the indicated material
    connection. The AM1 hydrolysis data identify the opposite direction and a salt
    effect in a separate organism. They cannot identify the catalyst in the 1986 dehydration
    experiment.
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-factor-iii-redox-state
    finding_id: mch-direction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T005813Z-archaea-h2-carriers
    finding_id: mch-direction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T073148Z-archaeal-formyl-carriers-and-methyl-transfer
    finding_id: mch-direction
- finding_id: mtr-cofactor-strain
  issue_key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The FeS annotation is confined to the source activity and the exact ΔH cofactor
    and transport measurements remain unresolved
  description: The Marburg fractions support membrane-associated methyl transfer.
    The ΔH MtrA differs at two residues outside the resolved anchor. The native anion
    matches CHEBI:60494. His84 coordination was tested on reconstituted cob(II)alamin.
    The M. mazei MtrI complex contains a different modeled state. ENZRXN-702 lists
    an iron–sulfur cofactor while the complex note identifies cobamide alone. The
    intact ΔH assembly, cofactor occupancy, axial ligation, iron–sulfur site and ion
    ratio remain uncertain.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  field_paths:
  - mechanistic_edges[id=native-ne052]
  - mechanistic_edges[id=native-ne053]
  - mechanistic_edges[id=native-ne108]
  - mechanistic_edges[id=native-ne123]
  - mechanistic_edges[id=native-ne037]
  - mechanistic_edges[id=native-ne039]
  - mechanistic_edges[id=mer-to-mtr]
  - mechanistic_edges[id=native-ne036]
  - mechanistic_edges[id=native-ne038]
  - mechanistic_edges[id=native-ne040]
  - mechanistic_edges[id=native-ne041]
  - mechanistic_edges[id=native-ne078]
  - mechanistic_edges[id=native-ne079]
  - mechanistic_edges[id=native-ne080]
  - mechanistic_edges[id=native-ne081]
  - mechanistic_edges[id=native-ne082]
  - mechanistic_edges[id=native-ne083]
  - mechanistic_edges[id=native-ne084]
  - mechanistic_edges[id=native-ne085]
  - mechanistic_edges[id=native-ne086]
  - mechanistic_edges[id=native-ne110]
  - mechanistic_edges[id=native-ne118]
  - mechanistic_edges[id=mtr-a-anchor]
  - mechanistic_edges[id=mtr-a-reduced-factor-iii]
  - mechanistic_edges[id=mtr-activity-acceptor]
  - mechanistic_edges[id=mtr-activity-donor]
  - mechanistic_edges[id=mtr-activity-methyl-com]
  - mechanistic_edges[id=mtr-activity-h4mpt]
  - mechanistic_edges[id=marburg-mtr-sodium-stimulation]
  - mechanistic_edges[id=marburg-mtr-reaction-location]
  - mechanistic_edges[id=marburg-mtra-anchor]
  - mechanistic_edges[id=marburg-mtra-methyl-transfer]
  evidence_ids:
  - native
  - marburg-methyl-transfer
  - mer-reduction
  - carrier-sequence
  - activity-fes-slot
  - complex-prosthetic-group
  - marburg-elemental
  - marburg-recalculation
  - marburg-mechanism
  - deltah-coupled-product
  - deltah-mta-report
  - predecessor
  - source-bindings
  - mtr-recovery
  - mtr-separation
  - mtr-edman
  - mtr-sodium
  - mtr-transport
  - mtra-isotope
  - mtra-reconstitution
  - mtra-histidine
  - mtra-homologue
  - mtr-reconstruction
  - mtr-supplement
  - mtr-unliganded-core
  - mtr-bound-core
  - mtra-issuer
  - methyl-check
  - methyl-anion
  - methyl-com-check
  - methyl-com-anion
  - com-check
  - com-anion
  - mer-frame-version
  - mer-catalysis-version
  - mer-gene-version
  - mtr-proposed-activity
  - mtr-proposed-complex
  - mtrh-proposed-chain
  - mtoa-comparison
  - mtr-charge
  - mtr-topology
  - marburg-pellet
  - marburg-corrinoid-cycle
  - mazei-donor
  - mazei-ion-site
  - mazei-assembly
  - mazei-state
  - mtra-issuer-version
  - deltah-mtra-sequence
  - marburg-mtra-sequence
  - mtra-first-polymer
  - mtra-second-polymer
  - corrinoid-native-charge
  - corrinoid-neutral
  - corrinoid-anion
  - mtra-numbering
  - mtra-readout
  - marburg-band-tracer
  - mtr-structure-limit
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-factor-iii-redox-state
    finding_id: mtr-cofactor-strain
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T005813Z-archaea-h2-carriers
    finding_id: mtr-cofactor-strain
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T073148Z-archaeal-formyl-carriers-and-methyl-transfer
    finding_id: mtr-cofactor-strain
  disposition_reason: The labeled Marburg methyl donor and product support the transfer
    reaction. The assignment of cofactors to particular ΔH sites, their stoichiometry
    and coupled ion transport still require matched measurements.
actions:
- action_id: resolve-mch-direction
  description: Check the original 1985 figures against the extinction coefficient
    correction. Seek a sequence or explicit sample history for the donated Mch and
    a quantitative dehydration measurement. Distinguish it from the ΔH, MS, Marburg
    and AM1 hydrolysis studies and the partially purified Marburg fraction.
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
  description: Seek matched physical evidence for ΔH Mtr assembly, factor III redox
    and ligand states, iron–sulfur occupancy and transport per methyl transfer. Check
    sequence numbering against the constructs and keep MtrI-bound M. mazei distinct
    from the Marburg preparations.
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
- The earlier ΔH MTa review used the coauthor text and thesis figures for the 1992
  MTa study. The separate 1992 Hmd paper was inspected in the publisher PDF.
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
- The five links express consecutive chemistry. The Marburg studies use separate preparations,
  and the isotope experiment on Hmd traces hydrogen. None measures carbon flux through
  all six steps.
- The Hmd copy number is retained as a MetaCyc assertion. Historical interpretations
  and apparent masses differ, and the Mer comparison between Marburg and ΔH does not
  identify Hmd.
- NaCl omission changed both ions and the ionic strength. The AM1 assay establishes
  hydrolysis, with a separate heat-stability comparison using potassium phosphate.
- The 1990 Ftr sequence comparison covers the first 60 measured residues. The partially
  purified Marburg Mch and donated Mch were used in different studies. The Fusaro
  Ftr cloning paper, two early Archaeoglobus characterizations and the Mch variant
  paper are represented here by indexed abstracts.
- Apparent masses for Mer and Hmd remain preparation-specific. Historical assemblies
  and the full MtrH count lack matched structural evidence. AF2073 remains a predicted
  enzyme. Family membership alone cannot establish its catalytic activity.
- EPR of the reconstituted truncation, the cytoplasmic homologue and the Marburg models
  provide distinct evidence. The sodium rate effect, ion positions and M. mazei transport
  experiment cannot be combined into a ΔH ion count.
- The proposed formate route combines an indexed structural abstract for M. wolfeii
  and an independent electrode result for M. shengliensis. The net formula alone cannot
  distinguish this route from the carbamate proposal. Free-energy estimates and the
  titanium donor comparison are also limited to abstracts.
- The 2011 full article supersedes an abstract as the evidence snapshot. It tests
  Mvh–Hdr with bacterial ferredoxin. The later larger fraction contained both Fmd
  isoenzymes. The composite model revises the MvhB cluster assignment. Distances and
  modeled occupancies cannot measure rates or identify a sole physiological donor.
- Original page images document the MS assignment by coelution. The indexed abstract
  of the reassessment reports an unstable comparison isomer. It names the species
  without identifying a strain. It cannot specify the composition of the historical
  ΔH inhibitor mixture.
- The Mer equation lacks an explicit proton in MetaCyc. The Archaeoglobus protein
  annotation uses a polymeric F420 convention. The source does not locate the Mer
  product. Only Mtr assigns the four organic species to the inside. The five connections
  do not establish a complete compartment-resolved balance.
- The third histidine in the early reports is numbered 95. Both current MtrA sequences
  have His94 and Gln95. The printed sequence supports Marburg Ile39 but is not an
  exact full-length match. The native anchor alone cannot resolve positions 39 and
  165.
- The MtoA assay used BP07_RS03240 and a folate surrogate. The MtrH annotation concerns
  BP07_RS06315. The computational A. fulgidus dehydrogenase complex lists two subunit
  D loci. Their simultaneous presence is uncertain. Neither comparison establishes
  methanogenesis by A. fulgidus.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261219T073148Z-archaeal-formyl-carriers-and-methyl-transfer
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The formate model retains the issued net reaction and adds two inferred steps with
  ten local edges. The MvhB cluster counts concern the composite model. The MetaCyc
  release labels in the successor observations correct the version cited in four inherited
  locators.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
