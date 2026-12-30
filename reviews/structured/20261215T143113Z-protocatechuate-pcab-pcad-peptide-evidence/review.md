# Scientific successor review of protocatechuate catabolic process, ortho-cleavage

- Review: 20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 45-edge P. putida pathway retains its reported chemistry and historical source-scoped controllers. Both PcaD peptide regions identify differences from KT2440. The additional historical PRS2000 PcaB activity and sequence now distinguish the assayed protein from the KT2440-attributed crystal tetramer. The disputed PcaD oligomer remains unresolved. The 1981 PHK preparation is misattributed to P. putida in four native claims. Its strain identity requires correction.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0019618 | data/pathways/protocatechuate-ortho-cleavage.yaml | maintained | protocatechuate catabolic process, ortho-cleavage |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | GO:0019618 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | GO:0019618 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | GO:0019618 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: GO:0019618.

The 45-edge P. putida pathway retains its reported chemistry and historical source-scoped controllers. Both PcaD peptide regions identify differences from KT2440. The additional historical PRS2000 PcaB activity and sequence now distinguish the assayed protein from the KT2440-attributed crystal tetramer. The disputed PcaD oligomer remains unresolved. The 1981 PHK preparation is misattributed to P. putida in four native claims. Its strain identity requires correction.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: GO:0019618.

The 1980 PRS2260 hydrolase was interpreted as a trimer from the apparent native and strongly denatured masses. The 1984 monomer statement cites unpublished sequencing. Two subsequent printed sequence comparisons constrain protein identity without measuring the oligomer. The 1980 37-residue N terminus differs at three positions from KT2440 Q88N36, and at one from the NBRC 14164 type-strain translation. The 1987 P. putida tryptic peptide matches all 21 residues at positions 172–192 in the type-strain PcaD and differs twice in KT2440. Its donor strain is unspecified. The deposited 1RE5 assembly comprises four 450-residue chains attributed to KT2440 and expressed in E. coli. The PRS2000 pPX81 sequence submission differs at six positions in the first 183 residues. The PRS2000 cell extract and the independent His-tagged PRS2000 construct each have measured activity, but neither experiment determines their native subunit count. Scanned primary Figures 6 and 5 were read at the numbered residue and labeled row level, then compared against the exact type-strain and KT2440 records. The earlier mass measurements and later unpublished-sequence statement retain their original experimental limits. The Stuttgart dissertation identifies the recombinant donor, host and preparation. The 1RE5 mmCIF and original PRS2000 pPX81 protein submission independently distinguish the structural and historical sequences. A separate strain-identity reading established that the Ribbons PHK preparation in the 1981 paper corresponds to B. cepacia DBO1, ATCC 29424.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: GO:0019618.

Resolve the PcaB annotation finding under the explicit predecessor allowance. The native graph attributes the tetramer to MetaCyc, identifies the distinct 1RE5 construct and retains the PRS2000 assembly as a limitation. Keep PcaD open because the two peptide comparisons narrow strain identity while the original PRS2260 preparation and its oligomer remain unresolved. Open a separate major finding for the misattribution of the 1981 PHK preparation to P. putida on proto-023, proto-027, proto-028 and proto-032.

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

### pcagh-phk-taxon: The PHK preparation is misattributed to Pseudomonas putida

major / open / confirmed; issue key: protocatechuate-20261215-pcagh-phk-taxon.

The maintained record attributes the historical dioxygenase activity, four copies of each subunit and ferric-iron measurement to a P. putida preparation. Bull and Ballou used Ribbons PHK. The same laboratory later corrected the name to Pseudomonas cepacia. Chang and Zylstra identify the material as Burkholderia cepacia DBO1, corresponding to PHK, ATCC 29424. The PHK measurements cannot substantiate these P. putida assignments.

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

Correct the PHK strain attribution on the four affected edges and in the pathway description. Separate the historical measurements from support for P. putida and identify the preparation behind each retained subunit coefficient or iron claim.

- Name the historical PHK/DBO1 material and ATCC 29424 in the relevant provenance and preserve the 1981 bibliographic title.
- Check proto-023, proto-027, proto-028 and proto-032, including their subject qualifiers. Distinguish source database statements, PHK observations and independent P. putida preparation evidence.
- Verify the applied record and its page and KGX projections. Keep the scope of the separate 1982 published correction explicit unless its body is independently inspected.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/protocatechuate-ortho-cleavage.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 45 top-level edges, 0 detailed contexts, and 47 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T120535Z-pcad-protocatechuate-ortho-evidence-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Resolve the PcaB annotation finding under the explicit predecessor allowance. The native graph attributes the tetramer to MetaCyc, identifies the distinct 1RE5 construct and retains the PRS2000 assembly as a limitation. Keep PcaD open because the two peptide comparisons narrow strain identity while the original PRS2260 preparation and its oligomer remain unresolved. Open a separate major finding for the misattribution of the 1981 PHK preparation to P. putida on proto-023, proto-027, proto-028 and proto-032. |
| projection | Final generated record page and KGX export for GO:0019618; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The 1980 PRS2260 hydrolase was interpreted as a trimer from the apparent native and strongly denatured masses. The 1984 monomer statement cites unpublished sequencing. Two subsequent printed sequence comparisons constrain protein identity without measuring the oligomer. The 1980 37-residue N terminus differs at three positions from KT2440 Q88N36, and at one from the NBRC 14164 type-strain translation. The 1987 P. putida tryptic peptide matches all 21 residues at positions 172–192 in the type-strain PcaD and differs twice in KT2440. Its donor strain is unspecified. The deposited 1RE5 assembly comprises four 450-residue chains attributed to KT2440 and expressed in E. coli. The PRS2000 pPX81 sequence submission differs at six positions in the first 183 residues. The PRS2000 cell extract and the independent His-tagged PRS2000 construct each have measured activity, but neither experiment determines their native subunit count. |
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

## Limits And Additional Notes

- This scientific self-review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- PcaD peptide data distinguish the compared protein sequences. Their combination does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership remains withheld.
- The direct primary solution-assembly evidence for the specific PRS2000 PcaB preparation remains unavailable. The 1RE5 crystallographic assembly has a different sequence.
- The later strain identification corrects the taxonomic attribution of the PHK measurements. The separate linked 1982 correction remains uninspected, so its contents and any effect on the published subunit and iron figures remain uncertain.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of protocatechuate catabolic process, ortho-cleavage
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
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
summary: The 45-edge P. putida pathway retains its reported chemistry and historical
  source-scoped controllers. Both PcaD peptide regions identify differences from KT2440.
  The additional historical PRS2000 PcaB activity and sequence now distinguish the
  assayed protein from the KT2440-attributed crystal tetramer. The disputed PcaD oligomer
  remains unresolved. The 1981 PHK preparation is misattributed to P. putida in four
  native claims. Its strain identity requires correction.
source:
  git_revision: 55efc0b5d23d60b71dfcc3681438f9ff54771012
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e51da6a8a7b52f3eb58b316a5f4ce1e3582dad89180e97674028061bd132f2c0
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/protocatechuate-ortho-cleavage.yaml
    sha256: 65d4ef108e4c61cf9521505fc9900699d7bb3adbfa90cf4314171eec4086daf3
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T120535Z-pcad-protocatechuate-ortho-evidence-followup/review.yaml
    sha256: b2642c5ee1012f2a198af7cd264d0b6d8adc2628d962130914cd3253aa6b301f
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 6b405883e9f4acc68a659cc2f880510cf522294f664a2fcfe1d513af97851484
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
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
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 65d4ef108e4c61cf9521505fc9900699d7bb3adbfa90cf4314171eec4086daf3
  summary: The current native record has 45 top-level edges, 0 detailed contexts,
    and 47 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T120535Z-pcad-protocatechuate-ortho-evidence-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: b2642c5ee1012f2a198af7cd264d0b6d8adc2628d962130914cd3253aa6b301f
  summary: Resolve the PcaB annotation finding under the explicit predecessor allowance.
    The native graph attributes the tetramer to MetaCyc, identifies the distinct 1RE5
    construct and retains the PRS2000 assembly as a limitation. Keep PcaD open because
    the two peptide comparisons narrow strain identity while the original PRS2260
    preparation and its oligomer remain unresolved. Open a separate major finding
    for the misattribution of the 1981 PHK preparation to P. putida on proto-023,
    proto-027, proto-028 and proto-032.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for GO:0019618
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
  summary: The 1980 PRS2260 hydrolase was interpreted as a trimer from the apparent
    native and strongly denatured masses. The 1984 monomer statement cites unpublished
    sequencing. Two subsequent printed sequence comparisons constrain protein identity
    without measuring the oligomer. The 1980 37-residue N terminus differs at three
    positions from KT2440 Q88N36, and at one from the NBRC 14164 type-strain translation.
    The 1987 P. putida tryptic peptide matches all 21 residues at positions 172–192
    in the type-strain PcaD and differs twice in KT2440. Its donor strain is unspecified.
    The deposited 1RE5 assembly comprises four 450-residue chains attributed to KT2440
    and expressed in E. coli. The PRS2000 pPX81 sequence submission differs at six
    positions in the first 183 residues. The PRS2000 cell extract and the independent
    His-tagged PRS2000 construct each have measured activity, but neither experiment
    determines their native subunit count.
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pcad-kt2440
  kind: primary_source
  reference: UniProtKB:Q88N36
  locator: Retained UniProtKB entry, /sequence/value, precursor residues 2–38 and
    172–192.
  support: supports
  snapshot_sha256: ddd53c9c676d8848d435db93b0abd422af2b88ad7854893f2770299fe861eef1
  summary: KT2440 differs at three positions in the N-terminal comparison and at two
    positions in the independently published tryptic peptide comparison.
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pcab-1re5
  kind: primary_source
  reference: DOI:10.2210/pdb1re5/pdb
  locator: 1RE5 mmCIF, _pdbx_struct_assembly id 1; entity 1 polymer sequence, gene
    source, host and chains; _struct_ref_seq_dif at 64.
  support: supports
  snapshot_sha256: 974bfa19f6dac4040ab636b89185088a54a495a7889b2f8ee160815ad9d646eb
  summary: The KT2440-attributed preparation forms a crystallographic homotetramer.
    Its Thr64 conflicts with Val64 of the mapped Q88N37 reference.
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: phk-atcc-29424
  kind: database
  reference: ATCC 29424 https://www.atcc.org/products/29424
  locator: ATCC collection record, organism title, Strain designation and History
    / Deposited as.
  support: supports
  snapshot_sha256: d62851758f15cac43b4fa6e64de0388a7bd290f30c7ab050fbfac9cdb862e4d5
  summary: ATCC lists strain PHK as Burkholderia cepacia and records its historical
    deposit as Pseudomonas fluorescens.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 45-edge P. putida pathway retains its reported chemistry and historical
    source-scoped controllers. Both PcaD peptide regions identify differences from
    KT2440. The additional historical PRS2000 PcaB activity and sequence now distinguish
    the assayed protein from the KT2440-attributed crystal tetramer. The disputed
    PcaD oligomer remains unresolved. The 1981 PHK preparation is misattributed to
    P. putida in four native claims. Its strain identity requires correction.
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
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The 1980 PRS2260 hydrolase was interpreted as a trimer from the apparent
    native and strongly denatured masses. The 1984 monomer statement cites unpublished
    sequencing. Two subsequent printed sequence comparisons constrain protein identity
    without measuring the oligomer. The 1980 37-residue N terminus differs at three
    positions from KT2440 Q88N36, and at one from the NBRC 14164 type-strain translation.
    The 1987 P. putida tryptic peptide matches all 21 residues at positions 172–192
    in the type-strain PcaD and differs twice in KT2440. Its donor strain is unspecified.
    The deposited 1RE5 assembly comprises four 450-residue chains attributed to KT2440
    and expressed in E. coli. The PRS2000 pPX81 sequence submission differs at six
    positions in the first 183 residues. The PRS2000 cell extract and the independent
    His-tagged PRS2000 construct each have measured activity, but neither experiment
    determines their native subunit count. Scanned primary Figures 6 and 5 were read
    at the numbered residue and labeled row level, then compared against the exact
    type-strain and KT2440 records. The earlier mass measurements and later unpublished-sequence
    statement retain their original experimental limits. The Stuttgart dissertation
    identifies the recombinant donor, host and preparation. The 1RE5 mmCIF and original
    PRS2000 pPX81 protein submission independently distinguish the structural and
    historical sequences. A separate strain-identity reading established that the
    Ribbons PHK preparation in the 1981 paper corresponds to B. cepacia DBO1, ATCC
    29424.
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
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Resolve the PcaB annotation finding under the explicit predecessor allowance.
    The native graph attributes the tetramer to MetaCyc, identifies the distinct 1RE5
    construct and retains the PRS2000 assembly as a limitation. Keep PcaD open because
    the two peptide comparisons narrow strain identity while the original PRS2260
    preparation and its oligomer remain unresolved. Open a separate major finding
    for the misattribution of the 1981 PHK preparation to P. putida on proto-023,
    proto-027, proto-028 and proto-032.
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
  disposition_reason: The predecessor expressly allowed retaining a source-attributed,
    unverified assembly annotation. The native coefficient is attributed to MetaCyc,
    the structural comparison names its construct, and the review retains the historical
    PRS2000 oligomeric state as a limitation. This fulfills the annotation action.
- finding_id: pcagh-phk-taxon
  issue_key: protocatechuate-20261215-pcagh-phk-taxon
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The PHK preparation is misattributed to Pseudomonas putida
  description: The maintained record attributes the historical dioxygenase activity,
    four copies of each subunit and ferric-iron measurement to a P. putida preparation.
    Bull and Ballou used Ribbons PHK. The same laboratory later corrected the name
    to Pseudomonas cepacia. Chang and Zylstra identify the material as Burkholderia
    cepacia DBO1, corresponding to PHK, ATCC 29424. The PHK measurements cannot substantiate
    these P. putida assignments.
  target_ids:
  - GO:0019618
  field_paths:
  - description
  - mechanistic_edges[proto-023]
  - mechanistic_edges[proto-027]
  - mechanistic_edges[proto-028]
  - mechanistic_edges[proto-032]
  evidence_ids:
  - native
  - phk-1981-name
  - phk-1983-reidentification
  - phk-1998-name
  - phk-atcc-29424
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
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
  description: Correct the PHK strain attribution on the four affected edges and in
    the pathway description. Separate the historical measurements from support for
    P. putida and identify the preparation behind each retained subunit coefficient
    or iron claim.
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
- This scientific self-review used the applied record. The regenerated pathway page
  and KGX export were checked, and the required repository checks passed.
- PcaD peptide data distinguish the compared protein sequences. Their combination
  does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a
  catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership
  remains withheld.
- The direct primary solution-assembly evidence for the specific PRS2000 PcaB preparation
  remains unavailable. The 1RE5 crystallographic assembly has a different sequence.
- The later strain identification corrects the taxonomic attribution of the PHK measurements.
  The separate linked 1982 correction remains uninspected, so its contents and any
  effect on the published subunit and iron figures remain uncertain.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T120535Z-pcad-protocatechuate-ortho-evidence-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
