# Scientific self-review of methionine salvage pathway

- Review: 20261211T154945Z-methionine-salvage-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T14:54:20Z
- Finished UTC: 2026-12-11T15:49:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Eighty-nine yeast edges include seven exact chemical handoffs while retaining native GO-CAM identities and compartment limits. Gene, construct, donor and cofactor evidence are explicit; generic terminal chemistry and imported activity-type mismatches remain bounded.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 239e694c01207d4d69a62aeb278c3ebda333de06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-64 | data/pathways/methionine-salvage-pathway.yaml | maintained | methionine salvage pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-64 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-64 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-64 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-64 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-64 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-64 | ========== 8251 passed, 3 skipped, 12 warnings in 2886.44s (0:48:06) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-64 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-64 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-64 | 9 exact source-element locator comments refreshed; all mapping identities and every other export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch36/kgx | passed | True | gomodel:YeastPathways_PWY3O-64 | All 89 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-64 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact identity and experimental scope

identity: supported. Targets: gomodel:YeastPathways_PWY3O-64.

Nine current reviewed S288C proteins have exact SGD bridges. 2G80 is a twelve-residue tag plus fourteen-residue historical extension plus current Utr4; 1W2W fragments match current Mri1 intervals; 4JE5 is GHM plus exact current Aro8. Crystal fragment/chains do not imply native higher-order assemblies, and source strain is distinct from the deletion or recombinant host. All 9 source-element locators point to exact current SGD cross-references; original bulk locators remain in the curation ledger.

### Material chemistry and source correspondence

graph: supported. Targets: gomodel:YeastPathways_PWY3O-64.

Nine native activity nodes and thirty-four participants remain unchanged. Nineteen early material roles support five balanced molecular equations; the native acireductone conjugate base and adjusted protons are preserved. Sixteen terminal class roles retain no numeric coefficient or molecular-balance claim. Related generic Rhea31763 and aromatic Rhea47800 families are distinguished.

### Edge-specific experimental support

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-64.

Deletion growth and MTA accumulation support early roles; donor-dependent crude-extract assays distinguish major Aro8, smaller Aro9 and branched-chain Bat1/Bat2 contributions. HA-Adi1 fractionation/rescue does not isolate catalysis from folding or determine metal occupancy. Original Utr4/Mri1/Aro8 depositions provide exact construct and ligand scope; direct Aro8 PLP and Utr4 Mg evidence remain separate from inferred annotations.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-64.

All82 original edge endpoints and predicates have dispositions. Seven new exact-intermediate handoffs connect four early steps and three cytosolic terminal alternatives, giving89 edges; Bat1 receives no cytosolic handoff. All55 model nodes and62 facts were inspected, with the prior Bat1 cytosol exclusion retained. Nine native mappings remain; historical/current hash comparisons bound the protein refresh.

### Unresolved biochemical and source scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-64.

Three imported terminal activity types conflict with their generic MOB/donor roles and remain explicitly qualified. No Bat1 substrate transport or intercompartment flux is demonstrated. Three older primary papers remain abstract-only; Aro8 text was read through preserved primary-page extraction without original figure pixels/supplement. Nine historical bulk UniProt response objects were not recovered.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-64.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-64 exact archive member; nine current SGD-linked UniProt entries; Rhea142/ChEBI255; PMID:18625006,15938715,23893908,15215245,14506228,8798704; original PDB2G80/1W2W/4JE5 depositions; Exact registered source bytes; hash-bound scientific-reading receipts; all14 native reaction correspondences; current sequence/structure mappings; specified original figures and scoped supplements. | supports | Nine native activity nodes and thirty-four participants remain unchanged. Nineteen early material roles support five balanced molecular equations; the native acireductone conjugate base and adjusted protons are preserved. Sixteen terminal class roles retain no numeric coefficient or molecular-balance claim. Related generic Rhea31763 and aromatic Rhea47800 families are distinguished. |
| identity | gomodel:YeastPathways_PWY3O-64 exact archive member; nine current SGD-linked UniProt entries; Rhea142/ChEBI255; PMID:18625006,15938715,23893908,15215245,14506228,8798704; original PDB2G80/1W2W/4JE5 depositions; Exact registered source bytes; hash-bound scientific-reading receipts; all14 native reaction correspondences; current sequence/structure mappings; specified original figures and scoped supplements. | supports | Nine current reviewed S288C proteins have exact SGD bridges. 2G80 is a twelve-residue tag plus fourteen-residue historical extension plus current Utr4; 1W2W fragments match current Mri1 intervals; 4JE5 is GHM plus exact current Aro8. Crystal fragment/chains do not imply native higher-order assemblies, and source strain is distinct from the deletion or recombinant host. All 9 source-element locators point to exact current SGD cross-references; original bulk locators remain in the curation ledger. |
| primary | gomodel:YeastPathways_PWY3O-64 exact archive member; nine current SGD-linked UniProt entries; Rhea142/ChEBI255; PMID:18625006,15938715,23893908,15215245,14506228,8798704; original PDB2G80/1W2W/4JE5 depositions; Exact registered source bytes; hash-bound scientific-reading receipts; all14 native reaction correspondences; current sequence/structure mappings; specified original figures and scoped supplements. | supports | Deletion growth and MTA accumulation support early roles; donor-dependent crude-extract assays distinguish major Aro8, smaller Aro9 and branched-chain Bat1/Bat2 contributions. HA-Adi1 fractionation/rescue does not isolate catalysis from folding or determine metal occupancy. Original Utr4/Mri1/Aro8 depositions provide exact construct and ligand scope; direct Aro8 PLP and Utr4 Mg evidence remain separate from inferred annotations. |
| boundaries | gomodel:YeastPathways_PWY3O-64 exact archive member; nine current SGD-linked UniProt entries; Rhea142/ChEBI255; PMID:18625006,15938715,23893908,15215245,14506228,8798704; original PDB2G80/1W2W/4JE5 depositions; Exact registered source bytes; hash-bound scientific-reading receipts; all14 native reaction correspondences; current sequence/structure mappings; specified original figures and scoped supplements. | supports | Three imported terminal activity types conflict with their generic MOB/donor roles and remain explicitly qualified. No Bat1 substrate transport or intercompartment flux is demonstrated. Three older primary papers remain abstract-only; Aro8 text was read through preserved primary-page extraction without original figure pixels/supplement. Nine historical bulk UniProt response objects were not recovered. |
| projection | data/pathways/methionine-salvage-pathway.yaml; pages/records/gomodel_YeastPathways_PWY3O-64.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 89 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methionine-salvage-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Terminal generic amino-acid equations are not fully molecularly balanced; three imported type labels do not match the native MOB/generic-donor roles.
- No Bat1 substrate transport or intercompartment flux is demonstrated. No cofactor occupancy is inferred from an assay supplement or HAMAP rule.
- Several older primary papers remain abstract-only; Aro8 full text was read through preserved provider extraction, without original figure pixels or supplement.
- Nine historical bulk UniProt response objects were not recovered; current complete entries replace their locators with explicit provenance.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. One hundred thirty-three edges retain all original endpoints and predicates and add seven yeast chemical handoffs. Thirty-four molecular material roles, twenty-three bounded generic/carrier roles and eleven handoffs were inspected. Native protonation, putative reduction, compartment limits and experimental constructs remain explicit. Ten exact Rhea master authorities were added; biological nodes and mappings are unchanged.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T154945Z-methionine-salvage-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of methionine salvage pathway
started_at: '2026-12-11T14:54:20Z'
finished_at: '2026-12-11T15:49:45Z'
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
summary: Eighty-nine yeast edges include seven exact chemical handoffs while retaining
  native GO-CAM identities and compartment limits. Gene, construct, donor and cofactor
  evidence are explicit; generic terminal chemistry and imported activity-type mismatches
  remain bounded.
source:
  git_revision: 239e694c01207d4d69a62aeb278c3ebda333de06
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: dd3b900424421d56f34b8b2b32d2b0221ad3fc127faf6fdbef84774d6de80628
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/methionine-salvage-pathway.yaml
    sha256: 8ddad822537a5ebcfa3ef2347ed363ef144e0ecd997c214d457f32038cb37dbd
    role: target
  - path: research/causal_graphs/2026-12-10/methionine-salvage-yeast-sources.json
    sha256: a400f28e21fb2cbdd943a2661ed3823022f04076361453bd3e6b538705896b29
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-sixth-batch-authority-additions.json
    sha256: ee4db72b967cefee8bd039355c42708ca1577b8c17ecf063bf9d2ffcb767a611
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-64
  path: data/pathways/methionine-salvage-pathway.yaml
  label: methionine salvage pathway
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methionine-salvage-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-64
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2886.44s (0:48:06) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: 9 exact source-element locator comments refreshed; all mapping identities
    and every other export byte preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch36/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch36/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 89 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-64 exact archive member; nine current SGD-linked
    UniProt entries; Rhea142/ChEBI255; PMID:18625006,15938715,23893908,15215245,14506228,8798704;
    original PDB2G80/1W2W/4JE5 depositions
  locator: Exact registered source bytes; hash-bound scientific-reading receipts;
    all14 native reaction correspondences; current sequence/structure mappings; specified
    original figures and scoped supplements.
  summary: Nine native activity nodes and thirty-four participants remain unchanged.
    Nineteen early material roles support five balanced molecular equations; the native
    acireductone conjugate base and adjusted protons are preserved. Sixteen terminal
    class roles retain no numeric coefficient or molecular-balance claim. Related
    generic Rhea31763 and aromatic Rhea47800 families are distinguished.
  accessed_at: '2026-12-11T15:49:45Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-64 exact archive member; nine current SGD-linked
    UniProt entries; Rhea142/ChEBI255; PMID:18625006,15938715,23893908,15215245,14506228,8798704;
    original PDB2G80/1W2W/4JE5 depositions
  locator: Exact registered source bytes; hash-bound scientific-reading receipts;
    all14 native reaction correspondences; current sequence/structure mappings; specified
    original figures and scoped supplements.
  summary: Nine current reviewed S288C proteins have exact SGD bridges. 2G80 is a
    twelve-residue tag plus fourteen-residue historical extension plus current Utr4;
    1W2W fragments match current Mri1 intervals; 4JE5 is GHM plus exact current Aro8.
    Crystal fragment/chains do not imply native higher-order assemblies, and source
    strain is distinct from the deletion or recombinant host. All 9 source-element
    locators point to exact current SGD cross-references; original bulk locators remain
    in the curation ledger.
  accessed_at: '2026-12-11T15:49:45Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-64 exact archive member; nine current SGD-linked
    UniProt entries; Rhea142/ChEBI255; PMID:18625006,15938715,23893908,15215245,14506228,8798704;
    original PDB2G80/1W2W/4JE5 depositions
  locator: Exact registered source bytes; hash-bound scientific-reading receipts;
    all14 native reaction correspondences; current sequence/structure mappings; specified
    original figures and scoped supplements.
  summary: Deletion growth and MTA accumulation support early roles; donor-dependent
    crude-extract assays distinguish major Aro8, smaller Aro9 and branched-chain Bat1/Bat2
    contributions. HA-Adi1 fractionation/rescue does not isolate catalysis from folding
    or determine metal occupancy. Original Utr4/Mri1/Aro8 depositions provide exact
    construct and ligand scope; direct Aro8 PLP and Utr4 Mg evidence remain separate
    from inferred annotations.
  accessed_at: '2026-12-11T15:49:45Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-64 exact archive member; nine current SGD-linked
    UniProt entries; Rhea142/ChEBI255; PMID:18625006,15938715,23893908,15215245,14506228,8798704;
    original PDB2G80/1W2W/4JE5 depositions
  locator: Exact registered source bytes; hash-bound scientific-reading receipts;
    all14 native reaction correspondences; current sequence/structure mappings; specified
    original figures and scoped supplements.
  summary: Three imported terminal activity types conflict with their generic MOB/donor
    roles and remain explicitly qualified. No Bat1 substrate transport or intercompartment
    flux is demonstrated. Three older primary papers remain abstract-only; Aro8 text
    was read through preserved primary-page extraction without original figure pixels/supplement.
    Nine historical bulk UniProt response objects were not recovered.
  accessed_at: '2026-12-11T15:49:45Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/methionine-salvage-pathway.yaml; pages/records/gomodel_YeastPathways_PWY3O-64.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T15:49:45Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 89 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methionine-salvage-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T15:49:45Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact identity and experimental scope
  outcome: supported
  summary: Nine current reviewed S288C proteins have exact SGD bridges. 2G80 is a
    twelve-residue tag plus fourteen-residue historical extension plus current Utr4;
    1W2W fragments match current Mri1 intervals; 4JE5 is GHM plus exact current Aro8.
    Crystal fragment/chains do not imply native higher-order assemblies, and source
    strain is distinct from the deletion or recombinant host. All 9 source-element
    locators point to exact current SGD cross-references; original bulk locators remain
    in the curation ledger.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- assessment_id: material
  area: graph
  topic: Material chemistry and source correspondence
  outcome: supported
  summary: Nine native activity nodes and thirty-four participants remain unchanged.
    Nineteen early material roles support five balanced molecular equations; the native
    acireductone conjugate base and adjusted protons are preserved. Sixteen terminal
    class roles retain no numeric coefficient or molecular-balance claim. Related
    generic Rhea31763 and aromatic Rhea47800 families are distinguished.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- assessment_id: causality
  area: evidence
  topic: Edge-specific experimental support
  outcome: supported
  summary: Deletion growth and MTA accumulation support early roles; donor-dependent
    crude-extract assays distinguish major Aro8, smaller Aro9 and branched-chain Bat1/Bat2
    contributions. HA-Adi1 fractionation/rescue does not isolate catalysis from folding
    or determine metal occupancy. Original Utr4/Mri1/Aro8 depositions provide exact
    construct and ligand scope; direct Aro8 PLP and Utr4 Mg evidence remain separate
    from inferred annotations.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All82 original edge endpoints and predicates have dispositions. Seven new
    exact-intermediate handoffs connect four early steps and three cytosolic terminal
    alternatives, giving89 edges; Bat1 receives no cytosolic handoff. All55 model
    nodes and62 facts were inspected, with the prior Bat1 cytosol exclusion retained.
    Nine native mappings remain; historical/current hash comparisons bound the protein
    refresh.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae S288C reference identities; BY and YPH501 deletion backgrounds,
      Y700/657-derived Adi1 contexts and heterologous recombinant protein preparations
      remain distinct.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Nine native activity nodes and thirty-four participants remain unchanged.
      Nineteen early material roles support five balanced molecular equations; the
      native acireductone conjugate base and adjusted protons are preserved. Sixteen
      terminal class roles retain no numeric coefficient or molecular-balance claim.
      Related generic Rhea31763 and aromatic Rhea47800 families are distinguished.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All82 original edge endpoints and predicates have dispositions. Seven new
      exact-intermediate handoffs connect four early steps and three cytosolic terminal
      alternatives, giving89 edges; Bat1 receives no cytosolic handoff. All55 model
      nodes and62 facts were inspected, with the prior Bat1 cytosol exclusion retained.
      Nine native mappings remain; historical/current hash comparisons bound the protein
      refresh.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Genetic physiology, crude-extract or purified assays, structure, model
      assertions and inferred annotation retain distinct scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- assessment_id: limits
  area: evidence
  topic: Unresolved biochemical and source scope
  outcome: unknown
  summary: Three imported terminal activity types conflict with their generic MOB/donor
    roles and remain explicitly qualified. No Bat1 substrate transport or intercompartment
    flux is demonstrated. Three older primary papers remain abstract-only; Aro8 text
    was read through preserved primary-page extraction without original figure pixels/supplement.
    Nine historical bulk UniProt response objects were not recovered.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-64
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Terminal generic amino-acid equations are not fully molecularly balanced; three
  imported type labels do not match the native MOB/generic-donor roles.
- No Bat1 substrate transport or intercompartment flux is demonstrated. No cofactor
  occupancy is inferred from an assay supplement or HAMAP rule.
- Several older primary papers remain abstract-only; Aro8 full text was read through
  preserved provider extraction, without original figure pixels or supplement.
- Nine historical bulk UniProt response objects were not recovered; current complete
  entries replace their locators with explicit provenance.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. One hundred thirty-three
  edges retain all original endpoints and predicates and add seven yeast chemical
  handoffs. Thirty-four molecular material roles, twenty-three bounded generic/carrier
  roles and eleven handoffs were inspected. Native protonation, putative reduction,
  compartment limits and experimental constructs remain explicit. Ten exact Rhea master
  authorities were added; biological nodes and mappings are unchanged.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
