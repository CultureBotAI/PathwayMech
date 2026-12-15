# Scientific successor review of 3-oxoadipate degradation

- Review: 20261215T214147Z-oxoadipate-putida-transferase-thiolase-preparations
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two-reaction pathway has direct, preparation-specific evidence for the PRS2260 transferase assembly, PRS2000 PcaIJ activity and gene products, a recombinant KT2440 PcaF crystal tetramer and PRS2000 pcaF promoter responses.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-2361 | data/pathways/3-oxoadipate-degradation.yaml | maintained | 3-oxoadipate degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-2361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-2361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:PWY-2361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-2361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-2361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-2361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-2361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-2361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-2361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-2361 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:PWY-2361 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-2361.

The two-reaction pathway has direct, preparation-specific evidence for the PRS2260 transferase assembly, PRS2000 PcaIJ activity and gene products, a recombinant KT2440 PcaF crystal tetramer and PRS2000 pcaF promoter responses.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-2361.

The historical native mass, denatured chain masses and subunit ratio support the authors’ PcaIJ alpha2beta2 interpretation. The sequenced PRS2000 gene pair has independent expression and activity evidence. The KT2440 crystal and the PRS2000 thiolase extract are distinguishable by strain, preparation, assay substrate and protein sequence. The 1981 miniprint was recovered in the original publisher PDF. The original 1992 scans and the 1995 publisher Table 2 identify the strains and controls behind the relevant comparisons. The 2020 paper, deposited structural coordinates and two source sequences delimit the oligomer and kinetic claims.

### Explicit predecessor finding reassessment

completeness: supported. Targets: MetaCyc:PWY-2361.

The preceding review has no findings or actions. The given sources resolve its prior access limitations and provide a strain-specific structural comparator for PcaF.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-2361.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/3-oxoadipate-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 28 top-level edges, 0 detailed contexts, and 29 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261212T161116Z-oxoadipate-putida-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The preceding review has no findings or actions. The given sources resolve its prior access limitations and provide a strain-specific structural comparator for PcaF. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-2361; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The historical native mass, denatured chain masses and subunit ratio support the authors’ PcaIJ alpha2beta2 interpretation. The sequenced PRS2000 gene pair has independent expression and activity evidence. The KT2440 crystal and the PRS2000 thiolase extract are distinguishable by strain, preparation, assay substrate and protein sequence. |
| transferase-prs2260 | PMID:6780551; Printed pp. 1567–1568. Pseudomonas purification miniprint, gel-filtration/SDS measurements, Figures 2 and 3 and Table IV. | supports | PRS2260 gave the 109-kDa native protein, 25.3 and 24.2-kDa subunit bands and a mean alpha/beta ratio of 1.08. The authors interpreted these jointly as alpha2beta2. The Acinetobacter preparation is reported separately. |
| transferase-prs2000-genes | PMID:1624453; Five original scanned J. Bacteriol. pages 4659–4663. Tables 1 and 4 and Figures 3 and 4, separating genomic source, expressed proteins and short N termini. | supports | The sequenced pcaIJ locus came from PRS2000. Two expressed proteins correspond to alpha and beta, with six N-terminal cycles compared to the earlier PRS2260 protein data. A full PRS2260 sequence match remains unestablished. |
| transferase-prs2000-extract | PMID:1624453; Original printed p. 4660. Table 2, PRS2000 wild-type row, footnotes b and c and Measurement of enzyme activities. | supports | The original wild-type row lists 3.6 and 54.0 mU/mg in succinate and benzoate-plus-succinate conditions. Extract activity followed production of beta-ketoadipyl-CoA. |
| thiolase-kt2440-crystal | DOI:10.2210/pdb6pca/pdb; Apo 6PCA mmCIF, _entity_src_gen, _entity_poly, _struct_ref_seq, _pdbx_struct_assembly and _pdbx_struct_assembly_gen. | supports | Four tagged KT2440 chains form the author/PISA tetramer. The native part of each chain is the complete 400-residue Q88N39 protein. The coordinates provide a preparation-specific assembly. |
| thiolase-kt2440-assay | PMID:32647822; Bhaskar et al., p. 2 §2.1, p. 3 §2.2, p. 10 §4.1 and p. 11 §4.9. | supports | The 1.81 Å apo asymmetric unit contains four identical monomers. The recombinant wild-type assay used acetoacetyl-CoA. Its kinetics cannot establish the native beta-ketoadipyl-CoA kinetics or solution assembly in PRS2000. |
| thiolase-prs2000-sequence | UniProtKB:Q51956; Reviewed entry, original nucleotide-sequence reference/STRAIN and full sequence compared to the deposited KT2440 reference segment. | supports | The separately identified PRS2000 protein differs at 11 of 400 aligned residues. Its extract phenotype and the KT2440 crystal are assigned to their respective preparations. |
| thiolase-promoter-reporter | PMID:8522507; Original publisher PDF, printed p. 7038, Table 2. pcaF-lacZ WT PRS2000, pcaR PRS3015 and catR PRS4020 rows, medium labels and footnotes a/b. The retained file is the publisher text extraction of the table. | supports | Beta-ketoadipate raised the WT reporter from 2,747 to 14,774 Miller units. In the pcaR mutant the corresponding values were 2,288 and 2,783. The catR final-column value of 11,718 used adipate according to footnote b. |
| thiolase-wild-type-adipate | PMID:8522507; Printed p. 7036, Results paragraph on pcaK and pcaF induction. Figure 4A, printed p. 7037, pHNN205 wild-type reporter. Retained source is the publisher PDF Results text extraction. | supports | In wild-type PRS2000, addition of either beta-ketoadipate or adipate to glucose produced approximately fivefold induction of the pcaF-lacZ reporter. This is separate from the catR-mutant Table 2 entry that used adipate. |

## Limits And Additional Notes

- The PRS2260 transferase model is an inference from calibrated native mass, subunit masses and ratio. The available short protein sequences do not establish complete identity across PRS2260 and PRS2000.
- The KT2440 tagged crystal does not measure the native solution oligomer of PRS2000 PcaF. PRS2000 extracts report thiolysis of the pathway substrate; the purified KT2440 kinetic experiment used acetoacetyl-CoA.
- The pcaF-lacZ results measure promoter activity. Direct small-molecule binding to PcaR, exact promoter contacts and the PRS2000 PcaR sequence start remain unresolved.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-oxoadipate-putida-transferase-thiolase-preparations
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of 3-oxoadipate degradation
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The two-reaction pathway has direct, preparation-specific evidence for the
  PRS2260 transferase assembly, PRS2000 PcaIJ activity and gene products, a recombinant
  KT2440 PcaF crystal tetramer and PRS2000 pcaF promoter responses.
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
  - path: data/pathways/3-oxoadipate-degradation.yaml
    sha256: 71dc171c2683797fd76c984193cd8e972ceeca176f391ea641193bc72f5077cf
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261212T161116Z-oxoadipate-putida-causal-graph/review.yaml
    sha256: ed0840f0e505bbdcdc1e065e32e4406c22610f0a93de5fe214c510fed3754d56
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
- target_id: MetaCyc:PWY-2361
  path: data/pathways/3-oxoadipate-degradation.yaml
  label: 3-oxoadipate degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/3-oxoadipate-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-2361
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
  - MetaCyc:PWY-2361
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:PWY-2361
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-2361
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/3-oxoadipate-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 71dc171c2683797fd76c984193cd8e972ceeca176f391ea641193bc72f5077cf
  summary: The current native record has 28 top-level edges, 0 detailed contexts,
    and 29 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261212T161116Z-oxoadipate-putida-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: ed0840f0e505bbdcdc1e065e32e4406c22610f0a93de5fe214c510fed3754d56
  summary: The preceding review has no findings or actions. The given sources resolve
    its prior access limitations and provide a strain-specific structural comparator
    for PcaF.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-2361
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
  summary: The historical native mass, denatured chain masses and subunit ratio support
    the authors’ PcaIJ alpha2beta2 interpretation. The sequenced PRS2000 gene pair
    has independent expression and activity evidence. The KT2440 crystal and the PRS2000
    thiolase extract are distinguishable by strain, preparation, assay substrate and
    protein sequence.
- evidence_id: transferase-prs2260
  kind: primary_source
  reference: PMID:6780551
  locator: Printed pp. 1567–1568. Pseudomonas purification miniprint, gel-filtration/SDS
    measurements, Figures 2 and 3 and Table IV.
  summary: PRS2260 gave the 109-kDa native protein, 25.3 and 24.2-kDa subunit bands
    and a mean alpha/beta ratio of 1.08. The authors interpreted these jointly as
    alpha2beta2. The Acinetobacter preparation is reported separately.
  support: supports
  snapshot_sha256: abc75580615bb28a1b4c5b68e5e49263fb2aecceb74347a7547b6800127fb3d0
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: transferase-prs2000-genes
  kind: primary_source
  reference: PMID:1624453
  locator: Five original scanned J. Bacteriol. pages 4659–4663. Tables 1 and 4 and
    Figures 3 and 4, separating genomic source, expressed proteins and short N termini.
  summary: The sequenced pcaIJ locus came from PRS2000. Two expressed proteins correspond
    to alpha and beta, with six N-terminal cycles compared to the earlier PRS2260
    protein data. A full PRS2260 sequence match remains unestablished.
  support: supports
  snapshot_sha256: bcea900eb4c6dd452d50a55691a3ef42285ea61696bc702c991ce1ef21143ecc
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: transferase-prs2000-extract
  kind: primary_source
  reference: PMID:1624453
  locator: Original printed p. 4660. Table 2, PRS2000 wild-type row, footnotes b and
    c and Measurement of enzyme activities.
  summary: The original wild-type row lists 3.6 and 54.0 mU/mg in succinate and benzoate-plus-succinate
    conditions. Extract activity followed production of beta-ketoadipyl-CoA.
  support: supports
  snapshot_sha256: 6d625e063f541372be011f13e764f73acf96970a2969907e85582cd5930a7e1f
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thiolase-kt2440-crystal
  kind: primary_source
  reference: DOI:10.2210/pdb6pca/pdb
  locator: Apo 6PCA mmCIF, _entity_src_gen, _entity_poly, _struct_ref_seq, _pdbx_struct_assembly
    and _pdbx_struct_assembly_gen.
  summary: Four tagged KT2440 chains form the author/PISA tetramer. The native part
    of each chain is the complete 400-residue Q88N39 protein. The coordinates provide
    a preparation-specific assembly.
  support: supports
  snapshot_sha256: e3eff08307981fe83b682c2a464935b8cc12d3a3ce96a24a454e552ff1975e36
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thiolase-kt2440-assay
  kind: primary_source
  reference: PMID:32647822
  locator: Bhaskar et al., p. 2 §2.1, p. 3 §2.2, p. 10 §4.1 and p. 11 §4.9.
  summary: The 1.81 Å apo asymmetric unit contains four identical monomers. The recombinant
    wild-type assay used acetoacetyl-CoA. Its kinetics cannot establish the native
    beta-ketoadipyl-CoA kinetics or solution assembly in PRS2000.
  support: supports
  snapshot_sha256: 582e191ccbe9290b7f29c9e3f910de7b2933dc1b957256fa936001ae92c71a67
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thiolase-prs2000-sequence
  kind: database
  reference: UniProtKB:Q51956
  locator: Reviewed entry, original nucleotide-sequence reference/STRAIN and full
    sequence compared to the deposited KT2440 reference segment.
  summary: The separately identified PRS2000 protein differs at 11 of 400 aligned
    residues. Its extract phenotype and the KT2440 crystal are assigned to their respective
    preparations.
  support: supports
  snapshot_sha256: 769feaab905e685d0cd956c02df578031076efe82880c85b094c614f9d8058da
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thiolase-promoter-reporter
  kind: primary_source
  reference: PMID:8522507
  locator: Original publisher PDF, printed p. 7038, Table 2. pcaF-lacZ WT PRS2000,
    pcaR PRS3015 and catR PRS4020 rows, medium labels and footnotes a/b. The retained
    file is the publisher text extraction of the table.
  summary: Beta-ketoadipate raised the WT reporter from 2,747 to 14,774 Miller units.
    In the pcaR mutant the corresponding values were 2,288 and 2,783. The catR final-column
    value of 11,718 used adipate according to footnote b.
  support: supports
  snapshot_sha256: cfee93a880d21aba64cda24e6767b824436ba264b07fdc2007e8c8b9088f1424
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thiolase-wild-type-adipate
  kind: primary_source
  reference: PMID:8522507
  locator: Printed p. 7036, Results paragraph on pcaK and pcaF induction. Figure 4A,
    printed p. 7037, pHNN205 wild-type reporter. Retained source is the publisher
    PDF Results text extraction.
  summary: In wild-type PRS2000, addition of either beta-ketoadipate or adipate to
    glucose produced approximately fivefold induction of the pcaF-lacZ reporter. This
    is separate from the catR-mutant Table 2 entry that used adipate.
  support: supports
  snapshot_sha256: ff6fbf905d19aee79aedfc3b8b5f03cf1d82333557a8e485707c1358a7c1ecfc
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The two-reaction pathway has direct, preparation-specific evidence for
    the PRS2260 transferase assembly, PRS2000 PcaIJ activity and gene products, a
    recombinant KT2440 PcaF crystal tetramer and PRS2000 pcaF promoter responses.
  target_ids:
  - MetaCyc:PWY-2361
  evidence_ids:
  - native
  - transferase-prs2260
  - transferase-prs2000-genes
  - transferase-prs2000-extract
  - thiolase-kt2440-crystal
  - thiolase-kt2440-assay
  - thiolase-prs2000-sequence
  - thiolase-promoter-reporter
  - thiolase-wild-type-adipate
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The historical native mass, denatured chain masses and subunit ratio support
    the authors’ PcaIJ alpha2beta2 interpretation. The sequenced PRS2000 gene pair
    has independent expression and activity evidence. The KT2440 crystal and the PRS2000
    thiolase extract are distinguishable by strain, preparation, assay substrate and
    protein sequence. The 1981 miniprint was recovered in the original publisher PDF.
    The original 1992 scans and the 1995 publisher Table 2 identify the strains and
    controls behind the relevant comparisons. The 2020 paper, deposited structural
    coordinates and two source sequences delimit the oligomer and kinetic claims.
  target_ids:
  - MetaCyc:PWY-2361
  evidence_ids:
  - native
  - transferase-prs2260
  - transferase-prs2000-genes
  - transferase-prs2000-extract
  - thiolase-kt2440-crystal
  - thiolase-kt2440-assay
  - thiolase-prs2000-sequence
  - thiolase-promoter-reporter
  - thiolase-wild-type-adipate
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The preceding review has no findings or actions. The given sources resolve
    its prior access limitations and provide a strain-specific structural comparator
    for PcaF.
  target_ids:
  - MetaCyc:PWY-2361
  evidence_ids:
  - native
  - transferase-prs2260
  - transferase-prs2000-genes
  - transferase-prs2000-extract
  - thiolase-kt2440-crystal
  - thiolase-kt2440-assay
  - thiolase-prs2000-sequence
  - thiolase-promoter-reporter
  - thiolase-wild-type-adipate
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:PWY-2361
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- The PRS2260 transferase model is an inference from calibrated native mass, subunit
  masses and ratio. The available short protein sequences do not establish complete
  identity across PRS2260 and PRS2000.
- The KT2440 tagged crystal does not measure the native solution oligomer of PRS2000
  PcaF. PRS2000 extracts report thiolysis of the pathway substrate; the purified KT2440
  kinetic experiment used acetoacetyl-CoA.
- The pcaF-lacZ results measure promoter activity. Direct small-molecule binding to
  PcaR, exact promoter contacts and the PRS2000 PcaR sequence start remain unresolved.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T161116Z-oxoadipate-putida-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
