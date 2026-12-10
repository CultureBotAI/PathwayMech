# Scientific self-review of bacterial coenzyme A synthesis causal graph

- Review: 20261210T211000Z-coa-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T20:39:17Z
- Finished UTC: 2026-12-10T21:10:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The bacterial CoA pathway has four balanced reactions, explicit handoffs, native CoaBC and CoaD assemblies, and preparation-qualified primary evidence for each catalytic activity. Full CoaBC versus isolated CoaB, corrected start numbering, CoaD feedback and conditional CoaE oligomerization are kept distinct.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c970f2ab52604c2cac55e074ac8592ddf9a8f3c0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:COA-PWY | data/pathways/coenzyme-a-biosynthesis-i-prokaryotic.yaml | maintained | coenzyme A biosynthesis I (prokaryotic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:COA-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:COA-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:COA-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:COA-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:COA-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:COA-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 1834.06s (0:30:34) =========== |
| just lint | passed | True | MetaCyc:COA-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:COA-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:COA-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch14/kgx | passed | True | MetaCyc:COA-PWY | All 56 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:COA-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:COA-PWY.

CoaBC 12-mer and CoaD 6-mer follow exact native components; COADTRI does not imply a trimer. Three cytosol assignments and three exact protein mapping locators are grounded. Isolated CoaB apparent dimers and sulfate-induced CoaE trimers are not represented as constitutive full-length enzyme assemblies.

### Complete material chemistry

graph: supported. Targets: MetaCyc:COA-PWY.

Four equations balance with21 material roles. CTP ligation is matched by complete native chemistry, not its legacy related Rhea cross-reference. Three material handoffs and four memberships preserve the phosphopantothenate-to-CoA scope; upstream CoaA belongs to the adjoining record.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:COA-PWY.

Isolated His-CoaB product chromatography/MS supports CTP-dependent ligation with coupled CoaA supplying phosphorylated substrate. Untagged full CoaBC chromatography/MS and FMN/mutant observations support decarboxylation/cofactor relationships. CoaD coupled assays/HPLC and CoA inhibition preserve kinetic scope; CoaE coupled assays plus authentic-product NMR support phosphorylation.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:COA-PWY.

All four issued reactions,21 balanced material roles,three handoffs, four memberships, two complexes, two component edges, three cytosol assignments and source cofactor annotations are represented. Four qualified catalytic edges,one FMN edge and one CoA inhibition edge add inspected primary evidence without asserting atomic intermediates or channeling.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:COA-PWY.

The CoaB acyl-CMP MS identification failed and transient flavin oxidation/reduction steps are proposed, not directly observed. Historical CoaBC numbering has a 24-residue start correction. CoaD Ki differs from binding Kd and pH-dependent ligand occupancy. CoaE sulfate trimers concern a separate C-terminal GS-His8 SeMet construct under 0.2 M sulfate; physiological relevance unresolved. Several primary representations lack original PDF bytes/pixels.

### Native and generated agreement

representation: supported. Targets: MetaCyc:COA-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:COA-PWY and exact original frames; Rhea 142; ChEBI 255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | Four equations balance with21 material roles. CTP ligation is matched by complete native chemistry, not its legacy related Rhea cross-reference. Three material handoffs and four memberships preserve the phosphopantothenate-to-CoA scope; upstream CoaA belongs to the adjoining record. |
| identity | UniProtKB:P0ABQ0, P0A6I6, P0A6I9; MetaCyc:CPLX0-341, COADTRI-CPLX and exact monomer/activity frames; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | CoaBC 12-mer and CoaD 6-mer follow exact native components; COADTRI does not imply a trimer. Three cytosol assignments and three exact protein mapping locators are grounded. Isolated CoaB apparent dimers and sulfate-induced CoaE trimers are not represented as constitutive full-length enzyme assemblies. |
| primary | PMID:10922366; PMID:11358972; PMID:12140293; PMID:17873050; PMID:11292795; PMID:12538896; Kupke2000/2001/2002 original author-posted PDF-derived Methods/Results; Miller 2007 and Mishra 2001 complete PMC maintext; all nine Miller figures; OToole 2003 main text and Figure 3. | supports | Isolated His-CoaB product chromatography/MS supports CTP-dependent ligation with coupled CoaA supplying phosphorylated substrate. Untagged full CoaBC chromatography/MS and FMN/mutant observations support decarboxylation/cofactor relationships. CoaD coupled assays/HPLC and CoA inhibition preserve kinetic scope; CoaE coupled assays plus authentic-product NMR support phosphorylation. |
| boundaries | PMID:10922366; PMID:11358972; PMID:12140293; PMID:17873050; PMID:11292795; PMID:12538896; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | The CoaB acyl-CMP MS identification failed and transient flavin oxidation/reduction steps are proposed, not directly observed. Historical CoaBC numbering has a 24-residue start correction. CoaD Ki differs from binding Kd and pH-dependent ligand occupancy. CoaE sulfate trimers concern a separate C-terminal GS-His8 SeMet construct under 0.2 M sulfate; physiological relevance unresolved. Several primary representations lack original PDF bytes/pixels. |
| projection | data/pathways/coenzyme-a-biosynthesis-i-prokaryotic.yaml; pages/records/MetaCyc_COA-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 56 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/coa-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Isolated dimeric CoaB is not full dodecameric CoaBC. Historical sequence numbering differs by24residues; full reference/construct sequence identity unresolved.
- CoaE sulfate-dependent trimer observed in a distinct GS-His8 SeMet construct; not a constitutive complex or physiological sulfate regulation.
- Proposed acyl-CMP and transient flavin-dependent intermediates are not promoted to directly observed atomic steps.
- CoaD CoA Ki differs from binding Kd; pH-dependent binding and assay feedback do not establish cellular thresholds.
- Original Kupke PDFs and page pixels inaccessible; retained PDF-derived text coverage explicit. Other uninspected bibliography remains metadata or annotation-level support.
- Balanced material handoffs do not prove channeling; source annotations are distinguished from inspected primary assays.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full suite. Five MetaCyc complex identities were added from independently inspected native XML names and exact enzymatic activity backlinks; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T211000Z-coa-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial coenzyme A synthesis causal graph
started_at: '2026-12-10T20:39:17Z'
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
summary: The bacterial CoA pathway has four balanced reactions, explicit handoffs,
  native CoaBC and CoaD assemblies, and preparation-qualified primary evidence for
  each catalytic activity. Full CoaBC versus isolated CoaB, corrected start numbering,
  CoaD feedback and conditional CoaE oligomerization are kept distinct.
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
  - path: data/pathways/coenzyme-a-biosynthesis-i-prokaryotic.yaml
    sha256: 9443fd27c462113ba2c10ccbf1c20fe71ea58622db27508e58b3d56197b5daa4
    role: target
  - path: research/causal_graphs/2026-12-10/coa-ecoli-sources.json
    sha256: 631afe474a1ed4a5bc56791ffdb56ab2b7d5e500292f5ea0f80dc7e5998e5422
    role: context
  - path: research/causal_graphs/2026-12-10/fourteenth-batch-authority-additions.json
    sha256: d6bc39e4a6ce053ed9ea7787f6188784cda787a16d656a1b2ce7fa1a9a6fa200
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:COA-PWY
  path: data/pathways/coenzyme-a-biosynthesis-i-prokaryotic.yaml
  label: coenzyme A biosynthesis I (prokaryotic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/coenzyme-a-biosynthesis-i-prokaryotic.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:COA-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:COA-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:COA-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:COA-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:COA-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:COA-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 1834.06s (0:30:34) ===========
  target_ids:
  - MetaCyc:COA-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:COA-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:COA-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:COA-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch14/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch14/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 56 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:COA-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:COA-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:COA-PWY and exact original frames; Rhea 142; ChEBI 255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: Four equations balance with21 material roles. CTP ligation is matched by
    complete native chemistry, not its legacy related Rhea cross-reference. Three
    material handoffs and four memberships preserve the phosphopantothenate-to-CoA
    scope; upstream CoaA belongs to the adjoining record.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0ABQ0, P0A6I6, P0A6I9; MetaCyc:CPLX0-341, COADTRI-CPLX and
    exact monomer/activity frames
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: CoaBC 12-mer and CoaD 6-mer follow exact native components; COADTRI does
    not imply a trimer. Three cytosol assignments and three exact protein mapping
    locators are grounded. Isolated CoaB apparent dimers and sulfate-induced CoaE
    trimers are not represented as constitutive full-length enzyme assemblies.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10922366; PMID:11358972; PMID:12140293; PMID:17873050; PMID:11292795;
    PMID:12538896
  locator: Kupke2000/2001/2002 original author-posted PDF-derived Methods/Results;
    Miller 2007 and Mishra 2001 complete PMC maintext; all nine Miller figures; OToole
    2003 main text and Figure 3.
  summary: Isolated His-CoaB product chromatography/MS supports CTP-dependent ligation
    with coupled CoaA supplying phosphorylated substrate. Untagged full CoaBC chromatography/MS
    and FMN/mutant observations support decarboxylation/cofactor relationships. CoaD
    coupled assays/HPLC and CoA inhibition preserve kinetic scope; CoaE coupled assays
    plus authentic-product NMR support phosphorylation.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:10922366; PMID:11358972; PMID:12140293; PMID:17873050; PMID:11292795;
    PMID:12538896; original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: The CoaB acyl-CMP MS identification failed and transient flavin oxidation/reduction
    steps are proposed, not directly observed. Historical CoaBC numbering has a 24-residue
    start correction. CoaD Ki differs from binding Kd and pH-dependent ligand occupancy.
    CoaE sulfate trimers concern a separate C-terminal GS-His8 SeMet construct under
    0.2 M sulfate; physiological relevance unresolved. Several primary representations
    lack original PDF bytes/pixels.
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/coenzyme-a-biosynthesis-i-prokaryotic.yaml; pages/records/MetaCyc_COA-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T21:10:00Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 56 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/coa-ecoli-sources.json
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
  summary: CoaBC 12-mer and CoaD 6-mer follow exact native components; COADTRI does
    not imply a trimer. Three cytosol assignments and three exact protein mapping
    locators are grounded. Isolated CoaB apparent dimers and sulfate-induced CoaE
    trimers are not represented as constitutive full-length enzyme assemblies.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: K12 reference proteins are distinguished from M15(pREP4)/pQE12 untagged
      CoaBC, M15(pREP4)/pQE8 isolated His-CoaB, JL4-derived coaD in BL21(DE3)/pET14b
      and W3110-derived modified coaE in BL21(DE3). OToole uses MC1061-derived GS-His8
      SeMet protein in DL41. No complete historical/reference sequence equivalence
      is assumed.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four equations balance with21 material roles. CTP ligation is matched by
      complete native chemistry, not its legacy related Rhea cross-reference. Three
      material handoffs and four memberships preserve the phosphopantothenate-to-CoA
      scope; upstream CoaA belongs to the adjoining record.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four issued reactions,21 balanced material roles,three handoffs, four
      memberships, two complexes, two component edges, three cytosol assignments and
      source cofactor annotations are represented. Four qualified catalytic edges,one
      FMN edge and one CoA inhibition edge add inspected primary evidence without
      asserting atomic intermediates or channeling.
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
  - MetaCyc:COA-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: Four equations balance with21 material roles. CTP ligation is matched by
    complete native chemistry, not its legacy related Rhea cross-reference. Three
    material handoffs and four memberships preserve the phosphopantothenate-to-CoA
    scope; upstream CoaA belongs to the adjoining record.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: K12 reference proteins are distinguished from M15(pREP4)/pQE12 untagged
      CoaBC, M15(pREP4)/pQE8 isolated His-CoaB, JL4-derived coaD in BL21(DE3)/pET14b
      and W3110-derived modified coaE in BL21(DE3). OToole uses MC1061-derived GS-His8
      SeMet protein in DL41. No complete historical/reference sequence equivalence
      is assumed.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four equations balance with21 material roles. CTP ligation is matched by
      complete native chemistry, not its legacy related Rhea cross-reference. Three
      material handoffs and four memberships preserve the phosphopantothenate-to-CoA
      scope; upstream CoaA belongs to the adjoining record.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four issued reactions,21 balanced material roles,three handoffs, four
      memberships, two complexes, two component edges, three cytosol assignments and
      source cofactor annotations are represented. Four qualified catalytic edges,one
      FMN edge and one CoA inhibition edge add inspected primary evidence without
      asserting atomic intermediates or channeling.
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
  - MetaCyc:COA-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Isolated His-CoaB product chromatography/MS supports CTP-dependent ligation
    with coupled CoaA supplying phosphorylated substrate. Untagged full CoaBC chromatography/MS
    and FMN/mutant observations support decarboxylation/cofactor relationships. CoaD
    coupled assays/HPLC and CoA inhibition preserve kinetic scope; CoaE coupled assays
    plus authentic-product NMR support phosphorylation.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: K12 reference proteins are distinguished from M15(pREP4)/pQE12 untagged
      CoaBC, M15(pREP4)/pQE8 isolated His-CoaB, JL4-derived coaD in BL21(DE3)/pET14b
      and W3110-derived modified coaE in BL21(DE3). OToole uses MC1061-derived GS-His8
      SeMet protein in DL41. No complete historical/reference sequence equivalence
      is assumed.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four equations balance with21 material roles. CTP ligation is matched by
      complete native chemistry, not its legacy related Rhea cross-reference. Three
      material handoffs and four memberships preserve the phosphopantothenate-to-CoA
      scope; upstream CoaA belongs to the adjoining record.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four issued reactions,21 balanced material roles,three handoffs, four
      memberships, two complexes, two component edges, three cytosol assignments and
      source cofactor annotations are represented. Four qualified catalytic edges,one
      FMN edge and one CoA inhibition edge add inspected primary evidence without
      asserting atomic intermediates or channeling.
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
  - MetaCyc:COA-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All four issued reactions,21 balanced material roles,three handoffs, four
    memberships, two complexes, two component edges, three cytosol assignments and
    source cofactor annotations are represented. Four qualified catalytic edges,one
    FMN edge and one CoA inhibition edge add inspected primary evidence without asserting
    atomic intermediates or channeling.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K12 reference proteins are distinguished from M15(pREP4)/pQE12 untagged
      CoaBC, M15(pREP4)/pQE8 isolated His-CoaB, JL4-derived coaD in BL21(DE3)/pET14b
      and W3110-derived modified coaE in BL21(DE3). OToole uses MC1061-derived GS-His8
      SeMet protein in DL41. No complete historical/reference sequence equivalence
      is assumed.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four equations balance with21 material roles. CTP ligation is matched by
      complete native chemistry, not its legacy related Rhea cross-reference. Three
      material handoffs and four memberships preserve the phosphopantothenate-to-CoA
      scope; upstream CoaA belongs to the adjoining record.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four issued reactions,21 balanced material roles,three handoffs, four
      memberships, two complexes, two component edges, three cytosol assignments and
      source cofactor annotations are represented. Four qualified catalytic edges,one
      FMN edge and one CoA inhibition edge add inspected primary evidence without
      asserting atomic intermediates or channeling.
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
  - MetaCyc:COA-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: The CoaB acyl-CMP MS identification failed and transient flavin oxidation/reduction
    steps are proposed, not directly observed. Historical CoaBC numbering has a 24-residue
    start correction. CoaD Ki differs from binding Kd and pH-dependent ligand occupancy.
    CoaE sulfate trimers concern a separate C-terminal GS-His8 SeMet construct under
    0.2 M sulfate; physiological relevance unresolved. Several primary representations
    lack original PDF bytes/pixels.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: K12 reference proteins are distinguished from M15(pREP4)/pQE12 untagged
      CoaBC, M15(pREP4)/pQE8 isolated His-CoaB, JL4-derived coaD in BL21(DE3)/pET14b
      and W3110-derived modified coaE in BL21(DE3). OToole uses MC1061-derived GS-His8
      SeMet protein in DL41. No complete historical/reference sequence equivalence
      is assumed.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four equations balance with21 material roles. CTP ligation is matched by
      complete native chemistry, not its legacy related Rhea cross-reference. Three
      material handoffs and four memberships preserve the phosphopantothenate-to-CoA
      scope; upstream CoaA belongs to the adjoining record.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four issued reactions,21 balanced material roles,three handoffs, four
      memberships, two complexes, two component edges, three cytosol assignments and
      source cofactor annotations are represented. Four qualified catalytic edges,one
      FMN edge and one CoA inhibition edge add inspected primary evidence without
      asserting atomic intermediates or channeling.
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
  - MetaCyc:COA-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:COA-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Isolated dimeric CoaB is not full dodecameric CoaBC. Historical sequence numbering
  differs by24residues; full reference/construct sequence identity unresolved.
- CoaE sulfate-dependent trimer observed in a distinct GS-His8 SeMet construct; not
  a constitutive complex or physiological sulfate regulation.
- Proposed acyl-CMP and transient flavin-dependent intermediates are not promoted
  to directly observed atomic steps.
- CoaD CoA Ki differs from binding Kd; pH-dependent binding and assay feedback do
  not establish cellular thresholds.
- Original Kupke PDFs and page pixels inaccessible; retained PDF-derived text coverage
  explicit. Other uninspected bibliography remains metadata or annotation-level support.
- Balanced material handoffs do not prove channeling; source annotations are distinguished
  from inspected primary assays.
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
