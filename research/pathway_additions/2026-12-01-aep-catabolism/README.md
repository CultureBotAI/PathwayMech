# GO:0019635 2-aminoethylphosphonate catabolic process (S. Typhimurium LT2)

Checked 2026-12-01. Scope: one record,
`data/pathways/2-aminoethylphosphonate-catabolic-process.yaml`, from the ranked
pathway dossier (rank 3). This is a bounded addition, not a phosphonate survey.

## Duplicate check

Before writing, an `rg --no-ignore --hidden -i -F` search of a fresh `origin/main`
worktree (d2f73822, `.git` excluded) looked for GO:0019635,
PHOSPHONOTASE-PWY, PWY-6832, PWY-7447, RHEA:17021/17022/18905/18906, P96060,
Q7ZAP3, aminoethylphosphonate, `aminoethyl)phosphon`, ciliatine and PMIDs
12107130, 9649311 and 7592415. No record or research ledger matched. The only
hits were incidental: an unrelated MetaCyc cofactor list in `sources.json`
(Mg2+), two MetaCyc XML originals, and iModulonDB and formal-chemistry source
text. `gh pr list` and `gh issue list` (all states) found no PathwayMech PR or
issue for aminoethylphosphonate, phosphonatase, GO:0019635, phnW or
phosphonoacetaldehyde.

## Sources

| Source | Retrieved | SHA-256 |
| --- | --- | --- |
| Europe PMC core, PMID:12107130 | 2026-12-01 | `76d17ba1…77de` |
| Europe PMC core, PMID:9649311 | 2026-12-01 | `d60dee0d…a2d6` |
| Europe PMC core, PMID:7592415 | 2026-12-01 | `ea7b9d95…c648` |
| UniProtKB P96060 JSON (2026_04, entry 140) | 2026-12-01 | `7689b0cf…a7ce` |
| UniProtKB Q7ZAP3 JSON (2026_04, entry 127) | 2026-12-01 | `40239cd7…07f9` |
| QuickGO GO:0019635 | 2026-12-01 | `1f8b5764…a8a0` |
| Rhea RDF 142 (cached original in `2026-10-15-next-264`) | pinned | `8ee48d70…edf` |

Europe PMC `fullTextXML` returned HTTP 500 for PMC135204 and PMC177490. Both
articles are in PMC but flagged `isOpenAccess: N`, so no full text was used.
PMID:9649311 has no PMC copy. All quotes are abstract or title text. Raw
responses stay outside the repository. They were registered in the shared
literature store, where Drive publication is pending.
`scripts/adhoc/fetch_aep_catabolism_sources_20261201.py` re-fetches them.
`scripts/adhoc/check_aep_catabolism_quotes_20261201.py` checks that all 14
quotes are exact substrings of the retrieved fields and at most 400 characters.

## Evidence limits

- UniProt CATALYTIC ACTIVITY comments for P96060 and Q7ZAP3 carry no evidence
  code. Neither entry has a PATHWAY or UniPathway comment. Catalysis, membership
  and order therefore rest on primary-abstract quotes, not UniProt ECO codes.
- PhnW is reversible in vitro (Keq 0.5 at pH 8.5, PMID:12107130). The catabolic
  direction RHEA:17022 is a curation choice.
- PMID:9649311 studies both the *B. cereus* and the *S. typhimurium* enzymes. The
  general hydrolysis sentence is paired with the *S. typhimurium*-specific
  cloning and Schiff-base sentences. UniProt cites the paper for strain LT2.
- No single retrieved abstract names both PhnX and AEP. The RHEA:18906
  `part_of` edge and the `precedes` edge join three statements: the LT2
  phosphonatase pathway for phosphonate breakdown (PMID:7592415), phosphonatase
  hydrolysis of phosphonoacetaldehyde (PMID:9649311), and phosphonoacetaldehyde
  as the AEP transaminase product (PMID:12107130). They also rely on the shared
  Rhea Compound_1155 (CHEBI:58383). Edge descriptions state this explicitly.
- The PLP `has_cofactor` edge uses UniProt COFACTOR with ECO:0000269 (PMID:12403617,
  crystal structure). It keeps UniProt's caution that the expected Lys-194 Schiff
  base was not observed.

## Deliberately omitted

- The PhnX Mg2+ cofactor: UniProt has only ECO:0000250 (by similarity).
- PhnSTUV transport and Pho-regulon (PhoB) induction, from PMID:7592415: context
  only, with no separately sourced graph nodes.
- EC numbers, which have no pinned enzyme.dat original. MetaCyc
  PHOSPHONOTASE-PWY / PWY-6832 / PWY-7447, which are not needed and not fetched.
- The C-P lyase pathway, which LT2 lacks (PMID:7592415). It is covered for
  *E. coli* by `methylphosphonate-degradation-i.yaml`.

## Authority snapshots

The pinned OAK Semantic SQL databases had SHA-256 values equal to the committed
`ontology.json` pins: go 2026-07-26, chebi 255, ncbitaxon 2026-07-12 and rhea 139.
The Rhea 139 labels for RHEA:17022 and RHEA:18906 equal the Rhea 142 RDF
equations, so `conf/rhea_identifier_updates.json` is unchanged.
`scripts/adhoc/project_aep_catabolism_authorities_20261201.py` runs the
repository builders over a scratch corpus holding only this record. It
appended five ontology terms (GO:0019635, RHEA:17022, RHEA:18906, CHEBI:57418,
CHEBI:58383) and two UniProt terms from the two-entry manifest
`authorities.json`, which is also appended to `conf/identifier_sources.json`. It
fails if any existing source or term differs. Without `--apply` it replays and
checks the committed values.
