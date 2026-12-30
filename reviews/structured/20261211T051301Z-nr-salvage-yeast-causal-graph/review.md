# Scientific self-review of yeast nicotinamide-riboside salvage causal graph

- Review: 20261211T051301Z-nr-salvage-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T03:45:42Z
- Finished UTC: 2026-12-11T05:13:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three native enzyme activities have 31 evidence-bearing edges and fifteen balanced material roles. Diphosphate protonation is corrected, and three preparation-scoped catalytic edges distinguish direct Nrk1 and Nma1 biochemistry from abstract-level Nma2 evidence. Alternative enzymes, metal preferences and localization remain explicitly scoped.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4f87113d33a56757c2d422ef64d80597e66bd149.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4106 | data/pathways/nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml | maintained | NAD salvage pathway IV (from nicotinamide riboside) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4106 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4106 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4106 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4106 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4106 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4106 | ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4106 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4106 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4106 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch23/kgx | passed | True | gomodel:YeastPathways_PWY3O-4106 | All 31 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4106 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-4106.

Reviewed S288c Nrk1 P53915, Nma1 Q06178 and Nma2 P53204 map exactly to existing SGD nodes. Yeast-derived His-tagged Nrk1 expressed in E. coli, untagged recombinant Nma1 in BL21(DE3), abstract-characterized Nma2 in BL21 and native-promoter Nma2-GFP in W303AR5-derived YDS1624 are separate experimental preparations. Nma1 and Nma2 are alternatives rather than an obligatory complex.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4106.

All 24 original GO-CAM facts and six YeastCyc frames were inspected. Twenty-three facts remain represented, with the prior generic cytosolic Nma2 activity exclusion retained. Rhea14018 supports NR phosphorylation and Rhea21361 supports both alternative NMN adenylylation activities; all fifteen roles balance atoms and charge with diphosphate(3-). Native IDs and assertions remain intact, with ionic normalization explained.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4106.

Bieganowski2004 His-tagged yeast Nrk1 HPLC assays and qns1/nrk1 genetic rescue support NR phosphorylation. The GST-library discovery preparation is distinct. Emanuelli1999 native peptide identification and recombinant NMNAT assays directly support Nma1 NMN-to-NAD activity and conditional divalent-metal preference. Emanuelli2003 primary abstract supports purified recombinant Nma2 NMNAT. Anderson2002 Nma2-GFP supports nuclear enrichment with diffuse extranuclear fluorescence.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-4106.

Both complete baseline projections, all native facts, six frames, three complete protein annotation projections and both full reaction families were read. All represented native roles remain mapped; three added catalysis relations have source-specific constructs and limitations. Acquisition provenance distinguishes exact reused source bytes and publication status; pending sources are not claimed remotely available.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-4106.

Nrk1 assay Mg2+ does not establish metal stoichiometry, physiological specificity or D39 chemistry. Human complementation and homolog annotation remain distinct from yeast measurements. Nma2 full Methods and cobalt comparison were inaccessible. Nma1 nickel preference is assay-specific. The 2002 Nma1-GFP signal was too weak to localize; later reviewed high-throughput annotations retain their own scope. The 2013 correction concerns Figure2A colony duplication, not Figure4 localization. Protein localization and OccursInRule inference do not establish compartment-specific flux.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4106.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-4106; original native source; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | All 24 original GO-CAM facts and six YeastCyc frames were inspected. Twenty-three facts remain represented, with the prior generic cytosolic Nma2 activity exclusion retained. Rhea14018 supports NR phosphorylation and Rhea21361 supports both alternative NMN adenylylation activities; all fifteen roles balance atoms and charge with diphosphate(3-). Native IDs and assertions remain intact, with ionic normalization explained. |
| identity | UniProtKB:Q06178; UniProtKB:P53204; UniProtKB:P53915; Complete exact source objects and evidence annotations. | supports | Reviewed S288c Nrk1 P53915, Nma1 Q06178 and Nma2 P53204 map exactly to existing SGD nodes. Yeast-derived His-tagged Nrk1 expressed in E. coli, untagged recombinant Nma1 in BL21(DE3), abstract-characterized Nma2 in BL21 and native-promoter Nma2-GFP in W303AR5-derived YDS1624 are separate experimental preparations. Nma1 and Nma2 are alternatives rather than an obligatory complex. |
| primary | DOI:10.1074/jbc.A113.111773; PMID:15137942; PMID:10428462; PMID:12597897; PMID:11884393; Bieganowski2004 complete scientific author-hosted PDF text, captions and Table1 read; original pages498 and500 visually inspected. Emanuelli1999 and Anderson2002 complete scientific original PDF content and decisive figures/tables read in batch22 and exact bytes reused. Complete original 2013 correction read. Emanuelli2003 primary abstract only. | supports | Bieganowski2004 His-tagged yeast Nrk1 HPLC assays and qns1/nrk1 genetic rescue support NR phosphorylation. The GST-library discovery preparation is distinct. Emanuelli1999 native peptide identification and recombinant NMNAT assays directly support Nma1 NMN-to-NAD activity and conditional divalent-metal preference. Emanuelli2003 primary abstract supports purified recombinant Nma2 NMNAT. Anderson2002 Nma2-GFP supports nuclear enrichment with diffuse extranuclear fluorescence. |
| boundaries | DOI:10.1074/jbc.A113.111773; PMID:15137942; PMID:10428462; PMID:12597897; PMID:11884393; Bieganowski2004 complete scientific author-hosted PDF text, captions and Table1 read; original pages498 and500 visually inspected. Emanuelli1999 and Anderson2002 complete scientific original PDF content and decisive figures/tables read in batch22 and exact bytes reused. Complete original 2013 correction read. Emanuelli2003 primary abstract only. | supports | Nrk1 assay Mg2+ does not establish metal stoichiometry, physiological specificity or D39 chemistry. Human complementation and homolog annotation remain distinct from yeast measurements. Nma2 full Methods and cobalt comparison were inaccessible. Nma1 nickel preference is assay-specific. The 2002 Nma1-GFP signal was too weak to localize; later reviewed high-throughput annotations retain their own scope. The 2013 correction concerns Figure2A colony duplication, not Figure4 localization. Protein localization and OccursInRule inference do not establish compartment-specific flux. |
| projection | data/pathways/nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml; pages/records/gomodel_YeastPathways_PWY3O-4106.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 31 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nr-salvage-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Nma2 primary evidence is abstract-only; cobalt comparison and complete construct/assay conditions are unavailable.
- Nrk1 assays supply Mg2+ but do not establish exact metal binding or atomic D39 mechanism; human homology does not substitute for yeast measurements.
- Native OccursInRule placements and fluorescence locations are not measured reaction flux; no transport or obligatory Nma1/Nma2 complex is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite. Three independent Rhea identities were added and all four families matched the current balanced source. Twenty-four material roles and all represented native facts remain accounted for. Direct Nrk1/Nma1 and abstract-level Nma2/Npy1 evidence retain preparation scope; Smn1 AMP function remains inferred, and a continuous periplasmic route is unestablished. Previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T051301Z-nr-salvage-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast nicotinamide-riboside salvage causal graph
started_at: '2026-12-11T03:45:42Z'
finished_at: '2026-12-11T05:13:01Z'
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
summary: Three native enzyme activities have 31 evidence-bearing edges and fifteen
  balanced material roles. Diphosphate protonation is corrected, and three preparation-scoped
  catalytic edges distinguish direct Nrk1 and Nma1 biochemistry from abstract-level
  Nma2 evidence. Alternative enzymes, metal preferences and localization remain explicitly
  scoped.
source:
  git_revision: 4f87113d33a56757c2d422ef64d80597e66bd149
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: d1ce64aa12ed4105e2f63b5bec8f23ae56171f0a3fdeb24dff69c12bd4671f60
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: cfc56fea9648e6541f762dd8d909899c9988f51324fddd8265e847eac27980cb
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 813989937d0f4485c3203562591fcfc64758f81567630510c7d2ac8361cc3916
    role: context
  - path: data/pathways/nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml
    sha256: f32d58462bb131a9a581addfd963e82c3b69870e48f01a3dbae530d0f92148d3
    role: target
  - path: research/causal_graphs/2026-12-10/nr-salvage-yeast-sources.json
    sha256: 285cdcf4177d8d7cdee3b9941c4b6f0722618db0393fae74dd9f62e1fbc0dd7d
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-third-batch-authority-additions.json
    sha256: b3359ae6411cdcb86804e611849a81d4886f86f2b488a9cc11665357a831aedb
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-4106
  path: data/pathways/nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml
  label: NAD salvage pathway IV (from nicotinamide riboside)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4106
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch23/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch23/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 31 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-4106; original native source; Rhea142; ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: All 24 original GO-CAM facts and six YeastCyc frames were inspected. Twenty-three
    facts remain represented, with the prior generic cytosolic Nma2 activity exclusion
    retained. Rhea14018 supports NR phosphorylation and Rhea21361 supports both alternative
    NMN adenylylation activities; all fifteen roles balance atoms and charge with
    diphosphate(3-). Native IDs and assertions remain intact, with ionic normalization
    explained.
  accessed_at: '2026-12-11T05:13:01Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:Q06178; UniProtKB:P53204; UniProtKB:P53915
  locator: Complete exact source objects and evidence annotations.
  summary: Reviewed S288c Nrk1 P53915, Nma1 Q06178 and Nma2 P53204 map exactly to
    existing SGD nodes. Yeast-derived His-tagged Nrk1 expressed in E. coli, untagged
    recombinant Nma1 in BL21(DE3), abstract-characterized Nma2 in BL21 and native-promoter
    Nma2-GFP in W303AR5-derived YDS1624 are separate experimental preparations. Nma1
    and Nma2 are alternatives rather than an obligatory complex.
  accessed_at: '2026-12-11T05:13:01Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: DOI:10.1074/jbc.A113.111773; PMID:15137942; PMID:10428462; PMID:12597897;
    PMID:11884393
  locator: Bieganowski2004 complete scientific author-hosted PDF text, captions and
    Table1 read; original pages498 and500 visually inspected. Emanuelli1999 and Anderson2002
    complete scientific original PDF content and decisive figures/tables read in batch22
    and exact bytes reused. Complete original 2013 correction read. Emanuelli2003
    primary abstract only.
  summary: Bieganowski2004 His-tagged yeast Nrk1 HPLC assays and qns1/nrk1 genetic
    rescue support NR phosphorylation. The GST-library discovery preparation is distinct.
    Emanuelli1999 native peptide identification and recombinant NMNAT assays directly
    support Nma1 NMN-to-NAD activity and conditional divalent-metal preference. Emanuelli2003
    primary abstract supports purified recombinant Nma2 NMNAT. Anderson2002 Nma2-GFP
    supports nuclear enrichment with diffuse extranuclear fluorescence.
  accessed_at: '2026-12-11T05:13:01Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: DOI:10.1074/jbc.A113.111773; PMID:15137942; PMID:10428462; PMID:12597897;
    PMID:11884393
  locator: Bieganowski2004 complete scientific author-hosted PDF text, captions and
    Table1 read; original pages498 and500 visually inspected. Emanuelli1999 and Anderson2002
    complete scientific original PDF content and decisive figures/tables read in batch22
    and exact bytes reused. Complete original 2013 correction read. Emanuelli2003
    primary abstract only.
  summary: Nrk1 assay Mg2+ does not establish metal stoichiometry, physiological specificity
    or D39 chemistry. Human complementation and homolog annotation remain distinct
    from yeast measurements. Nma2 full Methods and cobalt comparison were inaccessible.
    Nma1 nickel preference is assay-specific. The 2002 Nma1-GFP signal was too weak
    to localize; later reviewed high-throughput annotations retain their own scope.
    The 2013 correction concerns Figure2A colony duplication, not Figure4 localization.
    Protein localization and OccursInRule inference do not establish compartment-specific
    flux.
  accessed_at: '2026-12-11T05:13:01Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml;
    pages/records/gomodel_YeastPathways_PWY3O-4106.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T05:13:01Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 31 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nr-salvage-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T05:13:01Z'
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
  summary: Reviewed S288c Nrk1 P53915, Nma1 Q06178 and Nma2 P53204 map exactly to
    existing SGD nodes. Yeast-derived His-tagged Nrk1 expressed in E. coli, untagged
    recombinant Nma1 in BL21(DE3), abstract-characterized Nma2 in BL21 and native-promoter
    Nma2-GFP in W303AR5-derived YDS1624 are separate experimental preparations. Nma1
    and Nma2 are alternatives rather than an obligatory complex.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 24 original GO-CAM facts and six YeastCyc frames were inspected. Twenty-three
    facts remain represented, with the prior generic cytosolic Nma2 activity exclusion
    retained. Rhea14018 supports NR phosphorylation and Rhea21361 supports both alternative
    NMN adenylylation activities; all fifteen roles balance atoms and charge with
    diphosphate(3-). Native IDs and assertions remain intact, with ionic normalization
    explained.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Bieganowski2004 His-tagged yeast Nrk1 HPLC assays and qns1/nrk1 genetic
    rescue support NR phosphorylation. The GST-library discovery preparation is distinct.
    Emanuelli1999 native peptide identification and recombinant NMNAT assays directly
    support Nma1 NMN-to-NAD activity and conditional divalent-metal preference. Emanuelli2003
    primary abstract supports purified recombinant Nma2 NMNAT. Anderson2002 Nma2-GFP
    supports nuclear enrichment with diffuse extranuclear fluorescence.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Both complete baseline projections, all native facts, six frames, three
    complete protein annotation projections and both full reaction families were read.
    All represented native roles remain mapped; three added catalysis relations have
    source-specific constructs and limitations. Acquisition provenance distinguishes
    exact reused source bytes and publication status; pending sources are not claimed
    remotely available.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference sequences are distinguished from native baker yeast, BY165
      genetic backgrounds, W303AR5 GFP strains and E. coli expression hosts. Expression
      hosts and human complementation proteins are not new pathway taxa.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 24 original GO-CAM facts and six YeastCyc frames were inspected. Twenty-three
      facts remain represented, with the prior generic cytosolic Nma2 activity exclusion
      retained. Rhea14018 supports NR phosphorylation and Rhea21361 supports both
      alternative NMN adenylylation activities; all fifteen roles balance atoms and
      charge with diphosphate(3-). Native IDs and assertions remain intact, with ionic
      normalization explained.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both complete baseline projections, all native facts, six frames, three
      complete protein annotation projections and both full reaction families were
      read. All represented native roles remain mapped; three added catalysis relations
      have source-specific constructs and limitations. Acquisition provenance distinguishes
      exact reused source bytes and publication status; pending sources are not claimed
      remotely available.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated assertions, reviewed homology, primary genetics/biochemistry
      and proposed mechanisms remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Nrk1 assay Mg2+ does not establish metal stoichiometry, physiological specificity
    or D39 chemistry. Human complementation and homolog annotation remain distinct
    from yeast measurements. Nma2 full Methods and cobalt comparison were inaccessible.
    Nma1 nickel preference is assay-specific. The 2002 Nma1-GFP signal was too weak
    to localize; later reviewed high-throughput annotations retain their own scope.
    The 2013 correction concerns Figure2A colony duplication, not Figure4 localization.
    Protein localization and OccursInRule inference do not establish compartment-specific
    flux.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4106
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Nma2 primary evidence is abstract-only; cobalt comparison and complete construct/assay
  conditions are unavailable.
- Nrk1 assays supply Mg2+ but do not establish exact metal binding or atomic D39 mechanism;
  human homology does not substitute for yeast measurements.
- Native OccursInRule placements and fluorescence locations are not measured reaction
  flux; no transport or obligatory Nma1/Nma2 complex is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite.
  Three independent Rhea identities were added and all four families matched the current
  balanced source. Twenty-four material roles and all represented native facts remain
  accounted for. Direct Nrk1/Nma1 and abstract-level Nma2/Npy1 evidence retain preparation
  scope; Smn1 AMP function remains inferred, and a continuous periplasmic route is
  unestablished. Previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
