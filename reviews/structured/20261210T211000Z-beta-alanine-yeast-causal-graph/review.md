# Scientific self-review of yeast beta-alanine synthesis causal graph

- Review: 20261210T211000Z-beta-alanine-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T20:39:13Z
- Finished UTC: 2026-12-10T21:10:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The yeast model preserves its 26 original facts and three activities while adding balanced chemistry, alternative intermediate handoffs and experimentally scoped Fms1 and Ald2/Ald3 evidence. GO activity-type disagreement, genetic versus purified turnover evidence and historical construct limitations remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c970f2ab52604c2cac55e074ac8592ddf9a8f3c0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5760-1 | data/pathways/beta-alanine-biosynthesis-iv.yaml | maintained | beta-alanine biosynthesis IV |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5760-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5760-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5760-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5760-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5760-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5760-1 | ========== 8252 passed, 3 skipped, 12 warnings in 1834.06s (0:30:34) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-5760-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5760-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5760-1 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch14/kgx | passed | True | gomodel:YeastPathways_PWY-5760-1 | All 40 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5760-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-5760-1.

S288c reference identities are separated from BY4742 deletion/complementation experiments, ADH1-driven FMS1 overexpression, recombinant His-Fms1 and GST-Ald3 experiments. Three exact SGD mappings are refreshed; source location and FAD annotations remain distinct from primary biochemical measurements.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY-5760-1.

All 26 source facts map to the original 25 edges, including two same-individual assertions on edge-006. Fact7 lacks its own evidence annotation and is not assigned a fabricated code. Two Rhea equations balance; both Ald activities use the same aldehyde oxidation chemistry. Two proton-output edges complete 18 material roles.

### Catalytic and regulatory evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY-5760-1.

Ald2/Ald3 deletion and complementation support genetic contributions to beta-alanine synthesis. FMS1 overexpression genetics and recombinant Fms1 spermine oxidation support separate claims; released flavin identifies bound FAD. Navarro measures Ald3 NAD preference using acetaldehyde and infers Ald2 preference, not direct 3-aminopropanal turnover.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-5760-1.

Three issued GO-CAM activities, all 26 original facts,18 balanced material roles,three memberships, two alternative 3-aminopropanal handoffs and refreshed protein evidence are represented. Ald2/Ald3 are alternatives, not sequential reactions. No unsupported complex is invented.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY-5760-1.

Native RXN-9015 activity type GO:0052903 concerns N1-acetylated substrate whereas the source material facts and selected equation use spermine. Issued activity identity is preserved with a chemistry-specific contextual label. Fms1 full construct sequence/tag position and historical sequence equivalence are unresolved. No direct physiological complex, channeling or assay-host localization is asserted.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5760-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-5760-1 original archive; YeastPathways PWY-5760-1; Rhea 142; ChEBI 255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | All 26 source facts map to the original 25 edges, including two same-individual assertions on edge-006. Fact7 lacks its own evidence annotation and is not assigned a fabricated code. Two Rhea equations balance; both Ald activities use the same aldehyde oxidation chemistry. Two proton-output edges complete 18 material roles. |
| identity | UniProtKB:P47771, P54114, P50264; exact SGD protein/activity frames; original GO-CAM model; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | S288c reference identities are separated from BY4742 deletion/complementation experiments, ADH1-driven FMS1 overexpression, recombinant His-Fms1 and GST-Ald3 experiments. Three exact SGD mappings are refreshed; source location and FAD annotations remain distinct from primary biochemical measurements. |
| primary | PMID:12586697; PMID:11154694; PMID:21067138; PMID:10407263; White 2003/2001 original publisher-derived Methods/Results; Adachi2010 complete PMC main text, tables and11 original figure images; Navarro1999 relevant original PDF pages2-5 and9-11. | supports | Ald2/Ald3 deletion and complementation support genetic contributions to beta-alanine synthesis. FMS1 overexpression genetics and recombinant Fms1 spermine oxidation support separate claims; released flavin identifies bound FAD. Navarro measures Ald3 NAD preference using acetaldehyde and infers Ald2 preference, not direct 3-aminopropanal turnover. |
| boundaries | PMID:12586697; PMID:11154694; PMID:21067138; PMID:10407263; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | Native RXN-9015 activity type GO:0052903 concerns N1-acetylated substrate whereas the source material facts and selected equation use spermine. Issued activity identity is preserved with a chemistry-specific contextual label. Fms1 full construct sequence/tag position and historical sequence equivalence are unresolved. No direct physiological complex, channeling or assay-host localization is asserted. |
| projection | data/pathways/beta-alanine-biosynthesis-iv.yaml; pages/records/gomodel_YeastPathways_PWY-5760-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 40 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/beta-alanine-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Ald2/Ald3 primary evidence for this step is genetic. Navarro1999 measures NAD preference of purified Ald3 with acetaldehyde and infers Ald2 preference; it does not measure 3-aminopropanal turnover.
- Fms1 recombinant tag position and full reference-sequence equivalence are unverified; in-vitro pH-dependent substrate protonation is not the Rhea normalized ionic form.
- No direct localization, physiological enzyme complex or substrate channeling is established by the primary assays.
- Native Fms1 GO activity type conflicts with its unacetylated substrate equation; issued identity is retained and chemistry-specific label documented.
- White 2001/2003 publisher-PDF text was inspected through derived web extractions; original PDF figures were unavailable.
- Landry 2003 cofactor occupancy remains a reviewed database annotation; its full methods were not inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full suite. Five MetaCyc complex identities were added from independently inspected native XML names and exact enzymatic activity backlinks; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T211000Z-beta-alanine-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast beta-alanine synthesis causal graph
started_at: '2026-12-10T20:39:13Z'
finished_at: '2026-12-10T21:10:00Z'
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
summary: The yeast model preserves its 26 original facts and three activities while
  adding balanced chemistry, alternative intermediate handoffs and experimentally
  scoped Fms1 and Ald2/Ald3 evidence. GO activity-type disagreement, genetic versus
  purified turnover evidence and historical construct limitations remain explicit.
source:
  git_revision: c970f2ab52604c2cac55e074ac8592ddf9a8f3c0
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 33db7116094e9f21a527bc4d79c70325379ee5fdce21a5caf4ed79a4899a495a
    role: context
  - path: data/pathways/beta-alanine-biosynthesis-iv.yaml
    sha256: 62a2eb7ee25ab949af6661b33c8f27c26dc8fea09ea4cfd247307f5db421f4a3
    role: target
  - path: research/causal_graphs/2026-12-10/beta-alanine-yeast-sources.json
    sha256: 4ad172cf4f41511fccf72fcced796daf7e995fd836bc47ee21b8c4f3e7173bd5
    role: context
  - path: research/causal_graphs/2026-12-10/fourteenth-batch-authority-additions.json
    sha256: d6bc39e4a6ce053ed9ea7787f6188784cda787a16d656a1b2ce7fa1a9a6fa200
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-5760-1
  path: data/pathways/beta-alanine-biosynthesis-iv.yaml
  label: beta-alanine biosynthesis IV
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/beta-alanine-biosynthesis-iv.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5760-1
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 1834.06s (0:30:34) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch14/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch14/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 40 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-5760-1 original archive; YeastPathways PWY-5760-1;
    Rhea 142; ChEBI 255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: All 26 source facts map to the original 25 edges, including two same-individual
    assertions on edge-006. Fact7 lacks its own evidence annotation and is not assigned
    a fabricated code. Two Rhea equations balance; both Ald activities use the same
    aldehyde oxidation chemistry. Two proton-output edges complete 18 material roles.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P47771, P54114, P50264; exact SGD protein/activity frames;
    original GO-CAM model
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: S288c reference identities are separated from BY4742 deletion/complementation
    experiments, ADH1-driven FMS1 overexpression, recombinant His-Fms1 and GST-Ald3
    experiments. Three exact SGD mappings are refreshed; source location and FAD annotations
    remain distinct from primary biochemical measurements.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:12586697; PMID:11154694; PMID:21067138; PMID:10407263
  locator: White 2003/2001 original publisher-derived Methods/Results; Adachi2010
    complete PMC main text, tables and11 original figure images; Navarro1999 relevant
    original PDF pages2-5 and9-11.
  summary: Ald2/Ald3 deletion and complementation support genetic contributions to
    beta-alanine synthesis. FMS1 overexpression genetics and recombinant Fms1 spermine
    oxidation support separate claims; released flavin identifies bound FAD. Navarro
    measures Ald3 NAD preference using acetaldehyde and infers Ald2 preference, not
    direct 3-aminopropanal turnover.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:12586697; PMID:11154694; PMID:21067138; PMID:10407263; original
    source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: Native RXN-9015 activity type GO:0052903 concerns N1-acetylated substrate
    whereas the source material facts and selected equation use spermine. Issued activity
    identity is preserved with a chemistry-specific contextual label. Fms1 full construct
    sequence/tag position and historical sequence equivalence are unresolved. No direct
    physiological complex, channeling or assay-host localization is asserted.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/beta-alanine-biosynthesis-iv.yaml; pages/records/gomodel_YeastPathways_PWY-5760-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 40 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/beta-alanine-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T21:10:00Z'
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
  summary: S288c reference identities are separated from BY4742 deletion/complementation
    experiments, ADH1-driven FMS1 overexpression, recombinant His-Fms1 and GST-Ald3
    experiments. Three exact SGD mappings are refreshed; source location and FAD annotations
    remain distinct from primary biochemical measurements.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: Reference S288c is distinguished from BY4742 ald2/ald3 mutants, FMS1 plasmid
      overexpression and recombinant E. coli BL21(DE3)Codon+RIL His-Fms1 preparations.
      Genetic rescue, oxygen-electrode turnover and flavin extraction have different
      experimental scope.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 26 source facts map to the original 25 edges, including two same-individual
      assertions on edge-006. Fact7 lacks its own evidence annotation and is not assigned
      a fabricated code. Two Rhea equations balance; both Ald activities use the same
      aldehyde oxidation chemistry. Two proton-output edges complete 18 material roles.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Three issued GO-CAM activities, all 26 original facts,18 balanced material
      roles,three memberships, two alternative 3-aminopropanal handoffs and refreshed
      protein evidence are represented. Ald2/Ald3 are alternatives, not sequential
      reactions. No unsupported complex is invented.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 26 source facts map to the original 25 edges, including two same-individual
    assertions on edge-006. Fact7 lacks its own evidence annotation and is not assigned
    a fabricated code. Two Rhea equations balance; both Ald activities use the same
    aldehyde oxidation chemistry. Two proton-output edges complete 18 material roles.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: Reference S288c is distinguished from BY4742 ald2/ald3 mutants, FMS1 plasmid
      overexpression and recombinant E. coli BL21(DE3)Codon+RIL His-Fms1 preparations.
      Genetic rescue, oxygen-electrode turnover and flavin extraction have different
      experimental scope.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 26 source facts map to the original 25 edges, including two same-individual
      assertions on edge-006. Fact7 lacks its own evidence annotation and is not assigned
      a fabricated code. Two Rhea equations balance; both Ald activities use the same
      aldehyde oxidation chemistry. Two proton-output edges complete 18 material roles.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Three issued GO-CAM activities, all 26 original facts,18 balanced material
      roles,three memberships, two alternative 3-aminopropanal handoffs and refreshed
      protein evidence are represented. Ald2/Ald3 are alternatives, not sequential
      reactions. No unsupported complex is invented.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Ald2/Ald3 deletion and complementation support genetic contributions to
    beta-alanine synthesis. FMS1 overexpression genetics and recombinant Fms1 spermine
    oxidation support separate claims; released flavin identifies bound FAD. Navarro
    measures Ald3 NAD preference using acetaldehyde and infers Ald2 preference, not
    direct 3-aminopropanal turnover.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: Reference S288c is distinguished from BY4742 ald2/ald3 mutants, FMS1 plasmid
      overexpression and recombinant E. coli BL21(DE3)Codon+RIL His-Fms1 preparations.
      Genetic rescue, oxygen-electrode turnover and flavin extraction have different
      experimental scope.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 26 source facts map to the original 25 edges, including two same-individual
      assertions on edge-006. Fact7 lacks its own evidence annotation and is not assigned
      a fabricated code. Two Rhea equations balance; both Ald activities use the same
      aldehyde oxidation chemistry. Two proton-output edges complete 18 material roles.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Three issued GO-CAM activities, all 26 original facts,18 balanced material
      roles,three memberships, two alternative 3-aminopropanal handoffs and refreshed
      protein evidence are represented. Ald2/Ald3 are alternatives, not sequential
      reactions. No unsupported complex is invented.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Three issued GO-CAM activities, all 26 original facts,18 balanced material
    roles,three memberships, two alternative 3-aminopropanal handoffs and refreshed
    protein evidence are represented. Ald2/Ald3 are alternatives, not sequential reactions.
    No unsupported complex is invented.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reference S288c is distinguished from BY4742 ald2/ald3 mutants, FMS1 plasmid
      overexpression and recombinant E. coli BL21(DE3)Codon+RIL His-Fms1 preparations.
      Genetic rescue, oxygen-electrode turnover and flavin extraction have different
      experimental scope.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 26 source facts map to the original 25 edges, including two same-individual
      assertions on edge-006. Fact7 lacks its own evidence annotation and is not assigned
      a fabricated code. Two Rhea equations balance; both Ald activities use the same
      aldehyde oxidation chemistry. Two proton-output edges complete 18 material roles.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Three issued GO-CAM activities, all 26 original facts,18 balanced material
      roles,three memberships, two alternative 3-aminopropanal handoffs and refreshed
      protein evidence are represented. Ald2/Ald3 are alternatives, not sequential
      reactions. No unsupported complex is invented.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Native RXN-9015 activity type GO:0052903 concerns N1-acetylated substrate
    whereas the source material facts and selected equation use spermine. Issued activity
    identity is preserved with a chemistry-specific contextual label. Fms1 full construct
    sequence/tag position and historical sequence equivalence are unresolved. No direct
    physiological complex, channeling or assay-host localization is asserted.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: Reference S288c is distinguished from BY4742 ald2/ald3 mutants, FMS1 plasmid
      overexpression and recombinant E. coli BL21(DE3)Codon+RIL His-Fms1 preparations.
      Genetic rescue, oxygen-electrode turnover and flavin extraction have different
      experimental scope.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 26 source facts map to the original 25 edges, including two same-individual
      assertions on edge-006. Fact7 lacks its own evidence annotation and is not assigned
      a fabricated code. Two Rhea equations balance; both Ald activities use the same
      aldehyde oxidation chemistry. Two proton-output edges complete 18 material roles.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Three issued GO-CAM activities, all 26 original facts,18 balanced material
      roles,three memberships, two alternative 3-aminopropanal handoffs and refreshed
      protein evidence are represented. Ald2/Ald3 are alternatives, not sequential
      reactions. No unsupported complex is invented.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-5760-1
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Ald2/Ald3 primary evidence for this step is genetic. Navarro1999 measures NAD preference
  of purified Ald3 with acetaldehyde and infers Ald2 preference; it does not measure
  3-aminopropanal turnover.
- Fms1 recombinant tag position and full reference-sequence equivalence are unverified;
  in-vitro pH-dependent substrate protonation is not the Rhea normalized ionic form.
- No direct localization, physiological enzyme complex or substrate channeling is
  established by the primary assays.
- Native Fms1 GO activity type conflicts with its unacetylated substrate equation;
  issued identity is retained and chemistry-specific label documented.
- White 2001/2003 publisher-PDF text was inspected through derived web extractions;
  original PDF figures were unavailable.
- Landry 2003 cofactor occupancy remains a reviewed database annotation; its full
  methods were not inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full
  suite. Five MetaCyc complex identities were added from independently inspected native
  XML names and exact enzymatic activity backlinks; all previous authority terms and
  sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
