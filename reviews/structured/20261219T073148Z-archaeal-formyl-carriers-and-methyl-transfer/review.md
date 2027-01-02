# Scientific successor review of methanogenesis from H2 and CO2

- Review: 20261219T073148Z-archaeal-formyl-carriers-and-methyl-transfer
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T07:31:45.629634Z
- Finished UTC: 2026-12-19T07:31:48.882215Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The six-step graph connects formylmethanofuran to methyl-CoM through successive pterin intermediates. A second transfer experiment supports cyclization. The graph distinguishes hydrolytic activities and effectors, strain-specific Mer measurements and Marburg methyl transfer. The historical Mch preparation and ΔH Mtr assignments remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 16c4936cc660b8a73ff50c57e94fb97a8208c56c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METHANOGENESIS-PWY | data/pathways/methanogenesis-from-h2-and-co2.yaml | maintained | methanogenesis from H2 and CO2 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/kgx | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:METHANOGENESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:METHANOGENESIS-PWY | 8448 passed, 3 skipped, 22 warnings in 7490.28s (2:04:50) |
| git diff --check | passed | True | MetaCyc:METHANOGENESIS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The six-step graph connects formylmethanofuran to methyl-CoM through successive pterin intermediates. A second transfer experiment supports cyclization. The graph distinguishes hydrolytic activities and effectors, strain-specific Mer measurements and Marburg methyl transfer. The historical Mch preparation and ΔH Mtr assignments remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

Fusaro Ftr supplied the substrate for a Marburg cyclohydrolase fraction. Product measurements constrain F420 use by Mer and identify both products of Mtr. MtrH and the A–G fraction retained complementary partial activities. Cloning, enzyme purification, activity measurements and coordinate comparisons address distinct claims. The expression methods distinguish AF2207 from AF2073. Sequence comparisons distinguish ΔH Mer from Marburg Mer. Deposited coordinates resolve the residue label discrepancy for CoM. The main PNAS paper and its supplement are one study.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:METHANOGENESIS-PWY.

Retain both major findings. The exact provenance of the donated 1986 Mch remains uncertain. The models lack a resolved complete MtrA and MtrH assembly. Co(II) evidence does not establish Co(I) ligation or occupancy in ΔH.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### mch-direction: Match purified Mch dehydration to the exact native activity and preparation

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mch-direction.

The 1986 sequential assay shows dehydration by donated Mch. A later Marburg fraction also converted the 5-formyl product of Fusaro Ftr. The second fraction was only partially purified. Neither the ΔH transferase sequence nor a separate variant structure identifies the earlier Mch sample. The ΔH and AM1 activities specify hydrolysis. The original 1985 figures, the exact donated preparation and its reverse kinetics remain unresolved.

### mtr-cofactor-strain: The FeS annotation is confined to the source activity and the exact ΔH cofactor and transport measurements remain unresolved

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain.

Marburg preparations support overall transfer and two partial reactions with exogenous corrinoids. Truncated MtrA1 supports His84 ligation of Co(II). The Marburg maps resolve three A–G cores with part of A, and leave H unresolved. ENZRXN-702 lists an iron–sulfur cofactor while the complex note identifies cobamide alone. The exact ΔH assembly, iron–sulfur assignment, reduced corrinoid state, occupancy and transport ratio remain uncertain.

Disposition: The labeled Marburg methyl donor and product support the transfer reaction. The assignment of cofactors to particular ΔH sites, their stoichiometry and coupled ion transport still require matched measurements.

## Recommended Actions And Acceptance Checks

### resolve-mch-direction

Check the original 1985 figures in light of the later extinction coefficient correction. Seek a batch or sequence link for the 1986 Mch gift and quantitative dehydration kinetics. Keep the distinct Marburg fraction, the AM1 salt comparison and ΔH hydrolysis effects separate.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-mtr-cofactor-strain

Seek matched ΔH evidence for the intact assembly, individual cofactor sites and redox states, and sodium transport per methyl transfer. Check the conflicting iron–sulfur annotations against physical measurements. Preserve the partial nature of the Marburg structures and the species of the proteoliposome experiment.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/methanogenesis-from-h2-and-co2.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 142 top-level edges and 192 references. Fusaro Ftr supplied the substrate for a Marburg cyclohydrolase fraction. Product measurements constrain F420 use by Mer and identify both products of Mtr. MtrH and the A–G fraction retained complementary partial activities. |
| predecessor | reviews/structured/20261217T005813Z-archaea-h2-carriers/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain both major findings. The exact provenance of the donated 1986 Mch remains uncertain. The models lack a resolved complete MtrA and MtrH assembly. Co(II) evidence does not establish Co(I) ligation or occupancy in ΔH. |
| projection | Final generated record page and KGX export for MetaCyc:METHANOGENESIS-PWY; .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/archaea-and-biotin-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Fusaro Ftr supplied the substrate for a Marburg cyclohydrolase fraction. Product measurements constrain F420 use by Mer and identify both products of Mtr. MtrH and the A–G fraction retained complementary partial activities. |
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
- The second cyclization assay used a partially purified Marburg fraction. Its provenance is separate from the earlier gift. The methyltransferase core does not settle intact stoichiometry or the ΔH ion count.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T073148Z-archaeal-formyl-carriers-and-methyl-transfer
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of methanogenesis from H2 and CO2
started_at: '2026-12-19T07:31:45.629634Z'
finished_at: '2026-12-19T07:31:48.882215Z'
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
summary: The six-step graph connects formylmethanofuran to methyl-CoM through successive
  pterin intermediates. A second transfer experiment supports cyclization. The graph
  distinguishes hydrolytic activities and effectors, strain-specific Mer measurements
  and Marburg methyl transfer. The historical Mch preparation and ΔH Mtr assignments
  remain open.
source:
  git_revision: 16c4936cc660b8a73ff50c57e94fb97a8208c56c
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9ebf843421b2cc377f9fcd05a97b387030ed6bcf15021baf810273e52e208638
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 5871be7589f89c6652415e6df8c493109ecbc5c7c60715edcf4685c98d7a9505
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4f235a4b691ae8f1ef33d91042cd0bff257b43add032b9f18ce42fe3e2c5f7e4
    role: context
  - path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    sha256: ac652174cb898b58b1ff85eaae6e2790b09f563eddfdc63a0d4f2b47d8e084ac
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/archaea-and-biotin-application.json
    sha256: 66deb90086f5fa71ac6283dea09985a40f089a50b4304c41403a0af3443bdd4e
    role: context
  - path: reviews/structured/20261217T005813Z-archaea-h2-carriers/review.yaml
    sha256: 06d7fb1cce276d2d7e31eba9b01f954ad9f57d1b2c3ab0cf137f5c39f549cdf1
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
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/kgx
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
  summary: 8448 passed, 3 skipped, 22 warnings in 7490.28s (2:04:50)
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
  accessed_at: '2026-12-19T07:31:48.882215Z'
  support: supports
  snapshot_sha256: ac652174cb898b58b1ff85eaae6e2790b09f563eddfdc63a0d4f2b47d8e084ac
  summary: The record has 142 top-level edges and 192 references. Fusaro Ftr supplied
    the substrate for a Marburg cyclohydrolase fraction. Product measurements constrain
    F420 use by Mer and identify both products of Mtr. MtrH and the A–G fraction retained
    complementary partial activities.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261217T005813Z-archaea-h2-carriers/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T07:31:48.882215Z'
  support: context_only
  snapshot_sha256: 06d7fb1cce276d2d7e31eba9b01f954ad9f57d1b2c3ab0cf137f5c39f549cdf1
  summary: Retain both major findings. The exact provenance of the donated 1986 Mch
    remains uncertain. The models lack a resolved complete MtrA and MtrH assembly.
    Co(II) evidence does not establish Co(I) ligation or occupancy in ΔH.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:METHANOGENESIS-PWY
  locator: .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/final-output-checks.json
  accessed_at: '2026-12-19T07:31:48.882215Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/archaea-and-biotin-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T07:31:48.882215Z'
  support: supports
  snapshot_sha256: 66deb90086f5fa71ac6283dea09985a40f089a50b4304c41403a0af3443bdd4e
  summary: Fusaro Ftr supplied the substrate for a Marburg cyclohydrolase fraction.
    Product measurements constrain F420 use by Mer and identify both products of Mtr.
    MtrH and the A–G fraction retained complementary partial activities.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The six-step graph connects formylmethanofuran to methyl-CoM through successive
    pterin intermediates. A second transfer experiment supports cyclization. The graph
    distinguishes hydrolytic activities and effectors, strain-specific Mer measurements
    and Marburg methyl transfer. The historical Mch preparation and ΔH Mtr assignments
    remain open.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - native
  - formyl-pair
  - transferase-clone
  - fusaro-expression
  - fusaro-identity
  - fusaro-model
  - fulgidus-preparation
  - fulgidus-clone
  - transferase-images
  - tested-ftr
  - tested-ftr-model
  - alternative-ftr
  - alternative-link
  - deltah-hydrolysis
  - hydrolysis-frame
  - fulgidus-hydrolysis
  - mch-reference
  - mch-comparison
  - mch-carrier
  - mch-unbound
  - mch-substrate
  - mer-deltah-products
  - mer-deltah-identity
  - mer-marburg-identity
  - mer-translation
  - mer-frame-count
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
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Fusaro Ftr supplied the substrate for a Marburg cyclohydrolase fraction.
    Product measurements constrain F420 use by Mer and identify both products of Mtr.
    MtrH and the A–G fraction retained complementary partial activities. Cloning,
    enzyme purification, activity measurements and coordinate comparisons address
    distinct claims. The expression methods distinguish AF2207 from AF2073. Sequence
    comparisons distinguish ΔH Mer from Marburg Mer. Deposited coordinates resolve
    the residue label discrepancy for CoM. The main PNAS paper and its supplement
    are one study.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - native
  - formyl-pair
  - transferase-clone
  - fusaro-expression
  - fusaro-identity
  - fusaro-model
  - fulgidus-preparation
  - fulgidus-clone
  - transferase-images
  - tested-ftr
  - tested-ftr-model
  - alternative-ftr
  - alternative-link
  - deltah-hydrolysis
  - hydrolysis-frame
  - fulgidus-hydrolysis
  - mch-reference
  - mch-comparison
  - mch-carrier
  - mch-unbound
  - mch-substrate
  - mer-deltah-products
  - mer-deltah-identity
  - mer-marburg-identity
  - mer-translation
  - mer-frame-count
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
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain both major findings. The exact provenance of the donated 1986 Mch
    remains uncertain. The models lack a resolved complete MtrA and MtrH assembly.
    Co(II) evidence does not establish Co(I) ligation or occupancy in ΔH.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - native
  - formyl-pair
  - transferase-clone
  - fusaro-expression
  - fusaro-identity
  - fusaro-model
  - fulgidus-preparation
  - fulgidus-clone
  - transferase-images
  - tested-ftr
  - tested-ftr-model
  - alternative-ftr
  - alternative-link
  - deltah-hydrolysis
  - hydrolysis-frame
  - fulgidus-hydrolysis
  - mch-reference
  - mch-comparison
  - mch-carrier
  - mch-unbound
  - mch-substrate
  - mer-deltah-products
  - mer-deltah-identity
  - mer-marburg-identity
  - mer-translation
  - mer-frame-count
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
  description: The 1986 sequential assay shows dehydration by donated Mch. A later
    Marburg fraction also converted the 5-formyl product of Fusaro Ftr. The second
    fraction was only partially purified. Neither the ΔH transferase sequence nor
    a separate variant structure identifies the earlier Mch sample. The ΔH and AM1
    activities specify hydrolysis. The original 1985 figures, the exact donated preparation
    and its reverse kinetics remain unresolved.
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
- finding_id: mtr-cofactor-strain
  issue_key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The FeS annotation is confined to the source activity and the exact ΔH cofactor
    and transport measurements remain unresolved
  description: Marburg preparations support overall transfer and two partial reactions
    with exogenous corrinoids. Truncated MtrA1 supports His84 ligation of Co(II).
    The Marburg maps resolve three A–G cores with part of A, and leave H unresolved.
    ENZRXN-702 lists an iron–sulfur cofactor while the complex note identifies cobamide
    alone. The exact ΔH assembly, iron–sulfur assignment, reduced corrinoid state,
    occupancy and transport ratio remain uncertain.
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
  disposition_reason: The labeled Marburg methyl donor and product support the transfer
    reaction. The assignment of cofactors to particular ΔH sites, their stoichiometry
    and coupled ion transport still require matched measurements.
actions:
- action_id: resolve-mch-direction
  description: Check the original 1985 figures in light of the later extinction coefficient
    correction. Seek a batch or sequence link for the 1986 Mch gift and quantitative
    dehydration kinetics. Keep the distinct Marburg fraction, the AM1 salt comparison
    and ΔH hydrolysis effects separate.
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
  description: Seek matched ΔH evidence for the intact assembly, individual cofactor
    sites and redox states, and sodium transport per methyl transfer. Check the conflicting
    iron–sulfur annotations against physical measurements. Preserve the partial nature
    of the Marburg structures and the species of the proteoliposome experiment.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261217T005813Z-archaea-h2-carriers
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The second cyclization assay used a partially purified Marburg fraction. Its provenance
  is separate from the earlier gift. The methyltransferase core does not settle intact
  stoichiometry or the ΔH ion count.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
