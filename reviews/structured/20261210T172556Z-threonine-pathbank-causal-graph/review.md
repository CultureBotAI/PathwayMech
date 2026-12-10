# PathBank threonine synthesis: exact native objects, balanced reactions and bounded source components

- Review: 20261210T172556Z-threonine-pathbank-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T16:50:37Z
- Finished UTC: 2026-12-10T17:25:56Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The complete 230-object native BioPAX member is traced to six balanced reactions and seven exact proteins. Five unsupported ordering edges are removed; five material handoffs remain. Six memberships, two omitted pathway components and seven qualified primary edges yield 79 edges. Seven cytosol annotations are sourced independently. The historical DapA product and mixed ThrA/MetL controller remain distinct from modern chemistry and physiological assembly.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f91b455b4cad8a5678ae2d976016d26700ca7fdb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0000992 | data/pathways/threonine-biosynthesis-from-aspartate-escherichia-coli.yaml | maintained | Secondary Metabolites: Threonine Biosynthesis from Aspartate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0000992 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0000992 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0000992 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0000992 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0000992 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0000992 | ========== 8252 passed, 3 skipped, 12 warnings in 2101.88s (0:35:01) =========== |
| just lint | passed | True | PathBank:SMP0000992 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0000992 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0000992 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch10/kgx | passed | True | PathBank:SMP0000992 | All 79 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0000992 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0000992.

Seven protein mappings preserve source evidence tiers. Six cytosol annotations are grounded in UniProt and ThrA cytosol is grounded in its exact MetaCyc monomer; none is attributed to nonexistent native BioPAX locations. Similarity-coded catalytic annotations remain distinct from primary assays. Propanoate Metabolism identity is independently verified.

### Complete material chemistry

graph: supported. Targets: PathBank:SMP0000992.

The source has no nextStep, cellularLocation or cofactor property. Five handoffs are supported by shared materials. DapA native dihydrodipicolinate plus two waters is replaced by the modern Rhea hydroxy-tetrahydrodipicolinate equation with one water and one hydron; reversible source direction does not establish physiological reverse flux.

### Catalytic and regulatory evidence

evidence: supported. Targets: PathBank:SMP0000992.

Five qualified ThrB/ThrC catalysis and inhibition edges plus wild-type ThrA kinase catalysis and threonine inhibition retain distinct preparations. Upstream activity classes receive crude-extract support; D,L-aspartate-semialdehyde was used in reverse ASD and forward HDH assays. Isogai reverse HSDH measurements do not establish forward kinetics.

### Bidirectional source coverage

completeness: supported. Targets: PathBank:SMP0000992.

All six native reactions, seven catalyst proteins, source complex compositions, chemical participants, shared intermediates and two pathway components are accounted for. Native SubPathwayInput/Output names do not establish causal order; the independently inspected propanoate member supports only identifier authority, not completion of its whole pathway graph.

### Unresolved experimental scope

evidence: unknown. Targets: PathBank:SMP0000992.

Native ThrA4/MetL2 does not establish a physiological heterocomplex and differs from current homotetramer annotations. Incorrect aspartate-semialdehyde ChEBI xref, stereounspecified aspartyl phosphate, phosphate/NADP protonation and historical DapA product are documented without false exact chemical mappings. Title-only historical evidence and the absent native PLP assertion are removed; unavailable primary full methods remain explicit.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0000992.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | PathBank:SMP0000992; PW000976.owl; Rhea142; ChEBI255; All 230 decoded BioPAX objects, reaction sides and stoichiometries, catalysts, source complex compositions, protein references, pathway components and chemical xrefs; six independently balanced equations. | supports | The source has no nextStep, cellularLocation or cofactor property. Five handoffs are supported by shared materials. DapA native dihydrodipicolinate plus two waters is replaced by the modern Rhea hydroxy-tetrahydrodipicolinate equation with one water and one hydron; reversible source direction does not establish physiological reverse flux. |
| identity | UniProtKB:P00547; UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P00934; UniProtKB:P08660; UniProtKB:P0A6L2; UniProtKB:P0A9Q9; MetaCyc:HOMOSERSYN-PWY; PathBank:SMP0000957; Exact native UniProt xrefs; complete reviewed functional comments and references; six GO cytosol xrefs; exact MetaCyc ThrA monomer location and UniProt link; own original propanoate member identity/xrefs. | supports | Seven protein mappings preserve source evidence tiers. Six cytosol annotations are grounded in UniProt and ThrA cytosol is grounded in its exact MetaCyc monomer; none is attributed to nonexistent native BioPAX locations. Similarity-coded catalytic annotations remain distinct from primary assays. Propanoate Metabolism identity is independently verified. |
| primary | PMID:177283; PMID:8973190; PMID:11368768; PMID:34455479; PMID:34536108; Burr original article; Huo and Chassagnole derived indexed text; Isogai complete original JATS, four original figures, Table 1, original supplementary purification gel and original correction. | supports | Five qualified ThrB/ThrC catalysis and inhibition edges plus wild-type ThrA kinase catalysis and threonine inhibition retain distinct preparations. Upstream activity classes receive crude-extract support; D,L-aspartate-semialdehyde was used in reverse ASD and forward HDH assays. Isogai reverse HSDH measurements do not establish forward kinetics. |
| boundaries | Native PW000976.owl; seven reviewed UniProt entries; primary preparation methods and abstracts PMID:2241177 and PMID:7907888; Native chemical structures/xrefs, mixed controller ProteinComplex/1526, source subunit counts and current annotation comments. | supports | Native ThrA4/MetL2 does not establish a physiological heterocomplex and differs from current homotetramer annotations. Incorrect aspartate-semialdehyde ChEBI xref, stereounspecified aspartyl phosphate, phosphate/NADP protonation and historical DapA product are documented without false exact chemical mappings. Title-only historical evidence and the absent native PLP assertion are removed; unavailable primary full methods remain explicit. |
| projection | data/pathways/threonine-biosynthesis-from-aspartate-escherichia-coli.yaml; pages/records/PathBank_SMP0000992.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 79 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/threonine-pathbank-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native mixed ThrA4/MetL2 assembly is not a physiological heterocomplex; current source stoichiometry discrepancy remains explicit.
- No physiological reverse DapA flux, substrate channeling, fixed cofactor occupancy or atomistic regulation inferred.
- Primary upstream AK/HDH activity is from mixed crude extract; exact isozyme contributions remain model-dependent.
- Derived Huo/Chassagnole text and unavailable historical full methods are distinguished from original Burr PDF.
- Isogai wild-type ThrA kinase assays do not establish forward homoserine-dehydrogenase kinetics; its original correction concerns the selection compound. Recombinant tag topology remains unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full suite. One PathBank component identity was added from its independently inspected native pathway member; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T172556Z-threonine-pathbank-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'PathBank threonine synthesis: exact native objects, balanced reactions and
  bounded source components'
started_at: '2026-12-10T16:50:37Z'
finished_at: '2026-12-10T17:25:56Z'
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
summary: The complete 230-object native BioPAX member is traced to six balanced reactions
  and seven exact proteins. Five unsupported ordering edges are removed; five material
  handoffs remain. Six memberships, two omitted pathway components and seven qualified
  primary edges yield 79 edges. Seven cytosol annotations are sourced independently.
  The historical DapA product and mixed ThrA/MetL controller remain distinct from
  modern chemistry and physiological assembly.
source:
  git_revision: f91b455b4cad8a5678ae2d976016d26700ca7fdb
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d7aa8a7fab57ab3aafba404070c5b23d99e391ee2e50023876492e8f596025fe
    role: context
  - path: data/pathways/threonine-biosynthesis-from-aspartate-escherichia-coli.yaml
    sha256: 8aaa0e5f83c075566dce4229c5fe3533c89bee1db718dacb37ca83fe2f9fe218
    role: target
  - path: research/causal_graphs/2026-12-10/tenth-batch-authority-additions.json
    sha256: 50a3f0fe8eba05954f7e92f8da35ab2cba29cd02182bd9895b5b02bb33ef3e73
    role: context
  - path: research/causal_graphs/2026-12-10/threonine-pathbank-sources.json
    sha256: e0c3f82a7793b9f6f64dc259d1f29da65194d9fceba497fc5b7ac977885a0b15
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0000992
  path: data/pathways/threonine-biosynthesis-from-aspartate-escherichia-coli.yaml
  label: 'Secondary Metabolites: Threonine Biosynthesis from Aspartate'
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/threonine-biosynthesis-from-aspartate-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0000992
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0000992
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0000992
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0000992
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0000992
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0000992
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2101.88s (0:35:01) ===========
  target_ids:
  - PathBank:SMP0000992
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0000992
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0000992
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - PathBank:SMP0000992
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch10/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch10/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 79 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0000992
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0000992
evidence:
- evidence_id: native
  kind: database
  reference: PathBank:SMP0000992; PW000976.owl; Rhea142; ChEBI255
  locator: All 230 decoded BioPAX objects, reaction sides and stoichiometries, catalysts,
    source complex compositions, protein references, pathway components and chemical
    xrefs; six independently balanced equations.
  summary: The source has no nextStep, cellularLocation or cofactor property. Five
    handoffs are supported by shared materials. DapA native dihydrodipicolinate plus
    two waters is replaced by the modern Rhea hydroxy-tetrahydrodipicolinate equation
    with one water and one hydron; reversible source direction does not establish
    physiological reverse flux.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P00547; UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P00934;
    UniProtKB:P08660; UniProtKB:P0A6L2; UniProtKB:P0A9Q9; MetaCyc:HOMOSERSYN-PWY;
    PathBank:SMP0000957
  locator: Exact native UniProt xrefs; complete reviewed functional comments and references;
    six GO cytosol xrefs; exact MetaCyc ThrA monomer location and UniProt link; own
    original propanoate member identity/xrefs.
  summary: Seven protein mappings preserve source evidence tiers. Six cytosol annotations
    are grounded in UniProt and ThrA cytosol is grounded in its exact MetaCyc monomer;
    none is attributed to nonexistent native BioPAX locations. Similarity-coded catalytic
    annotations remain distinct from primary assays. Propanoate Metabolism identity
    is independently verified.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:177283; PMID:8973190; PMID:11368768; PMID:34455479; PMID:34536108
  locator: Burr original article; Huo and Chassagnole derived indexed text; Isogai
    complete original JATS, four original figures, Table 1, original supplementary
    purification gel and original correction.
  summary: Five qualified ThrB/ThrC catalysis and inhibition edges plus wild-type
    ThrA kinase catalysis and threonine inhibition retain distinct preparations. Upstream
    activity classes receive crude-extract support; D,L-aspartate-semialdehyde was
    used in reverse ASD and forward HDH assays. Isogai reverse HSDH measurements do
    not establish forward kinetics.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: boundaries
  kind: database
  reference: Native PW000976.owl; seven reviewed UniProt entries; primary preparation
    methods and abstracts PMID:2241177 and PMID:7907888
  locator: Native chemical structures/xrefs, mixed controller ProteinComplex/1526,
    source subunit counts and current annotation comments.
  summary: Native ThrA4/MetL2 does not establish a physiological heterocomplex and
    differs from current homotetramer annotations. Incorrect aspartate-semialdehyde
    ChEBI xref, stereounspecified aspartyl phosphate, phosphate/NADP protonation and
    historical DapA product are documented without false exact chemical mappings.
    Title-only historical evidence and the absent native PLP assertion are removed;
    unavailable primary full methods remain explicit.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/threonine-biosynthesis-from-aspartate-escherichia-coli.yaml;
    pages/records/PathBank_SMP0000992.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 79 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/threonine-pathbank-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T17:25:56Z'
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
  summary: Seven protein mappings preserve source evidence tiers. Six cytosol annotations
    are grounded in UniProt and ThrA cytosol is grounded in its exact MetaCyc monomer;
    none is attributed to nonexistent native BioPAX locations. Similarity-coded catalytic
    annotations remain distinct from primary assays. Propanoate Metabolism identity
    is independently verified.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: Native E. coli source scope is distinct from K-12 reference-protein annotations
      and the separately qualified Tir8 or recombinant preparations. The primary AK
      and HDH crude-extract assays do not isolate individual isozyme contributions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The source has no nextStep, cellularLocation or cofactor property. Five
      handoffs are supported by shared materials. DapA native dihydrodipicolinate
      plus two waters is replaced by the modern Rhea hydroxy-tetrahydrodipicolinate
      equation with one water and one hydron; reversible source direction does not
      establish physiological reverse flux.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six native reactions, seven catalyst proteins, source complex compositions,
      chemical participants, shared intermediates and two pathway components are accounted
      for. Native SubPathwayInput/Output names do not establish causal order; the
      independently inspected propanoate member supports only identifier authority,
      not completion of its whole pathway graph.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - PathBank:SMP0000992
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: The source has no nextStep, cellularLocation or cofactor property. Five
    handoffs are supported by shared materials. DapA native dihydrodipicolinate plus
    two waters is replaced by the modern Rhea hydroxy-tetrahydrodipicolinate equation
    with one water and one hydron; reversible source direction does not establish
    physiological reverse flux.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: Native E. coli source scope is distinct from K-12 reference-protein annotations
      and the separately qualified Tir8 or recombinant preparations. The primary AK
      and HDH crude-extract assays do not isolate individual isozyme contributions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The source has no nextStep, cellularLocation or cofactor property. Five
      handoffs are supported by shared materials. DapA native dihydrodipicolinate
      plus two waters is replaced by the modern Rhea hydroxy-tetrahydrodipicolinate
      equation with one water and one hydron; reversible source direction does not
      establish physiological reverse flux.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six native reactions, seven catalyst proteins, source complex compositions,
      chemical participants, shared intermediates and two pathway components are accounted
      for. Native SubPathwayInput/Output names do not establish causal order; the
      independently inspected propanoate member supports only identifier authority,
      not completion of its whole pathway graph.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - PathBank:SMP0000992
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Five qualified ThrB/ThrC catalysis and inhibition edges plus wild-type
    ThrA kinase catalysis and threonine inhibition retain distinct preparations. Upstream
    activity classes receive crude-extract support; D,L-aspartate-semialdehyde was
    used in reverse ASD and forward HDH assays. Isogai reverse HSDH measurements do
    not establish forward kinetics.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: Native E. coli source scope is distinct from K-12 reference-protein annotations
      and the separately qualified Tir8 or recombinant preparations. The primary AK
      and HDH crude-extract assays do not isolate individual isozyme contributions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The source has no nextStep, cellularLocation or cofactor property. Five
      handoffs are supported by shared materials. DapA native dihydrodipicolinate
      plus two waters is replaced by the modern Rhea hydroxy-tetrahydrodipicolinate
      equation with one water and one hydron; reversible source direction does not
      establish physiological reverse flux.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six native reactions, seven catalyst proteins, source complex compositions,
      chemical participants, shared intermediates and two pathway components are accounted
      for. Native SubPathwayInput/Output names do not establish causal order; the
      independently inspected propanoate member supports only identifier authority,
      not completion of its whole pathway graph.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - PathBank:SMP0000992
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All six native reactions, seven catalyst proteins, source complex compositions,
    chemical participants, shared intermediates and two pathway components are accounted
    for. Native SubPathwayInput/Output names do not establish causal order; the independently
    inspected propanoate member supports only identifier authority, not completion
    of its whole pathway graph.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native E. coli source scope is distinct from K-12 reference-protein annotations
      and the separately qualified Tir8 or recombinant preparations. The primary AK
      and HDH crude-extract assays do not isolate individual isozyme contributions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The source has no nextStep, cellularLocation or cofactor property. Five
      handoffs are supported by shared materials. DapA native dihydrodipicolinate
      plus two waters is replaced by the modern Rhea hydroxy-tetrahydrodipicolinate
      equation with one water and one hydron; reversible source direction does not
      establish physiological reverse flux.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six native reactions, seven catalyst proteins, source complex compositions,
      chemical participants, shared intermediates and two pathway components are accounted
      for. Native SubPathwayInput/Output names do not establish causal order; the
      independently inspected propanoate member supports only identifier authority,
      not completion of its whole pathway graph.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - PathBank:SMP0000992
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Native ThrA4/MetL2 does not establish a physiological heterocomplex and
    differs from current homotetramer annotations. Incorrect aspartate-semialdehyde
    ChEBI xref, stereounspecified aspartyl phosphate, phosphate/NADP protonation and
    historical DapA product are documented without false exact chemical mappings.
    Title-only historical evidence and the absent native PLP assertion are removed;
    unavailable primary full methods remain explicit.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: Native E. coli source scope is distinct from K-12 reference-protein annotations
      and the separately qualified Tir8 or recombinant preparations. The primary AK
      and HDH crude-extract assays do not isolate individual isozyme contributions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The source has no nextStep, cellularLocation or cofactor property. Five
      handoffs are supported by shared materials. DapA native dihydrodipicolinate
      plus two waters is replaced by the modern Rhea hydroxy-tetrahydrodipicolinate
      equation with one water and one hydron; reversible source direction does not
      establish physiological reverse flux.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six native reactions, seven catalyst proteins, source complex compositions,
      chemical participants, shared intermediates and two pathway components are accounted
      for. Native SubPathwayInput/Output names do not establish causal order; the
      independently inspected propanoate member supports only identifier authority,
      not completion of its whole pathway graph.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - PathBank:SMP0000992
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0000992
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Native mixed ThrA4/MetL2 assembly is not a physiological heterocomplex; current
  source stoichiometry discrepancy remains explicit.
- No physiological reverse DapA flux, substrate channeling, fixed cofactor occupancy
  or atomistic regulation inferred.
- Primary upstream AK/HDH activity is from mixed crude extract; exact isozyme contributions
  remain model-dependent.
- Derived Huo/Chassagnole text and unavailable historical full methods are distinguished
  from original Burr PDF.
- Isogai wild-type ThrA kinase assays do not establish forward homoserine-dehydrogenase
  kinetics; its original correction concerns the selection compound. Recombinant tag
  topology remains unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full
  suite. One PathBank component identity was added from its independently inspected
  native pathway member; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
