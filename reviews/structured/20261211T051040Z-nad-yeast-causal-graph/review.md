# Scientific self-review of yeast NAD biosynthesis causal graph

- Review: 20261211T051040Z-nad-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T03:45:31Z
- Finished UTC: 2026-12-11T05:10:40Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Five native activities have 51 evidence-bearing edges and twenty-eight balanced material roles. Quinolinate and diphosphate ionic forms and the Bna6 proton coefficient are corrected. Primary extract, recombinant Qns1 and localization evidence are scoped to exact preparations; Nma NaMN and cobalt limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4f87113d33a56757c2d422ef64d80597e66bd149.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5653 | data/pathways/nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml | maintained | NAD biosynthesis from 2-amino-3-carboxymuconate semialdehyde |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5653 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5653 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5653 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5653 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5653 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5653 | ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-5653 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5653 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5653 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch22/kgx | passed | True | gomodel:YeastPathways_PWY-5653 | All 51 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5653 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-5653.

Four reviewed S288c proteins map exactly to existing SGD nodes: Bna6 P43619, Nma1 Q06178, Nma2 P53204 and Qns1 P38795. Native baker-yeast Nma protein identification, W303-derived Bna6 extracts, SEY6210-derived His7-Qns1 in BL21, and chromosomal GFP fusions in W303AR5/YPH500 are separate experimental preparations. Nma1 and Nma2 are alternative enzymes, not complex subunits.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY-5653.

All 42 original GO-CAM facts and nine YeastCyc frames were inspected. Forty-one native facts remain represented, with the prior generic cytosolic Nma2 exclusion retained. Three unique Rhea families cover four enzyme activities, and native RXN-5721 is spontaneous. Twenty-eight material roles balance atoms and charge; Bna6 runs reverse to Rhea12733 and consumes two formal hydrons. Five process memberships and four OccursInRule location inferences retain their distinct meanings.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY-5653.

Panozzo2002 deletion/complementation and radiolabeled cell-extract assays support Bna6 function. Emanuelli1999 native peptides identify YLR328W and purified recombinant NMNAT shows divalent-cation preference; NaMN attribution combines older native-enzyme evidence with later identity. Bieganowski2003 purified His7-Qns1 and mutant/complementation assays distinguish glutaminase and synthetase functions. Anderson2002 Nma2-GFP and Suda2003 Qns1-GFP support nuclear enrichment and diffuse nuclear/cytosolic localization, respectively.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-5653.

The complete baseline and generated projection, all 42 native facts, nine frames, four full protein annotation projections, three Rhea families and spontaneous chemistry were inspected. All represented source roles are retained or explicitly normalized. New direct graph content is Qns1 catalysis and source-scoped protein location; unresolved Nma substrate/metal and atomistic evidence remains explicit.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY-5653.

Bna6 cell extracts are not purified enzyme, and phthalate is a structural analogue. The inspected Nma recombinant assays used NMN; Nma2 NaMN function remains curated inference. Nickel preference is not physiological specificity, and Nma2 cobalt Methods remain unavailable. Qns1 channel geometry is modeled and glutamine consumption can exceed NAD formation. Nma1-GFP was too weak to localize in 2002. The 2013 correction concerns Figure2A colony duplication, not Figure4 localization. Protein location and inferred activity compartment do not establish flux or transport.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5653.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-5653; original native source; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | All 42 original GO-CAM facts and nine YeastCyc frames were inspected. Forty-one native facts remain represented, with the prior generic cytosolic Nma2 exclusion retained. Three unique Rhea families cover four enzyme activities, and native RXN-5721 is spontaneous. Twenty-eight material roles balance atoms and charge; Bna6 runs reverse to Rhea12733 and consumes two formal hydrons. Five process memberships and four OccursInRule location inferences retain their distinct meanings. |
| identity | UniProtKB:P43619; UniProtKB:P53204; UniProtKB:Q06178; UniProtKB:P38795; Complete exact source objects and evidence annotations. | supports | Four reviewed S288c proteins map exactly to existing SGD nodes: Bna6 P43619, Nma1 Q06178, Nma2 P53204 and Qns1 P38795. Native baker-yeast Nma protein identification, W303-derived Bna6 extracts, SEY6210-derived His7-Qns1 in BL21, and chromosomal GFP fusions in W303AR5/YPH500 are separate experimental preparations. Nma1 and Nma2 are alternative enzymes, not complex subunits. |
| primary | DOI:10.1074/jbc.A113.111773; PMID:10428462; PMID:12771147; PMID:12597897; PMID:3013296; PMID:16954203; PMID:12062417; PMID:12898714; PMID:11884393; PMID:18321072; Emanuelli1999, Panozzo2002, Bieganowski2003, Anderson2002 and Suda2003 full scientific PDF text/tables/captions with decisive original figure/table pages inspected. The entire 2013 correction notice was read. Other cited papers were inspected at primary-abstract scope; all exact reading scopes are retained in source references and acquisition provenance. | supports | Panozzo2002 deletion/complementation and radiolabeled cell-extract assays support Bna6 function. Emanuelli1999 native peptides identify YLR328W and purified recombinant NMNAT shows divalent-cation preference; NaMN attribution combines older native-enzyme evidence with later identity. Bieganowski2003 purified His7-Qns1 and mutant/complementation assays distinguish glutaminase and synthetase functions. Anderson2002 Nma2-GFP and Suda2003 Qns1-GFP support nuclear enrichment and diffuse nuclear/cytosolic localization, respectively. |
| boundaries | DOI:10.1074/jbc.A113.111773; PMID:10428462; PMID:12771147; PMID:12597897; PMID:3013296; PMID:16954203; PMID:12062417; PMID:12898714; PMID:11884393; PMID:18321072; Emanuelli1999, Panozzo2002, Bieganowski2003, Anderson2002 and Suda2003 full scientific PDF text/tables/captions with decisive original figure/table pages inspected. The entire 2013 correction notice was read. Other cited papers were inspected at primary-abstract scope; all exact reading scopes are retained in source references and acquisition provenance. | supports | Bna6 cell extracts are not purified enzyme, and phthalate is a structural analogue. The inspected Nma recombinant assays used NMN; Nma2 NaMN function remains curated inference. Nickel preference is not physiological specificity, and Nma2 cobalt Methods remain unavailable. Qns1 channel geometry is modeled and glutamine consumption can exceed NAD formation. Nma1-GFP was too weak to localize in 2002. The 2013 correction concerns Figure2A colony duplication, not Figure4 localization. Protein location and inferred activity compartment do not establish flux or transport. |
| projection | data/pathways/nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml; pages/records/gomodel_YeastPathways_PWY-5653.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 51 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Nma1 NaMN attribution is composite native-enzyme/sequence evidence; Nma2 NaMN attribution remains curated inference rather than an inspected purified NaMN assay.
- Nma2 cobalt annotation lacks accessible full primary Methods; Nma1 nickel preference in NMN assay is not a physiological exclusivity claim.
- Bna6 deletion/complementation is cellular-extract evidence; phthalate-bound structure is not an actual substrate Michaelis complex.
- Qns1 channel geometry remains modeled and glutamine use can exceed net NAD formation.
- Fluorescence localization and OccursInRule assertions are not measured compartment-specific reaction flux; no transport is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite. Rhea43636 was added from an independent pinned ontology; Npt1 Rhea36163 differs only in display order of its first two substrates across versions. Sixty material roles balance, native coverage is retained with explicit ionic normalization, and Nma substrate/cation, Qns1 coupling, Pnc1 clearance and Sir2 reporter/structure limitations remain. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T051040Z-nad-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast NAD biosynthesis causal graph
started_at: '2026-12-11T03:45:31Z'
finished_at: '2026-12-11T05:10:40Z'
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
summary: Five native activities have 51 evidence-bearing edges and twenty-eight balanced
  material roles. Quinolinate and diphosphate ionic forms and the Bna6 proton coefficient
  are corrected. Primary extract, recombinant Qns1 and localization evidence are scoped
  to exact preparations; Nma NaMN and cobalt limits remain explicit.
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
  - path: data/pathways/nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml
    sha256: 77d9d516c3ef065acbf1425df89a101db1c2e8093c88c205edf78418c97f9b4a
    role: target
  - path: research/causal_graphs/2026-12-10/nad-yeast-sources.json
    sha256: 5f645f2e9b355e4e354169f20a2de825200bea89d376598d3cd2dc1e0313098c
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-first-batch-authority-additions.json
    sha256: 76d522eee1a278ecb841e178717f143f0c7cdc2a96566acb83749576790a65b1
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-5653
  path: data/pathways/nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml
  label: NAD biosynthesis from 2-amino-3-carboxymuconate semialdehyde
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5653
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch22/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch22/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 51 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5653
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-5653; original native source; Rhea142; ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: All 42 original GO-CAM facts and nine YeastCyc frames were inspected. Forty-one
    native facts remain represented, with the prior generic cytosolic Nma2 exclusion
    retained. Three unique Rhea families cover four enzyme activities, and native
    RXN-5721 is spontaneous. Twenty-eight material roles balance atoms and charge;
    Bna6 runs reverse to Rhea12733 and consumes two formal hydrons. Five process memberships
    and four OccursInRule location inferences retain their distinct meanings.
  accessed_at: '2026-12-11T05:10:40Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P43619; UniProtKB:P53204; UniProtKB:Q06178; UniProtKB:P38795
  locator: Complete exact source objects and evidence annotations.
  summary: 'Four reviewed S288c proteins map exactly to existing SGD nodes: Bna6 P43619,
    Nma1 Q06178, Nma2 P53204 and Qns1 P38795. Native baker-yeast Nma protein identification,
    W303-derived Bna6 extracts, SEY6210-derived His7-Qns1 in BL21, and chromosomal
    GFP fusions in W303AR5/YPH500 are separate experimental preparations. Nma1 and
    Nma2 are alternative enzymes, not complex subunits.'
  accessed_at: '2026-12-11T05:10:40Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: DOI:10.1074/jbc.A113.111773; PMID:10428462; PMID:12771147; PMID:12597897;
    PMID:3013296; PMID:16954203; PMID:12062417; PMID:12898714; PMID:11884393; PMID:18321072
  locator: Emanuelli1999, Panozzo2002, Bieganowski2003, Anderson2002 and Suda2003
    full scientific PDF text/tables/captions with decisive original figure/table pages
    inspected. The entire 2013 correction notice was read. Other cited papers were
    inspected at primary-abstract scope; all exact reading scopes are retained in
    source references and acquisition provenance.
  summary: Panozzo2002 deletion/complementation and radiolabeled cell-extract assays
    support Bna6 function. Emanuelli1999 native peptides identify YLR328W and purified
    recombinant NMNAT shows divalent-cation preference; NaMN attribution combines
    older native-enzyme evidence with later identity. Bieganowski2003 purified His7-Qns1
    and mutant/complementation assays distinguish glutaminase and synthetase functions.
    Anderson2002 Nma2-GFP and Suda2003 Qns1-GFP support nuclear enrichment and diffuse
    nuclear/cytosolic localization, respectively.
  accessed_at: '2026-12-11T05:10:40Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: DOI:10.1074/jbc.A113.111773; PMID:10428462; PMID:12771147; PMID:12597897;
    PMID:3013296; PMID:16954203; PMID:12062417; PMID:12898714; PMID:11884393; PMID:18321072
  locator: Emanuelli1999, Panozzo2002, Bieganowski2003, Anderson2002 and Suda2003
    full scientific PDF text/tables/captions with decisive original figure/table pages
    inspected. The entire 2013 correction notice was read. Other cited papers were
    inspected at primary-abstract scope; all exact reading scopes are retained in
    source references and acquisition provenance.
  summary: Bna6 cell extracts are not purified enzyme, and phthalate is a structural
    analogue. The inspected Nma recombinant assays used NMN; Nma2 NaMN function remains
    curated inference. Nickel preference is not physiological specificity, and Nma2
    cobalt Methods remain unavailable. Qns1 channel geometry is modeled and glutamine
    consumption can exceed NAD formation. Nma1-GFP was too weak to localize in 2002.
    The 2013 correction concerns Figure2A colony duplication, not Figure4 localization.
    Protein location and inferred activity compartment do not establish flux or transport.
  accessed_at: '2026-12-11T05:10:40Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml;
    pages/records/gomodel_YeastPathways_PWY-5653.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T05:10:40Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 51 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T05:10:40Z'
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
  summary: 'Four reviewed S288c proteins map exactly to existing SGD nodes: Bna6 P43619,
    Nma1 Q06178, Nma2 P53204 and Qns1 P38795. Native baker-yeast Nma protein identification,
    W303-derived Bna6 extracts, SEY6210-derived His7-Qns1 in BL21, and chromosomal
    GFP fusions in W303AR5/YPH500 are separate experimental preparations. Nma1 and
    Nma2 are alternative enzymes, not complex subunits.'
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 42 original GO-CAM facts and nine YeastCyc frames were inspected. Forty-one
    native facts remain represented, with the prior generic cytosolic Nma2 exclusion
    retained. Three unique Rhea families cover four enzyme activities, and native
    RXN-5721 is spontaneous. Twenty-eight material roles balance atoms and charge;
    Bna6 runs reverse to Rhea12733 and consumes two formal hydrons. Five process memberships
    and four OccursInRule location inferences retain their distinct meanings.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Panozzo2002 deletion/complementation and radiolabeled cell-extract assays
    support Bna6 function. Emanuelli1999 native peptides identify YLR328W and purified
    recombinant NMNAT shows divalent-cation preference; NaMN attribution combines
    older native-enzyme evidence with later identity. Bieganowski2003 purified His7-Qns1
    and mutant/complementation assays distinguish glutaminase and synthetase functions.
    Anderson2002 Nma2-GFP and Suda2003 Qns1-GFP support nuclear enrichment and diffuse
    nuclear/cytosolic localization, respectively.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: The complete baseline and generated projection, all 42 native facts, nine
    frames, four full protein annotation projections, three Rhea families and spontaneous
    chemistry were inspected. All represented source roles are retained or explicitly
    normalized. New direct graph content is Qns1 catalysis and source-scoped protein
    location; unresolved Nma substrate/metal and atomistic evidence remains explicit.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference nodes remain distinct from native baker-yeast preparations,
      W303/YPH500 genetic backgrounds and recombinant proteins expressed in E. coli;
      expression hosts are not pathway taxa.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 42 original GO-CAM facts and nine YeastCyc frames were inspected. Forty-one
      native facts remain represented, with the prior generic cytosolic Nma2 exclusion
      retained. Three unique Rhea families cover four enzyme activities, and native
      RXN-5721 is spontaneous. Twenty-eight material roles balance atoms and charge;
      Bna6 runs reverse to Rhea12733 and consumes two formal hydrons. Five process
      memberships and four OccursInRule location inferences retain their distinct
      meanings.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: The complete baseline and generated projection, all 42 native facts, nine
      frames, four full protein annotation projections, three Rhea families and spontaneous
      chemistry were inspected. All represented source roles are retained or explicitly
      normalized. New direct graph content is Qns1 catalysis and source-scoped protein
      location; unresolved Nma substrate/metal and atomistic evidence remains explicit.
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
  - gomodel:YeastPathways_PWY-5653
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Bna6 cell extracts are not purified enzyme, and phthalate is a structural
    analogue. The inspected Nma recombinant assays used NMN; Nma2 NaMN function remains
    curated inference. Nickel preference is not physiological specificity, and Nma2
    cobalt Methods remain unavailable. Qns1 channel geometry is modeled and glutamine
    consumption can exceed NAD formation. Nma1-GFP was too weak to localize in 2002.
    The 2013 correction concerns Figure2A colony duplication, not Figure4 localization.
    Protein location and inferred activity compartment do not establish flux or transport.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5653
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-5653
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Nma1 NaMN attribution is composite native-enzyme/sequence evidence; Nma2 NaMN attribution
  remains curated inference rather than an inspected purified NaMN assay.
- Nma2 cobalt annotation lacks accessible full primary Methods; Nma1 nickel preference
  in NMN assay is not a physiological exclusivity claim.
- Bna6 deletion/complementation is cellular-extract evidence; phthalate-bound structure
  is not an actual substrate Michaelis complex.
- Qns1 channel geometry remains modeled and glutamine use can exceed net NAD formation.
- Fluorescence localization and OccursInRule assertions are not measured compartment-specific
  reaction flux; no transport is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite.
  Rhea43636 was added from an independent pinned ontology; Npt1 Rhea36163 differs
  only in display order of its first two substrates across versions. Sixty material
  roles balance, native coverage is retained with explicit ionic normalization, and
  Nma substrate/cation, Qns1 coupling, Pnc1 clearance and Sir2 reporter/structure
  limitations remain. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
