# Scientific successor review of L-lysine biosynthesis IV

- Review: 20261215T143113Z-lysine-yeast-odc-counterexchange
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Eight additional edges distinguish the two measured Odc exchange activities and their native mitochondrial location. A lysine-prototroph genetic comparison supports a conditional role for mitochondrial 2-oxoadipate transport. The full intercompartmental route is incomplete.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | data/pathways/l-lysine-biosynthesis-iv.yaml | maintained | L-lysine biosynthesis IV |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Eight additional edges distinguish the two measured Odc exchange activities and their native mitochondrial location. A lysine-prototroph genetic comparison supports a conditional role for mitochondrial 2-oxoadipate transport. The full intercompartmental route is incomplete.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Separate recombinant carriers support both substrate and kinetic assignments. Native mitochondrial fractions support their location. Controls with the double mutant, purified tagged proteins and absence of internal counter-substrate address distinct questions. The 2017 genetic study ties the carrier set to lysine biosynthesis under its reported glucose conditions. The source is the archived publisher edition of the original Palmieri paper, including the transport, fractionation and competition tables. The Scarcia author abstract supports only the reported genotypes and growth rescues. The 2001 YPH499 lys2-801 host and 2017 lysine-prototroph derivatives are distinct. S288C reference proteins and the recombinant assayed sequences have separate scope.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Narrow the compartment-transport finding to native flux assignment and the unresolved homocitrate and saccharopine transfers. Purified carrier capacity for oxoadipate exchange is supported directly, with separate pathway-level genetic evidence.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### compartment-transport-gaps: Oxoadipate exchange capacity is established, while native flux and other compartment crossings remain open

major / open / confirmed; issue key: lysine-yeast-20261213-compartment-transport.

Odc1p and Odc2p support counter-exchange of internal 2-oxoadipate for external 2-oxoglutarate in reconstituted vesicles. A triple-deletion growth phenotype supports a contribution to lysine biosynthesis in yeast. Individual native counter-substrates, relative fluxes, homocitrate synthesis and transfer, and saccharopine passage remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-compartment-transfers

Seek compartment-resolved yeast flux measurements for the Odc carriers and their physiological counter-substrates, homocitrate synthesis and transfer, and saccharopine access to Lys1. Preserve the measured liposome exchange and conditional knockout phenotype.

- Preserve tag, promoter, strain, assay direction and inferred annotation scope.
- Support each new transfer with an inspected primary or traceable structured assertion; shared chemical identity alone is insufficient.
- Save supported changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-lysine-biosynthesis-iv.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 110 top-level edges, 0 detailed contexts, and 35 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T011152Z-lysine-primary-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Narrow the compartment-transport finding to native flux assignment and the unresolved homocitrate and saccharopine transfers. Purified carrier capacity for oxoadipate exchange is supported directly, with separate pathway-level genetic evidence. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Separate recombinant carriers support both substrate and kinetic assignments. Native mitochondrial fractions support their location. Controls with the double mutant, purified tagged proteins and absence of internal counter-substrate address distinct questions. The 2017 genetic study ties the carrier set to lysine biosynthesis under its reported glucose conditions. |
| odc-reconstitution | PMID:11013234 https://doi.org/10.1074/jbc.M004332200; Methods pp. 1916–1917, Fig. 3 and Table I p. 1918, Fig. 4 and Table II p. 1919, Table IV p. 1920. | supports | Separate His6-tagged carriers purified from yeast mitochondria each supported uptake of labeled oxoglutarate when oxoadipate was inside. The two preparations gave 85.0 and 22.1 mmol/min/g protein, versus 0.4 and 0.2 without internal organic substrate. Inhibition constants specifically describe competition with external oxoglutarate. |
| odc-compartment | PMID:11013234 https://doi.org/10.1074/jbc.M004332200; Native mitochondrial immunoblot, Fig. 1 and Fig. 2 with Aac2p and mitochondrial Hsp70 fractionation controls, pp. 1917–1918. | supports | Antibody detection and fractionation establish native inner-membrane localization in YPH499. The same study distinguishes the proteins purified from individual expression plasmids. |
| yeast-growth-rescue | PMID:28784321 https://pubmed.ncbi.nlm.nih.gov/28784321/; NCBI PubMed XML, author abstract, conditional growth on 2% glucose in lysine-prototroph YPH499 derivatives. | supports | Combined loss of YHM2, ODC1 and ODC2 caused a lysine growth defect, whereas the single yhm2 and double odc1 odc2 genotypes retained growth. Lysine rescued the triple mutant and 2-aminoadipate was partially effective. |
| s288c-odc1 | UniProtKB:Q03028; Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence and FUNCTION/SUBCELLULAR LOCATION. | supports | ODC1 maps to YPL134C and the S288C reference protein is 310 residues. |
| s288c-odc2 | UniProtKB:Q99297; Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence and FUNCTION/SUBCELLULAR LOCATION. | supports | ODC2 maps to YOR222W and the S288C reference protein is 307 residues. |
| transport-process | GO:1990551 https://www.ebi.ac.uk/QuickGO/term/GO:1990551; Original QuickGO definition and PMID:11013234 definition xref. | supports | The process term includes movement into or out of a mitochondrion. The term alone does not determine net flux. |
| transport-function | GO:0005310 https://www.ebi.ac.uk/QuickGO/term/GO:0005310; Original QuickGO name, definition and term status. | supports | Dicarboxylic acid transmembrane transporter activity specifies movement across a membrane. Vesicle measurements identify the particular substrates in this record. |

## Limits And Additional Notes

- Reconstituted transport measured labeled 2-oxoglutarate with the unlabelled partner inside. The data do not quantify individual native oxoadipate export rates.
- The 2017 experiment was inspected as an indexed author abstract. The 2001 study used a lys2-801 parent and did not directly test lysine synthesis by that strain.
- The experimentally amplified donor allele sequences were not reported. S288C accessions identify the orthologous reference proteins, and the His6 tags are explicit.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-lysine-yeast-odc-counterexchange
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-lysine biosynthesis IV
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
verdict: needs_curation
scientific_review: true
summary: Eight additional edges distinguish the two measured Odc exchange activities
  and their native mitochondrial location. A lysine-prototroph genetic comparison
  supports a conditional role for mitochondrial 2-oxoadipate transport. The full intercompartmental
  route is incomplete.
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
  - path: data/pathways/l-lysine-biosynthesis-iv.yaml
    sha256: 8e6f4962e003a74f1d334c73366b52665c4e23263c0acf9e311e09df9499d8c6
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261215T011152Z-lysine-primary-followup/review.yaml
    sha256: 3deb714536354dfffa7c563d15c154d1c8324f2aeb99df2049014157683afe93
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
- target_id: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  path: data/pathways/l-lysine-biosynthesis-iv.yaml
  label: L-lysine biosynthesis IV
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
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
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-lysine-biosynthesis-iv.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 8e6f4962e003a74f1d334c73366b52665c4e23263c0acf9e311e09df9499d8c6
  summary: The current native record has 110 top-level edges, 0 detailed contexts,
    and 35 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T011152Z-lysine-primary-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 3deb714536354dfffa7c563d15c154d1c8324f2aeb99df2049014157683afe93
  summary: Narrow the compartment-transport finding to native flux assignment and
    the unresolved homocitrate and saccharopine transfers. Purified carrier capacity
    for oxoadipate exchange is supported directly, with separate pathway-level genetic
    evidence.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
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
  summary: Separate recombinant carriers support both substrate and kinetic assignments.
    Native mitochondrial fractions support their location. Controls with the double
    mutant, purified tagged proteins and absence of internal counter-substrate address
    distinct questions. The 2017 genetic study ties the carrier set to lysine biosynthesis
    under its reported glucose conditions.
- evidence_id: odc-reconstitution
  kind: primary_source
  reference: PMID:11013234 https://doi.org/10.1074/jbc.M004332200
  locator: Methods pp. 1916–1917, Fig. 3 and Table I p. 1918, Fig. 4 and Table II
    p. 1919, Table IV p. 1920.
  snapshot_sha256: 21b98239de95cf3bdee686f74c3fb354292f69b5bd9d1f940e1fdf4de291ef0c
  support: supports
  summary: Separate His6-tagged carriers purified from yeast mitochondria each supported
    uptake of labeled oxoglutarate when oxoadipate was inside. The two preparations
    gave 85.0 and 22.1 mmol/min/g protein, versus 0.4 and 0.2 without internal organic
    substrate. Inhibition constants specifically describe competition with external
    oxoglutarate.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: odc-compartment
  kind: primary_source
  reference: PMID:11013234 https://doi.org/10.1074/jbc.M004332200
  locator: Native mitochondrial immunoblot, Fig. 1 and Fig. 2 with Aac2p and mitochondrial
    Hsp70 fractionation controls, pp. 1917–1918.
  snapshot_sha256: 21b98239de95cf3bdee686f74c3fb354292f69b5bd9d1f940e1fdf4de291ef0c
  support: supports
  summary: Antibody detection and fractionation establish native inner-membrane localization
    in YPH499. The same study distinguishes the proteins purified from individual
    expression plasmids.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: yeast-growth-rescue
  kind: primary_source
  reference: PMID:28784321 https://pubmed.ncbi.nlm.nih.gov/28784321/
  locator: NCBI PubMed XML, author abstract, conditional growth on 2% glucose in lysine-prototroph
    YPH499 derivatives.
  snapshot_sha256: 342f24b113739acdb27c3947012a2f799f5dd6124b471734ced56188afcbcddf
  support: supports
  summary: Combined loss of YHM2, ODC1 and ODC2 caused a lysine growth defect, whereas
    the single yhm2 and double odc1 odc2 genotypes retained growth. Lysine rescued
    the triple mutant and 2-aminoadipate was partially effective.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: s288c-odc1
  kind: database
  reference: UniProtKB:Q03028
  locator: Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence
    and FUNCTION/SUBCELLULAR LOCATION.
  snapshot_sha256: e892f65eed92d690f0fc62e3fe4f4e14947103297e0fc227df4a55cc3a7e592b
  support: supports
  summary: ODC1 maps to YPL134C and the S288C reference protein is 310 residues.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: s288c-odc2
  kind: database
  reference: UniProtKB:Q99297
  locator: Reviewed full-length entry, proteinDescription, gene/locus, organism, sequence
    and FUNCTION/SUBCELLULAR LOCATION.
  snapshot_sha256: 50737edfac5b74ae8016befbf238894434810ac6355220c20e9b24ec0bc275d6
  support: supports
  summary: ODC2 maps to YOR222W and the S288C reference protein is 307 residues.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: transport-process
  kind: database
  reference: GO:1990551 https://www.ebi.ac.uk/QuickGO/term/GO:1990551
  locator: Original QuickGO definition and PMID:11013234 definition xref.
  snapshot_sha256: 86e3b2e97962f332df8968d8857f12e78b62b86f436abf9b727b8e0fe95544d3
  support: supports
  summary: The process term includes movement into or out of a mitochondrion. The
    term alone does not determine net flux.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: transport-function
  kind: database
  reference: GO:0005310 https://www.ebi.ac.uk/QuickGO/term/GO:0005310
  locator: Original QuickGO name, definition and term status.
  snapshot_sha256: 946d81ea4192e8f34aa840cfbb8066d0524582ba2244309ce1dfe8115fcb78cc
  support: supports
  summary: Dicarboxylic acid transmembrane transporter activity specifies movement
    across a membrane. Vesicle measurements identify the particular substrates in
    this record.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Eight additional edges distinguish the two measured Odc exchange activities
    and their native mitochondrial location. A lysine-prototroph genetic comparison
    supports a conditional role for mitochondrial 2-oxoadipate transport. The full
    intercompartmental route is incomplete.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - odc-reconstitution
  - odc-compartment
  - yeast-growth-rescue
  - s288c-odc1
  - s288c-odc2
  - transport-process
  - transport-function
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Separate recombinant carriers support both substrate and kinetic assignments.
    Native mitochondrial fractions support their location. Controls with the double
    mutant, purified tagged proteins and absence of internal counter-substrate address
    distinct questions. The 2017 genetic study ties the carrier set to lysine biosynthesis
    under its reported glucose conditions. The source is the archived publisher edition
    of the original Palmieri paper, including the transport, fractionation and competition
    tables. The Scarcia author abstract supports only the reported genotypes and growth
    rescues. The 2001 YPH499 lys2-801 host and 2017 lysine-prototroph derivatives
    are distinct. S288C reference proteins and the recombinant assayed sequences have
    separate scope.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - odc-reconstitution
  - odc-compartment
  - yeast-growth-rescue
  - s288c-odc1
  - s288c-odc2
  - transport-process
  - transport-function
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Narrow the compartment-transport finding to native flux assignment and
    the unresolved homocitrate and saccharopine transfers. Purified carrier capacity
    for oxoadipate exchange is supported directly, with separate pathway-level genetic
    evidence.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - native
  - odc-reconstitution
  - odc-compartment
  - yeast-growth-rescue
  - s288c-odc1
  - s288c-odc2
  - transport-process
  - transport-function
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - projection
findings:
- finding_id: compartment-transport-gaps
  issue_key: lysine-yeast-20261213-compartment-transport
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Oxoadipate exchange capacity is established, while native flux and other
    compartment crossings remain open
  description: Odc1p and Odc2p support counter-exchange of internal 2-oxoadipate for
    external 2-oxoglutarate in reconstituted vesicles. A triple-deletion growth phenotype
    supports a contribution to lysine biosynthesis in yeast. Individual native counter-substrates,
    relative fluxes, homocitrate synthesis and transfer, and saccharopine passage
    remain unresolved.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - odc-reconstitution
  - odc-compartment
  - yeast-growth-rescue
  - s288c-odc1
  - s288c-odc2
  - transport-process
  - transport-function
  - predecessor
  normalization_reason: The vesicle experiment identifies the exchanged substrate
    pair, and the genetics constrain lysine-pathway involvement. Neither resolves
    the native net flux nor supplies missing homocitrate or saccharopine transport
    mechanisms.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T172753Z-lysine-yeast-causal-graph
    finding_id: compartment-transport-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-lysine-primary-followup
    finding_id: compartment-transport-gaps
actions:
- action_id: resolve-compartment-transfers
  description: Seek compartment-resolved yeast flux measurements for the Odc carriers
    and their physiological counter-substrates, homocitrate synthesis and transfer,
    and saccharopine access to Lys1. Preserve the measured liposome exchange and conditional
    knockout phenotype.
  finding_ids:
  - compartment-transport-gaps
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve tag, promoter, strain, assay direction and inferred annotation scope.
  - Support each new transfer with an inspected primary or traceable structured assertion;
    shared chemical identity alone is insufficient.
  - Save supported changes through native history, run required gates, inspect generated
    projections and persist a successor scientific assessment.
limitations:
- Reconstituted transport measured labeled 2-oxoglutarate with the unlabelled partner
  inside. The data do not quantify individual native oxoadipate export rates.
- The 2017 experiment was inspected as an indexed author abstract. The 2001 study
  used a lys2-801 parent and did not directly test lysine synthesis by that strain.
- The experimentally amplified donor allele sequences were not reported. S288C accessions
  identify the orthologous reference proteins, and the His6 tags are explicit.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T011152Z-lysine-primary-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
