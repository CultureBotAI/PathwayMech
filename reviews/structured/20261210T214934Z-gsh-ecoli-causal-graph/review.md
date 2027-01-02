# Scientific self-review of bacterial glutathione synthesis causal graph

- Review: 20261210T214934Z-gsh-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T21:22:56Z
- Finished UTC: 2026-12-10T21:49:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two reactions have35 evidence-bearing edges with balanced chemistry, a gamma-glutamylcysteine handoff, source GshB tetramer and qualified primary GshA, GshB and YbdK evidence. ATP-turnover observations, genetic complementation and direct product assays retain their distinct experimental scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 31dd7ef825b3fb15792ed95ccb86b8dde243768b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GLUTATHIONESYN-PWY | data/pathways/glutathione-biosynthesis.yaml | maintained | glutathione biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:GLUTATHIONESYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 1981.74s (0:33:01) =========== |
| just lint | passed | True | MetaCyc:GLUTATHIONESYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:GLUTATHIONESYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:GLUTATHIONESYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch15/kgx | passed | True | MetaCyc:GLUTATHIONESYN-PWY | All 35 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:GLUTATHIONESYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:GLUTATHIONESYN-PWY.

Reference protein assignments are separated from C600/pGS100 KM GshA, historical E. coli B GshB expressed in C600, K12 CR34-derived complementation constructs and recombinant K12 YbdK in BL21 Star(DE3). The inaccessible live G6326-MONOMER mapping remains limited to its exact UniProt cross-reference.

### Complete material chemistry

graph: supported. Targets: MetaCyc:GLUTATHIONESYN-PWY.

Two equations balance with14 material roles. Both pathway memberships, the intermediate handoff, native GshB four-subunit composition, source catalysis and magnesium roles are explicit. L-buthionine-(S,R)-sulfoximine is grounded as active CHEBI:94288, preserving the historical mixed sulfur stereochemistry.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:GLUTATHIONESYN-PWY.

Huang supports GshA cysteine kinetics, glutathione feedback and ATP-dependent BSO inhibition, distinguishing aminobutyrate standard assays. Daws supports gshB complementation/disruption and labeled glutathione product assays. Lehmann shows weak YbdK ATP turnover, not independently identified gamma-glutamylcysteine. The GshB tetramer has additional abstract-level experimental support.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:GLUTATHIONESYN-PWY.

Both issued reactions,14 balanced material roles, two memberships, one handoff, GshB tetramer composition and catalysis, magnesium annotations and two cytosol locations are represented. Five primary catalytic/genetic/regulatory edges distinguish direct product, substrate kinetics and ATP-surrogate evidence.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:GLUTATHIONESYN-PWY.

Huang standard assays use aminobutyrate, not cysteine. YbdK physiological substrate, cellular pathway contribution and biological oligomer remain unresolved. Daws abstract plasmid/gene labels conflict with the body, and Figure3 blot pixels do not independently resolve bands. Hibi structure uses a four-Cys-to-Ser construct; inhibitor-bound metal counts do not establish wild-type occupancy. No unique feedback-binding site or covalent BSO adduct is inferred.

### Native and generated agreement

representation: supported. Targets: MetaCyc:GLUTATHIONESYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:GLUTATHIONESYN-PWY and11 exact native frames; Rhea142; ChEBI255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | Two equations balance with14 material roles. Both pathway memberships, the intermediate handoff, native GshB four-subunit composition, source catalysis and magnesium roles are explicit. L-buthionine-(S,R)-sulfoximine is grounded as active CHEBI:94288, preserving the historical mixed sulfur stereochemistry. |
| identity | UniProtKB:P0A6W9,P04425,P77213; exact native GshA/GshB frames and GshB complex; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | Reference protein assignments are separated from C600/pGS100 KM GshA, historical E. coli B GshB expressed in C600, K12 CR34-derived complementation constructs and recombinant K12 YbdK in BL21 Star(DE3). The inaccessible live G6326-MONOMER mapping remains limited to its exact UniProt cross-reference. |
| primary | PMID:2895925; PMID:2670910; PMID:15211520; PMID:6389479; PMID:15477603; PMID:11807262; All five Huang1988 and four Daws1989 original scans; complete Lehmann2004 publisher PDF text and all figures/tables; Hibi2004 derived main text; GshB1984 and Hibi2002 abstracts. | supports | Huang supports GshA cysteine kinetics, glutathione feedback and ATP-dependent BSO inhibition, distinguishing aminobutyrate standard assays. Daws supports gshB complementation/disruption and labeled glutathione product assays. Lehmann shows weak YbdK ATP turnover, not independently identified gamma-glutamylcysteine. The GshB tetramer has additional abstract-level experimental support. |
| boundaries | PMID:2895925; PMID:2670910; PMID:15211520; PMID:6389479; PMID:15477603; PMID:11807262; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | Huang standard assays use aminobutyrate, not cysteine. YbdK physiological substrate, cellular pathway contribution and biological oligomer remain unresolved. Daws abstract plasmid/gene labels conflict with the body, and Figure3 blot pixels do not independently resolve bands. Hibi structure uses a four-Cys-to-Ser construct; inhibitor-bound metal counts do not establish wild-type occupancy. No unique feedback-binding site or covalent BSO adduct is inferred. |
| projection | data/pathways/glutathione-biosynthesis.yaml; pages/records/MetaCyc_GLUTATHIONESYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 35 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/gsh-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical constructs are not equated to complete current reference sequences.
- GshB tetramer source is supported by a historical E. coli B construct abstract; its complete Methods remain unavailable.
- Huang1988 standard assays use aminobutyrate; cysteine kinetic support is distinguished from direct alternative-product analysis.
- YbdK assays read ATP turnover rather than directly identified gamma-glutamylcysteine; physiological substrate/pathway contribution and biological oligomer remain unresolved.
- No fixed metal occupancy, GshA/GshB channel, uniquely resolved feedback-binding site or covalent BSO adduct is asserted.
- Hibi structural preparation used four surface Cys-to-Ser changes; inhibitor-bound Mg occupancies are not wild-type cellular stoichiometry.
- Daws abstract construct labels conflict with Methods/Table1/Figure1; the body is used. Figure3 blot pixels cannot independently resolve the reported hybridization.
- The live native G6326-MONOMER fetch returned404; its exact UniProt BioCyc cross-reference is retained only as a source-scoped mapping.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full suite. Three MetaCyc complex identities and three ChEBI chemical identities were added from independently inspected native XML and ontology sources; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T214934Z-gsh-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial glutathione synthesis causal graph
started_at: '2026-12-10T21:22:56Z'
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
summary: Two reactions have35 evidence-bearing edges with balanced chemistry, a gamma-glutamylcysteine
  handoff, source GshB tetramer and qualified primary GshA, GshB and YbdK evidence.
  ATP-turnover observations, genetic complementation and direct product assays retain
  their distinct experimental scope.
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
  - path: data/pathways/glutathione-biosynthesis.yaml
    sha256: 55dbd718c5f41302d9d4ea62c0b5213bf7a7b92bb3c5104a3981e1beafc0d218
    role: target
  - path: research/causal_graphs/2026-12-10/fifteenth-batch-authority-additions.json
    sha256: 55d8e9f3e7832314287332f8b430d21fabcf89181e20d3b8eca98aaee6147a86
    role: context
  - path: research/causal_graphs/2026-12-10/gsh-ecoli-sources.json
    sha256: d3eb8f370e878ceb538e7016b2d92491508246cd4dfb4c90b2e88f5b32deeb6f
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:GLUTATHIONESYN-PWY
  path: data/pathways/glutathione-biosynthesis.yaml
  label: glutathione biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutathione-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 1981.74s (0:33:01) ===========
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch15/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch15/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 35 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:GLUTATHIONESYN-PWY and11 exact native frames; Rhea142; ChEBI255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: Two equations balance with14 material roles. Both pathway memberships,
    the intermediate handoff, native GshB four-subunit composition, source catalysis
    and magnesium roles are explicit. L-buthionine-(S,R)-sulfoximine is grounded as
    active CHEBI:94288, preserving the historical mixed sulfur stereochemistry.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0A6W9,P04425,P77213; exact native GshA/GshB frames and GshB
    complex
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: Reference protein assignments are separated from C600/pGS100 KM GshA, historical
    E. coli B GshB expressed in C600, K12 CR34-derived complementation constructs
    and recombinant K12 YbdK in BL21 Star(DE3). The inaccessible live G6326-MONOMER
    mapping remains limited to its exact UniProt cross-reference.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:2895925; PMID:2670910; PMID:15211520; PMID:6389479; PMID:15477603;
    PMID:11807262
  locator: All five Huang1988 and four Daws1989 original scans; complete Lehmann2004
    publisher PDF text and all figures/tables; Hibi2004 derived main text; GshB1984
    and Hibi2002 abstracts.
  summary: Huang supports GshA cysteine kinetics, glutathione feedback and ATP-dependent
    BSO inhibition, distinguishing aminobutyrate standard assays. Daws supports gshB
    complementation/disruption and labeled glutathione product assays. Lehmann shows
    weak YbdK ATP turnover, not independently identified gamma-glutamylcysteine. The
    GshB tetramer has additional abstract-level experimental support.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:2895925; PMID:2670910; PMID:15211520; PMID:6389479; PMID:15477603;
    PMID:11807262; original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: Huang standard assays use aminobutyrate, not cysteine. YbdK physiological
    substrate, cellular pathway contribution and biological oligomer remain unresolved.
    Daws abstract plasmid/gene labels conflict with the body, and Figure3 blot pixels
    do not independently resolve bands. Hibi structure uses a four-Cys-to-Ser construct;
    inhibitor-bound metal counts do not establish wild-type occupancy. No unique feedback-binding
    site or covalent BSO adduct is inferred.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/glutathione-biosynthesis.yaml; pages/records/MetaCyc_GLUTATHIONESYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 35 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/gsh-ecoli-sources.json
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
  summary: Reference protein assignments are separated from C600/pGS100 KM GshA, historical
    E. coli B GshB expressed in C600, K12 CR34-derived complementation constructs
    and recombinant K12 YbdK in BL21 Star(DE3). The inaccessible live G6326-MONOMER
    mapping remains limited to its exact UniProt cross-reference.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: C600 W designation is not equated to the E. coli W lineage. Native/recombinant
      historical preparations are not assumed identical to complete current K12 sequences.
      Assay-host identity is not copied from reference taxon annotations.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two equations balance with14 material roles. Both pathway memberships,
      the intermediate handoff, native GshB four-subunit composition, source catalysis
      and magnesium roles are explicit. L-buthionine-(S,R)-sulfoximine is grounded
      as active CHEBI:94288, preserving the historical mixed sulfur stereochemistry.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both issued reactions,14 balanced material roles, two memberships, one
      handoff, GshB tetramer composition and catalysis, magnesium annotations and
      two cytosol locations are represented. Five primary catalytic/genetic/regulatory
      edges distinguish direct product, substrate kinetics and ATP-surrogate evidence.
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
  - MetaCyc:GLUTATHIONESYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: Two equations balance with14 material roles. Both pathway memberships,
    the intermediate handoff, native GshB four-subunit composition, source catalysis
    and magnesium roles are explicit. L-buthionine-(S,R)-sulfoximine is grounded as
    active CHEBI:94288, preserving the historical mixed sulfur stereochemistry.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: C600 W designation is not equated to the E. coli W lineage. Native/recombinant
      historical preparations are not assumed identical to complete current K12 sequences.
      Assay-host identity is not copied from reference taxon annotations.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two equations balance with14 material roles. Both pathway memberships,
      the intermediate handoff, native GshB four-subunit composition, source catalysis
      and magnesium roles are explicit. L-buthionine-(S,R)-sulfoximine is grounded
      as active CHEBI:94288, preserving the historical mixed sulfur stereochemistry.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both issued reactions,14 balanced material roles, two memberships, one
      handoff, GshB tetramer composition and catalysis, magnesium annotations and
      two cytosol locations are represented. Five primary catalytic/genetic/regulatory
      edges distinguish direct product, substrate kinetics and ATP-surrogate evidence.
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
  - MetaCyc:GLUTATHIONESYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Huang supports GshA cysteine kinetics, glutathione feedback and ATP-dependent
    BSO inhibition, distinguishing aminobutyrate standard assays. Daws supports gshB
    complementation/disruption and labeled glutathione product assays. Lehmann shows
    weak YbdK ATP turnover, not independently identified gamma-glutamylcysteine. The
    GshB tetramer has additional abstract-level experimental support.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: C600 W designation is not equated to the E. coli W lineage. Native/recombinant
      historical preparations are not assumed identical to complete current K12 sequences.
      Assay-host identity is not copied from reference taxon annotations.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two equations balance with14 material roles. Both pathway memberships,
      the intermediate handoff, native GshB four-subunit composition, source catalysis
      and magnesium roles are explicit. L-buthionine-(S,R)-sulfoximine is grounded
      as active CHEBI:94288, preserving the historical mixed sulfur stereochemistry.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both issued reactions,14 balanced material roles, two memberships, one
      handoff, GshB tetramer composition and catalysis, magnesium annotations and
      two cytosol locations are represented. Five primary catalytic/genetic/regulatory
      edges distinguish direct product, substrate kinetics and ATP-surrogate evidence.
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
  - MetaCyc:GLUTATHIONESYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Both issued reactions,14 balanced material roles, two memberships, one
    handoff, GshB tetramer composition and catalysis, magnesium annotations and two
    cytosol locations are represented. Five primary catalytic/genetic/regulatory edges
    distinguish direct product, substrate kinetics and ATP-surrogate evidence.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: C600 W designation is not equated to the E. coli W lineage. Native/recombinant
      historical preparations are not assumed identical to complete current K12 sequences.
      Assay-host identity is not copied from reference taxon annotations.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two equations balance with14 material roles. Both pathway memberships,
      the intermediate handoff, native GshB four-subunit composition, source catalysis
      and magnesium roles are explicit. L-buthionine-(S,R)-sulfoximine is grounded
      as active CHEBI:94288, preserving the historical mixed sulfur stereochemistry.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both issued reactions,14 balanced material roles, two memberships, one
      handoff, GshB tetramer composition and catalysis, magnesium annotations and
      two cytosol locations are represented. Five primary catalytic/genetic/regulatory
      edges distinguish direct product, substrate kinetics and ATP-surrogate evidence.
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
  - MetaCyc:GLUTATHIONESYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Huang standard assays use aminobutyrate, not cysteine. YbdK physiological
    substrate, cellular pathway contribution and biological oligomer remain unresolved.
    Daws abstract plasmid/gene labels conflict with the body, and Figure3 blot pixels
    do not independently resolve bands. Hibi structure uses a four-Cys-to-Ser construct;
    inhibitor-bound metal counts do not establish wild-type occupancy. No unique feedback-binding
    site or covalent BSO adduct is inferred.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: C600 W designation is not equated to the E. coli W lineage. Native/recombinant
      historical preparations are not assumed identical to complete current K12 sequences.
      Assay-host identity is not copied from reference taxon annotations.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two equations balance with14 material roles. Both pathway memberships,
      the intermediate handoff, native GshB four-subunit composition, source catalysis
      and magnesium roles are explicit. L-buthionine-(S,R)-sulfoximine is grounded
      as active CHEBI:94288, preserving the historical mixed sulfur stereochemistry.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both issued reactions,14 balanced material roles, two memberships, one
      handoff, GshB tetramer composition and catalysis, magnesium annotations and
      two cytosol locations are represented. Five primary catalytic/genetic/regulatory
      edges distinguish direct product, substrate kinetics and ATP-surrogate evidence.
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
  - MetaCyc:GLUTATHIONESYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:GLUTATHIONESYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical constructs are not equated to complete current reference sequences.
- GshB tetramer source is supported by a historical E. coli B construct abstract;
  its complete Methods remain unavailable.
- Huang1988 standard assays use aminobutyrate; cysteine kinetic support is distinguished
  from direct alternative-product analysis.
- YbdK assays read ATP turnover rather than directly identified gamma-glutamylcysteine;
  physiological substrate/pathway contribution and biological oligomer remain unresolved.
- No fixed metal occupancy, GshA/GshB channel, uniquely resolved feedback-binding
  site or covalent BSO adduct is asserted.
- Hibi structural preparation used four surface Cys-to-Ser changes; inhibitor-bound
  Mg occupancies are not wild-type cellular stoichiometry.
- Daws abstract construct labels conflict with Methods/Table1/Figure1; the body is
  used. Figure3 blot pixels cannot independently resolve the reported hybridization.
- The live native G6326-MONOMER fetch returned404; its exact UniProt BioCyc cross-reference
  is retained only as a source-scoped mapping.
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
