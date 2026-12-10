# Microbial Pathway Curation Cohort (2026-12-10)

Date: 2026-12-10  
Branch: `records/agy-20261210-microbio` (branched from `origin/main` at `71e87364`, baseline 285 records)  
Result: **46 genuinely missing, multi-step, experimentally supported microbial pathways added** across 9 validated batches (`285 -> 331` maintained pathway records).

## Cohort Summary

- **Added pathway records:** 46 (Batches 1–9)
- **Microbial domain coverage:** 36 Bacteria, 5 Archaea, 4 Fungi, 1 Protists
- **Mechanistic graph volume added:** 195 directional Rhea 139/142 reactions, 193 reviewed UniProtKB proteins, 1591 evidence-backed mechanistic edges, 204 distinct primary PubMed references
- **Audited microbial GO candidates:** 147 total (146 in master microbial GO discovery screen + `GO:0009243` O-antigen added in Batch 7): **46 added**, **101 explicitly dispositioned** (0 clean, non-duplicate, Rhea-139/142-grounded, multi-step microbial pathways remaining)
- **Cross-Mech sibling gap audit:** all 17 ranked items from `research/cross_mech/2026-10-05-uniprot-protein-links.md` verified against current corpus

## Curation, Authority, and Evidence Standards

- **Closed LinkML schema & strict validation:** every record passes `pathwaymech-validate-strict`, `just render-pages`, `just validate`, `just lint`, and `uv run --extra dev pytest -q`.
- **Pinned authority snapshots (additive only):** projected strictly through PathwayMech's own builders from pinned OAK Semantic SQL databases (`go.db` 2026-07-26, `chebi.db` 255, `ncbitaxon.db` 2026-07-12, `rhea.db` 139), pinned Rhea 142 RDF (`rhea-142.rdf.gz`, SHA-256 `8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf`), and fresh reviewed UniProtKB JSONs. Existing authority terms, source pins, and `conf/rhea_identifier_updates.json` remain unmutated.
- **Exact stoichiometry & directional fidelity:** every reaction enforces Rhea 139 == Rhea 142 directional equations (`=>`), explicit integer `coefficient`, `consumes`/`produces` edges with `rh:containsN` locators, and canonical ChEBI 255 or whole `GenericPolypeptide` `RHEA-COMP:` labels.
- **Verbatim literature evidence:** every biological catalysis, pathway-membership, and intermediate-handoff claim is supported by exact verbatim substrings (`<=400` characters) from Europe PMC core abstracts/titles with SHA-256 reference receipts and zero uncited references. No paywalled full text is committed.
- **Strict cofactor evidence discipline:** `has_cofactor` edges are added only when backed by experimental evidence (`ECO:0000269` in UniProt and/or explicit experimental literature quotes); similarity-only (`ECO:0000250`) and unreferenced cofactors are omitted.
- **Transparent scope boundaries:** where upstream/downstream steps use variable-length `(n)` polymers (`rh:Polymer`), lack approved Rhea 139/142 reactions, or remain biochemically uncharacterized, the curated record scopes explicitly to the experimentally characterized fixed-stoichiometry core and discloses the boundary in `description`.
- **Append-only history & governed files:** every added record has an append-only `history/records/<slug>/` event created via `just new-history`, and zero of the 18 claw-governed vendored files listed in `AGENTS.md` were modified.

## Added Microbial Pathway Records (46 Records Across 9 Batches)

| # | Batch | Commit | Slug | GO ID | Organism (NCBITaxon) | Domain | Rxns | Prots | Edges | Primary PMIDs |
|---:|---:|---|---|---|---|---|---:|---:|---:|---|
| 1 | 1 | `0c78827d` | `data/pathways/pyrrolysine-biosynthetic-process.yaml` | `GO:0071524` | Methanosarcina barkeri str. Fusaro (`NCBITaxon:269797`) | Archaea | 3 | 3 | 28 | PMID:21455182, PMID:22985965, PMID:24916332, PMID:38426440 |
| 2 | 1 | `0c78827d` | `data/pathways/de-novo-gdp-l-fucose-biosynthetic-process.yaml` | `GO:0042351` | Escherichia coli K-12 (`NCBITaxon:83333`) | Bacteria | 2 | 2 | 18 | PMID:10480878, PMID:10673432, PMID:11021971, PMID:9257704 (+1) |
| 3 | 1 | `0c78827d` | `data/pathways/gdp-d-rhamnose-biosynthetic-process.yaml` | `GO:0019306` | Pseudomonas aeruginosa PAO1 (`NCBITaxon:208964`) | Bacteria | 3 | 2 | 24 | PMID:11856318, PMID:14739333, PMID:19459932, PMID:9781879 |
| 4 | 1 | `0c78827d` | `data/pathways/d-allose-catabolic-process.yaml` | `GO:0019316` | Escherichia coli K-12 (`NCBITaxon:83333`) | Bacteria | 3 | 3 | 20 | PMID:10559180, PMID:17979299, PMID:18640127, PMID:18700786 (+1) |
| 5 | 2 | `bba239b5` | `data/pathways/1-2-propanediol-catabolic-process.yaml` | `GO:0051144` | Salmonella enterica subsp. enterica serovar Typhimurium str. LT2 (`NCBITaxon:99287`) | Bacteria | 5 | 7 | 42 | PMID:10498708, PMID:12700259, PMID:14504694, PMID:17158662 (+4) |
| 6 | 2 | `bba239b5` | `data/pathways/7-8-didemethyl-8-hydroxy-5-deazariboflavin-biosynthetic-process.yaml` | `GO:1901852` | Methanocaldococcus jannaschii DSM 2661 (`NCBITaxon:243232`) | Archaea | 2 | 2 | 20 | PMID:14593448, PMID:23072415, PMID:25781338 |
| 7 | 2 | `bba239b5` | `data/pathways/glycine-betaine-biosynthetic-process.yaml` | `GO:0031456` | Halorhodospira halochloris (`NCBITaxon:1052`) | Bacteria | 3 | 2 | 24 | PMID:10896953, PMID:11319079 |
| 8 | 2 | `bba239b5` | `data/pathways/butanediol-biosynthetic-process.yaml` | `GO:0034079` | Bacillus subtilis subsp. subtilis str. 168 (`NCBITaxon:224308`) | Bacteria | 3 | 3 | 22 | PMID:10809684, PMID:18820069, PMID:7685336 |
| 9 | 2 | `bba239b5` | `data/pathways/inositol-catabolic-process.yaml` | `GO:0019310` | Bacillus subtilis subsp. subtilis str. 168 (`NCBITaxon:224308`) | Bacteria | 7 | 7 | 50 | PMID:112095, PMID:14993306, PMID:16332250, PMID:16461681 (+1) |
| 10 | 3 | `3710063c` | `data/pathways/r-mandelate-catabolic-process.yaml` | `GO:0019596` | Pseudomonas putida (`NCBITaxon:303`) | Bacteria | 5 | 4 | 40 | PMID:10493804, PMID:12670968, PMID:2271624, PMID:7893690 (+1) |
| 11 | 3 | `3710063c` | `data/pathways/atrazine-catabolic-process.yaml` | `GO:0019381` | Pseudomonas sp. ADP (`NCBITaxon:47660`) | Bacteria | 5 | 6 | 41 | PMID:11544232, PMID:12218024, PMID:12450410, PMID:12788776 (+5) |
| 12 | 3 | `3710063c` | `data/pathways/dibenzothiophene-catabolic-process.yaml` | `GO:0018896` | Rhodococcus qingshengii (`NCBITaxon:334542`) | Bacteria | 5 | 4 | 49 | PMID:20349330, PMID:31545606, PMID:7574582, PMID:9308179 (+1) |
| 13 | 3 | `3710063c` | `data/pathways/l-lysine-fermentation.yaml` | `GO:0019475` | Fusobacterium nucleatum subsp. nucleatum ATCC 25586 (`NCBITaxon:190304`) | Bacteria | 5 | 6 | 33 | PMID:17166837, PMID:6811551 |
| 14 | 3 | `3710063c` | `data/pathways/trimethylenediamine-biosynthetic-process.yaml` | `GO:1901057` | Acinetobacter baumannii (`NCBITaxon:470`) | Bacteria | 2 | 2 | 13 | PMID:8772175, PMID:9260954 |
| 15 | 4 | `810951d1` | `data/pathways/tuberculosinol-biosynthetic-process.yaml` | `GO:0035440` | Mycobacterium tuberculosis H37Rv (`NCBITaxon:83332`) | Bacteria | 2 | 2 | 12 | PMID:19618417, PMID:21228491, PMID:24516143 |
| 16 | 4 | `810951d1` | `data/pathways/trypanothione-biosynthetic-process.yaml` | `GO:0019342` | Trypanosoma cruzi strain CL Brener (`NCBITaxon:353153`) | Protists | 2 | 1 | 19 | PMID:12121990, PMID:12826302 |
| 17 | 4 | `810951d1` | `data/pathways/benzylpenicillin-biosynthetic-process.yaml` | `GO:1901088` | Penicillium chrysogenum (`NCBITaxon:5076`) | Fungi | 3 | 3 | 29 | PMID:1368505, PMID:1369045, PMID:2110531, PMID:2120195 (+1) |
| 18 | 4 | `810951d1` | `data/pathways/psilocybin-biosynthetic-process.yaml` | `GO:0140380` | Psilocybe cubensis (`NCBITaxon:181762`) | Fungi | 5 | 4 | 39 | PMID:28763571, PMID:38548735, PMID:39413044 |
| 19 | 4 | `810951d1` | `data/pathways/l-histidine-catabolic-process.yaml` | `GO:0006548` | Bacillus subtilis subsp. subtilis str. 168 (`NCBITaxon:224308`) | Bacteria | 4 | 4 | 27 | PMID:16990261, PMID:22933560, PMID:2454913, PMID:7704263 |
| 20 | 5 | `c5b4066f` | `data/pathways/alkanesulfonate-metabolic-process.yaml` | `GO:0019694` | Escherichia coli K-12 (`NCBITaxon:83333`) | Bacteria | 2 | 2 | 19 | PMID:10480865, PMID:10506196, PMID:12445781 |
| 21 | 5 | `c5b4066f` | `data/pathways/gdp-mannose-biosynthetic-process.yaml` | `GO:0009298` | Pseudomonas aeruginosa PAO1 (`NCBITaxon:208964`) | Bacteria | 3 | 2 | 20 | PMID:1846611, PMID:8050998 |
| 22 | 5 | `c5b4066f` | `data/pathways/urate-catabolic-process.yaml` | `GO:0019628` | Bacillus subtilis subsp. subtilis str. 168 (`NCBITaxon:224308`) | Bacteria | 3 | 2 | 21 | PMID:11344136, PMID:16098976, PMID:16782815, PMID:17567580 |
| 23 | 5 | `c5b4066f` | `data/pathways/chitin-catabolic-process.yaml` | `GO:0006032` | Thermococcus kodakarensis KOD1 (`NCBITaxon:69014`) | Archaea | 4 | 4 | 28 | PMID:12923090, PMID:15136574, PMID:16199574, PMID:29146530 |
| 24 | 5 | `c5b4066f` | `data/pathways/d-glucuronate-catabolic-process.yaml` | `GO:0042840` | Escherichia coli K-12 (`NCBITaxon:83333`) | Bacteria | 5 | 5 | 34 | PMID:15516583, PMID:15659677, PMID:1624451, PMID:19678710 (+2) |
| 25 | 6 | `5061af72` | `data/pathways/griseofulvin-biosynthetic-process.yaml` | `GO:0140878` | Penicillium aethiopicum (`NCBITaxon:36650`) | Fungi | 7 | 7 | 61 | PMID:20534346, PMID:23978092 |
| 26 | 6 | `5061af72` | `data/pathways/nickel-pincer-nucleotide-cofactor-biosynthetic-process.yaml` | `GO:7770034` | Lactiplantibacillus plantarum WCFS1 (`NCBITaxon:220668`) | Bacteria | 4 | 3 | 36 | PMID:24710389, PMID:27114550 |
| 27 | 6 | `5061af72` | `data/pathways/pentalenolactone-biosynthetic-process.yaml` | `GO:1901780` | Streptomyces arenae (`NCBITaxon:29301`) | Bacteria | 3 | 3 | 32 | PMID:21250661, PMID:21284395 |
| 28 | 6 | `5061af72` | `data/pathways/camphor-catabolic-process.yaml` | `GO:0019383` | Pseudomonas putida (`NCBITaxon:303`) | Bacteria | 4 | 4 | 38 | PMID:12011076, PMID:15095867, PMID:23524667, PMID:3003058 (+3) |
| 29 | 6 | `5061af72` | `data/pathways/enterobacterial-common-antigen-biosynthetic-process.yaml` | `GO:0009246` | Escherichia coli K-12 (`NCBITaxon:83333`) | Bacteria | 9 | 9 | 70 | PMID:11380254, PMID:11673418, PMID:12171937, PMID:15210128 (+4) |
| 30 | 7 | `f22a9e49` | `data/pathways/gamma-1-2-3-4-5-6-hexachlorocyclohexane-catabolic-process.yaml` | `GO:0018919` | Sphingobium indicum UT26S (`NCBITaxon:452662`) | Bacteria | 8 | 5 | 61 | PMID:10542173, PMID:11099497, PMID:7515041, PMID:7686793 (+2) |
| 31 | 7 | `f22a9e49` | `data/pathways/lovastatin-biosynthetic-process.yaml` | `GO:0140735` | Aspergillus terreus (`NCBITaxon:33178`) | Fungi | 6 | 6 | 67 | PMID:10334994, PMID:19530726, PMID:19900898, PMID:21495633 (+2) |
| 32 | 7 | `f22a9e49` | `data/pathways/cardiolipin-biosynthetic-process.yaml` | `GO:0032049` | Escherichia coli K-12 (`NCBITaxon:83333`) | Bacteria | 5 | 8 | 40 | PMID:10634942, PMID:1663113, PMID:21148555, PMID:22988102 (+3) |
| 33 | 7 | `f22a9e49` | `data/pathways/o-antigen-biosynthetic-process.yaml` | `GO:0009243` | Pseudomonas aeruginosa PAO1 (`NCBITaxon:208964`) | Bacteria | 5 | 5 | 39 | PMID:10930727, PMID:15226302, PMID:16102001, PMID:17346239 (+2) |
| 34 | 8 | `96205113` | `data/pathways/nicotinate-catabolic-process.yaml` | `GO:1901848` | Eubacterium barkeri (`NCBITaxon:1528`) | Bacteria | 9 | 12 | 70 | PMID:16894175, PMID:18680749, PMID:18805424, PMID:19549881 (+6) |
| 35 | 8 | `96205113` | `data/pathways/teichoic-acid-biosynthetic-process.yaml` | `GO:0019350` | Staphylococcus aureus subsp. aureus NCTC 8325 (`NCBITaxon:93061`) | Bacteria | 4 | 4 | 32 | PMID:12637027, PMID:18215769, PMID:19376878 |
| 36 | 8 | `96205113` | `data/pathways/neomycin-biosynthetic-process.yaml` | `GO:1901158` | Streptomyces fradiae (`NCBITaxon:1906`) | Bacteria | 4 | 4 | 31 | PMID:17206729, PMID:18311744, PMID:21689223 |
| 37 | 8 | `96205113` | `data/pathways/kanamycin-biosynthetic-process.yaml` | `GO:1901133` | Streptomyces kanamyceticus (`NCBITaxon:1967`) | Bacteria | 4 | 4 | 33 | PMID:21983602, PMID:22374809 |
| 38 | 8 | `96205113` | `data/pathways/daunorubicin-biosynthetic-process.yaml` | `GO:1901771` | Streptomyces peucetius (`NCBITaxon:1950`) | Bacteria | 5 | 2 | 46 | PMID:15273252, PMID:8509343, PMID:9864344 |
| 39 | 8 | `96205113` | `data/pathways/coenzyme-b-biosynthetic-process.yaml` | `GO:0019298` | Methanocaldococcus jannaschii DSM 2661 (`NCBITaxon:243232`) | Archaea | 5 | 4 | 40 | PMID:10940051, PMID:18765671, PMID:9665716 |
| 40 | 8 | `96205113` | `data/pathways/enterobactin-biosynthetic-process.yaml` | `GO:0009239` | Escherichia coli K-12 (`NCBITaxon:83333`) | Bacteria | 3 | 4 | 30 | PMID:10688898, PMID:16567620, PMID:16632253, PMID:1826089 (+2) |
| 41 | 8 | `96205113` | `data/pathways/choline-catabolic-process.yaml` | `GO:0042426` | Oleidesulfovibrio alaskensis G20 (`NCBITaxon:207559`) | Bacteria | 2 | 2 | 17 | PMID:23151509, PMID:24854437 |
| 42 | 9 | `6306e2c0` | `data/pathways/coenzyme-m-biosynthetic-process.yaml` | `GO:0019295` | Methanocaldococcus jannaschii DSM 2661 (`NCBITaxon:243232`) | Archaea | 4 | 5 | 31 | PMID:10850983, PMID:10940029, PMID:11589710, PMID:11830598 (+1) |
| 43 | 9 | `6306e2c0` | `data/pathways/pentachlorophenol-catabolic-process.yaml` | `GO:0019338` | Sphingobium chlorophenolicum (`NCBITaxon:46429`) | Bacteria | 4 | 3 | 38 | PMID:12169590, PMID:12486067, PMID:1459949, PMID:19325743 (+4) |
| 44 | 9 | `6306e2c0` | `data/pathways/l-lysine-catabolic-process.yaml` | `GO:0019477` | Escherichia coli K-12 (`NCBITaxon:83333`) | Bacteria | 7 | 8 | 59 | PMID:12617754, PMID:15723541, PMID:17209032, PMID:18390652 (+5) |
| 45 | 9 | `6306e2c0` | `data/pathways/pectin-catabolic-process.yaml` | `GO:0045490` | Dickeya dadantii 3937 (`NCBITaxon:198628`) | Bacteria | 5 | 5 | 31 | PMID:1766386, PMID:2695393, PMID:8145647, PMID:8157608 |
| 46 | 9 | `6306e2c0` | `data/pathways/poly-ribitol-phosphate-teichoic-acid-biosynthetic-process.yaml` | `GO:1902012` | Staphylococcus aureus subsp. aureus NCTC 8325 (`NCBITaxon:93061`) | Bacteria | 2 | 4 | 17 | PMID:15362865, PMID:18556787 |

## Cross-Mech Sibling Demand Verification (17 Ranked Gaps)

Audit of all 17 ranked gaps in `research/cross_mech/2026-10-05-uniprot-protein-links.md` against the 331-record corpus:

| Rank | Pathway (MetaCyc frame) | Current Status in 331-Record Corpus |
|---:|---|---|
| 1 | Calvin-Benson-Bassham cycle (`CALVIN-PWY`) | Already covered prior to branch (`calvin-benson-bassham-cycle.yaml`). |
| 2 | Methanogenesis from H2 and CO2 (`METHANOGENESIS-PWY`) | Already covered prior to branch (`methanogenesis-from-h2-and-co2.yaml`, plus `methanogenesis-from-acetate.yaml`). |
| 3 | Nitrogen fixation I (`N2FIX-PWY`) | Broad umbrella (`GO:0009399`); single nitrogenase reaction plus FeMo-co maturation lacking complete Rhea 139/142 coverage. |
| 4 | Nitrate reduction I / denitrification (`DENITRIFICATION-PWY`) | Already covered prior to branch (`nitrate-reduction-i-denitrification.yaml`, `nitrate-reduction-viii.yaml`). |
| 5 | Dissimilatory sulfate reduction I (`DISSULFRED-PWY`) | Held by open GitHub issue `#410` (`GO:0019420`). |
| 6 | Bacterial type II fatty acid synthesis (`FASYN-ELONG-PWY`, `PWY-6282`) | Iterative chain-length superpathway (`GO:0006633`); elongation covered in `fatty-acid-elongation.yaml`. |
| 7 | (S)-propane-1,2-diol degradation (`PWY-7013`) & ethanolamine utilization (`PWY0-1477`) | **Added `1-2-propanediol-catabolic-process.yaml` (`GO:0051144`, Batch 2)**; ethanolamine already covered (`ethanolamine-utilization.yaml`). |
| 8 | Urea degradation II (`PWY-5704`) | Single-step urease hydrolysis (distinct from multi-step yeast urea amidolyase). |
| 9 | Methylerythritol phosphate pathway I (`NONMEVIPP-PWY`) | Already covered prior to branch (`methylerythritol-phosphate-pathway-i.yaml`). |
| 10 | 1,3-beta-D-glucan biosynthesis (`PWY-6773`) | Single-step polymeric synthase (`FKS1`, variable-length `n` polymer). |
| 11 | Superpathway of mycolate biosynthesis (`PWY-6113`) | Variable chain-length FAS-I/FAS-II/meromycolate superpathway (`GO:0071768`/`GO:0071769`). |
| 12 | Fermentations: lactate, mixed acid, propanoate, ethanol | Broad umbrellas (`GO:0006113`, `GO:0019664`); discrete fermentations covered across `l-lysine-fermentation.yaml` (Batch 3), `butanediol-biosynthetic-process.yaml` (Batch 2), and existing pyruvate/acetoin/acetate records. |
| 13 | Polyhydroxybutanoate biosynthesis (`PWY1-3`) | Already covered prior to branch (`polyhydroxybutanoate-biosynthesis.yaml`). |
| 14 | Ammonia oxidation I (`AMMOXID-PWY`) & methane oxidation (`PWY-1641`) | Ammonia oxidation `AmoAB` uses generic electron acceptor `A`/`AH2` (`RHEA:27342`); methane oxidation to methanol is single-step (`pMMO`). |
| 15 | Phenylacetate degradation I aerobic (`PWY0-321`) | Already covered prior to branch (`phenylacetate-degradation-i-aerobic.yaml`). |
| 16 | Carbon-fixation cycles (rTCA, 3-HP, 3-HP/4-HB) | 3-HP (`carbon-fixation-by-3-hydroxypropionate-cycle.yaml`), 3-HP/4-HB (`hydroxypropionate-hydroxybutyrate-cycle.yaml`), and DC/HB (`dicarboxylate-hydroxybutyrate-cycle.yaml`) already covered prior to branch; rTCA overlaps TCA records. |
| 17 | Enterobactin biosynthesis (`ENTBACSYN-PWY`) | **Added `enterobactin-biosynthetic-process.yaml` (`GO:0009239`, Batch 8)**, completing E. coli NRPS assembly alongside existing `2-3-dihydroxybenzoate-biosynthesis.yaml`. |

## Exhaustion Ledger for Remaining Audited Microbial GO Candidates (101 Terms)

Disposition summary across the 101 non-added GO terms from the 146-term master microbial discovery ledger (45 of the 146 were added, plus `GO:0009243` = 46 total added):

- **Duplicate / covered:** 37
- **Insufficient / disconnected Rhea:** 31
- **Single-step / paralog-only:** 21
- **Umbrella / superpathway:** 7
- **Withheld / open issue:** 3
- **Authority-blocked (GenericPolynucleotide):** 2

| GO ID | GO Label | Disposition | Rationale |
|---|---|---|---|
| `GO:0005990` | lactose catabolic process | Insufficient / disconnected Rhea | Lactose catabolism in L. lactis has generic 6-phospho-beta-D-galactoside (LacG RHEA:24568) -> D-galactose 6-phosphate (anomer mismatch with LacAB aldehydo-D-galactose 6-phosphate RHEA:13033) and lacks reviewed LacC/LacD steps. |
| `GO:0005993` | trehalose catabolic process | Single-step / paralog-only | E. coli trehalose catabolism consists of parallel single-step hydrolases (TreA/TreF RHEA:32675; TreC RHEA:23008), not a multi-step pathway. |
| `GO:0006015` | 5-phosphoribose 1-diphosphate biosynthetic process | Duplicate / covered | PRPP synthesis is a single enzymatic step (Prs) already embedded across existing purine/pyrimidine/histidine biosynthesis records; second tagged E. coli enzyme is unrelated/parallel. |
| `GO:0006062` | D-sorbitol catabolic process | Insufficient / disconnected Rhea | D-sorbitol catabolism in E. coli is single-step (SrlD RHEA:19837); Aspergillus niger LadA/XdhA reactions are disconnected (L-arabinitol vs xylitol). |
| `GO:0006065` | UDP-glucuronate biosynthetic process | Duplicate / covered | P. aeruginosa PAO1 UDP-glucuronate/UDP-ManNAc3NAcA subpathway (WbpA/WbpB/WbpE/WbpD/WbpI) curated in Batch 7 as o-antigen-biosynthetic-process.yaml (GO:0009243). |
| `GO:0006085` | acetyl-CoA biosynthetic process | Duplicate / covered | Covered by pyruvate-decarboxylation-to-acetyl-coa.yaml, acetate-and-atp-formation-from-acetyl-coa-i.yaml, and acetoacetate-degradation.yaml. |
| `GO:0006113` | fermentation | Umbrella / superpathway | Broad multi-pathway umbrella ('fermentation') spanning 28 disparate reactions; discrete microbial fermentations are modeled individually (e.g., l-lysine-fermentation.yaml, butanediol-biosynthetic-process.yaml). |
| `GO:0006530` | L-asparagine catabolic process | Duplicate / covered | Covered by l-asparagine-degradation.yaml (gomodel:YeastPathways_ASPARAGINE-DEG2-PWY). |
| `GO:0006538` | L-glutamate catabolic process | Duplicate / covered | Covered by glutamate-degradation-i.yaml (WikiPathways:WP556) and 4-aminobutyrate-degradation.yaml. |
| `GO:0006540` | GABA shunt | Duplicate / covered | Covered by 4-aminobutyrate-degradation.yaml (gomodel:YeastPathways_YEAST-4AMINOBUTMETAB-PWY). |
| `GO:0006543` | L-glutamine catabolic process | Duplicate / covered | L-glutamine catabolism in M. tuberculosis consists of parallel amidotransferase/glutaminase entries without a standalone multi-step pathway beyond existing glutamate/urea records. |
| `GO:0006546` | glycine catabolic process | Duplicate / covered | Covered by glycine-cleavage.yaml (gomodel:YeastPathways_GLYCLEAV-PWY). |
| `GO:0006550` | L-isoleucine catabolic process | Duplicate / covered | Covered by isoleucine-degradation.yaml (WikiPathways:WP178). |
| `GO:0006552` | L-leucine catabolic process | Duplicate / covered | Covered by leucine-degradation.yaml (gomodel:YeastPathways_PWY3O-4112). |
| `GO:0006559` | L-phenylalanine catabolic process | Duplicate / covered | Covered by existing phenylalanine/phenylacetate degradation records (phenylacetate-degradation-i-aerobic.yaml, phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml) and yeast Ehrlich pathway. |
| `GO:0006565` | L-serine catabolic process | Duplicate / covered | E. coli L-serine catabolism consists of parallel single-step serine deaminases (SdaA/SdaB/TdcB -> pyruvate) and glycine hydroxymethyltransferase (GlyA, covered in one-carbon/glycine records). |
| `GO:0006574` | L-valine catabolic process | Duplicate / covered | Covered by valine-degradation.yaml (gomodel:YeastPathways_PWY3O-4105). |
| `GO:0006633` | fatty acid biosynthetic process | Umbrella / superpathway | Broad 60-reaction iterative acyl-ACP fatty acid biosynthesis superpathway spanning chain lengths C4-C18. |
| `GO:0006636` | unsaturated fatty acid biosynthetic process | Single-step / paralog-only | Unsaturated fatty acid biosynthesis in E. coli maps to single reviewed FabA/FabB entry in GO slice with generic chain-length reactions. |
| `GO:0006741` | NADP+ biosynthetic process | Single-step / paralog-only | NADP+ biosynthesis is a single NAD+ kinase reaction (NadK) across multiple phosphoryl donors. |
| `GO:0006780` | uroporphyrinogen III biosynthetic process | Duplicate / covered | Covered by tetrapyrrole-biosynthesis.yaml (HEM1-HEM4 -> UROGENIIISYN-RXN). |
| `GO:0009087` | L-methionine catabolic process | Duplicate / covered | Covered by methionine-salvage-pathway.yaml and s-adenosyl-l-methionine-cycle-i/ii.yaml. |
| `GO:0009236` | cobalamin biosynthetic process | Duplicate / covered | Late adenosylcobalamin salvage covered by adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml; full de novo ~20-step corrinoid superpathway tracked in research/pathway_additions/2026-10-10-next/cobalamin-handoff.md. |
| `GO:0009242` | colanic acid biosynthetic process | Duplicate / covered | Nucleotide-sugar precursors covered by gdp-mannose-biosynthetic-process.yaml (Batch 5) and de-novo-gdp-l-fucose-biosynthetic-process.yaml (Batch 1); downstream colanic-acid polymerases lack approved Rhea 139/142 reactions. |
| `GO:0009399` | nitrogen fixation | Umbrella / superpathway | Broad multi-process umbrella ('nitrogen fixation') whose core nitrogenase reaction is a single complex reaction plus FeMo-co maturation sub-processes lacking complete Rhea 139/142 coverage. |
| `GO:0010130` | anaerobic ethylbenzene catabolic process | Insufficient / disconnected Rhea | Anaerobic ethylbenzene catabolism has only 1 reviewed microbial protein/Rhea reaction (Aromatoleum aromaticum). |
| `GO:0015944` | formate oxidation | Single-step / paralog-only | Formate oxidation in E. coli consists of parallel single-step formate dehydrogenases (FdnG/FdoG/FdhF, with FdhF using generic A/AH2). |
| `GO:0016024` | CDP-diacylglycerol biosynthetic process | Duplicate / covered | Covered by phospholipid-biosynthesis.yaml (yeast) and cardiolipin-biosynthetic-process.yaml (Batch 7 E. coli CdsA). |
| `GO:0016260` | L-selenocysteine biosynthetic process | Authority-blocked (GenericPolynucleotide) | Bacterial L-selenocysteine biosynthesis (SerS/SelD/SelA, RHEA:42945/20455/17966) requires whole Rhea GenericPolynucleotide carriers (RHEA-COMP:10128/9742/9743); rhea-components-rdf-gz accepts only GenericPolypeptide per docs/IDENTIFIERS.md. Needs dedicated rhea-polynucleotide-rdf authority kind. |
| `GO:0019260` | 1,2-dichloroethane catabolic process | Single-step / paralog-only | 1,2-dichloroethane catabolism in Xanthobacter autotrophicus has only 1 reviewed protein (DhlA haloalkane dehalogenase) under GO:0019260. |
| `GO:0019262` | N-acetylneuraminate catabolic process | Duplicate / covered | Covered by amino-sugar-superpathway.yaml (MetaCyc:GLCMANNANAUT-PWY: NanQ/NanA/NanK/NanE/NagA/NagB). |
| `GO:0019289` | rhizobactin 1021 biosynthetic process | Duplicate / covered | Reviewed Rhea steps (RhbA/RhbB -> 1,3-diaminopropane) are curated in Batch 3 trimethylenediamine-biosynthetic-process.yaml (GO:1901057); siderophore assembly proteins RhbC/D/E/F lack Rhea reactions. |
| `GO:0019294` | keto-3-deoxy-D-manno-octulosonic acid biosynthetic process | Withheld / open issue | Withheld under GitHub issue #346 (research/pathway_additions/2026-10-11-next-184/kdo-withheld.json): KdsB RHEA:23449 alpha-Kdo convention conflicts with primary beta-Kdo NMR/kinetic evidence. |
| `GO:0019329` | ammonia oxidation | Single-step / paralog-only | Ammonia oxidation has only 1 reviewed protein in N. europaea (Hao) and AmoAB uses generic A/AH2 (RHEA:27342). |
| `GO:0019331` | anaerobic respiration, using ammonium as electron donor | Insufficient / disconnected Rhea | Anammox has only 1 reviewed protein (Q1PX48 hao); HzsABC and Hdh lack reviewed Rhea entries. |
| `GO:0019334` | p-cymene catabolic process | Insufficient / disconnected Rhea | p-Cymene catabolism has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:0019346` | transsulfuration | Duplicate / covered | Covered by homocysteine-and-cysteine-interconversion.yaml and l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml. |
| `GO:0019358` | nicotinate nucleotide salvage | Duplicate / covered | Covered by existing NAD salvage records (nad-salvage-pathway-i/ii.yaml, nicotinamide-adenine-dinucleotide-biosynthesis). |
| `GO:0019367` | fatty acid elongation, saturated fatty acid | Duplicate / covered | Covered by fatty-acid-elongation.yaml (gomodel:YeastPathways_FASYN-ELONG2-PWY). |
| `GO:0019399` | cyclohexanol oxidation | Insufficient / disconnected Rhea | Cyclohexanol oxidation has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:0019404` | galactitol catabolic process | Insufficient / disconnected Rhea | E. coli galactitol catabolism has 2 disconnected reviewed reactions (GatD RHEA:28106 -> tagatose-6-P; GatY RHEA:22948 from tagatose-1,6-BP), missing the intervening kinase under GO:0019404. |
| `GO:0019409` | aerobic respiration, using ammonia as electron donor | Insufficient / disconnected Rhea | Aerobic ammonia respiration has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:0019416` | thiosulfate oxidation | Insufficient / disconnected Rhea | Thiosulfate oxidation has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions under GO:0019416. |
| `GO:0019417` | sulfur oxidation | Single-step / paralog-only | Sulfur oxidation in Hydrogenobacter thermophilus maps to paralogous SoxA1/SoxA2 catalyzing the same SoxY thiosulfotransferase step without SoxB/SoxCD. |
| `GO:0019418` | sulfide oxidation | Single-step / paralog-only | Sulfide oxidation maps to 1 reviewed protein (Sqr) catalyzing a single step. |
| `GO:0019420` | dissimilatory sulfate reduction | Withheld / open issue | Dissimilatory sulfate reduction held by open GitHub issue #410 (and single-step reviewed Rhea coverage in triage). |
| `GO:0019428` | allantoin biosynthetic process | Duplicate / covered | Allantoin formation from urate is covered by urate-catabolic-process.yaml (Batch 5, PucL/PucM -> allantoin). |
| `GO:0019429` | fluorene catabolic process | Single-step / paralog-only | Fluorene catabolism maps to 1 reviewed protein under GO:0019429. |
| `GO:0019448` | L-cysteine catabolic process | Duplicate / covered | Core cysteine interconversion covered by homocysteine-and-cysteine-interconversion.yaml; bacterial desulfhydrases (TnaA/CdsH/CyuA) are parallel single-step enzymes. |
| `GO:0019470` | trans-4-hydroxy-L-proline catabolic process | Insufficient / disconnected Rhea | trans-4-hydroxy-L-proline catabolism in P. aeruginosa lacks reviewed Rhea entries for the core LhpA/B/C/E/F trans-4-Hyp operon; the only reviewed enzymes (LhpI/LhpL/LhpD) catalyze 3-hydroxy-L-proline dehydration/reduction, not GO:0019470. |
| `GO:0019487` | anaerobic acetylene catabolic process | Insufficient / disconnected Rhea | Anaerobic acetylene catabolism has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:0019506` | phenylmercury acetate catabolic process | Insufficient / disconnected Rhea | Phenylmercury acetate catabolism has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:0019529` | taurine catabolic process | Single-step / paralog-only | E. coli taurine catabolism has only 1 reviewed enzyme (TauD alpha-ketoglutarate-dependent taurine dioxygenase, RHEA:24349). |
| `GO:0019610` | 3-hydroxyphenylacetate catabolic process | Insufficient / disconnected Rhea | 3-Hydroxyphenylacetate catabolism has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:0019612` | 4-toluenecarboxylate catabolic process | Insufficient / disconnected Rhea | 4-Toluenecarboxylate catabolism has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:0019643` | reductive tricarboxylic acid cycle | Duplicate / covered | Reductive TCA cycle already represented in carbon-fixation/TCA records and has 0 reviewed microbial Rhea reactions under GO:0019643. |
| `GO:0019655` | pyruvate fermentation to ethanol | Duplicate / covered | Pyruvate-to-ethanol fermentation reactions (Pdc/Adh) overlap existing yeast fermentation/ethanol records (pyruvate-fermentation-to-acetoin-iii.yaml, ethanol-degradation.yaml). |
| `GO:0019657` | pyruvate fermentation to propionate | Insufficient / disconnected Rhea | Pyruvate fermentation to propionate has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions under GO:0019657. |
| `GO:0019658` | bifid shunt | Insufficient / disconnected Rhea | Bifid shunt has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions under GO:0019658. |
| `GO:0019664` | mixed acid fermentation | Umbrella / superpathway | Branched mixed-acid fermentation umbrella combining acetate, formate, ethanol, lactate, and succinate branches (several individual branches already in corpus). |
| `GO:0019676` | ammonia assimilation cycle | Duplicate / covered | Covered by existing glutamate/glutamine biosynthesis records (l-glutamine-biosynthesis, l-glutamate-biosynthesis). |
| `GO:0030645` | acetyl-CoA fermentation to butanoate | Insufficient / disconnected Rhea | Acetyl-CoA fermentation to butanoate has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions under GO:0030645. |
| `GO:0033384` | geranyl diphosphate biosynthetic process | Duplicate / covered | Covered by existing prenyl-diphosphate records (trans-trans-farnesyl-diphosphate-biosynthesis, hexaprenyl-diphosphate-biosynthesis). |
| `GO:0033386` | geranylgeranyl diphosphate biosynthetic process | Duplicate / covered | Covered by existing polyprenyl-diphosphate biosynthesis records; in M. tuberculosis GGPP synthesis overlaps terpene precursor steps in tuberculosinol-biosynthetic-process.yaml (Batch 4). |
| `GO:0033468` | CMP-keto-3-deoxy-D-manno-octulosonic acid biosynthetic process | Withheld / open issue | Withheld under GitHub issue #346 (cmp-kdo-biosynthesis.yaml archived in deferred/ pending alpha/beta-Kdo stereochemical resolution). |
| `GO:0033498` | galactose catabolic process via D-galactonate | Duplicate / covered | Covered by d-galactonate-degradation.yaml (MetaCyc:GALACTCAT-PWY) and galactose-degradation.yaml. |
| `GO:0033499` | beta-D-galactose catabolic process via UDP-galactose, Leloir pathway | Duplicate / covered | Covered by galactose-degradation.yaml (gomodel:YeastPathways_YEAST-GALACT-METAB-PWY, Leloir pathway). |
| `GO:0036088` | D-serine catabolic process | Duplicate / covered | D-serine catabolism is a single-step dehydratase reaction (DsdA: D-serine -> pyruvate + NH3); additional tagged yeast proteins reflect unrelated serine/threonine dehydratases. |
| `GO:0042128` | nitrate assimilation | Duplicate / covered | Covered by nitrate-reduction-viii.yaml and nitrate-reduction-i-denitrification.yaml. |
| `GO:0042413` | carnitine catabolic process | Duplicate / covered | Covered by l-carnitine-degradation-i.yaml (PathBank:SMP0002051). |
| `GO:0043421` | anthranilate catabolic process | Single-step / paralog-only | Anthranilate catabolism has only 1 reviewed microbial protein under GO:0043421. |
| `GO:0045312` | nor-spermidine biosynthetic process | Single-step / paralog-only | Nor-spermidine biosynthesis has only 1 reviewed microbial protein under GO:0045312. |
| `GO:0046254` | anaerobic toluene catabolic process | Insufficient / disconnected Rhea | Anaerobic toluene catabolism has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:0046363` | ribitol catabolic process | Insufficient / disconnected Rhea | Ribitol catabolism has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:0051159` | D-arabitol catabolic process | Insufficient / disconnected Rhea | D-Arabitol catabolism has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:0052574` | UDP-galactose biosynthetic process | Duplicate / covered | Covered by galactose-degradation.yaml (Leloir GalK/GalT/GalE UDP-galactose generation). |
| `GO:0061621` | canonical glycolysis | Duplicate / covered | Covered by glycolysis-i-from-glucose-6-phosphate.yaml (gomodel:YeastPathways_GLYCOLYSIS). |
| `GO:0070681` | glutaminyl-tRNAGln biosynthesis via transamidation | Authority-blocked (GenericPolynucleotide) | Glutaminyl-tRNA(Gln) transamidation (GatCAB) requires whole Rhea GenericPolynucleotide tRNA carriers not supported by rhea-components-rdf-gz. |
| `GO:0071768` | mycolic acid biosynthetic process | Umbrella / superpathway | Mycobacterial mycolic acid biosynthesis is an iterative FAS-I/FAS-II meromycolate elongation + Claisen condensation superpathway with variable chain-length generic lipids. |
| `GO:0071769` | mycolate cell wall layer assembly | Umbrella / superpathway | Mycolate cell wall layer assembly operates on polymeric arabinogalactan-mycolate cell-envelope substrates. |
| `GO:0120575` | L-dopa catabolic process | Single-step / paralog-only | L-DOPA catabolism maps to 1 reviewed microbial protein under GO:0120575. |
| `GO:0140371` | ornithine lipid biosynthetic process | Single-step / paralog-only | Ornithine lipid biosynthesis has only 1 reviewed microbial protein/Rhea reaction. |
| `GO:0140872` | viridicatumtoxin biosynthetic process | Insufficient / disconnected Rhea | Viridicatumtoxin biosynthesis in P. aethiopicum has only 2 reviewed Rhea reactions, both generic prenyl-diphosphate steps (RHEA:19362/22409); pathway-specific polyketide tailoring reactions lack Rhea 139/142 entries. |
| `GO:0140873` | paxilline biosynthetic process | Insufficient / disconnected Rhea | Paxilline biosynthesis in P. paxilli has only 3 reviewed Rhea reactions, all generic GGPP synthase steps (RHEA:17654/19362/22409); indole-diterpene cyclization/oxidation steps lack Rhea 139/142 entries. |
| `GO:0160254` | tRNA queuosine(34) biosynthetic process from salvaged queuosine or its precursors | Insufficient / disconnected Rhea | tRNA queuosine(34) salvage has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions (and involves tRNA GenericPolynucleotide substrates). |
| `GO:1900998` | nitrobenzene catabolic process | Insufficient / disconnected Rhea | Nitrobenzene catabolism has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:1901121` | tobramycin biosynthetic process | Single-step / paralog-only | Tobramycin biosynthesis has only 1 reviewed protein in Streptoalloteichus tenebrarius. |
| `GO:1901168` | 3-chlorocatechol catabolic process | Single-step / paralog-only | 3-Chlorocatechol catabolism in C. necator maps only to paralogs TfdFI/TfdFII catalyzing the same maleylacetate reductase step (RHEA:16981/16985). |
| `GO:1901180` | spheroidene biosynthetic process | Single-step / paralog-only | Spheroidene biosynthesis maps to 1 reviewed protein (CrtI/CrtD) under GO:1901180. |
| `GO:1901268` | cephalosporin C biosynthetic process | Insufficient / disconnected Rhea | Cephalosporin C biosynthesis has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:1901271` | lipooligosaccharide biosynthetic process | Umbrella / superpathway | Broad 34-reaction lipooligosaccharide/LPS outer-membrane superpathway overlapping existing lipid-IVA/Kdo/O-antigen records. |
| `GO:1901285` | 5,6,7,8-tetrahydromethanopterin biosynthetic process | Single-step / paralog-only | 5,6,7,8-Tetrahydromethanopterin biosynthesis has only 1 reviewed microbial protein/Rhea reaction. |
| `GO:1901744` | 2-deoxystreptamine biosynthetic process | Insufficient / disconnected Rhea | 2-Deoxystreptamine biosynthesis has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions under GO:1901744. |
| `GO:1901769` | carbapenem biosynthetic process | Insufficient / disconnected Rhea | Carbapenem biosynthesis has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:1901782` | p-cumate catabolic process | Insufficient / disconnected Rhea | p-Cumate catabolism has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:1901785` | p-cresol catabolic process | Single-step / paralog-only | p-Cresol catabolism has only 1 reviewed microbial protein/Rhea reaction. |
| `GO:1901802` | 1,5-anhydro-D-fructose catabolic process | Insufficient / disconnected Rhea | 1,5-Anhydro-D-fructose catabolism has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:1901815` | astaxanthin biosynthetic process | Insufficient / disconnected Rhea | Astaxanthin biosynthesis has 0 reviewed microbial UniProt proteins with approved Rhea 139/142 reactions. |
| `GO:2001059` | D-tagatose 6-phosphate catabolic process | Single-step / paralog-only | D-Tagatose 6-phosphate catabolism in E. coli has only 1 Rhea reaction (GatY/GatZ aldolase). |
| `GO:2001120` | methanofuran biosynthetic process | Insufficient / disconnected Rhea | Methanofuran biosynthesis in M. jannaschii has only 2 disconnected initial branch enzymes (MfnA tyrosine decarboxylase, MfnB HMF-P synthase); linking enzymes MfnC/D/E lack reviewed Rhea reactions. |
| `GO:2001295` | malonyl-CoA biosynthetic process | Single-step / paralog-only | Malonyl-CoA biosynthesis in E. coli is a single heterotetrameric ACCase reaction (AccABCD, split into biotin carboxylase + carboxyltransferase half-reactions with carrier states). |
