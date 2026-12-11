# Scientific self-review of bacterial L-fucose degradation graph

- Review: 20261211T073729Z-fucose-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T06:06:25Z
- Finished UTC: 2026-12-11T07:37:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four source reactions have thirty evidence-bearing edges and twelve balanced material roles. Exact E. coli K12 FucU/FucI/FucK/FucA examples include three metal relations. Two exact chemical handoffs remain distinct from the anomer-to-class ordering boundary. Historical experimental preparations and reversible activities retain explicit scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f8fa31b6186360df84cd6ba2b5f9e4c4c7066cde.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:FUCCAT-PWY | data/pathways/l-fucose-degradation-i.yaml | maintained | L-fucose degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:FUCCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:FUCCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:FUCCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:FUCCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:FUCCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:FUCCAT-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) =========== |
| just lint | passed | True | MetaCyc:FUCCAT-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:FUCCAT-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:FUCCAT-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch25/kgx | passed | True | MetaCyc:FUCCAT-PWY | All 30 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:FUCCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:FUCCAT-PWY.

Complete scientific annotations were read for reviewed K12 FucU P0AEN8 (140 aa), FucI P69922 (591 aa), FucK P11553 (472 aa) and FucA P0AB87 (215 aa). Exact MG1655 genome cross-references support native record scope, while historical K12, B/r and unspecified E. coli preparations remain separate. The FucK older 482-aa initiation annotation is not silently treated as the current sequence.

### Complete material chemistry

graph: supported. Targets: MetaCyc:FUCCAT-PWY.

All nineteen baseline edges, the complete MetaCyc pathway and reaction/compound frames, four Rhea families and independent ChEBI formulas and charges were read. Twelve material roles balance atoms and charge. Mutarotation selects the reverse Rhea orientation without asserting irreversibility. Two shared intermediates support provides_input_for; the alpha-fucose versus broader pyranose class boundary remains precedes. Four pathway memberships do not imply measured flux.

### Catalytic and cofactor evidence

evidence: supported. Targets: MetaCyc:FUCCAT-PWY.

The inspected 2004 primary transcription describes intact untagged FucU expressed from pET21a in BL21(DE3), ammonium-sulfate, anion-exchange and gel-filtration purification, and NMR anomer exchange. A separately prepared N-terminal His-FucU was an inactive monomer. Primary abstracts support the later 2009 decamer and proposed shared active-site chemistry, 1997 FucI hexamer/Mn/fucitol structure, 1973 native K12 and B/r metal stimulation, 1971 partially purified K12 FucK activity and Mg dependence, and FucA mutant structures and catalytic rates.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:FUCCAT-PWY.

Both whole baseline and complete final draft projections were read. All nineteen baseline claims are retained or explicitly refined into thirty edges: four pathway memberships, four exact protein enables links and three metal links. Twelve material roles retain exact ionic identities. The full source scientific projections and all selected primary abstracts were inspected; inaccessible fulltexts and challenge responses remain excluded. Primary text quotations were checked against cited bytes.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:FUCCAT-PWY.

The 2004 gel-filtration preparation, inactive tagged monomer and 2009 decamer are distinct observations. The 1973 apparent FucI tetramer and 1997 hexamer are not combined into one preparation. Abstract-only papers do not establish complete expression boundaries, tags, purification recipes or elementary catalytic trajectories. Metal stimulation and structural sites do not measure in vivo occupancy. The record is MG1655-scoped, but historical assays are not direct MG1655 measurements.

### Native and generated agreement

representation: supported. Targets: MetaCyc:FUCCAT-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:FUCCAT-PWY; original native source; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | All nineteen baseline edges, the complete MetaCyc pathway and reaction/compound frames, four Rhea families and independent ChEBI formulas and charges were read. Twelve material roles balance atoms and charge. Mutarotation selects the reverse Rhea orientation without asserting irreversibility. Two shared intermediates support provides_input_for; the alpha-fucose versus broader pyranose class boundary remains precedes. Four pathway memberships do not imply measured flux. |
| identity | UniProtKB:P0AEN8; UniProtKB:P69922; UniProtKB:P11553; UniProtKB:P0AB87; Complete exact source objects and evidence annotations. | supports | Complete scientific annotations were read for reviewed K12 FucU P0AEN8 (140 aa), FucI P69922 (591 aa), FucK P11553 (472 aa) and FucA P0AB87 (215 aa). Exact MG1655 genome cross-references support native record scope, while historical K12, B/r and unspecified E. coli preparations remain separate. The FucK older 482-aa initiation annotation is not silently treated as the current sequence. |
| primary | PMID:15060078; PMID:15281797; PMID:19524593; PMID:9367760; PMID:4632320; PMID:4323967; PMID:10821675; PMID:11054289; PMID15060078 indexed original JBC transcription: p25545 Methods, p25546 Table I and Figure5 caption, p25547 tagged-FucU section. Original figure pixels and supplements not inspected. Other PMID primary abstracts read from original Europe PMC metadata responses. | supports | The inspected 2004 primary transcription describes intact untagged FucU expressed from pET21a in BL21(DE3), ammonium-sulfate, anion-exchange and gel-filtration purification, and NMR anomer exchange. A separately prepared N-terminal His-FucU was an inactive monomer. Primary abstracts support the later 2009 decamer and proposed shared active-site chemistry, 1997 FucI hexamer/Mn/fucitol structure, 1973 native K12 and B/r metal stimulation, 1971 partially purified K12 FucK activity and Mg dependence, and FucA mutant structures and catalytic rates. |
| boundaries | PMID:15060078; PMID:15281797; PMID:19524593; PMID:9367760; PMID:4632320; PMID:4323967; PMID:10821675; PMID:11054289; PMID15060078 indexed original JBC transcription: p25545 Methods, p25546 Table I and Figure5 caption, p25547 tagged-FucU section. Original figure pixels and supplements not inspected. Other PMID primary abstracts read from original Europe PMC metadata responses. | supports | The 2004 gel-filtration preparation, inactive tagged monomer and 2009 decamer are distinct observations. The 1973 apparent FucI tetramer and 1997 hexamer are not combined into one preparation. Abstract-only papers do not establish complete expression boundaries, tags, purification recipes or elementary catalytic trajectories. Metal stimulation and structural sites do not measure in vivo occupancy. The record is MG1655-scoped, but historical assays are not direct MG1655 measurements. |
| projection | data/pathways/l-fucose-degradation-i.yaml; pages/records/MetaCyc_FUCCAT-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 30 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fucose-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical K12/species-level assays do not constitute direct MG1655 preparation measurements. The 1973 FucI apparent tetramer and 1997 hexamer are distinct preparation-specific reports.
- The 2004 primary transcription is interleaved; original figure pixels and supplements remain inaccessible. N-terminal His-FucU inactivity is a preparation-specific observation.
- Several primary papers are available only at abstract scope. Detailed constructs, kinetic recipes and atomic trajectories are not inferred.
- Native FucI uses alpha-fucopyranose while Rhea17234 uses the broader pyranose class; this boundary remains an ordering relation.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected bacterial records were held unchanged during the required full suite. Six new reviewed K12 protein authorities were added with original source hashes, and two existing protein authorities were preserved. Eight Rhea families and native spontaneous cyclization account for twenty-six balanced material roles. All forty-one baseline edges retain evidence-scoped dispositions. Four exact handoffs remain separate from three source ordering boundaries. Preparation-specific oligomers, tagging effects, metal scope and inaccessible primary Methods remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T073729Z-fucose-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial L-fucose degradation graph
started_at: '2026-12-11T06:06:25Z'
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
summary: Four source reactions have thirty evidence-bearing edges and twelve balanced
  material roles. Exact E. coli K12 FucU/FucI/FucK/FucA examples include three metal
  relations. Two exact chemical handoffs remain distinct from the anomer-to-class
  ordering boundary. Historical experimental preparations and reversible activities
  retain explicit scope.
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
  - path: data/pathways/l-fucose-degradation-i.yaml
    sha256: 9b2cf5449f126f3b40ccd0f16d056960665393844c930da7b2f3f9bac1122fb8
    role: target
  - path: research/causal_graphs/2026-12-10/fucose-bacteria-sources.json
    sha256: 4b0fe6ad40accfc72855937ae97e870e088b1522bf4522e8fd5270540f0b8157
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-fifth-batch-authority-additions.json
    sha256: ec2fc563ac9b5a7d24fefac4740025125d49314a610ff9e6891074c1878107e2
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:FUCCAT-PWY
  path: data/pathways/l-fucose-degradation-i.yaml
  label: L-fucose degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-fucose-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:FUCCAT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:FUCCAT-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:FUCCAT-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:FUCCAT-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:FUCCAT-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:FUCCAT-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) ===========
  target_ids:
  - MetaCyc:FUCCAT-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:FUCCAT-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:FUCCAT-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:FUCCAT-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch25/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch25/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 30 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:FUCCAT-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:FUCCAT-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:FUCCAT-PWY; original native source; Rhea142; ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: All nineteen baseline edges, the complete MetaCyc pathway and reaction/compound
    frames, four Rhea families and independent ChEBI formulas and charges were read.
    Twelve material roles balance atoms and charge. Mutarotation selects the reverse
    Rhea orientation without asserting irreversibility. Two shared intermediates support
    provides_input_for; the alpha-fucose versus broader pyranose class boundary remains
    precedes. Four pathway memberships do not imply measured flux.
  accessed_at: '2026-12-11T07:37:29Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0AEN8; UniProtKB:P69922; UniProtKB:P11553; UniProtKB:P0AB87
  locator: Complete exact source objects and evidence annotations.
  summary: Complete scientific annotations were read for reviewed K12 FucU P0AEN8
    (140 aa), FucI P69922 (591 aa), FucK P11553 (472 aa) and FucA P0AB87 (215 aa).
    Exact MG1655 genome cross-references support native record scope, while historical
    K12, B/r and unspecified E. coli preparations remain separate. The FucK older
    482-aa initiation annotation is not silently treated as the current sequence.
  accessed_at: '2026-12-11T07:37:29Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:15060078; PMID:15281797; PMID:19524593; PMID:9367760; PMID:4632320;
    PMID:4323967; PMID:10821675; PMID:11054289
  locator: 'PMID15060078 indexed original JBC transcription: p25545 Methods, p25546
    Table I and Figure5 caption, p25547 tagged-FucU section. Original figure pixels
    and supplements not inspected. Other PMID primary abstracts read from original
    Europe PMC metadata responses.'
  summary: The inspected 2004 primary transcription describes intact untagged FucU
    expressed from pET21a in BL21(DE3), ammonium-sulfate, anion-exchange and gel-filtration
    purification, and NMR anomer exchange. A separately prepared N-terminal His-FucU
    was an inactive monomer. Primary abstracts support the later 2009 decamer and
    proposed shared active-site chemistry, 1997 FucI hexamer/Mn/fucitol structure,
    1973 native K12 and B/r metal stimulation, 1971 partially purified K12 FucK activity
    and Mg dependence, and FucA mutant structures and catalytic rates.
  accessed_at: '2026-12-11T07:37:29Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:15060078; PMID:15281797; PMID:19524593; PMID:9367760; PMID:4632320;
    PMID:4323967; PMID:10821675; PMID:11054289
  locator: 'PMID15060078 indexed original JBC transcription: p25545 Methods, p25546
    Table I and Figure5 caption, p25547 tagged-FucU section. Original figure pixels
    and supplements not inspected. Other PMID primary abstracts read from original
    Europe PMC metadata responses.'
  summary: The 2004 gel-filtration preparation, inactive tagged monomer and 2009 decamer
    are distinct observations. The 1973 apparent FucI tetramer and 1997 hexamer are
    not combined into one preparation. Abstract-only papers do not establish complete
    expression boundaries, tags, purification recipes or elementary catalytic trajectories.
    Metal stimulation and structural sites do not measure in vivo occupancy. The record
    is MG1655-scoped, but historical assays are not direct MG1655 measurements.
  accessed_at: '2026-12-11T07:37:29Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-fucose-degradation-i.yaml; pages/records/MetaCyc_FUCCAT-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T07:37:29Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 30 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fucose-bacteria-sources.json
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
  summary: Complete scientific annotations were read for reviewed K12 FucU P0AEN8
    (140 aa), FucI P69922 (591 aa), FucK P11553 (472 aa) and FucA P0AB87 (215 aa).
    Exact MG1655 genome cross-references support native record scope, while historical
    K12, B/r and unspecified E. coli preparations remain separate. The FucK older
    482-aa initiation annotation is not silently treated as the current sequence.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:FUCCAT-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All nineteen baseline edges, the complete MetaCyc pathway and reaction/compound
    frames, four Rhea families and independent ChEBI formulas and charges were read.
    Twelve material roles balance atoms and charge. Mutarotation selects the reverse
    Rhea orientation without asserting irreversibility. Two shared intermediates support
    provides_input_for; the alpha-fucose versus broader pyranose class boundary remains
    precedes. Four pathway memberships do not imply measured flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:FUCCAT-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: The inspected 2004 primary transcription describes intact untagged FucU
    expressed from pET21a in BL21(DE3), ammonium-sulfate, anion-exchange and gel-filtration
    purification, and NMR anomer exchange. A separately prepared N-terminal His-FucU
    was an inactive monomer. Primary abstracts support the later 2009 decamer and
    proposed shared active-site chemistry, 1997 FucI hexamer/Mn/fucitol structure,
    1973 native K12 and B/r metal stimulation, 1971 partially purified K12 FucK activity
    and Mg dependence, and FucA mutant structures and catalytic rates.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:FUCCAT-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: 'Both whole baseline and complete final draft projections were read. All
    nineteen baseline claims are retained or explicitly refined into thirty edges:
    four pathway memberships, four exact protein enables links and three metal links.
    Twelve material roles retain exact ionic identities. The full source scientific
    projections and all selected primary abstracts were inspected; inaccessible fulltexts
    and challenge responses remain excluded. Primary text quotations were checked
    against cited bytes.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native MG1655 scope is supported by exact reviewed K12 genomic identities.
      Historical K12/B/r biochemical preparations, BL21(DE3) expression and species-level
      structural evidence are explicitly distinguished; no generalization to all bacterial
      Fuc proteins.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All nineteen baseline edges, the complete MetaCyc pathway and reaction/compound
      frames, four Rhea families and independent ChEBI formulas and charges were read.
      Twelve material roles balance atoms and charge. Mutarotation selects the reverse
      Rhea orientation without asserting irreversibility. Two shared intermediates
      support provides_input_for; the alpha-fucose versus broader pyranose class boundary
      remains precedes. Four pathway memberships do not imply measured flux.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'Both whole baseline and complete final draft projections were read. All
      nineteen baseline claims are retained or explicitly refined into thirty edges:
      four pathway memberships, four exact protein enables links and three metal links.
      Twelve material roles retain exact ionic identities. The full source scientific
      projections and all selected primary abstracts were inspected; inaccessible
      fulltexts and challenge responses remain excluded. Primary text quotations were
      checked against cited bytes.'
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
  - MetaCyc:FUCCAT-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: The 2004 gel-filtration preparation, inactive tagged monomer and 2009 decamer
    are distinct observations. The 1973 apparent FucI tetramer and 1997 hexamer are
    not combined into one preparation. Abstract-only papers do not establish complete
    expression boundaries, tags, purification recipes or elementary catalytic trajectories.
    Metal stimulation and structural sites do not measure in vivo occupancy. The record
    is MG1655-scoped, but historical assays are not direct MG1655 measurements.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:FUCCAT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:FUCCAT-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical K12/species-level assays do not constitute direct MG1655 preparation
  measurements. The 1973 FucI apparent tetramer and 1997 hexamer are distinct preparation-specific
  reports.
- The 2004 primary transcription is interleaved; original figure pixels and supplements
  remain inaccessible. N-terminal His-FucU inactivity is a preparation-specific observation.
- Several primary papers are available only at abstract scope. Detailed constructs,
  kinetic recipes and atomic trajectories are not inferred.
- Native FucI uses alpha-fucopyranose while Rhea17234 uses the broader pyranose class;
  this boundary remains an ordering relation.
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
