# Scientific self-review of bacterial L-rhamnose degradation graph

- Review: 20261211T073729Z-rhamnose-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T06:06:29Z
- Finished UTC: 2026-12-11T07:37:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Five source reactions have thirty-four evidence-bearing edges and fourteen balanced material roles. Exact E. coli K12 RhaM/RhaA/RhaB/RhaD examples add three qualified metal relations. Native spontaneous cyclization is independently verified by full InChI, while the furanose-to-open-chain kinase source mismatch remains an ordering boundary.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f8fa31b6186360df84cd6ba2b5f9e4c4c7066cde.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:RHAMCAT-PWY | data/pathways/l-rhamnose-degradation-i.yaml | maintained | L-rhamnose degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:RHAMCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:RHAMCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:RHAMCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:RHAMCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:RHAMCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:RHAMCAT-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) =========== |
| just lint | passed | True | MetaCyc:RHAMCAT-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:RHAMCAT-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:RHAMCAT-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch25/kgx | passed | True | MetaCyc:RHAMCAT-PWY | All 34 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:RHAMCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:RHAMCAT-PWY.

Complete scientific annotations were read for reviewed K12 RhaM P32156 (104 aa), RhaA P32170 (419 aa), RhaB P32171 (489 aa) and RhaD P32169 (274 aa). The older rhaA/rhaB ORF lengths and RhaB frameshift caution do not identify current construct sequences. RhaD is a homotetramer; a twenty-subunit crystallographic asymmetric unit is not its functional assembly. Rhizobium RhaU was read as context and is not assigned to E. coli.

### Complete material chemistry

graph: supported. Targets: MetaCyc:RHAMCAT-PWY.

All twenty-two baseline edges, complete MetaCyc pathway, reaction and compound frames, four Rhea families and independent ChEBI chemistry were read. Twelve Rhea material roles plus two native cyclization roles balance atoms and charge. CPD-16566 equals CHEBI:17897 by full stereochemical InChI and InChIKey; CPD-16567 remains a cyclic class with unspecified anomer. Two exact chemical handoffs and two ordering-only boundaries are retained. The native kinase uses the cyclic product while Rhea20118 specifies the open-chain substrate.

### Catalytic and cofactor evidence

evidence: supported. Targets: MetaCyc:RHAMCAT-PWY.

The 2004 primary transcription describes untagged YiiL expressed from pET21a in BL21(DE3) and NMR sugar exchange. The 2005 abstract supports a dimer, six mutants and a limiting-rhamnose growth phenotype. RhaA substrate and inhibitor structures support a tetramer and a proposed Mn-mediated mechanism. RhaB 2006 ADP/fructose and 2007 ADP/rhamnulose structures are distinct; equal rates under reducing and oxidizing conditions do not support disulfide regulation. RhaD structures and mutagenesis support reversible cleavage and a Zn-containing center. Salmonella primary evidence supports the route with strain-dependent growth.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:RHAMCAT-PWY.

Whole baseline and complete draft projections, including added compound and replay evidence, were read. All twenty-two original claims are retained or explicitly refined into thirty-four edges: five memberships, four exact protein examples and three metal relations. All fourteen material roles have explicit coefficients and balanced chemistry. Primary transcription and abstract reading scopes are stated, quotations match retained bytes, and rejected reCAPTCHA payloads are not evidence.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:RHAMCAT-PWY.

Native cyclic CPD-16567 and open-chain CHEBI:17897 are not asserted identical. RhaA structural Zn was not established as the in vivo metal; only the supported Mn relation is added. RhaB Mg retains reviewed experimental attribution because its cited 1964 primary text was unavailable. RhaD 2003 surface-mutant identity and complete constructs are unavailable at abstract scope. Proposed atomic mechanisms remain proposals; the E. coli protein architecture and activity are not universal to bacteria.

### Native and generated agreement

representation: supported. Targets: MetaCyc:RHAMCAT-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:RHAMCAT-PWY; original native source; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | All twenty-two baseline edges, complete MetaCyc pathway, reaction and compound frames, four Rhea families and independent ChEBI chemistry were read. Twelve Rhea material roles plus two native cyclization roles balance atoms and charge. CPD-16566 equals CHEBI:17897 by full stereochemical InChI and InChIKey; CPD-16567 remains a cyclic class with unspecified anomer. Two exact chemical handoffs and two ordering-only boundaries are retained. The native kinase uses the cyclic product while Rhea20118 specifies the open-chain substrate. |
| identity | UniProtKB:P32156; UniProtKB:P32170; UniProtKB:P32171; UniProtKB:P32169; Complete exact source objects and evidence annotations. | supports | Complete scientific annotations were read for reviewed K12 RhaM P32156 (104 aa), RhaA P32170 (419 aa), RhaB P32171 (489 aa) and RhaD P32169 (274 aa). The older rhaA/rhaB ORF lengths and RhaB frameshift caution do not identify current construct sequences. RhaD is a homotetramer; a twenty-subunit crystallographic asymmetric unit is not its functional assembly. Rhizobium RhaU was read as context and is not assigned to E. coli. |
| primary | PMID:15060078; PMID:15876375; PMID:10891278; PMID:16674975; PMID:17568582; PMID:11976494; PMID:12962479; PMID:6373710; PMID15060078 original indexed transcription Methods and Figure5 caption, with original figure pixels and supplements inaccessible. Original Europe PMC primary abstracts for15876375,10891278,16674975,17568582,11976494,12962479,6373710 inspected. PMID18156270 and8396120 are separately read contextual candidates; no unavailable primary Methods claimed. | supports | The 2004 primary transcription describes untagged YiiL expressed from pET21a in BL21(DE3) and NMR sugar exchange. The 2005 abstract supports a dimer, six mutants and a limiting-rhamnose growth phenotype. RhaA substrate and inhibitor structures support a tetramer and a proposed Mn-mediated mechanism. RhaB 2006 ADP/fructose and 2007 ADP/rhamnulose structures are distinct; equal rates under reducing and oxidizing conditions do not support disulfide regulation. RhaD structures and mutagenesis support reversible cleavage and a Zn-containing center. Salmonella primary evidence supports the route with strain-dependent growth. |
| boundaries | PMID:15060078; PMID:15876375; PMID:10891278; PMID:16674975; PMID:17568582; PMID:11976494; PMID:12962479; PMID:6373710; PMID15060078 original indexed transcription Methods and Figure5 caption, with original figure pixels and supplements inaccessible. Original Europe PMC primary abstracts for15876375,10891278,16674975,17568582,11976494,12962479,6373710 inspected. PMID18156270 and8396120 are separately read contextual candidates; no unavailable primary Methods claimed. | supports | Native cyclic CPD-16567 and open-chain CHEBI:17897 are not asserted identical. RhaA structural Zn was not established as the in vivo metal; only the supported Mn relation is added. RhaB Mg retains reviewed experimental attribution because its cited 1964 primary text was unavailable. RhaD 2003 surface-mutant identity and complete constructs are unavailable at abstract scope. Proposed atomic mechanisms remain proposals; the E. coli protein architecture and activity are not universal to bacteria. |
| projection | data/pathways/l-rhamnose-degradation-i.yaml; pages/records/MetaCyc_RHAMCAT-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 34 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/rhamnose-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- MetaCyc kinase substrate CPD-16567 is cyclic; Rhea20118 substrate CHEBI17897 is open chain. No exact identity, direct handoff or silent reaction-equation replacement is asserted.
- RhaB Mg evidence is retained at reviewed-annotation scope because the 1964 primary paper was unavailable.
- The 2004 transcription is interleaved; original figures and supplements were not inspected. Several other papers are abstract-only.
- E. coli sequence and assembly evidence does not establish the same enzyme architecture in all bacterial members of the pathway.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected bacterial records were held unchanged during the required full suite. Six new reviewed K12 protein authorities were added with original source hashes, and two existing protein authorities were preserved. Eight Rhea families and native spontaneous cyclization account for twenty-six balanced material roles. All forty-one baseline edges retain evidence-scoped dispositions. Four exact handoffs remain separate from three source ordering boundaries. Preparation-specific oligomers, tagging effects, metal scope and inaccessible primary Methods remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T073729Z-rhamnose-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial L-rhamnose degradation graph
started_at: '2026-12-11T06:06:29Z'
finished_at: '2026-12-11T07:37:29Z'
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
summary: Five source reactions have thirty-four evidence-bearing edges and fourteen
  balanced material roles. Exact E. coli K12 RhaM/RhaA/RhaB/RhaD examples add three
  qualified metal relations. Native spontaneous cyclization is independently verified
  by full InChI, while the furanose-to-open-chain kinase source mismatch remains an
  ordering boundary.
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
  - path: data/pathways/l-rhamnose-degradation-i.yaml
    sha256: 6237cc9257452a703c7d0d101c685bfec0cec265cfe1850a77c022e4af51fe7d
    role: target
  - path: research/causal_graphs/2026-12-10/rhamnose-bacteria-sources.json
    sha256: f5f6b9ab9832b4000ec9c0b6a3ca003ca73abdcb39c39fc243b9566a8aa87f8a
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-fifth-batch-authority-additions.json
    sha256: ec2fc563ac9b5a7d24fefac4740025125d49314a610ff9e6891074c1878107e2
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:RHAMCAT-PWY
  path: data/pathways/l-rhamnose-degradation-i.yaml
  label: L-rhamnose degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-rhamnose-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:RHAMCAT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) ===========
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch25/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch25/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 34 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:RHAMCAT-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:RHAMCAT-PWY; original native source; Rhea142; ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: All twenty-two baseline edges, complete MetaCyc pathway, reaction and compound
    frames, four Rhea families and independent ChEBI chemistry were read. Twelve Rhea
    material roles plus two native cyclization roles balance atoms and charge. CPD-16566
    equals CHEBI:17897 by full stereochemical InChI and InChIKey; CPD-16567 remains
    a cyclic class with unspecified anomer. Two exact chemical handoffs and two ordering-only
    boundaries are retained. The native kinase uses the cyclic product while Rhea20118
    specifies the open-chain substrate.
  accessed_at: '2026-12-11T07:37:29Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P32156; UniProtKB:P32170; UniProtKB:P32171; UniProtKB:P32169
  locator: Complete exact source objects and evidence annotations.
  summary: Complete scientific annotations were read for reviewed K12 RhaM P32156
    (104 aa), RhaA P32170 (419 aa), RhaB P32171 (489 aa) and RhaD P32169 (274 aa).
    The older rhaA/rhaB ORF lengths and RhaB frameshift caution do not identify current
    construct sequences. RhaD is a homotetramer; a twenty-subunit crystallographic
    asymmetric unit is not its functional assembly. Rhizobium RhaU was read as context
    and is not assigned to E. coli.
  accessed_at: '2026-12-11T07:37:29Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:15060078; PMID:15876375; PMID:10891278; PMID:16674975; PMID:17568582;
    PMID:11976494; PMID:12962479; PMID:6373710
  locator: PMID15060078 original indexed transcription Methods and Figure5 caption,
    with original figure pixels and supplements inaccessible. Original Europe PMC
    primary abstracts for15876375,10891278,16674975,17568582,11976494,12962479,6373710
    inspected. PMID18156270 and8396120 are separately read contextual candidates;
    no unavailable primary Methods claimed.
  summary: The 2004 primary transcription describes untagged YiiL expressed from pET21a
    in BL21(DE3) and NMR sugar exchange. The 2005 abstract supports a dimer, six mutants
    and a limiting-rhamnose growth phenotype. RhaA substrate and inhibitor structures
    support a tetramer and a proposed Mn-mediated mechanism. RhaB 2006 ADP/fructose
    and 2007 ADP/rhamnulose structures are distinct; equal rates under reducing and
    oxidizing conditions do not support disulfide regulation. RhaD structures and
    mutagenesis support reversible cleavage and a Zn-containing center. Salmonella
    primary evidence supports the route with strain-dependent growth.
  accessed_at: '2026-12-11T07:37:29Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:15060078; PMID:15876375; PMID:10891278; PMID:16674975; PMID:17568582;
    PMID:11976494; PMID:12962479; PMID:6373710
  locator: PMID15060078 original indexed transcription Methods and Figure5 caption,
    with original figure pixels and supplements inaccessible. Original Europe PMC
    primary abstracts for15876375,10891278,16674975,17568582,11976494,12962479,6373710
    inspected. PMID18156270 and8396120 are separately read contextual candidates;
    no unavailable primary Methods claimed.
  summary: Native cyclic CPD-16567 and open-chain CHEBI:17897 are not asserted identical.
    RhaA structural Zn was not established as the in vivo metal; only the supported
    Mn relation is added. RhaB Mg retains reviewed experimental attribution because
    its cited 1964 primary text was unavailable. RhaD 2003 surface-mutant identity
    and complete constructs are unavailable at abstract scope. Proposed atomic mechanisms
    remain proposals; the E. coli protein architecture and activity are not universal
    to bacteria.
  accessed_at: '2026-12-11T07:37:29Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-rhamnose-degradation-i.yaml; pages/records/MetaCyc_RHAMCAT-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T07:37:29Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 34 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/rhamnose-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T07:37:29Z'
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
  summary: Complete scientific annotations were read for reviewed K12 RhaM P32156
    (104 aa), RhaA P32170 (419 aa), RhaB P32171 (489 aa) and RhaD P32169 (274 aa).
    The older rhaA/rhaB ORF lengths and RhaB frameshift caution do not identify current
    construct sequences. RhaD is a homotetramer; a twenty-subunit crystallographic
    asymmetric unit is not its functional assembly. Rhizobium RhaU was read as context
    and is not assigned to E. coli.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All twenty-two baseline edges, complete MetaCyc pathway, reaction and compound
    frames, four Rhea families and independent ChEBI chemistry were read. Twelve Rhea
    material roles plus two native cyclization roles balance atoms and charge. CPD-16566
    equals CHEBI:17897 by full stereochemical InChI and InChIKey; CPD-16567 remains
    a cyclic class with unspecified anomer. Two exact chemical handoffs and two ordering-only
    boundaries are retained. The native kinase uses the cyclic product while Rhea20118
    specifies the open-chain substrate.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: The 2004 primary transcription describes untagged YiiL expressed from pET21a
    in BL21(DE3) and NMR sugar exchange. The 2005 abstract supports a dimer, six mutants
    and a limiting-rhamnose growth phenotype. RhaA substrate and inhibitor structures
    support a tetramer and a proposed Mn-mediated mechanism. RhaB 2006 ADP/fructose
    and 2007 ADP/rhamnulose structures are distinct; equal rates under reducing and
    oxidizing conditions do not support disulfide regulation. RhaD structures and
    mutagenesis support reversible cleavage and a Zn-containing center. Salmonella
    primary evidence supports the route with strain-dependent growth.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: 'Whole baseline and complete draft projections, including added compound
    and replay evidence, were read. All twenty-two original claims are retained or
    explicitly refined into thirty-four edges: five memberships, four exact protein
    examples and three metal relations. All fourteen material roles have explicit
    coefficients and balanced chemistry. Primary transcription and abstract reading
    scopes are stated, quotations match retained bytes, and rejected reCAPTCHA payloads
    are not evidence.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Broad bacterial source scope is illustrated by exact E. coli K12 reference
      proteins and separate Salmonella utilization evidence. Rhizobium phenotypes
      and tagged preparations are not transferred to E. coli. Strain-dependent growth
      does not imply universal bacterial utilization.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All twenty-two baseline edges, complete MetaCyc pathway, reaction and compound
      frames, four Rhea families and independent ChEBI chemistry were read. Twelve
      Rhea material roles plus two native cyclization roles balance atoms and charge.
      CPD-16566 equals CHEBI:17897 by full stereochemical InChI and InChIKey; CPD-16567
      remains a cyclic class with unspecified anomer. Two exact chemical handoffs
      and two ordering-only boundaries are retained. The native kinase uses the cyclic
      product while Rhea20118 specifies the open-chain substrate.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'Whole baseline and complete draft projections, including added compound
      and replay evidence, were read. All twenty-two original claims are retained
      or explicitly refined into thirty-four edges: five memberships, four exact protein
      examples and three metal relations. All fourteen material roles have explicit
      coefficients and balanced chemistry. Primary transcription and abstract reading
      scopes are stated, quotations match retained bytes, and rejected reCAPTCHA payloads
      are not evidence.'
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
  - MetaCyc:RHAMCAT-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Native cyclic CPD-16567 and open-chain CHEBI:17897 are not asserted identical.
    RhaA structural Zn was not established as the in vivo metal; only the supported
    Mn relation is added. RhaB Mg retains reviewed experimental attribution because
    its cited 1964 primary text was unavailable. RhaD 2003 surface-mutant identity
    and complete constructs are unavailable at abstract scope. Proposed atomic mechanisms
    remain proposals; the E. coli protein architecture and activity are not universal
    to bacteria.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:RHAMCAT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:RHAMCAT-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- MetaCyc kinase substrate CPD-16567 is cyclic; Rhea20118 substrate CHEBI17897 is
  open chain. No exact identity, direct handoff or silent reaction-equation replacement
  is asserted.
- RhaB Mg evidence is retained at reviewed-annotation scope because the 1964 primary
  paper was unavailable.
- The 2004 transcription is interleaved; original figures and supplements were not
  inspected. Several other papers are abstract-only.
- E. coli sequence and assembly evidence does not establish the same enzyme architecture
  in all bacterial members of the pathway.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected bacterial records were held unchanged during the required full suite.
  Six new reviewed K12 protein authorities were added with original source hashes,
  and two existing protein authorities were preserved. Eight Rhea families and native
  spontaneous cyclization account for twenty-six balanced material roles. All forty-one
  baseline edges retain evidence-scoped dispositions. Four exact handoffs remain separate
  from three source ordering boundaries. Preparation-specific oligomers, tagging effects,
  metal scope and inaccessible primary Methods remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
