# Scientific successor review of pentose phosphate pathway (non-oxidative branch) II

- Review: 20261215T143113Z-pentose-pathway-layout-and-locus-evidence
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 51 represented edges have source support at their stated scope. Six historical reaction layouts and five predecessor relations anchor the branch. Archived NCBI records resolve both DSM 1313 transketolase locus pairs and the retired protein and Rex-region identities. The full historical pathway-wide association inventory remains unverified.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-8178 | data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml | maintained | pentose phosphate pathway (non-oxidative branch) II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-8178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-8178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | MetaCyc:PWY-8178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-8178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-8178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-8178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-8178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-8178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-8178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-8178 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | MetaCyc:PWY-8178 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-8178.

All 51 represented edges have source support at their stated scope. Six historical reaction layouts and five predecessor relations anchor the branch. Archived NCBI records resolve both DSM 1313 transketolase locus pairs and the retired protein and Rex-region identities. The full historical pathway-wide association inventory remains unverified.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-8178.

The selected XML contains both inputs to the first transketolase handoff and the complete set of five predecessor pairs represented here. The reaction XML independently grounds RXN-21730 chemistry and reversibility. The four TktAB translations agree between the submitted and reference genome records at the same coordinates. The growth evidence for the first pair stays with the tested pair. Locus and sequence identity, in vitro biochemical assays, site binding and cell-level phenotypes have separate evidentiary roles. The retired RpiB record permits a strain-specific sequence comparison. The Rex-region joins identify the genomic features in the original binding study. Neither observation establishes an additional catalytic role or signed regulatory edge.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-8178.

Retain the original issue key and narrow its open scope to archival completeness. The source-defined orientations, five handoffs and historical locus joins can now be replayed. The original 23,806-byte pathway XML is still needed to check the exhaustiveness of the earlier association count. The record attributes this count to the previous curation. None of its 51 positive edges depends solely on that count.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-8178.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### historical-source-recovery: The full historical pathway-wide association inventory remains unreplayed

minor / open / confirmed; issue key: pentose-nonoxidative-ii-20261213-source-recovery.

The recovered excerpt and reaction original verify the six selected layouts, five predecessor relations and reaction-specific fields. NCBI verifies the named locus and sequence joins. The complete MetaCyc 27 pathway file remains unavailable for checking the exhaustiveness of the historical global association inventory.

## Recommended Actions And Acceptance Checks

### recover-source-provenance

Recover the complete historical MetaCyc 27 pathway object if it becomes available, verify its fingerprint, and compare its full reaction and enzyme-association inventory with the selected excerpt and earlier count. Reopen affected edge findings if that comparison changes a represented claim.

- Preserve historical hashes and bounded access-failure receipts.
- Inspect exact frame identities, side/layout fields and scoped enzyme associations.
- Verify modern/old TktAB loci and accession joins from authoritative sequence or gene records.
- Apply supported corrections through native curation history and repeat required gates and scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 51 top-level edges, 0 detailed contexts, and 59 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T032947Z-pentose-nonoxidative-ii-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the original issue key and narrow its open scope to archival completeness. The source-defined orientations, five handoffs and historical locus joins can now be replayed. The original 23,806-byte pathway XML is still needed to check the exhaustiveness of the earlier association count. The record attributes this count to the previous curation. None of its 51 positive edges depends solely on that count. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-8178; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The selected XML contains both inputs to the first transketolase handoff and the complete set of five predecessor pairs represented here. The reaction XML independently grounds RXN-21730 chemistry and reversibility. The four TktAB translations agree between the submitted and reference genome records at the same coordinates. The growth evidence for the first pair stays with the tested pair. |
| pathway-layout | MetaCyc:PWY-8178 (release 27.0); October source inspection, science-original/MetaCyc-PWY-8178-selected.txt, six reaction-layout elements and five predecessor relations. The source manifest and selector replay bind this excerpt to the historical file. | supports | The six recovered display layouts and the five connecting reaction pairs account for the source-dependent orientations and order used in this graph. |
| reaction-original | MetaCyc:RXN-21730 (release 27.0); Original reaction object, substrate/product lists, reversibility, PWY-8178 backlink and ENZRXN-29585/MONOMER-21313 association. | supports | The exact reaction object confirms the represented chemistry and its own pathway and enzyme-association fields. |
| ncbi-loci | NCBI Entrez Gene, DSM 1313 TktAB loci; Discontinued Gene records for Clo1313_0074, 0075, 0295 and 0296. Consult the old locus tags and annotation-history text. | supports | The archived NCBI records link both old gene pairs to current locus tags. They provide identity evidence for all four coding sequences. |
| genbank | GenBank:GCA_000184925.1; GenBank CDS features for Clo1313_0074, 0075, 0295 and 0296, their coordinates, protein IDs and complete translations. | supports | The submitted genome record identifies the four coding sequences as ADU73172.1, ADU73173.1, ADU73386.1 and ADU73387.1. |
| refseq | RefSeq:GCF_000184925.1; CDS features CLO1313_RS00385, RS00390, RS01525 and RS01530. Compare old_locus_tag, translation and coordinates with the submitted genome. | supports | The four translated features match the corresponding GenBank sequences and coordinates. The second pair has sequence provenance only. |
| rpib | NCBIProtein:ZP_00503831.1; Original GBSeq XML, ATCC 27405 strain and CDS provenance, amino-acid sequence, and comparison to the DSM 1313 record. | supports | The recovered retired accession anchors the ATCC 27405 RpiB sequence comparison while preserving strain scope. |
| rex-region | Entrez:12422212, Entrez:12421607, Entrez:12421608; NCBI Gene history for the three discontinued DSM 1313 accessions and the corresponding old/modern tags. | supports | These records identify the Rex and divergent target-region loci. Construct-specific binding and transcriptional direction still have their separate experimental scopes. |

## Limits And Additional Notes

- The retained excerpt is a selected historical representation. The parent pathway XML and its exhaustive association inventory were not independently recovered.
- The locus and protein sequences for the second TktAB pair establish its identity. They do not establish the phenotype reported for the first pair.
- The source display direction of reversible transformations does not specify physiological flux. Construct and strain qualifiers remain essential for enzyme, growth and DNA-binding results.
- The excluded MONOMER-21313/G-80830 cross-reference conflicts retain their historical scope. Generic substrate classes, the PPI cross-reference discrepancy and uninspected primary-paper bodies retain their predecessor limitations.
- Scientific self-review. Library verification and publication status are specific to the selected object and receipt.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-pentose-pathway-layout-and-locus-evidence
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of pentose phosphate pathway (non-oxidative branch)
  II
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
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
summary: All 51 represented edges have source support at their stated scope. Six historical
  reaction layouts and five predecessor relations anchor the branch. Archived NCBI
  records resolve both DSM 1313 transketolase locus pairs and the retired protein
  and Rex-region identities. The full historical pathway-wide association inventory
  remains unverified.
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
  - path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
    sha256: 3965d9fbac242371f93502e18899e59fd5ac916d797ab597177ceb60d0583f82
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T032947Z-pentose-nonoxidative-ii-causal-graph/review.yaml
    sha256: 13a028f5aa3e422bd325ee6ddfe777c6cc4fc5af407b3ee9faa9685700697a99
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
- target_id: MetaCyc:PWY-8178
  path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
  label: pentose phosphate pathway (non-oxidative branch) II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-8178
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
  - MetaCyc:PWY-8178
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8178
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - MetaCyc:PWY-8178
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-8178
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 3965d9fbac242371f93502e18899e59fd5ac916d797ab597177ceb60d0583f82
  summary: The current native record has 51 top-level edges, 0 detailed contexts,
    and 59 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T032947Z-pentose-nonoxidative-ii-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 13a028f5aa3e422bd325ee6ddfe777c6cc4fc5af407b3ee9faa9685700697a99
  summary: Retain the original issue key and narrow its open scope to archival completeness.
    The source-defined orientations, five handoffs and historical locus joins can
    now be replayed. The original 23,806-byte pathway XML is still needed to check
    the exhaustiveness of the earlier association count. The record attributes this
    count to the previous curation. None of its 51 positive edges depends solely on
    that count.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-8178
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
  summary: The selected XML contains both inputs to the first transketolase handoff
    and the complete set of five predecessor pairs represented here. The reaction
    XML independently grounds RXN-21730 chemistry and reversibility. The four TktAB
    translations agree between the submitted and reference genome records at the same
    coordinates. The growth evidence for the first pair stays with the tested pair.
- evidence_id: pathway-layout
  kind: database
  reference: MetaCyc:PWY-8178 (release 27.0)
  locator: October source inspection, science-original/MetaCyc-PWY-8178-selected.txt,
    six reaction-layout elements and five predecessor relations. The source manifest
    and selector replay bind this excerpt to the historical file.
  support: supports
  snapshot_sha256: fc52604630ae757dc0477464e14b850de174c2459084706af1a59371f737c552
  summary: The six recovered display layouts and the five connecting reaction pairs
    account for the source-dependent orientations and order used in this graph.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: reaction-original
  kind: database
  reference: MetaCyc:RXN-21730 (release 27.0)
  locator: Original reaction object, substrate/product lists, reversibility, PWY-8178
    backlink and ENZRXN-29585/MONOMER-21313 association.
  support: supports
  snapshot_sha256: 4f0859b08d451d87c2564f4efe84fdc1d3346ea3a447da2d7a6999719fb7a11c
  summary: The exact reaction object confirms the represented chemistry and its own
    pathway and enzyme-association fields.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: ncbi-loci
  kind: authority
  reference: NCBI Entrez Gene, DSM 1313 TktAB loci
  locator: Discontinued Gene records for Clo1313_0074, 0075, 0295 and 0296. Consult
    the old locus tags and annotation-history text.
  support: supports
  snapshot_sha256: 446888ef11f26bf2986dfff33ee860e14d0dcf20a7ba39cb6f8d5e7f6881509a
  summary: The archived NCBI records link both old gene pairs to current locus tags.
    They provide identity evidence for all four coding sequences.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: genbank
  kind: authority
  reference: GenBank:GCA_000184925.1
  locator: GenBank CDS features for Clo1313_0074, 0075, 0295 and 0296, their coordinates,
    protein IDs and complete translations.
  support: supports
  snapshot_sha256: bd39d683c8f479cdb7714035aab62dfed6f3f8e0d216e7babb916df4366ce664
  summary: The submitted genome record identifies the four coding sequences as ADU73172.1,
    ADU73173.1, ADU73386.1 and ADU73387.1.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: refseq
  kind: authority
  reference: RefSeq:GCF_000184925.1
  locator: CDS features CLO1313_RS00385, RS00390, RS01525 and RS01530. Compare old_locus_tag,
    translation and coordinates with the submitted genome.
  support: supports
  snapshot_sha256: 4b247918f0f8f489c58ca8735829c4dc74152ade8120b86d368ab6e1801abc90
  summary: The four translated features match the corresponding GenBank sequences
    and coordinates. The second pair has sequence provenance only.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: rpib
  kind: authority
  reference: NCBIProtein:ZP_00503831.1
  locator: Original GBSeq XML, ATCC 27405 strain and CDS provenance, amino-acid sequence,
    and comparison to the DSM 1313 record.
  support: supports
  snapshot_sha256: f88700a51e20925ad957fb390b14df5b4265474ef18683980e22a983c039c8af
  summary: The recovered retired accession anchors the ATCC 27405 RpiB sequence comparison
    while preserving strain scope.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: rex-region
  kind: authority
  reference: Entrez:12422212, Entrez:12421607, Entrez:12421608
  locator: NCBI Gene history for the three discontinued DSM 1313 accessions and the
    corresponding old/modern tags.
  support: supports
  snapshot_sha256: d394d3d0f3d302e6521c02816d263d4f30226ea4c28c3add13bb3db7fd21cace
  summary: These records identify the Rex and divergent target-region loci. Construct-specific
    binding and transcriptional direction still have their separate experimental scopes.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: All 51 represented edges have source support at their stated scope. Six
    historical reaction layouts and five predecessor relations anchor the branch.
    Archived NCBI records resolve both DSM 1313 transketolase locus pairs and the
    retired protein and Rex-region identities. The full historical pathway-wide association
    inventory remains unverified.
  target_ids:
  - MetaCyc:PWY-8178
  evidence_ids:
  - native
  - pathway-layout
  - reaction-original
  - ncbi-loci
  - genbank
  - refseq
  - rpib
  - rex-region
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The selected XML contains both inputs to the first transketolase handoff
    and the complete set of five predecessor pairs represented here. The reaction
    XML independently grounds RXN-21730 chemistry and reversibility. The four TktAB
    translations agree between the submitted and reference genome records at the same
    coordinates. The growth evidence for the first pair stays with the tested pair.
    Locus and sequence identity, in vitro biochemical assays, site binding and cell-level
    phenotypes have separate evidentiary roles. The retired RpiB record permits a
    strain-specific sequence comparison. The Rex-region joins identify the genomic
    features in the original binding study. Neither observation establishes an additional
    catalytic role or signed regulatory edge.
  target_ids:
  - MetaCyc:PWY-8178
  evidence_ids:
  - native
  - pathway-layout
  - reaction-original
  - ncbi-loci
  - genbank
  - refseq
  - rpib
  - rex-region
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the original issue key and narrow its open scope to archival completeness.
    The source-defined orientations, five handoffs and historical locus joins can
    now be replayed. The original 23,806-byte pathway XML is still needed to check
    the exhaustiveness of the earlier association count. The record attributes this
    count to the previous curation. None of its 51 positive edges depends solely on
    that count.
  target_ids:
  - MetaCyc:PWY-8178
  evidence_ids:
  - native
  - pathway-layout
  - reaction-original
  - ncbi-loci
  - genbank
  - refseq
  - rpib
  - rex-region
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:PWY-8178
  evidence_ids:
  - projection
findings:
- finding_id: historical-source-recovery
  issue_key: pentose-nonoxidative-ii-20261213-source-recovery
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The full historical pathway-wide association inventory remains unreplayed
  description: The recovered excerpt and reaction original verify the six selected
    layouts, five predecessor relations and reaction-specific fields. NCBI verifies
    the named locus and sequence joins. The complete MetaCyc 27 pathway file remains
    unavailable for checking the exhaustiveness of the historical global association
    inventory.
  target_ids:
  - MetaCyc:PWY-8178
  field_paths:
  - references[MetaCyc:PWY-8178]
  - description
  - mechanistic_edges[ppi-049]
  - mechanistic_edges[ppi-050]
  evidence_ids:
  - native
  - pathway-layout
  - reaction-original
  - ncbi-loci
  - genbank
  - refseq
  - rpib
  - rex-region
  - predecessor
  normalization_reason: The prior major issue affected active edge support and historical
    locus identity. These issues are resolved for the represented graph. The remaining
    archive limitation concerns an explicitly qualified inventory of excluded annotations.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T032947Z-pentose-nonoxidative-ii-causal-graph
    finding_id: historical-source-recovery
actions:
- action_id: recover-source-provenance
  description: Recover the complete historical MetaCyc 27 pathway object if it becomes
    available, verify its fingerprint, and compare its full reaction and enzyme-association
    inventory with the selected excerpt and earlier count. Reopen affected edge findings
    if that comparison changes a represented claim.
  finding_ids:
  - historical-source-recovery
  target_ids:
  - MetaCyc:PWY-8178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve historical hashes and bounded access-failure receipts.
  - Inspect exact frame identities, side/layout fields and scoped enzyme associations.
  - Verify modern/old TktAB loci and accession joins from authoritative sequence or
    gene records.
  - Apply supported corrections through native curation history and repeat required
    gates and scientific review.
limitations:
- The retained excerpt is a selected historical representation. The parent pathway
  XML and its exhaustive association inventory were not independently recovered.
- The locus and protein sequences for the second TktAB pair establish its identity.
  They do not establish the phenotype reported for the first pair.
- The source display direction of reversible transformations does not specify physiological
  flux. Construct and strain qualifiers remain essential for enzyme, growth and DNA-binding
  results.
- The excluded MONOMER-21313/G-80830 cross-reference conflicts retain their historical
  scope. Generic substrate classes, the PPI cross-reference discrepancy and uninspected
  primary-paper bodies retain their predecessor limitations.
- Scientific self-review. Library verification and publication status are specific
  to the selected object and receipt.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T032947Z-pentose-nonoxidative-ii-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
