# Scientific self-review of Saccharomyces cerevisiae dolichyl glucosyl phosphate biosynthesis

- Review: 20261212T101423Z-dolichyl-glucose-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:43Z
- Finished UTC: 2026-12-12T10:14:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

45 edges have balanced chemistry and scoped primary support for Pgm1, Pgm2, Ugp1 and Alg5. The imported YHL012W alternative remains an unverified catalytic assignment and is not counted as a completed causal mechanism.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1565 | data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml | maintained | dolichyl glucosyl phosphate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1565 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1565 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1565 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1565 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1565 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1565 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1565 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1565 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1565 | All nine original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch63/kgx | passed | True | gomodel:YeastPathways_PWY3O-1565 | All 45 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1565 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-1565.

All five original SGD-UniProt mapping pairs remain. BY4741-derived His6 Pgm1/Pgm2, UGP1 complementation strains, recombinant Alg5 and historical commercial yeast phosphoglucomutase retain their own experimental contexts. The current YHL012W protein identity is verified but does not establish catalytic activity.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1565.

Five modeled activities with eighteen material roles and six chemical connections independently balance against Rhea and ChEBI. Alpha-glucose phosphate, diphosphate and dolichyl phosphate ionic forms are explicit. Dolichyl polymers retain variable length and use a checked repeat-index translation; no exact chain length or native Rhea mapping is inferred.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1565.

Inspected recombinant assays support Pgm1, Pgm2 and Alg5 activity; UGP1 complementation and enzyme assays support the UDP-glucose branch. Historical PGM metal depletion/reconstitution supports alternative magnesium and zinc activation without sequence-matching that preparation to modern Pgm2. The active Ugp1 octamer is abstract-supported. Competing Alg5 reporter topologies do not settle catalytic orientation. A computational YHL012W study questions functional conservation without demonstrating inactivity.

### Source and graph coverage

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-1565.

All 45 original edges and five protein mappings remain, with corrected chemistry and source-specific evidence. The historical Alg5 cytosol exclusion is retained. Three chemical connections involving the homology-based YHL012W alternative are explicitly qualified. This unresolved enzyme branch prevents a fully supported graph assessment.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-1565.

YHL012W activity and physiological contribution remain unresolved. Alg5 exact membrane spans, catalytic face and lipid flipping are not demonstrated. Historical preparation identity, similarity-derived Pgm1 magnesium and abstract-only localization or assembly claims retain their limits. A computational substitution is not an experimental loss-of-function result.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1565.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### yhl012w-activity: YHL012W alternative lacks experimentally verified catalytic activity

major / open / confirmed; issue key: dolichyl-glucose-yeast-20261212-yhl012w.

The imported YHL012W branch is supported by homology-based reviewed annotation, while the inspected computational study questions retention of ancestral UDP-glucose pyrophosphorylase activity. Neither source demonstrates an active preparation, inactivity or physiological substitution for Ugp1. The three handoffs through this branch remain conditional model connections.

## Recommended Actions And Acceptance Checks

### resolve-yhl012w-activity

Find and inspect direct YHL012W enzyme, complementation or physiological evidence; retain uncertainty or revise the alternative branch only as the source supports, preserving original import dispositions and review history.

- Verify exact yeast gene, construct, substrates, product identity, positive and negative controls and physiological scope.
- Update through native curation/history, regenerate projections, pass required gates and save a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889; RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141; PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five modeled activities with eighteen material roles and six chemical connections independently balance against Rhea and ChEBI. Alpha-glucose phosphate, diphosphate and dolichyl phosphate ionic forms are explicit. Dolichyl polymers retain variable length and use a checked repeat-index translation; no exact chain length or native Rhea mapping is inferred. |
| identity | gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889; RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141; PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | All five original SGD-UniProt mapping pairs remain. BY4741-derived His6 Pgm1/Pgm2, UGP1 complementation strains, recombinant Alg5 and historical commercial yeast phosphoglucomutase retain their own experimental contexts. The current YHL012W protein identity is verified but does not establish catalytic activity. |
| primary | gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889; RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141; PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Inspected recombinant assays support Pgm1, Pgm2 and Alg5 activity; UGP1 complementation and enzyme assays support the UDP-glucose branch. Historical PGM metal depletion/reconstitution supports alternative magnesium and zinc activation without sequence-matching that preparation to modern Pgm2. The active Ugp1 octamer is abstract-supported. Competing Alg5 reporter topologies do not settle catalytic orientation. A computational YHL012W study questions functional conservation without demonstrating inactivity. |
| boundaries | gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889; RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141; PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | YHL012W activity and physiological contribution remain unresolved. Alg5 exact membrane spans, catalytic face and lipid flipping are not demonstrated. Historical preparation identity, similarity-derived Pgm1 magnesium and abstract-only localization or assembly claims retain their limits. A computational substitution is not an experimental loss-of-function result. |
| projection | data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-1565.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 45 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/dolichyl-glucose-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- YHL012W activity and physiological contribution remain unresolved. Alg5 exact membrane spans, catalytic face and lipid flipping are not demonstrated. Historical preparation identity, similarity-derived Pgm1 magnesium and abstract-only localization or assembly claims retain their limits. A computational substitution is not an experimental loss-of-function result.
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
review_id: 20261212T101423Z-dolichyl-glucose-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae dolichyl glucosyl phosphate
  biosynthesis
started_at: '2026-12-12T09:27:43Z'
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
verdict: needs_curation
scientific_review: true
summary: 45 edges have balanced chemistry and scoped primary support for Pgm1, Pgm2,
  Ugp1 and Alg5. The imported YHL012W alternative remains an unverified catalytic
  assignment and is not counted as a completed causal mechanism.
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
  - path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
    sha256: 7599e366886da65f271f0406e4577cf0b52cf52e2aa025ee44068b0f202f3d24
    role: target
  - path: research/causal_graphs/2026-12-10/dolichyl-glucose-yeast-sources.json
    sha256: 64ad3097f7be2a848e09d0e1d609dd71fa12a31e1e15e9f6a01b2731d741f9b5
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-third-batch-authority-additions.json
    sha256: 181cc1a5c200cca5f8fc432fe6454adb1d1890ec41ab97accbe927eeb4f1fec1
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-1565
  path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
  label: dolichyl glucosyl phosphate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-1565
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
  - gomodel:YeastPathways_PWY3O-1565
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
  - gomodel:YeastPathways_PWY3O-1565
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
  - gomodel:YeastPathways_PWY3O-1565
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
  - gomodel:YeastPathways_PWY3O-1565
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
  - gomodel:YeastPathways_PWY3O-1565
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All nine original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch63/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch63/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 45 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012;
    UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889;
    RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141;
    PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five modeled activities with eighteen material roles and six chemical connections
    independently balance against Rhea and ChEBI. Alpha-glucose phosphate, diphosphate
    and dolichyl phosphate ionic forms are explicit. Dolichyl polymers retain variable
    length and use a checked repeat-index translation; no exact chain length or native
    Rhea mapping is inferred.
  accessed_at: '2026-12-12T10:14:23Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012;
    UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889;
    RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141;
    PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: All five original SGD-UniProt mapping pairs remain. BY4741-derived His6
    Pgm1/Pgm2, UGP1 complementation strains, recombinant Alg5 and historical commercial
    yeast phosphoglucomutase retain their own experimental contexts. The current YHL012W
    protein identity is verified but does not establish catalytic activity.
  accessed_at: '2026-12-12T10:14:23Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012;
    UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889;
    RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141;
    PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Inspected recombinant assays support Pgm1, Pgm2 and Alg5 activity; UGP1
    complementation and enzyme assays support the UDP-glucose branch. Historical PGM
    metal depletion/reconstitution supports alternative magnesium and zinc activation
    without sequence-matching that preparation to modern Pgm2. The active Ugp1 octamer
    is abstract-supported. Competing Alg5 reporter topologies do not settle catalytic
    orientation. A computational YHL012W study questions functional conservation without
    demonstrating inactivity.
  accessed_at: '2026-12-12T10:14:23Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012;
    UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889;
    RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141;
    PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: YHL012W activity and physiological contribution remain unresolved. Alg5
    exact membrane spans, catalytic face and lipid flipping are not demonstrated.
    Historical preparation identity, similarity-derived Pgm1 magnesium and abstract-only
    localization or assembly claims retain their limits. A computational substitution
    is not an experimental loss-of-function result.
  accessed_at: '2026-12-12T10:14:23Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-1565.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:14:23Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 45 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/dolichyl-glucose-yeast-sources.json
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
  summary: All five original SGD-UniProt mapping pairs remain. BY4741-derived His6
    Pgm1/Pgm2, UGP1 complementation strains, recombinant Alg5 and historical commercial
    yeast phosphoglucomutase retain their own experimental contexts. The current YHL012W
    protein identity is verified but does not establish catalytic activity.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Five modeled activities with eighteen material roles and six chemical connections
    independently balance against Rhea and ChEBI. Alpha-glucose phosphate, diphosphate
    and dolichyl phosphate ionic forms are explicit. Dolichyl polymers retain variable
    length and use a checked repeat-index translation; no exact chain length or native
    Rhea mapping is inferred.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Inspected recombinant assays support Pgm1, Pgm2 and Alg5 activity; UGP1
    complementation and enzyme assays support the UDP-glucose branch. Historical PGM
    metal depletion/reconstitution supports alternative magnesium and zinc activation
    without sequence-matching that preparation to modern Pgm2. The active Ugp1 octamer
    is abstract-supported. Competing Alg5 reporter topologies do not settle catalytic
    orientation. A computational YHL012W study questions functional conservation without
    demonstrating inactivity.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 45 original edges and five protein mappings remain, with corrected
    chemistry and source-specific evidence. The historical Alg5 cytosol exclusion
    is retained. Three chemical connections involving the homology-based YHL012W alternative
    are explicitly qualified. This unresolved enzyme branch prevents a fully supported
    graph assessment.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: All five original SGD-UniProt mapping pairs remain. BY4741-derived His6
      Pgm1/Pgm2, UGP1 complementation strains, recombinant Alg5 and historical commercial
      yeast phosphoglucomutase retain their own experimental contexts. The current
      YHL012W protein identity is verified but does not establish catalytic activity.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five modeled activities with eighteen material roles and six chemical connections
      independently balance against Rhea and ChEBI. Alpha-glucose phosphate, diphosphate
      and dolichyl phosphate ionic forms are explicit. Dolichyl polymers retain variable
      length and use a checked repeat-index translation; no exact chain length or
      native Rhea mapping is inferred.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 45 original edges and five protein mappings remain, with corrected
      chemistry and source-specific evidence. The historical Alg5 cytosol exclusion
      is retained. Three chemical connections involving the homology-based YHL012W
      alternative are explicitly qualified. This unresolved enzyme branch prevents
      a fully supported graph assessment.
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
  - gomodel:YeastPathways_PWY3O-1565
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: YHL012W activity and physiological contribution remain unresolved. Alg5
    exact membrane spans, catalytic face and lipid flipping are not demonstrated.
    Historical preparation identity, similarity-derived Pgm1 magnesium and abstract-only
    localization or assembly claims retain their limits. A computational substitution
    is not an experimental loss-of-function result.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  evidence_ids:
  - projection
findings:
- finding_id: yhl012w-activity
  issue_key: dolichyl-glucose-yeast-20261212-yhl012w
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: YHL012W alternative lacks experimentally verified catalytic activity
  description: The imported YHL012W branch is supported by homology-based reviewed
    annotation, while the inspected computational study questions retention of ancestral
    UDP-glucose pyrophosphorylase activity. Neither source demonstrates an active
    preparation, inactivity or physiological substitution for Ugp1. The three handoffs
    through this branch remain conditional model connections.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Verified protein identity and a balanced reaction do not establish
    a gene-specific catalytic assignment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
    role: maintained pathway record
actions:
- action_id: resolve-yhl012w-activity
  description: Find and inspect direct YHL012W enzyme, complementation or physiological
    evidence; retain uncertainty or revise the alternative branch only as the source
    supports, preserving original import dispositions and review history.
  finding_ids:
  - yhl012w-activity
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast gene, construct, substrates, product identity, positive and
    negative controls and physiological scope.
  - Update through native curation/history, regenerate projections, pass required
    gates and save a successor assessment.
limitations:
- Agent self-review, not independent or human approval.
- YHL012W activity and physiological contribution remain unresolved. Alg5 exact membrane
  spans, catalytic face and lipid flipping are not demonstrated. Historical preparation
  identity, similarity-derived Pgm1 magnesium and abstract-only localization or assembly
  claims retain their limits. A computational substitution is not an experimental
  loss-of-function result.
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
native_verdict: evidence_limited
```
