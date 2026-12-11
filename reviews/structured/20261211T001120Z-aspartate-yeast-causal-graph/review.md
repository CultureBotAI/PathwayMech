# Scientific self-review of yeast aspartate biosynthesis causal graph

- Review: 20261211T001120Z-aspartate-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T23:31:09Z
- Finished UTC: 2026-12-11T00:11:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four issued activities have 63 evidence-bearing edges, 22 balanced material roles, four exact memberships and two supported Pyc-to-Aat2 handoffs. Pyc catalysis and six regulatory edges retain the untagged experimental preparation; Aat evidence and biotinylation limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ce78eb1ddf4f214417ca97756e61d4cbfbc79fe6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_ASPBIO-PWY | data/pathways/aspartate-biosynthesis.yaml | maintained | aspartate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_ASPBIO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_ASPBIO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_ASPBIO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_ASPBIO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_ASPBIO-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_ASPBIO-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_ASPBIO-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_ASPBIO-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_ASPBIO-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx | passed | True | gomodel:YeastPathways_ASPBIO-PWY | All 63 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_ASPBIO-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_ASPBIO-PWY.

Four exact S288c source mappings preserve current 1178-residue Pyc1, 1180-residue Pyc2 and the distinct Aat references. Historical sequence variants, isolated biotin domains, His-tagged proteins and chimeras are not equated to the untagged enzymes or current native sequences. Pyc zinc and cytoplasmic locations remain reviewed annotations without attached experimental codes.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_ASPBIO-PWY.

All 34 original facts are accounted for: 33 assertions retained and prior Aat1-reaction cytosol fact11 exclusion preserved. Pyc forward chemistry and Aat reverse chemistry balance with 22 material roles. Exact shared oxaloacetate and native reaction ordering support two Pyc-to-Aat2 handoffs. No Pyc-to-mitochondrial Aat1 transport is inferred.

### Catalytic and regulatory evidence

evidence: supported. Targets: gomodel:YeastPathways_ASPBIO-PWY.

Untagged yeast-expressed Pyc preparations catalyze oxaloacetate formation in coupled assays. Acetyl-CoA and ammonium activation and aspartate inhibition are represented separately for both isoenzymes under the reported conditions. Double-deletion genetics supports the Pyc gene pair. Isolated-domain BirA coexpression and biotinylation experiments qualify biotin cofactor evidence without establishing native full-length occupancy. Aat purified activity, localization and nitrogen-starvation genetics retain their original preparation limits.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_ASPBIO-PWY.

Both Pyc and both Aat activities, 22 material roles, four exact memberships and two supported handoffs are represented. Two Pyc genetic and two Pyc catalytic edges, six Pyc regulatory edges and three Aat primary activity/genetic edges retain explicit construct and assay scope. Cofactor/location evidence limitations and the excluded Aat1 reaction compartment are preserved.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_ASPBIO-PWY.

The 2007 Table3 diagram labels conflict with prose; buffer concentration and His-tag construct wording are also ambiguous. No quantitative isoenzyme-specific Ka, physiological ammonium inhibition, tag/chimera mechanism, native tetramer occupancy or full-length biotin occupancy is inferred. The historical immunogold abstract does not resolve Pyc isoforms. PYC transcript responses do not establish direct enzyme regulation.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_ASPBIO-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original gomodel:YeastPathways_ASPBIO-PWY member; seven exact YeastCyc22.5 frames; Rhea142; ChEBI255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | All 34 original facts are accounted for: 33 assertions retained and prior Aat1-reaction cytosol fact11 exclusion preserved. Pyc forward chemistry and Aat reverse chemistry balance with 22 material roles. Exact shared oxaloacetate and native reaction ordering support two Pyc-to-Aat2 handoffs. No Pyc-to-mitochondrial Aat1 transport is inferred. |
| identity | UniProtKB:P11154,P32327,Q01802,P23542; exact SGD mappings and original native activities; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | Four exact S288c source mappings preserve current 1178-residue Pyc1, 1180-residue Pyc2 and the distinct Aat references. Historical sequence variants, isolated biotin domains, His-tagged proteins and chimeras are not equated to the untagged enzymes or current native sequences. Pyc zinc and cytoplasmic locations remain reviewed annotations without attached experimental codes. |
| primary | PMID:17478118; PMID:8554526; PMID:1921979; PMID:1859361; PMID:9288922; PMID:33397945; PMID:6811576; Jitrapakdee2007 complete original main text/tables/captions, original Figures3/4 and critical diagram labels; all nine Val1995 original scans; Stucka1991 abstract; reused Aat primary evidence with exact acquisition hashes and inspected scope. | supports | Untagged yeast-expressed Pyc preparations catalyze oxaloacetate formation in coupled assays. Acetyl-CoA and ammonium activation and aspartate inhibition are represented separately for both isoenzymes under the reported conditions. Double-deletion genetics supports the Pyc gene pair. Isolated-domain BirA coexpression and biotinylation experiments qualify biotin cofactor evidence without establishing native full-length occupancy. Aat purified activity, localization and nitrogen-starvation genetics retain their original preparation limits. |
| boundaries | PMID:17478118; PMID:8554526; PMID:1921979; PMID:1859361; PMID:9288922; PMID:33397945; PMID:6811576; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | The 2007 Table3 diagram labels conflict with prose; buffer concentration and His-tag construct wording are also ambiguous. No quantitative isoenzyme-specific Ka, physiological ammonium inhibition, tag/chimera mechanism, native tetramer occupancy or full-length biotin occupancy is inferred. The historical immunogold abstract does not resolve Pyc isoforms. PYC transcript responses do not establish direct enzyme regulation. |
| projection | data/pathways/aspartate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_ASPBIO-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 63 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/aspartate-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native facts carry integrated ECO:0000245/GO_REF:0000123 evidence, not independent assays.
- Pyc1/Pyc2 zinc and cytoplasmic locations retain reviewed annotations without attached experimental codes; the inspected historical immunogold abstract does not distinguish isoforms.
- Historical and engineered sequences are not assumed identical to current S288c.
- No direct Pyc-to-mitochondrial Aat1 transport, native biotin occupancy, Pyc physiological homotetramer occupancy, or specific high-salt ammonium inhibition inferred.
- The 2007 Table3 diagram labels disagree with prose; buffer concentration and tag-construct wording are also ambiguous. No isoenzyme-specific quantitative Ka is imported.
- The 1995 biotinylation experiments use isolated peptides expressed with E. coli BirA, not native full-length yeast occupancy.
- No direct regulation is inferred from PYC transcript abundance; tag/chimera mechanisms are not projected onto untagged reference enzymes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All six selected microbial records were held unchanged during the required full suite. Seven Rhea identities were added from independently inspected pinned ontology and matched to the balanced current Rhea source; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T001120Z-aspartate-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast aspartate biosynthesis causal graph
started_at: '2026-12-10T23:31:09Z'
finished_at: '2026-12-11T00:11:20Z'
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
summary: Four issued activities have 63 evidence-bearing edges, 22 balanced material
  roles, four exact memberships and two supported Pyc-to-Aat2 handoffs. Pyc catalysis
  and six regulatory edges retain the untagged experimental preparation; Aat evidence
  and biotinylation limits remain explicit.
source:
  git_revision: ce78eb1ddf4f214417ca97756e61d4cbfbc79fe6
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 2e0b98802cd9d9fc2f667538bc731e680309194ce64e6a11a2effdb27d1b9f5a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 265b6880f4bf44d70804f7ce929029b3fe80ad1e6d9d4be38ef58f196ff0af76
    role: context
  - path: data/pathways/aspartate-biosynthesis.yaml
    sha256: b691ef23673c1b84bffd21ec41b2c4c2998ab69c7381a39c35e41a7a27db1b20
    role: target
  - path: research/causal_graphs/2026-12-10/aspartate-yeast-sources.json
    sha256: f9370134b23ac447cae6f76914cefadeae34bf54671e453a9347a1bafc147a7e
    role: context
  - path: research/causal_graphs/2026-12-10/seventeenth-batch-authority-additions.json
    sha256: db5542267565740b59665b346be0dbf00c497cded203cd6949f9e7e20ecf7295
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_ASPBIO-PWY
  path: data/pathways/aspartate-biosynthesis.yaml
  label: aspartate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/aspartate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) ===========
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 63 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Original gomodel:YeastPathways_ASPBIO-PWY member; seven exact YeastCyc22.5
    frames; Rhea142; ChEBI255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: 'All 34 original facts are accounted for: 33 assertions retained and prior
    Aat1-reaction cytosol fact11 exclusion preserved. Pyc forward chemistry and Aat
    reverse chemistry balance with 22 material roles. Exact shared oxaloacetate and
    native reaction ordering support two Pyc-to-Aat2 handoffs. No Pyc-to-mitochondrial
    Aat1 transport is inferred.'
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P11154,P32327,Q01802,P23542; exact SGD mappings and original
    native activities
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: Four exact S288c source mappings preserve current 1178-residue Pyc1, 1180-residue
    Pyc2 and the distinct Aat references. Historical sequence variants, isolated biotin
    domains, His-tagged proteins and chimeras are not equated to the untagged enzymes
    or current native sequences. Pyc zinc and cytoplasmic locations remain reviewed
    annotations without attached experimental codes.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:17478118; PMID:8554526; PMID:1921979; PMID:1859361; PMID:9288922;
    PMID:33397945; PMID:6811576
  locator: Jitrapakdee2007 complete original main text/tables/captions, original Figures3/4
    and critical diagram labels; all nine Val1995 original scans; Stucka1991 abstract;
    reused Aat primary evidence with exact acquisition hashes and inspected scope.
  summary: Untagged yeast-expressed Pyc preparations catalyze oxaloacetate formation
    in coupled assays. Acetyl-CoA and ammonium activation and aspartate inhibition
    are represented separately for both isoenzymes under the reported conditions.
    Double-deletion genetics supports the Pyc gene pair. Isolated-domain BirA coexpression
    and biotinylation experiments qualify biotin cofactor evidence without establishing
    native full-length occupancy. Aat purified activity, localization and nitrogen-starvation
    genetics retain their original preparation limits.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:17478118; PMID:8554526; PMID:1921979; PMID:1859361; PMID:9288922;
    PMID:33397945; PMID:6811576; original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: The 2007 Table3 diagram labels conflict with prose; buffer concentration
    and His-tag construct wording are also ambiguous. No quantitative isoenzyme-specific
    Ka, physiological ammonium inhibition, tag/chimera mechanism, native tetramer
    occupancy or full-length biotin occupancy is inferred. The historical immunogold
    abstract does not resolve Pyc isoforms. PYC transcript responses do not establish
    direct enzyme regulation.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/aspartate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_ASPBIO-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 63 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/aspartate-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Four exact S288c source mappings preserve current 1178-residue Pyc1, 1180-residue
    Pyc2 and the distinct Aat references. Historical sequence variants, isolated biotin
    domains, His-tagged proteins and chimeras are not equated to the untagged enzymes
    or current native sequences. Pyc zinc and cytoplasmic locations remain reviewed
    annotations without attached experimental codes.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: Modern S288c references are separated from DM18 and W303-derived untagged
      Pyc expression, E. coli BirA coexpression of isolated domains, historical commercial
      yeast Aat2, BJ1991 localization and CEN.PK nitrogen-starvation deletion experiments.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All 34 original facts are accounted for: 33 assertions retained and prior
      Aat1-reaction cytosol fact11 exclusion preserved. Pyc forward chemistry and
      Aat reverse chemistry balance with 22 material roles. Exact shared oxaloacetate
      and native reaction ordering support two Pyc-to-Aat2 handoffs. No Pyc-to-mitochondrial
      Aat1 transport is inferred.'
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both Pyc and both Aat activities, 22 material roles, four exact memberships
      and two supported handoffs are represented. Two Pyc genetic and two Pyc catalytic
      edges, six Pyc regulatory edges and three Aat primary activity/genetic edges
      retain explicit construct and assay scope. Cofactor/location evidence limitations
      and the excluded Aat1 reaction compartment are preserved.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: 'All 34 original facts are accounted for: 33 assertions retained and prior
    Aat1-reaction cytosol fact11 exclusion preserved. Pyc forward chemistry and Aat
    reverse chemistry balance with 22 material roles. Exact shared oxaloacetate and
    native reaction ordering support two Pyc-to-Aat2 handoffs. No Pyc-to-mitochondrial
    Aat1 transport is inferred.'
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: Modern S288c references are separated from DM18 and W303-derived untagged
      Pyc expression, E. coli BirA coexpression of isolated domains, historical commercial
      yeast Aat2, BJ1991 localization and CEN.PK nitrogen-starvation deletion experiments.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All 34 original facts are accounted for: 33 assertions retained and prior
      Aat1-reaction cytosol fact11 exclusion preserved. Pyc forward chemistry and
      Aat reverse chemistry balance with 22 material roles. Exact shared oxaloacetate
      and native reaction ordering support two Pyc-to-Aat2 handoffs. No Pyc-to-mitochondrial
      Aat1 transport is inferred.'
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both Pyc and both Aat activities, 22 material roles, four exact memberships
      and two supported handoffs are represented. Two Pyc genetic and two Pyc catalytic
      edges, six Pyc regulatory edges and three Aat primary activity/genetic edges
      retain explicit construct and assay scope. Cofactor/location evidence limitations
      and the excluded Aat1 reaction compartment are preserved.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Untagged yeast-expressed Pyc preparations catalyze oxaloacetate formation
    in coupled assays. Acetyl-CoA and ammonium activation and aspartate inhibition
    are represented separately for both isoenzymes under the reported conditions.
    Double-deletion genetics supports the Pyc gene pair. Isolated-domain BirA coexpression
    and biotinylation experiments qualify biotin cofactor evidence without establishing
    native full-length occupancy. Aat purified activity, localization and nitrogen-starvation
    genetics retain their original preparation limits.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: Modern S288c references are separated from DM18 and W303-derived untagged
      Pyc expression, E. coli BirA coexpression of isolated domains, historical commercial
      yeast Aat2, BJ1991 localization and CEN.PK nitrogen-starvation deletion experiments.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All 34 original facts are accounted for: 33 assertions retained and prior
      Aat1-reaction cytosol fact11 exclusion preserved. Pyc forward chemistry and
      Aat reverse chemistry balance with 22 material roles. Exact shared oxaloacetate
      and native reaction ordering support two Pyc-to-Aat2 handoffs. No Pyc-to-mitochondrial
      Aat1 transport is inferred.'
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both Pyc and both Aat activities, 22 material roles, four exact memberships
      and two supported handoffs are represented. Two Pyc genetic and two Pyc catalytic
      edges, six Pyc regulatory edges and three Aat primary activity/genetic edges
      retain explicit construct and assay scope. Cofactor/location evidence limitations
      and the excluded Aat1 reaction compartment are preserved.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Both Pyc and both Aat activities, 22 material roles, four exact memberships
    and two supported handoffs are represented. Two Pyc genetic and two Pyc catalytic
    edges, six Pyc regulatory edges and three Aat primary activity/genetic edges retain
    explicit construct and assay scope. Cofactor/location evidence limitations and
    the excluded Aat1 reaction compartment are preserved.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Modern S288c references are separated from DM18 and W303-derived untagged
      Pyc expression, E. coli BirA coexpression of isolated domains, historical commercial
      yeast Aat2, BJ1991 localization and CEN.PK nitrogen-starvation deletion experiments.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All 34 original facts are accounted for: 33 assertions retained and prior
      Aat1-reaction cytosol fact11 exclusion preserved. Pyc forward chemistry and
      Aat reverse chemistry balance with 22 material roles. Exact shared oxaloacetate
      and native reaction ordering support two Pyc-to-Aat2 handoffs. No Pyc-to-mitochondrial
      Aat1 transport is inferred.'
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both Pyc and both Aat activities, 22 material roles, four exact memberships
      and two supported handoffs are represented. Two Pyc genetic and two Pyc catalytic
      edges, six Pyc regulatory edges and three Aat primary activity/genetic edges
      retain explicit construct and assay scope. Cofactor/location evidence limitations
      and the excluded Aat1 reaction compartment are preserved.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: The 2007 Table3 diagram labels conflict with prose; buffer concentration
    and His-tag construct wording are also ambiguous. No quantitative isoenzyme-specific
    Ka, physiological ammonium inhibition, tag/chimera mechanism, native tetramer
    occupancy or full-length biotin occupancy is inferred. The historical immunogold
    abstract does not resolve Pyc isoforms. PYC transcript responses do not establish
    direct enzyme regulation.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: Modern S288c references are separated from DM18 and W303-derived untagged
      Pyc expression, E. coli BirA coexpression of isolated domains, historical commercial
      yeast Aat2, BJ1991 localization and CEN.PK nitrogen-starvation deletion experiments.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All 34 original facts are accounted for: 33 assertions retained and prior
      Aat1-reaction cytosol fact11 exclusion preserved. Pyc forward chemistry and
      Aat reverse chemistry balance with 22 material roles. Exact shared oxaloacetate
      and native reaction ordering support two Pyc-to-Aat2 handoffs. No Pyc-to-mitochondrial
      Aat1 transport is inferred.'
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both Pyc and both Aat activities, 22 material roles, four exact memberships
      and two supported handoffs are represented. Two Pyc genetic and two Pyc catalytic
      edges, six Pyc regulatory edges and three Aat primary activity/genetic edges
      retain explicit construct and assay scope. Cofactor/location evidence limitations
      and the excluded Aat1 reaction compartment are preserved.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_ASPBIO-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Native facts carry integrated ECO:0000245/GO_REF:0000123 evidence, not independent
  assays.
- Pyc1/Pyc2 zinc and cytoplasmic locations retain reviewed annotations without attached
  experimental codes; the inspected historical immunogold abstract does not distinguish
  isoforms.
- Historical and engineered sequences are not assumed identical to current S288c.
- No direct Pyc-to-mitochondrial Aat1 transport, native biotin occupancy, Pyc physiological
  homotetramer occupancy, or specific high-salt ammonium inhibition inferred.
- The 2007 Table3 diagram labels disagree with prose; buffer concentration and tag-construct
  wording are also ambiguous. No isoenzyme-specific quantitative Ka is imported.
- The 1995 biotinylation experiments use isolated peptides expressed with E. coli
  BirA, not native full-length yeast occupancy.
- No direct regulation is inferred from PYC transcript abundance; tag/chimera mechanisms
  are not projected onto untagged reference enzymes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All six selected microbial records were held unchanged during the required full
  suite. Seven Rhea identities were added from independently inspected pinned ontology
  and matched to the balanced current Rhea source; all previous authority terms and
  sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
