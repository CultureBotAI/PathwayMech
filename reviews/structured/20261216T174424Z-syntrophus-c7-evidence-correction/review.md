# Corrected evidence assessment for anaerobic benzoyl-CoA degradation II

- Review: 20261216T174424Z-syntrophus-c7-evidence-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-16T17:44:17.994021Z
- Finished UTC: 2026-12-16T17:44:24.383633Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The Syntrophus aciditrophicus SB model now connects BamQ to net BamA ring opening. Four proteins have strain-specific predictions for the next two reactions. The K172 lower catalysts remain unidentified.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One maintained microbial record reassessed to correct the native evidence summary and a note in the preceding review.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base e06daf31d00e0eb1514eb5269d6fd6105f3d5513.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CENTBENZCOA-PWY | data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml | maintained | benzoyl-CoA degradation II (anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/syntrophus-c7-1216/kgx | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:CENTBENZCOA-PWY | 8422 passed, 3 skipped, 22 warnings in 7009.26s (1:56:49) |
| git diff --check | passed | True | MetaCyc:CENTBENZCOA-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

The Syntrophus aciditrophicus SB model now connects BamQ to net BamA ring opening. Four proteins have strain-specific predictions for the next two reactions. The K172 lower catalysts remain unidentified.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

The SB diagram supports use of the cyclic oxo thioester by BamA. The net activity and the two formal MetaCyc steps represent the same ring opening. The preceding BamQ measurement remains specific to the reported recombinant preparation. Table S1, RefSeq and UniProt agree on all four SB identities. Figure 1 supplies the proposed roles. The 7SUB structure maps to SaHcd1. The remaining NAD+ versus NADP+ choice limits the interpretation of its link to the MetaCyc reaction.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:CENTBENZCOA-PWY.

The K172 tracer evidence reaches 3-hydroxypimelyl-CoA of unresolved C3 configuration. The SB proteome and the SaHcd1 structure do not identify the K172 catalysts or demonstrate seven-carbon turnover by the four SB candidates.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### lower-catalyst-gap: SB protein predictions leave the lower oxidation and thiolysis in K172 unresolved

major / open / confirmed; issue key: centbenzcoa-20261212-lower-catalysts.

K172 extracts yielded labeled 3-hydroxypimelyl-CoA. The original study treated conversion to glutaryl-CoA as hypothetical. In the separate SB model, Hcd and SaHcd1 are oxidation candidates and Act1 and Act2 are thiolysis candidates. Proteomics also places these proteins in four-carbon metabolism. Their individual seven-carbon activities and the K172 enzyme identities remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-lower-catalysts

Seek strain-specific evidence for oxidation of 3-hydroxypimelyl-CoA and thiolysis of 3-oxopimeloyl-CoA in K172. Check the substrates, products and nucleotide specificity separately for each SB proposal. Keep the K172 and SB evidence distinct.

- Verify enzyme identity, taxon or strain, construct, reaction substrates/products and direct biochemical or genetic evidence.
- Preserve prediction versus measurement and cross-species distinctions; save supported changes through native history with a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 93 directed edges and 98 references. Two links place net BamA ring opening between BamQ and the proposed seven-carbon oxidation. Five links are predictions, including all four SB protein assignments for oxidation and thiolysis. |
| predecessor | reviews/structured/20261216T170349Z-syntrophus-c7/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The previous review correctly kept the K172 lower-catalyst finding open. Its native evidence summary and first note contain unrelated statements about cell-wall synthesis. This review supersedes those statements. |
| projection | Final generated record page and KGX export for MetaCyc:CENTBENZCOA-PWY; .temp/causal-graphs-2026-12-10/syntrophus-c7-1216/final-projection-reading.json and .temp/causal-graphs-2026-12-10/syntrophus-c7-1216/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/syntrophus-c7-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The SB diagram supports use of the cyclic oxo thioester by BamA. The net activity and the two formal MetaCyc steps represent the same ring opening. The preceding BamQ measurement remains specific to the reported recombinant preparation. |
| sb-route | DOI:10.1111/1462-2920.14601; OSTI combined PDF pp. 7–9, lines 138–166 and 178–184, and p. 35, Figure 1. Discussion p. 15, lines 328–332. | supports | The SB diagram places the BamQ product before net BamA ring opening. Two oxidoreductases and two thiolases appear beside the lower seven-carbon reactions and again in four-carbon metabolism. The authors distinguish the proposed reverse direction from the forward chemistry. |
| sb-abundance | DOI:10.1111/1462-2920.14601; Table S1, combined PDF pp. 51–54. Benz Cocult column, rows SYN_RS09145, SYN_RS14115, SYN_RS14110 and SYN_RS12490 and footnotes a–c. | supports | The respective peptide shares were 0.536, 1.514, 1.103 and 0.969 percent. The table links new and old locus tags. Neither peptide shares nor co-detection identify the substrate used by each protein. |
| sahcd1-structure | PMID:37227375; Abstract, opening paragraph of the Introduction, Section 2.1, Figure 3c and Section 4, Conclusion. | supports | Dinh et al. identify SaHcd1 as SYN_RS14115. The authors propose NAD+ or NADP+ for seven-carbon oxidation. Their structure supports an oxidoreductase fold. Functional confirmation remains open. |
| sb-proteins | UniProtKB:Q2LXS6; UniProtKB 2026_04 search JSON, results[0–3], primaryAccession, organism, genes[0].orfNames, submitted names and RefSeq cross-references. | supports | The four SB entries map SYN_01681, SYN_01310, SYN_01680 and SYN_02642 to Q2LXR7, Q2LUN4, Q2LXS6 and Q2LWQ5 respectively. The unreviewed entries support identity. Their submitted names do not establish substrate specificity. |
| sb-refseq | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=NC_007759.1&amp;rettype=gff3&amp;retmode=text; NC_007759.1 GFF3, species line, gene and child CDS rows for SYN_RS09145, SYN_RS14115, SYN_RS14110 and SYN_RS12490. | supports | Each gene carries the corresponding old tag from Table S1. Each child protein accession agrees with the UniProt RefSeq cross-reference in taxon 56780. |
| sahcd1-deposition | https://files.rcsb.org/download/7SUB.cif; 7SUB mmCIF, entity source, structure reference sequence differences, entity table and diffraction resolution. | supports | The 1.78 Å deposition links SYN_01680 to Q2LXS6. The deposited chain has tag residues. Glycerol and water are present alongside the protein. The deposit does not show binding of a nicotinamide cofactor or a seven-carbon CoA substrate. |
| lower-oxidation | MetaCyc:1.1.1.259-RXN; MetaCyc 27.0 XML Reaction, left, right, orphan and reaction-direction. | supports | This reversible NAD-dependent reaction remains YES-PUTATIVE without a listed enzyme. Only the NAD+ alternative is represented by this particular equation. |
| k172-nmr-timecourse | PMID:8436125; Koch et al., Eur. J. Biochem. 211, pp. 649–650, K172 identity and extract; pp. 654–655, Table 1 and compound 7 configuration; pp. 656–657 and p. 659, Fig. 7A filled circles. | supports | Benzoate-grown K172 extracts yielded 3-hydroxypimelyl-CoA labeled at C2–C7. Compound 7 appeared after one minute in the radiotracer series. The authors explicitly left its absolute configuration unresolved. |
| k172-onward-hypothesis | PMID:8436125; Koch et al., p. 660, Fig. 8, compounds 7 and 12 and caption; p. 659 discussion adjacent to Fig. 7. | supports | The authors identify the route from measured compound 7 to glutaryl-CoA (12) as hypothetical. Their comparator glutaryl-CoA dehydrogenase study starts downstream of both targeted reactions. |

## Limits And Additional Notes

- The SB peptide measurements do not distinguish four-carbon activity from seven-carbon activity. The figure assigns a net reaction to BamA without resolving the formal substeps experimentally.
- The listed pathway checks and full test run cover the unchanged graph and its generated outputs at the curation revision. Both the graph and the earlier review were inspected again for this correction.
- Historical K172 refers to the subject of the benzoate-extract experiment. The separated other-organism assays do not contribute a K172 enzyme identity.
- Oah net catalysis and possible individual co-purifying activities retain their predecessor qualifications. Evidence from strain LP-1 was excluded.
- This observation corrects the native evidence summary and first note in the preceding review. Neither statement about cell-wall synthesis applies to this pathway. The graph, strain boundaries, open finding and recommended follow-up remain unchanged.
- The four candidate proteins were detected in benzoate coculture. The tagged SaHcd1 structure does not establish which nicotinamide cofactor supports catalysis.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T174424Z-syntrophus-c7-evidence-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Corrected evidence assessment for anaerobic benzoyl-CoA degradation II
started_at: '2026-12-16T17:44:17.994021Z'
finished_at: '2026-12-16T17:44:24.383633Z'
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
summary: The Syntrophus aciditrophicus SB model now connects BamQ to net BamA ring
  opening. Four proteins have strain-specific predictions for the next two reactions.
  The K172 lower catalysts remain unidentified.
source:
  git_revision: e06daf31d00e0eb1514eb5269d6fd6105f3d5513
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: e25e36bdb62c3a278cee101edeea1c02cc31f5313737f65ceb5a9c4569a49c5f
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: f0d47ab5ae043f0b73ed3e546ba6254938dd8c01ca84830c44f3dc8eedcd39df
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 8a31f7201cf6a71d4f010634848b4b1a00d0282130c5b1f1c33cf8ef74c2bbb7
    role: context
  - path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    sha256: f488f227bb5d392681d4448e55b4678860f75aac74b8604c500ccd8280817993
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/syntrophus-c7-application.json
    sha256: d875d55066fc085940a4bc4f28ffca89dbd4a78d94a121bdd2b0739b61a74a53
    role: context
  - path: reviews/structured/20261215T143113Z-benzoyl-anaerobic-k172-isotope-products/review.yaml
    sha256: 2f7b98ac00ecce6c04d5cd7dd35b34e2f67a626e25bcc6e2620f590490500e13
    role: context
  - path: reviews/structured/20261216T170349Z-syntrophus-c7/review.yaml
    sha256: 7d24fa3e6f50be66285d9539ec1dd35d7c93b7c33c726a5c07314a3cd15af9c6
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
- target_id: MetaCyc:CENTBENZCOA-PWY
  path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
  label: benzoyl-CoA degradation II (anaerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One maintained microbial record reassessed to correct the native evidence
    summary and a note in the preceding review.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CENTBENZCOA-PWY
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
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/syntrophus-c7-1216/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/syntrophus-c7-1216/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8422 passed, 3 skipped, 22 warnings in 7009.26s (1:56:49)
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-16T17:44:24.383633Z'
  support: supports
  snapshot_sha256: f488f227bb5d392681d4448e55b4678860f75aac74b8604c500ccd8280817993
  summary: The record has 93 directed edges and 98 references. Two links place net
    BamA ring opening between BamQ and the proposed seven-carbon oxidation. Five links
    are predictions, including all four SB protein assignments for oxidation and thiolysis.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261216T170349Z-syntrophus-c7/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-16T17:44:24.383633Z'
  support: context_only
  snapshot_sha256: 7d24fa3e6f50be66285d9539ec1dd35d7c93b7c33c726a5c07314a3cd15af9c6
  summary: The previous review correctly kept the K172 lower-catalyst finding open.
    Its native evidence summary and first note contain unrelated statements about
    cell-wall synthesis. This review supersedes those statements.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:CENTBENZCOA-PWY
  locator: .temp/causal-graphs-2026-12-10/syntrophus-c7-1216/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/syntrophus-c7-1216/final-output-checks.json
  accessed_at: '2026-12-16T17:03:49.908414Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/syntrophus-c7-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-16T17:03:49.908414Z'
  support: supports
  snapshot_sha256: d875d55066fc085940a4bc4f28ffca89dbd4a78d94a121bdd2b0739b61a74a53
  summary: The SB diagram supports use of the cyclic oxo thioester by BamA. The net
    activity and the two formal MetaCyc steps represent the same ring opening. The
    preceding BamQ measurement remains specific to the reported recombinant preparation.
- evidence_id: sb-route
  kind: primary_source
  reference: DOI:10.1111/1462-2920.14601
  locator: OSTI combined PDF pp. 7–9, lines 138–166 and 178–184, and p. 35, Figure
    1. Discussion p. 15, lines 328–332.
  snapshot_sha256: 0a681bb7de2475f6478f19127489260ade99b58e4a31956e86b9aff04555d64c
  support: supports
  summary: The SB diagram places the BamQ product before net BamA ring opening. Two
    oxidoreductases and two thiolases appear beside the lower seven-carbon reactions
    and again in four-carbon metabolism. The authors distinguish the proposed reverse
    direction from the forward chemistry.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sb-abundance
  kind: primary_source
  reference: DOI:10.1111/1462-2920.14601
  locator: Table S1, combined PDF pp. 51–54. Benz Cocult column, rows SYN_RS09145,
    SYN_RS14115, SYN_RS14110 and SYN_RS12490 and footnotes a–c.
  snapshot_sha256: 0a681bb7de2475f6478f19127489260ade99b58e4a31956e86b9aff04555d64c
  support: supports
  summary: The respective peptide shares were 0.536, 1.514, 1.103 and 0.969 percent.
    The table links new and old locus tags. Neither peptide shares nor co-detection
    identify the substrate used by each protein.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sahcd1-structure
  kind: primary_source
  reference: PMID:37227375
  locator: Abstract, opening paragraph of the Introduction, Section 2.1, Figure 3c
    and Section 4, Conclusion.
  snapshot_sha256: 606b290dafa79fa96a814f6f32753db4a09453b6890479933a5416644a2153fa
  support: supports
  summary: Dinh et al. identify SaHcd1 as SYN_RS14115. The authors propose NAD+ or
    NADP+ for seven-carbon oxidation. Their structure supports an oxidoreductase fold.
    Functional confirmation remains open.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sb-proteins
  kind: database
  reference: UniProtKB:Q2LXS6
  locator: UniProtKB 2026_04 search JSON, results[0–3], primaryAccession, organism,
    genes[0].orfNames, submitted names and RefSeq cross-references.
  snapshot_sha256: fccdcf751eafb670b4b787085cac431df55a8cb690a63d0dd8e040352763fb3c
  support: supports
  summary: The four SB entries map SYN_01681, SYN_01310, SYN_01680 and SYN_02642 to
    Q2LXR7, Q2LUN4, Q2LXS6 and Q2LWQ5 respectively. The unreviewed entries support
    identity. Their submitted names do not establish substrate specificity.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sb-refseq
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_007759.1&rettype=gff3&retmode=text
  locator: NC_007759.1 GFF3, species line, gene and child CDS rows for SYN_RS09145,
    SYN_RS14115, SYN_RS14110 and SYN_RS12490.
  snapshot_sha256: 1081e029320376942d864b99e63bcd149488486857b47616c08351840374194f
  support: supports
  summary: Each gene carries the corresponding old tag from Table S1. Each child protein
    accession agrees with the UniProt RefSeq cross-reference in taxon 56780.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sahcd1-deposition
  kind: database
  reference: https://files.rcsb.org/download/7SUB.cif
  locator: 7SUB mmCIF, entity source, structure reference sequence differences, entity
    table and diffraction resolution.
  snapshot_sha256: 26c3aefb86dcbaecbb6da6ec83f53af1dfd7fa2cdae2177fb31fa10b39a03b99
  support: supports
  summary: The 1.78 Å deposition links SYN_01680 to Q2LXS6. The deposited chain has
    tag residues. Glycerol and water are present alongside the protein. The deposit
    does not show binding of a nicotinamide cofactor or a seven-carbon CoA substrate.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: lower-oxidation
  kind: database
  reference: MetaCyc:1.1.1.259-RXN
  locator: MetaCyc 27.0 XML Reaction, left, right, orphan and reaction-direction.
  snapshot_sha256: b6591668c106849c13141da28a39ee82a6364e085b0dbd4ac30692af9567c502
  support: supports
  summary: This reversible NAD-dependent reaction remains YES-PUTATIVE without a listed
    enzyme. Only the NAD+ alternative is represented by this particular equation.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: k172-nmr-timecourse
  kind: primary_source
  reference: PMID:8436125
  locator: Koch et al., Eur. J. Biochem. 211, pp. 649–650, K172 identity and extract;
    pp. 654–655, Table 1 and compound 7 configuration; pp. 656–657 and p. 659, Fig.
    7A filled circles.
  summary: Benzoate-grown K172 extracts yielded 3-hydroxypimelyl-CoA labeled at C2–C7.
    Compound 7 appeared after one minute in the radiotracer series. The authors explicitly
    left its absolute configuration unresolved.
  snapshot_sha256: 48d1f493d99714c1e3f74a34131ac7d68742fba8c727df2764a1ea9640e579b7
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: k172-onward-hypothesis
  kind: primary_source
  reference: PMID:8436125
  locator: Koch et al., p. 660, Fig. 8, compounds 7 and 12 and caption; p. 659 discussion
    adjacent to Fig. 7.
  summary: The authors identify the route from measured compound 7 to glutaryl-CoA
    (12) as hypothetical. Their comparator glutaryl-CoA dehydrogenase study starts
    downstream of both targeted reactions.
  snapshot_sha256: 48d1f493d99714c1e3f74a34131ac7d68742fba8c727df2764a1ea9640e579b7
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The Syntrophus aciditrophicus SB model now connects BamQ to net BamA ring
    opening. Four proteins have strain-specific predictions for the next two reactions.
    The K172 lower catalysts remain unidentified.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - sb-route
  - sb-abundance
  - sahcd1-structure
  - sb-proteins
  - sb-refseq
  - sahcd1-deposition
  - lower-oxidation
  - k172-nmr-timecourse
  - k172-onward-hypothesis
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The SB diagram supports use of the cyclic oxo thioester by BamA. The net
    activity and the two formal MetaCyc steps represent the same ring opening. The
    preceding BamQ measurement remains specific to the reported recombinant preparation.
    Table S1, RefSeq and UniProt agree on all four SB identities. Figure 1 supplies
    the proposed roles. The 7SUB structure maps to SaHcd1. The remaining NAD+ versus
    NADP+ choice limits the interpretation of its link to the MetaCyc reaction.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - sb-route
  - sb-abundance
  - sahcd1-structure
  - sb-proteins
  - sb-refseq
  - sahcd1-deposition
  - lower-oxidation
  - k172-nmr-timecourse
  - k172-onward-hypothesis
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The K172 tracer evidence reaches 3-hydroxypimelyl-CoA of unresolved C3
    configuration. The SB proteome and the SaHcd1 structure do not identify the K172
    catalysts or demonstrate seven-carbon turnover by the four SB candidates.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - sb-route
  - sb-abundance
  - sahcd1-structure
  - sb-proteins
  - sb-refseq
  - sahcd1-deposition
  - lower-oxidation
  - k172-nmr-timecourse
  - k172-onward-hypothesis
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - projection
findings:
- finding_id: lower-catalyst-gap
  issue_key: centbenzcoa-20261212-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: SB protein predictions leave the lower oxidation and thiolysis in K172 unresolved
  description: K172 extracts yielded labeled 3-hydroxypimelyl-CoA. The original study
    treated conversion to glutaryl-CoA as hypothetical. In the separate SB model,
    Hcd and SaHcd1 are oxidation candidates and Act1 and Act2 are thiolysis candidates.
    Proteomics also places these proteins in four-carbon metabolism. Their individual
    seven-carbon activities and the K172 enzyme identities remain unresolved.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  field_paths:
  - reactions
  - mechanistic_edges
  - mechanistic_edges[sb-bamq-bama]
  - mechanistic_edges[sb-bama-to-oxidation]
  - mechanistic_edges[sb-syn-rs09145]
  - mechanistic_edges[sb-syn-rs14115]
  - mechanistic_edges[sb-syn-rs14110]
  - mechanistic_edges[sb-syn-rs12490]
  evidence_ids:
  - native
  - sb-route
  - sb-abundance
  - sahcd1-structure
  - sb-proteins
  - sb-refseq
  - sahcd1-deposition
  - lower-oxidation
  - k172-nmr-timecourse
  - k172-onward-hypothesis
  - predecessor
  normalization_reason: Keep the K172 finding open. Preserve the separate SB predictions
    until each protein has substrate-specific evidence.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T053831Z-benzoyl-coa-anaerobic-ii-causal-graph
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-benzoyl-anaerobic-k172-isotope-products
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T170349Z-syntrophus-c7
    finding_id: lower-catalyst-gap
actions:
- action_id: resolve-lower-catalysts
  description: Seek strain-specific evidence for oxidation of 3-hydroxypimelyl-CoA
    and thiolysis of 3-oxopimeloyl-CoA in K172. Check the substrates, products and
    nucleotide specificity separately for each SB proposal. Keep the K172 and SB evidence
    distinct.
  finding_ids:
  - lower-catalyst-gap
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, taxon or strain, construct, reaction substrates/products
    and direct biochemical or genetic evidence.
  - Preserve prediction versus measurement and cross-species distinctions; save supported
    changes through native history with a successor scientific review.
limitations:
- The SB peptide measurements do not distinguish four-carbon activity from seven-carbon
  activity. The figure assigns a net reaction to BamA without resolving the formal
  substeps experimentally.
- The listed pathway checks and full test run cover the unchanged graph and its generated
  outputs at the curation revision. Both the graph and the earlier review were inspected
  again for this correction.
- Historical K172 refers to the subject of the benzoate-extract experiment. The separated
  other-organism assays do not contribute a K172 enzyme identity.
- Oah net catalysis and possible individual co-purifying activities retain their predecessor
  qualifications. Evidence from strain LP-1 was excluded.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261216T170349Z-syntrophus-c7
  relationship: Corrects two unrelated statements and reassesses the open finding
    on the same verified pathway revision.
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-benzoyl-anaerobic-k172-isotope-products
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- This observation corrects the native evidence summary and first note in the preceding
  review. Neither statement about cell-wall synthesis applies to this pathway. The
  graph, strain boundaries, open finding and recommended follow-up remain unchanged.
- The four candidate proteins were detected in benzoate coculture. The tagged SaHcd1
  structure does not establish which nicotinamide cofactor supports catalysis.
```
