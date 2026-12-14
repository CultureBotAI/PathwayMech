# Scientific self-review of Saccharomyces cerevisiae xylose metabolism

- Review: 20261214T120535Z-xylose-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Retain 20 edges and correct seven primary-evidence representations on three edges. Construct-specific Xyl2/Gre3 catalysis and the exact xylitol connection remain supported within their original assay contexts.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-8 | data/pathways/xylose-metabolism.yaml | maintained | xylose metabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-8 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-8 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | gomodel:YeastPathways_PWY3O-8 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-8 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-8 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-8 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-8 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-8 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-8 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-8 | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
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

The final maintained page and KGX export preserve all 20 target edges, all 10 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Scoped follow-up evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-8.

Seven evidence representations on three edges were checked against original PMID:10486580 pages 1–3, original PMID:11481678 pages 2–7, selected PMID:15184173 reproduced-article pages 1–5 and the complete PMID:7747971 abstract. Existing construct, coenzyme-constant and substrate-label limits remain unchanged.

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
| projection | data/pathways/xylose-metabolism.yaml; pages/records/gomodel_YeastPathways_PWY3O-8.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 20 target edges, all 10 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/xylose-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | .temp/causal-graphs-2026-12-10/xylose-evidence-format-followup/draft.yaml; .temp/causal-graphs-2026-12-10/xylose-evidence-format-followup/reading-receipt.json; SHA256 305d0b48d13e7adf60d4782f285db970060d257f4fb856eebd624ab24285fe71 | supports | Seven evidence representations on three edges were checked against original PMID:10486580 pages 1–3, original PMID:11481678 pages 2–7, selected PMID:15184173 reproduced-article pages 1–5 and the complete PMID:7747971 abstract. Existing construct, coenzyme-constant and substrate-label limits remain unchanged. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1999 paper has conflicting coenzyme kinetic constants between abstract and Results; neither set is adopted. Current UniProt mislabels the kinetic D-xylulose substrate as D-xylose. Xyl2 zinc and subunit annotations remain similarity-based. The 1995 native Gre3 report is abstract-only. The 2004 article was read as an explicitly derived article-only extraction from the official VTT author thesis; original parent bytes remain private.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Retain the coenzyme-constant discrepancy and the UniProt substrate-label limitation.
- Keep native 1995 Gre3 abstract evidence distinct from full 1999/2001 studies and the derived 2004 author-thesis article.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-xylose-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae xylose metabolism
started_at: '2026-12-14T12:04:25.183205Z'
finished_at: '2026-12-14T12:05:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Retain 20 edges and correct seven primary-evidence representations on three
  edges. Construct-specific Xyl2/Gre3 catalysis and the exact xylitol connection remain
  supported within their original assay contexts.
source:
  git_revision: 7db529a2124263baf50f773640415f8621ab223e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d84c3f3a3030d35762ab0cb318bcbec6b166019c6ccf47bcce96d533bfef5040
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/xylose-metabolism.yaml
    sha256: ea7a9088bf0f23271467222122335701de0dd059a99e5db616441f684fa3f631
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261212T101442Z-xylose-yeast-causal-graph/review.yaml
    sha256: 0ed1d3aad0777c4de60c6e71dea68a624e9e098d4df1a0fdc45b4b622edaf75f
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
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
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-8
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  summary: No whitespace errors.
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
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 20 target edges,
    all 10 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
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
- evidence_id: followup
  kind: record_content
  reference: .temp/causal-graphs-2026-12-10/xylose-evidence-format-followup/draft.yaml
  locator: .temp/causal-graphs-2026-12-10/xylose-evidence-format-followup/reading-receipt.json;
    SHA256 305d0b48d13e7adf60d4782f285db970060d257f4fb856eebd624ab24285fe71
  accessed_at: '2026-12-13T17:58:53.159907Z'
  support: supports
  summary: Seven evidence representations on three edges were checked against original
    PMID:10486580 pages 1–3, original PMID:11481678 pages 2–7, selected PMID:15184173
    reproduced-article pages 1–5 and the complete PMID:7747971 abstract. Existing
    construct, coenzyme-constant and substrate-label limits remain unchanged.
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
  summary: The final maintained page and KGX export preserve all 20 target edges,
    all 10 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Scoped follow-up evidence
  outcome: supported
  summary: Seven evidence representations on three edges were checked against original
    PMID:10486580 pages 1–3, original PMID:11481678 pages 2–7, selected PMID:15184173
    reproduced-article pages 1–5 and the complete PMID:7747971 abstract. Existing
    construct, coenzyme-constant and substrate-label limits remain unchanged.
  evidence_ids:
  - followup
  target_ids:
  - gomodel:YeastPathways_PWY3O-8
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T101442Z-xylose-yeast-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- Retain the coenzyme-constant discrepancy and the UniProt substrate-label limitation.
- Keep native 1995 Gre3 abstract evidence distinct from full 1999/2001 studies and
  the derived 2004 author-thesis article.
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
