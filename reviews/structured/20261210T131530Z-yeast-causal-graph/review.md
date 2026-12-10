# Yeast methylglyoxal catabolism: net chemistry and qualified compartment evidence

- Review: 20261210T131530Z-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T12:35:41Z
- Finished UTC: 2026-12-10T13:15:30Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The source-defined Glo1/Glo2/Glo4 graph has complete balanced material accounting, pathway membership and the supported cytosolic handoff. Primary protein variants, soluble-extract assays, compartment fractionation and inferred metal annotations retain their separate scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 800642040ca8e9de0be44665f4848e6d87fb9ec3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-901 | data/pathways/methylglyoxal-catabolism.yaml | maintained | methylglyoxal catabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-901 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-901 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-901 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-901 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-901 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-901 | ========== 8252 passed, 3 skipped, 12 warnings in 2946.55s (0:49:06) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-901 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-901 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-901 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch5/kgx | passed | True | gomodel:YeastPathways_PWY-901 | All 35 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-901 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference identities and tested preparations

identity: supported. Targets: gomodel:YeastPathways_PWY-901.

Exact S288C identities are linked without equating them to distinct alleles, truncations, expression hosts or W303 cell fractions.

### Net chemistry and compartment boundary

graph: supported. Targets: gomodel:YeastPathways_PWY-901.

Both net equations balance atoms/charge; all source activities and material participants are retained. Only the cytosolic intermediate handoff is established.

### Enzyme contribution, metals and location

evidence: supported. Targets: gomodel:YeastPathways_PWY-901.

Primary enzyme/extract activity and fractionation support the qualified edges; inferred zinc stoichiometry and source reaction locations are not promoted to direct measurements.

### Complete source projection and documented exclusion

graph: supported. Targets: gomodel:YeastPathways_PWY-901.

All21 retained native facts are represented. Source fact8 remains excluded because the Glo4 activity-in-cytosol assignment conflicts with mitochondrial protein evidence. No invented transport closes the unresolved cross-compartment route.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-901.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| chemistry | gomodel:YeastPathways_PWY-901; RHEA:19071; RHEA:25246; Original GO-CAM member and all22 facts, including previously excluded fact8; complete Rhea142 side/compound closure; independent ChEBI255 | supports | All13 material coefficients are explicit. The Glo1 node is net chemistry that includes spontaneous hemithioacetal formation. Glo2/Glo4 share hydrolysis chemistry but no unmeasured mitochondrial substrate transport is asserted. |
| glo1 | PMID:11050082; DOI:10.1074/jbc.M005760200; Original UNIGE published PDF, complete Methods/Results/Discussion and original Figures1-3/TablesI-III | supports | Baker-yeast pKYGlxI in XL1-Blue differs from S288C at36/156/322. Purified untagged protein acts on pre-equilibrated hemithioacetal. Mixed-metal occupancies depend on expression; the modeled atomic mechanism is not an observed yeast structure. |
| glo24 | PMID:9261170; DOI:10.1074/jbc.272.34.21509; Derived primary Methods/Results/TablesII-IV and appended correctionp28164; original figures unavailable | supports | Full Glo2 and delta1-10 Glo4 in BL21(DE3) give soluble-extract activity, not purified-enzyme proof. W303 fractionation supports Glo2 cytoplasm and Glo4 matrix with minor contamination. The correction permits GLO2 overexpression compensation and prevents universal three-enzyme necessity. |
| identity | UniProtKB:P50107; UniProtKB:Q05584; UniProtKB:Q12320; GenBank:Y10292.1; GenBank:X82893.1; Complete reviewed entries and exact SGD mappings; original nucleotide translations compared; source annotation evidence tiers | supports | Glo2/Glo4 submitted full translations match current entries, whereas the experimental Glo4 truncation and Glo1 baker allele are distinct. Zinc assignments remain ECO250 homolog inference; reaction location is not inferred solely from protein location. |
| projection | data/pathways/methylglyoxal-catabolism.yaml; pages/records/gomodel_YeastPathways_PWY-901.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 35 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/yeast-methylglyoxal-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The net Glo1 node combines nonenzymatic adduct formation with enzyme isomerization; no unsupported whole-net catalysis or observed atomic mechanism is asserted.
- Glo1 recombinant baker allele differs from S288C at three residues; native physiological metal occupancy remains unresolved.
- Glo2/Glo4 primary activity was measured in recombinant soluble extracts; the Glo4 construct lacks ten N-terminal residues.
- Glo4 mitochondrial substrate delivery and transport are not established; no direct cross-compartment handoff is added.
- Bito1997 appended correction reverses the original claim that GLO2 overexpression cannot compensate for loss of the mitochondrial enzyme. No universal three-enzyme necessity is asserted.
- Glo2/Glo4 zinc stoichiometry remains human-homolog inference; minor fractionation contamination is explicitly retained.
- Original Bito1997 figures and the1999 purification paper full text were unavailable.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four methylglyoxal records were held unchanged during the required full suite. No authority inputs changed in this batch.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T131530Z-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Yeast methylglyoxal catabolism: net chemistry and qualified compartment evidence'
started_at: '2026-12-10T12:35:41Z'
finished_at: '2026-12-10T13:15:30Z'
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
summary: The source-defined Glo1/Glo2/Glo4 graph has complete balanced material accounting,
  pathway membership and the supported cytosolic handoff. Primary protein variants,
  soluble-extract assays, compartment fractionation and inferred metal annotations
  retain their separate scope.
source:
  git_revision: 800642040ca8e9de0be44665f4848e6d87fb9ec3
  state: working_tree
  inputs:
  - path: data/pathways/methylglyoxal-catabolism.yaml
    sha256: 35cad81756c509ab9e97b3a5008b2666d112541b1cf4d28693415972332f5c0e
    role: target
targets:
- target_id: gomodel:YeastPathways_PWY-901
  path: data/pathways/methylglyoxal-catabolism.yaml
  kind: maintained
  label: methylglyoxal catabolism
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylglyoxal-catabolism.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-901
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-901
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-901
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-901
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-901
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-901
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2946.55s (0:49:06) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-901
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-901
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-901
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY-901
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch5/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch5/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 35 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-901
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-901
evidence:
- evidence_id: chemistry
  kind: database
  reference: gomodel:YeastPathways_PWY-901; RHEA:19071; RHEA:25246
  locator: Original GO-CAM member and all22 facts, including previously excluded fact8;
    complete Rhea142 side/compound closure; independent ChEBI255
  summary: All13 material coefficients are explicit. The Glo1 node is net chemistry
    that includes spontaneous hemithioacetal formation. Glo2/Glo4 share hydrolysis
    chemistry but no unmeasured mitochondrial substrate transport is asserted.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: glo1
  kind: primary_source
  reference: PMID:11050082; DOI:10.1074/jbc.M005760200
  locator: Original UNIGE published PDF, complete Methods/Results/Discussion and original
    Figures1-3/TablesI-III
  summary: Baker-yeast pKYGlxI in XL1-Blue differs from S288C at36/156/322. Purified
    untagged protein acts on pre-equilibrated hemithioacetal. Mixed-metal occupancies
    depend on expression; the modeled atomic mechanism is not an observed yeast structure.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: glo24
  kind: primary_source
  reference: PMID:9261170; DOI:10.1074/jbc.272.34.21509
  locator: Derived primary Methods/Results/TablesII-IV and appended correctionp28164;
    original figures unavailable
  summary: Full Glo2 and delta1-10 Glo4 in BL21(DE3) give soluble-extract activity,
    not purified-enzyme proof. W303 fractionation supports Glo2 cytoplasm and Glo4
    matrix with minor contamination. The correction permits GLO2 overexpression compensation
    and prevents universal three-enzyme necessity.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P50107; UniProtKB:Q05584; UniProtKB:Q12320; GenBank:Y10292.1;
    GenBank:X82893.1
  locator: Complete reviewed entries and exact SGD mappings; original nucleotide translations
    compared; source annotation evidence tiers
  summary: Glo2/Glo4 submitted full translations match current entries, whereas the
    experimental Glo4 truncation and Glo1 baker allele are distinct. Zinc assignments
    remain ECO250 homolog inference; reaction location is not inferred solely from
    protein location.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/methylglyoxal-catabolism.yaml; pages/records/gomodel_YeastPathways_PWY-901.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 35 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/yeast-methylglyoxal-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference identities and tested preparations
  summary: Exact S288C identities are linked without equating them to distinct alleles,
    truncations, expression hosts or W303 cell fractions.
  evidence_ids:
  - identity
  - glo1
  - glo24
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source; baker-yeast Glo1 in XL1-Blue, recombinant Glo2/delta1-10
      Glo4 in BL21(DE3), and W303-derived fractions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - identity
    - glo1
    - glo24
  - name: source_object
    value: Exact GO-CAM model and native Rhea net reaction families.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - identity
    - glo1
    - glo24
  - name: component_role
    value: Substrates/products, enzyme-linked activities, bound cofactors and protein
      compartments; no unverified transport.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - identity
    - glo1
    - glo24
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - identity
    - glo1
    - glo24
  target_ids:
  - gomodel:YeastPathways_PWY-901
- assessment_id: material
  area: graph
  topic: Net chemistry and compartment boundary
  summary: Both net equations balance atoms/charge; all source activities and material
    participants are retained. Only the cytosolic intermediate handoff is established.
  evidence_ids:
  - chemistry
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source; baker-yeast Glo1 in XL1-Blue, recombinant Glo2/delta1-10
      Glo4 in BL21(DE3), and W303-derived fractions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: source_object
    value: Exact GO-CAM model and native Rhea net reaction families.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: component_role
    value: Substrates/products, enzyme-linked activities, bound cofactors and protein
      compartments; no unverified transport.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
  target_ids:
  - gomodel:YeastPathways_PWY-901
- assessment_id: causality
  area: evidence
  topic: Enzyme contribution, metals and location
  summary: Primary enzyme/extract activity and fractionation support the qualified
    edges; inferred zinc stoichiometry and source reaction locations are not promoted
    to direct measurements.
  evidence_ids:
  - glo1
  - glo24
  - identity
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source; baker-yeast Glo1 in XL1-Blue, recombinant Glo2/delta1-10
      Glo4 in BL21(DE3), and W303-derived fractions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - glo1
    - glo24
    - identity
  - name: source_object
    value: Exact GO-CAM model and native Rhea net reaction families.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - glo1
    - glo24
    - identity
  - name: component_role
    value: Substrates/products, enzyme-linked activities, bound cofactors and protein
      compartments; no unverified transport.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - glo1
    - glo24
    - identity
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - glo1
    - glo24
    - identity
  target_ids:
  - gomodel:YeastPathways_PWY-901
- assessment_id: coverage
  area: graph
  topic: Complete source projection and documented exclusion
  summary: All21 retained native facts are represented. Source fact8 remains excluded
    because the Glo4 activity-in-cytosol assignment conflicts with mitochondrial protein
    evidence. No invented transport closes the unresolved cross-compartment route.
  evidence_ids:
  - chemistry
  - glo24
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: S288C source; baker-yeast Glo1 in XL1-Blue, recombinant Glo2/delta1-10
      Glo4 in BL21(DE3), and W303-derived fractions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - glo24
  - name: source_object
    value: Exact GO-CAM model and native Rhea net reaction families.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - glo24
  - name: component_role
    value: Substrates/products, enzyme-linked activities, bound cofactors and protein
      compartments; no unverified transport.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - glo24
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
    - glo24
  target_ids:
  - gomodel:YeastPathways_PWY-901
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-901
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The net Glo1 node combines nonenzymatic adduct formation with enzyme isomerization;
  no unsupported whole-net catalysis or observed atomic mechanism is asserted.
- Glo1 recombinant baker allele differs from S288C at three residues; native physiological
  metal occupancy remains unresolved.
- Glo2/Glo4 primary activity was measured in recombinant soluble extracts; the Glo4
  construct lacks ten N-terminal residues.
- Glo4 mitochondrial substrate delivery and transport are not established; no direct
  cross-compartment handoff is added.
- Bito1997 appended correction reverses the original claim that GLO2 overexpression
  cannot compensate for loss of the mitochondrial enzyme. No universal three-enzyme
  necessity is asserted.
- Glo2/Glo4 zinc stoichiometry remains human-homolog inference; minor fractionation
  contamination is explicitly retained.
- Original Bito1997 figures and the1999 purification paper full text were unavailable.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All four methylglyoxal records were held unchanged during the required full suite.
  No authority inputs changed in this batch.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
