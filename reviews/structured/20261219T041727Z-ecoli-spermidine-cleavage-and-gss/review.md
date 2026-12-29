# Scientific successor review of Spermidine Biosynthesis and Metabolism

- Review: 20261219T041727Z-ecoli-spermidine-cleavage-and-gss
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T04:17:22.861141Z
- Finished UTC: 2026-12-19T04:17:27.053804Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The revised E. coli graph identifies the four coding genes, distinguishes precursor processing from assembly, and connects the two Gss activities. Product inhibition and glutathione-dependent recovery are scoped to the assays. Extracellular MTR remains separate from the predicted transport steps.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d9ed5c4ba98ad58b13d6cece0005051e456b2347.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002097 | data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml | maintained | Spermidine Biosynthesis and Metabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | PathBank:SMP0002097 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | PathBank:SMP0002097 | 8448 passed, 3 skipped, 22 warnings in 7551.48s (2:05:51) |
| git diff --check | passed | True | PathBank:SMP0002097 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: PathBank:SMP0002097.

The revised E. coli graph identifies the four coding genes, distinguishes precursor processing from assembly, and connects the two Gss activities. Product inhibition and glutathione-dependent recovery are scoped to the assays. Extracellular MTR remains separate from the predicted transport steps.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: PathBank:SMP0002097.

The primary assays separate SAM decarboxylation from aminopropyl transfer and establish both products of the latter. Protein alignments, Pfs cleavage and separated Gss activities support the catalytic assignments. The transport evidence establishes extracellular recovery at compound-name resolution. Original scans, four additional journal PDFs and the 1973 transferase article refine the earlier abstract evidence. Six structural datasets distinguish assembly from ligand placement and mutant observations. The five ionic comparisons balance and expose two proton discrepancies in the source drawings. The Rhea transport citation is shared with the earlier export evidence.

### Explicit predecessor finding reassessment

completeness: concern. Targets: PathBank:SMP0002097.

Retain the major MTR transport finding. Direct hydrolysis, cytosolic fractionation and an extracellular endpoint narrow the source and destination. None traces the sugar through the intermediate compartment.

### Native and generated graph agreement

representation: supported. Targets: PathBank:SMP0002097.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### mtr-transport-mechanism: Extracellular MTR is observed while the periplasmic route and catalyst remain unresolved

major / open / confirmed; issue key: spermidine-ecoli-20261213-mtr-transport-mechanism.

Cytosolic MtnN in MC4100 and methyl-labeled MTR released by purified E. coli B enzyme support a source of the sugar. PathWhiz draws one node and BioPAX distinguishes the unlocalized product from cytosolic substrate. Rhea uses only relative sides and cites the same extracellular recovery experiment. The proton in the inner membrane model has no gene rule, and the porin alternatives apply to a different membrane. Neither tracer study resolves a periplasmic intermediate, a specific transporter or an energy source. The two transport roles and the link from MTA hydrolysis remain predictions.

## Recommended Actions And Acceptance Checks

### resolve-mtr-transport-mechanism

Seek strain-resolved evidence for the route from intracellular MTR to the culture medium. Check whether the measured pools distinguish cytosol, periplasm and extracellular medium, and whether the evidence identifies the carrier and coupling separately from effects on MTR production.

- Bind exact source files and claim-specific locators; separate extracellular accumulation from periplasmic transport.
- Record supported changes through native history and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 78 top-level edges and 76 references. The primary assays separate SAM decarboxylation from aminopropyl transfer and establish both products of the latter. Protein alignments, Pfs cleavage and separated Gss activities support the catalytic assignments. The transport evidence establishes extracellular recovery at compound-name resolution. |
| predecessor | reviews/structured/20261215T214147Z-ecoli-mtr-drawing-and-sam-interface/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the major MTR transport finding. Direct hydrolysis, cytosolic fractionation and an extracellular endpoint narrow the source and destination. None traces the sugar through the intermediate compartment. |
| projection | Final generated record page and KGX export for PathBank:SMP0002097; .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-energy-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The primary assays separate SAM decarboxylation from aminopropyl transfer and establish both products of the latter. Protein alignments, Pfs cleavage and separated Gss activities support the catalytic assignments. The transport evidence establishes extracellular recovery at compound-name resolution. |
| 1973-extracellular-mtr | PMID:4203512, DOI 10.1139/m73-217; Publisher-deposited Crossref DOI-filtered record, message.items[0].abstract, opening three sentences and remaining nutrient comparisons. PMID identity independently checked. | supports | Schroeder et al. used sulfate as external sulfur and identified methylthioribose in the E. coli culture medium by tracer and chromatography. The strain, anomer, route through the envelope and protein are unspecified. |
| go-extracellular-region | GO:0005576; QuickGO results[0], id, name, definition.text, aspect and isObsolete. | supports | GO:0005576 is the active cellular component outside the outermost structure of the cell. It matches the extracellular medium compartment. |
| native-mtr-compartments | PathBank:SMP0002097; BioPAX SmallMolecule subjects Compound/PW_C000855, Compound/PW_C000855_Cytosol and Compound/PW_C000855_Periplasmic_Space, along with Transport subject Transports/511. | supports | The three instances share a chemical reference. Only the two compartment-specific instances carry a cellularLocation, and Transport511 uses those two as its sides. The product’s unlocalized instance supports a name-level link to the physiological observation. |
| 2006-export-assay | PMID:16788729; Original PubMed XML, PubmedArticle selected by MedlineCitation/PMID=16788729, Article/Abstract/AbstractText. PMID:4203512 in the same saved XML has bibliographic data. | supports | The separate 2006 abstract studied radiolabeled methionine, plasmid-directed coliphage T3 SAM hydrolase and metK mutants. Enhanced extracellular MTR in that context is a compartment endpoint with distinct perturbations. |
| pwml-physical-instances | PathBank:PW002085; PathWhiz PW002085, visualization 1838. Reaction visualizations 20726 and 20729, transport visualization 965, subpathway visualization 566437 and their compound-locations. | supports | Pfs and Transport511 share location 71448. The SAM interface output uses 13486000; the SpeD input uses 71434. |
| mc4100-cytosol-method | PMID:18304323; Methods, Preparation of E. coli cytosolic lysate and Results for pooled rich/minimal data. | supports | Cytosolic-fraction proteomics of MC4100 identifies proteins in a biochemical fraction; neither metabolite flux nor SpeD maturity is resolved. |
| mc4100-sped-metk | DOI:10.1186/1471-2164-9-102; Original Supplementary Table S2, Sheet1, rows 126 and 411. | supports | MetK and SpeD were detected with 27 and 10 parent ions respectively. The P09159 SpeD accession is a secondary accession of Swiss-Prot P0A7F6. |
| mg1655-sped | Entrez:947719; Entrezgene, Gene-track_geneid, organism, Gene-ref, locus tag, peptide commentary and Swiss-Prot accession. Compare reciprocal GeneID and RefSeq links. | supports | In MG1655, b0120 (speD) links NP_414662.1 to P0A7F6. The gene assignment does not transfer measurements from other strains to MG1655. |
| mg1655-spee | Entrez:947726; Entrezgene, Gene-track_geneid, organism, Gene-ref, locus tag, peptide commentary and Swiss-Prot accession. Compare reciprocal GeneID and RefSeq links. | supports | In MG1655, b0121 (speE) links NP_414663.1 to P09158. The gene assignment does not transfer measurements from other strains to MG1655. |
| mg1655-mtn | Entrez:948542; Entrezgene, Gene-track_geneid, organism, Gene-ref, locus tag, peptide commentary and Swiss-Prot accession. Compare reciprocal GeneID and RefSeq links. | supports | In MG1655, b0159 (mtn) links NP_414701.1 to P0AF12. The gene assignment does not transfer measurements from other strains to MG1655. |
| mg1655-gss | Entrez:947474; Entrezgene, Gene-track_geneid, organism, Gene-ref, locus tag, peptide commentary and Swiss-Prot accession. Compare reciprocal GeneID and RefSeq links. | supports | In MG1655, b2988 (gss) links NP_417462.1 to P0AES0. The gene assignment does not transfer measurements from other strains to MG1655. |
| ionic-15982 | RHEA:15982; Rhea RDF selection, master 15981, direction 15982, substrate and product side links and compound records. Compare the native structures and ChEBI 255. | supports | The SpeD comparison consumes one proton and converts the SAM cation to a doubly charged aminopropyl donor and CO₂. The native donor has only the sulfonium charge. |
| ionic-12722 | RHEA:12722; Rhea RDF selection, master 12721, direction 12722, substrate and product side links and compound records. Compare the native structures and ChEBI 255. | supports | The donor and putrescine dications yield MTA, a proton and spermidine trication. The less protonated source forms also balance. |
| ionic-13618 | RHEA:13618; Rhea RDF selection, master 13617, direction 13618, substrate and product side links and compound records. Compare the native structures and ChEBI 255. | supports | The MTA hydrolase consumes water and releases adenine and CHEBI:78440. The anomeric center is unspecified in that product. The map specifies it but omits four centers in MTA. |
| ionic-21273 | RHEA:21273; Rhea RDF selection, master 21272, direction 21273, substrate and product side links and compound records. Compare the native structures and ChEBI 255. | supports | The ionic Gss reaction uses ATP, glutathione and spermidine and produces the dicationic conjugate, ADP, hydrogenphosphate and a proton. The source drawing instead leaves a positive charge and a hydrogen in excess on the product side. |
| ionic-17174 | RHEA:17174; Rhea RDF selection, master 17173, direction 17174, substrate and product side links and compound records. Compare the native structures and ChEBI 255. | supports | Hydrolysis returns spermidine and glutathione. Combining the balanced ligation and hydrolysis equations cancels the two substrates and the conjugate and leaves ATP hydrolysis. |
| relative-sides | RHEA:34956; Original Rhea 142 RDF, 34955_L and 34955_R, compound 16431, relative locations and citation for 34955–34958. | supports | The outward equation uses one neutral MTR on each side. The master and its three forms cite the same paper on extracellular MTR. They provide no independent localization of a periplasmic intermediate. |
| operon-1986 | PMID:3526348; PMC386433, scanned pp. 6040–6044, assays, Fig. 1, Tables 2 and 4 and Note Added in Proof. | supports | The two assays measure different radiolabeled products. Deletions and plasmid complementation separate the enzyme activities. The note revises the translation assignment for the mature transferase. |
| operon-1987 | DOI:10.1016/s0021-9258(18)47692-2; JBC pp. 16037–16040, Figs. 1–4, coding intervals, N termini and pulse–chase controls. | supports | The 30 underlined residues identify P09158 after initiator removal. In plasmid-bearing cells the SpeD precursor gave two labeled chains. The termini place the cleavage after Lys111. The labeling experiment does not establish self-processing chemistry. |
| sped-carbonyl | DOI:10.1016/s0021-9258(18)33678-0; JBC pp. 12063–12068 including miniprint. Tables I and III, metal and inhibition results, Figs. 2 and 4–6. | supports | Carboxyl label was lost and methyl label retained upon trapping. The authors report product inhibition and activation by alternative metals. Their 17 kDa denominator explains how the early estimate of six arose. |
| sped-mature | PMID:3546296; PubMed abstract, gel filtration, reductive labeling and subunit interpretation. | supports | The apparent native mass, equimolar chains and approximately four labeled equivalents support four processed pairs, resolving the historical subunit count separately from the source proenzyme label. |
| sped-metal | PMID:17567041; PubMed abstract, cation comparison and KCl-dependent Hill slopes. | supports | Cooperativity changed with salt. The measured slopes cannot be read as the number of bound metal ions. |
| spee-tracers | PMID:4572733; JBC pp. 2480–2486, sedimentation, Table II A–C, substrate replacement, donor kinetics and inhibition assays. | supports | Purified E. coli W transferase used decarboxylated SAM and putrescine. Ordinary SAM did not substitute. The reported 2.2 μM donor constant concerns decarboxylated SAM. Adding either product lowered the measured activity in separate assays. |
| spee-loop | PMID:23001854; Europe PMC abstract, opening substrate description and Asp158 and Asp161 results. | supports | The recombinant study names the decarboxylated donor and reports loss of activity for two alanine variants. Its abstract cannot resolve the substrate assignment of the separate 84.98 μM annotation. |
| spee-kinetics | UniProtKB:P09158; comments[6].kineticParameters.michaelisConstants, features, N terminus and sequence at residues 158–165. | supports | The donor label on the 2.2 μM entry differs from the original assay. The other numerical entries have been kept distinct by cited paper. |
| pfs-biochemistry | PMID:3911944; PMC1152884, E. coli B purification, N-glycosidic cleavage assay, Tables 1 and 3 and substrate dependence. | supports | Methyl-labeled MTA released labeled sugar. The same preparation processed S-adenosylhomocysteine. Adenine weakly inhibited MTA cleavage at the reported substrate concentration. |
| pfs-active-sites | PMID:11591349; Europe PMC abstract, adenine occupancy and dimer contacts. | supports | The common base in the dimer cannot identify which nucleoside supplied it. |
| pfs-cloning | PMID:9524204; PubMed abstract, expression of the complete pfs gene and enzyme identification. | supports | Cloning and activity link pfs to the dual nucleosidase. The modern mtn and mtnN names refer to this gene product. |
| pfs-deletion | PMID:8941345; PubMed abstract, deletion and MTA kinetics. | supports | The protein lacking the first eight residues has its own apparent substrate constant. This is a different construct from the full-length enzyme. |
| gss-two-functions | DOI:10.1074/jbc.270.23.14031; JBC pp. 14031–14041, Fig. 3 peptides, pp. 14035 and 14037 kinetics, Table II and Figs. 5–7. | supports | Four peptide stretches match 79 positions of P0AES0. Both separated forms retained hydrolysis, but only intact protein retained ligation. The screen grouped putrescine with the five-carbon diamine. The original assay accounts for five of seven annotated substrate constants. |
| gss-fragments | DOI:10.1074/jbc.272.4.2429; JBC pp. 2429–2436, pAMID construct, Fig. 1 and Tables I and II. | supports | The amidase preparation spans 1–225 followed by GV. The ligase preparation spans 189–619. The full and shortened forms have distinct turnover and substrate constants. The analogue panel uses different substrates. |
| gss-burst | PMID:9398217; Europe PMC abstract, combined activation condition, surrogate ester and Cys59 variant. | supports | Burst kinetics on a surrogate and mutagenesis support an intermediate. GSH and ATP–Mg were combined in the reported activation measurement. |
| gss-structure | PMID:17124497; Full article, Methods, domain organization, solution mass, Table 1 and Fig. 5C. | supports | The solution mass supports a dimer. Two wild-type substrate constants match the later values grouped in the protein entry. The doubly linked GSH pose may be unproductive. |
| gss-product | PMID:21226054; PMC3064834, full-length and 1–197 C59A proteins, Tables I–II and Figs. 1–4. | supports | The authors distinguish the mutant complex from a proposed hydrolytic intermediate. The two structures provide complementary ligand observations. |
| gss-oxidation | PMID:20530482; PMC2919097, Results after Fig. 3, Cys59 analysis at Fig. 4C and mutant growth comparisons. | supports | Peroxide preferentially inhibited amidase. Glutathione restored about 80% of activity after peroxide removal. The mutant phenotypes depend on the genetic background. |
| gss-combined-annotation | UniProtKB:P0AES0; comments[4], kineticParameters, seven Michaelis constants and turnover note. See U23148 link and sequence. | supports | Each constant carries both references. Original 1995 measurements account for the pH-specific values. The 2006 wild-type row gives the separate 218 and 76 μM values. |
| fraction-proteins | DOI:10.1186/1471-2164-9-102; Additional file 2, Sheet1 rows 126, 411, 529, 538 and 582, identities, parent ion counts and scores. | supports | The MC4100 cytosolic fraction contained MetK, SpeD, Pfs, Gss and SpeE. The table reports proteins, without resolving maturation, assemblies or specific metabolite transfer. |
| model-3o4f | DOI:10.2210/pdb3o4f/pdb; PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site and ligand records. Compare the reviewed protein sequence. | supports | Four SpeE dimers, each chain with an N-terminal His extension. The sulfate sites cannot identify substrate binding. |
| model-1jys | DOI:10.2210/pdb1jys/pdb; PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site and ligand records. Compare the reviewed protein sequence. | supports | The extended Pfs chains align to the protein identified by the older P24247 accession. Adenine is present in both sites. |
| model-2io7 | DOI:10.2210/pdb2io7/pdb; PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site and ligand records. Compare the reviewed protein sequence. | supports | Both full-length Gss chains contain bound nucleotide analogue and two magnesium ions per chain. |
| model-2io9 | DOI:10.2210/pdb2io9/pdb; PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site and ligand records. Compare the reviewed protein sequence. | supports | Each full-length chain has two magnesium ions, ADP and glutathione linked to Cys338 and Lys607. |
| model-3a2y | DOI:10.2210/pdb3a2y/pdb; PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site and ligand records. Compare the reviewed protein sequence. | supports | The C59A 1–197 construct binds Gsp. Author monomer and software dimer differ. The expression tag is outside the deposited polymer. |
| model-3o98 | DOI:10.2210/pdb3o98/pdb; PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site and ligand records. Compare the reviewed protein sequence. | supports | Both full-length chains are C59A and bind ADP. Gsp is present at chain A only. |
| model-envelope | BiGG:iML1515; Original model JSON, reactions[1511, 2407, 2305, 2390], metabolite identities, bounds, annotations and gene rules. | supports | MTAN uses b0159. The outward inner step adds one proton without a gene rule. The outer step is reversible and contains only MTR despite its name. Four alternative porins occur in that outer rule. The extracellular exchange is a boundary term. |
| operon-original-pages | https://pmc.ncbi.nlm.nih.gov/articles/PMC386433/; Original page images 6040–6044 and source manifest. Compare Tables 2, 4A and 4B and the Note Added in Proof at the foot of p. 6044. | supports | The extract data distinguish double losses from preparations retaining either activity. The note at the end supersedes the proposed start for the mature SpeE sequence in the main text. |
| pfs-original-pages | https://pmc.ncbi.nlm.nih.gov/articles/PMC1152884/; Original page images 335–341 and source manifest. See p. 336 for assay and p. 339 for Table 3. | supports | The 216 μM value for adenine is a half-inhibition concentration at 0.7 μM MTA. It cannot be read as a binding constant or in vivo concentration. |
| gss-original-figures | https://pmc.ncbi.nlm.nih.gov/articles/PMC3064834/; Original images of Figures 1–4 and source manifest. Compare Fig. 2A with Fig. 2B and the construct descriptions. | supports | The structure has alanine at position 59. The proposed chemistry invokes cysteine. The drawings represent different claims about binding and cleavage. |
| pfs-medium-recheck | PMID:16788729; PubMed XML, AbstractText, isotope and extracellular product comparison for the SAMase plasmids and metK mutants. Compare the citation on RHEA:34956. | supports | The perturbation changed extracellular recovery of MTR. It did not isolate the periplasmic pool or identify a transporter. The Rhea family points back to this experiment. |

## Limits And Additional Notes

- The recoverable 1973 primary evidence is the publisher-deposited author abstract. The study’s original pages, strain identity, quantitative detection procedures and product-anomer assignment remain unverified.
- The observation traces the named extracellular product. Its origin in specific PathBank reaction 5167, passage through the modeled periplasmic state, and transporter identity or coupling require independent measurements.
- The 2006 overproduction experiment is retained at its reported perturbation scope. The present correction does not transfer either experiment to K-12, BW25113 or an exact stereochemical structure.
- MC4100 cytosolic-fraction recovery of MetK and SpeD establishes coexistence in the measured fraction. It does not establish direct transfer from the abstract PathBank SAM interface or assign the maturation state of the detected SpeD protein.
- Measurements span several strains and recombinant proteins. Four MG1655 coding assignments do not transfer those assays to that strain. The 1987 cleavage-site assignment does not establish the chemical mechanism of processing.
- The separate 2013 SpeE kinetic table and the 2006 Gss sedimentation supplement were unavailable. The original Gss article reports solution mass. Substrate poses in the linked and C59A complexes do not establish productive geometry.
- Anomer and charge comparisons preserve the different chemical forms. Net ATP hydrolysis follows by adding balanced equations, without a measured rate for simultaneous cycling.
- Methylthioribose recovery in the medium is supported. The intermediate pool and membrane-specific transport assignments are predictions.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T041727Z-ecoli-spermidine-cleavage-and-gss
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Spermidine Biosynthesis and Metabolism
started_at: '2026-12-19T04:17:22.861141Z'
finished_at: '2026-12-19T04:17:27.053804Z'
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
summary: The revised E. coli graph identifies the four coding genes, distinguishes
  precursor processing from assembly, and connects the two Gss activities. Product
  inhibition and glutathione-dependent recovery are scoped to the assays. Extracellular
  MTR remains separate from the predicted transport steps.
source:
  git_revision: d9ed5c4ba98ad58b13d6cece0005051e456b2347
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: e240aeaf81066e51df2016fc9fde2bdb720c81aa75b3e3f714c71bf5394f276b
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 2579f83ff5e66735eeefd70018ef093db18f83285db92b66f01c99746a9aa36a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 1bee30ff579ad25c1adce8f3c5ff58dd1484661e2a2ce2c43c50b1ffda87a8e4
    role: context
  - path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    sha256: 93e9a2240378c43a7d135e322219afc66caa74cc0f7f4caf3fe169230f6b4b39
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-energy-application.json
    sha256: a511f126d93ae2b6239a5cd969f6e8b97091ff3427e640d2d39e21927e8bd11c
    role: context
  - path: reviews/structured/20261215T214147Z-ecoli-mtr-drawing-and-sam-interface/review.yaml
    sha256: 472a86b9ac1e398f9deefd2058ef026a7d43fca26e40e44b1887759cd5592e87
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
- target_id: PathBank:SMP0002097
  path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
  label: Spermidine Biosynthesis and Metabolism
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002097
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
  - PathBank:SMP0002097
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002097
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7551.48s (2:05:51)
  target_ids:
  - PathBank:SMP0002097
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002097
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: supports
  snapshot_sha256: 93e9a2240378c43a7d135e322219afc66caa74cc0f7f4caf3fe169230f6b4b39
  summary: The record has 78 top-level edges and 76 references. The primary assays
    separate SAM decarboxylation from aminopropyl transfer and establish both products
    of the latter. Protein alignments, Pfs cleavage and separated Gss activities support
    the catalytic assignments. The transport evidence establishes extracellular recovery
    at compound-name resolution.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-ecoli-mtr-drawing-and-sam-interface/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: context_only
  snapshot_sha256: 472a86b9ac1e398f9deefd2058ef026a7d43fca26e40e44b1887759cd5592e87
  summary: Retain the major MTR transport finding. Direct hydrolysis, cytosolic fractionation
    and an extracellular endpoint narrow the source and destination. None traces the
    sugar through the intermediate compartment.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for PathBank:SMP0002097
  locator: .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-output-checks.json
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-energy-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: supports
  snapshot_sha256: a511f126d93ae2b6239a5cd969f6e8b97091ff3427e640d2d39e21927e8bd11c
  summary: The primary assays separate SAM decarboxylation from aminopropyl transfer
    and establish both products of the latter. Protein alignments, Pfs cleavage and
    separated Gss activities support the catalytic assignments. The transport evidence
    establishes extracellular recovery at compound-name resolution.
- evidence_id: 1973-extracellular-mtr
  kind: primary_source
  reference: PMID:4203512, DOI 10.1139/m73-217
  locator: Publisher-deposited Crossref DOI-filtered record, message.items[0].abstract,
    opening three sentences and remaining nutrient comparisons. PMID identity independently
    checked.
  summary: Schroeder et al. used sulfate as external sulfur and identified methylthioribose
    in the E. coli culture medium by tracer and chromatography. The strain, anomer,
    route through the envelope and protein are unspecified.
  snapshot_sha256: 87691cc227005340e683b38f511d3e1bc00f2556d245d84e961e92f81305e512
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: go-extracellular-region
  kind: database
  reference: GO:0005576
  locator: QuickGO results[0], id, name, definition.text, aspect and isObsolete.
  summary: GO:0005576 is the active cellular component outside the outermost structure
    of the cell. It matches the extracellular medium compartment.
  snapshot_sha256: 76d6529047cd0d6de6c3562e2a0f5175d2b251ef2e20204bca953079fbaa4f6b
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: native-mtr-compartments
  kind: database
  reference: PathBank:SMP0002097
  locator: BioPAX SmallMolecule subjects Compound/PW_C000855, Compound/PW_C000855_Cytosol
    and Compound/PW_C000855_Periplasmic_Space, along with Transport subject Transports/511.
  summary: The three instances share a chemical reference. Only the two compartment-specific
    instances carry a cellularLocation, and Transport511 uses those two as its sides.
    The product’s unlocalized instance supports a name-level link to the physiological
    observation.
  snapshot_sha256: 03524344c6d1ba883c1fce39a48f852a1f92c3440542ccfe81d141ff9e862bf2
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 2006-export-assay
  kind: primary_source
  reference: PMID:16788729
  locator: Original PubMed XML, PubmedArticle selected by MedlineCitation/PMID=16788729,
    Article/Abstract/AbstractText. PMID:4203512 in the same saved XML has bibliographic
    data.
  summary: The separate 2006 abstract studied radiolabeled methionine, plasmid-directed
    coliphage T3 SAM hydrolase and metK mutants. Enhanced extracellular MTR in that
    context is a compartment endpoint with distinct perturbations.
  snapshot_sha256: 933b4c694612a47bcaaeb1b5db2bd3df2a1ce4804f0737cc5f339afa3a962bd4
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pwml-physical-instances
  kind: database
  reference: PathBank:PW002085
  locator: PathWhiz PW002085, visualization 1838. Reaction visualizations 20726 and
    20729, transport visualization 965, subpathway visualization 566437 and their
    compound-locations.
  snapshot_sha256: eb46124c7cbbf84cfa8d19183ec548b490070a51b1e6aa200a66773a08bee942
  support: supports
  summary: Pfs and Transport511 share location 71448. The SAM interface output uses
    13486000; the SpeD input uses 71434.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: mc4100-cytosol-method
  kind: primary_source
  reference: PMID:18304323
  locator: Methods, Preparation of E. coli cytosolic lysate and Results for pooled
    rich/minimal data.
  snapshot_sha256: f046cf56e678e298ad420e6d130306663768a4d09c053c29441f11b0d7f2d599
  support: supports
  summary: Cytosolic-fraction proteomics of MC4100 identifies proteins in a biochemical
    fraction; neither metabolite flux nor SpeD maturity is resolved.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: mc4100-sped-metk
  kind: primary_source
  reference: DOI:10.1186/1471-2164-9-102
  locator: Original Supplementary Table S2, Sheet1, rows 126 and 411.
  snapshot_sha256: 99661bdd916d25344a85bdd2c15eb459cea9e1511a29c6f1d123517e492137b0
  support: supports
  summary: MetK and SpeD were detected with 27 and 10 parent ions respectively. The
    P09159 SpeD accession is a secondary accession of Swiss-Prot P0A7F6.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: mg1655-sped
  kind: database
  reference: Entrez:947719
  locator: Entrezgene, Gene-track_geneid, organism, Gene-ref, locus tag, peptide commentary
    and Swiss-Prot accession. Compare reciprocal GeneID and RefSeq links.
  snapshot_sha256: c3ef4b8650cf6e8f095f406c06103bcf74d8dca653dde9310b94d4790ef5e964
  support: supports
  summary: In MG1655, b0120 (speD) links NP_414662.1 to P0A7F6. The gene assignment
    does not transfer measurements from other strains to MG1655.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: mg1655-spee
  kind: database
  reference: Entrez:947726
  locator: Entrezgene, Gene-track_geneid, organism, Gene-ref, locus tag, peptide commentary
    and Swiss-Prot accession. Compare reciprocal GeneID and RefSeq links.
  snapshot_sha256: 112f483afc36532b3a973e74f45e27783ba5b514ee34f950db1955d0b139073c
  support: supports
  summary: In MG1655, b0121 (speE) links NP_414663.1 to P09158. The gene assignment
    does not transfer measurements from other strains to MG1655.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: mg1655-mtn
  kind: database
  reference: Entrez:948542
  locator: Entrezgene, Gene-track_geneid, organism, Gene-ref, locus tag, peptide commentary
    and Swiss-Prot accession. Compare reciprocal GeneID and RefSeq links.
  snapshot_sha256: d04820c7a1fcd6bc483a34df9c16e563ec24ca5f217afcb3ff8be57318367807
  support: supports
  summary: In MG1655, b0159 (mtn) links NP_414701.1 to P0AF12. The gene assignment
    does not transfer measurements from other strains to MG1655.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: mg1655-gss
  kind: database
  reference: Entrez:947474
  locator: Entrezgene, Gene-track_geneid, organism, Gene-ref, locus tag, peptide commentary
    and Swiss-Prot accession. Compare reciprocal GeneID and RefSeq links.
  snapshot_sha256: 679a6913f71a8a4f01c1c874dd4d703ff0ab43fee0628ffbd99ea4cce1d88e84
  support: supports
  summary: In MG1655, b2988 (gss) links NP_417462.1 to P0AES0. The gene assignment
    does not transfer measurements from other strains to MG1655.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: ionic-15982
  kind: database
  reference: RHEA:15982
  locator: Rhea RDF selection, master 15981, direction 15982, substrate and product
    side links and compound records. Compare the native structures and ChEBI 255.
  snapshot_sha256: 38f5c2ae0632e83431a05ae8ba57267c294f41417ec5688538ef4f6b4147e710
  support: supports
  summary: The SpeD comparison consumes one proton and converts the SAM cation to
    a doubly charged aminopropyl donor and CO₂. The native donor has only the sulfonium
    charge.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: ionic-12722
  kind: database
  reference: RHEA:12722
  locator: Rhea RDF selection, master 12721, direction 12722, substrate and product
    side links and compound records. Compare the native structures and ChEBI 255.
  snapshot_sha256: 38f5c2ae0632e83431a05ae8ba57267c294f41417ec5688538ef4f6b4147e710
  support: supports
  summary: The donor and putrescine dications yield MTA, a proton and spermidine trication.
    The less protonated source forms also balance.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: ionic-13618
  kind: database
  reference: RHEA:13618
  locator: Rhea RDF selection, master 13617, direction 13618, substrate and product
    side links and compound records. Compare the native structures and ChEBI 255.
  snapshot_sha256: 38f5c2ae0632e83431a05ae8ba57267c294f41417ec5688538ef4f6b4147e710
  support: supports
  summary: The MTA hydrolase consumes water and releases adenine and CHEBI:78440.
    The anomeric center is unspecified in that product. The map specifies it but omits
    four centers in MTA.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: ionic-21273
  kind: database
  reference: RHEA:21273
  locator: Rhea RDF selection, master 21272, direction 21273, substrate and product
    side links and compound records. Compare the native structures and ChEBI 255.
  snapshot_sha256: 38f5c2ae0632e83431a05ae8ba57267c294f41417ec5688538ef4f6b4147e710
  support: supports
  summary: The ionic Gss reaction uses ATP, glutathione and spermidine and produces
    the dicationic conjugate, ADP, hydrogenphosphate and a proton. The source drawing
    instead leaves a positive charge and a hydrogen in excess on the product side.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: ionic-17174
  kind: database
  reference: RHEA:17174
  locator: Rhea RDF selection, master 17173, direction 17174, substrate and product
    side links and compound records. Compare the native structures and ChEBI 255.
  snapshot_sha256: 38f5c2ae0632e83431a05ae8ba57267c294f41417ec5688538ef4f6b4147e710
  support: supports
  summary: Hydrolysis returns spermidine and glutathione. Combining the balanced ligation
    and hydrolysis equations cancels the two substrates and the conjugate and leaves
    ATP hydrolysis.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: relative-sides
  kind: database
  reference: RHEA:34956
  locator: Original Rhea 142 RDF, 34955_L and 34955_R, compound 16431, relative locations
    and citation for 34955–34958.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The outward equation uses one neutral MTR on each side. The master and
    its three forms cite the same paper on extracellular MTR. They provide no independent
    localization of a periplasmic intermediate.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: operon-1986
  kind: primary_source
  reference: PMID:3526348
  locator: PMC386433, scanned pp. 6040–6044, assays, Fig. 1, Tables 2 and 4 and Note
    Added in Proof.
  snapshot_sha256: c7a6a74a320c77b26d2b0e5802230c7b7a94ce2741814f4277de9df88f7ff266
  support: supports
  summary: The two assays measure different radiolabeled products. Deletions and plasmid
    complementation separate the enzyme activities. The note revises the translation
    assignment for the mature transferase.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: operon-1987
  kind: primary_source
  reference: DOI:10.1016/s0021-9258(18)47692-2
  locator: JBC pp. 16037–16040, Figs. 1–4, coding intervals, N termini and pulse–chase
    controls.
  snapshot_sha256: 8ae0cc06e3bf496716e6ec9906bce3e02ff60cd5dd5a4ab311126c028ff7481c
  support: supports
  summary: The 30 underlined residues identify P09158 after initiator removal. In
    plasmid-bearing cells the SpeD precursor gave two labeled chains. The termini
    place the cleavage after Lys111. The labeling experiment does not establish self-processing
    chemistry.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: sped-carbonyl
  kind: primary_source
  reference: DOI:10.1016/s0021-9258(18)33678-0
  locator: JBC pp. 12063–12068 including miniprint. Tables I and III, metal and inhibition
    results, Figs. 2 and 4–6.
  snapshot_sha256: 90019fdf1e8dd54a38243a9fd8d775077a5c0a71dd651df3a09337bf74a87c25
  support: supports
  summary: Carboxyl label was lost and methyl label retained upon trapping. The authors
    report product inhibition and activation by alternative metals. Their 17 kDa denominator
    explains how the early estimate of six arose.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: sped-mature
  kind: primary_source
  reference: PMID:3546296
  locator: PubMed abstract, gel filtration, reductive labeling and subunit interpretation.
  snapshot_sha256: c26d085c872848b4bc412d07e5ff5bafb7cc62f7c2b23142e48e843e26491f73
  support: supports
  summary: The apparent native mass, equimolar chains and approximately four labeled
    equivalents support four processed pairs, resolving the historical subunit count
    separately from the source proenzyme label.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: sped-metal
  kind: primary_source
  reference: PMID:17567041
  locator: PubMed abstract, cation comparison and KCl-dependent Hill slopes.
  snapshot_sha256: c26d085c872848b4bc412d07e5ff5bafb7cc62f7c2b23142e48e843e26491f73
  support: supports
  summary: Cooperativity changed with salt. The measured slopes cannot be read as
    the number of bound metal ions.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: spee-tracers
  kind: primary_source
  reference: PMID:4572733
  locator: JBC pp. 2480–2486, sedimentation, Table II A–C, substrate replacement,
    donor kinetics and inhibition assays.
  snapshot_sha256: 6e6d38cda5958036e853de332fcaec9c2d2912f64db5972745ef9b80ae4aa6e8
  support: supports
  summary: Purified E. coli W transferase used decarboxylated SAM and putrescine.
    Ordinary SAM did not substitute. The reported 2.2 μM donor constant concerns decarboxylated
    SAM. Adding either product lowered the measured activity in separate assays.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: spee-loop
  kind: primary_source
  reference: PMID:23001854
  locator: Europe PMC abstract, opening substrate description and Asp158 and Asp161
    results.
  snapshot_sha256: a7e7a66306b314b9e361766b8c000ff404f3751ddeee5b3c045a646a091bc193
  support: supports
  summary: The recombinant study names the decarboxylated donor and reports loss of
    activity for two alanine variants. Its abstract cannot resolve the substrate assignment
    of the separate 84.98 μM annotation.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: spee-kinetics
  kind: database
  reference: UniProtKB:P09158
  locator: comments[6].kineticParameters.michaelisConstants, features, N terminus
    and sequence at residues 158–165.
  snapshot_sha256: 392e9fcaf71deb186e60880ad471ddb06d0991c83374711a854fd8aa80d54b59
  support: supports
  summary: The donor label on the 2.2 μM entry differs from the original assay. The
    other numerical entries have been kept distinct by cited paper.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: pfs-biochemistry
  kind: primary_source
  reference: PMID:3911944
  locator: PMC1152884, E. coli B purification, N-glycosidic cleavage assay, Tables
    1 and 3 and substrate dependence.
  snapshot_sha256: 835e4cffccf382b8686bd43d01e676bc4d9ef2d8b40b5b4e65c993901ea3f01e
  support: supports
  summary: Methyl-labeled MTA released labeled sugar. The same preparation processed
    S-adenosylhomocysteine. Adenine weakly inhibited MTA cleavage at the reported
    substrate concentration.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: pfs-active-sites
  kind: primary_source
  reference: PMID:11591349
  locator: Europe PMC abstract, adenine occupancy and dimer contacts.
  snapshot_sha256: 83596874f308686d84ea46bd38e26995ab1c02eb6a27068a07863141508cd9a6
  support: supports
  summary: The common base in the dimer cannot identify which nucleoside supplied
    it.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: pfs-cloning
  kind: primary_source
  reference: PMID:9524204
  locator: PubMed abstract, expression of the complete pfs gene and enzyme identification.
  snapshot_sha256: 933b4c694612a47bcaaeb1b5db2bd3df2a1ce4804f0737cc5f339afa3a962bd4
  support: supports
  summary: Cloning and activity link pfs to the dual nucleosidase. The modern mtn
    and mtnN names refer to this gene product.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: pfs-deletion
  kind: primary_source
  reference: PMID:8941345
  locator: PubMed abstract, deletion and MTA kinetics.
  snapshot_sha256: 933b4c694612a47bcaaeb1b5db2bd3df2a1ce4804f0737cc5f339afa3a962bd4
  support: supports
  summary: The protein lacking the first eight residues has its own apparent substrate
    constant. This is a different construct from the full-length enzyme.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: gss-two-functions
  kind: primary_source
  reference: DOI:10.1074/jbc.270.23.14031
  locator: JBC pp. 14031–14041, Fig. 3 peptides, pp. 14035 and 14037 kinetics, Table
    II and Figs. 5–7.
  snapshot_sha256: 3817b6fe20f088b073151fe8b68e6d211f035bd658fc2b01eade55001446186e
  support: supports
  summary: Four peptide stretches match 79 positions of P0AES0. Both separated forms
    retained hydrolysis, but only intact protein retained ligation. The screen grouped
    putrescine with the five-carbon diamine. The original assay accounts for five
    of seven annotated substrate constants.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: gss-fragments
  kind: primary_source
  reference: DOI:10.1074/jbc.272.4.2429
  locator: JBC pp. 2429–2436, pAMID construct, Fig. 1 and Tables I and II.
  snapshot_sha256: 8fda4c371c88bd5e53a128b0e1a3fb075b3fabb37801e6937e2e437e3949e31c
  support: supports
  summary: The amidase preparation spans 1–225 followed by GV. The ligase preparation
    spans 189–619. The full and shortened forms have distinct turnover and substrate
    constants. The analogue panel uses different substrates.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: gss-burst
  kind: primary_source
  reference: PMID:9398217
  locator: Europe PMC abstract, combined activation condition, surrogate ester and
    Cys59 variant.
  snapshot_sha256: cc96f2c9abc1269cbb0bae047000250f89f3deb47b26f7e11e424206c59880fd
  support: supports
  summary: Burst kinetics on a surrogate and mutagenesis support an intermediate.
    GSH and ATP–Mg were combined in the reported activation measurement.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: gss-structure
  kind: primary_source
  reference: PMID:17124497
  locator: Full article, Methods, domain organization, solution mass, Table 1 and
    Fig. 5C.
  snapshot_sha256: 1448216e66cc909115aecfc0ba9f69cf23ff09e26f6bc702225d30218b2ae635
  support: supports
  summary: The solution mass supports a dimer. Two wild-type substrate constants match
    the later values grouped in the protein entry. The doubly linked GSH pose may
    be unproductive.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: gss-product
  kind: primary_source
  reference: PMID:21226054
  locator: PMC3064834, full-length and 1–197 C59A proteins, Tables I–II and Figs.
    1–4.
  snapshot_sha256: 829fb5be47b21b1348962e82d502102fecf6969230ca44b9360d33317d7250d1
  support: supports
  summary: The authors distinguish the mutant complex from a proposed hydrolytic intermediate.
    The two structures provide complementary ligand observations.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: gss-oxidation
  kind: primary_source
  reference: PMID:20530482
  locator: PMC2919097, Results after Fig. 3, Cys59 analysis at Fig. 4C and mutant
    growth comparisons.
  snapshot_sha256: d878ba81d7746a6cfa196294911ca9c51c6f824c8babf4b63662114bc60f3d36
  support: supports
  summary: Peroxide preferentially inhibited amidase. Glutathione restored about 80%
    of activity after peroxide removal. The mutant phenotypes depend on the genetic
    background.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: gss-combined-annotation
  kind: database
  reference: UniProtKB:P0AES0
  locator: comments[4], kineticParameters, seven Michaelis constants and turnover
    note. See U23148 link and sequence.
  snapshot_sha256: 6f48e71066f7f319d8d6d3992aaa1551f59352deebc729576189ec7e1d48ffd4
  support: supports
  summary: Each constant carries both references. Original 1995 measurements account
    for the pH-specific values. The 2006 wild-type row gives the separate 218 and
    76 μM values.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: fraction-proteins
  kind: primary_source
  reference: DOI:10.1186/1471-2164-9-102
  locator: Additional file 2, Sheet1 rows 126, 411, 529, 538 and 582, identities,
    parent ion counts and scores.
  snapshot_sha256: 99661bdd916d25344a85bdd2c15eb459cea9e1511a29c6f1d123517e492137b0
  support: supports
  summary: The MC4100 cytosolic fraction contained MetK, SpeD, Pfs, Gss and SpeE.
    The table reports proteins, without resolving maturation, assemblies or specific
    metabolite transfer.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: model-3o4f
  kind: database
  reference: DOI:10.2210/pdb3o4f/pdb
  locator: PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site
    and ligand records. Compare the reviewed protein sequence.
  snapshot_sha256: c3e83e082b74e64e0386f44ff204868956ef803ae5fc5272cfab59c7cdfd1b13
  support: supports
  summary: Four SpeE dimers, each chain with an N-terminal His extension. The sulfate
    sites cannot identify substrate binding.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: model-1jys
  kind: database
  reference: DOI:10.2210/pdb1jys/pdb
  locator: PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site
    and ligand records. Compare the reviewed protein sequence.
  snapshot_sha256: 6808a079c87a63f1799110ed05e02dd6ba00b708067763d5b75fefddae3e0d61
  support: supports
  summary: The extended Pfs chains align to the protein identified by the older P24247
    accession. Adenine is present in both sites.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: model-2io7
  kind: database
  reference: DOI:10.2210/pdb2io7/pdb
  locator: PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site
    and ligand records. Compare the reviewed protein sequence.
  snapshot_sha256: 6b662909ac999c712eaeb2d901ebaf2699776ca864bff58dc109ef9dcdae7b0c
  support: supports
  summary: Both full-length Gss chains contain bound nucleotide analogue and two magnesium
    ions per chain.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: model-2io9
  kind: database
  reference: DOI:10.2210/pdb2io9/pdb
  locator: PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site
    and ligand records. Compare the reviewed protein sequence.
  snapshot_sha256: e277c501453bb0a61651b1f137d50ea541a246bdf4d78f4a05f3be4ffa7d3ed9
  support: supports
  summary: Each full-length chain has two magnesium ions, ADP and glutathione linked
    to Cys338 and Lys607.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: model-3a2y
  kind: database
  reference: DOI:10.2210/pdb3a2y/pdb
  locator: PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site
    and ligand records. Compare the reviewed protein sequence.
  snapshot_sha256: 385a062bfb9286ce9a90d3e0b996138ad5921c7e81f6020bb251a9c7c4f0b0a4
  support: supports
  summary: The C59A 1–197 construct binds Gsp. Author monomer and software dimer differ.
    The expression tag is outside the deposited polymer.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: model-3o98
  kind: database
  reference: DOI:10.2210/pdb3o98/pdb
  locator: PDBx/mmCIF, entity_poly, struct_ref_seq, biological assembly, atom_site
    and ligand records. Compare the reviewed protein sequence.
  snapshot_sha256: eba8ed7980f0fff7cd20bd0062c88eea353b84883405be7bcc93e16638692ed7
  support: supports
  summary: Both full-length chains are C59A and bind ADP. Gsp is present at chain
    A only.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: model-envelope
  kind: database
  reference: BiGG:iML1515
  locator: Original model JSON, reactions[1511, 2407, 2305, 2390], metabolite identities,
    bounds, annotations and gene rules.
  snapshot_sha256: b0f9199f048779bb08a14dfa6c09ec56d35b8750d2f99681980d0f098355fbf5
  support: supports
  summary: MTAN uses b0159. The outward inner step adds one proton without a gene
    rule. The outer step is reversible and contains only MTR despite its name. Four
    alternative porins occur in that outer rule. The extracellular exchange is a boundary
    term.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: operon-original-pages
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC386433/
  locator: Original page images 6040–6044 and source manifest. Compare Tables 2, 4A
    and 4B and the Note Added in Proof at the foot of p. 6044.
  snapshot_sha256: 327e0040f387d744c56b45e9a5320d4f152351cf0d690fc69e82535fc726736f
  support: supports
  summary: The extract data distinguish double losses from preparations retaining
    either activity. The note at the end supersedes the proposed start for the mature
    SpeE sequence in the main text.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: pfs-original-pages
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1152884/
  locator: Original page images 335–341 and source manifest. See p. 336 for assay
    and p. 339 for Table 3.
  snapshot_sha256: ca8e07243bac2d414a361df5e815ce0f33aec28d493cbffa3bdec9ab7fe99bd9
  support: supports
  summary: The 216 μM value for adenine is a half-inhibition concentration at 0.7
    μM MTA. It cannot be read as a binding constant or in vivo concentration.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: gss-original-figures
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3064834/
  locator: Original images of Figures 1–4 and source manifest. Compare Fig. 2A with
    Fig. 2B and the construct descriptions.
  snapshot_sha256: e52035588f2ba45a443338dc630af10c3fccdedef8bf8980ae7c0798e9ec8373
  support: supports
  summary: The structure has alanine at position 59. The proposed chemistry invokes
    cysteine. The drawings represent different claims about binding and cleavage.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: pfs-medium-recheck
  kind: primary_source
  reference: PMID:16788729
  locator: PubMed XML, AbstractText, isotope and extracellular product comparison
    for the SAMase plasmids and metK mutants. Compare the citation on RHEA:34956.
  snapshot_sha256: 933b4c694612a47bcaaeb1b5db2bd3df2a1ce4804f0737cc5f339afa3a962bd4
  support: supports
  summary: The perturbation changed extracellular recovery of MTR. It did not isolate
    the periplasmic pool or identify a transporter. The Rhea family points back to
    this experiment.
  accessed_at: '2026-12-19T04:17:27.053804Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The revised E. coli graph identifies the four coding genes, distinguishes
    precursor processing from assembly, and connects the two Gss activities. Product
    inhibition and glutathione-dependent recovery are scoped to the assays. Extracellular
    MTR remains separate from the predicted transport steps.
  target_ids:
  - PathBank:SMP0002097
  evidence_ids:
  - native
  - mg1655-sped
  - mg1655-spee
  - mg1655-mtn
  - mg1655-gss
  - ionic-15982
  - ionic-12722
  - ionic-13618
  - ionic-21273
  - ionic-17174
  - relative-sides
  - operon-1986
  - operon-1987
  - sped-carbonyl
  - sped-mature
  - sped-metal
  - spee-tracers
  - spee-loop
  - spee-kinetics
  - pfs-biochemistry
  - pfs-active-sites
  - pfs-cloning
  - pfs-deletion
  - gss-two-functions
  - gss-fragments
  - gss-burst
  - gss-structure
  - gss-product
  - gss-oxidation
  - gss-combined-annotation
  - fraction-proteins
  - model-3o4f
  - model-1jys
  - model-2io7
  - model-2io9
  - model-3a2y
  - model-3o98
  - model-envelope
  - operon-original-pages
  - pfs-original-pages
  - gss-original-figures
  - pfs-medium-recheck
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The primary assays separate SAM decarboxylation from aminopropyl transfer
    and establish both products of the latter. Protein alignments, Pfs cleavage and
    separated Gss activities support the catalytic assignments. The transport evidence
    establishes extracellular recovery at compound-name resolution. Original scans,
    four additional journal PDFs and the 1973 transferase article refine the earlier
    abstract evidence. Six structural datasets distinguish assembly from ligand placement
    and mutant observations. The five ionic comparisons balance and expose two proton
    discrepancies in the source drawings. The Rhea transport citation is shared with
    the earlier export evidence.
  target_ids:
  - PathBank:SMP0002097
  evidence_ids:
  - native
  - mg1655-sped
  - mg1655-spee
  - mg1655-mtn
  - mg1655-gss
  - ionic-15982
  - ionic-12722
  - ionic-13618
  - ionic-21273
  - ionic-17174
  - relative-sides
  - operon-1986
  - operon-1987
  - sped-carbonyl
  - sped-mature
  - sped-metal
  - spee-tracers
  - spee-loop
  - spee-kinetics
  - pfs-biochemistry
  - pfs-active-sites
  - pfs-cloning
  - pfs-deletion
  - gss-two-functions
  - gss-fragments
  - gss-burst
  - gss-structure
  - gss-product
  - gss-oxidation
  - gss-combined-annotation
  - fraction-proteins
  - model-3o4f
  - model-1jys
  - model-2io7
  - model-2io9
  - model-3a2y
  - model-3o98
  - model-envelope
  - operon-original-pages
  - pfs-original-pages
  - gss-original-figures
  - pfs-medium-recheck
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the major MTR transport finding. Direct hydrolysis, cytosolic fractionation
    and an extracellular endpoint narrow the source and destination. None traces the
    sugar through the intermediate compartment.
  target_ids:
  - PathBank:SMP0002097
  evidence_ids:
  - native
  - mg1655-sped
  - mg1655-spee
  - mg1655-mtn
  - mg1655-gss
  - ionic-15982
  - ionic-12722
  - ionic-13618
  - ionic-21273
  - ionic-17174
  - relative-sides
  - operon-1986
  - operon-1987
  - sped-carbonyl
  - sped-mature
  - sped-metal
  - spee-tracers
  - spee-loop
  - spee-kinetics
  - pfs-biochemistry
  - pfs-active-sites
  - pfs-cloning
  - pfs-deletion
  - gss-two-functions
  - gss-fragments
  - gss-burst
  - gss-structure
  - gss-product
  - gss-oxidation
  - gss-combined-annotation
  - fraction-proteins
  - model-3o4f
  - model-1jys
  - model-2io7
  - model-2io9
  - model-3a2y
  - model-3o98
  - model-envelope
  - operon-original-pages
  - pfs-original-pages
  - gss-original-figures
  - pfs-medium-recheck
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - PathBank:SMP0002097
  evidence_ids:
  - projection
findings:
- finding_id: mtr-transport-mechanism
  issue_key: spermidine-ecoli-20261213-mtr-transport-mechanism
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Extracellular MTR is observed while the periplasmic route and catalyst remain
    unresolved
  description: Cytosolic MtnN in MC4100 and methyl-labeled MTR released by purified
    E. coli B enzyme support a source of the sugar. PathWhiz draws one node and BioPAX
    distinguishes the unlocalized product from cytosolic substrate. Rhea uses only
    relative sides and cites the same extracellular recovery experiment. The proton
    in the inner membrane model has no gene rule, and the porin alternatives apply
    to a different membrane. Neither tracer study resolves a periplasmic intermediate,
    a specific transporter or an energy source. The two transport roles and the link
    from MTA hydrolysis remain predictions.
  target_ids:
  - PathBank:SMP0002097
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - predecessor
  - 1973-extracellular-mtr
  - go-extracellular-region
  - native-mtr-compartments
  - 2006-export-assay
  - pwml-physical-instances
  - source-bindings
  - fraction-proteins
  - pfs-biochemistry
  - pfs-original-pages
  - ionic-13618
  - pfs-medium-recheck
  - relative-sides
  - model-envelope
  normalization_reason: Retain the historical major finding because extracellular
    recovery gives the final sampled compartment while the transport mechanism requires
    route-specific experimental evidence.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000553Z-spermidine-ecoli-causal-graph
    finding_id: mtr-transport-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-ecoli-methylthioribose-medium
    finding_id: mtr-transport-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-ecoli-mtr-drawing-and-sam-interface
    finding_id: mtr-transport-mechanism
actions:
- action_id: resolve-mtr-transport-mechanism
  description: Seek strain-resolved evidence for the route from intracellular MTR
    to the culture medium. Check whether the measured pools distinguish cytosol, periplasm
    and extracellular medium, and whether the evidence identifies the carrier and
    coupling separately from effects on MTR production.
  finding_ids:
  - mtr-transport-mechanism
  target_ids:
  - PathBank:SMP0002097
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    role: maintained pathway record
  acceptance_checks:
  - Bind exact source files and claim-specific locators; separate extracellular accumulation
    from periplasmic transport.
  - Record supported changes through native history and save a successor scientific
    assessment.
limitations:
- The recoverable 1973 primary evidence is the publisher-deposited author abstract.
  The study’s original pages, strain identity, quantitative detection procedures and
  product-anomer assignment remain unverified.
- The observation traces the named extracellular product. Its origin in specific PathBank
  reaction 5167, passage through the modeled periplasmic state, and transporter identity
  or coupling require independent measurements.
- The 2006 overproduction experiment is retained at its reported perturbation scope.
  The present correction does not transfer either experiment to K-12, BW25113 or an
  exact stereochemical structure.
- MC4100 cytosolic-fraction recovery of MetK and SpeD establishes coexistence in the
  measured fraction. It does not establish direct transfer from the abstract PathBank
  SAM interface or assign the maturation state of the detected SpeD protein.
- Measurements span several strains and recombinant proteins. Four MG1655 coding assignments
  do not transfer those assays to that strain. The 1987 cleavage-site assignment does
  not establish the chemical mechanism of processing.
- The separate 2013 SpeE kinetic table and the 2006 Gss sedimentation supplement were
  unavailable. The original Gss article reports solution mass. Substrate poses in
  the linked and C59A complexes do not establish productive geometry.
- Anomer and charge comparisons preserve the different chemical forms. Net ATP hydrolysis
  follows by adding balanced equations, without a measured rate for simultaneous cycling.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-ecoli-mtr-drawing-and-sam-interface
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- Methylthioribose recovery in the medium is supported. The intermediate pool and
  membrane-specific transport assignments are predictions.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
