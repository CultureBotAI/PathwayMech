# Scientific self-review of Saccharomyces cerevisiae ergosterol synthesis from zymosterol

- Review: 20261212T101406Z-ergosterol-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:40Z
- Finished UTC: 2026-12-12T10:14:06Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

47 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-6075-1 | data/pathways/ergosterol-biosynthesis-i.yaml | maintained | ergosterol biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-6075-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-6075-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-6075-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-6075-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_PWY-6075-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_PWY-6075-1 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-6075-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-6075-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-6075-1 | All ten original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch62/kgx | passed | True | gomodel:YeastPathways_PWY-6075-1 | All 47 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-6075-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-6075-1.

All five original SGD-UniProt mapping pairs remain. Episterol CHEBI:23929 is selected instead of treating the imported 9xi stereochemical class as an exact synonym. Recombinant Erg6 in BL21(DE3), native yeast fractions, DK2 P45061 with rabbit reductase, and functional MET25-driven Erg4-EGFP each retain their own experimental context. Historical partial N-terminal Erg5 sequence is not asserted identical to the modern full reference.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY-6075-1.

Five activities with 26 material roles and four chemical handoffs independently balance against Rhea and ChEBI, including two waters from each desaturation. The selected sequence is one supported sterol route and does not force a universal substrate order. NADPH net equations do not identify a physiological yeast redox partner or describe elementary steps.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY-6075-1.

Recombinant Erg6 assays support zymosterol methylation and a preparation-specific tetramer. Native mitochondrial, microsomal and floating-layer methyltransferase activities preserve their conditional fractionation context. Yeast C5 desaturation was measured with a sterol different from episterol. Purified Erg5 was reconstituted with a rabbit reductase and a different sterol. Erg4 directly converts the selected tetrene to ergosterol in NADPH-containing yeast fraction assays; functional C-terminal EGFP corroborates ER location.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-6075-1.

All 47 original edges are retained with corrected identities, coefficients and source-specific evidence. Five historical cytosolic activity exclusions stay excluded. All source mappings, native facts, protein annotations, reference hashes and final chemistry were inspected. Mitochondrial Erg6 annotation is qualified by native activity-fraction evidence and does not imply exclusive mitochondrial residence or directly measured protein topology.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY-6075-1.

Erg2 sequencing evidence is abstract-only and does not itself measure substrate stereochemistry. The inspected Erg3 and Erg5 primary assays use alternative sterols; no specific yeast terminal donor is inferred. Erg6 web-derived Methods lose micro symbols, so extracted concentrations are not adopted. Current similarity-based iron or topology assignments remain distinct from measured occupancy. Fraction activity, protein location, whole-cell flux and compulsory transport are different claims.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-6075-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-6075-1; UniProtKB:P32353; UniProtKB:P25340; UniProtKB:P32352; UniProtKB:P25087; UniProtKB:P54781; RHEA:18501; RHEA:21128; RHEA:33435; RHEA:33463; RHEA:33467; PMID:6363386; PMID:9606964; PMID:1743517; PMID:1864507; PMID:34600; PMID:8543054; PMID:8635732; PMID:10722850; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five activities with 26 material roles and four chemical handoffs independently balance against Rhea and ChEBI, including two waters from each desaturation. The selected sequence is one supported sterol route and does not force a universal substrate order. NADPH net equations do not identify a physiological yeast redox partner or describe elementary steps. |
| identity | gomodel:YeastPathways_PWY-6075-1; UniProtKB:P32353; UniProtKB:P25340; UniProtKB:P32352; UniProtKB:P25087; UniProtKB:P54781; RHEA:18501; RHEA:21128; RHEA:33435; RHEA:33463; RHEA:33467; PMID:6363386; PMID:9606964; PMID:1743517; PMID:1864507; PMID:34600; PMID:8543054; PMID:8635732; PMID:10722850; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | All five original SGD-UniProt mapping pairs remain. Episterol CHEBI:23929 is selected instead of treating the imported 9xi stereochemical class as an exact synonym. Recombinant Erg6 in BL21(DE3), native yeast fractions, DK2 P45061 with rabbit reductase, and functional MET25-driven Erg4-EGFP each retain their own experimental context. Historical partial N-terminal Erg5 sequence is not asserted identical to the modern full reference. |
| primary | gomodel:YeastPathways_PWY-6075-1; UniProtKB:P32353; UniProtKB:P25340; UniProtKB:P32352; UniProtKB:P25087; UniProtKB:P54781; RHEA:18501; RHEA:21128; RHEA:33435; RHEA:33463; RHEA:33467; PMID:6363386; PMID:9606964; PMID:1743517; PMID:1864507; PMID:34600; PMID:8543054; PMID:8635732; PMID:10722850; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Recombinant Erg6 assays support zymosterol methylation and a preparation-specific tetramer. Native mitochondrial, microsomal and floating-layer methyltransferase activities preserve their conditional fractionation context. Yeast C5 desaturation was measured with a sterol different from episterol. Purified Erg5 was reconstituted with a rabbit reductase and a different sterol. Erg4 directly converts the selected tetrene to ergosterol in NADPH-containing yeast fraction assays; functional C-terminal EGFP corroborates ER location. |
| boundaries | gomodel:YeastPathways_PWY-6075-1; UniProtKB:P32353; UniProtKB:P25340; UniProtKB:P32352; UniProtKB:P25087; UniProtKB:P54781; RHEA:18501; RHEA:21128; RHEA:33435; RHEA:33463; RHEA:33467; PMID:6363386; PMID:9606964; PMID:1743517; PMID:1864507; PMID:34600; PMID:8543054; PMID:8635732; PMID:10722850; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Erg2 sequencing evidence is abstract-only and does not itself measure substrate stereochemistry. The inspected Erg3 and Erg5 primary assays use alternative sterols; no specific yeast terminal donor is inferred. Erg6 web-derived Methods lose micro symbols, so extracted concentrations are not adopted. Current similarity-based iron or topology assignments remain distinct from measured occupancy. Fraction activity, protein location, whole-cell flux and compulsory transport are different claims. |
| projection | data/pathways/ergosterol-biosynthesis-i.yaml; pages/records/gomodel_YeastPathways_PWY-6075-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 47 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ergosterol-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Erg2 sequencing evidence is abstract-only and does not itself measure substrate stereochemistry. The inspected Erg3 and Erg5 primary assays use alternative sterols; no specific yeast terminal donor is inferred. Erg6 web-derived Methods lose micro symbols, so extracted concentrations are not adopted. Current similarity-based iron or topology assignments remain distinct from measured occupancy. Fraction activity, protein location, whole-cell flux and compulsory transport are different claims.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 169 edges include 99 material roles and fifteen chemical handoffs. Seventeen activities balance independently, with separate NAD and NADP branches for six generic Erg25 equations. Four C4 assembly memberships, an Erg28 location and conditional FR171456 inhibition have scoped primary evidence. All ten original mappings and historical activity-location exclusions remain. Erg25 donor specificity and the yeast redox partner remain a needs-curation finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101406Z-ergosterol-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae ergosterol synthesis from
  zymosterol
started_at: '2026-12-12T09:27:40Z'
finished_at: '2026-12-12T10:14:06Z'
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
summary: 47 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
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
  - path: data/pathways/ergosterol-biosynthesis-i.yaml
    sha256: 86b17c7be13350bc315f8e54df5bbe535a2544fefa886572799ccf4d7144d8d6
    role: target
  - path: research/causal_graphs/2026-12-10/ergosterol-yeast-sources.json
    sha256: 52e3509aadcbbb030b8086d36f0dad344537cbd31b72400e648b03b8993f04eb
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-second-batch-authority-additions.json
    sha256: dabd5e0a01e7818744dfb703a0977723f14d4d081317016bb470b982fee26794
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-6075-1
  path: data/pathways/ergosterol-biosynthesis-i.yaml
  label: ergosterol biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ergosterol-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-6075-1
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
  - gomodel:YeastPathways_PWY-6075-1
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
  - gomodel:YeastPathways_PWY-6075-1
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
  - gomodel:YeastPathways_PWY-6075-1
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
  - gomodel:YeastPathways_PWY-6075-1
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
  - gomodel:YeastPathways_PWY-6075-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-6075-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-6075-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-6075-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All ten original mapping pairs preserved; all unrelated parsed export rows
    preserved.
  target_ids:
  - gomodel:YeastPathways_PWY-6075-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch62/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch62/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 47 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-6075-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-6075-1
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-6075-1; UniProtKB:P32353; UniProtKB:P25340;
    UniProtKB:P32352; UniProtKB:P25087; UniProtKB:P54781; RHEA:18501; RHEA:21128;
    RHEA:33435; RHEA:33463; RHEA:33467; PMID:6363386; PMID:9606964; PMID:1743517;
    PMID:1864507; PMID:34600; PMID:8543054; PMID:8635732; PMID:10722850
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five activities with 26 material roles and four chemical handoffs independently
    balance against Rhea and ChEBI, including two waters from each desaturation. The
    selected sequence is one supported sterol route and does not force a universal
    substrate order. NADPH net equations do not identify a physiological yeast redox
    partner or describe elementary steps.
  accessed_at: '2026-12-12T10:14:06Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY-6075-1; UniProtKB:P32353; UniProtKB:P25340;
    UniProtKB:P32352; UniProtKB:P25087; UniProtKB:P54781; RHEA:18501; RHEA:21128;
    RHEA:33435; RHEA:33463; RHEA:33467; PMID:6363386; PMID:9606964; PMID:1743517;
    PMID:1864507; PMID:34600; PMID:8543054; PMID:8635732; PMID:10722850
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: All five original SGD-UniProt mapping pairs remain. Episterol CHEBI:23929
    is selected instead of treating the imported 9xi stereochemical class as an exact
    synonym. Recombinant Erg6 in BL21(DE3), native yeast fractions, DK2 P45061 with
    rabbit reductase, and functional MET25-driven Erg4-EGFP each retain their own
    experimental context. Historical partial N-terminal Erg5 sequence is not asserted
    identical to the modern full reference.
  accessed_at: '2026-12-12T10:14:06Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-6075-1; UniProtKB:P32353; UniProtKB:P25340;
    UniProtKB:P32352; UniProtKB:P25087; UniProtKB:P54781; RHEA:18501; RHEA:21128;
    RHEA:33435; RHEA:33463; RHEA:33467; PMID:6363386; PMID:9606964; PMID:1743517;
    PMID:1864507; PMID:34600; PMID:8543054; PMID:8635732; PMID:10722850
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Recombinant Erg6 assays support zymosterol methylation and a preparation-specific
    tetramer. Native mitochondrial, microsomal and floating-layer methyltransferase
    activities preserve their conditional fractionation context. Yeast C5 desaturation
    was measured with a sterol different from episterol. Purified Erg5 was reconstituted
    with a rabbit reductase and a different sterol. Erg4 directly converts the selected
    tetrene to ergosterol in NADPH-containing yeast fraction assays; functional C-terminal
    EGFP corroborates ER location.
  accessed_at: '2026-12-12T10:14:06Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-6075-1; UniProtKB:P32353; UniProtKB:P25340;
    UniProtKB:P32352; UniProtKB:P25087; UniProtKB:P54781; RHEA:18501; RHEA:21128;
    RHEA:33435; RHEA:33463; RHEA:33467; PMID:6363386; PMID:9606964; PMID:1743517;
    PMID:1864507; PMID:34600; PMID:8543054; PMID:8635732; PMID:10722850
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Erg2 sequencing evidence is abstract-only and does not itself measure substrate
    stereochemistry. The inspected Erg3 and Erg5 primary assays use alternative sterols;
    no specific yeast terminal donor is inferred. Erg6 web-derived Methods lose micro
    symbols, so extracted concentrations are not adopted. Current similarity-based
    iron or topology assignments remain distinct from measured occupancy. Fraction
    activity, protein location, whole-cell flux and compulsory transport are different
    claims.
  accessed_at: '2026-12-12T10:14:06Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ergosterol-biosynthesis-i.yaml; pages/records/gomodel_YeastPathways_PWY-6075-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:14:06Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 47 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ergosterol-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:14:06Z'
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
  summary: All five original SGD-UniProt mapping pairs remain. Episterol CHEBI:23929
    is selected instead of treating the imported 9xi stereochemical class as an exact
    synonym. Recombinant Erg6 in BL21(DE3), native yeast fractions, DK2 P45061 with
    rabbit reductase, and functional MET25-driven Erg4-EGFP each retain their own
    experimental context. Historical partial N-terminal Erg5 sequence is not asserted
    identical to the modern full reference.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-6075-1
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Five activities with 26 material roles and four chemical handoffs independently
    balance against Rhea and ChEBI, including two waters from each desaturation. The
    selected sequence is one supported sterol route and does not force a universal
    substrate order. NADPH net equations do not identify a physiological yeast redox
    partner or describe elementary steps.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-6075-1
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Recombinant Erg6 assays support zymosterol methylation and a preparation-specific
    tetramer. Native mitochondrial, microsomal and floating-layer methyltransferase
    activities preserve their conditional fractionation context. Yeast C5 desaturation
    was measured with a sterol different from episterol. Purified Erg5 was reconstituted
    with a rabbit reductase and a different sterol. Erg4 directly converts the selected
    tetrene to ergosterol in NADPH-containing yeast fraction assays; functional C-terminal
    EGFP corroborates ER location.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-6075-1
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 47 original edges are retained with corrected identities, coefficients
    and source-specific evidence. Five historical cytosolic activity exclusions stay
    excluded. All source mappings, native facts, protein annotations, reference hashes
    and final chemistry were inspected. Mitochondrial Erg6 annotation is qualified
    by native activity-fraction evidence and does not imply exclusive mitochondrial
    residence or directly measured protein topology.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: All five original SGD-UniProt mapping pairs remain. Episterol CHEBI:23929
      is selected instead of treating the imported 9xi stereochemical class as an
      exact synonym. Recombinant Erg6 in BL21(DE3), native yeast fractions, DK2 P45061
      with rabbit reductase, and functional MET25-driven Erg4-EGFP each retain their
      own experimental context. Historical partial N-terminal Erg5 sequence is not
      asserted identical to the modern full reference.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five activities with 26 material roles and four chemical handoffs independently
      balance against Rhea and ChEBI, including two waters from each desaturation.
      The selected sequence is one supported sterol route and does not force a universal
      substrate order. NADPH net equations do not identify a physiological yeast redox
      partner or describe elementary steps.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 47 original edges are retained with corrected identities, coefficients
      and source-specific evidence. Five historical cytosolic activity exclusions
      stay excluded. All source mappings, native facts, protein annotations, reference
      hashes and final chemistry were inspected. Mitochondrial Erg6 annotation is
      qualified by native activity-fraction evidence and does not imply exclusive
      mitochondrial residence or directly measured protein topology.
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
  - gomodel:YeastPathways_PWY-6075-1
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Erg2 sequencing evidence is abstract-only and does not itself measure substrate
    stereochemistry. The inspected Erg3 and Erg5 primary assays use alternative sterols;
    no specific yeast terminal donor is inferred. Erg6 web-derived Methods lose micro
    symbols, so extracted concentrations are not adopted. Current similarity-based
    iron or topology assignments remain distinct from measured occupancy. Fraction
    activity, protein location, whole-cell flux and compulsory transport are different
    claims.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-6075-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-6075-1
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Erg2 sequencing evidence is abstract-only and does not itself measure substrate
  stereochemistry. The inspected Erg3 and Erg5 primary assays use alternative sterols;
  no specific yeast terminal donor is inferred. Erg6 web-derived Methods lose micro
  symbols, so extracted concentrations are not adopted. Current similarity-based iron
  or topology assignments remain distinct from measured occupancy. Fraction activity,
  protein location, whole-cell flux and compulsory transport are different claims.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 169 edges include 99
  material roles and fifteen chemical handoffs. Seventeen activities balance independently,
  with separate NAD and NADP branches for six generic Erg25 equations. Four C4 assembly
  memberships, an Erg28 location and conditional FR171456 inhibition have scoped primary
  evidence. All ten original mappings and historical activity-location exclusions
  remain. Erg25 donor specificity and the yeast redox partner remain a needs-curation
  finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
