# PathBank:SMP0001910: sequential curcumin reduction with qualified recombinant evidence

- Review: 20261210T140849Z-curcumin-pathbank-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T13:35:16Z
- Finished UTC: 2026-12-10T14:08:49Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two-step reduction graph has exact material accounting and an evidence-backed DHC handoff. Native annotations, source strain, recombinant catalyst/assembly and homolog-based residue interpretation are distinguished.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f0a8096ebd4aeacfc80a40b758cb24c50309de57.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0001910 | data/pathways/curcumin-degradation-escherichia-coli.yaml | maintained | Curcumin Degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0001910 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0001910 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0001910 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0001910 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0001910 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0001910 | ========== 8252 passed, 3 skipped, 12 warnings in 2774.12s (0:46:14) =========== |
| just lint | passed | True | PathBank:SMP0001910 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0001910 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0001910 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch6/kgx | passed | True | PathBank:SMP0001910 | All 20 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0001910 | No whitespace errors. |

## Scientific And Domain Assessments

### Sequence and strain scope

identity: supported. Targets: PathBank:SMP0001910.

Reference coding identity, source-linked strain and heterologous expression host are distinguished.

### Balanced sequential reductions

graph: supported. Targets: PathBank:SMP0001910.

The complete source-defined two-step sequence and DHC handoff are retained with explicit balanced material accounting.

### Catalyst and assembly support

evidence: supported. Targets: PathBank:SMP0001910.

Primary recombinant experiments support sequential reduction and condition-specific assembly; mutation and binding interpretations remain qualified.

### Bidirectional source coverage

completeness: supported. Targets: PathBank:SMP0001910.

All source-defined reaction/catalyst objects and material participants were assessed; redundant net chemistry is not duplicated.

### Unavailable supplement and newer comparison

evidence: unknown. Targets: PathBank:SMP0001910.

Missing2011 supplementary details and uninspected2026 comparative full text prevent stronger construct, kinetic or homolog mechanism claims.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0001910.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| chemistry | PathBank:SMP0001910; MetaCyc:PWY0-1527; RHEA:34821; RHEA:34813; Complete selected native source objects; Rhea142 closure and ChEBI255 conjugate-base statements | supports | Both right-to-left Rhea directions are atom/charge balanced with ten material coefficients per record; redundant net Rhea34817 is excluded. NADPH/NADP charge-state normalization is exact. |
| identity | UniProtKB:P76113; GenBank:AB583756.1; GenBank:AB609595.1; Original reviewed UniProt entry; complete GenBank coding and16S records; exact translation comparison | supports | BAK08616.1 from DH10B exactly matches all345 P76113 residues. The linked16S entry names S18; unsupported Ni2 attribution is removed. The full expression vector and purified final termini were not independently verified. |
| experiment | PMID:21467222; DOI:10.1073/pnas.1016217108; Complete main Methods/Results/Discussion and original Figures2/3; supplement access attempts recorded | supports | Recombinant product time courses support DHC then THC. The DHC trace is peak height, not an independent concentration-calibrated kinetic constant. Dialyzed DH10B extract NADPH rescue is distinguished from later recombinant assays. |
| assembly | PMID:21467222; Main purification/characterization and native database complex annotation | supports | Recombinant SEC and SDS measurements support the reported homodimer under those conditions. C247A retains activity; binding-residue assignments are homolog-based interpretations, not an experimentally observed E. coli active-site structure. |
| projection | data/pathways/curcumin-degradation-escherichia-coli.yaml; pages/records/PathBank_SMP0001910.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 20 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/curcumin-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The2011 supplement was unavailable; vector subtype, tag, induction conditions, complete assay mixture and final termini are not inferred.
- DHC time-course peak height does not establish an independent DHC kinetic constant.
- Recombinant assembly and in vitro reduction do not establish direct intestinal flux or universal physiological occupancy.
- The2026 comparative CurA study was located but its full text and supporting information were unavailable; no homolog-specific mechanism was transferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four polyamine and curcumin records were held unchanged during the required full suite. Three independently verified Rhea master terms were added before the full suite; existing authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T140849Z-curcumin-pathbank-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'PathBank:SMP0001910: sequential curcumin reduction with qualified recombinant
  evidence'
started_at: '2026-12-10T13:35:16Z'
finished_at: '2026-12-10T14:08:49Z'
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
summary: The two-step reduction graph has exact material accounting and an evidence-backed
  DHC handoff. Native annotations, source strain, recombinant catalyst/assembly and
  homolog-based residue interpretation are distinguished.
source:
  git_revision: f0a8096ebd4aeacfc80a40b758cb24c50309de57
  state: working_tree
  inputs:
  - path: data/pathways/curcumin-degradation-escherichia-coli.yaml
    sha256: ace97626a38f4a93c75c56794e79bca2235e30c644a5c2d1dcbff6314a484680
    role: target
targets:
- target_id: PathBank:SMP0001910
  path: data/pathways/curcumin-degradation-escherichia-coli.yaml
  kind: maintained
  label: Curcumin Degradation
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/curcumin-degradation-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0001910
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0001910
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0001910
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0001910
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0001910
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0001910
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2774.12s (0:46:14) ===========
  target_ids:
  - PathBank:SMP0001910
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0001910
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0001910
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - PathBank:SMP0001910
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch6/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch6/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 20 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0001910
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0001910
evidence:
- evidence_id: chemistry
  kind: database
  reference: PathBank:SMP0001910; MetaCyc:PWY0-1527; RHEA:34821; RHEA:34813
  locator: Complete selected native source objects; Rhea142 closure and ChEBI255 conjugate-base
    statements
  summary: Both right-to-left Rhea directions are atom/charge balanced with ten material
    coefficients per record; redundant net Rhea34817 is excluded. NADPH/NADP charge-state
    normalization is exact.
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P76113; GenBank:AB583756.1; GenBank:AB609595.1
  locator: Original reviewed UniProt entry; complete GenBank coding and16S records;
    exact translation comparison
  summary: BAK08616.1 from DH10B exactly matches all345 P76113 residues. The linked16S
    entry names S18; unsupported Ni2 attribution is removed. The full expression vector
    and purified final termini were not independently verified.
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
- evidence_id: experiment
  kind: primary_source
  reference: PMID:21467222; DOI:10.1073/pnas.1016217108
  locator: Complete main Methods/Results/Discussion and original Figures2/3; supplement
    access attempts recorded
  summary: Recombinant product time courses support DHC then THC. The DHC trace is
    peak height, not an independent concentration-calibrated kinetic constant. Dialyzed
    DH10B extract NADPH rescue is distinguished from later recombinant assays.
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
- evidence_id: assembly
  kind: primary_source
  reference: PMID:21467222
  locator: Main purification/characterization and native database complex annotation
  summary: Recombinant SEC and SDS measurements support the reported homodimer under
    those conditions. C247A retains activity; binding-residue assignments are homolog-based
    interpretations, not an experimentally observed E. coli active-site structure.
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/curcumin-degradation-escherichia-coli.yaml; pages/records/PathBank_SMP0001910.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 20 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/curcumin-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T14:08:49Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Sequence and strain scope
  summary: Reference coding identity, source-linked strain and heterologous expression
    host are distinguished.
  evidence_ids:
  - identity
  - experiment
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli reference identity P76113; exact DH10B coding translation; recombinant
      pET-curA in BL21-CodonPlus(DE3)-RIL. Linked16S strain S18 is not Ni2.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - identity
    - experiment
  - name: source_object
    value: Complete original PW001896.owl, reaction and catalyst objects, joined to
      exact MetaCyc protein/reaction records.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - identity
    - experiment
  - name: component_role
    value: Two sequential reductions, nicotinamide redox material, DHC intermediate
      handoff and condition-specific CurA assembly.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - identity
    - experiment
  - name: evidence_tier
    value: Native database assertions and inspected primary experiments retain distinct
      evidence strength and construct scope.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - identity
    - experiment
  target_ids:
  - PathBank:SMP0001910
- assessment_id: material
  area: graph
  topic: Balanced sequential reductions
  summary: The complete source-defined two-step sequence and DHC handoff are retained
    with explicit balanced material accounting.
  evidence_ids:
  - chemistry
  - experiment
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli reference identity P76113; exact DH10B coding translation; recombinant
      pET-curA in BL21-CodonPlus(DE3)-RIL. Linked16S strain S18 is not Ni2.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
    - experiment
  - name: source_object
    value: Complete original PW001896.owl, reaction and catalyst objects, joined to
      exact MetaCyc protein/reaction records.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
    - experiment
  - name: component_role
    value: Two sequential reductions, nicotinamide redox material, DHC intermediate
      handoff and condition-specific CurA assembly.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
    - experiment
  - name: evidence_tier
    value: Native database assertions and inspected primary experiments retain distinct
      evidence strength and construct scope.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
    - experiment
  target_ids:
  - PathBank:SMP0001910
- assessment_id: causality
  area: evidence
  topic: Catalyst and assembly support
  summary: Primary recombinant experiments support sequential reduction and condition-specific
    assembly; mutation and binding interpretations remain qualified.
  evidence_ids:
  - experiment
  - assembly
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli reference identity P76113; exact DH10B coding translation; recombinant
      pET-curA in BL21-CodonPlus(DE3)-RIL. Linked16S strain S18 is not Ni2.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - experiment
    - assembly
  - name: source_object
    value: Complete original PW001896.owl, reaction and catalyst objects, joined to
      exact MetaCyc protein/reaction records.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - experiment
    - assembly
  - name: component_role
    value: Two sequential reductions, nicotinamide redox material, DHC intermediate
      handoff and condition-specific CurA assembly.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - experiment
    - assembly
  - name: evidence_tier
    value: Native database assertions and inspected primary experiments retain distinct
      evidence strength and construct scope.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - experiment
    - assembly
  target_ids:
  - PathBank:SMP0001910
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  summary: All source-defined reaction/catalyst objects and material participants
    were assessed; redundant net chemistry is not duplicated.
  evidence_ids:
  - chemistry
  - identity
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli reference identity P76113; exact DH10B coding translation; recombinant
      pET-curA in BL21-CodonPlus(DE3)-RIL. Linked16S strain S18 is not Ni2.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
    - identity
  - name: source_object
    value: Complete original PW001896.owl, reaction and catalyst objects, joined to
      exact MetaCyc protein/reaction records.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
    - identity
  - name: component_role
    value: Two sequential reductions, nicotinamide redox material, DHC intermediate
      handoff and condition-specific CurA assembly.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
    - identity
  - name: evidence_tier
    value: Native database assertions and inspected primary experiments retain distinct
      evidence strength and construct scope.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - chemistry
    - identity
  target_ids:
  - PathBank:SMP0001910
- assessment_id: limits
  area: evidence
  topic: Unavailable supplement and newer comparison
  summary: Missing2011 supplementary details and uninspected2026 comparative full
    text prevent stronger construct, kinetic or homolog mechanism claims.
  evidence_ids:
  - experiment
  - assembly
  outcome: unknown
  dimensions:
  - name: taxon_condition
    value: E. coli reference identity P76113; exact DH10B coding translation; recombinant
      pET-curA in BL21-CodonPlus(DE3)-RIL. Linked16S strain S18 is not Ni2.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - experiment
    - assembly
  - name: source_object
    value: Complete original PW001896.owl, reaction and catalyst objects, joined to
      exact MetaCyc protein/reaction records.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - experiment
    - assembly
  - name: component_role
    value: Two sequential reductions, nicotinamide redox material, DHC intermediate
      handoff and condition-specific CurA assembly.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - experiment
    - assembly
  - name: evidence_tier
    value: Native database assertions and inspected primary experiments retain distinct
      evidence strength and construct scope.
    definition: Scope assessed against the listed exact sources.
    evidence_ids:
    - experiment
    - assembly
  target_ids:
  - PathBank:SMP0001910
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0001910
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The2011 supplement was unavailable; vector subtype, tag, induction conditions, complete
  assay mixture and final termini are not inferred.
- DHC time-course peak height does not establish an independent DHC kinetic constant.
- Recombinant assembly and in vitro reduction do not establish direct intestinal flux
  or universal physiological occupancy.
- The2026 comparative CurA study was located but its full text and supporting information
  were unavailable; no homolog-specific mechanism was transferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All four polyamine and curcumin records were held unchanged during the required
  full suite. Three independently verified Rhea master terms were added before the
  full suite; existing authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
