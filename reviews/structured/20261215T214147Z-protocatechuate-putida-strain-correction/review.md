# Scientific successor review of protocatechuate catabolic process, ortho-cleavage

- Review: 20261215T214147Z-protocatechuate-putida-strain-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Four PcaGH relationships now distinguish the historical PHK preparation from P. putida ATCC 23975. The P. putida graph retains protocatechuate turnover, both component types and a ferric cofactor. The two copy-number fields that came from PHK have been removed.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0019618 | data/pathways/protocatechuate-ortho-cleavage.yaml | maintained | protocatechuate catabolic process, ortho-cleavage |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | GO:0019618 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | GO:0019618 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: GO:0019618.

Four PcaGH relationships now distinguish the historical PHK preparation from P. putida ATCC 23975. The P. putida graph retains protocatechuate turnover, both component types and a ferric cofactor. The two copy-number fields that came from PHK have been removed.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: GO:0019618.

The original 1993 paper identifies ATCC 23975 and compares native and recombinant alpha/beta enzyme preparations. The wild-type kinetics in Table 2 are literature comparisons. The separate 2PCD structure contains both subunits and ferric sites. All 45 triples retain their endpoints and directions. The 1981 nomenclature was reconciled with the same laboratory’s 1983 correction of the strain name, Chang and Zylstra’s 1998 explicit identification, and the PHK and ATCC 23975 culture collection entries. The original scans of Frazee pp. 6194 and 6199 identify the authentic P. putida preparation and distinguish the iron content of isolated enzyme from crystallographic sites. The original 2PCD mmCIF names P. putida in its entity source and records an unknown value for _entity_src_gen.gene_src_strain.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: GO:0019618.

Resolve the PHK taxon finding on the four corrected edges. Preserve the resolved PcaB finding and its separation between the KT2440 crystal and the PRS2000 preparation. The unresolved oligomeric state of the historical PcaD preparation remains a distinct finding.

### Native and generated graph agreement

representation: supported. Targets: GO:0019618.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### pcad-assembly: PcaD peptide identity is narrowed and the native assembly remains unresolved

major / open / confirmed; issue key: aromatic-cleavage-20261212-pcad-assembly.

The 1980 PRS2260 hydrolase was interpreted as a trimer from the apparent native and strongly denatured masses. The 1984 monomer statement cites unpublished sequencing. Two subsequent printed sequence comparisons constrain protein identity without measuring the oligomer. The 1980 37-residue N terminus differs at three positions from KT2440 Q88N36, and at one from the NBRC 14164 type-strain translation. The 1987 P. putida tryptic peptide matches all 21 residues at positions 172–192 in the type-strain PcaD and differs twice in KT2440. Its donor strain is unspecified.

### pcab-assembly: The PcaB tetramer annotation identifies its source and the distinct 1RE5 preparation

major / resolved / confirmed; issue key: aromatic-cleavage-20261212-pcab-assembly.

On proto-029, MetaCyc supplies the four-subunit coefficient. The 1RE5 crystal contains four 450-residue chains of a KT2440-attributed protein expressed in E. coli. Its sequence differs from the PRS2000 pPX81 translation in six of the first 183 residues. The PRS2000 extract and recombinant activity assays leave the native oligomeric state of that preparation undetermined.

Disposition: The predecessor expressly allowed retaining a source-attributed, unverified assembly annotation. The native coefficient is attributed to MetaCyc, the structural comparison names its construct, and the review retains the historical PRS2000 oligomeric state as a limitation. This fulfills the annotation action.

### pcagh-phk-taxon: PHK strain attribution corrected across all four PcaGH assignments

major / resolved / confirmed; issue key: protocatechuate-20261215-pcagh-phk-taxon.

The prior graph assigned measurements from PHK to P. putida. The native record now identifies PHK as B. cepacia DBO1 (ATCC 29424), cites strain-specific P. putida measurements and withholds the mixed source frame’s two fixed component counts. The full 1981 title is preserved.

Disposition: The four affected edges and subject qualifiers now distinguish the two organisms. The graph carries no copy-number inference from the PHK measurements. The separate 1982 notice remains explicitly uninspected.

## Recommended Actions And Acceptance Checks

### resolve-pcad-assembly

Seek intact-chain or sequence-resolved assembly evidence for the original PRS2260 preparation. Preserve the Arg36/Trp37 mismatch, the unspecified internal-peptide strain, and the disagreement between the 1980 and 1984 assembly interpretations.

- Inspect original preparation-specific oligomer measurements and exact sequence or strain identity.
- Preserve competing historical evidence and source-access limits; write supported corrections through native history and save a successor assessment after required checks.

### resolve-pcab-assembly

The source-attribution action is complete. A future solution-state measurement on a sequence-identified PRS2000 PcaB preparation could establish its biological subunit count and justify a new preparation-specific assertion.

- Inspect original preparation-specific oligomer measurements and exact sequence or strain identity.
- Preserve competing historical evidence and source-access limits; write supported corrections through native history and save a successor assessment after required checks.

### correct-pcagh-phk-taxon

The corrected record identifies both strains and assigns the qualitative P. putida claims to the appropriate biochemical and structural sources. Both unsupported coefficients are removed and the 1982 bibliographic correction remains separately qualified.

- Name the historical PHK/DBO1 material and ATCC 29424 in the relevant provenance and preserve the 1981 bibliographic title.
- Check proto-023, proto-027, proto-028 and proto-032, including their subject qualifiers. Distinguish source database statements, PHK observations and independent P. putida preparation evidence.
- Verify the applied record and its page and KGX projections. Keep the scope of the separate 1982 published correction explicit unless its body is independently inspected.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/protocatechuate-ortho-cleavage.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 45 top-level edges, 0 detailed contexts, and 50 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Resolve the PHK taxon finding on the four corrected edges. Preserve the resolved PcaB finding and its separation between the KT2440 crystal and the PRS2000 preparation. The unresolved oligomeric state of the historical PcaD preparation remains a distinct finding. |
| projection | Final generated record page and KGX export for GO:0019618; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The original 1993 paper identifies ATCC 23975 and compares native and recombinant alpha/beta enzyme preparations. The wild-type kinetics in Table 2 are literature comparisons. The separate 2PCD structure contains both subunits and ferric sites. All 45 triples retain their endpoints and directions. |
| pcad-n-terminus | PMID:6776535; Scanned p. 5368, Figure 6, Pseudomonas Hydrolase rows numbered 1–20 and 21–37; Figure 7, bottom row, checks positions 1–30. P. 5366 and reference 4 on p. 5369 identify the source study. | supports | Mature residues 18–19 are Glu–Asn. Residue 36 is Arg. The full numbered N-terminal sequence was inspected against both comparator translations. |
| pcad-tryptic | PMID:3804974; Scanned p. 708, Figure 5, lower enol-lactone hydrolase row and caption, with accompanying Discussion and acknowledgments. | supports | The 21-residue tryptic peptide from P. putida enol-lactone hydrolase was supplied by Yeh. The printed position 60 pertains to the separate dienelactone hydrolase row. The location in the enol-lactone hydrolase and the source strain were not specified. |
| pcad-type-translation | NCBIProtein:BAN52781.1; DDBJ DAD translation, NBRC 14164, gene pcaD, locus PP4_09280, precursor residues 2–38 and 172–192. | supports | Of the N-terminal residues, 36/37 agree. The historical Arg36 aligns to Trp37 of the 263-residue reference translation. The internal peptide matches all 21 residues at 172–192. |
| pcad-kt2440 | UniProtKB:Q88N36; Retained UniProtKB entry, /sequence/value, precursor residues 2–38 and 172–192. | supports | KT2440 differs at three positions in the N-terminal comparison and at two positions in the independently published tryptic peptide comparison. |
| pcab-prs2000-activity | DOI:10.18419/opus-1709; University of Stuttgart dissertation, Manuscript 1, pp. 47–51, Table 1 and expression cloning, p. 61, PRS2000 results. | supports | Protocatechuate-grown PRS2000 extract and partially purified N-terminally His-tagged PcaB from E. coli BL21(pSHPpCMLE) had 2.0 and 240 U/mg protein, respectively, with 3-carboxy-cis,cis-muconate. |
| pcab-1re5 | DOI:10.2210/pdb1re5/pdb; 1RE5 mmCIF, _pdbx_struct_assembly id 1; entity 1 polymer sequence, gene source, host and chains; _struct_ref_seq_dif at 64. | supports | The KT2440-attributed preparation forms a crystallographic homotetramer. Its Thr64 conflicts with Val64 of the mapped Q88N37 reference. |
| pcab-prs2000-sequence | NCBIProtein:AAA25920.1; NCBI GenPept, Williams et al. pcaB, L17082.1:75..1298, source PRS2000, library pPX81, ORIGIN residues 1–183. | supports | The deposited PRS2000 translation differs from 1RE5 at six positions in the upstream 183 residues. The frameshift caution and incomplete historical reference preclude a whole-protein identity assignment. |
| phk-1981-name | PMID:6273403 https://doi.org/10.1016/S0021-9258(18)42947-X; Original Materials, Bacterial Growth, p. 12673. The historical paper’s original text is visible on its publication profile. SHA-256 identifies the retained nomenclature reading. | supports | Bull and Ballou obtained the strain from D. W. Ribbons. They identify its earlier designation as Pseudomonas fluorescens PHK and use P. putida for that same material in 1981. |
| phk-1983-reidentification | PMID:6643491 https://doi.org/10.1016/S0021-9258(17)43877-4; Original first-page footnote on bacterial nomenclature, printed p. 14413. Its original text is visible on the publication profile. SHA-256 identifies the retained nomenclature reading. | supports | The laboratory identifies its former P. fluorescens PHK and its 1981 P. putida as the same material and explicitly reclassifies it as Pseudomonas cepacia. |
| phk-1998-name | PMID:9851995 https://doi.org/10.1128/JB.180.24.6529-6537.1998; Original ASM article, Materials and Methods, bacterial strains and plasmids, first paragraph; bibliography item 12. SHA-256 identifies the retained nomenclature reading. | supports | Chang and Zylstra identify Burkholderia cepacia DBO1, the Bull and Ballou 1981 material cited in reference 12, and Ribbons PHK as the same strain. They identify ATCC 29424 as the deposited PHK culture. |
| phk-atcc-29424 | ATCC 29424 https://www.atcc.org/products/29424; ATCC collection record, organism title, Strain designation and History / Deposited as. | supports | ATCC lists strain PHK as Burkholderia cepacia and records its historical deposit as Pseudomonas fluorescens. |
| frazee-source-strain | PMID:8407791; Original scanned J. Bacteriol. p. 6194. Abstract and both columns of the Introduction. | supports | The authors identify ATCC 23975 as P. putida under the revised nomenclature. They distinguish the alpha and beta chains and link the strain to its structural series. |
| frazee-iron-and-kinetics | PMID:8407791; Original scanned J. Bacteriol. p. 6199. Figure 5 and caption. Table 2, WT and recombinant rows, column headings, footnotes b–d and physical characterization. | supports | The WT and recombinant preparations show corresponding alpha and beta bands. Table 2 lists 6.0 and 8.4 mol Fe/mol enzyme respectively. The WT row, cited to earlier publications, and the recombinant row both report protocatechuate kinetics. The adjacent text distinguishes the crystallographic sites from the isolated enzyme iron measurements. |
| structure-2pcd | DOI:10.2210/pdb2pcd/pdb; wwPDB 2PCD mmCIF. _entity, _entity_src_gen.pdbx_gene_src_scientific_name, _pdbx_struct_assembly, _pdbx_struct_assembly_gen, _pdbx_struct_oper_list, _chem_comp and _atom_site. | supports | P. putida is the deposited source organism. The 24-chain author assembly and modeled Fe(III) belong to this structure. Six alpha and six beta chains and six modeled iron coordinates occur in the asymmetric unit. The source strain is unspecified in the mmCIF. |
| putida-atcc-23975 | https://www.atcc.org/products/23975; ATCC collection record, official organism and strain designation. | supports | ATCC lists Pseudomonas putida B-10 under accession 23975. The collection entry is independent of the ATCC 29424 PHK entry. |
| chang-publisher-nomenclature | PMID:9851995; Publisher Materials and Methods, Bacterial strains, plasmids, and media. First two sentences, retained text extraction. | supports | Chang and Zylstra explicitly identify the Bull and Ballou material, DBO1 and the historical Ribbons PHK strain, and give ATCC 29424 as the PHK deposit. |

## Limits And Additional Notes

- PcaD peptide data distinguish the compared protein sequences. Their combination does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership remains withheld.
- The direct primary solution-assembly evidence for the specific PRS2000 PcaB preparation remains unavailable. The 1RE5 crystallographic assembly has a different sequence.
- The 1982 correction is indexed at JBC 257:4010. Its text remains uninspected. The later nomenclature correction rests on independent primary evidence.
- The generic MetaCyc protein and subunit identifiers do not establish a sequence match to each experimental preparation. The crystallographic count describes the deposited structure; observed iron loading varies between preparations.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-protocatechuate-putida-strain-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of protocatechuate catabolic process, ortho-cleavage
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
summary: Four PcaGH relationships now distinguish the historical PHK preparation from
  P. putida ATCC 23975. The P. putida graph retains protocatechuate turnover, both
  component types and a ferric cofactor. The two copy-number fields that came from
  PHK have been removed.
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
  - path: data/pathways/protocatechuate-ortho-cleavage.yaml
    sha256: d45e073e113c3890bdc99136245fa6759a8d6f43ae76f7babff546d3c4040dee
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence/review.yaml
    sha256: 41dc117c4ed44b35bedae6729638642840758a1f6bed78cf71f427acf21cae6f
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
- target_id: GO:0019618
  path: data/pathways/protocatechuate-ortho-cleavage.yaml
  label: protocatechuate catabolic process, ortho-cleavage
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0019618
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
  - GO:0019618
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - GO:0019618
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0019618
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/protocatechuate-ortho-cleavage.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: d45e073e113c3890bdc99136245fa6759a8d6f43ae76f7babff546d3c4040dee
  summary: The current native record has 45 top-level edges, 0 detailed contexts,
    and 50 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 41dc117c4ed44b35bedae6729638642840758a1f6bed78cf71f427acf21cae6f
  summary: Resolve the PHK taxon finding on the four corrected edges. Preserve the
    resolved PcaB finding and its separation between the KT2440 crystal and the PRS2000
    preparation. The unresolved oligomeric state of the historical PcaD preparation
    remains a distinct finding.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for GO:0019618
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
  summary: The original 1993 paper identifies ATCC 23975 and compares native and recombinant
    alpha/beta enzyme preparations. The wild-type kinetics in Table 2 are literature
    comparisons. The separate 2PCD structure contains both subunits and ferric sites.
    All 45 triples retain their endpoints and directions.
- evidence_id: pcad-n-terminus
  kind: primary_source
  reference: PMID:6776535
  locator: Scanned p. 5368, Figure 6, Pseudomonas Hydrolase rows numbered 1–20 and
    21–37; Figure 7, bottom row, checks positions 1–30. P. 5366 and reference 4 on
    p. 5369 identify the source study.
  support: supports
  snapshot_sha256: da334714258d021e1f51bf57ad0f5b3f514e976e9c0cd979688cd7ed85da7a0f
  summary: Mature residues 18–19 are Glu–Asn. Residue 36 is Arg. The full numbered
    N-terminal sequence was inspected against both comparator translations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcad-tryptic
  kind: primary_source
  reference: PMID:3804974
  locator: Scanned p. 708, Figure 5, lower enol-lactone hydrolase row and caption,
    with accompanying Discussion and acknowledgments.
  support: supports
  snapshot_sha256: 8cd69e142b70dd859ea39b76f4273699eb7a951fa70db210a7ee36a1d687afdc
  summary: The 21-residue tryptic peptide from P. putida enol-lactone hydrolase was
    supplied by Yeh. The printed position 60 pertains to the separate dienelactone
    hydrolase row. The location in the enol-lactone hydrolase and the source strain
    were not specified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcad-type-translation
  kind: primary_source
  reference: NCBIProtein:BAN52781.1
  locator: DDBJ DAD translation, NBRC 14164, gene pcaD, locus PP4_09280, precursor
    residues 2–38 and 172–192.
  support: supports
  snapshot_sha256: 9b5566928226110f862a9dc4e83f11ebf8a1b9916ba2c46d6f163828ff8fe67b
  summary: Of the N-terminal residues, 36/37 agree. The historical Arg36 aligns to
    Trp37 of the 263-residue reference translation. The internal peptide matches all
    21 residues at 172–192.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcad-kt2440
  kind: primary_source
  reference: UniProtKB:Q88N36
  locator: Retained UniProtKB entry, /sequence/value, precursor residues 2–38 and
    172–192.
  support: supports
  snapshot_sha256: ddd53c9c676d8848d435db93b0abd422af2b88ad7854893f2770299fe861eef1
  summary: KT2440 differs at three positions in the N-terminal comparison and at two
    positions in the independently published tryptic peptide comparison.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcab-prs2000-activity
  kind: primary_source
  reference: DOI:10.18419/opus-1709
  locator: University of Stuttgart dissertation, Manuscript 1, pp. 47–51, Table 1
    and expression cloning, p. 61, PRS2000 results.
  support: supports
  snapshot_sha256: 7b4fdf2aaa6da364bb2e8581486b53475695398994e3f3aef893c54aec7dbf95
  summary: Protocatechuate-grown PRS2000 extract and partially purified N-terminally
    His-tagged PcaB from E. coli BL21(pSHPpCMLE) had 2.0 and 240 U/mg protein, respectively,
    with 3-carboxy-cis,cis-muconate.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcab-1re5
  kind: primary_source
  reference: DOI:10.2210/pdb1re5/pdb
  locator: 1RE5 mmCIF, _pdbx_struct_assembly id 1; entity 1 polymer sequence, gene
    source, host and chains; _struct_ref_seq_dif at 64.
  support: supports
  snapshot_sha256: 974bfa19f6dac4040ab636b89185088a54a495a7889b2f8ee160815ad9d646eb
  summary: The KT2440-attributed preparation forms a crystallographic homotetramer.
    Its Thr64 conflicts with Val64 of the mapped Q88N37 reference.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcab-prs2000-sequence
  kind: primary_source
  reference: NCBIProtein:AAA25920.1
  locator: NCBI GenPept, Williams et al. pcaB, L17082.1:75..1298, source PRS2000,
    library pPX81, ORIGIN residues 1–183.
  support: supports
  snapshot_sha256: 04320986a764de412a731dfeeb96cd9764010247b5642e4d1eb2b87a498c97dd
  summary: The deposited PRS2000 translation differs from 1RE5 at six positions in
    the upstream 183 residues. The frameshift caution and incomplete historical reference
    preclude a whole-protein identity assignment.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: phk-1981-name
  kind: primary_source
  reference: PMID:6273403 https://doi.org/10.1016/S0021-9258(18)42947-X
  locator: Original Materials, Bacterial Growth, p. 12673. The historical paper’s
    original text is visible on its publication profile. SHA-256 identifies the retained
    nomenclature reading.
  support: supports
  snapshot_sha256: eeb1a793d14ad178d8977e83a5ba89e84625a0b84aa154af48c960309b70fff6
  summary: Bull and Ballou obtained the strain from D. W. Ribbons. They identify its
    earlier designation as Pseudomonas fluorescens PHK and use P. putida for that
    same material in 1981.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: phk-1983-reidentification
  kind: primary_source
  reference: PMID:6643491 https://doi.org/10.1016/S0021-9258(17)43877-4
  locator: Original first-page footnote on bacterial nomenclature, printed p. 14413.
    Its original text is visible on the publication profile. SHA-256 identifies the
    retained nomenclature reading.
  support: supports
  snapshot_sha256: 2f70ee626b7104824b607c7cd1bdd4083fda8dec76eae5569a4b342e1d5e0c26
  summary: The laboratory identifies its former P. fluorescens PHK and its 1981 P.
    putida as the same material and explicitly reclassifies it as Pseudomonas cepacia.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: phk-1998-name
  kind: primary_source
  reference: PMID:9851995 https://doi.org/10.1128/JB.180.24.6529-6537.1998
  locator: Original ASM article, Materials and Methods, bacterial strains and plasmids,
    first paragraph; bibliography item 12. SHA-256 identifies the retained nomenclature
    reading.
  support: supports
  snapshot_sha256: 65fcb4b96711fa807735639a9f00574a39c7958cfad6647fe281b13ee5e4e2b4
  summary: Chang and Zylstra identify Burkholderia cepacia DBO1, the Bull and Ballou
    1981 material cited in reference 12, and Ribbons PHK as the same strain. They
    identify ATCC 29424 as the deposited PHK culture.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: phk-atcc-29424
  kind: database
  reference: ATCC 29424 https://www.atcc.org/products/29424
  locator: ATCC collection record, organism title, Strain designation and History
    / Deposited as.
  support: supports
  snapshot_sha256: d62851758f15cac43b4fa6e64de0388a7bd290f30c7ab050fbfac9cdb862e4d5
  summary: ATCC lists strain PHK as Burkholderia cepacia and records its historical
    deposit as Pseudomonas fluorescens.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: frazee-source-strain
  kind: primary_source
  reference: PMID:8407791
  locator: Original scanned J. Bacteriol. p. 6194. Abstract and both columns of the
    Introduction.
  support: supports
  snapshot_sha256: fd979e9ea5dcac0a937b3fb98ef486152be0e147aa7881f3e15edeb2ea122a3d
  summary: The authors identify ATCC 23975 as P. putida under the revised nomenclature.
    They distinguish the alpha and beta chains and link the strain to its structural
    series.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: frazee-iron-and-kinetics
  kind: primary_source
  reference: PMID:8407791
  locator: Original scanned J. Bacteriol. p. 6199. Figure 5 and caption. Table 2,
    WT and recombinant rows, column headings, footnotes b–d and physical characterization.
  support: supports
  snapshot_sha256: 4c0a8d1ec50b3820ce2d68a93945bed3710efb518c0b16398b4fbc795ff9d572
  summary: The WT and recombinant preparations show corresponding alpha and beta bands.
    Table 2 lists 6.0 and 8.4 mol Fe/mol enzyme respectively. The WT row, cited to
    earlier publications, and the recombinant row both report protocatechuate kinetics.
    The adjacent text distinguishes the crystallographic sites from the isolated enzyme
    iron measurements.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: structure-2pcd
  kind: primary_source
  reference: DOI:10.2210/pdb2pcd/pdb
  locator: wwPDB 2PCD mmCIF. _entity, _entity_src_gen.pdbx_gene_src_scientific_name,
    _pdbx_struct_assembly, _pdbx_struct_assembly_gen, _pdbx_struct_oper_list, _chem_comp
    and _atom_site.
  support: supports
  snapshot_sha256: 76701853939130e3c5e754a6ec2ac71c54ac00d578d5889cb724c9bc2fca7e5a
  summary: P. putida is the deposited source organism. The 24-chain author assembly
    and modeled Fe(III) belong to this structure. Six alpha and six beta chains and
    six modeled iron coordinates occur in the asymmetric unit. The source strain is
    unspecified in the mmCIF.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: putida-atcc-23975
  kind: primary_source
  reference: https://www.atcc.org/products/23975
  locator: ATCC collection record, official organism and strain designation.
  support: supports
  snapshot_sha256: 4592276677d9184747f88511710219b46d7c0774568e2bebda6a649bc4052b7a
  summary: ATCC lists Pseudomonas putida B-10 under accession 23975. The collection
    entry is independent of the ATCC 29424 PHK entry.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: chang-publisher-nomenclature
  kind: primary_source
  reference: PMID:9851995
  locator: Publisher Materials and Methods, Bacterial strains, plasmids, and media.
    First two sentences, retained text extraction.
  support: supports
  snapshot_sha256: 61faaa06e8a7c9e04167c2e8a4670b7d5b2663877215c6526b014aa35cba1f6d
  summary: Chang and Zylstra explicitly identify the Bull and Ballou material, DBO1
    and the historical Ribbons PHK strain, and give ATCC 29424 as the PHK deposit.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Four PcaGH relationships now distinguish the historical PHK preparation
    from P. putida ATCC 23975. The P. putida graph retains protocatechuate turnover,
    both component types and a ferric cofactor. The two copy-number fields that came
    from PHK have been removed.
  target_ids:
  - GO:0019618
  evidence_ids:
  - native
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
  - pcab-prs2000-activity
  - pcab-1re5
  - pcab-prs2000-sequence
  - phk-1981-name
  - phk-1983-reidentification
  - phk-1998-name
  - phk-atcc-29424
  - frazee-source-strain
  - frazee-iron-and-kinetics
  - structure-2pcd
  - putida-atcc-23975
  - chang-publisher-nomenclature
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The original 1993 paper identifies ATCC 23975 and compares native and recombinant
    alpha/beta enzyme preparations. The wild-type kinetics in Table 2 are literature
    comparisons. The separate 2PCD structure contains both subunits and ferric sites.
    All 45 triples retain their endpoints and directions. The 1981 nomenclature was
    reconciled with the same laboratory’s 1983 correction of the strain name, Chang
    and Zylstra’s 1998 explicit identification, and the PHK and ATCC 23975 culture
    collection entries. The original scans of Frazee pp. 6194 and 6199 identify the
    authentic P. putida preparation and distinguish the iron content of isolated enzyme
    from crystallographic sites. The original 2PCD mmCIF names P. putida in its entity
    source and records an unknown value for _entity_src_gen.gene_src_strain.
  target_ids:
  - GO:0019618
  evidence_ids:
  - native
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
  - pcab-prs2000-activity
  - pcab-1re5
  - pcab-prs2000-sequence
  - phk-1981-name
  - phk-1983-reidentification
  - phk-1998-name
  - phk-atcc-29424
  - frazee-source-strain
  - frazee-iron-and-kinetics
  - structure-2pcd
  - putida-atcc-23975
  - chang-publisher-nomenclature
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Resolve the PHK taxon finding on the four corrected edges. Preserve the
    resolved PcaB finding and its separation between the KT2440 crystal and the PRS2000
    preparation. The unresolved oligomeric state of the historical PcaD preparation
    remains a distinct finding.
  target_ids:
  - GO:0019618
  evidence_ids:
  - native
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
  - pcab-prs2000-activity
  - pcab-1re5
  - pcab-prs2000-sequence
  - phk-1981-name
  - phk-1983-reidentification
  - phk-1998-name
  - phk-atcc-29424
  - frazee-source-strain
  - frazee-iron-and-kinetics
  - structure-2pcd
  - putida-atcc-23975
  - chang-publisher-nomenclature
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - GO:0019618
  evidence_ids:
  - projection
findings:
- finding_id: pcad-assembly
  issue_key: aromatic-cleavage-20261212-pcad-assembly
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: PcaD peptide identity is narrowed and the native assembly remains unresolved
  description: The 1980 PRS2260 hydrolase was interpreted as a trimer from the apparent
    native and strongly denatured masses. The 1984 monomer statement cites unpublished
    sequencing. Two subsequent printed sequence comparisons constrain protein identity
    without measuring the oligomer. The 1980 37-residue N terminus differs at three
    positions from KT2440 Q88N36, and at one from the NBRC 14164 type-strain translation.
    The 1987 P. putida tryptic peptide matches all 21 residues at positions 172–192
    in the type-strain PcaD and differs twice in KT2440. Its donor strain is unspecified.
  target_ids:
  - GO:0019618
  field_paths:
  - participants
  - mechanistic_edges
  evidence_ids:
  - native
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
  - predecessor
  normalization_reason: The printed peptides can discriminate the compared translations.
    Neither peptide measurement supplies a native subunit count or assigns all historical
    samples to one strain.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T054726Z-protocatechuate-ortho-causal-graph
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161317Z-protocatechuate-ortho-putida-causal-graph
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-pcad-protocatechuate-ortho-evidence-followup
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence
    finding_id: pcad-assembly
- finding_id: pcab-assembly
  issue_key: aromatic-cleavage-20261212-pcab-assembly
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The PcaB tetramer annotation identifies its source and the distinct 1RE5
    preparation
  description: On proto-029, MetaCyc supplies the four-subunit coefficient. The 1RE5
    crystal contains four 450-residue chains of a KT2440-attributed protein expressed
    in E. coli. Its sequence differs from the PRS2000 pPX81 translation in six of
    the first 183 residues. The PRS2000 extract and recombinant activity assays leave
    the native oligomeric state of that preparation undetermined.
  target_ids:
  - GO:0019618
  field_paths:
  - mechanistic_edges[id=proto-029]
  - references[id=DOI:10.2210/pdb1re5/pdb]
  - references[id=NCBIProtein:AAA25920.1]
  evidence_ids:
  - native
  - pcab-prs2000-activity
  - pcab-1re5
  - pcab-prs2000-sequence
  - predecessor
  normalization_reason: An independent crystal structure and a strain-specific sequence
    comparison establish which preparation has a measured four-chain assembly and
    which preparation has only activity evidence. The qualified edge preserves that
    separation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T054726Z-protocatechuate-ortho-causal-graph
    finding_id: pcab-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161317Z-protocatechuate-ortho-putida-causal-graph
    finding_id: pcab-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-pcad-protocatechuate-ortho-evidence-followup
    finding_id: pcab-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence
    finding_id: pcab-assembly
  disposition_reason: The predecessor expressly allowed retaining a source-attributed,
    unverified assembly annotation. The native coefficient is attributed to MetaCyc,
    the structural comparison names its construct, and the review retains the historical
    PRS2000 oligomeric state as a limitation. This fulfills the annotation action.
- finding_id: pcagh-phk-taxon
  issue_key: protocatechuate-20261215-pcagh-phk-taxon
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: PHK strain attribution corrected across all four PcaGH assignments
  description: The prior graph assigned measurements from PHK to P. putida. The native
    record now identifies PHK as B. cepacia DBO1 (ATCC 29424), cites strain-specific
    P. putida measurements and withholds the mixed source frame’s two fixed component
    counts. The full 1981 title is preserved.
  target_ids:
  - GO:0019618
  field_paths:
  - description
  - mechanistic_edges[id=proto-023]
  - mechanistic_edges[id=proto-027]
  - mechanistic_edges[id=proto-028]
  - mechanistic_edges[id=proto-032]
  evidence_ids:
  - native
  - predecessor
  - phk-1981-name
  - phk-1983-reidentification
  - chang-publisher-nomenclature
  - phk-atcc-29424
  - putida-atcc-23975
  - frazee-source-strain
  - frazee-iron-and-kinetics
  - structure-2pcd
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence
    finding_id: pcagh-phk-taxon
  normalization_reason: The historical nomenclature is directly reconciled through
    the primary publications and culture collection. Independent primary P. putida
    data support each retained qualitative relationship.
  disposition_reason: The four affected edges and subject qualifiers now distinguish
    the two organisms. The graph carries no copy-number inference from the PHK measurements.
    The separate 1982 notice remains explicitly uninspected.
actions:
- action_id: resolve-pcad-assembly
  description: Seek intact-chain or sequence-resolved assembly evidence for the original
    PRS2260 preparation. Preserve the Arg36/Trp37 mismatch, the unspecified internal-peptide
    strain, and the disagreement between the 1980 and 1984 assembly interpretations.
  finding_ids:
  - pcad-assembly
  target_ids:
  - GO:0019618
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect original preparation-specific oligomer measurements and exact sequence
    or strain identity.
  - Preserve competing historical evidence and source-access limits; write supported
    corrections through native history and save a successor assessment after required
    checks.
- action_id: resolve-pcab-assembly
  description: The source-attribution action is complete. A future solution-state
    measurement on a sequence-identified PRS2000 PcaB preparation could establish
    its biological subunit count and justify a new preparation-specific assertion.
  finding_ids:
  - pcab-assembly
  target_ids:
  - GO:0019618
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect original preparation-specific oligomer measurements and exact sequence
    or strain identity.
  - Preserve competing historical evidence and source-access limits; write supported
    corrections through native history and save a successor assessment after required
    checks.
- action_id: correct-pcagh-phk-taxon
  description: The corrected record identifies both strains and assigns the qualitative
    P. putida claims to the appropriate biochemical and structural sources. Both unsupported
    coefficients are removed and the 1982 bibliographic correction remains separately
    qualified.
  finding_ids:
  - pcagh-phk-taxon
  target_ids:
  - GO:0019618
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  acceptance_checks:
  - Name the historical PHK/DBO1 material and ATCC 29424 in the relevant provenance
    and preserve the 1981 bibliographic title.
  - Check proto-023, proto-027, proto-028 and proto-032, including their subject qualifiers.
    Distinguish source database statements, PHK observations and independent P. putida
    preparation evidence.
  - Verify the applied record and its page and KGX projections. Keep the scope of
    the separate 1982 published correction explicit unless its body is independently
    inspected.
limitations:
- PcaD peptide data distinguish the compared protein sequences. Their combination
  does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a
  catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership
  remains withheld.
- The direct primary solution-assembly evidence for the specific PRS2000 PcaB preparation
  remains unavailable. The 1RE5 crystallographic assembly has a different sequence.
- The 1982 correction is indexed at JBC 257:4010. Its text remains uninspected. The
  later nomenclature correction rests on independent primary evidence.
- The generic MetaCyc protein and subunit identifiers do not establish a sequence
  match to each experimental preparation. The crystallographic count describes the
  deposited structure; observed iron loading varies between preparations.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
