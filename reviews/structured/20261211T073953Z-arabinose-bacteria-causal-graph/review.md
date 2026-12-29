# Scientific self-review of bacterial L-arabinose degradation graph

- Review: 20261211T073953Z-arabinose-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T06:06:34Z
- Finished UTC: 2026-12-11T07:39:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three balanced reaction activities have25 evidence-bearing edges and nine material roles. Native AraA hexamer, AraB dimer and AraD tetramer compositions connect exact reference proteins to activity. Two chemical handoffs are explicit; four unqualified SgbE/UlaF pathway links are removed with source-backed dispositions.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f8fa31b6186360df84cd6ba2b5f9e4c4c7066cde.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:ARABCAT-PWY | data/pathways/l-arabinose-degradation-i.yaml | maintained | L-arabinose degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:ARABCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:ARABCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:ARABCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:ARABCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:ARABCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:ARABCAT-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) =========== |
| just lint | passed | True | MetaCyc:ARABCAT-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:ARABCAT-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:ARABCAT-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch26/kgx | passed | True | MetaCyc:ARABCAT-PWY | All 25 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:ARABCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:ARABCAT-PWY.

Current reviewed K12 AraA P08202(500aa), AraB P08204(566aa) and AraD P08203(231aa) scientific annotations were inspected, along with excluded SgbE/UlaF. Native monomer direct UniProt links and complex6/2/4 composition were verified. Species-level record scope is retained because several historical primary preparations are B/r; the source tentatively attributes several AraD studies to B/r UP1000. No exact K12 assay construct is inferred.

### Complete material chemistry

graph: supported. Targets: MetaCyc:ARABCAT-PWY.

The whole23-edge baseline, complete biological pathway/reaction frames and three protein-complex pairs were read. MetaCyc22.5 explicitly lists SgbE and UlaF as enzymes-not-used. Three Rhea142 directed equations and nine material coefficients independently balance against ChEBI255. The two shared intermediates justify material handoffs. Native arabinopyranose class and beta-anomer-specific Rhea14822 remain distinct.

### Catalytic and cofactor evidence

evidence: supported. Targets: MetaCyc:ARABCAT-PWY.

Complete primary abstracts support AraA hexameric assembly, AraB random binding with a sugar-first preference, and AraD Zn-dependent epimerization with isotope, mutant and structural support for an aldol cleavage/re-formation mechanism. The D120N result supports a proposed acid/base role without directly observing proton trajectories. Co/Mn replacement and weak Mg activation remain preparation-dependent. Seven short primary quotations match retained source bytes.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:ARABCAT-PWY.

The whole baseline and complete draft components, edges, references and mappings were read, with targeted refinements inspected. All23 baseline facts have explicit dispositions: four excluded links,19 retained/refined links, three memberships and three composition edges yield25edges. Two record-scoped mappings and participants are removed; current monomer identity and biological alternatives remain in the audit. Each selected source reading scope is recorded.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:ARABCAT-PWY.

Primary papers remain abstract-only; exact expression constructs, tags, full kinetic recipes and figures were not inspected. AraA manganese remains curated annotation without a direct experimental evidence code. Current reference identity and native complex assignment do not establish that historical B/r preparations used the exact K12 sequence. Excluded SgbE/UlaF biochemical activity is not denied.

### Native and generated agreement

representation: supported. Targets: MetaCyc:ARABCAT-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:ARABCAT-PWY; original native source; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | The whole23-edge baseline, complete biological pathway/reaction frames and three protein-complex pairs were read. MetaCyc22.5 explicitly lists SgbE and UlaF as enzymes-not-used. Three Rhea142 directed equations and nine material coefficients independently balance against ChEBI255. The two shared intermediates justify material handoffs. Native arabinopyranose class and beta-anomer-specific Rhea14822 remain distinct. |
| identity | UniProtKB:P08202; UniProtKB:P08203; UniProtKB:P08204; Complete exact source objects and evidence annotations. | supports | Current reviewed K12 AraA P08202(500aa), AraB P08204(566aa) and AraD P08203(231aa) scientific annotations were inspected, along with excluded SgbE/UlaF. Native monomer direct UniProt links and complex6/2/4 composition were verified. Species-level record scope is retained because several historical primary preparations are B/r; the source tentatively attributes several AraD studies to B/r UP1000. No exact K12 assay construct is inferred. |
| primary | PMID:16756997; PMID:11747300; PMID:10769138; PMID:10769139; PMID:11732895; PMID:11732896; PMID:9548961; Original Europe PMC primary abstracts for16756997,11747300,10769138,10769139,11732895,11732896,9548961. No fullMethods or original figures claimed. | supports | Complete primary abstracts support AraA hexameric assembly, AraB random binding with a sugar-first preference, and AraD Zn-dependent epimerization with isotope, mutant and structural support for an aldol cleavage/re-formation mechanism. The D120N result supports a proposed acid/base role without directly observing proton trajectories. Co/Mn replacement and weak Mg activation remain preparation-dependent. Seven short primary quotations match retained source bytes. |
| boundaries | PMID:16756997; PMID:11747300; PMID:10769138; PMID:10769139; PMID:11732895; PMID:11732896; PMID:9548961; Original Europe PMC primary abstracts for16756997,11747300,10769138,10769139,11732895,11732896,9548961. No fullMethods or original figures claimed. | supports | Primary papers remain abstract-only; exact expression constructs, tags, full kinetic recipes and figures were not inspected. AraA manganese remains curated annotation without a direct experimental evidence code. Current reference identity and native complex assignment do not establish that historical B/r preparations used the exact K12 sequence. Excluded SgbE/UlaF biochemical activity is not denied. |
| projection | data/pathways/l-arabinose-degradation-i.yaml; pages/records/MetaCyc_ARABCAT-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 25 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arabinose-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Several primary sources are abstract-only; detailed constructs, kinetic recipes and figures are not claimed as inspected.
- AraA manganese annotation remains curated evidence without a direct experimental evidence code; cellular occupancy is not inferred.
- Arabinopyranose class and beta-anomer reaction identity are distinguished. No unmeasured flux, enzyme channeling or compartment is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both bacterial records were held unchanged during the full suite. Two native complex authorities and three Rhea master authorities were added; all prior terms preserved. All79 baseline edges have dispositions, yielding81 edges. Twenty Rhea material roles balance independently; four native HPr roles preserve carrier-class scope. Six material handoffs, two removed arabinose mappings and six refreshed ascorbate labels have explicit source support. Historical source recovery, primary construct and inferred mechanism limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T073953Z-arabinose-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial L-arabinose degradation graph
started_at: '2026-12-11T06:06:34Z'
finished_at: '2026-12-11T07:39:53Z'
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
summary: Three balanced reaction activities have25 evidence-bearing edges and nine
  material roles. Native AraA hexamer, AraB dimer and AraD tetramer compositions connect
  exact reference proteins to activity. Two chemical handoffs are explicit; four unqualified
  SgbE/UlaF pathway links are removed with source-backed dispositions.
source:
  git_revision: f8fa31b6186360df84cd6ba2b5f9e4c4c7066cde
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5b4b35a8a6599326b239e3b5e2d577f61709ce1522c5be2db787f87926609ed5
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 4a8238e17e06189fcfb48ab17a592409bc6cb6be47598045c77144d28b7dc492
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 7624a19b572cfdfe8e702d7a0cc866d2783a629a39ca37a2bffc06d2aae010af
    role: context
  - path: data/pathways/l-arabinose-degradation-i.yaml
    sha256: 0e32f28e87d6f576e91902042f3058d431eb04431f6fc34ce72039472a096ced
    role: target
  - path: research/causal_graphs/2026-12-10/arabinose-bacteria-sources.json
    sha256: fc365ed1e08015444006562db17e5d87a82e06ace325535931d68a5ceb2d49dd
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-sixth-batch-authority-additions.json
    sha256: 7151c6175072ab1efb4e6d913e751c3a642143b81c72c394ec8f0b7071e0ed86
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:ARABCAT-PWY
  path: data/pathways/l-arabinose-degradation-i.yaml
  label: L-arabinose degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arabinose-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:ARABCAT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARABCAT-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARABCAT-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARABCAT-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARABCAT-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARABCAT-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) ===========
  target_ids:
  - MetaCyc:ARABCAT-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:ARABCAT-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:ARABCAT-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:ARABCAT-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch26/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch26/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 25 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:ARABCAT-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:ARABCAT-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:ARABCAT-PWY; original native source; Rhea142; ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: The whole23-edge baseline, complete biological pathway/reaction frames
    and three protein-complex pairs were read. MetaCyc22.5 explicitly lists SgbE and
    UlaF as enzymes-not-used. Three Rhea142 directed equations and nine material coefficients
    independently balance against ChEBI255. The two shared intermediates justify material
    handoffs. Native arabinopyranose class and beta-anomer-specific Rhea14822 remain
    distinct.
  accessed_at: '2026-12-11T07:39:53Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P08202; UniProtKB:P08203; UniProtKB:P08204
  locator: Complete exact source objects and evidence annotations.
  summary: Current reviewed K12 AraA P08202(500aa), AraB P08204(566aa) and AraD P08203(231aa)
    scientific annotations were inspected, along with excluded SgbE/UlaF. Native monomer
    direct UniProt links and complex6/2/4 composition were verified. Species-level
    record scope is retained because several historical primary preparations are B/r;
    the source tentatively attributes several AraD studies to B/r UP1000. No exact
    K12 assay construct is inferred.
  accessed_at: '2026-12-11T07:39:53Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:16756997; PMID:11747300; PMID:10769138; PMID:10769139; PMID:11732895;
    PMID:11732896; PMID:9548961
  locator: Original Europe PMC primary abstracts for16756997,11747300,10769138,10769139,11732895,11732896,9548961.
    No fullMethods or original figures claimed.
  summary: Complete primary abstracts support AraA hexameric assembly, AraB random
    binding with a sugar-first preference, and AraD Zn-dependent epimerization with
    isotope, mutant and structural support for an aldol cleavage/re-formation mechanism.
    The D120N result supports a proposed acid/base role without directly observing
    proton trajectories. Co/Mn replacement and weak Mg activation remain preparation-dependent.
    Seven short primary quotations match retained source bytes.
  accessed_at: '2026-12-11T07:39:53Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:16756997; PMID:11747300; PMID:10769138; PMID:10769139; PMID:11732895;
    PMID:11732896; PMID:9548961
  locator: Original Europe PMC primary abstracts for16756997,11747300,10769138,10769139,11732895,11732896,9548961.
    No fullMethods or original figures claimed.
  summary: Primary papers remain abstract-only; exact expression constructs, tags,
    full kinetic recipes and figures were not inspected. AraA manganese remains curated
    annotation without a direct experimental evidence code. Current reference identity
    and native complex assignment do not establish that historical B/r preparations
    used the exact K12 sequence. Excluded SgbE/UlaF biochemical activity is not denied.
  accessed_at: '2026-12-11T07:39:53Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-arabinose-degradation-i.yaml; pages/records/MetaCyc_ARABCAT-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T07:39:53Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 25 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arabinose-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T07:39:53Z'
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
  summary: Current reviewed K12 AraA P08202(500aa), AraB P08204(566aa) and AraD P08203(231aa)
    scientific annotations were inspected, along with excluded SgbE/UlaF. Native monomer
    direct UniProt links and complex6/2/4 composition were verified. Species-level
    record scope is retained because several historical primary preparations are B/r;
    the source tentatively attributes several AraD studies to B/r UP1000. No exact
    K12 assay construct is inferred.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:ARABCAT-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: The whole23-edge baseline, complete biological pathway/reaction frames
    and three protein-complex pairs were read. MetaCyc22.5 explicitly lists SgbE and
    UlaF as enzymes-not-used. Three Rhea142 directed equations and nine material coefficients
    independently balance against ChEBI255. The two shared intermediates justify material
    handoffs. Native arabinopyranose class and beta-anomer-specific Rhea14822 remain
    distinct.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:ARABCAT-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Complete primary abstracts support AraA hexameric assembly, AraB random
    binding with a sugar-first preference, and AraD Zn-dependent epimerization with
    isotope, mutant and structural support for an aldol cleavage/re-formation mechanism.
    The D120N result supports a proposed acid/base role without directly observing
    proton trajectories. Co/Mn replacement and weak Mg activation remain preparation-dependent.
    Seven short primary quotations match retained source bytes.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:ARABCAT-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: 'The whole baseline and complete draft components, edges, references and
    mappings were read, with targeted refinements inspected. All23 baseline facts
    have explicit dispositions: four excluded links,19 retained/refined links, three
    memberships and three composition edges yield25edges. Two record-scoped mappings
    and participants are removed; current monomer identity and biological alternatives
    remain in the audit. Each selected source reading scope is recorded.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: E. coli record scope, current K12 reference sequences, native MG1655 genomic
      frames and historical B/r preparations are distinguished. Tentative source attribution
      is not converted to exact experimental identity.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The whole23-edge baseline, complete biological pathway/reaction frames
      and three protein-complex pairs were read. MetaCyc22.5 explicitly lists SgbE
      and UlaF as enzymes-not-used. Three Rhea142 directed equations and nine material
      coefficients independently balance against ChEBI255. The two shared intermediates
      justify material handoffs. Native arabinopyranose class and beta-anomer-specific
      Rhea14822 remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'The whole baseline and complete draft components, edges, references and
      mappings were read, with targeted refinements inspected. All23 baseline facts
      have explicit dispositions: four excluded links,19 retained/refined links, three
      memberships and three composition edges yield25edges. Two record-scoped mappings
      and participants are removed; current monomer identity and biological alternatives
      remain in the audit. Each selected source reading scope is recorded.'
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated assertions, reviewed homology, primary genetics/biochemistry
      and proposed mechanisms remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:ARABCAT-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Primary papers remain abstract-only; exact expression constructs, tags,
    full kinetic recipes and figures were not inspected. AraA manganese remains curated
    annotation without a direct experimental evidence code. Current reference identity
    and native complex assignment do not establish that historical B/r preparations
    used the exact K12 sequence. Excluded SgbE/UlaF biochemical activity is not denied.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:ARABCAT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:ARABCAT-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Several primary sources are abstract-only; detailed constructs, kinetic recipes
  and figures are not claimed as inspected.
- AraA manganese annotation remains curated evidence without a direct experimental
  evidence code; cellular occupancy is not inferred.
- Arabinopyranose class and beta-anomer reaction identity are distinguished. No unmeasured
  flux, enzyme channeling or compartment is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both bacterial records were held unchanged during the full suite. Two native complex
  authorities and three Rhea master authorities were added; all prior terms preserved.
  All79 baseline edges have dispositions, yielding81 edges. Twenty Rhea material roles
  balance independently; four native HPr roles preserve carrier-class scope. Six material
  handoffs, two removed arabinose mappings and six refreshed ascorbate labels have
  explicit source support. Historical source recovery, primary construct and inferred
  mechanism limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
