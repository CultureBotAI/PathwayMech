# Scientific successor review of gallate degradation II

- Review: 20261215T214147Z-gallate-phk-adjacent-enzyme-provenance
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four historical competitive-inhibitor annotations have been withdrawn from the P. putida graph. The adjacent protocatechuate activity, cofactor and both subunit classes are supported by independent ATCC 23975 evidence. The five gallate-route reactions remain intact.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GALLATE-DEGRADATION-I-PWY | data/pathways/gallate-degradation-ii.yaml | maintained | gallate degradation II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:GALLATE-DEGRADATION-I-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:GALLATE-DEGRADATION-I-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:GALLATE-DEGRADATION-I-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:GALLATE-DEGRADATION-I-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:GALLATE-DEGRADATION-I-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GALLATE-DEGRADATION-I-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:GALLATE-DEGRADATION-I-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:GALLATE-DEGRADATION-I-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:GALLATE-DEGRADATION-I-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:GALLATE-DEGRADATION-I-PWY | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:GALLATE-DEGRADATION-I-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:GALLATE-DEGRADATION-I-PWY.

Four historical competitive-inhibitor annotations have been withdrawn from the P. putida graph. The adjacent protocatechuate activity, cofactor and both subunit classes are supported by independent ATCC 23975 evidence. The five gallate-route reactions remain intact.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:GALLATE-DEGRADATION-I-PWY.

The 165 native and projected relations preserve all gallate inputs, outputs and coefficients. Each withdrawn inhibitor annotation is traceable to its source frame on the adjacent enzyme evidence and its only-use free-anion node has been removed. The original strain cross-identification and culture collection distinguish PHK from B-10. Frazee and the deposited structural series support an alternative, strain-specific basis for the surviving P. putida claims.

### Explicit predecessor finding reassessment

completeness: supported. Targets: MetaCyc:GALLATE-DEGRADATION-I-PWY.

The immediate canonical predecessor contains no structured findings or actions. This new provenance defect has been corrected at source-claim level. The retained native chemical and experimental limitations remain applicable.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:GALLATE-DEGRADATION-I-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/gallate-degradation-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 165 top-level edges, 0 detailed contexts, and 69 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261213T094319Z-gallate-cleavage-ii-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The immediate canonical predecessor contains no structured findings or actions. This new provenance defect has been corrected at source-claim level. The retained native chemical and experimental limitations remain applicable. |
| projection | Final generated record page and KGX export for MetaCyc:GALLATE-DEGRADATION-I-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The 165 native and projected relations preserve all gallate inputs, outputs and coefficients. Each withdrawn inhibitor annotation is traceable to its source frame on the adjacent enzyme evidence and its only-use free-anion node has been removed. |
| metacyc-complex | MetaCyc:CPLX-2721; MetaCyc 27.0 XML, species, two component coefficients, citation, comment and two catalyzes slots. | supports | The species field and both four-copy source slots coexist with a complex comment that attaches Bull81 to the reported smaller assembly and the four free-ion inhibitors. |
| enzyme-frame | MetaCyc:ENZRXN-3343; SGD 22.5 XML, enzyme, reaction, evidence, cofactor/citation. The separate historical 27.0 frame hash is retained. | supports | The independent released frame ties protocatechuate cleavage and ferric iron to the historical study. The new evidence documents the separate ATCC 23975 measurements. |
| historical-reg-8402 | MetaCyc:REG-8402; SGD 22.5 XML, Regulation/citation, regulator, regulated-entity, mode and mechanism. The exact 27.0 complex comment independently names the inhibitor set. | supports | The competitive chloride source annotation cites Bull and Ballou through PUB-6273403. It is retained as provenance on the adjacent enzyme activity. |
| historical-reg-8403 | MetaCyc:REG-8403; SGD 22.5 XML, Regulation/citation, regulator, regulated-entity, mode and mechanism. The exact 27.0 complex comment independently names the inhibitor set. | supports | The competitive acetate source annotation cites Bull and Ballou through PUB-6273403. It is retained as provenance on the adjacent enzyme activity. |
| historical-reg-8404 | MetaCyc:REG-8404; SGD 22.5 XML, Regulation/citation, regulator, regulated-entity, mode and mechanism. The exact 27.0 complex comment independently names the inhibitor set. | supports | The competitive iodide source annotation cites Bull and Ballou through PUB-6273403. It is retained as provenance on the adjacent enzyme activity. |
| historical-reg-8405 | MetaCyc:REG-8405; SGD 22.5 XML, Regulation/citation, regulator, regulated-entity, mode and mechanism. The exact 27.0 complex comment independently names the inhibitor set. | supports | The competitive fluoride source annotation cites Bull and Ballou through PUB-6273403. It is retained as provenance on the adjacent enzyme activity. |
| historical-name | PMID:6273403; Original author abstract, molecular mass and subunit/iron composition, as deposited in Europe PMC. | supports | The 1981 preparation was published using the organism name P. putida and contains four alpha and four beta chains. |
| strain-nomenclature | PMID:9851995; Chang and Zylstra, Materials and Methods, bacterial strains. The bound file is the relevant publisher-text excerpt. | supports | The investigators identify DBO1, the original PHK and the Bull–Ballou isolate as the same strain, and identify original PHK as ATCC 29424. |
| phk-deposit | ATCC 29424 https://www.atcc.org/products/29424; ATCC accession, strain designation, identity and deposit history. | supports | The current collection entry identifies PHK under B. cepacia and records its earlier deposit name. |
| 23975-deposit | ATCC 23975 https://www.atcc.org/products/23975; ATCC accession, strain designation B-10, identity and deposit history. | supports | ATCC 23975 is a separate P. putida strain, designated B-10 and NCIB 12602. |
| independent-subunits | PMID:8407791; Frazee et al., printed p. 6194, abstract and opening discussion identifying the strain and structural series. | supports | The separately identified enzyme from ATCC 23975 has two distinct chain classes. The structural series contains twelve alpha-beta protomers. |
| independent-activity | PMID:8407791; Original printed p. 6199, Figure 5, Table 2, footnotes c and d and accompanying spectroscopy. | supports | The study distinguishes literature wild-type comparator values from the purified recombinant preparation. Protocatechuate Km was 30 and 29 µM. Iron content was 6.0 and 8.4 mol/mol enzyme, respectively. |
| deposited-assembly | DOI:10.2210/pdb2pcd/pdb; 2PCD mmCIF _entity_src_gen.pdbx_gene_src_scientific_name, _entity_src_gen.gene_src_strain, _struct_asym.entity_id, _pdbx_struct_assembly.oligomeric_count, _pdbx_struct_assembly_gen.oper_expression, Fe(III) chemical component and atoms. | supports | The asymmetric unit has six alpha and six beta chains. The author-defined biological assembly contains twelve of each. The deposited gene-source species is P. putida and the strain field is unspecified. The model contains ferric sites and supplies no independent solution iron determination. |

## Limits And Additional Notes

- The four original MetaCyc 27.0 regulator response hashes remain historical. The retained 27.0 complex text and independently retrieved 22.5 regulation XML confirm the inhibitor set and the cited source.
- The 2PCD entity identifies the species. Frazee et al. establish the ATCC 23975 strain and structural-series context. The coordinate sites and measured solution iron content describe different quantities.
- The predecessor limits on gallate turnover by the 1975 enzyme gift, the absolute CHA configuration and exact E,E isomer assignment persist. The separate 1982 product-identifying preparations and historical P. putida PDC-isolate extracts retain their recorded scope.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-gallate-phk-adjacent-enzyme-provenance
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of gallate degradation II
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
summary: Four historical competitive-inhibitor annotations have been withdrawn from
  the P. putida graph. The adjacent protocatechuate activity, cofactor and both subunit
  classes are supported by independent ATCC 23975 evidence. The five gallate-route
  reactions remain intact.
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
  - path: data/pathways/gallate-degradation-ii.yaml
    sha256: 165f6b54e37a0b5f2a936de131109e9d508bcc2466841571b367ff05dcab7ad0
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261213T094319Z-gallate-cleavage-ii-causal-graph/review.yaml
    sha256: e72e4c8c5e66b22661307b106c1d94634577beccfcaf0efaa9f0d313b570527d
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
- target_id: MetaCyc:GALLATE-DEGRADATION-I-PWY
  path: data/pathways/gallate-degradation-ii.yaml
  label: gallate degradation II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/gallate-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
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
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/gallate-degradation-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 165f6b54e37a0b5f2a936de131109e9d508bcc2466841571b367ff05dcab7ad0
  summary: The current native record has 165 top-level edges, 0 detailed contexts,
    and 69 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261213T094319Z-gallate-cleavage-ii-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: e72e4c8c5e66b22661307b106c1d94634577beccfcaf0efaa9f0d313b570527d
  summary: The immediate canonical predecessor contains no structured findings or
    actions. This new provenance defect has been corrected at source-claim level.
    The retained native chemical and experimental limitations remain applicable.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:GALLATE-DEGRADATION-I-PWY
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
  summary: The 165 native and projected relations preserve all gallate inputs, outputs
    and coefficients. Each withdrawn inhibitor annotation is traceable to its source
    frame on the adjacent enzyme evidence and its only-use free-anion node has been
    removed.
- evidence_id: metacyc-complex
  kind: database
  reference: MetaCyc:CPLX-2721
  locator: MetaCyc 27.0 XML, species, two component coefficients, citation, comment
    and two catalyzes slots.
  summary: The species field and both four-copy source slots coexist with a complex
    comment that attaches Bull81 to the reported smaller assembly and the four free-ion
    inhibitors.
  snapshot_sha256: 21041c4a0a8338a69042bcb6f6bc4c255115d90260f17d93978f572568f2a0d4
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: enzyme-frame
  kind: database
  reference: MetaCyc:ENZRXN-3343
  locator: SGD 22.5 XML, enzyme, reaction, evidence, cofactor/citation. The separate
    historical 27.0 frame hash is retained.
  summary: The independent released frame ties protocatechuate cleavage and ferric
    iron to the historical study. The new evidence documents the separate ATCC 23975
    measurements.
  snapshot_sha256: 1fc077d38eb1637cb5bb64dbf34837df20dea127d9fa631114886d97c0388ca0
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: historical-reg-8402
  kind: database
  reference: MetaCyc:REG-8402
  locator: SGD 22.5 XML, Regulation/citation, regulator, regulated-entity, mode and
    mechanism. The exact 27.0 complex comment independently names the inhibitor set.
  summary: The competitive chloride source annotation cites Bull and Ballou through
    PUB-6273403. It is retained as provenance on the adjacent enzyme activity.
  snapshot_sha256: 32a794d416c470ab936b7e6a15ebc43826e66ab14fe45fb786bceca9fe888271
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: historical-reg-8403
  kind: database
  reference: MetaCyc:REG-8403
  locator: SGD 22.5 XML, Regulation/citation, regulator, regulated-entity, mode and
    mechanism. The exact 27.0 complex comment independently names the inhibitor set.
  summary: The competitive acetate source annotation cites Bull and Ballou through
    PUB-6273403. It is retained as provenance on the adjacent enzyme activity.
  snapshot_sha256: 963eb5459553fd8874be96cd8ce0b0493327e988ca6513e18b17866eee0a2fcd
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: historical-reg-8404
  kind: database
  reference: MetaCyc:REG-8404
  locator: SGD 22.5 XML, Regulation/citation, regulator, regulated-entity, mode and
    mechanism. The exact 27.0 complex comment independently names the inhibitor set.
  summary: The competitive iodide source annotation cites Bull and Ballou through
    PUB-6273403. It is retained as provenance on the adjacent enzyme activity.
  snapshot_sha256: 4fd3f70605163e2e0c47a46ab444586e36faf0cd6470f684e5f4feda3c1ad55c
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: historical-reg-8405
  kind: database
  reference: MetaCyc:REG-8405
  locator: SGD 22.5 XML, Regulation/citation, regulator, regulated-entity, mode and
    mechanism. The exact 27.0 complex comment independently names the inhibitor set.
  summary: The competitive fluoride source annotation cites Bull and Ballou through
    PUB-6273403. It is retained as provenance on the adjacent enzyme activity.
  snapshot_sha256: 579330e08417b888646b38886e223c6601a66b90ac963e205bcaca2affa6e51e
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: historical-name
  kind: primary_source
  reference: PMID:6273403
  locator: Original author abstract, molecular mass and subunit/iron composition,
    as deposited in Europe PMC.
  summary: The 1981 preparation was published using the organism name P. putida and
    contains four alpha and four beta chains.
  snapshot_sha256: 451fdb3034845acfe5edc360d10393f85e0ffbda93ba1059a4d8d6d836e122cc
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: strain-nomenclature
  kind: primary_source
  reference: PMID:9851995
  locator: Chang and Zylstra, Materials and Methods, bacterial strains. The bound
    file is the relevant publisher-text excerpt.
  summary: The investigators identify DBO1, the original PHK and the Bull–Ballou isolate
    as the same strain, and identify original PHK as ATCC 29424.
  snapshot_sha256: 61faaa06e8a7c9e04167c2e8a4670b7d5b2663877215c6526b014aa35cba1f6d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: phk-deposit
  kind: database
  reference: ATCC 29424 https://www.atcc.org/products/29424
  locator: ATCC accession, strain designation, identity and deposit history.
  summary: The current collection entry identifies PHK under B. cepacia and records
    its earlier deposit name.
  snapshot_sha256: d62851758f15cac43b4fa6e64de0388a7bd290f30c7ab050fbfac9cdb862e4d5
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 23975-deposit
  kind: database
  reference: ATCC 23975 https://www.atcc.org/products/23975
  locator: ATCC accession, strain designation B-10, identity and deposit history.
  summary: ATCC 23975 is a separate P. putida strain, designated B-10 and NCIB 12602.
  snapshot_sha256: 4592276677d9184747f88511710219b46d7c0774568e2bebda6a649bc4052b7a
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: independent-subunits
  kind: primary_source
  reference: PMID:8407791
  locator: Frazee et al., printed p. 6194, abstract and opening discussion identifying
    the strain and structural series.
  summary: The separately identified enzyme from ATCC 23975 has two distinct chain
    classes. The structural series contains twelve alpha-beta protomers.
  snapshot_sha256: fd979e9ea5dcac0a937b3fb98ef486152be0e147aa7881f3e15edeb2ea122a3d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: independent-activity
  kind: primary_source
  reference: PMID:8407791
  locator: Original printed p. 6199, Figure 5, Table 2, footnotes c and d and accompanying
    spectroscopy.
  summary: The study distinguishes literature wild-type comparator values from the
    purified recombinant preparation. Protocatechuate Km was 30 and 29 µM. Iron content
    was 6.0 and 8.4 mol/mol enzyme, respectively.
  snapshot_sha256: 4c0a8d1ec50b3820ce2d68a93945bed3710efb518c0b16398b4fbc795ff9d572
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: deposited-assembly
  kind: database
  reference: DOI:10.2210/pdb2pcd/pdb
  locator: 2PCD mmCIF _entity_src_gen.pdbx_gene_src_scientific_name, _entity_src_gen.gene_src_strain,
    _struct_asym.entity_id, _pdbx_struct_assembly.oligomeric_count, _pdbx_struct_assembly_gen.oper_expression,
    Fe(III) chemical component and atoms.
  summary: The asymmetric unit has six alpha and six beta chains. The author-defined
    biological assembly contains twelve of each. The deposited gene-source species
    is P. putida and the strain field is unspecified. The model contains ferric sites
    and supplies no independent solution iron determination.
  snapshot_sha256: 76701853939130e3c5e754a6ec2ac71c54ac00d578d5889cb724c9bc2fca7e5a
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Four historical competitive-inhibitor annotations have been withdrawn from
    the P. putida graph. The adjacent protocatechuate activity, cofactor and both
    subunit classes are supported by independent ATCC 23975 evidence. The five gallate-route
    reactions remain intact.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
  evidence_ids:
  - native
  - metacyc-complex
  - enzyme-frame
  - historical-reg-8402
  - historical-reg-8403
  - historical-reg-8404
  - historical-reg-8405
  - historical-name
  - strain-nomenclature
  - phk-deposit
  - 23975-deposit
  - independent-subunits
  - independent-activity
  - deposited-assembly
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The 165 native and projected relations preserve all gallate inputs, outputs
    and coefficients. Each withdrawn inhibitor annotation is traceable to its source
    frame on the adjacent enzyme evidence and its only-use free-anion node has been
    removed. The original strain cross-identification and culture collection distinguish
    PHK from B-10. Frazee and the deposited structural series support an alternative,
    strain-specific basis for the surviving P. putida claims.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
  evidence_ids:
  - native
  - metacyc-complex
  - enzyme-frame
  - historical-reg-8402
  - historical-reg-8403
  - historical-reg-8404
  - historical-reg-8405
  - historical-name
  - strain-nomenclature
  - phk-deposit
  - 23975-deposit
  - independent-subunits
  - independent-activity
  - deposited-assembly
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The immediate canonical predecessor contains no structured findings or
    actions. This new provenance defect has been corrected at source-claim level.
    The retained native chemical and experimental limitations remain applicable.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
  evidence_ids:
  - native
  - metacyc-complex
  - enzyme-frame
  - historical-reg-8402
  - historical-reg-8403
  - historical-reg-8404
  - historical-reg-8405
  - historical-name
  - strain-nomenclature
  - phk-deposit
  - 23975-deposit
  - independent-subunits
  - independent-activity
  - deposited-assembly
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:GALLATE-DEGRADATION-I-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- The four original MetaCyc 27.0 regulator response hashes remain historical. The
  retained 27.0 complex text and independently retrieved 22.5 regulation XML confirm
  the inhibitor set and the cited source.
- The 2PCD entity identifies the species. Frazee et al. establish the ATCC 23975 strain
  and structural-series context. The coordinate sites and measured solution iron content
  describe different quantities.
- The predecessor limits on gallate turnover by the 1975 enzyme gift, the absolute
  CHA configuration and exact E,E isomer assignment persist. The separate 1982 product-identifying
  preparations and historical P. putida PDC-isolate extracts retain their recorded
  scope.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T094319Z-gallate-cleavage-ii-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
