# Scientific self-review of bacterial anaerobic L-ascorbate degradation graph

- Review: 20261211T073953Z-ascorbate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T06:06:38Z
- Finished UTC: 2026-12-11T07:39:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All56 baseline graph facts are retained with refreshed evidence. The five-event biological route includes source-qualified HPr-fed uptake/phosphorylation and four downstream reactions. Eleven Rhea material roles balance independently, four native transport roles preserve carrier scope, and four material handoffs connect the route. Regulatory and construct contexts remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f8fa31b6186360df84cd6ba2b5f9e4c4c7066cde.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-301 | data/pathways/l-ascorbate-degradation-i.yaml | maintained | L-ascorbate degradation I (bacterial, anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-301 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-301 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-301 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-301 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-301 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-301 | ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) =========== |
| just lint | passed | True | MetaCyc:PWY0-301 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-301 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-301 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch26/kgx | passed | True | MetaCyc:PWY0-301 | All 56 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-301 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY0-301.

Ten current reviewed K12 protein identities, seven direct native monomer joins, UlaG6/UlaD2/UlaABC2:1:1 composition and two exact MG1655 NCBI Gene responses were inspected. Current NCBI bytes match historical hashes. Three new Rhea master authority terms preserve existing Rhea18499 authority provenance. BW25113 genetics, MG1655 source genes expressed in BL21(DE3), JM101/PB11 generalPTS comparison and JA134 reporter backgrounds remain distinct.

### Complete material chemistry

graph: supported. Targets: MetaCyc:PWY0-301.

Fresh MetaCyc22.5 biological frames corroborate four downstream core reactions and an incoming PTS link. Historical27.0 original pathway bytes were not recovered; the five-event biological boundary is retained without claiming a fresh27.0 read. Rhea28804,14354,18499 and22369 retain direction, including reverse18499. Eleven roles balance atoms/charge. Native HPr carrier classes retain four unit roles; generic Rhea42437 is a comparison, not exact native relay equivalence. Native ascorbate6P has a direct ChEBI mapping but one unspecified InChI center.

### Catalytic and cofactor evidence

evidence: supported. Targets: MetaCyc:PWY0-301.

The complete scientific body, tables, captions and23 main figure images of11741871,12644495,14996803 and17053069 were inspected. They support purified tag-cleaved UlaDEF activities, collective UlaABC transport/phosphorylation, regulator/promoter-specific effects and the Mg-containing EI crystal model. Additional complete abstracts support UlaG Mn/Co lactonase, UlaR ascorbate6P effector, UlaD Mg mechanisms and UlaA homodimer. PtsI main structural analysis usesSeMet EI with Mg/PEP thenoxalate; HPr positioning and domain motion are models.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY0-301.

The full baseline and complete draft projections, followed by targeted source-locator and evidence-code refinements, were inspected. All56original edges have dispositions; no catalytic, regulatory, membership or PPP interface fact was silently removed. Four prior ordering edges become material handoffs. Six source-mapping labels are refreshed to exact native labels while identities remain unchanged. Short primary quotations match the cited bytes. Historical source limitations and pending publication do not become completed retrieval or sharing claims.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:PWY0-301.

HPr residue classes are protein-bound, not free amino acids or a direct HPr-to-sugar transfer. UlaB Cys9/UlaC His68 assignments remain inferred. UlaF Zn and cytoplasmic annotations retain inference codes.2015UlaA reports11segments versus earlier predictions. UlaG2010/UlaR2008 remain abstract-only. PtsI supporting information and referenced expression protocol were not inspected; WT andSeMet are distinct. Conditional aerobic17906139 context is not added as an unconditional alternate route.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-301.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY0-301; original native source; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | Fresh MetaCyc22.5 biological frames corroborate four downstream core reactions and an incoming PTS link. Historical27.0 original pathway bytes were not recovered; the five-event biological boundary is retained without claiming a fresh27.0 read. Rhea28804,14354,18499 and22369 retain direction, including reverse18499. Eleven roles balance atoms/charge. Native HPr carrier classes retain four unit roles; generic Rhea42437 is a comparison, not exact native relay equivalence. Native ascorbate6P has a direct ChEBI mapping but one unspecified InChI center. |
| identity | UniProtKB:P39304; UniProtKB:P39301; UniProtKB:P0A9W0; UniProtKB:P69820; UniProtKB:P39306; UniProtKB:P39300; UniProtKB:P69822; UniProtKB:P39305; UniProtKB:P08839; UniProtKB:P0AA04; Complete exact source objects and evidence annotations. | supports | Ten current reviewed K12 protein identities, seven direct native monomer joins, UlaG6/UlaD2/UlaABC2:1:1 composition and two exact MG1655 NCBI Gene responses were inspected. Current NCBI bytes match historical hashes. Three new Rhea master authority terms preserve existing Rhea18499 authority provenance. BW25113 genetics, MG1655 source genes expressed in BL21(DE3), JM101/PB11 generalPTS comparison and JA134 reporter backgrounds remain distinct. |
| primary | PMID:11741871; PMID:12644495; PMID:14996803; PMID:20359483; PMID:18844374; PMID:17053069; PMID:11900527; PMID:15157077; PMID:25686089; PMCs134747,151508,355983,1618308: full main body, Tables and23 main figure pixels; supplements not inspected, bibliography partial except11741871. Original EuropePMC abstracts20359483,18844374,11900527,15157077,25686089;17906139 is context only. | supports | The complete scientific body, tables, captions and23 main figure images of11741871,12644495,14996803 and17053069 were inspected. They support purified tag-cleaved UlaDEF activities, collective UlaABC transport/phosphorylation, regulator/promoter-specific effects and the Mg-containing EI crystal model. Additional complete abstracts support UlaG Mn/Co lactonase, UlaR ascorbate6P effector, UlaD Mg mechanisms and UlaA homodimer. PtsI main structural analysis usesSeMet EI with Mg/PEP thenoxalate; HPr positioning and domain motion are models. |
| boundaries | PMID:11741871; PMID:12644495; PMID:14996803; PMID:20359483; PMID:18844374; PMID:17053069; PMID:11900527; PMID:15157077; PMID:25686089; PMCs134747,151508,355983,1618308: full main body, Tables and23 main figure pixels; supplements not inspected, bibliography partial except11741871. Original EuropePMC abstracts20359483,18844374,11900527,15157077,25686089;17906139 is context only. | supports | HPr residue classes are protein-bound, not free amino acids or a direct HPr-to-sugar transfer. UlaB Cys9/UlaC His68 assignments remain inferred. UlaF Zn and cytoplasmic annotations retain inference codes.2015UlaA reports11segments versus earlier predictions. UlaG2010/UlaR2008 remain abstract-only. PtsI supporting information and referenced expression protocol were not inspected; WT andSeMet are distinct. Conditional aerobic17906139 context is not added as an unconditional alternate route. |
| projection | data/pathways/l-ascorbate-degradation-i.yaml; pages/records/MetaCyc_PWY0-301.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 56 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ascorbate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical MetaCyc/EcoCyc27.0 original source files were not recovered from the inspected locations or timed-out service. Fresh22.5 biological frames corroborate the route; authoritative issued identity snapshots remain independently pinned. Unused historical EcoCyc references are preserved in audit provenance.
- Native ascorbate6P chemical mapping is the direct source ChEBI cross-reference; one source InChI center is unspecified. Whole-protein HPr formulas are not supplied, and generic Rhea comparison is not native relay proof.
- UlaG2010,UlaR2008 and supplemental structural sources remain abstract-only; main PtsI structural paper was read, but its supporting information and referenced expression protocol were not.
- No elementary catalytic trajectories, individual UlaB kinetics, cellular metal occupancy, unqualified aerobic growth or enzyme channeling is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both bacterial records were held unchanged during the full suite. Two native complex authorities and three Rhea master authorities were added; all prior terms preserved. All79 baseline edges have dispositions, yielding81 edges. Twenty Rhea material roles balance independently; four native HPr roles preserve carrier-class scope. Six material handoffs, two removed arabinose mappings and six refreshed ascorbate labels have explicit source support. Historical source recovery, primary construct and inferred mechanism limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T073953Z-ascorbate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial anaerobic L-ascorbate degradation graph
started_at: '2026-12-11T06:06:38Z'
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
summary: All56 baseline graph facts are retained with refreshed evidence. The five-event
  biological route includes source-qualified HPr-fed uptake/phosphorylation and four
  downstream reactions. Eleven Rhea material roles balance independently, four native
  transport roles preserve carrier scope, and four material handoffs connect the route.
  Regulatory and construct contexts remain explicit.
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
  - path: data/pathways/l-ascorbate-degradation-i.yaml
    sha256: 8fdac908484229b62c0334409efba6014f08ab2f767531d5697de4004c7ade2d
    role: target
  - path: research/causal_graphs/2026-12-10/ascorbate-bacteria-sources.json
    sha256: 78370d49190c32dfaf832c028ee0a9769027ce351af209883928e6ff1d5159ca
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-sixth-batch-authority-additions.json
    sha256: 7151c6175072ab1efb4e6d913e751c3a642143b81c72c394ec8f0b7071e0ed86
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-301
  path: data/pathways/l-ascorbate-degradation-i.yaml
  label: L-ascorbate degradation I (bacterial, anaerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-ascorbate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-301
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-301
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-301
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-301
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-301
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-301
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) ===========
  target_ids:
  - MetaCyc:PWY0-301
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-301
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-301
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PWY0-301
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch26/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch26/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 56 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-301
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-301
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY0-301; original native source; Rhea142; ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: Fresh MetaCyc22.5 biological frames corroborate four downstream core reactions
    and an incoming PTS link. Historical27.0 original pathway bytes were not recovered;
    the five-event biological boundary is retained without claiming a fresh27.0 read.
    Rhea28804,14354,18499 and22369 retain direction, including reverse18499. Eleven
    roles balance atoms/charge. Native HPr carrier classes retain four unit roles;
    generic Rhea42437 is a comparison, not exact native relay equivalence. Native
    ascorbate6P has a direct ChEBI mapping but one unspecified InChI center.
  accessed_at: '2026-12-11T07:39:53Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P39304; UniProtKB:P39301; UniProtKB:P0A9W0; UniProtKB:P69820;
    UniProtKB:P39306; UniProtKB:P39300; UniProtKB:P69822; UniProtKB:P39305; UniProtKB:P08839;
    UniProtKB:P0AA04
  locator: Complete exact source objects and evidence annotations.
  summary: Ten current reviewed K12 protein identities, seven direct native monomer
    joins, UlaG6/UlaD2/UlaABC2:1:1 composition and two exact MG1655 NCBI Gene responses
    were inspected. Current NCBI bytes match historical hashes. Three new Rhea master
    authority terms preserve existing Rhea18499 authority provenance. BW25113 genetics,
    MG1655 source genes expressed in BL21(DE3), JM101/PB11 generalPTS comparison and
    JA134 reporter backgrounds remain distinct.
  accessed_at: '2026-12-11T07:39:53Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:11741871; PMID:12644495; PMID:14996803; PMID:20359483; PMID:18844374;
    PMID:17053069; PMID:11900527; PMID:15157077; PMID:25686089
  locator: 'PMCs134747,151508,355983,1618308: full main body, Tables and23 main figure
    pixels; supplements not inspected, bibliography partial except11741871. Original
    EuropePMC abstracts20359483,18844374,11900527,15157077,25686089;17906139 is context
    only.'
  summary: The complete scientific body, tables, captions and23 main figure images
    of11741871,12644495,14996803 and17053069 were inspected. They support purified
    tag-cleaved UlaDEF activities, collective UlaABC transport/phosphorylation, regulator/promoter-specific
    effects and the Mg-containing EI crystal model. Additional complete abstracts
    support UlaG Mn/Co lactonase, UlaR ascorbate6P effector, UlaD Mg mechanisms and
    UlaA homodimer. PtsI main structural analysis usesSeMet EI with Mg/PEP thenoxalate;
    HPr positioning and domain motion are models.
  accessed_at: '2026-12-11T07:39:53Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:11741871; PMID:12644495; PMID:14996803; PMID:20359483; PMID:18844374;
    PMID:17053069; PMID:11900527; PMID:15157077; PMID:25686089
  locator: 'PMCs134747,151508,355983,1618308: full main body, Tables and23 main figure
    pixels; supplements not inspected, bibliography partial except11741871. Original
    EuropePMC abstracts20359483,18844374,11900527,15157077,25686089;17906139 is context
    only.'
  summary: HPr residue classes are protein-bound, not free amino acids or a direct
    HPr-to-sugar transfer. UlaB Cys9/UlaC His68 assignments remain inferred. UlaF
    Zn and cytoplasmic annotations retain inference codes.2015UlaA reports11segments
    versus earlier predictions. UlaG2010/UlaR2008 remain abstract-only. PtsI supporting
    information and referenced expression protocol were not inspected; WT andSeMet
    are distinct. Conditional aerobic17906139 context is not added as an unconditional
    alternate route.
  accessed_at: '2026-12-11T07:39:53Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-ascorbate-degradation-i.yaml; pages/records/MetaCyc_PWY0-301.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T07:39:53Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 56 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ascorbate-bacteria-sources.json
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
  summary: Ten current reviewed K12 protein identities, seven direct native monomer
    joins, UlaG6/UlaD2/UlaABC2:1:1 composition and two exact MG1655 NCBI Gene responses
    were inspected. Current NCBI bytes match historical hashes. Three new Rhea master
    authority terms preserve existing Rhea18499 authority provenance. BW25113 genetics,
    MG1655 source genes expressed in BL21(DE3), JM101/PB11 generalPTS comparison and
    JA134 reporter backgrounds remain distinct.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY0-301
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: Fresh MetaCyc22.5 biological frames corroborate four downstream core reactions
    and an incoming PTS link. Historical27.0 original pathway bytes were not recovered;
    the five-event biological boundary is retained without claiming a fresh27.0 read.
    Rhea28804,14354,18499 and22369 retain direction, including reverse18499. Eleven
    roles balance atoms/charge. Native HPr carrier classes retain four unit roles;
    generic Rhea42437 is a comparison, not exact native relay equivalence. Native
    ascorbate6P has a direct ChEBI mapping but one unspecified InChI center.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-301
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: The complete scientific body, tables, captions and23 main figure images
    of11741871,12644495,14996803 and17053069 were inspected. They support purified
    tag-cleaved UlaDEF activities, collective UlaABC transport/phosphorylation, regulator/promoter-specific
    effects and the Mg-containing EI crystal model. Additional complete abstracts
    support UlaG Mn/Co lactonase, UlaR ascorbate6P effector, UlaD Mg mechanisms and
    UlaA homodimer. PtsI main structural analysis usesSeMet EI with Mg/PEP thenoxalate;
    HPr positioning and domain motion are models.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY0-301
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: The full baseline and complete draft projections, followed by targeted
    source-locator and evidence-code refinements, were inspected. All56original edges
    have dispositions; no catalytic, regulatory, membership or PPP interface fact
    was silently removed. Four prior ordering edges become material handoffs. Six
    source-mapping labels are refreshed to exact native labels while identities remain
    unchanged. Short primary quotations match the cited bytes. Historical source limitations
    and pending publication do not become completed retrieval or sharing claims.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K12/MG1655 reference identity is separated from BW25113 transport assays,
      JM101/PB11 combined ptsHIcrr deletion, JA134 reporters and BL21(DE3) recombinant
      expression. No universal bacterial or aerobic growth inference.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Fresh MetaCyc22.5 biological frames corroborate four downstream core reactions
      and an incoming PTS link. Historical27.0 original pathway bytes were not recovered;
      the five-event biological boundary is retained without claiming a fresh27.0
      read. Rhea28804,14354,18499 and22369 retain direction, including reverse18499.
      Eleven roles balance atoms/charge. Native HPr carrier classes retain four unit
      roles; generic Rhea42437 is a comparison, not exact native relay equivalence.
      Native ascorbate6P has a direct ChEBI mapping but one unspecified InChI center.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: The full baseline and complete draft projections, followed by targeted
      source-locator and evidence-code refinements, were inspected. All56original
      edges have dispositions; no catalytic, regulatory, membership or PPP interface
      fact was silently removed. Four prior ordering edges become material handoffs.
      Six source-mapping labels are refreshed to exact native labels while identities
      remain unchanged. Short primary quotations match the cited bytes. Historical
      source limitations and pending publication do not become completed retrieval
      or sharing claims.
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
  - MetaCyc:PWY0-301
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: HPr residue classes are protein-bound, not free amino acids or a direct
    HPr-to-sugar transfer. UlaB Cys9/UlaC His68 assignments remain inferred. UlaF
    Zn and cytoplasmic annotations retain inference codes.2015UlaA reports11segments
    versus earlier predictions. UlaG2010/UlaR2008 remain abstract-only. PtsI supporting
    information and referenced expression protocol were not inspected; WT andSeMet
    are distinct. Conditional aerobic17906139 context is not added as an unconditional
    alternate route.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY0-301
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-301
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical MetaCyc/EcoCyc27.0 original source files were not recovered from the
  inspected locations or timed-out service. Fresh22.5 biological frames corroborate
  the route; authoritative issued identity snapshots remain independently pinned.
  Unused historical EcoCyc references are preserved in audit provenance.
- Native ascorbate6P chemical mapping is the direct source ChEBI cross-reference;
  one source InChI center is unspecified. Whole-protein HPr formulas are not supplied,
  and generic Rhea comparison is not native relay proof.
- UlaG2010,UlaR2008 and supplemental structural sources remain abstract-only; main
  PtsI structural paper was read, but its supporting information and referenced expression
  protocol were not.
- No elementary catalytic trajectories, individual UlaB kinetics, cellular metal occupancy,
  unqualified aerobic growth or enzyme channeling is inferred.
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
