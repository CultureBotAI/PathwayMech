# Acetate methanogenesis: ACDS carbonyl coupling and source-specific protein identities

- Review: 20261214T001121Z-methanogenesis-acetate-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T23:27:27Z
- Finished UTC: 2026-12-14T00:11:21Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 90-edge graph preserves the six-reaction methyl-CoM boundary and encodes 29 material plus 8 assembly coefficients. Five exact protein mappings and an intact-ACDS carbonyl-supply connection are added. Recombinant beta scope is explicit; terminal sarcinapterin methyltransferase identity and subunit cofactor assignments remain unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base b3ce91bbda4d82d5b8a337231ca402a3ca8549a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METH-ACETATE-PWY | data/pathways/methanogenesis-from-acetate.yaml | maintained | methanogenesis from acetate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:METH-ACETATE-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METH-ACETATE-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:METH-ACETATE-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:METH-ACETATE-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:METH-ACETATE-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:METH-ACETATE-PWY | ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) =========== |
| just lint | passed | True | MetaCyc:METH-ACETATE-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:METH-ACETATE-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:METH-ACETATE-PWY | Five verified native-to-UniProt protein mapping pairs added; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch105/kgx | passed | True | MetaCyc:METH-ACETATE-PWY | All 90 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:METH-ACETATE-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Material occurrences and explicit assembly multiplicities

graph: supported. Targets: MetaCyc:METH-ACETATE-PWY.

Typed coefficients reproduce exact selected source occurrences; unspecified component counts and generic molecular classes are retained without invented stoichiometry or exact identities.

### Preparation-specific evidence and bounded causal interpretation

evidence: supported. Targets: MetaCyc:METH-ACETATE-PWY.

ACDS evidence distinguishes the recombinant beta subunit from the intact thermophila complex and preserves the methyl-CoM endpoint. Terminal sarcinapterin methyltransferase identity and subunit cofactor assignments remain unresolved; substrate-model or complex-level observations are not individual-subunit activity proof.

### Native and generated agreement

representation: supported. Targets: MetaCyc:METH-ACETATE-PWY.

The selected page graph retains declared coefficients. KGX endpoints, predicates, descriptions, evidence, references and qualifiers match the native record; the missing separate coefficient column remains a known technical limitation.

## Findings

### sarcinapterin-mtr: Resolve sarcinapterin mtr

major / open / confirmed; issue key: methanogenesis-from-acetate-20261212-sarcinapterin-mtr.

The thermophila sarcinapterin-specific methyltransferase is explicitly presumed in the native source; the barkeri association remains incompletely characterized. H4MPT-dependent Mtr, sodium transport and eight-subunit architecture cannot identify the exact H4SPT catalyst.

### cdh-cofactor-assignment: Resolve cdh cofactor assignment

major / open / confirmed; issue key: methanogenesis-from-acetate-20261212-cdh-cofactor-assignment.

Native delta factor-III and gamma Fe-S comments conflict with complex and current issuer annotations. Low-occupancy heterologous reconstitution does not identify the physiological factor-III-bearing subunit.

### beta-construct-equivalence: Resolve beta construct equivalence

minor / open / confirmed; issue key: methanogenesis-from-acetate-20261212-beta-construct-equivalence.

The 2010 recombinant beta is reported as 397 amino acids lacking 75 C-terminal residues, whereas the retained P72021 sequence has 469 residues. Exact experimental sequence and full-length native forward-cleavage equivalence remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-sarcinapterin-mtr

Acquire a primary biochemical or structural study of the exact sarcinapterin-dependent catalyst; identify species, preparation and substrate. Resolve the presumed association without substituting H4MPT.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-cdh-cofactor-assignment

Inspect primary native thermophila cofactor occupancy or a matched complex structure; reconcile gamma/delta nomenclature and exact sequences. Distinguish hydroxocobalamin reconstitution from factor-III occupancy.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-beta-construct-equivalence

Recover the recombinant sequence and referenced construction methods. Align the actual construct to the issuing sequence and distinguish surrogate-donor synthesis, acetyl transfer, intact-complex exchange and native cleavage.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:METH-ACETATE-PWY; exact MetaCyc material/activity/regulation objects and retained issuing protein identities; native-chemistry-reading-receipt.json; edge-native-source-reading-receipt.json; baseline-record-reading-receipt.json; authority-additions.json | supports | The complete acetate-route native baseline and generated projection were read. Its selected assertions were replayed within the 338-assertion two-record source audit. This target encodes 29 material and 8 assembly coefficients; source boundaries and historical interpretation limits remain explicit. |
| primary | https://doi.org/10.1074/jbc.M109.080994; PMID-specific reading receipts and edge locators | supports | Selected ACDS primary main texts and Reaction 1/Scheme 1/Figures 1 and 3 were inspected, including original visual checks. Recombinant beta-subunit assays and the intact Methanosarcina thermophila complex retain distinct preparation and reaction scope. |
| projection | data/pathways/methanogenesis-from-acetate.yaml; pages/records/MetaCyc_METH-ACETATE-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 90 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methanogenesis-acetate-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Final scientific assessment must be saved only after maintained application, generated projection reading, required gates and full suite.
- Some historical primary methods and exact alleles remain unverified; no universal taxon or full-route flux claim is made.
- Generic carrier classes and occurrence-specific compartments prevent an unsupported universal atom-resolved pathway net.
- Three newly selected full primary sources do not constitute an independent reread of all older primary studies.
- The current KGX export omits the separate native coefficient field. Native YAML and SVG diagrams retain declared coefficients; numeric source assertions remain in exported evidence. A guarded technical correction is prepared but not applied. Export agreement here covers endpoints, predicates, descriptions, evidence, references and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Encode59 material coefficients and35 explicit assembly counts; add five verified ACDS protein mappings and one intact-complex carbonyl-supply connection. Strengthen primary construct and regulation evidence while preserving methanogenesis direction, strain and cofactor limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T001121Z-methanogenesis-acetate-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Acetate methanogenesis: ACDS carbonyl coupling and source-specific protein
  identities'
started_at: '2026-12-13T23:27:27Z'
finished_at: '2026-12-14T00:11:21Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The 90-edge graph preserves the six-reaction methyl-CoM boundary and encodes
  29 material plus 8 assembly coefficients. Five exact protein mappings and an intact-ACDS
  carbonyl-supply connection are added. Recombinant beta scope is explicit; terminal
  sarcinapterin methyltransferase identity and subunit cofactor assignments remain
  unresolved.
source:
  git_revision: b3ce91bbda4d82d5b8a337231ca402a3ca8549a4
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 0d358ac1e5569ccbcdb8276c1c58f8e1742558aafc8611d83696186c7c20c250
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/methanogenesis-from-acetate.yaml
    sha256: fc48389bb0be46333f09f8692bba355488dab7a3df215e0d41de121ab1919276
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-fifth-batch-authority-additions.json
    sha256: dc2a3abea6aeedacd92320d0da242635715ce5fb773f5f5b23640724a0adf6d2
    role: context
  - path: research/causal_graphs/2026-12-10/methanogenesis-acetate-sources.json
    sha256: ce656051fd1f9cb57896a61d622e5210a55c61de317ff3b51c2aea1ff8685c64
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:METH-ACETATE-PWY
  path: data/pathways/methanogenesis-from-acetate.yaml
  label: methanogenesis from acetate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:METH-ACETATE-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) ===========
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Five verified native-to-UniProt protein mapping pairs added; all unrelated
    parsed export rows preserved.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch105/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch105/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 90 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:METH-ACETATE-PWY; exact MetaCyc material/activity/regulation
    objects and retained issuing protein identities
  locator: native-chemistry-reading-receipt.json; edge-native-source-reading-receipt.json;
    baseline-record-reading-receipt.json; authority-additions.json
  summary: The complete acetate-route native baseline and generated projection were
    read. Its selected assertions were replayed within the 338-assertion two-record
    source audit. This target encodes 29 material and 8 assembly coefficients; source
    boundaries and historical interpretation limits remain explicit.
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1074/jbc.M109.080994
  locator: PMID-specific reading receipts and edge locators
  summary: Selected ACDS primary main texts and Reaction 1/Scheme 1/Figures 1 and
    3 were inspected, including original visual checks. Recombinant beta-subunit assays
    and the intact Methanosarcina thermophila complex retain distinct preparation
    and reaction scope.
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/methanogenesis-from-acetate.yaml; pages/records/MetaCyc_METH-ACETATE-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 90 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methanogenesis-acetate-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: native-chemistry
  area: graph
  topic: Material occurrences and explicit assembly multiplicities
  outcome: supported
  summary: Typed coefficients reproduce exact selected source occurrences; unspecified
    component counts and generic molecular classes are retained without invented stoichiometry
    or exact identities.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- assessment_id: primary-scope
  area: evidence
  topic: Preparation-specific evidence and bounded causal interpretation
  outcome: supported
  summary: ACDS evidence distinguishes the recombinant beta subunit from the intact
    thermophila complex and preserves the methyl-CoM endpoint. Terminal sarcinapterin
    methyltransferase identity and subunit cofactor assignments remain unresolved;
    substrate-model or complex-level observations are not individual-subunit activity
    proof.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected page graph retains declared coefficients. KGX endpoints, predicates,
    descriptions, evidence, references and qualifiers match the native record; the
    missing separate coefficient column remains a known technical limitation.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - projection
findings:
- finding_id: sarcinapterin-mtr
  issue_key: methanogenesis-from-acetate-20261212-sarcinapterin-mtr
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve sarcinapterin mtr
  description: The thermophila sarcinapterin-specific methyltransferase is explicitly
    presumed in the native source; the barkeri association remains incompletely characterized.
    H4MPT-dependent Mtr, sodium transport and eight-subunit architecture cannot identify
    the exact H4SPT catalyst.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[native-052]
  - mechanistic_edges[native-053]
  - mechanistic_edges[native-054]
  - mechanistic_edges[native-055]
  evidence_ids:
  - native
  - primary
  normalization_reason: The remaining evidence gap is explicit; correct identifiers
    and coefficients do not close experimental direction, construct or cofactor questions.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
- finding_id: cdh-cofactor-assignment
  issue_key: methanogenesis-from-acetate-20261212-cdh-cofactor-assignment
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve cdh cofactor assignment
  description: Native delta factor-III and gamma Fe-S comments conflict with complex
    and current issuer annotations. Low-occupancy heterologous reconstitution does
    not identify the physiological factor-III-bearing subunit.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[native-067]
  - mechanistic_edges[native-068]
  evidence_ids:
  - native
  - primary
  normalization_reason: The remaining evidence gap is explicit; correct identifiers
    and coefficients do not close experimental direction, construct or cofactor questions.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
- finding_id: beta-construct-equivalence
  issue_key: methanogenesis-from-acetate-20261212-beta-construct-equivalence
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Resolve beta construct equivalence
  description: The 2010 recombinant beta is reported as 397 amino acids lacking 75
    C-terminal residues, whereas the retained P72021 sequence has 469 residues. Exact
    experimental sequence and full-length native forward-cleavage equivalence remain
    unresolved.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[native-050]
  - mechanistic_edges[native-051]
  evidence_ids:
  - native
  - primary
  normalization_reason: The remaining evidence gap is explicit; correct identifiers
    and coefficients do not close experimental direction, construct or cofactor questions.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
actions:
- action_id: resolve-sarcinapterin-mtr
  description: Acquire a primary biochemical or structural study of the exact sarcinapterin-dependent
    catalyst; identify species, preparation and substrate. Resolve the presumed association
    without substituting H4MPT.
  finding_ids:
  - sarcinapterin-mtr
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
- action_id: resolve-cdh-cofactor-assignment
  description: Inspect primary native thermophila cofactor occupancy or a matched
    complex structure; reconcile gamma/delta nomenclature and exact sequences. Distinguish
    hydroxocobalamin reconstitution from factor-III occupancy.
  finding_ids:
  - cdh-cofactor-assignment
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
- action_id: resolve-beta-construct-equivalence
  description: Recover the recombinant sequence and referenced construction methods.
    Align the actual construct to the issuing sequence and distinguish surrogate-donor
    synthesis, acetyl transfer, intact-complex exchange and native cleavage.
  finding_ids:
  - beta-construct-equivalence
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
limitations:
- Agent self-review, not independent or human approval.
- Final scientific assessment must be saved only after maintained application, generated
  projection reading, required gates and full suite.
- Some historical primary methods and exact alleles remain unverified; no universal
  taxon or full-route flux claim is made.
- Generic carrier classes and occurrence-specific compartments prevent an unsupported
  universal atom-resolved pathway net.
- Three newly selected full primary sources do not constitute an independent reread
  of all older primary studies.
- The current KGX export omits the separate native coefficient field. Native YAML
  and SVG diagrams retain declared coefficients; numeric source assertions remain
  in exported evidence. A guarded technical correction is prepared but not applied.
  Export agreement here covers endpoints, predicates, descriptions, evidence, references
  and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Encode59 material coefficients
  and35 explicit assembly counts; add five verified ACDS protein mappings and one
  intact-complex carbonyl-supply connection. Strengthen primary construct and regulation
  evidence while preserving methanogenesis direction, strain and cofactor limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
