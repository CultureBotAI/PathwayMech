# GO:0033611 oxalate catabolic process: Oxalobacter formigenes Frc/Oxc route

Record: `data/pathways/oxalate-catabolic-process.yaml` (added 2026-12-01).

## Scope

GO:0033611 ("oxalate catabolic process") is current in the pinned GO 2026-07-26
release and in QuickGO, but it is not route-specific: other organisms break down
oxalate with oxalate decarboxylase or oxalate oxidase. QuickGO lists no child
terms, so no narrower GO term exists. The record is therefore scoped, through
its description and `taxa` only, to the two-step CoA-dependent route of
*Oxalobacter formigenes* (NCBITaxon:847). The precedent
`fructoselysine-catabolic-process.yaml` is only a partial analogy: GO:1901281
carries a UniPathway definition cross-reference naming that record's exact
route, whereas GO:0033611 has none. A route-specific MetaCyc or KEGG pathway id
was not evaluated in this session (BioCyc access was blocked and KEGG was not
queried); whether to keep the GO id is a maintainer decision.

| Step | Enzyme | UniProtKB | Directional Rhea | Master |
| --- | --- | --- | --- | --- |
| 1 | Frc, formyl-CoA:oxalate CoA-transferase | O06644 | RHEA:16546 `formyl-CoA + oxalate => oxalyl-CoA + formate` | RHEA:16545 |
| 2 | Oxc, oxalyl-CoA decarboxylase (ThDP, ADP-activated) | P40149 | RHEA:19334 `oxalyl-CoA + H(+) => formyl-CoA + CO2` | RHEA:19333 |

Formyl-CoA is the product of step 2 and the CoA donor of step 1, so it is
regenerated; the net conversion is oxalate(2-) + H(+) to formate + CO2. The 1985
type-strain measurement (PMID:3994481) reports about 1 mol CO2 and 0.9 mol
formate per mol oxalate, with 1 mol of protons consumed.

## Left out of the graph, on purpose

- **OxlT oxalate:formate antiport and proton-motive ATP generation.** These are
  described in PMID:15213226 but are not chemical reactions with sourced Rhea
  transport nodes in this record.
- **Frc succinate side activity (RHEA:71735).** UniProt and PMID:2361939 report
  it; it is mentioned in the Frc catalysis edge description only.
- **CoA inhibition of Oxc.** UniProt ACTIVITY REGULATION records it with no
  evidence code; only the ADP activation, which PMID:16216870 states, is modeled.
- **The Oxc metal cofactor.** UniProt P40149 has a second COFACTOR comment
  naming a generic metal cation (CHEBI:25213, "Binds 1 metal ion per subunit",
  no evidence code), Mg(2+) (CHEBI:18420) binding-site features at residues 452,
  479 and 481 (ECO:0000269, PMID:16216870 and PMID:17637344), and GO:0000287
  magnesium ion binding (IDA, PMID:16216870). The generic cofactor and the
  specific binding-site ion differ in identity, so no metal `has_cofactor` edge
  is added here; issue #830 tracks adding a Mg(2+) edge from the feature
  evidence.
- **E. coli YfdW/YfdU (P69902/P0AFI0).** PMID:18245280 leaves physiological
  oxalate catabolism in E. coli open, and PMID:23335415 concerns acid tolerance,
  not consumption. Neither is used.
- **EC numbers (2.8.3.16, 4.1.1.8).** Kept as metadata only: the `enzyme`
  authority is pinned to enzyme.dat 2026-09-02 and adding EC nodes would need a
  separate source-version review.
- **A `precedes` back-edge from RHEA:19334 to RHEA:16546.** The regeneration of
  formyl-CoA is already explicit in the participant edges
  (`RHEA:19334 produces CHEBI:57376`, `CHEBI:57376 consumes RHEA:16546`).

## Evidence notes

- **GO:0033611 has no definition cross-reference** (QuickGO and pinned GO), so
  the template's QuickGO-to-UniPathway `part_of` pattern cannot be copied. The
  `part_of` and `precedes` edges rest on the UniProt PATHWAY comments (UPA00540
  step 1/2 on O06644, ECO:0000255 HAMAP-Rule MF_00742; step 2/2 on P40149, no
  evidence code), on the UniProt GO:0033611 annotations (P40149 IDA,
  ECO:0000314, PMID:16216870; O06644 IEA UniRule only) and on abstract quotes
  from PMID:9150242 (including the activation-then-decarboxylation order),
  PMID:16216870 and PMID:15213226.
- **PMID:2708315** (purified native Oxc, 1989) says the enzyme catalyzed "the
  thiamine PPi-dependent decarboxylation of oxalyl-CoA to formate and carbon
  dioxide". Rhea and UniProt give formyl-CoA and CO2; the graph follows Rhea,
  quotes the whole sentence and records the discrepancy in the edge description.
- **PMID:8157618** (Lung, Baetz and Peck 1994) cloned and sequenced *oxc*;
  UniProt P40149 cites it for NUCLEOTIDE SEQUENCE [GENOMIC DNA] and PARTIAL
  PROTEIN SEQUENCE. Its abstract reports that the *oxc* product overexpressed in
  *E. coli* "cross-reacted antigenically with native enzyme" and "exhibited
  enzymatic activity similar to that of the purified native enzyme". Edge-010
  quotes that whole sentence and records the UniProt citation as a structured
  assertion, so attributing the native measurement of PMID:2708315 to P40149 now
  rests on cited sources (issue #850). The abstract does not say which native
  preparation was compared, so equating it with the 1989 enzyme is still a
  curator inference; its "homodimers" for the recombinant product differ from
  the UniProt homotetramer. Both points are stated in the edge description. The
  item has no `assay_taxon`, because the assayed product is recombinant.
- **`assay_taxon`** is set only where the cited source documents native
  *O. formigenes* material (PMID:2361939, PMID:2708315, PMID:3994481). UniProt
  evidence mixing native and recombinant enzyme carries none.
- **PMID:17637344** does not name the organism in its abstract. It is used only
  as one of the UniProt catalytic-activity citations, not quoted.
- All quotes are exact substrings of the Europe PMC core `abstractText`
  retrieved on 2026-12-01, or 2026-12-02 for PMID:8157618 (checked by
  `scripts/adhoc/verify_oxalate_catabolism_evidence_20261201.py`). None of the
  eight articles is in the Europe PMC open-access subset (`isOpenAccess: N`),
  so no full text was retrieved.

## Sources retrieved 2026-12-01 and 2026-12-02 (anonymous public APIs)

| Reference | URL | SHA-256 of the response | Europe PMC license field |
| --- | --- | --- | --- |
| PMID:2361939 | Europe PMC core search, EXT_ID:2361939 | b564019c6d44a58332fe7b3fbce22a698ed08db63e73ff45421505cc6855b089 | none |
| PMID:9150242 | Europe PMC core search, EXT_ID:9150242 | 1aef599cf93afbdab2444e9c902d9521c50c56040015be4327658be81ae258c3 | none |
| PMID:15213226 | Europe PMC core search, EXT_ID:15213226 | fd277c9cc4625bac45975782b2af7767917a23f63dd11c990306dbb2aa2fcff9 | cc by |
| PMID:16216870 | Europe PMC core search, EXT_ID:16216870 | 5b529f59d0b20cd2bc5b120cb5da0147ff38454658efcac5ba82cc4af8813706 | cc by |
| PMID:17637344 | Europe PMC core search, EXT_ID:17637344 | e74ae2fc7702776073ff04f748ba305423ab821c1436188823704dbee64ac6e4 | none |
| PMID:2708315 | Europe PMC core search, EXT_ID:2708315 | f579abb75c8acf00fe19c90843af51f8982620c4c04afbc48b448605608bae34 | none |
| PMID:3994481 | Europe PMC core search, EXT_ID:3994481 | ce8a21b43b2b575157d91874631319e05812f4e902c38e603602630acc9d3b16 | none |
| PMID:8157618 | Europe PMC core search, EXT_ID:8157618 (retrieved 2026-12-02) | 76280f9ee49b63f5ee1ec1606cde591d9e907c7d3595995a9a07e91af483ec90 | none |
| UniProtKB:O06644 | https://rest.uniprot.org/uniprotkb/O06644.json (release 2026_04, entry 144) | e83022a9712bbc8f810cfc01218b4b693ee93a56ef336a28a7475598fdd111c4 | CC-BY-4.0 |
| UniProtKB:P40149 | https://rest.uniprot.org/uniprotkb/P40149.json (release 2026_04, entry 127) | 71396e718c300e121793f59b072e02c6b2e04d222c42b37080274e6fb37c05da | CC-BY-4.0 |
| GO:0033611 | https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0033611 | 45952e6a211caac46d1a44409a040162bf16d359dd97ff4cfa52fb224422c94a | CC-BY-4.0 |
| RHEA:16546, RHEA:19334 | tracked Rhea 142 original, `research/pathway_additions/2026-10-15-next-264/source-evidence/chemistry/originals/rhea.rdf.gz` | 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf | CC-BY-4.0 |

The Europe PMC query URL is
`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:<PMID>%20AND%20SRC:MED&resultType=core&format=json`.
Raw abstracts are not committed; the originals are kept outside the repository.

## Identifier authority additions

The validator's identifier gate reads only committed snapshots, so the record
needs these terms to pass `just validate`:

- `data/identifier_authorities/ontology.json`: GO:0033611, RHEA:16546,
  RHEA:19334, CHEBI:57376, CHEBI:57388 and NCBITaxon:847, projected from the
  pinned OAK Semantic SQL databases. Their source entries (`go-2026-07-26`,
  `chebi-255`, `ncbitaxon-2026-07-12`, `rhea-139`) are unchanged; the local
  databases hash to the committed digests.
- `data/identifier_authorities/sources.json` and `conf/identifier_sources.json`:
  two per-entry `uniprot` sources (`oxalate-catabolism-uniprotkb-o06644`,
  `oxalate-catabolism-uniprotkb-p40149`), the same bytes the record's references
  hash. The manifest is `uniprot-authorities.json` in this directory.

The additions are purely additive (no existing line changes). To check them,
first run the fetch script (or obtain the same bytes), then copy
`uniprot-O06644/UniProt-O06644.json` and `uniprot-P40149/UniProt-P40149.json`
into `<cache-dir>/oxalate-catabolism/`, the layout the manifest `path` expects:

```bash
uv run python -m scripts.adhoc.replay_oxalate_catabolism_authorities_20261201 \
  --oak-dir /path/to/oaklib --cache-dir /path/to/identifier-sources \
  --scratch-dir /path/to/durable-scratch
```

## Duplicate check

Before writing, `rg --no-ignore --hidden -i -F` (ignored and hidden files
included; `.git/` skipped) for GO:0033611, RHEA:16545, RHEA:16546, RHEA:19333,
RHEA:19334, O06644, P40149, "oxalate catabolic" and "oxalate degradation" over
the fresh worktree, plus GO:0033611, RHEA:16546, RHEA:19334, O06644 and P40149
over `data/`, `research/` and `conf/` of the main checkout, found no hits. `gh pr list` (open and all states, search
"oxalate") found no PR adding the record.
