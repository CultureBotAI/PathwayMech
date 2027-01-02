# Scientific self-review of Saccharomyces cerevisiae dolichyl glucosyl phosphate biosynthesis

- Review: 20261214T120535Z-yhl012w-conservative-scope-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The candidate preserves the complete Pgm1/Pgm2-Ugp1-Alg5 route with 34 retained triples, 13 material roles and three intermediate handoffs. Eleven assertions dependent on an unverified YHL012W alternative are withheld; five identity mappings and all references remain as provenance. Eighteen primary narrative evidence fields become short quotations with the interpretation retained in descriptions.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1565 | data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml | maintained | dolichyl glucosyl phosphate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1565 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1565 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | gomodel:YeastPathways_PWY3O-1565 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1565 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1565 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1565 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1565 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1565 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1565 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1565 | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1565 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-1565.

All five original SGD-UniProt mapping pairs remain. BY4741-derived His6 Pgm1/Pgm2, UGP1 complementation strains, recombinant Alg5 and historical commercial yeast phosphoglucomutase retain their own experimental contexts. The current YHL012W protein identity is verified but does not establish catalytic activity.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1565.

Four retained activities have thirteen material roles and three exact intermediate handoffs. The complete Pgm1/Pgm2-Ugp1-Alg5 route retains checked ionic forms and variable-length dolichyl chemistry. The unverified YHL012W alternative activity and its eleven dependent assertions are withheld; no exact dolichyl chain length is inferred.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1565.

Inspected recombinant assays support Pgm1, Pgm2 and Alg5 activity; UGP1 complementation and enzyme assays support the UDP-glucose branch. Historical PGM metal depletion/reconstitution supports alternative magnesium and zinc activation without sequence-matching that preparation to modern Pgm2. The active Ugp1 octamer is abstract-supported. Competing Alg5 reporter topologies do not settle catalytic orientation. A computational YHL012W study questions functional conservation without demonstrating inactivity.

### Source and graph coverage

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-1565.

Thirty-four retained triples preserve the established route after withholding eleven YHL012W-dependent assertions. Five original identity mappings and all references remain as provenance; identity links do not assert catalytic function. Eighteen primary-evidence representations were repaired with exact short quotations and locators. The biological question of YHL012W activity remains open.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-1565.

YHL012W activity and physiological contribution remain unresolved. Alg5 exact membrane spans, catalytic face and lipid flipping are not demonstrated. Historical preparation identity, similarity-derived Pgm1 magnesium and abstract-only localization or assembly claims retain their limits. A computational substitution is not an experimental loss-of-function result.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1565.

The final maintained page and KGX export preserve all 34 target edges, all 13 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Corrected reaction and annotation scope

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1565.

The candidate preserves the complete Pgm1/Pgm2-Ugp1-Alg5 route with 34 retained triples, 13 material roles and three intermediate handoffs. Eleven assertions dependent on an unverified YHL012W alternative are withheld; five identity mappings and all references remain as provenance. Eighteen primary narrative evidence fields become short quotations with the interpretation retained in descriptions. The proposed disposition addresses the unsupported graph representation only; it does not settle YHL012W function.

## Findings

### yhl012w-activity: YHL012W alternative lacks experimentally verified catalytic activity

major / resolved / confirmed; issue key: dolichyl-glucose-yeast-20261212-yhl012w.

The maintained graph withholds the unverified YHL012W alternative and eleven dependent assertions. The established Pgm1/Pgm2-Ugp1-Alg5 route remains. This representation correction establishes neither YHL012W inactivity nor its physiological contribution.

Disposition: The applied native graph and verified final exports withhold the unsupported positive alternative. No new YHL012W experiment is claimed and its biological function remains unknown.

## Recommended Actions And Acceptance Checks

### resolve-yhl012w-activity

Find and inspect direct YHL012W enzyme, complementation or physiological evidence; retain uncertainty or revise the alternative branch only as the source supports, preserving original import dispositions and review history.

- Verify exact yeast gene, construct, substrates, product identity, positive and negative controls and physiological scope.
- Update through native curation/history, regenerate projections, pass required gates and save a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889; RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141; PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four retained activities have thirteen material roles and three exact intermediate handoffs. The complete Pgm1/Pgm2-Ugp1-Alg5 route retains checked ionic forms and variable-length dolichyl chemistry. The unverified YHL012W alternative activity and its eleven dependent assertions are withheld; no exact dolichyl chain length is inferred. |
| identity | gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889; RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141; PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | All five original SGD-UniProt mapping pairs remain. BY4741-derived His6 Pgm1/Pgm2, UGP1 complementation strains, recombinant Alg5 and historical commercial yeast phosphoglucomutase retain their own experimental contexts. The current YHL012W protein identity is verified but does not establish catalytic activity. |
| primary | gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889; RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141; PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Inspected recombinant assays support Pgm1, Pgm2 and Alg5 activity; UGP1 complementation and enzyme assays support the UDP-glucose branch. Historical PGM metal depletion/reconstitution supports alternative magnesium and zinc activation without sequence-matching that preparation to modern Pgm2. The active Ugp1 octamer is abstract-supported. Competing Alg5 reporter topologies do not settle catalytic orientation. A computational YHL012W study questions functional conservation without demonstrating inactivity. |
| boundaries | gomodel:YeastPathways_PWY3O-1565; UniProtKB:P40350; UniProtKB:P37012; UniProtKB:P33401; UniProtKB:P32861; UniProtKB:P38709; RHEA:15401; RHEA:19889; RHEA:23536; PMID:23103740; PMID:1100398; PMID:7588797; PMID:8076653; PMID:8385141; PMID:17010990; PMID:19133069; DOI:10.18995/24343641.49.19; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | YHL012W activity and physiological contribution remain unresolved. Alg5 exact membrane spans, catalytic face and lipid flipping are not demonstrated. Historical preparation identity, similarity-derived Pgm1 magnesium and abstract-only localization or assembly claims retain their limits. A computational substitution is not an experimental loss-of-function result. |
| projection | data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-1565.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 34 target edges, all 13 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/dolichyl-glucose-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | gomodel:YeastPathways_PWY3O-1565; existing source-specific primary and database evidence; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/yhl012w-conservative-followup/candidate-reading-receipt.json; SHA256 2f5a28d3bf841d928b7e49c01dcddb98aa7681233862158888680fdae3bfa500 | supports | The candidate preserves the complete Pgm1/Pgm2-Ugp1-Alg5 route with 34 retained triples, 13 material roles and three intermediate handoffs. Eleven assertions dependent on an unverified YHL012W alternative are withheld; five identity mappings and all references remain as provenance. Eighteen primary narrative evidence fields become short quotations with the interpretation retained in descriptions. The proposed disposition addresses the unsupported graph representation only; it does not settle YHL012W function. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- YHL012W activity and physiological contribution remain unresolved. Alg5 exact membrane spans, catalytic face and lipid flipping are not demonstrated. Historical preparation identity, similarity-derived Pgm1 magnesium and abstract-only localization or assembly claims retain their limits. A computational substitution is not an experimental loss-of-function result.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- YHL012W catalytic activity, inactivity and physiological contribution remain unknown; sequence comparisons are computational evidence only.
- Alg5 membrane span count, catalytic face and lipid flipping are not demonstrated by this scoped graph.
- Historical enzyme preparations, similarity-derived Pgm1 metal annotations and abstract-only localization/assembly evidence retain their source-specific limits.
- No complete physiological flux, channeling, invariant native metal occupancy or independent/human approval is claimed.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-yhl012w-conservative-scope-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae dolichyl glucosyl phosphate
  biosynthesis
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
summary: The candidate preserves the complete Pgm1/Pgm2-Ugp1-Alg5 route with 34 retained
  triples, 13 material roles and three intermediate handoffs. Eleven assertions dependent
  on an unverified YHL012W alternative are withheld; five identity mappings and all
  references remain as provenance. Eighteen primary narrative evidence fields become
  short quotations with the interpretation retained in descriptions.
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
  - path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
    sha256: 4edb658e9ea026853d366d9a21c869984a903d4a8f8adc7ce921d3b07a5e1ac3
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261212T101423Z-dolichyl-glucose-yeast-causal-graph/review.yaml
    sha256: 662cbc370268aa6324ebfa1a673caf0b179fd54a9b5421359dc1cf59d870e0b2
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
- target_id: gomodel:YeastPathways_PWY3O-1565
  path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
  label: dolichyl glucosyl phosphate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-1565
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  summary: No whitespace errors.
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
  summary: Four retained activities have thirteen material roles and three exact intermediate
    handoffs. The complete Pgm1/Pgm2-Ugp1-Alg5 route retains checked ionic forms and
    variable-length dolichyl chemistry. The unverified YHL012W alternative activity
    and its eleven dependent assertions are withheld; no exact dolichyl chain length
    is inferred.
  accessed_at: '2026-12-14T01:34:11.137258Z'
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
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 34 target edges,
    all 13 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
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
- evidence_id: followup
  kind: record_content
  reference: gomodel:YeastPathways_PWY3O-1565; existing source-specific primary and
    database evidence
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/yhl012w-conservative-followup/candidate-reading-receipt.json;
    SHA256 2f5a28d3bf841d928b7e49c01dcddb98aa7681233862158888680fdae3bfa500
  accessed_at: '2026-12-14T01:34:11.137258Z'
  support: supports
  summary: The candidate preserves the complete Pgm1/Pgm2-Ugp1-Alg5 route with 34
    retained triples, 13 material roles and three intermediate handoffs. Eleven assertions
    dependent on an unverified YHL012W alternative are withheld; five identity mappings
    and all references remain as provenance. Eighteen primary narrative evidence fields
    become short quotations with the interpretation retained in descriptions. The
    proposed disposition addresses the unsupported graph representation only; it does
    not settle YHL012W function.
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
  summary: Four retained activities have thirteen material roles and three exact intermediate
    handoffs. The complete Pgm1/Pgm2-Ugp1-Alg5 route retains checked ionic forms and
    variable-length dolichyl chemistry. The unverified YHL012W alternative activity
    and its eleven dependent assertions are withheld; no exact dolichyl chain length
    is inferred.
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
  summary: Thirty-four retained triples preserve the established route after withholding
    eleven YHL012W-dependent assertions. Five original identity mappings and all references
    remain as provenance; identity links do not assert catalytic function. Eighteen
    primary-evidence representations were repaired with exact short quotations and
    locators. The biological question of YHL012W activity remains open.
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
    value: Four retained activities have thirteen material roles and three exact intermediate
      handoffs. The complete Pgm1/Pgm2-Ugp1-Alg5 route retains checked ionic forms
      and variable-length dolichyl chemistry. The unverified YHL012W alternative activity
      and its eleven dependent assertions are withheld; no exact dolichyl chain length
      is inferred.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Thirty-four retained triples preserve the established route after withholding
      eleven YHL012W-dependent assertions. Five original identity mappings and all
      references remain as provenance; identity links do not assert catalytic function.
      Eighteen primary-evidence representations were repaired with exact short quotations
      and locators. The biological question of YHL012W activity remains open.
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
  summary: The final maintained page and KGX export preserve all 34 target edges,
    all 13 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Corrected reaction and annotation scope
  outcome: supported
  summary: The candidate preserves the complete Pgm1/Pgm2-Ugp1-Alg5 route with 34
    retained triples, 13 material roles and three intermediate handoffs. Eleven assertions
    dependent on an unverified YHL012W alternative are withheld; five identity mappings
    and all references remain as provenance. Eighteen primary narrative evidence fields
    become short quotations with the interpretation retained in descriptions. The
    proposed disposition addresses the unsupported graph representation only; it does
    not settle YHL012W function.
  evidence_ids:
  - followup
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
findings:
- finding_id: yhl012w-activity
  issue_key: dolichyl-glucose-yeast-20261212-yhl012w
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: YHL012W alternative lacks experimentally verified catalytic activity
  description: The maintained graph withholds the unverified YHL012W alternative and
    eleven dependent assertions. The established Pgm1/Pgm2-Ugp1-Alg5 route remains.
    This representation correction establishes neither YHL012W inactivity nor its
    physiological contribution.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1565
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  - followup
  - projection
  normalization_reason: Verified protein identity and a balanced reaction do not establish
    a gene-specific catalytic assignment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
    role: maintained pathway record
  disposition_reason: The applied native graph and verified final exports withhold
    the unsupported positive alternative. No new YHL012W experiment is claimed and
    its biological function remains unknown.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101423Z-dolichyl-glucose-yeast-causal-graph
    finding_id: yhl012w-activity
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
- YHL012W catalytic activity, inactivity and physiological contribution remain unknown;
  sequence comparisons are computational evidence only.
- Alg5 membrane span count, catalytic face and lipid flipping are not demonstrated
  by this scoped graph.
- Historical enzyme preparations, similarity-derived Pgm1 metal annotations and abstract-only
  localization/assembly evidence retain their source-specific limits.
- No complete physiological flux, channeling, invariant native metal occupancy or
  independent/human approval is claimed.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T101423Z-dolichyl-glucose-yeast-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
