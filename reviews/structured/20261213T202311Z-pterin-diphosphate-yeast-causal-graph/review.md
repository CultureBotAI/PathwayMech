# Yeast pterin chemical corrections and unresolved phosphatase catalysts

- Review: 20261213T202311Z-pterin-diphosphate-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T19:40:39Z
- Finished UTC: 2026-12-13T20:23:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The41-edge model now has22 verified material coefficients and five balanced transformations, with two corrected charged endpoints and four exact handoffs. Fol1 primary evidence is strengthened, but the two phosphatase controllers remain anonymous and upstream compartment assertions remain computational.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bee2af582cd6802190b2cedf2f973328d2f9063.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-6147 | data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml | maintained | 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-6147 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-6147 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-6147 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-6147 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-6147 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-6147 | ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-6147 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-6147 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-6147 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch97/kgx | passed | True | gomodel:YeastPathways_PWY-6147 | All 41 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-6147 | No whitespace errors. |

## Scientific And Domain Assessments

### Balanced pterin precursor route

graph: supported. Targets: gomodel:YeastPathways_PWY-6147.

All22 material roles agree with exact charged Rhea chemistry after two endpoint corrections. The monophosphate reaction is phosphomonoester hydrolysis; four handoffs are chemically explicit.

### Fol1/Fol2 functional assignments

identity: supported. Targets: gomodel:YeastPathways_PWY-6147.

Named protein identities and primary Fol1 function are supported with historical ORF, strain and construct qualifications.

### Unresolved catalysts and activity locations

evidence: concern. Targets: gomodel:YeastPathways_PWY-6147.

Two anonymous protein controllers remain. Three upstream cytosolic activity claims are imported computational assertions; physical Fol1 membrane location does not establish its catalytic compartment or transport.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-6147.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### phosphatase-catalysts: Two pterin phosphatase catalysts remain anonymous

major / open / confirmed; issue key: pterin-diphosphate-yeast-20261212-phosphatase-catalysts.

The selected source model provides anonymous controllers for triphosphate pyrophosphohydrolysis and monophosphate hydrolysis. Inspected primary evidence and candidate annotations do not identify the physiological S288C catalysts. Model gene associations and broad phosphatase activities do not close this gap.

## Recommended Actions And Acceptance Checks

### resolve-phosphatase-catalysts

Inspect organism-specific primary evidence for each pterin-specific hydrolysis and retain anonymous controllers unless exact catalytic assignments are supported.

- Inspect exact original-source evidence and preserve organism, chemical and construct scope.
- Save supported changes through native history and a successor scientific assessment; do not infer source absence from failed retrieval.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | GO-CAM YeastPathways_PWY-6147; Rhea142; ChEBI255; gomodel-source-reading-receipt.json; gomodel-replay.json; rhea-replay.json; draft-graph-balances.json | supports | All41 original source facts were replayed;39 retained imported baseline edges match exactly. Two previous Fol1 cytosol assertions remain excluded. Two neutral material endpoints are corrected using charged, balanced Rhea chemistry; historical source assertions remain in the curation report. |
| identity | UniProtKB:P51601 and P53848; candidate Q12154 and P11491; protein-reading-receipt.json; candidate-protein-reading-receipt.json | supports | FOL2/FOL1 SGD identities are exact. Current Fol1 has824 residues; the2004 study describes864. GET3 ATPase and broad PHO8 activities do not resolve pterin-specific catalysts. Magnesium is inferred from a homolog. |
| primary | https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/; PMID:8573145; PMID:15826662; PMID:15866722; primary-reading-progress.json; Fol1 Methods, Table3 and localization Results; other cited studies abstract-only | supports | Fol1 functional evidence comes from yeast and heterologous extracts; localization combines distinct GFP and antibody preparations. Inner versus outer mitochondrial membrane and individual activity compartments remain unresolved. Truncated HPPK/DHPS reports do not establish native full-length assembly. |
| projection | data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml; pages/records/gomodel_YeastPathways_PWY-6147.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 41 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pterin-diphosphate-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Two pterin phosphatase catalysts remain anonymous.
- Three upstream activity locations are computational assertions.
- Fol1 catalytic compartments, inner versus outer membrane and intervening transport remain unresolved.
- FOL2 and truncated Fol1 primary studies are abstract-only; the inspected Fol1 assay constructs differ from current S288C sequence.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify nine balanced reactions and44 material roles. Correct two yeast protonation-state endpoints, preserve all82 edge identities and predicates, distinguish anonymous catalysts and computational locations, and qualify bacterial homolog inference and experimental constructs.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T202311Z-pterin-diphosphate-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast pterin chemical corrections and unresolved phosphatase catalysts
started_at: '2026-12-13T19:40:39Z'
finished_at: '2026-12-13T20:23:11Z'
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
summary: The41-edge model now has22 verified material coefficients and five balanced
  transformations, with two corrected charged endpoints and four exact handoffs. Fol1
  primary evidence is strengthened, but the two phosphatase controllers remain anonymous
  and upstream compartment assertions remain computational.
source:
  git_revision: 6bee2af582cd6802190b2cedf2f973328d2f9063
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 10ad69a05cb4345e38845aca1f22b771b3eb5405a2df76b3cb55a1acb9269889
    role: context
  - path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    sha256: c90132fff852d06ed55c587380d7b254e53bbd09e8b233860f0a25c7eb9ce5a1
    role: target
  - path: research/causal_graphs/2026-12-10/ninety-seventh-batch-authority-additions.json
    sha256: de238c3b701fae1918a6a6bfc9083992913cfe781706a6a7920c467d366cb1ef
    role: context
  - path: research/causal_graphs/2026-12-10/pterin-diphosphate-yeast-sources.json
    sha256: 8082952f1ff8c6b50bfa7f747dc2aa13b970c2c0bb7583576874c7117b5ffa22
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-6147
  path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
  label: 6-hydroxymethyl-dihydropterin diphosphate biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-6147
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch97/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch97/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 41 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
evidence:
- evidence_id: native
  kind: database
  reference: GO-CAM YeastPathways_PWY-6147; Rhea142; ChEBI255
  locator: gomodel-source-reading-receipt.json; gomodel-replay.json; rhea-replay.json;
    draft-graph-balances.json
  summary: All41 original source facts were replayed;39 retained imported baseline
    edges match exactly. Two previous Fol1 cytosol assertions remain excluded. Two
    neutral material endpoints are corrected using charged, balanced Rhea chemistry;
    historical source assertions remain in the curation report.
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P51601 and P53848; candidate Q12154 and P11491
  locator: protein-reading-receipt.json; candidate-protein-reading-receipt.json
  summary: FOL2/FOL1 SGD identities are exact. Current Fol1 has824 residues; the2004
    study describes864. GET3 ATPase and broad PHO8 activities do not resolve pterin-specific
    catalysts. Magnesium is inferred from a homolog.
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC491839/; PMID:8573145; PMID:15826662;
    PMID:15866722
  locator: primary-reading-progress.json; Fol1 Methods, Table3 and localization Results;
    other cited studies abstract-only
  summary: Fol1 functional evidence comes from yeast and heterologous extracts; localization
    combines distinct GFP and antibody preparations. Inner versus outer mitochondrial
    membrane and individual activity compartments remain unresolved. Truncated HPPK/DHPS
    reports do not establish native full-length assembly.
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml;
    pages/records/gomodel_YeastPathways_PWY-6147.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 41 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pterin-diphosphate-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Balanced pterin precursor route
  outcome: supported
  summary: All22 material roles agree with exact charged Rhea chemistry after two
    endpoint corrections. The monophosphate reaction is phosphomonoester hydrolysis;
    four handoffs are chemically explicit.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- assessment_id: identity
  area: identity
  topic: Fol1/Fol2 functional assignments
  outcome: supported
  summary: Named protein identities and primary Fol1 function are supported with historical
    ORF, strain and construct qualifications.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- assessment_id: gaps
  area: evidence
  topic: Unresolved catalysts and activity locations
  outcome: concern
  summary: Two anonymous protein controllers remain. Three upstream cytosolic activity
    claims are imported computational assertions; physical Fol1 membrane location
    does not establish its catalytic compartment or transport.
  evidence_ids:
  - native
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-6147
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  evidence_ids:
  - projection
findings:
- finding_id: phosphatase-catalysts
  issue_key: pterin-diphosphate-yeast-20261212-phosphatase-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Two pterin phosphatase catalysts remain anonymous
  description: The selected source model provides anonymous controllers for triphosphate
    pyrophosphohydrolysis and monophosphate hydrolysis. Inspected primary evidence
    and candidate annotations do not identify the physiological S288C catalysts. Model
    gene associations and broad phosphatase activities do not close this gap.
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - identity
  - primary
  normalization_reason: A bounded source or causal-identity gap prevents a completed
    evidence-backed graph assessment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    role: maintained pathway record
actions:
- action_id: resolve-phosphatase-catalysts
  description: Inspect organism-specific primary evidence for each pterin-specific
    hydrolysis and retain anonymous controllers unless exact catalytic assignments
    are supported.
  finding_ids:
  - phosphatase-catalysts
  target_ids:
  - gomodel:YeastPathways_PWY-6147
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact original-source evidence and preserve organism, chemical and construct
    scope.
  - Save supported changes through native history and a successor scientific assessment;
    do not infer source absence from failed retrieval.
limitations:
- Agent self-review, not independent or human approval.
- Two pterin phosphatase catalysts remain anonymous.
- Three upstream activity locations are computational assertions.
- Fol1 catalytic compartments, inner versus outer membrane and intervening transport
  remain unresolved.
- FOL2 and truncated Fol1 primary studies are abstract-only; the inspected Fol1 assay
  constructs differ from current S288C sequence.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify nine balanced reactions
  and44 material roles. Correct two yeast protonation-state endpoints, preserve all82
  edge identities and predicates, distinguish anonymous catalysts and computational
  locations, and qualify bacterial homolog inference and experimental constructs.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
