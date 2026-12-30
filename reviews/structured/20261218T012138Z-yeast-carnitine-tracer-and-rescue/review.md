# Scientific successor review of carnitine shuttle

- Review: 20261218T012138Z-yeast-carnitine-tracer-and-rescue
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T01:21:34.486493Z
- Finished UTC: 2026-12-18T01:21:38.445706Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast Crc1 and Cat2 have distinct growth-rescue evidence. The carrier supports acetylcarnitine-dependent exchange, and its loss impairs use of supplied acetylcarnitine. Peroxisomal exit and outer mitochondrial passage remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base b78cc43db1c18ea9b3e5e0b5dc3563fd337f3d25.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4 | data/pathways/carnitine-shuttle.yaml | maintained | carnitine shuttle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-mechanisms-1217/kgx | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4 | 8422 passed, 3 skipped, 22 warnings in 8355.94s (2:19:15) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4.

Yeast Crc1 and Cat2 have distinct growth-rescue evidence. The carrier supports acetylcarnitine-dependent exchange, and its loss impairs use of supplied acetylcarnitine. Peroxisomal exit and outer mitochondrial passage remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The complementation panel separates the roles of Cat2, Crc1 and the alternative Cit2 route. The oleate and acetylcarnitine tracers differ in both starting substrate and measured products. Crc1 loss impairs oxidation of supplied acetylcarnitine even when Cit2 is present. Immunogold labeling placed NH-tagged Yor100cp on the cristae. The separate reconstitution followed labeled carnitine with acetylcarnitine on either side. The direction selected for mitochondrial exchange remains a physiological interpretation.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-4.

The BJ1991 experiments resolve conditional growth and distinguish labeled oleate oxidation from oxidation of supplied acetylcarnitine. The latter bypasses peroxisomal synthesis. Imaging identifies the inner membrane for tagged Crc1. Neither study tracks the ester across the peroxisomal or outer mitochondrial membrane. The tagged carrier experiment cannot locate Yat1 on a specific membrane face. Growth and metabolite pools cannot establish turnover by Yat2.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### yat2-catalysis: Cytosolic Yat2 and its conditional shuttle role are established, while direct catalysis remains unresolved

major / open / confirmed; issue key: carnitine-shuttle-20261212-yat2-catalysis.

The FY23 deletion reduces total extract activity. A later same-laboratory thesis reports negative spectrophotometric and ES-MS assays, with underlying results unshown. In Table 4 the CEN.PK wild-type and P58R constructs and the ethanol-grown cat2Δ yat1Δ YAT2 strain are below 0.01 µmol per mg protein per minute. Two independent GFP designs place the protein in the cytosol. Direct turnover remains unassigned. An additional galactose-grown FY23 cat2 deletion retaining both Yat genes gave no detectable endogenous transferase in an empty-vector control. Galactose-grown PSY 142 retained cytosolic activity after CAT disruption. Neither assigns a specific Yat enzyme.

### yat1-topology: The DL-1 sequence is resolved while Yat1 membrane location and sidedness remain open

minor / open / confirmed; issue key: carnitine-shuttle-20261212-yat1-topology.

The 688-residue DL-1 protein differs at five documented intervals from S288C Yat1. FY23 fluorescence supports mitochondrial association, and the 2017 proteomics workbook leaves the experimental subcompartment blank. The historical outer-association interpretation and the inner-membrane annotation remain distinct. Quantitative intact-to-lysed ratios for DL1 and its YAT1 variants accompany an explicit inner-enzyme leakage limitation. The independently fractionated BJ1991 and PSY 142 experiments concern Cat2 and cannot resolve Yat1 sidedness.

### shuttle-membrane-transfer: Peroxisomal exit and outer-mitochondrial transfer remain unidentified

minor / open / confirmed; issue key: carnitine-shuttle-20261212-shuttle-membrane-transfer.

The BJ1991 experiments resolve conditional growth and distinguish labeled oleate oxidation from oxidation of supplied acetylcarnitine. The latter bypasses peroxisomal synthesis. Imaging identifies the inner membrane for tagged Crc1. Neither study tracks the ester across the peroxisomal or outer mitochondrial membrane.

## Recommended Actions And Acceptance Checks

### resolve-yat2-catalysis

Seek an allele-identified Yat2 preparation and a donor/acceptor-specific product measurement with stated detection limits and positive controls. Test the contextual activity underlying the FY23 extract phenotype while retaining the two independent localization observations and the measured CEN.PK bounds.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-yat1-topology

Seek direct membrane and sidedness measurements for Yat1 in an identified preparation. Retain the resolved DL-1 sequence and report the strain and construct used for each localization assay.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-shuttle-membrane-transfer

Seek measurements that distinguish acetylcarnitine exit from peroxisomes and passage through the outer mitochondrial membrane. Keep labeled carnitine exchange, carbon dioxide formation, growth and whole-cell abundance separate.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/carnitine-shuttle.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 46 top-level edges and 24 references. Conditional growth and tracer evidence indicate different functions for Cat2 and Crc1. No new passage across a membrane is asserted. |
| predecessor | reviews/structured/20261215T214147Z-yeast-carnitine-shuttle-native-fractions/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The BJ1991 experiments resolve conditional growth and distinguish labeled oleate oxidation from oxidation of supplied acetylcarnitine. The latter bypasses peroxisomal synthesis. Imaging identifies the inner membrane for tagged Crc1. Neither study tracks the ester across the peroxisomal or outer mitochondrial membrane. The tagged carrier experiment cannot locate Yat1 on a specific membrane face. Growth and metabolite pools cannot establish turnover by Yat2. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4; .temp/causal-graphs-2026-12-10/yeast-mechanisms-1217/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-mechanisms-1217/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-aminoadipate-carnitine-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The complementation panel separates the roles of Cat2, Crc1 and the alternative Cit2 route. The oleate and acetylcarnitine tracers differ in both starting substrate and measured products. Crc1 loss impairs oxidation of supplied acetylcarnitine even when Cit2 is present. |
| yat1-deposit | NCBIProtein:CAA52647.1 https://www.ncbi.nlm.nih.gov/protein/CAA52647.1; Protein flat file, source, CDS /coded_by and ORIGIN. | supports | The historical YAT1 CDS from DL-1 encodes the deposited 688-residue CAA52647.1 protein. |
| yat1-primary-cds | ENA:X74553.1 https://www.ebi.ac.uk/ena/browser/view/X74553.1; EMBL FT source and CDS qualifiers, author and journal lines. | supports | The original sequence deposit lists DL-1, the 1993 authors, and the Yat1 translation. Its amino acid sequence matches CAA52647.1. |
| s288c-yat1-comparison | UniProtKB:P80235 https://www.uniprot.org/uniprotkb/P80235; 687-residue sequence, five sequence conflicts referencing CAA52647, and EMBL cross-reference. | supports | Applying the changes at positions 25, 392, 595–596, 653 and 660 to S288C Yat1 reproduces the complete DL-1 translation. |
| fy23-gfp-imaging | PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0; Original article pp. 352–354, fluorescent microscopy and Figure 3. Compare panel labels and caption with Results. | supports | Native-promoter C-terminal GFP fusions in FY23 associate Yat1 with mitochondria and place Yat2 in the cytosol. The Yat1/Cat2 caption letters are reversed relative to the panel labels. Signals and marker permit organelle-level inference. |
| fy23-deletion-rescue | PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0; Complementation Results p. 354, Figures 4 and 5A–C, strain-layout key p. 356. | supports | In each corresponding cit2 double mutant the cognate untagged gene restored growth on carnitine-supplemented nonfermentable medium. Cross-complementation failed. This experiment supports a conditional contribution to pathway function. |
| yat1-submitochondrial-table | PMID:28658629 https://doi.org/10.1016/j.celrep.2017.06.014; Original Table S1, Results - Summary of Study, headings and YAR035W row 224, especially M/T, BE–BJ. | supports | The mitochondrial-proteome flag is present and the reference sequence agrees with P80235. The inner-membrane annotation flag predates the experimental subcompartment assignment columns, which are blank for this protein. |
| yat2-swiegers-original | PMID:11329169 https://doi.org/10.1002/yea.712; Original publisher PDF, pp. 588–593, Materials and methods, Figures 1–3 and Table 3. | supports | The YER024W subclone complements CPAM-6 growth. The FY23-versus-yat2Δ extract difference uses equal harvested cells and an NADH-coupled total activity readout. |
| yat2-same-laboratory-assays | hdl:10019.1/4611 https://hdl.handle.net/10019.1/4611; Stellenbosch original dissertation, Chapter 7, printed p. 137. | supports | Franken describes negative Yat1/Yat2 activity tests using spectrophotometry and ES-MS. The thesis gives a Cat2 fraction of at least 95% and explicitly labels the underlying data unshown. |
| yat2-cenpk-extracts | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Tables 1 and 4 and Results on Yat2-dependent activity. | supports | Yat2-only ethanol extracts and single-copy/multicopy expression of WT or variant Yat2 are below 0.01 µmol per mg protein per minute. Whole-pathway, wild-type ethanol and CAT2 plasmid controls give positive signals. |
| yat2-construct-supplement | DOI:10.1128/mBio.00520-16 https://doi.org/10.1128/mbio.00520-16; Original Table S3 DOCX, two YAT2 rows, underlined coding regions and full expression cassettes. | supports | Wild-type and variant inserts differ at a single base. ORF C173G yields P58R. Tables 1 and 4 link the constructs to pUDE390/pUDE391 and the respective single-copy strains. |
| yat2-cytosolic-atlas | PMID:24150937 https://doi.org/10.1093/nar/gkt933; Proteome summary, Sheet1, header and YER024W/YAT2 row 1394, columns F/K/P/U/V/AA. | supports | All six localization columns assign the tagged protein to the cytosol, independently corroborating the separate FY23 GFP observation. |
| yat2-library-accession | PMID:15090613 https://pubmed.ncbi.nlm.nih.gov/15090613/; Materials and Methods, the SOI3 complementation screen, ATCC accession 77162. | supports | The same accession is identified as a YPH1 CEN ARS LEU2 genomic library. The catalogue join establishes the source library and leaves the exact historical insert and FY23 endogenous allele unresolved. |
| cat2-ps142-fraction | PMID:8420957; Printed pp. 1826–1827, PSY 142 disruption, Table I, Table II and Figure 5. | supports | Galactose-grown parent and CAT-disrupted PSY 142 gave mitochondrial activity of 550 ± 10 and 3 ± 2, whole homogenate 250 ± 10 and 12 ± 3, and cytosol 30 ± 5 and 30 ± 7 nmol/min/mg. The parental mitochondrial band was absent in the deletion. Parental acetylcarnitine was 43.5 nmol/g wet weight and the disrupted preparation was below detection, printed as 0.0. |
| cat2-oleate-product | PMID:7628448; Printed pp. 3473–3474, Figure 2, Table I; p. 3478, strain and CAT assays. | supports | In oleate-grown BJ1991 roughly 95% of homogenate activity was in the organellar fraction and at least 25% of organellar activity was peroxisomal on average. Wild-type and disrupted lysates measured 300 ± 30 and 18 ± 5 nmol/min/mg. Acetylcarnitine derived from labeled acetyl-CoA was separated on a column and counted. No significant deletion activity was reported in either organelle gradient peak, with data unshown. |
| cat2-carbon-source-start | PMID:7628448; Figures 3, 6 and 7 on pp. 3475–3476, Discussion p. 3477, constructs and primer extension p. 3478. | supports | Native oleate-grown cells had additional transcript starts between the two AUGs. Glycerol-grown cells showed mitochondrial-marker-associated CAT, with a similar acetate result described but unshown. The 66-bp-shorter construct started at the second AUG and gave peroxisomal activity under CTA1. Native peroxisomal N-terminal identity remains inferred. |
| fy23-cat2-background | PMID:15155769; Original JBC PDF pp. 33900–33901, yeast expression system and fluorometric assay, Fig. 3 p. 33903. | context_only | The FY23 cat2 deletion retained YAT1 and YAT2. The authors report no detectable background transferase in their expression system. CoA release was assayed with a no-carnitine blank. Heterologous rat CrAT provided the positive preparation. |
| fy23-cat2-background-controls | hdl:2445/36278; University of Barcelona original results chapter, printed pp. 99–100, sections 3.1–3.2. | context_only | The author identifies the galactose-grown pYES control and separately reports heterologous positive-control activities of 392 nmol/min/mg in mitochondrial-enriched pellet and 250 in supernatant. This is the same laboratory experiment, with no quantitative Yat-specific bound. |
| yat1-isotonic-percent | PMID:8262985; Printed p. 27437 Results following Figure 9 and adjoining Table I, from retained page-indexed original PDF reader text. | context_only | About 20% of the translated label remained mitochondria-associated after two washes in the separate import assay. The reported intact-to-lysed percentages for DL1 parental, multicopy and disruption backgrounds were 12.8%, 11.3% and 8.1%, respectively. Leaked inner activity remained in intact preparations, including the deletion, precluding an estimate of purified Yat1 turnover or native membrane orientation. |
| crc1-yeast-identity | UniProtKB:Q12289; UniProtKB Q12289, entry 182, genes/0 and cross-references 21, 35 and 37. | supports | The S288C CRC1 entry maps YOR100C to SGD S000005626. Both direct-assay GO annotations cite the same van Roermund study. |
| cat2-yeast-identity | UniProtKB:P32796; UniProtKB P32796, entry 205, genes/0 and cross-reference 18. | supports | The S288C entry maps CAT2 to SGD S000004506 and lists CAT and YCAT as synonyms. It does not establish a sequence for the BJ1991 plasmid. |
| crc1-nh-localization | PMID:10545096; Chapter 4 reprint, p. 52, Figure 2A–D, localization Results and p. 58, epitope tags. | supports | The N-terminally NH-tagged product associated with the mitochondrial marker and labeled cristae. The authors report complementation by this tagged construct. |
| cat2-crc1-shuttle-growth | PMID:10545096; Chapter 4 reprint, pp. 51–52, Table I, double-deletion controls and CDAT mutant rows. | supports | CIT2 restored growth on oleate to both double mutants. CAT2 rescued cit2 cat2 and YOR100C rescued cit2 cac. They did not substitute for each other. |
| crc1-oleate-oxidation | PMID:10545096; Chapter 4 reprint, p. 53, Figure 3, Results and legend. | supports | Only the combined loss of CIT2 and YOR100C severely impaired the oleate readout. Either gene restored it. The readout included soluble products and carbon dioxide. |
| crc1-acetylcarnitine-oxidation | PMID:10545096; Chapter 4 reprint, p. 53, Figure 4A and Results. See pp. 57–58 for strain identity and Enzyme assays. | supports | Labeled acetylcarnitine supplied to spheroplasts yielded labeled carbon dioxide. Deleting YOR100C severely reduced the signal with or without CIT2. Complementation restored it. The assay bypassed peroxisomal synthesis. |
| crc1-exchange-tracer | PMID:10622748; Palmieri et al., derived publisher text, pp. 474–475, indexed lines 158, 162, 198 and 206. | supports | External acetylcarnitine stimulated efflux of labeled carnitine. Internal acetylcarnitine supported uptake of external labeled carnitine. The authors proposed the physiological direction from the exchange measurements. |
| carnitine-peroxisome-pools | PMID:41612055; Košir et al. (2026), pp. 3–7, Data analysis, Overview of the metabolomics data, carnitine Results, Figure 2b, d and e and its legend. | context_only | Whole-cell metabolite comparison in acetate-grown yeast. Relative to wild type, pex3 cells had carnitine at 0.69 and acetylcarnitine at 1.13. The latter falls below the stated absolute log2 effect threshold of 0.2. Neither the pool measurements nor the schematic establishes passage across an individual membrane. |

## Limits And Additional Notes

- The 2008 Fig. 3 caption reverses the Yat1 and Cat2 panel letters. The Results, panel markings, and weak Yat1 signal support organelle association only.
- The genetic comparison does not measure Yat2 catalytic turnover or a particular carnitine flux.
- The deposited DL-1 sequence identifies the historical protein. The exact protein sequence expressed from each later plasmid was not reported.
- The 2001 FY23 figure measures total extract activity. The 2009 same-laboratory report provides neither underlying data, a detection limit nor strain assignments for those assays. The 2016 CEN.PK detection limit applies to its specified extract preparations.
- The 2000 Swiegers thesis addresses the earlier YAT1 screen and supplies no Yat2 turnover result. The LoQAtE row describes tagged-protein localization, and the 2016 supplement’s plate images report growth.
- The full-length and truncated YCAT constructs, carbon-source-dependent transcripts and current P32796 annotation support a downstream start. The protein N terminus of native peroxisomal Cat2 was not directly sequenced in these experiments. Elgersma’s Discussion says residue 24, while current P32796 places its second methionine at 23.
- Kispál’s PSY 142 and Elgersma’s BJ1991 experiments differ in carbon source, preparation and readout. Residual activities do not identify Yat1 or Yat2. The FY23 negative result has no reported numerical detection limit and its two author sources describe the same experiment.
- The 1993 DL1 ratios are explicit in the publication Results represented in the retained source extract. The original table and figure pixels remain unverified.
- The Palmieri results were read from indexed publisher text. The PDF images remain unverified. The vesicle assay does not measure native membrane orientation or the exchange ratio.
- The 2026 study compared whole-cell metabolite pools with three biological replicates. Its reported acetylcarnitine log2 ratio of 0.18 falls below the stated magnitude threshold of 0.2 despite the schematic highlighting it. The comparison provides context only.
- The localization and exchange studies used different tags. The whole-cell metabolite comparison is included only to assess the limits of the transport evidence.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T012138Z-yeast-carnitine-tracer-and-rescue
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of carnitine shuttle
started_at: '2026-12-18T01:21:34.486493Z'
finished_at: '2026-12-18T01:21:38.445706Z'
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
summary: Yeast Crc1 and Cat2 have distinct growth-rescue evidence. The carrier supports
  acetylcarnitine-dependent exchange, and its loss impairs use of supplied acetylcarnitine.
  Peroxisomal exit and outer mitochondrial passage remain unresolved.
source:
  git_revision: b78cc43db1c18ea9b3e5e0b5dc3563fd337f3d25
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 24d40b1bbdf1dfa040d89f2318541d48502c0229ae8c1393f8850ab980024f52
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 38351905f8e23370b47c2256e5d402d672d4b620f9d61471954ef9e570b0e0ef
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 1f46d54313246fe060432f577f4f3cbfb13fa0497c1decdcc830fc8313f50ef6
    role: context
  - path: data/pathways/carnitine-shuttle.yaml
    sha256: 7481eac397632c0bbd68de3c87b0a96100c1080ff4eacb156d6f1febfdc54f89
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-aminoadipate-carnitine-application.json
    sha256: 3e143f3bef74ccc2298bf370319819e7f8fb05a6fbeaf0bc8f35251f59846d87
    role: context
  - path: reviews/structured/20261215T214147Z-yeast-carnitine-shuttle-native-fractions/review.yaml
    sha256: ba567a2aace02defcb0b6787437fea3dc6204f3a78f71e7b8eabadac97818e63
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
- target_id: gomodel:YeastPathways_PWY3O-4
  path: data/pathways/carnitine-shuttle.yaml
  label: carnitine shuttle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4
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
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-mechanisms-1217/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-mechanisms-1217/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8422 passed, 3 skipped, 22 warnings in 8355.94s (2:19:15)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/carnitine-shuttle.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-18T01:21:38.445706Z'
  support: supports
  snapshot_sha256: 7481eac397632c0bbd68de3c87b0a96100c1080ff4eacb156d6f1febfdc54f89
  summary: The record has 46 top-level edges and 24 references. Conditional growth
    and tracer evidence indicate different functions for Cat2 and Crc1. No new passage
    across a membrane is asserted.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-yeast-carnitine-shuttle-native-fractions/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T01:21:38.445706Z'
  support: context_only
  snapshot_sha256: ba567a2aace02defcb0b6787437fea3dc6204f3a78f71e7b8eabadac97818e63
  summary: The BJ1991 experiments resolve conditional growth and distinguish labeled
    oleate oxidation from oxidation of supplied acetylcarnitine. The latter bypasses
    peroxisomal synthesis. Imaging identifies the inner membrane for tagged Crc1.
    Neither study tracks the ester across the peroxisomal or outer mitochondrial membrane.
    The tagged carrier experiment cannot locate Yat1 on a specific membrane face.
    Growth and metabolite pools cannot establish turnover by Yat2.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4
  locator: .temp/causal-graphs-2026-12-10/yeast-mechanisms-1217/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-mechanisms-1217/final-output-checks.json
  accessed_at: '2026-12-18T01:21:38.445706Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-aminoadipate-carnitine-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-18T01:21:38.445706Z'
  support: supports
  snapshot_sha256: 3e143f3bef74ccc2298bf370319819e7f8fb05a6fbeaf0bc8f35251f59846d87
  summary: The complementation panel separates the roles of Cat2, Crc1 and the alternative
    Cit2 route. The oleate and acetylcarnitine tracers differ in both starting substrate
    and measured products. Crc1 loss impairs oxidation of supplied acetylcarnitine
    even when Cit2 is present.
- evidence_id: yat1-deposit
  kind: database
  reference: NCBIProtein:CAA52647.1 https://www.ncbi.nlm.nih.gov/protein/CAA52647.1
  locator: Protein flat file, source, CDS /coded_by and ORIGIN.
  snapshot_sha256: 6efc19bec674b35cea2f81a1664345b3db7e10c3dbe10e416ba760120e163046
  support: supports
  summary: The historical YAT1 CDS from DL-1 encodes the deposited 688-residue CAA52647.1
    protein.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat1-primary-cds
  kind: database
  reference: ENA:X74553.1 https://www.ebi.ac.uk/ena/browser/view/X74553.1
  locator: EMBL FT source and CDS qualifiers, author and journal lines.
  snapshot_sha256: e451d63d2cf403b03d889615053e47263e528523e12eff155e0fcca1615b312b
  support: supports
  summary: The original sequence deposit lists DL-1, the 1993 authors, and the Yat1
    translation. Its amino acid sequence matches CAA52647.1.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-yat1-comparison
  kind: database
  reference: UniProtKB:P80235 https://www.uniprot.org/uniprotkb/P80235
  locator: 687-residue sequence, five sequence conflicts referencing CAA52647, and
    EMBL cross-reference.
  snapshot_sha256: 924a32a9bcec388131a16aae963be5384d238aef8b8c60f1395706e61903ffc4
  support: supports
  summary: Applying the changes at positions 25, 392, 595–596, 653 and 660 to S288C
    Yat1 reproduces the complete DL-1 translation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-gfp-imaging
  kind: primary_source
  reference: PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0
  locator: Original article pp. 352–354, fluorescent microscopy and Figure 3. Compare
    panel labels and caption with Results.
  snapshot_sha256: 0c1f5e71a076eec517cdbaa29793b51c07e8e15c883504c6ca638835095371e9
  support: supports
  summary: Native-promoter C-terminal GFP fusions in FY23 associate Yat1 with mitochondria
    and place Yat2 in the cytosol. The Yat1/Cat2 caption letters are reversed relative
    to the panel labels. Signals and marker permit organelle-level inference.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-deletion-rescue
  kind: primary_source
  reference: PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0
  locator: Complementation Results p. 354, Figures 4 and 5A–C, strain-layout key p.
    356.
  snapshot_sha256: 0c1f5e71a076eec517cdbaa29793b51c07e8e15c883504c6ca638835095371e9
  support: supports
  summary: In each corresponding cit2 double mutant the cognate untagged gene restored
    growth on carnitine-supplemented nonfermentable medium. Cross-complementation
    failed. This experiment supports a conditional contribution to pathway function.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat1-submitochondrial-table
  kind: primary_source
  reference: PMID:28658629 https://doi.org/10.1016/j.celrep.2017.06.014
  locator: Original Table S1, Results - Summary of Study, headings and YAR035W row
    224, especially M/T, BE–BJ.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: The mitochondrial-proteome flag is present and the reference sequence agrees
    with P80235. The inner-membrane annotation flag predates the experimental subcompartment
    assignment columns, which are blank for this protein.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-swiegers-original
  kind: primary_source
  reference: PMID:11329169 https://doi.org/10.1002/yea.712
  locator: Original publisher PDF, pp. 588–593, Materials and methods, Figures 1–3
    and Table 3.
  snapshot_sha256: 2344b2792988f580bb14340b7ea48b9c970163f1becd365ac5d48012b4256a14
  support: supports
  summary: The YER024W subclone complements CPAM-6 growth. The FY23-versus-yat2Δ extract
    difference uses equal harvested cells and an NADH-coupled total activity readout.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-same-laboratory-assays
  kind: primary_source
  reference: hdl:10019.1/4611 https://hdl.handle.net/10019.1/4611
  locator: Stellenbosch original dissertation, Chapter 7, printed p. 137.
  snapshot_sha256: f577b401c5f11eaf8a312adf492c8b6bd20c176052d89a2bfcf97342028bdc34
  support: supports
  summary: Franken describes negative Yat1/Yat2 activity tests using spectrophotometry
    and ES-MS. The thesis gives a Cat2 fraction of at least 95% and explicitly labels
    the underlying data unshown.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-cenpk-extracts
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Tables 1 and 4 and Results on Yat2-dependent activity.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
  summary: Yat2-only ethanol extracts and single-copy/multicopy expression of WT or
    variant Yat2 are below 0.01 µmol per mg protein per minute. Whole-pathway, wild-type
    ethanol and CAT2 plasmid controls give positive signals.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-construct-supplement
  kind: primary_source
  reference: DOI:10.1128/mBio.00520-16 https://doi.org/10.1128/mbio.00520-16
  locator: Original Table S3 DOCX, two YAT2 rows, underlined coding regions and full
    expression cassettes.
  snapshot_sha256: c9e315cdc6dc06017a9bf6d2bf7f7b380a20c453853dd4e08bd9acb3806ae4af
  support: supports
  summary: Wild-type and variant inserts differ at a single base. ORF C173G yields
    P58R. Tables 1 and 4 link the constructs to pUDE390/pUDE391 and the respective
    single-copy strains.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-cytosolic-atlas
  kind: primary_source
  reference: PMID:24150937 https://doi.org/10.1093/nar/gkt933
  locator: Proteome summary, Sheet1, header and YER024W/YAT2 row 1394, columns F/K/P/U/V/AA.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: All six localization columns assign the tagged protein to the cytosol,
    independently corroborating the separate FY23 GFP observation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-library-accession
  kind: primary_source
  reference: PMID:15090613 https://pubmed.ncbi.nlm.nih.gov/15090613/
  locator: Materials and Methods, the SOI3 complementation screen, ATCC accession
    77162.
  snapshot_sha256: d588ff0d80a8c2a866c300a85842f49ae1fea23e22d1920e5feac8ba75bd622f
  support: supports
  summary: The same accession is identified as a YPH1 CEN ARS LEU2 genomic library.
    The catalogue join establishes the source library and leaves the exact historical
    insert and FY23 endogenous allele unresolved.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cat2-ps142-fraction
  kind: primary_source
  reference: PMID:8420957
  locator: Printed pp. 1826–1827, PSY 142 disruption, Table I, Table II and Figure
    5.
  support: supports
  snapshot_sha256: 56debb0a3166ceab27e0764cbe945377b5ee2de222ee18e6fd799f22acf235f1
  summary: Galactose-grown parent and CAT-disrupted PSY 142 gave mitochondrial activity
    of 550 ± 10 and 3 ± 2, whole homogenate 250 ± 10 and 12 ± 3, and cytosol 30 ±
    5 and 30 ± 7 nmol/min/mg. The parental mitochondrial band was absent in the deletion.
    Parental acetylcarnitine was 43.5 nmol/g wet weight and the disrupted preparation
    was below detection, printed as 0.0.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cat2-oleate-product
  kind: primary_source
  reference: PMID:7628448
  locator: Printed pp. 3473–3474, Figure 2, Table I; p. 3478, strain and CAT assays.
  support: supports
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  summary: In oleate-grown BJ1991 roughly 95% of homogenate activity was in the organellar
    fraction and at least 25% of organellar activity was peroxisomal on average. Wild-type
    and disrupted lysates measured 300 ± 30 and 18 ± 5 nmol/min/mg. Acetylcarnitine
    derived from labeled acetyl-CoA was separated on a column and counted. No significant
    deletion activity was reported in either organelle gradient peak, with data unshown.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cat2-carbon-source-start
  kind: primary_source
  reference: PMID:7628448
  locator: Figures 3, 6 and 7 on pp. 3475–3476, Discussion p. 3477, constructs and
    primer extension p. 3478.
  support: supports
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  summary: Native oleate-grown cells had additional transcript starts between the
    two AUGs. Glycerol-grown cells showed mitochondrial-marker-associated CAT, with
    a similar acetate result described but unshown. The 66-bp-shorter construct started
    at the second AUG and gave peroxisomal activity under CTA1. Native peroxisomal
    N-terminal identity remains inferred.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-cat2-background
  kind: primary_source
  reference: PMID:15155769
  locator: Original JBC PDF pp. 33900–33901, yeast expression system and fluorometric
    assay, Fig. 3 p. 33903.
  support: context_only
  snapshot_sha256: 5ce5f0f3cea2ff2779cb59ad88308e4aabd7f62c8aef0fdd9941be59dc4bf13b
  summary: The FY23 cat2 deletion retained YAT1 and YAT2. The authors report no detectable
    background transferase in their expression system. CoA release was assayed with
    a no-carnitine blank. Heterologous rat CrAT provided the positive preparation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-cat2-background-controls
  kind: primary_source
  reference: hdl:2445/36278
  locator: University of Barcelona original results chapter, printed pp. 99–100, sections
    3.1–3.2.
  support: context_only
  snapshot_sha256: 3afe1f18c3eb1453f50319ae77b015d64ad347e16409d1abee324944049ea4a5
  summary: The author identifies the galactose-grown pYES control and separately reports
    heterologous positive-control activities of 392 nmol/min/mg in mitochondrial-enriched
    pellet and 250 in supernatant. This is the same laboratory experiment, with no
    quantitative Yat-specific bound.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat1-isotonic-percent
  kind: primary_source
  reference: PMID:8262985
  locator: Printed p. 27437 Results following Figure 9 and adjoining Table I, from
    retained page-indexed original PDF reader text.
  support: context_only
  snapshot_sha256: a2837582fb43997f9296c9e20c289dd77ae26a309011777c19f5cca71e308bca
  summary: About 20% of the translated label remained mitochondria-associated after
    two washes in the separate import assay. The reported intact-to-lysed percentages
    for DL1 parental, multicopy and disruption backgrounds were 12.8%, 11.3% and 8.1%,
    respectively. Leaked inner activity remained in intact preparations, including
    the deletion, precluding an estimate of purified Yat1 turnover or native membrane
    orientation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: crc1-yeast-identity
  kind: database
  reference: UniProtKB:Q12289
  locator: UniProtKB Q12289, entry 182, genes/0 and cross-references 21, 35 and 37.
  snapshot_sha256: d45624dd4fbcdbc9dde401f3d52d2f082c989ae028a27c5140a8179b166c540f
  support: supports
  summary: The S288C CRC1 entry maps YOR100C to SGD S000005626. Both direct-assay
    GO annotations cite the same van Roermund study.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: cat2-yeast-identity
  kind: database
  reference: UniProtKB:P32796
  locator: UniProtKB P32796, entry 205, genes/0 and cross-reference 18.
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
  summary: The S288C entry maps CAT2 to SGD S000004506 and lists CAT and YCAT as synonyms.
    It does not establish a sequence for the BJ1991 plasmid.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: crc1-nh-localization
  kind: primary_source
  reference: PMID:10545096
  locator: Chapter 4 reprint, p. 52, Figure 2A–D, localization Results and p. 58,
    epitope tags.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  summary: The N-terminally NH-tagged product associated with the mitochondrial marker
    and labeled cristae. The authors report complementation by this tagged construct.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: cat2-crc1-shuttle-growth
  kind: primary_source
  reference: PMID:10545096
  locator: Chapter 4 reprint, pp. 51–52, Table I, double-deletion controls and CDAT
    mutant rows.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  summary: CIT2 restored growth on oleate to both double mutants. CAT2 rescued cit2
    cat2 and YOR100C rescued cit2 cac. They did not substitute for each other.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: crc1-oleate-oxidation
  kind: primary_source
  reference: PMID:10545096
  locator: Chapter 4 reprint, p. 53, Figure 3, Results and legend.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  summary: Only the combined loss of CIT2 and YOR100C severely impaired the oleate
    readout. Either gene restored it. The readout included soluble products and carbon
    dioxide.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: crc1-acetylcarnitine-oxidation
  kind: primary_source
  reference: PMID:10545096
  locator: Chapter 4 reprint, p. 53, Figure 4A and Results. See pp. 57–58 for strain
    identity and Enzyme assays.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  summary: Labeled acetylcarnitine supplied to spheroplasts yielded labeled carbon
    dioxide. Deleting YOR100C severely reduced the signal with or without CIT2. Complementation
    restored it. The assay bypassed peroxisomal synthesis.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: crc1-exchange-tracer
  kind: primary_source
  reference: PMID:10622748
  locator: Palmieri et al., derived publisher text, pp. 474–475, indexed lines 158,
    162, 198 and 206.
  snapshot_sha256: 8d83d6cacebfc3b07d805bd014674f7435e9b6e5dc4b9e58b436d95db05f1659
  support: supports
  summary: External acetylcarnitine stimulated efflux of labeled carnitine. Internal
    acetylcarnitine supported uptake of external labeled carnitine. The authors proposed
    the physiological direction from the exchange measurements.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: carnitine-peroxisome-pools
  kind: primary_source
  reference: PMID:41612055
  locator: Košir et al. (2026), pp. 3–7, Data analysis, Overview of the metabolomics
    data, carnitine Results, Figure 2b, d and e and its legend.
  snapshot_sha256: c2407e25a3d41a610aab914663833ef903a0201cf757299911f40777a4fd9ee1
  support: context_only
  summary: Whole-cell metabolite comparison in acetate-grown yeast. Relative to wild
    type, pex3 cells had carnitine at 0.69 and acetylcarnitine at 1.13. The latter
    falls below the stated absolute log2 effect threshold of 0.2. Neither the pool
    measurements nor the schematic establishes passage across an individual membrane.
  accessed_at: '2026-12-18T01:21:38.445706Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast Crc1 and Cat2 have distinct growth-rescue evidence. The carrier supports
    acetylcarnitine-dependent exchange, and its loss impairs use of supplied acetylcarnitine.
    Peroxisomal exit and outer mitochondrial passage remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - crc1-yeast-identity
  - cat2-yeast-identity
  - crc1-nh-localization
  - cat2-crc1-shuttle-growth
  - crc1-oleate-oxidation
  - crc1-acetylcarnitine-oxidation
  - crc1-exchange-tracer
  - carnitine-peroxisome-pools
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The complementation panel separates the roles of Cat2, Crc1 and the alternative
    Cit2 route. The oleate and acetylcarnitine tracers differ in both starting substrate
    and measured products. Crc1 loss impairs oxidation of supplied acetylcarnitine
    even when Cit2 is present. Immunogold labeling placed NH-tagged Yor100cp on the
    cristae. The separate reconstitution followed labeled carnitine with acetylcarnitine
    on either side. The direction selected for mitochondrial exchange remains a physiological
    interpretation.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - crc1-yeast-identity
  - cat2-yeast-identity
  - crc1-nh-localization
  - cat2-crc1-shuttle-growth
  - crc1-oleate-oxidation
  - crc1-acetylcarnitine-oxidation
  - crc1-exchange-tracer
  - carnitine-peroxisome-pools
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The BJ1991 experiments resolve conditional growth and distinguish labeled
    oleate oxidation from oxidation of supplied acetylcarnitine. The latter bypasses
    peroxisomal synthesis. Imaging identifies the inner membrane for tagged Crc1.
    Neither study tracks the ester across the peroxisomal or outer mitochondrial membrane.
    The tagged carrier experiment cannot locate Yat1 on a specific membrane face.
    Growth and metabolite pools cannot establish turnover by Yat2.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - crc1-yeast-identity
  - cat2-yeast-identity
  - crc1-nh-localization
  - cat2-crc1-shuttle-growth
  - crc1-oleate-oxidation
  - crc1-acetylcarnitine-oxidation
  - crc1-exchange-tracer
  - carnitine-peroxisome-pools
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - projection
findings:
- finding_id: yat2-catalysis
  issue_key: carnitine-shuttle-20261212-yat2-catalysis
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Cytosolic Yat2 and its conditional shuttle role are established, while direct
    catalysis remains unresolved
  description: The FY23 deletion reduces total extract activity. A later same-laboratory
    thesis reports negative spectrophotometric and ES-MS assays, with underlying results
    unshown. In Table 4 the CEN.PK wild-type and P58R constructs and the ethanol-grown
    cat2Δ yat1Δ YAT2 strain are below 0.01 µmol per mg protein per minute. Two independent
    GFP designs place the protein in the cytosol. Direct turnover remains unassigned.
    An additional galactose-grown FY23 cat2 deletion retaining both Yat genes gave
    no detectable endogenous transferase in an empty-vector control. Galactose-grown
    PSY 142 retained cytosolic activity after CAT disruption. Neither assigns a specific
    Yat enzyme.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - reactions[gomodel:YeastPathways_PWY3O-4/6a46ef0600000742]
  - description
  evidence_ids:
  - native
  - yat1-deposit
  - yat1-primary-cds
  - s288c-yat1-comparison
  - fy23-gfp-imaging
  - fy23-deletion-rescue
  - yat1-submitochondrial-table
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - yat2-cenpk-extracts
  - yat2-construct-supplement
  - yat2-cytosolic-atlas
  - yat2-library-accession
  - cat2-ps142-fraction
  - cat2-oleate-product
  - cat2-carbon-source-start
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - yat1-isotonic-percent
  - predecessor
  - cat2-crc1-shuttle-growth
  - carnitine-peroxisome-pools
  normalization_reason: The new growth controls test CAT2 and YOR100C complementation.
    Neither these results nor the acetate-grown metabolite measurements establish
    direct Yat2 catalysis.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T021209Z-carnitine-assay-correction
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-carnitine-shuttle-localization
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-carnitine-shuttle-native-fractions
    finding_id: yat2-catalysis
- finding_id: yat1-topology
  issue_key: carnitine-shuttle-20261212-yat1-topology
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The DL-1 sequence is resolved while Yat1 membrane location and sidedness
    remain open
  description: The 688-residue DL-1 protein differs at five documented intervals from
    S288C Yat1. FY23 fluorescence supports mitochondrial association, and the 2017
    proteomics workbook leaves the experimental subcompartment blank. The historical
    outer-association interpretation and the inner-membrane annotation remain distinct.
    Quantitative intact-to-lysed ratios for DL1 and its YAT1 variants accompany an
    explicit inner-enzyme leakage limitation. The independently fractionated BJ1991
    and PSY 142 experiments concern Cat2 and cannot resolve Yat1 sidedness.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[location-302dac6a15dc]
  evidence_ids:
  - native
  - yat1-deposit
  - yat1-primary-cds
  - s288c-yat1-comparison
  - fy23-gfp-imaging
  - fy23-deletion-rescue
  - yat1-submitochondrial-table
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - yat2-cenpk-extracts
  - yat2-construct-supplement
  - yat2-cytosolic-atlas
  - yat2-library-accession
  - cat2-ps142-fraction
  - cat2-oleate-product
  - cat2-carbon-source-start
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - yat1-isotonic-percent
  - predecessor
  - crc1-nh-localization
  normalization_reason: The new cristae localization concerns NH-tagged Yor100cp.
    The earlier Yat1 imaging and fractionation results establish mitochondrial association
    but leave membrane sidedness unresolved.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T021209Z-carnitine-assay-correction
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-carnitine-shuttle-localization
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-carnitine-shuttle-native-fractions
    finding_id: yat1-topology
- finding_id: shuttle-membrane-transfer
  issue_key: carnitine-shuttle-20261212-shuttle-membrane-transfer
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Peroxisomal exit and outer-mitochondrial transfer remain unidentified
  description: The BJ1991 experiments resolve conditional growth and distinguish labeled
    oleate oxidation from oxidation of supplied acetylcarnitine. The latter bypasses
    peroxisomal synthesis. Imaging identifies the inner membrane for tagged Crc1.
    Neither study tracks the ester across the peroxisomal or outer mitochondrial membrane.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[edge-018]
  - mechanistic_edges[edge-029]
  - mechanistic_edges[id=crc1-enables]
  - mechanistic_edges[id=crc1-location]
  - mechanistic_edges[id=crc1-activity-location]
  - mechanistic_edges[id=crc1-to-cat2]
  - mechanistic_edges[id=cat2-carnitine-return]
  - mechanistic_edges[id=crc1-shuttle-oxidation]
  - mechanistic_edges[id=cat2-shuttle-growth]
  evidence_ids:
  - native
  - yat1-deposit
  - yat1-primary-cds
  - s288c-yat1-comparison
  - fy23-gfp-imaging
  - fy23-deletion-rescue
  - yat1-submitochondrial-table
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - yat2-cenpk-extracts
  - yat2-construct-supplement
  - yat2-cytosolic-atlas
  - yat2-library-accession
  - cat2-ps142-fraction
  - cat2-oleate-product
  - cat2-carbon-source-start
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - yat1-isotonic-percent
  - predecessor
  - crc1-yeast-identity
  - cat2-yeast-identity
  - crc1-nh-localization
  - cat2-crc1-shuttle-growth
  - crc1-oleate-oxidation
  - crc1-acetylcarnitine-oxidation
  - crc1-exchange-tracer
  - carnitine-peroxisome-pools
  normalization_reason: The tracer and complementation results support distinct carrier
    and pathway roles. The two missing membrane passages still require direct evidence.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T021209Z-carnitine-assay-correction
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-carnitine-shuttle-localization
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-carnitine-shuttle-native-fractions
    finding_id: shuttle-membrane-transfer
actions:
- action_id: resolve-yat2-catalysis
  description: Seek an allele-identified Yat2 preparation and a donor/acceptor-specific
    product measurement with stated detection limits and positive controls. Test the
    contextual activity underlying the FY23 extract phenotype while retaining the
    two independent localization observations and the measured CEN.PK bounds.
  finding_ids:
  - yat2-catalysis
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-yat1-topology
  description: Seek direct membrane and sidedness measurements for Yat1 in an identified
    preparation. Retain the resolved DL-1 sequence and report the strain and construct
    used for each localization assay.
  finding_ids:
  - yat1-topology
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-shuttle-membrane-transfer
  description: Seek measurements that distinguish acetylcarnitine exit from peroxisomes
    and passage through the outer mitochondrial membrane. Keep labeled carnitine exchange,
    carbon dioxide formation, growth and whole-cell abundance separate.
  finding_ids:
  - shuttle-membrane-transfer
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
limitations:
- The 2008 Fig. 3 caption reverses the Yat1 and Cat2 panel letters. The Results, panel
  markings, and weak Yat1 signal support organelle association only.
- The genetic comparison does not measure Yat2 catalytic turnover or a particular
  carnitine flux.
- The deposited DL-1 sequence identifies the historical protein. The exact protein
  sequence expressed from each later plasmid was not reported.
- The 2001 FY23 figure measures total extract activity. The 2009 same-laboratory report
  provides neither underlying data, a detection limit nor strain assignments for those
  assays. The 2016 CEN.PK detection limit applies to its specified extract preparations.
- The 2000 Swiegers thesis addresses the earlier YAT1 screen and supplies no Yat2
  turnover result. The LoQAtE row describes tagged-protein localization, and the 2016
  supplement’s plate images report growth.
- The full-length and truncated YCAT constructs, carbon-source-dependent transcripts
  and current P32796 annotation support a downstream start. The protein N terminus
  of native peroxisomal Cat2 was not directly sequenced in these experiments. Elgersma’s
  Discussion says residue 24, while current P32796 places its second methionine at
  23.
- Kispál’s PSY 142 and Elgersma’s BJ1991 experiments differ in carbon source, preparation
  and readout. Residual activities do not identify Yat1 or Yat2. The FY23 negative
  result has no reported numerical detection limit and its two author sources describe
  the same experiment.
- The 1993 DL1 ratios are explicit in the publication Results represented in the retained
  source extract. The original table and figure pixels remain unverified.
- The Palmieri results were read from indexed publisher text. The PDF images remain
  unverified. The vesicle assay does not measure native membrane orientation or the
  exchange ratio.
- The 2026 study compared whole-cell metabolite pools with three biological replicates.
  Its reported acetylcarnitine log2 ratio of 0.18 falls below the stated magnitude
  threshold of 0.2 despite the schematic highlighting it. The comparison provides
  context only.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-yeast-carnitine-shuttle-native-fractions
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The localization and exchange studies used different tags. The whole-cell metabolite
  comparison is included only to assess the limits of the transport evidence.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
