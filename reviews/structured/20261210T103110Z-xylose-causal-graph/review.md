# E. coli xylose utilization: chemical forms, native scope and primary XylB catalysis

- Review: 20261210T103110Z-xylose-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T10:31:06Z
- Finished UTC: 2026-12-10T10:31:10Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The native two-reaction module has verified unit stoichiometry, explicit membership and primary construct-qualified XylB catalysis while preserving the distinction between xylulose chemical forms.

## Scope And Provenance

Complete selected microbial pathway record and generated graph, with bidirectional source coverage checks.

Selection: One exact target from the frozen285-record corpus; no corpus-wide verdict.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 86db76f2b5a3b40b95f9806da147c796f2c528b4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:XYLCAT-PWY | data/pathways/d-xylose-degradation-i.yaml | maintained | D-xylose degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:XYLCAT-PWY | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just check-identifiers | passed | True | MetaCyc:XYLCAT-PWY | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just validate-history | passed | True | MetaCyc:XYLCAT-PWY | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just check-pages | passed | True | MetaCyc:XYLCAT-PWY | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just validate | passed | True | MetaCyc:XYLCAT-PWY | Repository-wide gate completed with exit0; scientific support assessed separately. |
| just test | passed | True | MetaCyc:XYLCAT-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2840.66s (0:47:20) =========== |
| just lint | passed | True | MetaCyc:XYLCAT-PWY | All checks passed after updating the existing glycogen identity regression. |
| just render-pages | passed | True | MetaCyc:XYLCAT-PWY | Rendered all285 records; all four updated component/evidence tables read. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch2/kgx | passed | True | MetaCyc:XYLCAT-PWY | All50 batch edges preserve maintained endpoints, evidence arrays and construct qualifiers. |
| git diff --check | passed | True | MetaCyc:XYLCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Pathway, protein and assay taxa

identity: supported. Targets: MetaCyc:XYLCAT-PWY.

The native MG1655 module, K-12 reviewed annotations and unspecified-strain E. coli recombinant enzyme have separate provenance.

### Exact chemistry and source ordering

graph: supported. Targets: MetaCyc:XYLCAT-PWY.

Seven unit material coefficients and both module membership edges match native sources. Temporal ordering retains an explicit chemical-form distinction without an invented ring-opening enzyme or exact synonym.

### Reviewed and primary catalysis

evidence: supported. Targets: MetaCyc:XYLCAT-PWY.

Reviewed catalytic annotations use catalyzes. A separate primary edge captures the cleaved recombinant XylB preparation and ADP assay; database cofactor/location claims retain their source tier.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:XYLCAT-PWY.

The regenerated component/evidence projection and KGX preserve the curated biological scope and construct qualifiers.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:XYLCAT-PWY; Complete exact MetaCyc22.5 XML: species, reaction-list, ordering, layouts and comment | supports | Native source species is MG1655 and the module has exactly xylose isomerization followed by xylulose phosphorylation. Transport and downstream pentose phosphate reactions are outside the module. |
| chemistry | RHEA:10964; RHEA:22816; Complete Rhea142 family closure, sides, contains1, compounds, EC and MetaCyc mappings | supports | All seven material edges have unit coefficients. Alpha-xylulofuranose product and the different D-xylulose substrate retain distinct identifiers, so temporal ordering does not imply identical-metabolite transfer. |
| proteins | UniProtKB:P00944; UniProtKB:P09099; Complete reviewed entries198 and169; taxon83333, catalytic activities, location, cofactor and exact native cross-references | supports | K-12 protein catalytic assignments are distinct from the native MG1655 frame and primary recombinant donor. XylA Mg binding remains by similarity; no new XylB cofactor/complex claim is inferred. |
| primary | PMID:17123542; DOI:10.1016/j.jmb.2006.10.068; PMC1995121; Complete original PMC manuscript Methods and Results; cloning/expression/cleavage and kinetic assay sections | supports | Purified recombinant XylB phosphorylated xylulose in a coupled ADP assay. The donor strain and final termini were not established. Modeled ternary closure and proposed elementary catalytic steps are not treated as observed structures. |
| projection | data/pathways/d-xylose-degradation-i.yaml; pages/records/MetaCyc_XYLCAT-PWY.html; Complete maintained record and regenerated component/evidence tables; all target KGX edges | supports | Read the complete target and projection. Compared all17 KGX edge endpoints, evidence arrays and endpoint qualifiers to maintained inputs. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/xylose-sources.json; Claim-specific primary methods/results and exact native source objects; retained source hashes and library publication state | supports | Selected source bytes and provenance are retained. Failed or deferred Drive publication is not shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- No exact equivalence or direct handoff is asserted between the distinct Rhea xylulose forms.
- XylA Mg-binding evidence remains similarity-based; its cited primary papers were not independently inspected.
- Primary XylB donor strain and post-cleavage termini remain unspecified.
- No modeled ternary conformation, elementary catalytic mechanism or assembly stoichiometry is promoted to experimental fact.
- Only this target is assessed. Remaining corpus entries require their own scientific review.
- Selected imports are durable locally; only explicitly verified library receipts establish publication.
- No native status promotion is implied. Historical reviews remain immutable.
- An initial batch test run exposed the obsolete glycogen product-ID assertion and was stopped. The isolated failure was confirmed, the independently supported expected ID was updated, and the full suite was rerun.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T103110Z-xylose-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli xylose utilization: chemical forms, native scope and primary XylB
  catalysis'
started_at: '2026-12-10T10:31:06Z'
finished_at: '2026-12-10T10:31:10Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed this record. No independent
    or human scientific approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The native two-reaction module has verified unit stoichiometry, explicit
  membership and primary construct-qualified XylB catalysis while preserving the distinction
  between xylulose chemical forms.
source:
  git_revision: 86db76f2b5a3b40b95f9806da147c796f2c528b4
  state: working_tree
  inputs:
  - path: data/identifier_authorities/ontology.json
    sha256: 1b9465af79615504fc6c5039751a0400c938b2e25ff85bc4fcbbcf82e509fc7a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 3065caa74645fc57ffedef023ee29a8d153b3eca4cd0d4d489dbd0f9c52bcba6
    role: context
  - path: data/pathways/d-xylose-degradation-i.yaml
    sha256: 4eddce0e04017548bc12d1035a1a11f55b69c0b5edf8d241395c75cb041625c3
    role: target
  - path: research/causal_graphs/2026-12-10/xylose-sources.json
    sha256: 393de05dc81ba585123578e1bba878f6ad33185ab80b86c25694e0ede47c3d8d
    role: context
targets:
- target_id: MetaCyc:XYLCAT-PWY
  path: data/pathways/d-xylose-degradation-i.yaml
  label: D-xylose degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-xylose-degradation-i.yaml
    role: maintained scientific pathway record
scope:
  description: Complete selected microbial pathway record and generated graph, with
    bidirectional source coverage checks.
  selection: One exact target from the frozen285-record corpus; no corpus-wide verdict.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:XYLCAT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - MetaCyc:XYLCAT-PWY
- check_id: gate-2
  name: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - MetaCyc:XYLCAT-PWY
- check_id: gate-3
  name: just validate-history
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - MetaCyc:XYLCAT-PWY
- check_id: gate-4
  name: just check-pages
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - MetaCyc:XYLCAT-PWY
- check_id: gate-5
  name: just validate
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  summary: Repository-wide gate completed with exit0; scientific support assessed
    separately.
  target_ids:
  - MetaCyc:XYLCAT-PWY
- check_id: gate-6
  name: just test
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just test
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2840.66s (0:47:20) ===========
  target_ids:
  - MetaCyc:XYLCAT-PWY
- check_id: gate-7
  name: just lint
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  summary: All checks passed after updating the existing glycogen identity regression.
  target_ids:
  - MetaCyc:XYLCAT-PWY
- check_id: gate-8
  name: just render-pages
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  summary: Rendered all285 records; all four updated component/evidence tables read.
  target_ids:
  - MetaCyc:XYLCAT-PWY
- check_id: gate-9
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch2/kgx
  status: passed
  required: true
  exit_code: 0
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch2/kgx
  summary: All50 batch edges preserve maintained endpoints, evidence arrays and construct
    qualifiers.
  target_ids:
  - MetaCyc:XYLCAT-PWY
- check_id: gate-10
  name: git diff --check
  status: passed
  required: true
  exit_code: 0
  command: git diff --check
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:XYLCAT-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:XYLCAT-PWY
  locator: 'Complete exact MetaCyc22.5 XML: species, reaction-list, ordering, layouts
    and comment'
  summary: Native source species is MG1655 and the module has exactly xylose isomerization
    followed by xylulose phosphorylation. Transport and downstream pentose phosphate
    reactions are outside the module.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: chemistry
  kind: database
  reference: RHEA:10964; RHEA:22816
  locator: Complete Rhea142 family closure, sides, contains1, compounds, EC and MetaCyc
    mappings
  summary: All seven material edges have unit coefficients. Alpha-xylulofuranose product
    and the different D-xylulose substrate retain distinct identifiers, so temporal
    ordering does not imply identical-metabolite transfer.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: proteins
  kind: database
  reference: UniProtKB:P00944; UniProtKB:P09099
  locator: Complete reviewed entries198 and169; taxon83333, catalytic activities,
    location, cofactor and exact native cross-references
  summary: K-12 protein catalytic assignments are distinct from the native MG1655
    frame and primary recombinant donor. XylA Mg binding remains by similarity; no
    new XylB cofactor/complex claim is inferred.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:17123542; DOI:10.1016/j.jmb.2006.10.068; PMC1995121
  locator: Complete original PMC manuscript Methods and Results; cloning/expression/cleavage
    and kinetic assay sections
  summary: Purified recombinant XylB phosphorylated xylulose in a coupled ADP assay.
    The donor strain and final termini were not established. Modeled ternary closure
    and proposed elementary catalytic steps are not treated as observed structures.
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/d-xylose-degradation-i.yaml; pages/records/MetaCyc_XYLCAT-PWY.html
  locator: Complete maintained record and regenerated component/evidence tables; all
    target KGX edges
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
  summary: Read the complete target and projection. Compared all17 KGX edge endpoints,
    evidence arrays and endpoint qualifiers to maintained inputs.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/xylose-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    retained source hashes and library publication state
  accessed_at: '2026-12-10T10:31:10Z'
  support: supports
  summary: Selected source bytes and provenance are retained. Failed or deferred Drive
    publication is not shared availability.
  search_scope: Bounded to this microbial pathway and its exact sources; hidden and
    ignored local files included when establishing absence.
assessments:
- assessment_id: scope
  area: identity
  topic: Pathway, protein and assay taxa
  summary: The native MG1655 module, K-12 reviewed annotations and unspecified-strain
    E. coli recombinant enzyme have separate provenance.
  evidence_ids:
  - native
  - proteins
  - primary
  dimensions:
  - name: taxon_scope
    value: MG1655 native pathway; K-12 annotations; unspecified E. coli donor in primary
      assay
    definition: Database strain scope is not automatically assigned to an experimental
      construct.
    evidence_ids:
    - native
    - proteins
    - primary
  outcome: supported
  target_ids:
  - MetaCyc:XYLCAT-PWY
- assessment_id: flow
  area: graph
  topic: Exact chemistry and source ordering
  summary: Seven unit material coefficients and both module membership edges match
    native sources. Temporal ordering retains an explicit chemical-form distinction
    without an invented ring-opening enzyme or exact synonym.
  evidence_ids:
  - native
  - chemistry
  outcome: supported
  target_ids:
  - MetaCyc:XYLCAT-PWY
- assessment_id: catalysis
  area: evidence
  topic: Reviewed and primary catalysis
  summary: Reviewed catalytic annotations use catalyzes. A separate primary edge captures
    the cleaved recombinant XylB preparation and ADP assay; database cofactor/location
    claims retain their source tier.
  evidence_ids:
  - proteins
  - primary
  dimensions:
  - name: construct
    value: BL21* expression; pTYB2 intein fusion followed by cleavage
    definition: The assayed purified preparation is qualified without inventing final
      terminal sequence identity.
    evidence_ids:
    - primary
  outcome: supported
  target_ids:
  - MetaCyc:XYLCAT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The regenerated component/evidence projection and KGX preserve the curated
    biological scope and construct qualifiers.
  target_ids:
  - MetaCyc:XYLCAT-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- No exact equivalence or direct handoff is asserted between the distinct Rhea xylulose
  forms.
- XylA Mg-binding evidence remains similarity-based; its cited primary papers were
  not independently inspected.
- Primary XylB donor strain and post-cleavage termini remain unspecified.
- No modeled ternary conformation, elementary catalytic mechanism or assembly stoichiometry
  is promoted to experimental fact.
- Only this target is assessed. Remaining corpus entries require their own scientific
  review.
- Selected imports are durable locally; only explicitly verified library receipts
  establish publication.
notes:
- No native status promotion is implied. Historical reviews remain immutable.
- An initial batch test run exposed the obsolete glycogen product-ID assertion and
  was stopped. The isolated failure was confirmed, the independently supported expected
  ID was updated, and the full suite was rerun.
```
