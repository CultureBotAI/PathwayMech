# Scientific self-review of yeast tetrahydrofolate synthesis causal graph

- Review: 20261210T214934Z-thf-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T21:22:58Z
- Finished UTC: 2026-12-10T21:49:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three issued activities have37 evidence-bearing edges with16 balanced material roles, explicit pathway memberships and two chemical handoffs. Fol1 extract catalysis and membrane association are separated from Fol3 abstract-level functional evidence and Dfr1 genetic expression. Native source exclusions and evidence gaps remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 31dd7ef825b3fb15792ed95ccb86b8dde243768b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-6614 | data/pathways/tetrahydrofolate-biosynthesis.yaml | maintained | tetrahydrofolate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-6614 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-6614 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-6614 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-6614 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-6614 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-6614 | ========== 8252 passed, 3 skipped, 12 warnings in 1981.74s (0:33:01) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-6614 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-6614 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-6614 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch15/kgx | passed | True | gomodel:YeastPathways_PWY-6614 | All 37 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-6614 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-6614.

Modern S288c references are distinguished from historical864-residue Fol1 versus modern824 residues, tagged localization preparations and DFR1 genomic clones. Fol3 adds the first glutamate and is not Met7 polyglutamate synthetase. UniProt location identifiers are stated before their maintained GO representation.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY-6614.

All27 source facts are accounted for:26 previously maintained assertions retained and Fol1-reaction cytosol fact4 remains excluded. Fact22 lacks an evidence individual; an independently grounded dihydrofolate handoff supports order. Three equations balance; Dfr1 retains right-to-left source orientation. Specific ionic and (6S) monoglutamate forms are Rhea normalization, not original GO-CAM stereochemical claims.

### Catalytic and regulatory evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY-6614.

Fol1 crude extracts incorporate labeled PABA into chromatographically separated product, with deletion/overexpression activity changes. Tagged fluorescence and immunogold plus limited-specificity endogenous antibody support mitochondrial membrane association. Fol3 abstract reports loss of DHFS activity and folinic-acid dependence. Dfr1 clone expression supports gene assignment through drug-resistance phenotypes, not isolated turnover.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-6614.

All three issued activities,16 balanced material roles, three precise memberships, two material handoffs, source protein locations and similarity-based Fol1 Mg are represented. Four primary edges retain extract, localization and genetic scope. Upstream Fol1 activities and downstream Met7 extension lie outside the source model's three-step boundary; no transport or channeling is invented.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY-6614.

Fol1 membrane-associated protein location does not establish reaction compartmentation or metabolite transport. Inner versus outer membrane remains unresolved, and tagged/historical sequence scope matters. Fol3 full Methods are inaccessible. Dfr1 TableII labels MTX resistance greater than750microgram/ml but its footnote states higher concentrations were not tested. Bifunctional His6 HPPK-DHPS dimer observations do not establish full-length native Fol1 oligomerization.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-6614.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-6614 original member; seven exact YeastCyc frames; Rhea142; ChEBI255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | All27 source facts are accounted for:26 previously maintained assertions retained and Fol1-reaction cytosol fact4 remains excluded. Fact22 lacks an evidence individual; an independently grounded dihydrofolate handoff supports order. Three equations balance; Dfr1 retains right-to-left source orientation. Specific ionic and (6S) monoglutamate forms are Rhea normalization, not original GO-CAM stereochemical claims. |
| identity | UniProtKB:P53848,Q12676,P07807 and exact SGD mappings; original GO-CAM and YeastCyc activity identities; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | Modern S288c references are distinguished from historical864-residue Fol1 versus modern824 residues, tagged localization preparations and DFR1 genomic clones. Fol3 adds the first glutamate and is not Met7 polyglutamate synthetase. UniProt location identifiers are stated before their maintained GO representation. |
| primary | PMID:15169867; PMID:10799479; PMID:2827121; PMID:15866722; PMID:15826662; Guldener2004 complete main text/tables and original Figures1-6; all17 Lagosky1987 scans with all5figures/2tables; Cherest2000 and2005 bifunctional Fol1 construct abstracts only. | supports | Fol1 crude extracts incorporate labeled PABA into chromatographically separated product, with deletion/overexpression activity changes. Tagged fluorescence and immunogold plus limited-specificity endogenous antibody support mitochondrial membrane association. Fol3 abstract reports loss of DHFS activity and folinic-acid dependence. Dfr1 clone expression supports gene assignment through drug-resistance phenotypes, not isolated turnover. |
| boundaries | PMID:15169867; PMID:10799479; PMID:2827121; PMID:15866722; PMID:15826662; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | Fol1 membrane-associated protein location does not establish reaction compartmentation or metabolite transport. Inner versus outer membrane remains unresolved, and tagged/historical sequence scope matters. Fol3 full Methods are inaccessible. Dfr1 TableII labels MTX resistance greater than750microgram/ml but its footnote states higher concentrations were not tested. Bifunctional His6 HPPK-DHPS dimer observations do not establish full-length native Fol1 oligomerization. |
| projection | data/pathways/tetrahydrofolate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-6614.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 37 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thf-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native fact22 has no evidence individual; independent material handoff supports reaction order, not transport.
- Fol1 historical864aa versus modern824aa sequence and GFP/overexpression effects preclude universal construct or compartment conclusions.
- Fol3 full primary Methods unavailable; Dfr1 paper is genetic/sequence evidence, not isolated kinetics.
- Rhea specifies monoglutamate chemistry and (6S) tetrahydrofolate; native YeastCyc reductase uses broader polyglutamate classes. These are source-specific representations, not an assertion that every assay resolved chirality.
- Fol1 Mg is a similarity annotation; no fixed occupancy, native full-length oligomer, atomic mechanism, channeling or transport added.
- Bifunctional His6 HPPK-DHPS dimer abstracts do not establish physiological oligomerization of full-length Fol1.
- Upstream Fol1 activities and downstream Met7 polyglutamation are outside the issued three-reaction model boundary.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full suite. Three MetaCyc complex identities and three ChEBI chemical identities were added from independently inspected native XML and ontology sources; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T214934Z-thf-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast tetrahydrofolate synthesis causal graph
started_at: '2026-12-10T21:22:58Z'
finished_at: '2026-12-10T21:49:34Z'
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
summary: Three issued activities have37 evidence-bearing edges with16 balanced material
  roles, explicit pathway memberships and two chemical handoffs. Fol1 extract catalysis
  and membrane association are separated from Fol3 abstract-level functional evidence
  and Dfr1 genetic expression. Native source exclusions and evidence gaps remain explicit.
source:
  git_revision: 31dd7ef825b3fb15792ed95ccb86b8dde243768b
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: dc7b7ec4ffc797c5e8b3b4ed0550c294bea6af7c48a2ee7daf5ca1ffc24a3323
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: f113b647198c6a24fbdb6c91e8064553a2db1470ab9935699b195b011a5b0293
    role: context
  - path: data/pathways/tetrahydrofolate-biosynthesis.yaml
    sha256: 664f35623d4501d4ec4d3bdc23b028d63bf1b2895f90badce8b356bd56691e8e
    role: target
  - path: research/causal_graphs/2026-12-10/fifteenth-batch-authority-additions.json
    sha256: 55d8e9f3e7832314287332f8b430d21fabcf89181e20d3b8eca98aaee6147a86
    role: context
  - path: research/causal_graphs/2026-12-10/thf-yeast-sources.json
    sha256: 5215f0734d2f5982b89d5a8b68a3bb4c852851ebec05f3c4a6d6898fde8cb467
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-6614
  path: data/pathways/tetrahydrofolate-biosynthesis.yaml
  label: tetrahydrofolate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tetrahydrofolate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-6614
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6614
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6614
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6614
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6614
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6614
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 1981.74s (0:33:01) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-6614
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-6614
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-6614
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY-6614
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch15/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch15/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 37 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-6614
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-6614
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-6614 original member; seven exact YeastCyc
    frames; Rhea142; ChEBI255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: All27 source facts are accounted for:26 previously maintained assertions
    retained and Fol1-reaction cytosol fact4 remains excluded. Fact22 lacks an evidence
    individual; an independently grounded dihydrofolate handoff supports order. Three
    equations balance; Dfr1 retains right-to-left source orientation. Specific ionic
    and (6S) monoglutamate forms are Rhea normalization, not original GO-CAM stereochemical
    claims.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P53848,Q12676,P07807 and exact SGD mappings; original GO-CAM
    and YeastCyc activity identities
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: Modern S288c references are distinguished from historical864-residue Fol1
    versus modern824 residues, tagged localization preparations and DFR1 genomic clones.
    Fol3 adds the first glutamate and is not Met7 polyglutamate synthetase. UniProt
    location identifiers are stated before their maintained GO representation.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:15169867; PMID:10799479; PMID:2827121; PMID:15866722; PMID:15826662
  locator: Guldener2004 complete main text/tables and original Figures1-6; all17 Lagosky1987
    scans with all5figures/2tables; Cherest2000 and2005 bifunctional Fol1 construct
    abstracts only.
  summary: Fol1 crude extracts incorporate labeled PABA into chromatographically separated
    product, with deletion/overexpression activity changes. Tagged fluorescence and
    immunogold plus limited-specificity endogenous antibody support mitochondrial
    membrane association. Fol3 abstract reports loss of DHFS activity and folinic-acid
    dependence. Dfr1 clone expression supports gene assignment through drug-resistance
    phenotypes, not isolated turnover.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:15169867; PMID:10799479; PMID:2827121; PMID:15866722; PMID:15826662;
    original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: Fol1 membrane-associated protein location does not establish reaction compartmentation
    or metabolite transport. Inner versus outer membrane remains unresolved, and tagged/historical
    sequence scope matters. Fol3 full Methods are inaccessible. Dfr1 TableII labels
    MTX resistance greater than750microgram/ml but its footnote states higher concentrations
    were not tested. Bifunctional His6 HPPK-DHPS dimer observations do not establish
    full-length native Fol1 oligomerization.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/tetrahydrofolate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-6614.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 37 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thf-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T21:49:34Z'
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
  summary: Modern S288c references are distinguished from historical864-residue Fol1
    versus modern824 residues, tagged localization preparations and DFR1 genomic clones.
    Fol3 adds the first glutamate and is not Met7 polyglutamate synthetase. UniProt
    location identifiers are stated before their maintained GO representation.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: S288c source identities are distinct from CEN.PK2/W303 and Sigma1278b strains,
      XL1Blue/pSH51 crude Fol1 extracts, CEN-plasmid GFP localization and AH22/MC1000
      DFR1 expression. Historical complete protein correspondence and several primary
      assay conditions remain unverified.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All27 source facts are accounted for:26 previously maintained assertions
      retained and Fol1-reaction cytosol fact4 remains excluded. Fact22 lacks an evidence
      individual; an independently grounded dihydrofolate handoff supports order.
      Three equations balance; Dfr1 retains right-to-left source orientation. Specific
      ionic and (6S) monoglutamate forms are Rhea normalization, not original GO-CAM
      stereochemical claims.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three issued activities,16 balanced material roles, three precise memberships,
      two material handoffs, source protein locations and similarity-based Fol1 Mg
      are represented. Four primary edges retain extract, localization and genetic
      scope. Upstream Fol1 activities and downstream Met7 extension lie outside the
      source model's three-step boundary; no transport or channeling is invented.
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
  - gomodel:YeastPathways_PWY-6614
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All27 source facts are accounted for:26 previously maintained assertions
    retained and Fol1-reaction cytosol fact4 remains excluded. Fact22 lacks an evidence
    individual; an independently grounded dihydrofolate handoff supports order. Three
    equations balance; Dfr1 retains right-to-left source orientation. Specific ionic
    and (6S) monoglutamate forms are Rhea normalization, not original GO-CAM stereochemical
    claims.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: S288c source identities are distinct from CEN.PK2/W303 and Sigma1278b strains,
      XL1Blue/pSH51 crude Fol1 extracts, CEN-plasmid GFP localization and AH22/MC1000
      DFR1 expression. Historical complete protein correspondence and several primary
      assay conditions remain unverified.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All27 source facts are accounted for:26 previously maintained assertions
      retained and Fol1-reaction cytosol fact4 remains excluded. Fact22 lacks an evidence
      individual; an independently grounded dihydrofolate handoff supports order.
      Three equations balance; Dfr1 retains right-to-left source orientation. Specific
      ionic and (6S) monoglutamate forms are Rhea normalization, not original GO-CAM
      stereochemical claims.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three issued activities,16 balanced material roles, three precise memberships,
      two material handoffs, source protein locations and similarity-based Fol1 Mg
      are represented. Four primary edges retain extract, localization and genetic
      scope. Upstream Fol1 activities and downstream Met7 extension lie outside the
      source model's three-step boundary; no transport or channeling is invented.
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
  - gomodel:YeastPathways_PWY-6614
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Fol1 crude extracts incorporate labeled PABA into chromatographically separated
    product, with deletion/overexpression activity changes. Tagged fluorescence and
    immunogold plus limited-specificity endogenous antibody support mitochondrial
    membrane association. Fol3 abstract reports loss of DHFS activity and folinic-acid
    dependence. Dfr1 clone expression supports gene assignment through drug-resistance
    phenotypes, not isolated turnover.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: S288c source identities are distinct from CEN.PK2/W303 and Sigma1278b strains,
      XL1Blue/pSH51 crude Fol1 extracts, CEN-plasmid GFP localization and AH22/MC1000
      DFR1 expression. Historical complete protein correspondence and several primary
      assay conditions remain unverified.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All27 source facts are accounted for:26 previously maintained assertions
      retained and Fol1-reaction cytosol fact4 remains excluded. Fact22 lacks an evidence
      individual; an independently grounded dihydrofolate handoff supports order.
      Three equations balance; Dfr1 retains right-to-left source orientation. Specific
      ionic and (6S) monoglutamate forms are Rhea normalization, not original GO-CAM
      stereochemical claims.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three issued activities,16 balanced material roles, three precise memberships,
      two material handoffs, source protein locations and similarity-based Fol1 Mg
      are represented. Four primary edges retain extract, localization and genetic
      scope. Upstream Fol1 activities and downstream Met7 extension lie outside the
      source model's three-step boundary; no transport or channeling is invented.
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
  - gomodel:YeastPathways_PWY-6614
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All three issued activities,16 balanced material roles, three precise memberships,
    two material handoffs, source protein locations and similarity-based Fol1 Mg are
    represented. Four primary edges retain extract, localization and genetic scope.
    Upstream Fol1 activities and downstream Met7 extension lie outside the source
    model's three-step boundary; no transport or channeling is invented.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c source identities are distinct from CEN.PK2/W303 and Sigma1278b strains,
      XL1Blue/pSH51 crude Fol1 extracts, CEN-plasmid GFP localization and AH22/MC1000
      DFR1 expression. Historical complete protein correspondence and several primary
      assay conditions remain unverified.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All27 source facts are accounted for:26 previously maintained assertions
      retained and Fol1-reaction cytosol fact4 remains excluded. Fact22 lacks an evidence
      individual; an independently grounded dihydrofolate handoff supports order.
      Three equations balance; Dfr1 retains right-to-left source orientation. Specific
      ionic and (6S) monoglutamate forms are Rhea normalization, not original GO-CAM
      stereochemical claims.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three issued activities,16 balanced material roles, three precise memberships,
      two material handoffs, source protein locations and similarity-based Fol1 Mg
      are represented. Four primary edges retain extract, localization and genetic
      scope. Upstream Fol1 activities and downstream Met7 extension lie outside the
      source model's three-step boundary; no transport or channeling is invented.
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
  - gomodel:YeastPathways_PWY-6614
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Fol1 membrane-associated protein location does not establish reaction compartmentation
    or metabolite transport. Inner versus outer membrane remains unresolved, and tagged/historical
    sequence scope matters. Fol3 full Methods are inaccessible. Dfr1 TableII labels
    MTX resistance greater than750microgram/ml but its footnote states higher concentrations
    were not tested. Bifunctional His6 HPPK-DHPS dimer observations do not establish
    full-length native Fol1 oligomerization.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: S288c source identities are distinct from CEN.PK2/W303 and Sigma1278b strains,
      XL1Blue/pSH51 crude Fol1 extracts, CEN-plasmid GFP localization and AH22/MC1000
      DFR1 expression. Historical complete protein correspondence and several primary
      assay conditions remain unverified.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All27 source facts are accounted for:26 previously maintained assertions
      retained and Fol1-reaction cytosol fact4 remains excluded. Fact22 lacks an evidence
      individual; an independently grounded dihydrofolate handoff supports order.
      Three equations balance; Dfr1 retains right-to-left source orientation. Specific
      ionic and (6S) monoglutamate forms are Rhea normalization, not original GO-CAM
      stereochemical claims.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All three issued activities,16 balanced material roles, three precise memberships,
      two material handoffs, source protein locations and similarity-based Fol1 Mg
      are represented. Four primary edges retain extract, localization and genetic
      scope. Upstream Fol1 activities and downstream Met7 extension lie outside the
      source model's three-step boundary; no transport or channeling is invented.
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
  - gomodel:YeastPathways_PWY-6614
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-6614
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Native fact22 has no evidence individual; independent material handoff supports
  reaction order, not transport.
- Fol1 historical864aa versus modern824aa sequence and GFP/overexpression effects
  preclude universal construct or compartment conclusions.
- Fol3 full primary Methods unavailable; Dfr1 paper is genetic/sequence evidence,
  not isolated kinetics.
- Rhea specifies monoglutamate chemistry and (6S) tetrahydrofolate; native YeastCyc
  reductase uses broader polyglutamate classes. These are source-specific representations,
  not an assertion that every assay resolved chirality.
- Fol1 Mg is a similarity annotation; no fixed occupancy, native full-length oligomer,
  atomic mechanism, channeling or transport added.
- Bifunctional His6 HPPK-DHPS dimer abstracts do not establish physiological oligomerization
  of full-length Fol1.
- Upstream Fol1 activities and downstream Met7 polyglutamation are outside the issued
  three-reaction model boundary.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full
  suite. Three MetaCyc complex identities and three ChEBI chemical identities were
  added from independently inspected native XML and ontology sources; all previous
  authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
