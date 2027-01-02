# Glycerol degradation V: condition-specific physiological support and GldA identity

- Review: 20261210T093553Z-glycerol-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T08:48:01Z
- Finished UTC: 2026-12-10T09:35:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two-reaction microbial module has a primary-supported metabolic handoff, explicit strain and condition qualifiers, source-scoped GldA catalysis, complete native membership and verified unit stoichiometry.

## Scope And Provenance

Complete current record and generated graph, with source-to-record and record-to-source checks.

Selection: One frozen corpus target MetaCyc:GLYCEROLMETAB-PWY, no whole-corpus verdict.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 316a301675473a6b2c83c0a9fbc0228e34017ba8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GLYCEROLMETAB-PWY | data/pathways/glycerol-degradation-v.yaml | maintained | glycerol degradation V |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:GLYCEROLMETAB-PWY | Repository-wide gate completed with exit 0; not a scientific truth test. |
| just check-identifiers | passed | True | MetaCyc:GLYCEROLMETAB-PWY | Repository-wide gate completed with exit 0; not a scientific truth test. |
| just validate-history | passed | True | MetaCyc:GLYCEROLMETAB-PWY | Repository-wide gate completed with exit 0; not a scientific truth test. |
| just check-pages | passed | True | MetaCyc:GLYCEROLMETAB-PWY | Repository-wide gate completed with exit 0; not a scientific truth test. |
| just validate | passed | True | MetaCyc:GLYCEROLMETAB-PWY | Repository-wide gate completed with exit 0; not a scientific truth test. |
| just test | passed | True | MetaCyc:GLYCEROLMETAB-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2834.62s (0:47:14) =========== |
| just lint | passed | True | MetaCyc:GLYCEROLMETAB-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:GLYCEROLMETAB-PWY | Rendered all 285 pathway records; inspected the changed component and evidence projection. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/glycerol/kgx | passed | True | MetaCyc:GLYCEROLMETAB-PWY | Exported all records; inspected all 15 target edge identities and the handoff/protein evidence metadata. |
| git diff --check | passed | True | MetaCyc:GLYCEROLMETAB-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Pathway identity, strains and boundary

identity: supported. Targets: MetaCyc:GLYCEROLMETAB-PWY.

The native two-reaction module ends at DHAP. MG1655, K-12 and BW25113 provenance is explicit; downstream glycolysis, fermentation products and parallel glycerol routes are outside the represented module.

### Material balance and selected direction

graph: supported. Targets: MetaCyc:GLYCEROLMETAB-PWY.

All nine material edges have the native unit coefficients. NAD is a reaction cosubstrate, not an inferred bound cofactor. Catabolic GldA direction does not imply irreversible chemistry.

### Protein and activity-class resolution

evidence: supported. Targets: MetaCyc:GLYCEROLMETAB-PWY.

Reviewed K-12 GldA supplies an accession-resolved catalyst. The kinase remains an EC activity class; no individual DhaKLM subunit is assigned whole-complex catalysis.

### Metabolic dependency and evidence strength

graph: supported. Targets: MetaCyc:GLYCEROLMETAB-PWY.

Shared-intermediate chemistry, native ordering and primary activity/deletion studies support provides_input_for. Microaerobic contribution and anaerobic requirement are conditioned separately. No physical channeling is inferred.

### Native module coverage

completeness: supported. Targets: MetaCyc:GLYCEROLMETAB-PWY.

Both native reaction-list members have explicit part_of edges. No missing source-defined core reaction remains in this two-reaction module. Cofactor, compartment and subunit-resolution claims remain unasserted.

### Evidence and qualifiers in generated outputs

representation: supported. Targets: MetaCyc:GLYCEROLMETAB-PWY.

Generated node/edge projection and KGX preserve all15 edges and distinguish primary quotations from database assertions and their experimental taxa.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | https://pathway.yeastgenome.org/getxml?id=META:GLYCEROLMETAB-PWY&amp;detail=full; Pathway common-name, species, reaction-list, reaction-ordering, reaction-layout and comment | supports | Native module has exactly GLYCDEH-RXN and 2.7.1.121-RXN, connected by dihydroxyacetone. The biological comment warns that operation depends on context. |
| microaerobic | PMID:19189409; DOI:10.1002/bit.22246; Original author-hosted PDF, pp. 149-151 and 155-157; Fig. 1B, Table III and Fig. 6A | supports | Methods, diagram, activity assays and BW25113 deletions support a contributing GldA-DhaKLM route under microaerobic conditions. The paper explicitly rejects strict requirement under those conditions. Original figure and assay table were visually inspected. |
| anaerobic | PMID:34699695; DOI:10.1111/1751-7915.13938; PMC8719807; Results, Involvement of different glycerol dissimilation pathways depends on the mode of redox balancing; Fig. 4; Experimental procedures | supports | Full article specifies BW25113, anaerobic cultures and tryptone-supplemented medium. Disruption of either GldA or DhaKLM nearly abolishes glycerol consumption in the tested alkaline condition. These observations are qualified separately from the microaerobic study. |
| protein | UniProtKB:P0A9S5; /primaryAccession; /organism; /comments/1/reaction; /entryAudit | supports | Reviewed K-12 GldA entry 147 assigns the exact glycerol/NAD reaction, EC1.1.1.6 and Rhea13769. Cited biochemical papers are explicitly database evidence; their originals were not independently read. No BW25113 construct sequence identity is inferred. |
| chemistry | research/pathway_additions/2026-10-15-next-264/source-evidence/chemistry/originals/rhea.rdf.gz; Families 13769-13772 and 18381-18384; complete sides, contains1, compound/accession, EC and MetaCyc seeAlso triples; retained release properties | supports | All nine material edges, both activity classes, exact directions and native mappings match the original RDF. Release properties identify 142 (2026-09-02); the decompressed hash matches the historical source manifest despite its old release label. |
| identity | data/identifier_authorities/sources.json; data/identifier_authorities/ontology.json; Exact pathway, participant and reaction identifiers, including P0A9S5 and taxa83333/679895 | supports | Existing independent authorities resolve every maintained identifier and label. Original MG1655 annotation, K-12 protein identity and BW25113 experiment scope are distinguished. |
| projection | pages/records/MetaCyc_GLYCEROLMETAB-PWY.html; pages/downloads/edges.tsv; Whole baseline page plus regenerated component/evidence changes; KGX target edges001-015, especially012 and015 | supports | The page presents14 nodes and15 edges. KGX preserves exact endpoints, primary quotes versus structured assertions, assay taxa and reference metadata. |
| acquisition | CBORG Tavily and Valency; web search; literature CLI; GldA-DhaKLM primary studies; library lookups, acquisition and registration receipts in private staging | supports | Discovery was checked against primary methods/results and exact database objects. Selected originals imported durably with last Drive publication attempt pending; no shared availability is claimed. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- No accession-resolved DhaKLM complex or subunit stoichiometry, bound-cofactor requirement or localization claim is added.
- UniProt-referenced primary biochemical papers were not independently inspected; catalysis identity evidence remains explicitly a reviewed database assertion.
- BW25113 deletion and activity data are condition-specific and do not establish all construct sequences or universal pathway essentiality.
- Primary studies do not establish physical substrate channeling.
- Selected source imports are durable locally; last Drive publication attempts returned exit2 and remain pending.
- Only this record is assessed; the remaining corpus is outside this review.
- Historical reviews remain immutable. Source hashes and library receipts are summarized in research/causal_graphs/2026-12-10/glycerol-sources.json.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T093553Z-glycerol-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Glycerol degradation V: condition-specific physiological support and GldA
  identity'
started_at: '2026-12-10T08:48:01Z'
finished_at: '2026-12-10T09:35:53Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed this record; no independent
    or human scientific approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The two-reaction microbial module has a primary-supported metabolic handoff,
  explicit strain and condition qualifiers, source-scoped GldA catalysis, complete
  native membership and verified unit stoichiometry.
source:
  git_revision: 316a301675473a6b2c83c0a9fbc0228e34017ba8
  state: working_tree
  inputs:
  - path: data/identifier_authorities/ontology.json
    sha256: 560b3207c45a769a2b7f9997797d51dc3023b0d0b3ecb5ed0e0af381674a4520
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 3065caa74645fc57ffedef023ee29a8d153b3eca4cd0d4d489dbd0f9c52bcba6
    role: context
  - path: data/pathways/glycerol-degradation-v.yaml
    sha256: 9d4ead78b69df1bfdd6cfc93412b4ff578587a8e664fb6cccab5186237d29930
    role: target
targets:
- target_id: MetaCyc:GLYCEROLMETAB-PWY
  path: data/pathways/glycerol-degradation-v.yaml
  label: glycerol degradation V
  kind: maintained
  ownership_note: Maintained pathway YAML; generated pages and KGX derive from this
    file.
scope:
  description: Complete current record and generated graph, with source-to-record
    and record-to-source checks.
  selection: One frozen corpus target MetaCyc:GLYCEROLMETAB-PWY, no whole-corpus verdict.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  status: passed
  required: true
  summary: Repository-wide gate completed with exit 0; not a scientific truth test.
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  exit_code: 0
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
- check_id: gate-2
  name: just check-identifiers
  status: passed
  required: true
  summary: Repository-wide gate completed with exit 0; not a scientific truth test.
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  exit_code: 0
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
- check_id: gate-3
  name: just validate-history
  status: passed
  required: true
  summary: Repository-wide gate completed with exit 0; not a scientific truth test.
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  exit_code: 0
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
- check_id: gate-4
  name: just check-pages
  status: passed
  required: true
  summary: Repository-wide gate completed with exit 0; not a scientific truth test.
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  exit_code: 0
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
- check_id: gate-5
  name: just validate
  status: passed
  required: true
  summary: Repository-wide gate completed with exit 0; not a scientific truth test.
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  exit_code: 0
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
- check_id: gate-6
  name: just test
  status: passed
  required: true
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2834.62s (0:47:14) ===========
  command: UV_CACHE_DIR=.temp/uv-cache just test
  exit_code: 0
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
- check_id: gate-7
  name: just lint
  status: passed
  required: true
  summary: All checks passed.
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  exit_code: 0
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
- check_id: gate-8
  name: just render-pages
  status: passed
  required: true
  summary: Rendered all 285 pathway records; inspected the changed component and evidence
    projection.
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  exit_code: 0
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
- check_id: gate-9
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/glycerol/kgx
  status: passed
  required: true
  summary: Exported all records; inspected all 15 target edge identities and the handoff/protein
    evidence metadata.
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/glycerol/kgx
  exit_code: 0
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
- check_id: gate-10
  name: git diff --check
  status: passed
  required: true
  summary: No whitespace errors.
  command: git diff --check
  exit_code: 0
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
evidence:
- evidence_id: native
  kind: database
  reference: https://pathway.yeastgenome.org/getxml?id=META:GLYCEROLMETAB-PWY&detail=full
  locator: Pathway common-name, species, reaction-list, reaction-ordering, reaction-layout
    and comment
  accessed_at: '2026-12-10T09:35:53Z'
  support: supports
  summary: Native module has exactly GLYCDEH-RXN and 2.7.1.121-RXN, connected by dihydroxyacetone.
    The biological comment warns that operation depends on context.
  snapshot_sha256: 151d0a826a544e5c30a0e1252ff0a8d77fbdc8be3ca220332abc10665936037b
- evidence_id: microaerobic
  kind: primary_source
  reference: PMID:19189409; DOI:10.1002/bit.22246
  locator: Original author-hosted PDF, pp. 149-151 and 155-157; Fig. 1B, Table III
    and Fig. 6A
  accessed_at: '2026-12-10T09:35:53Z'
  support: supports
  summary: Methods, diagram, activity assays and BW25113 deletions support a contributing
    GldA-DhaKLM route under microaerobic conditions. The paper explicitly rejects
    strict requirement under those conditions. Original figure and assay table were
    visually inspected.
  snapshot_sha256: 9d880fe6fabdebb706aed7063892b494ef37c2ceb4688138a54c7d5cad97fe9f
- evidence_id: anaerobic
  kind: primary_source
  reference: PMID:34699695; DOI:10.1111/1751-7915.13938; PMC8719807
  locator: Results, Involvement of different glycerol dissimilation pathways depends
    on the mode of redox balancing; Fig. 4; Experimental procedures
  accessed_at: '2026-12-10T09:35:53Z'
  support: supports
  summary: Full article specifies BW25113, anaerobic cultures and tryptone-supplemented
    medium. Disruption of either GldA or DhaKLM nearly abolishes glycerol consumption
    in the tested alkaline condition. These observations are qualified separately
    from the microaerobic study.
- evidence_id: protein
  kind: database
  reference: UniProtKB:P0A9S5
  locator: /primaryAccession; /organism; /comments/1/reaction; /entryAudit
  accessed_at: '2026-12-10T09:35:53Z'
  support: supports
  summary: Reviewed K-12 GldA entry 147 assigns the exact glycerol/NAD reaction, EC1.1.1.6
    and Rhea13769. Cited biochemical papers are explicitly database evidence; their
    originals were not independently read. No BW25113 construct sequence identity
    is inferred.
  snapshot_sha256: cb2bea8dbe12d5d52e8c669e640b4b5dc92d1dba0e38a9e20678e500c27c456c
- evidence_id: chemistry
  kind: database
  reference: research/pathway_additions/2026-10-15-next-264/source-evidence/chemistry/originals/rhea.rdf.gz
  locator: Families 13769-13772 and 18381-18384; complete sides, contains1, compound/accession,
    EC and MetaCyc seeAlso triples; retained release properties
  accessed_at: '2026-12-10T09:35:53Z'
  support: supports
  summary: All nine material edges, both activity classes, exact directions and native
    mappings match the original RDF. Release properties identify 142 (2026-09-02);
    the decompressed hash matches the historical source manifest despite its old release
    label.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
- evidence_id: identity
  kind: authority
  reference: data/identifier_authorities/sources.json; data/identifier_authorities/ontology.json
  locator: Exact pathway, participant and reaction identifiers, including P0A9S5 and
    taxa83333/679895
  accessed_at: '2026-12-10T09:35:53Z'
  support: supports
  summary: Existing independent authorities resolve every maintained identifier and
    label. Original MG1655 annotation, K-12 protein identity and BW25113 experiment
    scope are distinguished.
- evidence_id: projection
  kind: record_content
  reference: pages/records/MetaCyc_GLYCEROLMETAB-PWY.html; pages/downloads/edges.tsv
  locator: Whole baseline page plus regenerated component/evidence changes; KGX target
    edges001-015, especially012 and015
  accessed_at: '2026-12-10T09:35:53Z'
  support: supports
  summary: The page presents14 nodes and15 edges. KGX preserves exact endpoints, primary
    quotes versus structured assertions, assay taxa and reference metadata.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily and Valency; web search; literature CLI
  locator: GldA-DhaKLM primary studies; library lookups, acquisition and registration
    receipts in private staging
  accessed_at: '2026-12-10T09:35:53Z'
  support: supports
  summary: Discovery was checked against primary methods/results and exact database
    objects. Selected originals imported durably with last Drive publication attempt
    pending; no shared availability is claimed.
  search_scope: Native record and context searches included hidden and ignored files
    when establishing absence; acquisition was restricted to this microbial mechanism.
assessments:
- assessment_id: scope
  area: identity
  topic: Pathway identity, strains and boundary
  outcome: supported
  summary: The native two-reaction module ends at DHAP. MG1655, K-12 and BW25113 provenance
    is explicit; downstream glycolysis, fermentation products and parallel glycerol
    routes are outside the represented module.
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
  evidence_ids:
  - native
  - microaerobic
  - anaerobic
  - identity
  dimensions:
  - name: assay_scope
    value: Escherichia coli BW25113; separate microaerobic and anaerobic experiments
    definition: Strain and redox conditions of primary physiological evidence, distinct
      from MG1655 native annotation and K-12 protein identity.
    evidence_ids:
    - microaerobic
    - anaerobic
  - name: protein_evidence_tier
    value: Reviewed UniProt K-12 catalytic annotation; primary biochemical citations
      not independently read
    definition: Evidence supporting accession-resolved GldA, without treating a database
      citation as an inspected experiment.
    evidence_ids:
    - protein
- assessment_id: stoichiometry
  area: graph
  topic: Material balance and selected direction
  outcome: supported
  summary: All nine material edges have the native unit coefficients. NAD is a reaction
    cosubstrate, not an inferred bound cofactor. Catabolic GldA direction does not
    imply irreversible chemistry.
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
  evidence_ids:
  - chemistry
  - protein
- assessment_id: catalysts
  area: evidence
  topic: Protein and activity-class resolution
  outcome: supported
  summary: Reviewed K-12 GldA supplies an accession-resolved catalyst. The kinase
    remains an EC activity class; no individual DhaKLM subunit is assigned whole-complex
    catalysis.
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
  evidence_ids:
  - protein
  - chemistry
  - identity
- assessment_id: handoff
  area: graph
  topic: Metabolic dependency and evidence strength
  outcome: supported
  summary: Shared-intermediate chemistry, native ordering and primary activity/deletion
    studies support provides_input_for. Microaerobic contribution and anaerobic requirement
    are conditioned separately. No physical channeling is inferred.
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
  evidence_ids:
  - native
  - microaerobic
  - anaerobic
- assessment_id: membership
  area: completeness
  topic: Native module coverage
  outcome: supported
  summary: Both native reaction-list members have explicit part_of edges. No missing
    source-defined core reaction remains in this two-reaction module. Cofactor, compartment
    and subunit-resolution claims remain unasserted.
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
  evidence_ids:
  - native
  - chemistry
- assessment_id: exports
  area: representation
  topic: Evidence and qualifiers in generated outputs
  outcome: supported
  summary: Generated node/edge projection and KGX preserve all15 edges and distinguish
    primary quotations from database assertions and their experimental taxa.
  target_ids:
  - MetaCyc:GLYCEROLMETAB-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review; no independent or human approval.
- No accession-resolved DhaKLM complex or subunit stoichiometry, bound-cofactor requirement
  or localization claim is added.
- UniProt-referenced primary biochemical papers were not independently inspected;
  catalysis identity evidence remains explicitly a reviewed database assertion.
- BW25113 deletion and activity data are condition-specific and do not establish all
  construct sequences or universal pathway essentiality.
- Primary studies do not establish physical substrate channeling.
- Selected source imports are durable locally; last Drive publication attempts returned
  exit2 and remain pending.
- Only this record is assessed; the remaining corpus is outside this review.
notes:
- Historical reviews remain immutable. Source hashes and library receipts are summarized
  in research/causal_graphs/2026-12-10/glycerol-sources.json.
```
