# PR #956, batch A1 — 29 December 2026

The starting files were 12 pathway records and their 12 creation histories from
[PR #956](https://github.com/CultureBotAI/PathwayMech/pull/956) at
`64a1ff90175ab6bc7b1a381c4da8dbc123033c2b`. Eight pathways received edits.
DIF-1, 4-nitrophenol, naphthalene and salicylic acid retain their submitted YAML.

The 12 final YAML files contain **33 reactions** (33 distinct Rhea IDs),
**29 proteins** (distinct UniProtKB accessions), **82 metabolites and cofactors**
(distinct ChEBI IDs), **263 mechanistic edges** and **33 publications** (distinct
PMIDs). Of the 82 chemicals, 77 occur as small molecules and seven as cofactors.
Two occur in both roles.

## Evidence manifest

| Source | Role in A1 | SHA-256 and scope |
| --- | --- | --- |
| Rhea 139 | The `rhea-139` authority verifies the IDs and labels of all 32 inherited reactions. | `dfb4ba7378192eeba99176ced48ab419714bb97e21e5b7c8499bdd2369fb143b` for the uncompressed Semantic SQL database |
| Rhea 143, 2026-11-04 | The inherited edge assertions cite the reaction sides and participants in the [Rhea RDF export](https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz). The version and digest come from the 32 references in #956. This batch did not reacquire the export. | `8f858aff8d984d8e882b90fac0d81d6980589fb819b460da388ccb796195fa25` for the cited batch RDF artifact |
| Rhea 142, 2026-09-02 | For the new CarC reaction alone, the existing `rhea-rdf-142` source supplies both the authority label and reaction evidence. The ontology builder's RDF reader verified RHEA:36612 against the [retained original](../2026-10-15-next-264/source-evidence/chemistry/originals/rhea.rdf.gz). | `8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf` for the complete gzip RDF, checked locally |

The [ChEBI compound response](https://www.ebi.ac.uk/chebi/backend/api/public/compound/73943/)
provides the released product's identifier and preferred name in `ontology.json`.
The UniProtKB source manifest covers all 29 proteins, including CarC (Q9XB59).
None of the six accessions flagged in cohort finding 10 occurs in A1.

## Findings

| Finding | Record | Change |
| --- | --- | --- |
| F1 | Sophorolipid | Edge 002 now quotes the UGTA1 result in PMID:24242247 and cites E7CQW6 for the 18-hydroxy substrate. |
| F2 | Cyclopentanol | Edges 003 and 004 use the Q8GAV9 and Q8GAW0 activity assignments. The cluster and growth observations remain on pathway membership edges. |
| F3 | dUMP | Edges 003 and 004 separate Dcd and Dut assignments from pathway background and cite the hydrolysis mechanism in PMID:15208312. |
| F4 | L-idonate | Edge 006 quotes the IdnK phosphorylation step in PMID:9658018 and retains the uncoded P39208 assignment. |
| F5 | Phenanthrene | The description and PhdI/PhdJ edges distinguish the (3Z) database structure from the trans designation in PMID:9473051 and the Q79EM8 name. Biological geometry remains unresolved. |
| F6 | Carbapenem | Edges 019–029 add the CarC net reaction, Fe(2+) cofactor and transfer from CarA through formation of CHEBI:73943. |
| F7 | 2-Deoxystreptamine | The description drops the BtrN comparison and, with edge 003, limits RHEA:33884 to NAD(+). NADP(+) use remains outside the graph. |
| F8 | Mannosylglycerate | Edge 005 cites the O58690 HAMAP family assignment separately from experimental Mg(2+) evidence. |
