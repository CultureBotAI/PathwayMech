# Scientific self-review of Saccharomyces cerevisiae trans-trans-farnesyl diphosphate synthesis

- Review: 20261212T101336Z-farnesyl-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:30Z
- Finished UTC: 2026-12-12T10:13:36Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

24 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5123 | data/pathways/trans-trans-farnesyl-diphosphate-biosynthesis.yaml | maintained | trans, trans-farnesyl diphosphate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5123 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5123 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5123 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5123 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5123 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_PWY-5123 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-5123 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5123 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5123 | All ten original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch60/kgx | passed | True | gomodel:YeastPathways_PWY-5123 | All 24 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5123 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-5123.

The two original protein mapping pairs and three activity nodes retain exact identities. IDI1 and ERG20 reference proteins are separated from historical cloning and recombinant preparations. The 1989 abstract reports a 342-residue ERG20 sequence, which is not asserted identical to the modern 352-residue reference. The 1994 kinetic experiments distinguish the C-terminal EEF-tagged preparation from wild type.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY-5123.

Two prenyl-transfer equations plus the shared isomerase comparison yield three balanced directions and ten material roles. ERG20 supports consecutive C5-to-C10 and C10-to-C15 condensations; no separate yeast geranyl-diphosphate synthase is invented. Both material handoffs remain. The diphosphate product is corrected to the independently verified charged CHEBI:33019 species, with reaction protons balanced.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY-5123.

Complete 1994 ERG20 experiments support GPP plus IPP kinetics and preparation-specific homodimerization. The EEF tag changes IPP Km from 3.4 to 48 micromolar and turnover from 1.6 to 0.13 per second, so tagged and untagged values remain distinct. The displayed assay does not directly measure the first DMAPP condensation. IDI1 cloning, purified native and recombinant enzyme and mutagenesis sources are retained at their inspected abstract scope. ERG20 mutant geraniol excretion is not interpreted as a separate normal biosynthetic enzyme.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-5123.

All 24 original edges and both handoffs are retained and re-evidenced. Source GO-CAM activity facts, exact directed chemistry, modern sequence identities and primary experimental boundaries are explicitly separated. All original mapping pairs remain and every selected reference hash resolves to a retained source object. The native pathway includes three activities even though the two prenyl transfers share one protein.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY-5123.

The 1994 ERG20 assay temperature is not stated, and its binding-order discussion cites earlier work rather than directly measuring order here. Historical sequence discrepancies are not silently repaired. Some IDI1 sources remain abstract-only, imported localization is rule-inferred, and by-similarity metal annotations do not establish native occupancy. No universal tag-free kinetics, exact intracellular flux or additional protein complex identifier is asserted.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5123.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-5123; UniProtKB:P15496; UniProtKB:P08524; RHEA:19361; RHEA:22408; RHEA:23284; PMID:2681212; PMID:2223785; PMID:7908830; PMID:2681213; PMID:8096487; PMID:8159703; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Two prenyl-transfer equations plus the shared isomerase comparison yield three balanced directions and ten material roles. ERG20 supports consecutive C5-to-C10 and C10-to-C15 condensations; no separate yeast geranyl-diphosphate synthase is invented. Both material handoffs remain. The diphosphate product is corrected to the independently verified charged CHEBI:33019 species, with reaction protons balanced. |
| identity | gomodel:YeastPathways_PWY-5123; UniProtKB:P15496; UniProtKB:P08524; RHEA:19361; RHEA:22408; RHEA:23284; PMID:2681212; PMID:2223785; PMID:7908830; PMID:2681213; PMID:8096487; PMID:8159703; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The two original protein mapping pairs and three activity nodes retain exact identities. IDI1 and ERG20 reference proteins are separated from historical cloning and recombinant preparations. The 1989 abstract reports a 342-residue ERG20 sequence, which is not asserted identical to the modern 352-residue reference. The 1994 kinetic experiments distinguish the C-terminal EEF-tagged preparation from wild type. |
| primary | gomodel:YeastPathways_PWY-5123; UniProtKB:P15496; UniProtKB:P08524; RHEA:19361; RHEA:22408; RHEA:23284; PMID:2681212; PMID:2223785; PMID:7908830; PMID:2681213; PMID:8096487; PMID:8159703; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete 1994 ERG20 experiments support GPP plus IPP kinetics and preparation-specific homodimerization. The EEF tag changes IPP Km from 3.4 to 48 micromolar and turnover from 1.6 to 0.13 per second, so tagged and untagged values remain distinct. The displayed assay does not directly measure the first DMAPP condensation. IDI1 cloning, purified native and recombinant enzyme and mutagenesis sources are retained at their inspected abstract scope. ERG20 mutant geraniol excretion is not interpreted as a separate normal biosynthetic enzyme. |
| boundaries | gomodel:YeastPathways_PWY-5123; UniProtKB:P15496; UniProtKB:P08524; RHEA:19361; RHEA:22408; RHEA:23284; PMID:2681212; PMID:2223785; PMID:7908830; PMID:2681213; PMID:8096487; PMID:8159703; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 1994 ERG20 assay temperature is not stated, and its binding-order discussion cites earlier work rather than directly measuring order here. Historical sequence discrepancies are not silently repaired. Some IDI1 sources remain abstract-only, imported localization is rule-inferred, and by-similarity metal annotations do not establish native occupancy. No universal tag-free kinetics, exact intracellular flux or additional protein complex identifier is asserted. |
| projection | data/pathways/trans-trans-farnesyl-diphosphate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-5123.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 24 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/farnesyl-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1994 ERG20 assay temperature is not stated, and its binding-order discussion cites earlier work rather than directly measuring order here. Historical sequence discrepancies are not silently repaired. Some IDI1 sources remain abstract-only, imported localization is rule-inferred, and by-similarity metal annotations do not establish native occupancy. No universal tag-free kinetics, exact intracellular flux or additional protein complex identifier is asserted.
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
review_id: 20261212T101336Z-farnesyl-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae trans-trans-farnesyl diphosphate
  synthesis
started_at: '2026-12-12T09:27:30Z'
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
summary: 24 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/trans-trans-farnesyl-diphosphate-biosynthesis.yaml
    sha256: ef376a0e08098eb9981afb2715646b36f085c3e10ce7eee910ae64672f9be652
    role: target
  - path: research/causal_graphs/2026-12-10/farnesyl-yeast-sources.json
    sha256: f8ffd191e64583c19e1ac5ec515fe6a475064ed147047caef702fffcb9139b41
    role: context
  - path: research/causal_graphs/2026-12-10/sixtieth-batch-authority-additions.json
    sha256: f8d3ab1f9e127f2d13dc932281453c737f5eca77e6e36aa2e38920a648a032d3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-5123
  path: data/pathways/trans-trans-farnesyl-diphosphate-biosynthesis.yaml
  label: trans, trans-farnesyl diphosphate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/trans-trans-farnesyl-diphosphate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5123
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
  - gomodel:YeastPathways_PWY-5123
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
  - gomodel:YeastPathways_PWY-5123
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
  - gomodel:YeastPathways_PWY-5123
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
  - gomodel:YeastPathways_PWY-5123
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
  - gomodel:YeastPathways_PWY-5123
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-5123
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-5123
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-5123
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All ten original mapping pairs preserved; all unrelated parsed export rows
    preserved.
  target_ids:
  - gomodel:YeastPathways_PWY-5123
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch60/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch60/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 24 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-5123
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5123
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-5123; UniProtKB:P15496; UniProtKB:P08524; RHEA:19361;
    RHEA:22408; RHEA:23284; PMID:2681212; PMID:2223785; PMID:7908830; PMID:2681213;
    PMID:8096487; PMID:8159703
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Two prenyl-transfer equations plus the shared isomerase comparison yield
    three balanced directions and ten material roles. ERG20 supports consecutive C5-to-C10
    and C10-to-C15 condensations; no separate yeast geranyl-diphosphate synthase is
    invented. Both material handoffs remain. The diphosphate product is corrected
    to the independently verified charged CHEBI:33019 species, with reaction protons
    balanced.
  accessed_at: '2026-12-12T10:13:36Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY-5123; UniProtKB:P15496; UniProtKB:P08524; RHEA:19361;
    RHEA:22408; RHEA:23284; PMID:2681212; PMID:2223785; PMID:7908830; PMID:2681213;
    PMID:8096487; PMID:8159703
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The two original protein mapping pairs and three activity nodes retain
    exact identities. IDI1 and ERG20 reference proteins are separated from historical
    cloning and recombinant preparations. The 1989 abstract reports a 342-residue
    ERG20 sequence, which is not asserted identical to the modern 352-residue reference.
    The 1994 kinetic experiments distinguish the C-terminal EEF-tagged preparation
    from wild type.
  accessed_at: '2026-12-12T10:13:36Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-5123; UniProtKB:P15496; UniProtKB:P08524; RHEA:19361;
    RHEA:22408; RHEA:23284; PMID:2681212; PMID:2223785; PMID:7908830; PMID:2681213;
    PMID:8096487; PMID:8159703
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete 1994 ERG20 experiments support GPP plus IPP kinetics and preparation-specific
    homodimerization. The EEF tag changes IPP Km from 3.4 to 48 micromolar and turnover
    from 1.6 to 0.13 per second, so tagged and untagged values remain distinct. The
    displayed assay does not directly measure the first DMAPP condensation. IDI1 cloning,
    purified native and recombinant enzyme and mutagenesis sources are retained at
    their inspected abstract scope. ERG20 mutant geraniol excretion is not interpreted
    as a separate normal biosynthetic enzyme.
  accessed_at: '2026-12-12T10:13:36Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-5123; UniProtKB:P15496; UniProtKB:P08524; RHEA:19361;
    RHEA:22408; RHEA:23284; PMID:2681212; PMID:2223785; PMID:7908830; PMID:2681213;
    PMID:8096487; PMID:8159703
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 1994 ERG20 assay temperature is not stated, and its binding-order discussion
    cites earlier work rather than directly measuring order here. Historical sequence
    discrepancies are not silently repaired. Some IDI1 sources remain abstract-only,
    imported localization is rule-inferred, and by-similarity metal annotations do
    not establish native occupancy. No universal tag-free kinetics, exact intracellular
    flux or additional protein complex identifier is asserted.
  accessed_at: '2026-12-12T10:13:36Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/trans-trans-farnesyl-diphosphate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-5123.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:13:36Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 24 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/farnesyl-yeast-sources.json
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
  summary: The two original protein mapping pairs and three activity nodes retain
    exact identities. IDI1 and ERG20 reference proteins are separated from historical
    cloning and recombinant preparations. The 1989 abstract reports a 342-residue
    ERG20 sequence, which is not asserted identical to the modern 352-residue reference.
    The 1994 kinetic experiments distinguish the C-terminal EEF-tagged preparation
    from wild type.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5123
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Two prenyl-transfer equations plus the shared isomerase comparison yield
    three balanced directions and ten material roles. ERG20 supports consecutive C5-to-C10
    and C10-to-C15 condensations; no separate yeast geranyl-diphosphate synthase is
    invented. Both material handoffs remain. The diphosphate product is corrected
    to the independently verified charged CHEBI:33019 species, with reaction protons
    balanced.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-5123
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete 1994 ERG20 experiments support GPP plus IPP kinetics and preparation-specific
    homodimerization. The EEF tag changes IPP Km from 3.4 to 48 micromolar and turnover
    from 1.6 to 0.13 per second, so tagged and untagged values remain distinct. The
    displayed assay does not directly measure the first DMAPP condensation. IDI1 cloning,
    purified native and recombinant enzyme and mutagenesis sources are retained at
    their inspected abstract scope. ERG20 mutant geraniol excretion is not interpreted
    as a separate normal biosynthetic enzyme.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-5123
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 24 original edges and both handoffs are retained and re-evidenced.
    Source GO-CAM activity facts, exact directed chemistry, modern sequence identities
    and primary experimental boundaries are explicitly separated. All original mapping
    pairs remain and every selected reference hash resolves to a retained source object.
    The native pathway includes three activities even though the two prenyl transfers
    share one protein.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: The two original protein mapping pairs and three activity nodes retain
      exact identities. IDI1 and ERG20 reference proteins are separated from historical
      cloning and recombinant preparations. The 1989 abstract reports a 342-residue
      ERG20 sequence, which is not asserted identical to the modern 352-residue reference.
      The 1994 kinetic experiments distinguish the C-terminal EEF-tagged preparation
      from wild type.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two prenyl-transfer equations plus the shared isomerase comparison yield
      three balanced directions and ten material roles. ERG20 supports consecutive
      C5-to-C10 and C10-to-C15 condensations; no separate yeast geranyl-diphosphate
      synthase is invented. Both material handoffs remain. The diphosphate product
      is corrected to the independently verified charged CHEBI:33019 species, with
      reaction protons balanced.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 24 original edges and both handoffs are retained and re-evidenced.
      Source GO-CAM activity facts, exact directed chemistry, modern sequence identities
      and primary experimental boundaries are explicitly separated. All original mapping
      pairs remain and every selected reference hash resolves to a retained source
      object. The native pathway includes three activities even though the two prenyl
      transfers share one protein.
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
  - gomodel:YeastPathways_PWY-5123
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The 1994 ERG20 assay temperature is not stated, and its binding-order discussion
    cites earlier work rather than directly measuring order here. Historical sequence
    discrepancies are not silently repaired. Some IDI1 sources remain abstract-only,
    imported localization is rule-inferred, and by-similarity metal annotations do
    not establish native occupancy. No universal tag-free kinetics, exact intracellular
    flux or additional protein complex identifier is asserted.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5123
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-5123
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 1994 ERG20 assay temperature is not stated, and its binding-order discussion
  cites earlier work rather than directly measuring order here. Historical sequence
  discrepancies are not silently repaired. Some IDI1 sources remain abstract-only,
  imported localization is rule-inferred, and by-similarity metal annotations do not
  establish native occupancy. No universal tag-free kinetics, exact intracellular
  flux or additional protein complex identifier is asserted.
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
