# Scientific self-review of Saccharomyces cerevisiae mevalonate synthesis and regulation

- Review: 20261212T101336Z-mevalonate-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:28Z
- Finished UTC: 2026-12-12T10:13:36Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

77 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_IPPSYN-PWY | data/pathways/mevalonate-pathway.yaml | maintained | mevalonate pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_IPPSYN-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_IPPSYN-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_IPPSYN-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_IPPSYN-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_IPPSYN-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_IPPSYN-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_IPPSYN-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_IPPSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_IPPSYN-PWY | All ten original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch60/kgx | passed | True | gomodel:YeastPathways_IPPSYN-PWY | All 77 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_IPPSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_IPPSYN-PWY.

Eight original protein mapping pairs and all original activity identities are retained. The 2026 mevalonate kinase construct has a verified 25-residue N-terminal His6/TEV extension followed by the exact 443-residue P07277 sequence, with no reported cleavage. The 2014 PMK coding sequences translate exactly to the 451-residue P24521 reference before vector tag addition. The 2018 ERG10 construct has an 11-residue extension and exact P41338 sequence; C91A is the single reported mutant difference. Commercial baker yeast HMGS and older yeast genetics remain distinct from sequence-verified S288c proteins.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_IPPSYN-PWY.

Seven directed equations and 32 material roles balance against independently inspected Rhea 142 and ChEBI 255 assertions. The HMG-CoA reductase synthesis direction is reverse to its Rhea master and consumes two NADPH and two protons. Six new handoffs connect actual shared intermediates. Original GO-CAM facts retain their rule-inference evidence tier; the previously quarantined HMG cytosolic activity is not restored.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_IPPSYN-PWY.

Five ATP-competitive mevalonate kinase inhibition edges preserve inhibitor-specific Ki means and errors, assay magnesium and substrate conditions, and the tagged construct; assay temperature is not reported. Two HMGS inhibition edges distinguish pH-dependent acetoacetyl-CoA substrate inhibition and mixed CoA inhibition. Magnesium enhances optical signal in the HMGS assay without directly activating that enzyme. PMK experiments separately support magnesium preference and weaker manganese activity. Purified ERG10, MVD and MK preparation-specific assemblies are described without invented complex identifiers. HMG1/HMG2 deletion phenotypes, activity and conditional endogenous versus overexpression localization remain separated.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_IPPSYN-PWY.

All 63 original edges remain, with six handoffs, seven inhibition edges and one PMK magnesium relation bringing the graph to 77. Exact reaction direction, stoichiometry, regulator identity and stereochemistry were checked. Every reference hash has a selected source object. Complete and focused primary reading includes original scans and derived OCR with their provenance distinguished; structural sequence assertions are checked against original RCSB entry and polymer objects.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_IPPSYN-PWY.

The 1991 crude-extract MK experiments do not independently establish ATP-competitive inhibition. The 2026 supplement and some historical articles remain unavailable or abstract-only. HMGS product-inhibition assays used DL-HMG-CoA and are not generalized to a stereospecific product edge. Historical HMG knockout strains, semi-anaerobic Hmg2 localization, truncated GFP fusions and overexpression experiments do not establish universal native localization or physiological flux. No intracellular inhibitor concentration or native metal occupancy is inferred.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_IPPSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_IPPSYN-PWY; UniProtKB:P41338; UniProtKB:P07277; UniProtKB:P15496; UniProtKB:P12684; UniProtKB:P24521; UniProtKB:P12683; UniProtKB:P32377; UniProtKB:P54839; RHEA:10188; RHEA:15989; RHEA:16341; RHEA:17065; RHEA:21036; RHEA:23284; RHEA:23732; PMID:2681212; PMID:2223785; PMID:7908830; PMID:7989303; PMID:29372902; PMID:4561617; PMID:4561618; PMID:3526336; PMID:3065625; PMID:8744950; PMID:1645230; PMID:42754161; PMID:1846667; PMID:24475236; PMID:15169949; PMID:9244250; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Seven directed equations and 32 material roles balance against independently inspected Rhea 142 and ChEBI 255 assertions. The HMG-CoA reductase synthesis direction is reverse to its Rhea master and consumes two NADPH and two protons. Six new handoffs connect actual shared intermediates. Original GO-CAM facts retain their rule-inference evidence tier; the previously quarantined HMG cytosolic activity is not restored. |
| identity | gomodel:YeastPathways_IPPSYN-PWY; UniProtKB:P41338; UniProtKB:P07277; UniProtKB:P15496; UniProtKB:P12684; UniProtKB:P24521; UniProtKB:P12683; UniProtKB:P32377; UniProtKB:P54839; RHEA:10188; RHEA:15989; RHEA:16341; RHEA:17065; RHEA:21036; RHEA:23284; RHEA:23732; PMID:2681212; PMID:2223785; PMID:7908830; PMID:7989303; PMID:29372902; PMID:4561617; PMID:4561618; PMID:3526336; PMID:3065625; PMID:8744950; PMID:1645230; PMID:42754161; PMID:1846667; PMID:24475236; PMID:15169949; PMID:9244250; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eight original protein mapping pairs and all original activity identities are retained. The 2026 mevalonate kinase construct has a verified 25-residue N-terminal His6/TEV extension followed by the exact 443-residue P07277 sequence, with no reported cleavage. The 2014 PMK coding sequences translate exactly to the 451-residue P24521 reference before vector tag addition. The 2018 ERG10 construct has an 11-residue extension and exact P41338 sequence; C91A is the single reported mutant difference. Commercial baker yeast HMGS and older yeast genetics remain distinct from sequence-verified S288c proteins. |
| primary | gomodel:YeastPathways_IPPSYN-PWY; UniProtKB:P41338; UniProtKB:P07277; UniProtKB:P15496; UniProtKB:P12684; UniProtKB:P24521; UniProtKB:P12683; UniProtKB:P32377; UniProtKB:P54839; RHEA:10188; RHEA:15989; RHEA:16341; RHEA:17065; RHEA:21036; RHEA:23284; RHEA:23732; PMID:2681212; PMID:2223785; PMID:7908830; PMID:7989303; PMID:29372902; PMID:4561617; PMID:4561618; PMID:3526336; PMID:3065625; PMID:8744950; PMID:1645230; PMID:42754161; PMID:1846667; PMID:24475236; PMID:15169949; PMID:9244250; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five ATP-competitive mevalonate kinase inhibition edges preserve inhibitor-specific Ki means and errors, assay magnesium and substrate conditions, and the tagged construct; assay temperature is not reported. Two HMGS inhibition edges distinguish pH-dependent acetoacetyl-CoA substrate inhibition and mixed CoA inhibition. Magnesium enhances optical signal in the HMGS assay without directly activating that enzyme. PMK experiments separately support magnesium preference and weaker manganese activity. Purified ERG10, MVD and MK preparation-specific assemblies are described without invented complex identifiers. HMG1/HMG2 deletion phenotypes, activity and conditional endogenous versus overexpression localization remain separated. |
| boundaries | gomodel:YeastPathways_IPPSYN-PWY; UniProtKB:P41338; UniProtKB:P07277; UniProtKB:P15496; UniProtKB:P12684; UniProtKB:P24521; UniProtKB:P12683; UniProtKB:P32377; UniProtKB:P54839; RHEA:10188; RHEA:15989; RHEA:16341; RHEA:17065; RHEA:21036; RHEA:23284; RHEA:23732; PMID:2681212; PMID:2223785; PMID:7908830; PMID:7989303; PMID:29372902; PMID:4561617; PMID:4561618; PMID:3526336; PMID:3065625; PMID:8744950; PMID:1645230; PMID:42754161; PMID:1846667; PMID:24475236; PMID:15169949; PMID:9244250; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 1991 crude-extract MK experiments do not independently establish ATP-competitive inhibition. The 2026 supplement and some historical articles remain unavailable or abstract-only. HMGS product-inhibition assays used DL-HMG-CoA and are not generalized to a stereospecific product edge. Historical HMG knockout strains, semi-anaerobic Hmg2 localization, truncated GFP fusions and overexpression experiments do not establish universal native localization or physiological flux. No intracellular inhibitor concentration or native metal occupancy is inferred. |
| projection | data/pathways/mevalonate-pathway.yaml; pages/records/gomodel_YeastPathways_IPPSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 77 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mevalonate-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1991 crude-extract MK experiments do not independently establish ATP-competitive inhibition. The 2026 supplement and some historical articles remain unavailable or abstract-only. HMGS product-inhibition assays used DL-HMG-CoA and are not generalized to a stereospecific product edge. Historical HMG knockout strains, semi-anaerobic Hmg2 localization, truncated GFP fusions and overexpression experiments do not establish universal native localization or physiological flux. No intracellular inhibitor concentration or native metal occupancy is inferred.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 101 final edges include 42 material roles, eight handoffs and seven inhibition edges. Nine directed equations were balanced against Rhea and ChEBI. Mevalonate kinase ATP-competitive inhibition retains the exact N-terminal construct and assay scope; HMG-CoA synthase inhibition retains its commercial-yeast preparation and pH dependence. PMK magnesium dependence is separated from weaker manganese activity. ERG20 tagging alters reported kinetics; the same protein supports the C5-to-C10-to-C15 sequence. All ten original mappings remain.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101336Z-mevalonate-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae mevalonate synthesis and
  regulation
started_at: '2026-12-12T09:27:28Z'
finished_at: '2026-12-12T10:13:36Z'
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
summary: 77 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/mevalonate-pathway.yaml
    sha256: b25b97a6d8b2c8f51c42657a709ca63d9a820c4498f8733853fdcc28c2d6290a
    role: target
  - path: research/causal_graphs/2026-12-10/mevalonate-yeast-sources.json
    sha256: 52e33b347c50ca596e2eba0edf28e2d00d9623adb5b0c7b27c651f9ed16a03b8
    role: context
  - path: research/causal_graphs/2026-12-10/sixtieth-batch-authority-additions.json
    sha256: f8d3ab1f9e127f2d13dc932281453c737f5eca77e6e36aa2e38920a648a032d3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_IPPSYN-PWY
  path: data/pathways/mevalonate-pathway.yaml
  label: mevalonate pathway
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mevalonate-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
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
  - gomodel:YeastPathways_IPPSYN-PWY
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
  - gomodel:YeastPathways_IPPSYN-PWY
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
  - gomodel:YeastPathways_IPPSYN-PWY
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
  - gomodel:YeastPathways_IPPSYN-PWY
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
  - gomodel:YeastPathways_IPPSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All ten original mapping pairs preserved; all unrelated parsed export rows
    preserved.
  target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch60/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch60/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 77 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_IPPSYN-PWY; UniProtKB:P41338; UniProtKB:P07277;
    UniProtKB:P15496; UniProtKB:P12684; UniProtKB:P24521; UniProtKB:P12683; UniProtKB:P32377;
    UniProtKB:P54839; RHEA:10188; RHEA:15989; RHEA:16341; RHEA:17065; RHEA:21036;
    RHEA:23284; RHEA:23732; PMID:2681212; PMID:2223785; PMID:7908830; PMID:7989303;
    PMID:29372902; PMID:4561617; PMID:4561618; PMID:3526336; PMID:3065625; PMID:8744950;
    PMID:1645230; PMID:42754161; PMID:1846667; PMID:24475236; PMID:15169949; PMID:9244250
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Seven directed equations and 32 material roles balance against independently
    inspected Rhea 142 and ChEBI 255 assertions. The HMG-CoA reductase synthesis direction
    is reverse to its Rhea master and consumes two NADPH and two protons. Six new
    handoffs connect actual shared intermediates. Original GO-CAM facts retain their
    rule-inference evidence tier; the previously quarantined HMG cytosolic activity
    is not restored.
  accessed_at: '2026-12-12T10:13:36Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_IPPSYN-PWY; UniProtKB:P41338; UniProtKB:P07277;
    UniProtKB:P15496; UniProtKB:P12684; UniProtKB:P24521; UniProtKB:P12683; UniProtKB:P32377;
    UniProtKB:P54839; RHEA:10188; RHEA:15989; RHEA:16341; RHEA:17065; RHEA:21036;
    RHEA:23284; RHEA:23732; PMID:2681212; PMID:2223785; PMID:7908830; PMID:7989303;
    PMID:29372902; PMID:4561617; PMID:4561618; PMID:3526336; PMID:3065625; PMID:8744950;
    PMID:1645230; PMID:42754161; PMID:1846667; PMID:24475236; PMID:15169949; PMID:9244250
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eight original protein mapping pairs and all original activity identities
    are retained. The 2026 mevalonate kinase construct has a verified 25-residue N-terminal
    His6/TEV extension followed by the exact 443-residue P07277 sequence, with no
    reported cleavage. The 2014 PMK coding sequences translate exactly to the 451-residue
    P24521 reference before vector tag addition. The 2018 ERG10 construct has an 11-residue
    extension and exact P41338 sequence; C91A is the single reported mutant difference.
    Commercial baker yeast HMGS and older yeast genetics remain distinct from sequence-verified
    S288c proteins.
  accessed_at: '2026-12-12T10:13:36Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_IPPSYN-PWY; UniProtKB:P41338; UniProtKB:P07277;
    UniProtKB:P15496; UniProtKB:P12684; UniProtKB:P24521; UniProtKB:P12683; UniProtKB:P32377;
    UniProtKB:P54839; RHEA:10188; RHEA:15989; RHEA:16341; RHEA:17065; RHEA:21036;
    RHEA:23284; RHEA:23732; PMID:2681212; PMID:2223785; PMID:7908830; PMID:7989303;
    PMID:29372902; PMID:4561617; PMID:4561618; PMID:3526336; PMID:3065625; PMID:8744950;
    PMID:1645230; PMID:42754161; PMID:1846667; PMID:24475236; PMID:15169949; PMID:9244250
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five ATP-competitive mevalonate kinase inhibition edges preserve inhibitor-specific
    Ki means and errors, assay magnesium and substrate conditions, and the tagged
    construct; assay temperature is not reported. Two HMGS inhibition edges distinguish
    pH-dependent acetoacetyl-CoA substrate inhibition and mixed CoA inhibition. Magnesium
    enhances optical signal in the HMGS assay without directly activating that enzyme.
    PMK experiments separately support magnesium preference and weaker manganese activity.
    Purified ERG10, MVD and MK preparation-specific assemblies are described without
    invented complex identifiers. HMG1/HMG2 deletion phenotypes, activity and conditional
    endogenous versus overexpression localization remain separated.
  accessed_at: '2026-12-12T10:13:36Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_IPPSYN-PWY; UniProtKB:P41338; UniProtKB:P07277;
    UniProtKB:P15496; UniProtKB:P12684; UniProtKB:P24521; UniProtKB:P12683; UniProtKB:P32377;
    UniProtKB:P54839; RHEA:10188; RHEA:15989; RHEA:16341; RHEA:17065; RHEA:21036;
    RHEA:23284; RHEA:23732; PMID:2681212; PMID:2223785; PMID:7908830; PMID:7989303;
    PMID:29372902; PMID:4561617; PMID:4561618; PMID:3526336; PMID:3065625; PMID:8744950;
    PMID:1645230; PMID:42754161; PMID:1846667; PMID:24475236; PMID:15169949; PMID:9244250
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 1991 crude-extract MK experiments do not independently establish ATP-competitive
    inhibition. The 2026 supplement and some historical articles remain unavailable
    or abstract-only. HMGS product-inhibition assays used DL-HMG-CoA and are not generalized
    to a stereospecific product edge. Historical HMG knockout strains, semi-anaerobic
    Hmg2 localization, truncated GFP fusions and overexpression experiments do not
    establish universal native localization or physiological flux. No intracellular
    inhibitor concentration or native metal occupancy is inferred.
  accessed_at: '2026-12-12T10:13:36Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mevalonate-pathway.yaml; pages/records/gomodel_YeastPathways_IPPSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:13:36Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 77 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mevalonate-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:13:36Z'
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
  summary: Eight original protein mapping pairs and all original activity identities
    are retained. The 2026 mevalonate kinase construct has a verified 25-residue N-terminal
    His6/TEV extension followed by the exact 443-residue P07277 sequence, with no
    reported cleavage. The 2014 PMK coding sequences translate exactly to the 451-residue
    P24521 reference before vector tag addition. The 2018 ERG10 construct has an 11-residue
    extension and exact P41338 sequence; C91A is the single reported mutant difference.
    Commercial baker yeast HMGS and older yeast genetics remain distinct from sequence-verified
    S288c proteins.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Seven directed equations and 32 material roles balance against independently
    inspected Rhea 142 and ChEBI 255 assertions. The HMG-CoA reductase synthesis direction
    is reverse to its Rhea master and consumes two NADPH and two protons. Six new
    handoffs connect actual shared intermediates. Original GO-CAM facts retain their
    rule-inference evidence tier; the previously quarantined HMG cytosolic activity
    is not restored.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Five ATP-competitive mevalonate kinase inhibition edges preserve inhibitor-specific
    Ki means and errors, assay magnesium and substrate conditions, and the tagged
    construct; assay temperature is not reported. Two HMGS inhibition edges distinguish
    pH-dependent acetoacetyl-CoA substrate inhibition and mixed CoA inhibition. Magnesium
    enhances optical signal in the HMGS assay without directly activating that enzyme.
    PMK experiments separately support magnesium preference and weaker manganese activity.
    Purified ERG10, MVD and MK preparation-specific assemblies are described without
    invented complex identifiers. HMG1/HMG2 deletion phenotypes, activity and conditional
    endogenous versus overexpression localization remain separated.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 63 original edges remain, with six handoffs, seven inhibition edges
    and one PMK magnesium relation bringing the graph to 77. Exact reaction direction,
    stoichiometry, regulator identity and stereochemistry were checked. Every reference
    hash has a selected source object. Complete and focused primary reading includes
    original scans and derived OCR with their provenance distinguished; structural
    sequence assertions are checked against original RCSB entry and polymer objects.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Eight original protein mapping pairs and all original activity identities
      are retained. The 2026 mevalonate kinase construct has a verified 25-residue
      N-terminal His6/TEV extension followed by the exact 443-residue P07277 sequence,
      with no reported cleavage. The 2014 PMK coding sequences translate exactly to
      the 451-residue P24521 reference before vector tag addition. The 2018 ERG10
      construct has an 11-residue extension and exact P41338 sequence; C91A is the
      single reported mutant difference. Commercial baker yeast HMGS and older yeast
      genetics remain distinct from sequence-verified S288c proteins.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Seven directed equations and 32 material roles balance against independently
      inspected Rhea 142 and ChEBI 255 assertions. The HMG-CoA reductase synthesis
      direction is reverse to its Rhea master and consumes two NADPH and two protons.
      Six new handoffs connect actual shared intermediates. Original GO-CAM facts
      retain their rule-inference evidence tier; the previously quarantined HMG cytosolic
      activity is not restored.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 63 original edges remain, with six handoffs, seven inhibition edges
      and one PMK magnesium relation bringing the graph to 77. Exact reaction direction,
      stoichiometry, regulator identity and stereochemistry were checked. Every reference
      hash has a selected source object. Complete and focused primary reading includes
      original scans and derived OCR with their provenance distinguished; structural
      sequence assertions are checked against original RCSB entry and polymer objects.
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
  - gomodel:YeastPathways_IPPSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The 1991 crude-extract MK experiments do not independently establish ATP-competitive
    inhibition. The 2026 supplement and some historical articles remain unavailable
    or abstract-only. HMGS product-inhibition assays used DL-HMG-CoA and are not generalized
    to a stereospecific product edge. Historical HMG knockout strains, semi-anaerobic
    Hmg2 localization, truncated GFP fusions and overexpression experiments do not
    establish universal native localization or physiological flux. No intracellular
    inhibitor concentration or native metal occupancy is inferred.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_IPPSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 1991 crude-extract MK experiments do not independently establish ATP-competitive
  inhibition. The 2026 supplement and some historical articles remain unavailable
  or abstract-only. HMGS product-inhibition assays used DL-HMG-CoA and are not generalized
  to a stereospecific product edge. Historical HMG knockout strains, semi-anaerobic
  Hmg2 localization, truncated GFP fusions and overexpression experiments do not establish
  universal native localization or physiological flux. No intracellular inhibitor
  concentration or native metal occupancy is inferred.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 101 final edges include
  42 material roles, eight handoffs and seven inhibition edges. Nine directed equations
  were balanced against Rhea and ChEBI. Mevalonate kinase ATP-competitive inhibition
  retains the exact N-terminal construct and assay scope; HMG-CoA synthase inhibition
  retains its commercial-yeast preparation and pH dependence. PMK magnesium dependence
  is separated from weaker manganese activity. ERG20 tagging alters reported kinetics;
  the same protein supports the C5-to-C10-to-C15 sequence. All ten original mappings
  remain.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
