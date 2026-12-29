# Scientific self-review of E. coli uracil degradation III

- Review: 20261211T212237Z-uracil-bacteria-causal-graph-clarified
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T21:22:37Z
- Finished UTC: 2026-12-11T21:22:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

53 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base fb30eb7799b71edadd65603f7c71be3b1ff2aca2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1471 | data/pathways/uracil-degradation-iii.yaml | maintained | uracil degradation III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-1471 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1471 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1471 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1471 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1471 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1471 | ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) =========== |
| just lint | passed | True | MetaCyc:PWY0-1471 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-1471 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-1471 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch47/kgx | passed | True | MetaCyc:PWY0-1471 | All 53 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-1471 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY0-1471.

Reviewed RutA/B/C/E/F and YdfG reference identities are distinct from partially purified RutF, Fre-substituted RutA assays, the 2012 SeMet TEV-cleaved RutC structure, the 2021 C-terminal His6 RutC preparation and XL1Blue untagged YdfG structure. The 2021 BL21 versus BL21-AI wording is retained. RutC solution trimer is qualified without inventing a stable external complex identifier.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY0-1471.

Six directed equations and 33 material roles independently balance using Rhea 142 and ChEBI 255. Six handoffs include FMN recycling and branching from RutB cleavage. RutA is net chemistry, not an elementary event. Explicit carbamate is retained and the alternative net RutB reaction is excluded to avoid double counting spontaneous carbamate decay. Modern chemistry does not assert equivalence with obsolete MetaCyc peracid steps.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY0-1471.

RutA isotope experiments and FMN-N5-oxide trapping support distinct observed chemical outcomes. RutB/YdfG coupled endpoints support terminal reduction without direct capture of every intermediate. RutC increases apparent Vmax above spontaneous background; R104A equals background, and apparent Km is versus ureidoacrylate supply. Structural RutC trimer and YdfG tetramer have source-specific preparations. NCM3722 polarity complementation supports active RutC/RutD dispensability under tested conditions.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY0-1471.

All 53 original edges, native participants, reactions and source mapping remain, with source-level chemistry checks and one verified four-copy YdfG coefficient. Eight unsupported reference-organism assay-taxon assignments are removed. Direct, coupled, genetic, source-annotation and inferred evidence tiers remain separate. The new YdfG structural reference does not transfer L-serine kinetic constants to malonate-semialdehyde reduction.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY0-1471.

Two articles are read through derived CBORG Tavily extraction with selected original figures, not original full-text recovery. RutC 2021 figure pixels and supplements were not inspected. The 2021 uridine concentration conflicts between 5 mM and 0.5 mM; exact fusion/donor details remain unresolved where absent. RutE NADPH specificity and FMN occupancy, RutD carbamate catalysis and physiological YdfG/RutE flux partition remain unmeasured.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1471.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY0-1471; MetaCyc:CPLX0-1962; MetaCyc:EG12345-MONOMER; MetaCyc:RXN0-5222; MetaCyc:RXN-8974; UniProtKB:P75893; UniProtKB:P75898; UniProtKB:P75897; UniProtKB:P0AFQ5; UniProtKB:P39831; UniProtKB:P75894; PMID:20369853; PMID:20400551; PMID:28661684; PMID:33839153; PMID:23143235; RHEA:21622; RHEA:31588; RHEA:31604; RHEA:15650; RHEA:34948; RHEA:26440; RHEA:15649; RHEA:21620; RHEA:26438; RHEA:31587; RHEA:31603; RHEA:34947; PMID:21349860; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Six directed equations and 33 material roles independently balance using Rhea 142 and ChEBI 255. Six handoffs include FMN recycling and branching from RutB cleavage. RutA is net chemistry, not an elementary event. Explicit carbamate is retained and the alternative net RutB reaction is excluded to avoid double counting spontaneous carbamate decay. Modern chemistry does not assert equivalence with obsolete MetaCyc peracid steps. |
| identity | MetaCyc:PWY0-1471; MetaCyc:CPLX0-1962; MetaCyc:EG12345-MONOMER; MetaCyc:RXN0-5222; MetaCyc:RXN-8974; UniProtKB:P75893; UniProtKB:P75898; UniProtKB:P75897; UniProtKB:P0AFQ5; UniProtKB:P39831; UniProtKB:P75894; PMID:20369853; PMID:20400551; PMID:28661684; PMID:33839153; PMID:23143235; RHEA:21622; RHEA:31588; RHEA:31604; RHEA:15650; RHEA:34948; RHEA:26440; RHEA:15649; RHEA:21620; RHEA:26438; RHEA:31587; RHEA:31603; RHEA:34947; PMID:21349860; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Reviewed RutA/B/C/E/F and YdfG reference identities are distinct from partially purified RutF, Fre-substituted RutA assays, the 2012 SeMet TEV-cleaved RutC structure, the 2021 C-terminal His6 RutC preparation and XL1Blue untagged YdfG structure. The 2021 BL21 versus BL21-AI wording is retained. RutC solution trimer is qualified without inventing a stable external complex identifier. |
| primary | MetaCyc:PWY0-1471; MetaCyc:CPLX0-1962; MetaCyc:EG12345-MONOMER; MetaCyc:RXN0-5222; MetaCyc:RXN-8974; UniProtKB:P75893; UniProtKB:P75898; UniProtKB:P75897; UniProtKB:P0AFQ5; UniProtKB:P39831; UniProtKB:P75894; PMID:20369853; PMID:20400551; PMID:28661684; PMID:33839153; PMID:23143235; RHEA:21622; RHEA:31588; RHEA:31604; RHEA:15650; RHEA:34948; RHEA:26440; RHEA:15649; RHEA:21620; RHEA:26438; RHEA:31587; RHEA:31603; RHEA:34947; PMID:21349860; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | RutA isotope experiments and FMN-N5-oxide trapping support distinct observed chemical outcomes. RutB/YdfG coupled endpoints support terminal reduction without direct capture of every intermediate. RutC increases apparent Vmax above spontaneous background; R104A equals background, and apparent Km is versus ureidoacrylate supply. Structural RutC trimer and YdfG tetramer have source-specific preparations. NCM3722 polarity complementation supports active RutC/RutD dispensability under tested conditions. |
| boundaries | MetaCyc:PWY0-1471; MetaCyc:CPLX0-1962; MetaCyc:EG12345-MONOMER; MetaCyc:RXN0-5222; MetaCyc:RXN-8974; UniProtKB:P75893; UniProtKB:P75898; UniProtKB:P75897; UniProtKB:P0AFQ5; UniProtKB:P39831; UniProtKB:P75894; PMID:20369853; PMID:20400551; PMID:28661684; PMID:33839153; PMID:23143235; RHEA:21622; RHEA:31588; RHEA:31604; RHEA:15650; RHEA:34948; RHEA:26440; RHEA:15649; RHEA:21620; RHEA:26438; RHEA:31587; RHEA:31603; RHEA:34947; PMID:21349860; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Two articles are read through derived CBORG Tavily extraction with selected original figures, not original full-text recovery. RutC 2021 figure pixels and supplements were not inspected. The 2021 uridine concentration conflicts between 5 mM and 0.5 mM; exact fusion/donor details remain unresolved where absent. RutE NADPH specificity and FMN occupancy, RutD carbamate catalysis and physiological YdfG/RutE flux partition remain unmeasured. |
| projection | data/pathways/uracil-degradation-iii.yaml; pages/records/MetaCyc_PWY0-1471.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 53 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/uracil-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Two articles are read through derived CBORG Tavily extraction with selected original figures, not original full-text recovery. RutC 2021 figure pixels and supplements were not inspected. The 2021 uridine concentration conflicts between 5 mM and 0.5 mM; exact fusion/donor details remain unresolved where absent. RutE NADPH specificity and FMN occupancy, RutD carbamate catalysis and physiological YdfG/RutE flux partition remain unmeasured.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 112 original edges are retained, with one construct-specific Gsk potassium relation added. Nine equations and 47 material roles independently balance; nine handoffs and four assembly coefficients retain source scope. The recovered PathBank OWL directly labels its opaque IMP input. Gsk assay, crystal, inhibition and transcriptional regulation evidence remains conditional. Rut net chemistry, explicit intermediates, coupled RutC measurements, spontaneous reactions, YdfG structure and inferred RutE are distinguished. Source access, construct and growth-condition limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.
- This observation corrects typography in the linked predecessor, including a spurious degree symbol before C-terminal. The complete preceding assessment and unchanged input hashes were rechecked; no maintained record, verdict or test result changed. The predecessor remains immutable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T212237Z-uracil-bacteria-causal-graph-clarified
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli uracil degradation III
started_at: '2026-12-11T21:22:37Z'
finished_at: '2026-12-11T21:22:37Z'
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
summary: 53 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: fb30eb7799b71edadd65603f7c71be3b1ff2aca2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5ed4013830212cfe9516cdd686fed67bfbeeb436f540aac30dfe8979643b40e8
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 562995f653c7f3eb947f59963d4846bc108a3a34f7759d185e842f5c8abee3fb
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a63e58419486ce657b80345c694cc35c467095d1676ec007162df49323b33529
    role: context
  - path: data/pathways/uracil-degradation-iii.yaml
    sha256: 2f9007b1b96cb98bd8fd505583d9fd5d453e6e200db7514c3a618873a7b97e33
    role: target
  - path: research/causal_graphs/2026-12-10/forty-seventh-batch-authority-additions.json
    sha256: 120165aab0027b9818c6a2aa2c1d10e8823f6613ba7ac72e3618af7f131615a8
    role: context
  - path: research/causal_graphs/2026-12-10/uracil-bacteria-sources.json
    sha256: e602492815cdd6a3a3dbe955a7a91acc6449b0d236b849ac5b6a146cb0eb879d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-1471
  path: data/pathways/uracil-degradation-iii.yaml
  label: uracil degradation III
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/uracil-degradation-iii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1471
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1471
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1471
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1471
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1471
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1471
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) ===========
  target_ids:
  - MetaCyc:PWY0-1471
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-1471
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-1471
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - MetaCyc:PWY0-1471
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch47/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch47/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 53 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-1471
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1471
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY0-1471; MetaCyc:CPLX0-1962; MetaCyc:EG12345-MONOMER; MetaCyc:RXN0-5222;
    MetaCyc:RXN-8974; UniProtKB:P75893; UniProtKB:P75898; UniProtKB:P75897; UniProtKB:P0AFQ5;
    UniProtKB:P39831; UniProtKB:P75894; PMID:20369853; PMID:20400551; PMID:28661684;
    PMID:33839153; PMID:23143235; RHEA:21622; RHEA:31588; RHEA:31604; RHEA:15650;
    RHEA:34948; RHEA:26440; RHEA:15649; RHEA:21620; RHEA:26438; RHEA:31587; RHEA:31603;
    RHEA:34947; PMID:21349860
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Six directed equations and 33 material roles independently balance using
    Rhea 142 and ChEBI 255. Six handoffs include FMN recycling and branching from
    RutB cleavage. RutA is net chemistry, not an elementary event. Explicit carbamate
    is retained and the alternative net RutB reaction is excluded to avoid double
    counting spontaneous carbamate decay. Modern chemistry does not assert equivalence
    with obsolete MetaCyc peracid steps.
  accessed_at: '2026-12-11T21:21:14Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY0-1471; MetaCyc:CPLX0-1962; MetaCyc:EG12345-MONOMER; MetaCyc:RXN0-5222;
    MetaCyc:RXN-8974; UniProtKB:P75893; UniProtKB:P75898; UniProtKB:P75897; UniProtKB:P0AFQ5;
    UniProtKB:P39831; UniProtKB:P75894; PMID:20369853; PMID:20400551; PMID:28661684;
    PMID:33839153; PMID:23143235; RHEA:21622; RHEA:31588; RHEA:31604; RHEA:15650;
    RHEA:34948; RHEA:26440; RHEA:15649; RHEA:21620; RHEA:26438; RHEA:31587; RHEA:31603;
    RHEA:34947; PMID:21349860
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Reviewed RutA/B/C/E/F and YdfG reference identities are distinct from partially
    purified RutF, Fre-substituted RutA assays, the 2012 SeMet TEV-cleaved RutC structure,
    the 2021 C-terminal His6 RutC preparation and XL1Blue untagged YdfG structure.
    The 2021 BL21 versus BL21-AI wording is retained. RutC solution trimer is qualified
    without inventing a stable external complex identifier.
  accessed_at: '2026-12-11T21:21:14Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY0-1471; MetaCyc:CPLX0-1962; MetaCyc:EG12345-MONOMER; MetaCyc:RXN0-5222;
    MetaCyc:RXN-8974; UniProtKB:P75893; UniProtKB:P75898; UniProtKB:P75897; UniProtKB:P0AFQ5;
    UniProtKB:P39831; UniProtKB:P75894; PMID:20369853; PMID:20400551; PMID:28661684;
    PMID:33839153; PMID:23143235; RHEA:21622; RHEA:31588; RHEA:31604; RHEA:15650;
    RHEA:34948; RHEA:26440; RHEA:15649; RHEA:21620; RHEA:26438; RHEA:31587; RHEA:31603;
    RHEA:34947; PMID:21349860
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: RutA isotope experiments and FMN-N5-oxide trapping support distinct observed
    chemical outcomes. RutB/YdfG coupled endpoints support terminal reduction without
    direct capture of every intermediate. RutC increases apparent Vmax above spontaneous
    background; R104A equals background, and apparent Km is versus ureidoacrylate
    supply. Structural RutC trimer and YdfG tetramer have source-specific preparations.
    NCM3722 polarity complementation supports active RutC/RutD dispensability under
    tested conditions.
  accessed_at: '2026-12-11T21:21:14Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY0-1471; MetaCyc:CPLX0-1962; MetaCyc:EG12345-MONOMER; MetaCyc:RXN0-5222;
    MetaCyc:RXN-8974; UniProtKB:P75893; UniProtKB:P75898; UniProtKB:P75897; UniProtKB:P0AFQ5;
    UniProtKB:P39831; UniProtKB:P75894; PMID:20369853; PMID:20400551; PMID:28661684;
    PMID:33839153; PMID:23143235; RHEA:21622; RHEA:31588; RHEA:31604; RHEA:15650;
    RHEA:34948; RHEA:26440; RHEA:15649; RHEA:21620; RHEA:26438; RHEA:31587; RHEA:31603;
    RHEA:34947; PMID:21349860
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Two articles are read through derived CBORG Tavily extraction with selected
    original figures, not original full-text recovery. RutC 2021 figure pixels and
    supplements were not inspected. The 2021 uridine concentration conflicts between
    5 mM and 0.5 mM; exact fusion/donor details remain unresolved where absent. RutE
    NADPH specificity and FMN occupancy, RutD carbamate catalysis and physiological
    YdfG/RutE flux partition remain unmeasured.
  accessed_at: '2026-12-11T21:21:14Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/uracil-degradation-iii.yaml; pages/records/MetaCyc_PWY0-1471.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T21:21:14Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 53 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/uracil-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T21:21:14Z'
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
  summary: Reviewed RutA/B/C/E/F and YdfG reference identities are distinct from partially
    purified RutF, Fre-substituted RutA assays, the 2012 SeMet TEV-cleaved RutC structure,
    the 2021 C-terminal His6 RutC preparation and XL1Blue untagged YdfG structure.
    The 2021 BL21 versus BL21-AI wording is retained. RutC solution trimer is qualified
    without inventing a stable external complex identifier.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY0-1471
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Six directed equations and 33 material roles independently balance using
    Rhea 142 and ChEBI 255. Six handoffs include FMN recycling and branching from
    RutB cleavage. RutA is net chemistry, not an elementary event. Explicit carbamate
    is retained and the alternative net RutB reaction is excluded to avoid double
    counting spontaneous carbamate decay. Modern chemistry does not assert equivalence
    with obsolete MetaCyc peracid steps.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-1471
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: RutA isotope experiments and FMN-N5-oxide trapping support distinct observed
    chemical outcomes. RutB/YdfG coupled endpoints support terminal reduction without
    direct capture of every intermediate. RutC increases apparent Vmax above spontaneous
    background; R104A equals background, and apparent Km is versus ureidoacrylate
    supply. Structural RutC trimer and YdfG tetramer have source-specific preparations.
    NCM3722 polarity complementation supports active RutC/RutD dispensability under
    tested conditions.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY0-1471
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 53 original edges, native participants, reactions and source mapping
    remain, with source-level chemistry checks and one verified four-copy YdfG coefficient.
    Eight unsupported reference-organism assay-taxon assignments are removed. Direct,
    coupled, genetic, source-annotation and inferred evidence tiers remain separate.
    The new YdfG structural reference does not transfer L-serine kinetic constants
    to malonate-semialdehyde reduction.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reviewed RutA/B/C/E/F and YdfG reference identities are distinct from partially
      purified RutF, Fre-substituted RutA assays, the 2012 SeMet TEV-cleaved RutC
      structure, the 2021 C-terminal His6 RutC preparation and XL1Blue untagged YdfG
      structure. The 2021 BL21 versus BL21-AI wording is retained. RutC solution trimer
      is qualified without inventing a stable external complex identifier.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Six directed equations and 33 material roles independently balance using
      Rhea 142 and ChEBI 255. Six handoffs include FMN recycling and branching from
      RutB cleavage. RutA is net chemistry, not an elementary event. Explicit carbamate
      is retained and the alternative net RutB reaction is excluded to avoid double
      counting spontaneous carbamate decay. Modern chemistry does not assert equivalence
      with obsolete MetaCyc peracid steps.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 53 original edges, native participants, reactions and source mapping
      remain, with source-level chemistry checks and one verified four-copy YdfG coefficient.
      Eight unsupported reference-organism assay-taxon assignments are removed. Direct,
      coupled, genetic, source-annotation and inferred evidence tiers remain separate.
      The new YdfG structural reference does not transfer L-serine kinetic constants
      to malonate-semialdehyde reduction.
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
  - MetaCyc:PWY0-1471
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Two articles are read through derived CBORG Tavily extraction with selected
    original figures, not original full-text recovery. RutC 2021 figure pixels and
    supplements were not inspected. The 2021 uridine concentration conflicts between
    5 mM and 0.5 mM; exact fusion/donor details remain unresolved where absent. RutE
    NADPH specificity and FMN occupancy, RutD carbamate catalysis and physiological
    YdfG/RutE flux partition remain unmeasured.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY0-1471
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-1471
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Two articles are read through derived CBORG Tavily extraction with selected original
  figures, not original full-text recovery. RutC 2021 figure pixels and supplements
  were not inspected. The 2021 uridine concentration conflicts between 5 mM and 0.5
  mM; exact fusion/donor details remain unresolved where absent. RutE NADPH specificity
  and FMN occupancy, RutD carbamate catalysis and physiological YdfG/RutE flux partition
  remain unmeasured.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 112 original
  edges are retained, with one construct-specific Gsk potassium relation added. Nine
  equations and 47 material roles independently balance; nine handoffs and four assembly
  coefficients retain source scope. The recovered PathBank OWL directly labels its
  opaque IMP input. Gsk assay, crystal, inhibition and transcriptional regulation
  evidence remains conditional. Rut net chemistry, explicit intermediates, coupled
  RutC measurements, spontaneous reactions, YdfG structure and inferred RutE are distinguished.
  Source access, construct and growth-condition limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
- This observation corrects typography in the linked predecessor, including a spurious
  degree symbol before C-terminal. The complete preceding assessment and unchanged
  input hashes were rechecked; no maintained record, verdict or test result changed.
  The predecessor remains immutable.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261211T212114Z-uracil-bacteria-causal-graph
  relationship: supersedes
```
