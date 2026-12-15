# Scientific successor review of catechol degradation to β-ketoadipate

- Review: 20261215T143113Z-catechol-ortho-pcad-peptide-evidence
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 39-edge P. putida pathway retains its reported chemistry and historical source-scoped controllers. Both PcaD peptide regions identify differences from KT2440. The disputed PcaD oligomer remains unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | data/pathways/catechol-degradation-to-beta-ketoadipate.yaml | maintained | catechol degradation to β-ketoadipate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The 39-edge P. putida pathway retains its reported chemistry and historical source-scoped controllers. Both PcaD peptide regions identify differences from KT2440. The disputed PcaD oligomer remains unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The 1980 PRS2260 hydrolase was interpreted as a trimer from the apparent native and strongly denatured masses. The 1984 monomer statement cites unpublished sequencing. Two subsequent printed sequence comparisons constrain protein identity without measuring the oligomer. The 1980 37-residue N terminus differs at three positions from KT2440 Q88N36, and at one from the NBRC 14164 type-strain translation. The 1987 P. putida tryptic peptide matches all 21 residues at positions 172–192 in the type-strain PcaD and differs twice in KT2440. Its donor strain is unspecified. Scanned primary Figures 6 and 5 were read at the numbered residue and labeled row level, then compared against the exact type-strain and KT2440 records. The earlier mass measurements and later unpublished-sequence statement retain their original experimental limits.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The preceding PcaD finding is narrowed to complete preparation identity and physical assembly. A closer type-strain peptide match is documented without asserting equivalence. The legacy complex controller has no asserted three-subunit component edge.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### pcad-assembly: PcaD peptide identity is narrowed and the native assembly remains unresolved

major / open / confirmed; issue key: aromatic-cleavage-20261212-pcad-assembly.

The 1980 PRS2260 hydrolase was interpreted as a trimer from the apparent native and strongly denatured masses. The 1984 monomer statement cites unpublished sequencing. Two subsequent printed sequence comparisons constrain protein identity without measuring the oligomer. The 1980 37-residue N terminus differs at three positions from KT2440 Q88N36, and at one from the NBRC 14164 type-strain translation. The 1987 P. putida tryptic peptide matches all 21 residues at positions 172–192 in the type-strain PcaD and differs twice in KT2440. Its donor strain is unspecified.

## Recommended Actions And Acceptance Checks

### resolve-pcad-assembly

Seek intact-chain or sequence-resolved assembly evidence for the original PRS2260 preparation. Preserve the Arg36/Trp37 mismatch, the unspecified internal-peptide strain, and the disagreement between the 1980 and 1984 assembly interpretations.

- Inspect original preparation-specific oligomer measurements and exact sequence or strain identity.
- Preserve competing historical evidence and source-access limits; write supported corrections through native history and save a successor assessment after required checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/catechol-degradation-to-beta-ketoadipate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 39 top-level edges, 0 detailed contexts, and 46 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T120535Z-pcad-catechol-ortho-putida-evidence-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The preceding PcaD finding is narrowed to complete preparation identity and physical assembly. A closer type-strain peptide match is documented without asserting equivalence. The legacy complex controller has no asserted three-subunit component edge. |
| projection | Final generated record page and KGX export for MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The 1980 PRS2260 hydrolase was interpreted as a trimer from the apparent native and strongly denatured masses. The 1984 monomer statement cites unpublished sequencing. Two subsequent printed sequence comparisons constrain protein identity without measuring the oligomer. The 1980 37-residue N terminus differs at three positions from KT2440 Q88N36, and at one from the NBRC 14164 type-strain translation. The 1987 P. putida tryptic peptide matches all 21 residues at positions 172–192 in the type-strain PcaD and differs twice in KT2440. Its donor strain is unspecified. |
| pcad-n-terminus | PMID:6776535; Scanned p. 5368, Figure 6, Pseudomonas Hydrolase rows numbered 1–20 and 21–37; Figure 7, bottom row, checks positions 1–30. P. 5366 and reference 4 on p. 5369 identify the source study. | supports | Mature residues 18–19 are Glu–Asn. Residue 36 is Arg. The full numbered N-terminal sequence was inspected against both comparator translations. |
| pcad-tryptic | PMID:3804974; Scanned p. 708, Figure 5, lower enol-lactone hydrolase row and caption, with accompanying Discussion and acknowledgments. | supports | The 21-residue tryptic peptide from P. putida enol-lactone hydrolase was supplied by Yeh. The printed position 60 pertains to the separate dienelactone hydrolase row. The location in the enol-lactone hydrolase and the source strain were not specified. |
| pcad-type-translation | NCBIProtein:BAN52781.1; DDBJ DAD translation, NBRC 14164, gene pcaD, locus PP4_09280, precursor residues 2–38 and 172–192. | supports | Of the N-terminal residues, 36/37 agree. The historical Arg36 aligns to Trp37 of the 263-residue reference translation. The internal peptide matches all 21 residues at 172–192. |
| pcad-kt2440 | UniProtKB:Q88N36; Retained UniProtKB entry, /sequence/value, precursor residues 2–38 and 172–192. | supports | KT2440 differs at three positions in the N-terminal comparison and at two positions in the independently published tryptic peptide comparison. |

## Limits And Additional Notes

- This scientific self-review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- PcaD peptide data distinguish the compared protein sequences. Their combination does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership remains withheld.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-catechol-ortho-pcad-peptide-evidence
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of catechol degradation to β-ketoadipate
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
summary: The 39-edge P. putida pathway retains its reported chemistry and historical
  source-scoped controllers. Both PcaD peptide regions identify differences from KT2440.
  The disputed PcaD oligomer remains unresolved.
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
  - path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    sha256: 0a8be64d90a470b53e645758ebc5d93813e48dfb9396c060f8c8379542d1b473
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T120535Z-pcad-catechol-ortho-putida-evidence-followup/review.yaml
    sha256: c4868683f3dff03d67d0d5c4738aa1185fc7f6f80efcd0bcfa765534717b112d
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
- target_id: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
  label: catechol degradation to β-ketoadipate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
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
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 0a8be64d90a470b53e645758ebc5d93813e48dfb9396c060f8c8379542d1b473
  summary: The current native record has 39 top-level edges, 0 detailed contexts,
    and 46 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T120535Z-pcad-catechol-ortho-putida-evidence-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: c4868683f3dff03d67d0d5c4738aa1185fc7f6f80efcd0bcfa765534717b112d
  summary: The preceding PcaD finding is narrowed to complete preparation identity
    and physical assembly. A closer type-strain peptide match is documented without
    asserting equivalence. The legacy complex controller has no asserted three-subunit
    component edge.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 39-edge P. putida pathway retains its reported chemistry and historical
    source-scoped controllers. Both PcaD peptide regions identify differences from
    KT2440. The disputed PcaD oligomer remains unresolved.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - native
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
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
    Scanned primary Figures 6 and 5 were read at the numbered residue and labeled
    row level, then compared against the exact type-strain and KT2440 records. The
    earlier mass measurements and later unpublished-sequence statement retain their
    original experimental limits.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - native
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The preceding PcaD finding is narrowed to complete preparation identity
    and physical assembly. A closer type-strain peptide match is documented without
    asserting equivalence. The legacy complex controller has no asserted three-subunit
    component edge.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - native
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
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
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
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
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161317Z-catechol-ortho-putida-causal-graph
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-pcad-catechol-ortho-putida-evidence-followup
    finding_id: pcad-assembly
actions:
- action_id: resolve-pcad-assembly
  description: Seek intact-chain or sequence-resolved assembly evidence for the original
    PRS2260 preparation. Preserve the Arg36/Trp37 mismatch, the unspecified internal-peptide
    strain, and the disagreement between the 1980 and 1984 assembly interpretations.
  finding_ids:
  - pcad-assembly
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect original preparation-specific oligomer measurements and exact sequence
    or strain identity.
  - Preserve competing historical evidence and source-access limits; write supported
    corrections through native history and save a successor assessment after required
    checks.
limitations:
- This scientific self-review used the applied record. The regenerated pathway page
  and KGX export were checked, and the required repository checks passed.
- PcaD peptide data distinguish the compared protein sequences. Their combination
  does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a
  catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership
  remains withheld.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T120535Z-pcad-catechol-ortho-putida-evidence-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
