# Scientific self-review of Saccharomyces cerevisiae dolichyl mannosyl phosphate biosynthesis

- Review: 20261212T101423Z-dolichyl-mannose-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:45Z
- Finished UTC: 2026-12-12T10:14:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

36 evidence-scoped edges retain the corrected GDP-mannose chemistry and add Dpm1 ER activity context, with primary-access, cofactor and membrane-topology limitations explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-123 | data/pathways/dolichyl-phosphate-d-mannose-biosynthesis.yaml | maintained | dolichyl phosphate D-mannose biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-123 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-123 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-123 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-123 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-123 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-123 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-123 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-123 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-123 | All nine original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch63/kgx | passed | True | gomodel:YeastPathways_PWY3O-123 | All 36 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-123 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-123.

All four original SGD-UniProt mappings remain. Pmi40, Sec53 and Psa1 gene-function evidence is scoped to inspected abstracts. Native THY4-13A Dpm1 purification and C-terminal CFP/YFP constructs are distinct from the modern S288c reference sequence; the exact microscopy supplementary strain table remains unverified.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-123.

Four activities with thirteen material roles and three chemical connections independently balance against Rhea and ChEBI. The prior Psa1 GTP/pyrophosphate correction and issued RHEA:15230 identity remain intact. Fructose and mannose phosphate ionic forms and beta-mannosyl dolichyl phosphate are refined. Variable-length lipid balance does not impose a fixed chain length.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-123.

Gene complementation, thermolabile mutant activity and recombinant expression abstracts corroborate Pmi40, Sec53, Psa1 and Dpm1 assignments. Inspected native Dpm1 purification tracks activity to a 30-kDa band and antibody depletion; original microscopy supports ER localization of tagged Dpm1. Pmi40 catalytic zinc is distinguished from inhibition by added zinc. Dpm1 magnesium, manganese and calcium alternatives remain similarity-based.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-123.

All 35 original edges remain and one ER membrane activity-location edge is added. Four original protein mappings, the prior Psa1 correction and six historical native-fact omissions are retained. Original facts, all final role coefficients, chemical handoffs, source hashes and current annotation scopes were checked. The selected route is supported within explicit primary-access and topology limits.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-123.

Several cloning and enzymology reports are abstract-only. Retrieved Sec53 XML is a PDF-only stub. Dpm1 membrane orientation is not settled by the historical accessibility study or a predicted topology cartoon; one old symbol legend conflicts with adjacent text. The microscopy strain table, metal occupancy, lipid flipping, compulsory channeling and whole-cell flux remain unverified.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-123.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-123; UniProtKB:P41940; UniProtKB:P14020; UniProtKB:P07283; UniProtKB:P29952; RHEA:11140; RHEA:12356; RHEA:15229; RHEA:21184; PMID:1377774; PMID:8448139; PMID:3288631; PMID:3905826; PMID:9195935; PMID:3053713; PMID:2659345; PMID:15657391; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four activities with thirteen material roles and three chemical connections independently balance against Rhea and ChEBI. The prior Psa1 GTP/pyrophosphate correction and issued RHEA:15230 identity remain intact. Fructose and mannose phosphate ionic forms and beta-mannosyl dolichyl phosphate are refined. Variable-length lipid balance does not impose a fixed chain length. |
| identity | gomodel:YeastPathways_PWY3O-123; UniProtKB:P41940; UniProtKB:P14020; UniProtKB:P07283; UniProtKB:P29952; RHEA:11140; RHEA:12356; RHEA:15229; RHEA:21184; PMID:1377774; PMID:8448139; PMID:3288631; PMID:3905826; PMID:9195935; PMID:3053713; PMID:2659345; PMID:15657391; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | All four original SGD-UniProt mappings remain. Pmi40, Sec53 and Psa1 gene-function evidence is scoped to inspected abstracts. Native THY4-13A Dpm1 purification and C-terminal CFP/YFP constructs are distinct from the modern S288c reference sequence; the exact microscopy supplementary strain table remains unverified. |
| primary | gomodel:YeastPathways_PWY3O-123; UniProtKB:P41940; UniProtKB:P14020; UniProtKB:P07283; UniProtKB:P29952; RHEA:11140; RHEA:12356; RHEA:15229; RHEA:21184; PMID:1377774; PMID:8448139; PMID:3288631; PMID:3905826; PMID:9195935; PMID:3053713; PMID:2659345; PMID:15657391; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Gene complementation, thermolabile mutant activity and recombinant expression abstracts corroborate Pmi40, Sec53, Psa1 and Dpm1 assignments. Inspected native Dpm1 purification tracks activity to a 30-kDa band and antibody depletion; original microscopy supports ER localization of tagged Dpm1. Pmi40 catalytic zinc is distinguished from inhibition by added zinc. Dpm1 magnesium, manganese and calcium alternatives remain similarity-based. |
| boundaries | gomodel:YeastPathways_PWY3O-123; UniProtKB:P41940; UniProtKB:P14020; UniProtKB:P07283; UniProtKB:P29952; RHEA:11140; RHEA:12356; RHEA:15229; RHEA:21184; PMID:1377774; PMID:8448139; PMID:3288631; PMID:3905826; PMID:9195935; PMID:3053713; PMID:2659345; PMID:15657391; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Several cloning and enzymology reports are abstract-only. Retrieved Sec53 XML is a PDF-only stub. Dpm1 membrane orientation is not settled by the historical accessibility study or a predicted topology cartoon; one old symbol legend conflicts with adjacent text. The microscopy strain table, metal occupancy, lipid flipping, compulsory channeling and whole-cell flux remain unverified. |
| projection | data/pathways/dolichyl-phosphate-d-mannose-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-123.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 36 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/dolichyl-mannose-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Several cloning and enzymology reports are abstract-only. Retrieved Sec53 XML is a PDF-only stub. Dpm1 membrane orientation is not settled by the historical accessibility study or a predicted topology cartoon; one old symbol legend conflicts with adjacent text. The microscopy strain table, metal occupancy, lipid flipping, compulsory channeling and whole-cell flux remain unverified.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 81 edges include 31 material roles and nine chemical handoffs. Nine modeled activities balance independently, preserving variable-length dolichyl chains and explicit ionic forms. All nine original protein mappings and seven historical native-fact omissions remain. Direct Alg5 and Dpm1 evidence is distinguished from reporter topology, abstract-only gene studies and similarity-based cofactors. The YHL012W alternative remains a needs-curation finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101423Z-dolichyl-mannose-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae dolichyl mannosyl phosphate
  biosynthesis
started_at: '2026-12-12T09:27:45Z'
finished_at: '2026-12-12T10:14:23Z'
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
summary: 36 evidence-scoped edges retain the corrected GDP-mannose chemistry and add
  Dpm1 ER activity context, with primary-access, cofactor and membrane-topology limitations
  explicit.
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
  - path: data/pathways/dolichyl-phosphate-d-mannose-biosynthesis.yaml
    sha256: e32b0b23bfd7108c0b7ee336038d43526fb05437555bb413dd7d6470923c64e7
    role: target
  - path: research/causal_graphs/2026-12-10/dolichyl-mannose-yeast-sources.json
    sha256: 7ee1cdb57027fefe2d8cde6fc280cb8975247db92286a7908d63dcf9de57a69c
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-third-batch-authority-additions.json
    sha256: 181cc1a5c200cca5f8fc432fe6454adb1d1890ec41ab97accbe927eeb4f1fec1
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-123
  path: data/pathways/dolichyl-phosphate-d-mannose-biosynthesis.yaml
  label: dolichyl phosphate D-mannose biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dolichyl-phosphate-d-mannose-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-123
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
  - gomodel:YeastPathways_PWY3O-123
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
  - gomodel:YeastPathways_PWY3O-123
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
  - gomodel:YeastPathways_PWY3O-123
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
  - gomodel:YeastPathways_PWY3O-123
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
  - gomodel:YeastPathways_PWY3O-123
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-123
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-123
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-123
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All nine original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-123
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch63/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch63/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 36 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-123
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-123
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-123; UniProtKB:P41940; UniProtKB:P14020;
    UniProtKB:P07283; UniProtKB:P29952; RHEA:11140; RHEA:12356; RHEA:15229; RHEA:21184;
    PMID:1377774; PMID:8448139; PMID:3288631; PMID:3905826; PMID:9195935; PMID:3053713;
    PMID:2659345; PMID:15657391
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four activities with thirteen material roles and three chemical connections
    independently balance against Rhea and ChEBI. The prior Psa1 GTP/pyrophosphate
    correction and issued RHEA:15230 identity remain intact. Fructose and mannose
    phosphate ionic forms and beta-mannosyl dolichyl phosphate are refined. Variable-length
    lipid balance does not impose a fixed chain length.
  accessed_at: '2026-12-12T10:14:23Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-123; UniProtKB:P41940; UniProtKB:P14020;
    UniProtKB:P07283; UniProtKB:P29952; RHEA:11140; RHEA:12356; RHEA:15229; RHEA:21184;
    PMID:1377774; PMID:8448139; PMID:3288631; PMID:3905826; PMID:9195935; PMID:3053713;
    PMID:2659345; PMID:15657391
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: All four original SGD-UniProt mappings remain. Pmi40, Sec53 and Psa1 gene-function
    evidence is scoped to inspected abstracts. Native THY4-13A Dpm1 purification and
    C-terminal CFP/YFP constructs are distinct from the modern S288c reference sequence;
    the exact microscopy supplementary strain table remains unverified.
  accessed_at: '2026-12-12T10:14:23Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-123; UniProtKB:P41940; UniProtKB:P14020;
    UniProtKB:P07283; UniProtKB:P29952; RHEA:11140; RHEA:12356; RHEA:15229; RHEA:21184;
    PMID:1377774; PMID:8448139; PMID:3288631; PMID:3905826; PMID:9195935; PMID:3053713;
    PMID:2659345; PMID:15657391
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Gene complementation, thermolabile mutant activity and recombinant expression
    abstracts corroborate Pmi40, Sec53, Psa1 and Dpm1 assignments. Inspected native
    Dpm1 purification tracks activity to a 30-kDa band and antibody depletion; original
    microscopy supports ER localization of tagged Dpm1. Pmi40 catalytic zinc is distinguished
    from inhibition by added zinc. Dpm1 magnesium, manganese and calcium alternatives
    remain similarity-based.
  accessed_at: '2026-12-12T10:14:23Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-123; UniProtKB:P41940; UniProtKB:P14020;
    UniProtKB:P07283; UniProtKB:P29952; RHEA:11140; RHEA:12356; RHEA:15229; RHEA:21184;
    PMID:1377774; PMID:8448139; PMID:3288631; PMID:3905826; PMID:9195935; PMID:3053713;
    PMID:2659345; PMID:15657391
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Several cloning and enzymology reports are abstract-only. Retrieved Sec53
    XML is a PDF-only stub. Dpm1 membrane orientation is not settled by the historical
    accessibility study or a predicted topology cartoon; one old symbol legend conflicts
    with adjacent text. The microscopy strain table, metal occupancy, lipid flipping,
    compulsory channeling and whole-cell flux remain unverified.
  accessed_at: '2026-12-12T10:14:23Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/dolichyl-phosphate-d-mannose-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-123.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:14:23Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 36 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/dolichyl-mannose-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:14:23Z'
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
  summary: All four original SGD-UniProt mappings remain. Pmi40, Sec53 and Psa1 gene-function
    evidence is scoped to inspected abstracts. Native THY4-13A Dpm1 purification and
    C-terminal CFP/YFP constructs are distinct from the modern S288c reference sequence;
    the exact microscopy supplementary strain table remains unverified.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-123
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four activities with thirteen material roles and three chemical connections
    independently balance against Rhea and ChEBI. The prior Psa1 GTP/pyrophosphate
    correction and issued RHEA:15230 identity remain intact. Fructose and mannose
    phosphate ionic forms and beta-mannosyl dolichyl phosphate are refined. Variable-length
    lipid balance does not impose a fixed chain length.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-123
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Gene complementation, thermolabile mutant activity and recombinant expression
    abstracts corroborate Pmi40, Sec53, Psa1 and Dpm1 assignments. Inspected native
    Dpm1 purification tracks activity to a 30-kDa band and antibody depletion; original
    microscopy supports ER localization of tagged Dpm1. Pmi40 catalytic zinc is distinguished
    from inhibition by added zinc. Dpm1 magnesium, manganese and calcium alternatives
    remain similarity-based.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-123
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 35 original edges remain and one ER membrane activity-location edge
    is added. Four original protein mappings, the prior Psa1 correction and six historical
    native-fact omissions are retained. Original facts, all final role coefficients,
    chemical handoffs, source hashes and current annotation scopes were checked. The
    selected route is supported within explicit primary-access and topology limits.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: All four original SGD-UniProt mappings remain. Pmi40, Sec53 and Psa1 gene-function
      evidence is scoped to inspected abstracts. Native THY4-13A Dpm1 purification
      and C-terminal CFP/YFP constructs are distinct from the modern S288c reference
      sequence; the exact microscopy supplementary strain table remains unverified.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four activities with thirteen material roles and three chemical connections
      independently balance against Rhea and ChEBI. The prior Psa1 GTP/pyrophosphate
      correction and issued RHEA:15230 identity remain intact. Fructose and mannose
      phosphate ionic forms and beta-mannosyl dolichyl phosphate are refined. Variable-length
      lipid balance does not impose a fixed chain length.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 35 original edges remain and one ER membrane activity-location edge
      is added. Four original protein mappings, the prior Psa1 correction and six
      historical native-fact omissions are retained. Original facts, all final role
      coefficients, chemical handoffs, source hashes and current annotation scopes
      were checked. The selected route is supported within explicit primary-access
      and topology limits.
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
  - gomodel:YeastPathways_PWY3O-123
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Several cloning and enzymology reports are abstract-only. Retrieved Sec53
    XML is a PDF-only stub. Dpm1 membrane orientation is not settled by the historical
    accessibility study or a predicted topology cartoon; one old symbol legend conflicts
    with adjacent text. The microscopy strain table, metal occupancy, lipid flipping,
    compulsory channeling and whole-cell flux remain unverified.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-123
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-123
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Several cloning and enzymology reports are abstract-only. Retrieved Sec53 XML is
  a PDF-only stub. Dpm1 membrane orientation is not settled by the historical accessibility
  study or a predicted topology cartoon; one old symbol legend conflicts with adjacent
  text. The microscopy strain table, metal occupancy, lipid flipping, compulsory channeling
  and whole-cell flux remain unverified.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 81 edges include 31
  material roles and nine chemical handoffs. Nine modeled activities balance independently,
  preserving variable-length dolichyl chains and explicit ionic forms. All nine original
  protein mappings and seven historical native-fact omissions remain. Direct Alg5
  and Dpm1 evidence is distinguished from reporter topology, abstract-only gene studies
  and similarity-based cofactors. The YHL012W alternative remains a needs-curation
  finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
