# Scientific self-review of Saccharomyces cerevisiae xylose metabolism

- Review: 20261212T101442Z-xylose-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:47Z
- Finished UTC: 2026-12-12T10:14:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

20 evidence-scoped edges connect the two-step yeast xylose route with exact chemical roles and full primary catalytic evidence, while preserving construct, coenzyme and conditional utilization limits.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-8 | data/pathways/xylose-metabolism.yaml | maintained | xylose metabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-8 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-8 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-8 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-8 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-8 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-8 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-8 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-8 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-8 | All six original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch64/kgx | passed | True | gomodel:YeastPathways_PWY3O-8 | All 20 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-8 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-8.

Both original SGD-UniProt mappings remain. Reviewed S288c Xyl2 and Gre3 sequences are distinct from W303-1B Xyl2 clones and ATCC24858 Gre3 expressed in E. coli ER2566. The Gre3 intein tag is cleaved before assay; three synonymous coding changes, predicted initiating methionine and the Y49F variant retain explicit context.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-8.

Two activities and ten material roles balance independently against Rhea 142 and ChEBI 255. A new xylitol handoff connects NADPH-dependent xylose reduction to NAD-dependent xylitol oxidation. The NADH-dependent Gre3 comparison is not inserted as an unmodeled native reaction. No physical association, compulsory channeling or downstream utilization is inferred.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-8.

Complete 1999 Xyl2 and 2001 Gre3 papers support their distinct catalytic assays. Gre3 strongly prefers NADPH but has small measured NADH activity; Tyr49 importance does not directly prove an elementary proton-transfer event. The complete 2004 endogenous-pathway study supports conditional engineered xylose utilization, with almost negligible sole-xylose growth for the endogenous construct and limited anaerobic utilization. Total extract XDH induction is not attributed exclusively to XYL2 transcription.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-8.

All nineteen original edges, sixteen native GO-CAM facts and two protein mappings remain, with one exact material handoff added. Every material role and source annotation was checked. Full primary Methods, all selected figures and construct contexts qualify the two-step route without asserting wild-type S288c growth on xylose alone.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-8.

The 1999 paper has conflicting coenzyme kinetic constants between abstract and Results; neither set is adopted. Current UniProt mislabels the kinetic D-xylulose substrate as D-xylose. Xyl2 zinc and subunit annotations remain similarity-based. The 1995 native Gre3 report is abstract-only. The 2004 article was read as an explicitly derived article-only extraction from the official VTT author thesis; original parent bytes remain private.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-8.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-8; UniProtKB:P38715; UniProtKB:Q07993; RHEA:20433; RHEA:27445; PMID:10486580; PMID:11481678; PMID:7747971; PMID:15184173; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Two activities and ten material roles balance independently against Rhea 142 and ChEBI 255. A new xylitol handoff connects NADPH-dependent xylose reduction to NAD-dependent xylitol oxidation. The NADH-dependent Gre3 comparison is not inserted as an unmodeled native reaction. No physical association, compulsory channeling or downstream utilization is inferred. |
| identity | gomodel:YeastPathways_PWY3O-8; UniProtKB:P38715; UniProtKB:Q07993; RHEA:20433; RHEA:27445; PMID:10486580; PMID:11481678; PMID:7747971; PMID:15184173; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Both original SGD-UniProt mappings remain. Reviewed S288c Xyl2 and Gre3 sequences are distinct from W303-1B Xyl2 clones and ATCC24858 Gre3 expressed in E. coli ER2566. The Gre3 intein tag is cleaved before assay; three synonymous coding changes, predicted initiating methionine and the Y49F variant retain explicit context. |
| primary | gomodel:YeastPathways_PWY3O-8; UniProtKB:P38715; UniProtKB:Q07993; RHEA:20433; RHEA:27445; PMID:10486580; PMID:11481678; PMID:7747971; PMID:15184173; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete 1999 Xyl2 and 2001 Gre3 papers support their distinct catalytic assays. Gre3 strongly prefers NADPH but has small measured NADH activity; Tyr49 importance does not directly prove an elementary proton-transfer event. The complete 2004 endogenous-pathway study supports conditional engineered xylose utilization, with almost negligible sole-xylose growth for the endogenous construct and limited anaerobic utilization. Total extract XDH induction is not attributed exclusively to XYL2 transcription. |
| boundaries | gomodel:YeastPathways_PWY3O-8; UniProtKB:P38715; UniProtKB:Q07993; RHEA:20433; RHEA:27445; PMID:10486580; PMID:11481678; PMID:7747971; PMID:15184173; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 1999 paper has conflicting coenzyme kinetic constants between abstract and Results; neither set is adopted. Current UniProt mislabels the kinetic D-xylulose substrate as D-xylose. Xyl2 zinc and subunit annotations remain similarity-based. The 1995 native Gre3 report is abstract-only. The 2004 article was read as an explicitly derived article-only extraction from the official VTT author thesis; original parent bytes remain private. |
| projection | data/pathways/xylose-metabolism.yaml; pages/records/gomodel_YeastPathways_PWY3O-8.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 20 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/xylose-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1999 paper has conflicting coenzyme kinetic constants between abstract and Results; neither set is adopted. Current UniProt mislabels the kinetic D-xylulose substrate as D-xylose. Xyl2 zinc and subunit annotations remain similarity-based. The 1995 native Gre3 report is abstract-only. The 2004 article was read as an explicitly derived article-only extraction from the official VTT author thesis; original parent bytes remain private.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 54 edges include 27 material roles and four chemical handoffs. Six modeled activities balance independently with explicit ionic forms. All six protein mappings and all 45 native GO-CAM facts remain. Direct recombinant Gre3 and Xyl2 evidence is distinguished from conditional engineered utilization, native glucokinase coupled assays, historical kinase abstracts and transcription experiments. Original Hxk1/Hxk2 mannose kinetic Methods remain a needs-curation finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101442Z-xylose-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae xylose metabolism
started_at: '2026-12-12T09:27:47Z'
finished_at: '2026-12-12T10:14:42Z'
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
summary: 20 evidence-scoped edges connect the two-step yeast xylose route with exact
  chemical roles and full primary catalytic evidence, while preserving construct,
  coenzyme and conditional utilization limits.
source:
  git_revision: 360e3121917390698bf60c4e4e1f37e21735f9e1
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5c00b62b9c4690b73a3f4b678059fc6105e6735352a52ec39c830ecf843f8050
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: efb8f62fcb2576567c8aa38e05d65dab6e0617016e80d2993c00b4bcf6a3f2b2
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d24f3d52475ce70b2d1edcbc60e65b520cf4ff77c7bf0ed064cdaf1a61197359
    role: context
  - path: data/pathways/xylose-metabolism.yaml
    sha256: 6c1f076a9b7d96cb9417a5d40d20680e051a4bc17240c15db440bacc784755fa
    role: target
  - path: research/causal_graphs/2026-12-10/sixty-fourth-batch-authority-additions.json
    sha256: 2acfb45e7d4ca4ba0af62daa0d92f040a36c5c1d8f43713d47b8eba858b3df46
    role: context
  - path: research/causal_graphs/2026-12-10/xylose-yeast-sources.json
    sha256: 936a5d85f779180d2e64f4a7de1f4eb57b341b2bf9ae40812640a9b7f0ca2a72
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-8
  path: data/pathways/xylose-metabolism.yaml
  label: xylose metabolism
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/xylose-metabolism.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-8
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All six original mapping pairs preserved; all unrelated parsed export rows
    preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch64/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch64/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 20 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-8; UniProtKB:P38715; UniProtKB:Q07993; RHEA:20433;
    RHEA:27445; PMID:10486580; PMID:11481678; PMID:7747971; PMID:15184173
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Two activities and ten material roles balance independently against Rhea
    142 and ChEBI 255. A new xylitol handoff connects NADPH-dependent xylose reduction
    to NAD-dependent xylitol oxidation. The NADH-dependent Gre3 comparison is not
    inserted as an unmodeled native reaction. No physical association, compulsory
    channeling or downstream utilization is inferred.
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-8; UniProtKB:P38715; UniProtKB:Q07993; RHEA:20433;
    RHEA:27445; PMID:10486580; PMID:11481678; PMID:7747971; PMID:15184173
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Both original SGD-UniProt mappings remain. Reviewed S288c Xyl2 and Gre3
    sequences are distinct from W303-1B Xyl2 clones and ATCC24858 Gre3 expressed in
    E. coli ER2566. The Gre3 intein tag is cleaved before assay; three synonymous
    coding changes, predicted initiating methionine and the Y49F variant retain explicit
    context.
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-8; UniProtKB:P38715; UniProtKB:Q07993; RHEA:20433;
    RHEA:27445; PMID:10486580; PMID:11481678; PMID:7747971; PMID:15184173
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete 1999 Xyl2 and 2001 Gre3 papers support their distinct catalytic
    assays. Gre3 strongly prefers NADPH but has small measured NADH activity; Tyr49
    importance does not directly prove an elementary proton-transfer event. The complete
    2004 endogenous-pathway study supports conditional engineered xylose utilization,
    with almost negligible sole-xylose growth for the endogenous construct and limited
    anaerobic utilization. Total extract XDH induction is not attributed exclusively
    to XYL2 transcription.
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-8; UniProtKB:P38715; UniProtKB:Q07993; RHEA:20433;
    RHEA:27445; PMID:10486580; PMID:11481678; PMID:7747971; PMID:15184173
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 1999 paper has conflicting coenzyme kinetic constants between abstract
    and Results; neither set is adopted. Current UniProt mislabels the kinetic D-xylulose
    substrate as D-xylose. Xyl2 zinc and subunit annotations remain similarity-based.
    The 1995 native Gre3 report is abstract-only. The 2004 article was read as an
    explicitly derived article-only extraction from the official VTT author thesis;
    original parent bytes remain private.
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/xylose-metabolism.yaml; pages/records/gomodel_YeastPathways_PWY3O-8.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 20 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/xylose-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:14:42Z'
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
  summary: Both original SGD-UniProt mappings remain. Reviewed S288c Xyl2 and Gre3
    sequences are distinct from W303-1B Xyl2 clones and ATCC24858 Gre3 expressed in
    E. coli ER2566. The Gre3 intein tag is cleaved before assay; three synonymous
    coding changes, predicted initiating methionine and the Y49F variant retain explicit
    context.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Two activities and ten material roles balance independently against Rhea
    142 and ChEBI 255. A new xylitol handoff connects NADPH-dependent xylose reduction
    to NAD-dependent xylitol oxidation. The NADH-dependent Gre3 comparison is not
    inserted as an unmodeled native reaction. No physical association, compulsory
    channeling or downstream utilization is inferred.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete 1999 Xyl2 and 2001 Gre3 papers support their distinct catalytic
    assays. Gre3 strongly prefers NADPH but has small measured NADH activity; Tyr49
    importance does not directly prove an elementary proton-transfer event. The complete
    2004 endogenous-pathway study supports conditional engineered xylose utilization,
    with almost negligible sole-xylose growth for the endogenous construct and limited
    anaerobic utilization. Total extract XDH induction is not attributed exclusively
    to XYL2 transcription.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All nineteen original edges, sixteen native GO-CAM facts and two protein
    mappings remain, with one exact material handoff added. Every material role and
    source annotation was checked. Full primary Methods, all selected figures and
    construct contexts qualify the two-step route without asserting wild-type S288c
    growth on xylose alone.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Both original SGD-UniProt mappings remain. Reviewed S288c Xyl2 and Gre3
      sequences are distinct from W303-1B Xyl2 clones and ATCC24858 Gre3 expressed
      in E. coli ER2566. The Gre3 intein tag is cleaved before assay; three synonymous
      coding changes, predicted initiating methionine and the Y49F variant retain
      explicit context.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two activities and ten material roles balance independently against Rhea
      142 and ChEBI 255. A new xylitol handoff connects NADPH-dependent xylose reduction
      to NAD-dependent xylitol oxidation. The NADH-dependent Gre3 comparison is not
      inserted as an unmodeled native reaction. No physical association, compulsory
      channeling or downstream utilization is inferred.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All nineteen original edges, sixteen native GO-CAM facts and two protein
      mappings remain, with one exact material handoff added. Every material role
      and source annotation was checked. Full primary Methods, all selected figures
      and construct contexts qualify the two-step route without asserting wild-type
      S288c growth on xylose alone.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary full texts, inspected figures/scans, abstracts, original database
      assertions and inferred annotations retain their distinct scopes.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The 1999 paper has conflicting coenzyme kinetic constants between abstract
    and Results; neither set is adopted. Current UniProt mislabels the kinetic D-xylulose
    substrate as D-xylose. Xyl2 zinc and subunit annotations remain similarity-based.
    The 1995 native Gre3 report is abstract-only. The 2004 article was read as an
    explicitly derived article-only extraction from the official VTT author thesis;
    original parent bytes remain private.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 1999 paper has conflicting coenzyme kinetic constants between abstract and Results;
  neither set is adopted. Current UniProt mislabels the kinetic D-xylulose substrate
  as D-xylose. Xyl2 zinc and subunit annotations remain similarity-based. The 1995
  native Gre3 report is abstract-only. The 2004 article was read as an explicitly
  derived article-only extraction from the official VTT author thesis; original parent
  bytes remain private.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 54 edges include 27
  material roles and four chemical handoffs. Six modeled activities balance independently
  with explicit ionic forms. All six protein mappings and all 45 native GO-CAM facts
  remain. Direct recombinant Gre3 and Xyl2 evidence is distinguished from conditional
  engineered utilization, native glucokinase coupled assays, historical kinase abstracts
  and transcription experiments. Original Hxk1/Hxk2 mannose kinetic Methods remain
  a needs-curation finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
