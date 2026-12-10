# D-arabinose degradation II: corrected identity and supported metabolic handoff

- Review: 20261210T093546Z-darabinose-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T08:47:57Z
- Finished UTC: 2026-12-10T09:35:46Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two-reaction E. coli B module now has the correct MetaCyc identity, experimental support for its metabolic sequence, explicit pathway membership and native-Rhea stoichiometry. All maintained nodes and twelve edges were checked; no accession-resolved protein claim is made.

## Scope And Provenance

Complete current target record and generated graph, with source-to-record and record-to-source checks.

Selection: Exact frozen corpus target MetaCyc:DARABCAT-PWY; one of 285 records, no whole-corpus scientific verdict.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 316a301675473a6b2c83c0a9fbc0228e34017ba8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:DARABCAT-PWY | data/pathways/d-arabinose-degradation-i.yaml | maintained | D-arabinose degradation pathway in Escherichia coli B |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:DARABCAT-PWY | Repository-wide gate completed with exit 0; not a scientific truth test. |
| just check-identifiers | passed | True | MetaCyc:DARABCAT-PWY | Repository-wide gate completed with exit 0; not a scientific truth test. |
| just validate-history | passed | True | MetaCyc:DARABCAT-PWY | Repository-wide gate completed with exit 0; not a scientific truth test. |
| just check-pages | passed | True | MetaCyc:DARABCAT-PWY | Repository-wide gate completed with exit 0; not a scientific truth test. |
| just validate | passed | True | MetaCyc:DARABCAT-PWY | Repository-wide gate completed with exit 0; not a scientific truth test. |
| just test | passed | True | MetaCyc:DARABCAT-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2834.62s (0:47:14) =========== |
| just lint | passed | True | MetaCyc:DARABCAT-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:DARABCAT-PWY | Rendered all 285 pathway records. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/glycerol/kgx | passed | True | MetaCyc:DARABCAT-PWY | KGX export completed; inspected the updated handoff, evidence, reference metadata and membership. |
| git diff --check | passed | True | MetaCyc:DARABCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Exact pathway and organism scope

identity: supported. Targets: MetaCyc:DARABCAT-PWY.

Native DARABCAT-PWY denotes D-arabinose degradation II. The maintained label and description now agree; B/r experiment scope is explicit within E. coli B.

### Direction and stoichiometry

graph: supported. Targets: MetaCyc:DARABCAT-PWY.

All seven material edges match the native Rhea directed sides and unit coefficients. Catabolic orientation of isomerization does not assert irreversible chemistry.

### Activity classes and mechanistic strength

evidence: supported. Targets: MetaCyc:DARABCAT-PWY.

Both EC annotations match their Rhea families. Descriptions distinguish activity-class annotation from strain-specific protein identity; membership or deletion is not represented as direct protein catalysis.

### Metabolic handoff and pathway membership

graph: supported. Targets: MetaCyc:DARABCAT-PWY.

The two reactions share the observed D-ribulose intermediate. provides_input_for records this handoff; both explicit native pathway members have part_of edges. No physical channeling is asserted.

### Module boundary and optional biology

completeness: supported. Targets: MetaCyc:DARABCAT-PWY.

The two native reaction-list members are represented. Subsequent pentose-phosphate metabolism is outside this module. RXN-14806 appears only as upstream predecessor metadata, not a listed/layout reaction in the inspected snapshot, and was not promoted into module membership. No unsupported protein, cofactor or localization nodes are inferred.

### Generated graph and KGX evidence preservation

representation: supported. Targets: MetaCyc:DARABCAT-PWY.

Regenerated outputs preserve exact endpoints, all twelve edges, primary versus database evidence, and the corrected title.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| metacyc | https://pathway.yeastgenome.org/getxml?id=META:DARABCAT-PWY&amp;detail=full; Pathway common-name, reaction-list, reaction-layout, reaction-ordering and comment | supports | Exact native frame identifies degradation II, lists the isomerase and kinase reactions, and connects them through D-ribulose. Retrieved bytes match the pre-existing reference digest. |
| primary | PMID:4359656; DOI:10.1128/jb.117.2.920-923.1974; Original PMC285594 page images, pp. 920-923, especially Tables 1-3 and Fig. 2; URLs and hashes in darabinose-sources.json | supports | Read all four scanned pages. B/r enzyme-deficient derivatives and kinase product characterization support the D-ribulose 5-phosphate route; the kinase preparation came from derivative fa11. The pathway differs from the 1-phosphate route in D-arabinose-utilizing K-12 mutants. |
| rhea | research/pathway_additions/2026-10-15-next-264/source-evidence/chemistry/originals/rhea.rdf.gz; RHEA:13849-13852 and 17601-17604; complete side, contains1, participant, compound, accession, EC and seeAlso triples | supports | Native RDF supports all seven material edges at coefficient 1, both enzyme-class annotations and MetaCyc reaction cross-references. Original release properties identify release 142; references now bind this inspected gzip digest. Its decompressed digest matches the historical manifest despite that manifest having labeled it 139. Repeated RDF subjects were accumulated before checking complete sides. |
| authorities | data/identifier_authorities/sources.json; data/identifier_authorities/ontology.json; Exact maintained pathway, taxa, participant and reaction CURIEs | supports | Independent authority snapshots resolve the existing node identities; DARABCAT-PWY preferred title is degradation II. No new participant, reaction or taxon identifier was added. |
| projection | pages/records/MetaCyc_DARABCAT-PWY.html; pages/downloads/edges.tsv; Graph, component table, edge-010 through edge-012 and evidence tables; KGX row for RHEA:13850 to RHEA:17602 | supports | Generated page retains all twelve graph edges and the corrected title. KGX preserves the provides-input-for predicate, primary quotation, native assertion, exact source locators and reference metadata. |
| search | CBORG Valency and Tavily; web search; literature CLI; D-arabinose Escherichia coli B ribulokinase; Boulter 1974; Elsinghorst 1994 | context_only | Discovery identified primary studies and the I/II identity conflict; claims were checked against the primary scans and native MetaCyc/Rhea objects, not search snippets. Shared-catalog PDF get failed; selected source artifacts imported durably with Drive publication pending. |

## Limits And Additional Notes

- Agent self-review, not independent review or human scientific approval.
- The graph is supported at activity-class and biochemical-module resolution; accession-resolved protein instances, enzyme-specific cofactor requirements and compartment locations remain unasserted.
- Primary experimental scope includes E. coli B/r derivatives, explicitly described; no claim of universal enterobacterial operation is made.
- The study does not prove physical substrate channeling.
- Shared-library imports are durable locally; Drive publication attempts returned exit 2 and remain pending.
- This review covers one record; the other 284 frozen targets are outside this review, including the separately curated glycerol record.
- The stable historical YAML filename is retained after correcting the pathway label.
- Historical review bundles are immutable; this assessment does not resolve unrelated prior findings.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T093546Z-darabinose-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'D-arabinose degradation II: corrected identity and supported metabolic handoff'
started_at: '2026-12-10T08:47:57Z'
finished_at: '2026-12-10T09:35:46Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed this record; no independent
    reviewer or human scientific approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The two-reaction E. coli B module now has the correct MetaCyc identity, experimental
  support for its metabolic sequence, explicit pathway membership and native-Rhea
  stoichiometry. All maintained nodes and twelve edges were checked; no accession-resolved
  protein claim is made.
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
  - path: data/pathways/d-arabinose-degradation-i.yaml
    sha256: 46b7ba57cfdd33694013f6641e34d1437246b080811ee4d94fc968616c200186
    role: target
targets:
- target_id: MetaCyc:DARABCAT-PWY
  path: data/pathways/d-arabinose-degradation-i.yaml
  label: D-arabinose degradation pathway in Escherichia coli B
  kind: maintained
  ownership_note: Maintained pathway YAML; pages are regenerated from this record.
scope:
  description: Complete current target record and generated graph, with source-to-record
    and record-to-source checks.
  selection: Exact frozen corpus target MetaCyc:DARABCAT-PWY; one of 285 records,
    no whole-corpus scientific verdict.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:DARABCAT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  status: passed
  required: true
  summary: Repository-wide gate completed with exit 0; not a scientific truth test.
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  exit_code: 0
  target_ids:
  - MetaCyc:DARABCAT-PWY
- check_id: gate-2
  name: just check-identifiers
  status: passed
  required: true
  summary: Repository-wide gate completed with exit 0; not a scientific truth test.
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  exit_code: 0
  target_ids:
  - MetaCyc:DARABCAT-PWY
- check_id: gate-3
  name: just validate-history
  status: passed
  required: true
  summary: Repository-wide gate completed with exit 0; not a scientific truth test.
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  exit_code: 0
  target_ids:
  - MetaCyc:DARABCAT-PWY
- check_id: gate-4
  name: just check-pages
  status: passed
  required: true
  summary: Repository-wide gate completed with exit 0; not a scientific truth test.
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  exit_code: 0
  target_ids:
  - MetaCyc:DARABCAT-PWY
- check_id: gate-5
  name: just validate
  status: passed
  required: true
  summary: Repository-wide gate completed with exit 0; not a scientific truth test.
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  exit_code: 0
  target_ids:
  - MetaCyc:DARABCAT-PWY
- check_id: gate-6
  name: just test
  status: passed
  required: true
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2834.62s (0:47:14) ===========
  command: UV_CACHE_DIR=.temp/uv-cache just test
  exit_code: 0
  target_ids:
  - MetaCyc:DARABCAT-PWY
- check_id: gate-7
  name: just lint
  status: passed
  required: true
  summary: All checks passed.
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  exit_code: 0
  target_ids:
  - MetaCyc:DARABCAT-PWY
- check_id: gate-8
  name: just render-pages
  status: passed
  required: true
  summary: Rendered all 285 pathway records.
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  exit_code: 0
  target_ids:
  - MetaCyc:DARABCAT-PWY
- check_id: gate-9
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/glycerol/kgx
  status: passed
  required: true
  summary: KGX export completed; inspected the updated handoff, evidence, reference
    metadata and membership.
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/glycerol/kgx
  exit_code: 0
  target_ids:
  - MetaCyc:DARABCAT-PWY
- check_id: gate-10
  name: git diff --check
  status: passed
  required: true
  summary: No whitespace errors.
  command: git diff --check
  exit_code: 0
  target_ids:
  - MetaCyc:DARABCAT-PWY
evidence:
- evidence_id: metacyc
  kind: database
  reference: https://pathway.yeastgenome.org/getxml?id=META:DARABCAT-PWY&detail=full
  locator: Pathway common-name, reaction-list, reaction-layout, reaction-ordering
    and comment
  accessed_at: '2026-12-10T09:35:46Z'
  support: supports
  snapshot_sha256: 31141ce5e7b22affd71a8bd0e35245b223aa0dad6637420134609cd2d8ecd746
  summary: Exact native frame identifies degradation II, lists the isomerase and kinase
    reactions, and connects them through D-ribulose. Retrieved bytes match the pre-existing
    reference digest.
- evidence_id: primary
  kind: primary_source
  reference: PMID:4359656; DOI:10.1128/jb.117.2.920-923.1974
  locator: Original PMC285594 page images, pp. 920-923, especially Tables 1-3 and
    Fig. 2; URLs and hashes in darabinose-sources.json
  accessed_at: '2026-12-10T09:35:46Z'
  support: supports
  summary: Read all four scanned pages. B/r enzyme-deficient derivatives and kinase
    product characterization support the D-ribulose 5-phosphate route; the kinase
    preparation came from derivative fa11. The pathway differs from the 1-phosphate
    route in D-arabinose-utilizing K-12 mutants.
- evidence_id: rhea
  kind: database
  reference: research/pathway_additions/2026-10-15-next-264/source-evidence/chemistry/originals/rhea.rdf.gz
  locator: RHEA:13849-13852 and 17601-17604; complete side, contains1, participant,
    compound, accession, EC and seeAlso triples
  accessed_at: '2026-12-10T09:35:46Z'
  support: supports
  summary: Native RDF supports all seven material edges at coefficient 1, both enzyme-class
    annotations and MetaCyc reaction cross-references. Original release properties
    identify release 142; references now bind this inspected gzip digest. Its decompressed
    digest matches the historical manifest despite that manifest having labeled it
    139. Repeated RDF subjects were accumulated before checking complete sides.
- evidence_id: authorities
  kind: authority
  reference: data/identifier_authorities/sources.json; data/identifier_authorities/ontology.json
  locator: Exact maintained pathway, taxa, participant and reaction CURIEs
  accessed_at: '2026-12-10T09:35:46Z'
  support: supports
  summary: Independent authority snapshots resolve the existing node identities; DARABCAT-PWY
    preferred title is degradation II. No new participant, reaction or taxon identifier
    was added.
- evidence_id: projection
  kind: record_content
  reference: pages/records/MetaCyc_DARABCAT-PWY.html; pages/downloads/edges.tsv
  locator: Graph, component table, edge-010 through edge-012 and evidence tables;
    KGX row for RHEA:13850 to RHEA:17602
  accessed_at: '2026-12-10T09:35:46Z'
  support: supports
  summary: Generated page retains all twelve graph edges and the corrected title.
    KGX preserves the provides-input-for predicate, primary quotation, native assertion,
    exact source locators and reference metadata.
- evidence_id: search
  kind: search
  reference: CBORG Valency and Tavily; web search; literature CLI
  locator: D-arabinose Escherichia coli B ribulokinase; Boulter 1974; Elsinghorst
    1994
  accessed_at: '2026-12-10T09:35:46Z'
  support: context_only
  summary: Discovery identified primary studies and the I/II identity conflict; claims
    were checked against the primary scans and native MetaCyc/Rhea objects, not search
    snippets. Shared-catalog PDF get failed; selected source artifacts imported durably
    with Drive publication pending.
  search_scope: Record/prior-review/source searches included hidden and gitignored
    repository files. Catalog checked PMID4359656 and PMID7961494; only PMID4359656
    was used for new primary graph evidence.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact pathway and organism scope
  outcome: supported
  summary: Native DARABCAT-PWY denotes D-arabinose degradation II. The maintained
    label and description now agree; B/r experiment scope is explicit within E. coli
    B.
  target_ids:
  - MetaCyc:DARABCAT-PWY
  evidence_ids:
  - metacyc
  - primary
  - authorities
  dimensions:
  - name: assay_scope
    value: Escherichia coli B/r derivatives, including fa11 kinase preparation
    definition: Experimental organism and preparation scope of the inspected primary
      study; not universal enterobacterial activity.
    evidence_ids:
    - primary
  - name: catalyst_resolution
    value: EC activity classes
    definition: Catalytic annotation is not an accession-resolved protein identity
      or a demonstrated individual construct sequence.
    evidence_ids:
    - rhea
- assessment_id: materials
  area: graph
  topic: Direction and stoichiometry
  outcome: supported
  summary: All seven material edges match the native Rhea directed sides and unit
    coefficients. Catabolic orientation of isomerization does not assert irreversible
    chemistry.
  target_ids:
  - MetaCyc:DARABCAT-PWY
  evidence_ids:
  - rhea
  - primary
- assessment_id: enzymes
  area: evidence
  topic: Activity classes and mechanistic strength
  outcome: supported
  summary: Both EC annotations match their Rhea families. Descriptions distinguish
    activity-class annotation from strain-specific protein identity; membership or
    deletion is not represented as direct protein catalysis.
  target_ids:
  - MetaCyc:DARABCAT-PWY
  evidence_ids:
  - rhea
  - primary
- assessment_id: connectivity
  area: graph
  topic: Metabolic handoff and pathway membership
  outcome: supported
  summary: The two reactions share the observed D-ribulose intermediate. provides_input_for
    records this handoff; both explicit native pathway members have part_of edges.
    No physical channeling is asserted.
  target_ids:
  - MetaCyc:DARABCAT-PWY
  evidence_ids:
  - metacyc
  - primary
  - rhea
- assessment_id: boundary
  area: completeness
  topic: Module boundary and optional biology
  outcome: supported
  summary: The two native reaction-list members are represented. Subsequent pentose-phosphate
    metabolism is outside this module. RXN-14806 appears only as upstream predecessor
    metadata, not a listed/layout reaction in the inspected snapshot, and was not
    promoted into module membership. No unsupported protein, cofactor or localization
    nodes are inferred.
  target_ids:
  - MetaCyc:DARABCAT-PWY
  evidence_ids:
  - metacyc
  - primary
- assessment_id: output
  area: representation
  topic: Generated graph and KGX evidence preservation
  outcome: supported
  summary: Regenerated outputs preserve exact endpoints, all twelve edges, primary
    versus database evidence, and the corrected title.
  target_ids:
  - MetaCyc:DARABCAT-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent review or human scientific approval.
- The graph is supported at activity-class and biochemical-module resolution; accession-resolved
  protein instances, enzyme-specific cofactor requirements and compartment locations
  remain unasserted.
- Primary experimental scope includes E. coli B/r derivatives, explicitly described;
  no claim of universal enterobacterial operation is made.
- The study does not prove physical substrate channeling.
- Shared-library imports are durable locally; Drive publication attempts returned
  exit 2 and remain pending.
- This review covers one record; the other 284 frozen targets are outside this review,
  including the separately curated glycerol record.
notes:
- The stable historical YAML filename is retained after correcting the pathway label.
- Historical review bundles are immutable; this assessment does not resolve unrelated
  prior findings.
```
