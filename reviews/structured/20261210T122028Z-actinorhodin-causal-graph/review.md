# Actinorhodin: terminal enzyme contributions with unresolved intermediates

- Review: 20261210T122028Z-actinorhodin-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T11:40:37Z
- Finished UTC: 2026-12-10T12:20:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The six-edge graph adds primary-supported ActVA3/ActVA4 contributions and separates authentic actinorhodin identification from gamma-actinorhodin measurements. Exact terminal reaction nodes remain evidence limited.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base beb8ed6432ecfbc931b13b23f33b9642799c037d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MIBiG:BGC0000194 | data/pathways/actinorhodin-biosynthetic-gene-cluster.yaml | maintained | actinorhodin biosynthetic gene cluster |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MIBiG:BGC0000194 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MIBiG:BGC0000194 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MIBiG:BGC0000194 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MIBiG:BGC0000194 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MIBiG:BGC0000194 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MIBiG:BGC0000194 | ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) =========== |
| just lint | passed | True | MIBiG:BGC0000194 | All checks passed. |
| just render-pages | passed | True | MIBiG:BGC0000194 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MIBiG:BGC0000194 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx | passed | True | MIBiG:BGC0000194 | All 6 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MIBiG:BGC0000194 | No whitespace errors. |

## Scientific And Domain Assessments

### Proteins and parent pigment

identity: supported. Targets: MIBiG:BGC0000194.

Exact terminal protein sequences and authentic parent product evidence are supported. Automatic alternative protein labels, gamma product and distinct structure depictions are not collapsed.

### Terminal enzyme contributions

evidence: supported. Targets: MIBiG:BGC0000194.

Construct-qualified enables edges reflect the observed preparations, mixtures and strain-specific genetics. Neither enzyme is assigned a complete unsupported net equation.

### Intermediate and full-reaction identity

graph: unknown. Targets: MIBiG:BGC0000194.

No balanced terminal reaction sequence is claimed: the available intermediate IDs differ in oxidation state or omit redox accounting, and exact supplementary construct details are unavailable.

### Native and generated agreement

representation: supported. Targets: MIBiG:BGC0000194.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| primary | PMID:36460615; DOI:10.1002/anie.202214400; Original seven-page Wiley PDF, Results/Discussion; original Fig2 and Fig5 visually inspected; SHA256 072bd6451d572bfc0a2d928b0aa9ef848baff900aad58dc91ec4e7db252fd7be | supports | Recombinant enzyme assays and M510 deletion/complementation establish distinct ActVA4 and ActVA3 contributions. The reduced dimer and spontaneous oxidation are distinguished; docking is not treated as observed hydride transfer. Supplement retrieval failed. |
| product | PMID:30690838; DOI:10.1002/anie.201814172; Licensed original seven-page Wiley PDF, pp4264/4266-4267; original Fig1, Fig3 and Fig4 visually checked; SHA256 0f10f66182e6f1563c3a2c5c08c5e8efa36ae638528d4e49348504cdfb231ca9 | supports | Total synthesis and comparison with natural A3(2) material support parent actinorhodin identity and configuration. This chemical synthesis is not an enzyme assay or an exact M145 experiment. |
| identity | NCBIProtein:CAC44191.1; NCBIProtein:CAC44192.1; MIBiG:BGC0000194; CHEBI:2448; Complete native GenBank CDS records, MIBiG4 entry and ChEBI255 chemistry; new protein original SHA256 7b8ab7b49c8c2af5d3274916041fceea3ccc91b95b160eeea642dce7149980b4 | supports | SCO5078/5079 sequence and locus identities are verified while canonical hypothetical-protein labels remain. MIBiG and ChEBI structure depictions are not asserted to be exact matches. Reduced CHEBI:81704 is not the oxidized substrate8. |
| scope | PMID:1527048; PMID:37989784; 1992 original PubMed abstract only; 2023 PMC10697411 Methods/Results text, no original figure/supplement visual inspection | supports | ActI contribution is retained at abstract-supported scope. The later M145 deletion assay measured gamma-actinorhodin and is contextual, not an exact parent-actinorhodin endpoint. |
| projection | data/pathways/actinorhodin-biosynthetic-gene-cluster.yaml; pages/records/MIBiG_BGC0000194.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 6 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/actinorhodin-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The detailed intermediate reaction sequence remains evidence-limited at the exact identifier and construct-method level.
- CHEBI:81704 denotes a reduced C16H16O7 precursor despite its DHK-OH label; it is not the oxidized substrate8 of the2023 study.
- KEGG:R06697 omits redox cosubstrates and is not imported as a balanced mechanistic equation.
- The2019 natural/synthetic comparison supports the ChEBI product depiction; exact equivalence to the distinct MIBiG depiction is not asserted.
- RDKit tautomer enumeration hit its transform limit; differing outputs do not establish non-equivalence.
- The2023 Baral deletion study measures gamma-actinorhodin and is not used as evidence for the parent product edge.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- The preceding full run failed two tests: construct-specific display nodes were omitted from a graph-test expectation, and ten source-mapping paths were stale. The expectation was corrected without weakening base-node coverage, SSSOM was regenerated, and all 85 focused tests passed. The complete combined suite recorded here subsequently passed.
- Shared authority inputs changed by exactly three independently verified Rhea additions for batch 4. Existing authority objects and all batch 3 native records remained unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T122028Z-actinorhodin-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Actinorhodin: terminal enzyme contributions with unresolved intermediates'
started_at: '2026-12-10T11:40:37Z'
finished_at: '2026-12-10T12:20:28Z'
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
summary: The six-edge graph adds primary-supported ActVA3/ActVA4 contributions and
  separates authentic actinorhodin identification from gamma-actinorhodin measurements.
  Exact terminal reaction nodes remain evidence limited.
source:
  git_revision: beb8ed6432ecfbc931b13b23f33b9642799c037d
  state: working_tree
  inputs:
  - path: data/identifier_authorities/ontology.json
    sha256: a727033eb385343e6ae65719ac60e02ac16e79b03674d43f8cfc29cbfb3a9a95
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: b6e88c50294e15419959d3399b682987c20c3e57a6a9f30e6fe43729264614da
    role: context
  - path: data/pathways/actinorhodin-biosynthetic-gene-cluster.yaml
    sha256: 7e0e3fb9ffdc8f782c103ccd8d65089b8d84db9ee012551655d5f818437e0ee5
    role: target
  - path: research/causal_graphs/2026-12-10/actinorhodin-sources.json
    sha256: 2a6e9d3551065acfb22068f9ba065343a7f2312b820d9dc415cb5691464353a1
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 0763413b2174e746c8a06800e20853f79502fc03ed61ace403696fc4f396ea75
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MIBiG:BGC0000194
  path: data/pathways/actinorhodin-biosynthetic-gene-cluster.yaml
  label: actinorhodin biosynthetic gene cluster
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/actinorhodin-biosynthetic-gene-cluster.yaml
    role: maintained scientific pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MIBiG:BGC0000194
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0000194
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0000194
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0000194
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0000194
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MIBiG:BGC0000194
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) ===========
  target_ids:
  - MIBiG:BGC0000194
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MIBiG:BGC0000194
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MIBiG:BGC0000194
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MIBiG:BGC0000194
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 6 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MIBiG:BGC0000194
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MIBiG:BGC0000194
evidence:
- evidence_id: primary
  kind: primary_source
  reference: PMID:36460615; DOI:10.1002/anie.202214400
  locator: Original seven-page Wiley PDF, Results/Discussion; original Fig2 and Fig5
    visually inspected; SHA256 072bd6451d572bfc0a2d928b0aa9ef848baff900aad58dc91ec4e7db252fd7be
  summary: Recombinant enzyme assays and M510 deletion/complementation establish distinct
    ActVA4 and ActVA3 contributions. The reduced dimer and spontaneous oxidation are
    distinguished; docking is not treated as observed hydride transfer. Supplement
    retrieval failed.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: product
  kind: primary_source
  reference: PMID:30690838; DOI:10.1002/anie.201814172
  locator: Licensed original seven-page Wiley PDF, pp4264/4266-4267; original Fig1,
    Fig3 and Fig4 visually checked; SHA256 0f10f66182e6f1563c3a2c5c08c5e8efa36ae638528d4e49348504cdfb231ca9
  summary: Total synthesis and comparison with natural A3(2) material support parent
    actinorhodin identity and configuration. This chemical synthesis is not an enzyme
    assay or an exact M145 experiment.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: NCBIProtein:CAC44191.1; NCBIProtein:CAC44192.1; MIBiG:BGC0000194; CHEBI:2448
  locator: Complete native GenBank CDS records, MIBiG4 entry and ChEBI255 chemistry;
    new protein original SHA256 7b8ab7b49c8c2af5d3274916041fceea3ccc91b95b160eeea642dce7149980b4
  summary: SCO5078/5079 sequence and locus identities are verified while canonical
    hypothetical-protein labels remain. MIBiG and ChEBI structure depictions are not
    asserted to be exact matches. Reduced CHEBI:81704 is not the oxidized substrate8.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: scope
  kind: primary_source
  reference: PMID:1527048; PMID:37989784
  locator: 1992 original PubMed abstract only; 2023 PMC10697411 Methods/Results text,
    no original figure/supplement visual inspection
  summary: ActI contribution is retained at abstract-supported scope. The later M145
    deletion assay measured gamma-actinorhodin and is contextual, not an exact parent-actinorhodin
    endpoint.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/actinorhodin-biosynthetic-gene-cluster.yaml; pages/records/MIBiG_BGC0000194.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 6 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/actinorhodin-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Proteins and parent pigment
  summary: Exact terminal protein sequences and authentic parent product evidence
    are supported. Automatic alternative protein labels, gamma product and distinct
    structure depictions are not collapsed.
  evidence_ids:
  - identity
  - product
  - scope
  outcome: supported
  target_ids:
  - MIBiG:BGC0000194
- assessment_id: causality
  area: evidence
  topic: Terminal enzyme contributions
  summary: Construct-qualified enables edges reflect the observed preparations, mixtures
    and strain-specific genetics. Neither enzyme is assigned a complete unsupported
    net equation.
  evidence_ids:
  - primary
  outcome: supported
  target_ids:
  - MIBiG:BGC0000194
- assessment_id: coverage
  area: graph
  topic: Intermediate and full-reaction identity
  summary: 'No balanced terminal reaction sequence is claimed: the available intermediate
    IDs differ in oxidation state or omit redox accounting, and exact supplementary
    construct details are unavailable.'
  evidence_ids:
  - primary
  - identity
  outcome: unknown
  target_ids:
  - MIBiG:BGC0000194
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MIBiG:BGC0000194
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The detailed intermediate reaction sequence remains evidence-limited at the exact
  identifier and construct-method level.
- CHEBI:81704 denotes a reduced C16H16O7 precursor despite its DHK-OH label; it is
  not the oxidized substrate8 of the2023 study.
- KEGG:R06697 omits redox cosubstrates and is not imported as a balanced mechanistic
  equation.
- The2019 natural/synthetic comparison supports the ChEBI product depiction; exact
  equivalence to the distinct MIBiG depiction is not asserted.
- RDKit tautomer enumeration hit its transform limit; differing outputs do not establish
  non-equivalence.
- The2023 Baral deletion study measures gamma-actinorhodin and is not used as evidence
  for the parent product edge.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- 'The preceding full run failed two tests: construct-specific display nodes were
  omitted from a graph-test expectation, and ten source-mapping paths were stale.
  The expectation was corrected without weakening base-node coverage, SSSOM was regenerated,
  and all 85 focused tests passed. The complete combined suite recorded here subsequently
  passed.'
- Shared authority inputs changed by exactly three independently verified Rhea additions
  for batch 4. Existing authority objects and all batch 3 native records remained
  unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
