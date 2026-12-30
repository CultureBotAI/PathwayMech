# Trehalose synthesis: exact source route and qualified OtsA/OtsB evidence

- Review: 20261210T145336Z-trehalose-pathbank-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T14:24:33Z
- Finished UTC: 2026-12-10T14:53:36Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The complete two-step source route retains balanced chemistry and native catalyst assignments. Qualified primary edges add OtsA/OtsB activity, Mg-supported OtsB catalysis and UDP inhibition while preserving construct, alternative-metal and mechanistic limitations.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f9fdaae61b307bbf5c8a2a4a055674a8d38a3d31.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002100 | data/pathways/trehalose-biosynthesis-i-escherichia-coli.yaml | maintained | Trehalose Biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002100 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002100 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002100 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002100 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002100 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002100 | ========== 8252 passed, 3 skipped, 12 warnings in 2503.95s (0:41:43) =========== |
| just lint | passed | True | PathBank:SMP0002100 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002100 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002100 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch7/kgx | passed | True | PathBank:SMP0002100 | All 24 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002100 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact protein and preparation scope

identity: supported. Targets: PathBank:SMP0002100.

The exact source identities and sequence comparisons are bounded by explicit experimental construct limits.

### Two balanced reactions and intermediate handoff

graph: supported. Targets: PathBank:SMP0002100.

All source material roles, selected directions and unit coefficients are preserved; acid/base normalization is explicit.

### Catalysis, Mg and UDP inhibition

evidence: supported. Targets: PathBank:SMP0002100.

Qualified primary assays support these activity and inhibition claims; alternative metals and compartment remain source annotations.

### Bidirectional source coverage

completeness: supported. Targets: PathBank:SMP0002100.

All native internal reactions, catalysts and material roles are retained; adjacent pathway stubs and uncertain assemblies are explicitly bounded.

### Remaining experimental uncertainties

evidence: unknown. Targets: PathBank:SMP0002100.

Full construct states, OtsB-specific alternative-metal assays, physiological oligomers and stepwise versus concerted chemistry remain unresolved.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002100.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | PathBank:SMP0002100; RHEA:18890; RHEA:23421; ChEBI release 255; Complete PW002088.owl, all 105 native objects including chemical references, material/catalyst/step facts and adjacent diagram stubs. Rhea release 142 complete family/side/compound closure; independent ChEBI terms and restrictions. | supports | Both equations balance atoms and charge, with nine unit material coefficients. Trehalose 6-phosphate is the shared intermediate. Neutral/ionic species are related by defined acid/base normalization, not exact identity. Adjacent pathways, fixed flux and physical channeling are not inferred. |
| identity | UniProtKB:P31677; UniProtKB:P31678; MetaCyc:TREHALOSE6PSYN-MONOMER; MetaCyc:TREHALOSEPHOSPHASYN-MONOMER; structures 1GZ5/2WTX; Complete reviewed UniProt entries, source-specific MetaCyc protein unification/location; original mmCIF entity sequences and exact reference alignment. | supports | Reference proteins are E. coli K-12; entry taxonomy is separated from assay strain. 2WTX entity matches the 474-residue P31677; 1GZ5 represents residues 2–457. Those sequences do not prove full experimental vectors or final purified termini. Cytosol is a database annotation. |
| otsa | PMID:21822275; DOI:10.1038/nchembio.628; Complete main article as derived author-upload text; original supplementary PDF, Tables 1/2 and pages S6–S8/S22–S27 inspected, including original table images. | supports | Qualified recombinant WT catalysis and UDP inhibition are supported. Coupled and radioactive stopped assays have separate buffer conditions. Most isotope effects use a 2-deoxy acceptor; highly dissociative SNi transition state evidence does not distinguish stepwise from concerted chemistry or observe a discrete cation. |
| otsb | PMID:16990279; DOI:10.1074/jbc.M605449200; Original author-hosted article PDF; complete main Methods/Results; original Figure 1/Table 2 viewed. | supports | HAD17/OtsB trehalose 6-P kinetics use Mg2+: Km 0.61 +/-0.07 mM, kcat 9.1 +/-0.5 s-1. The adjacent 0.76 mM value is cited intracellular concentration. General cloning protocol applies to OtsB, but exact clone, host, tag/termini and alternative-metal supplement remain unresolved. |
| context | PMID:3131312; PMID:8045430; PMID:12498887; All nine original 1988 page scans; 1994 indexed abstract; 2002 main article as derived primary text. | supports | Historical native/toluene-treated-cell assays, gene-product assignment and conditional dimer/tetramer behavior provide context. None establishes a fixed physiological OtsA tetramer or OtsA-OtsB complex. |
| projection | data/pathways/trehalose-biosynthesis-i-escherichia-coli.yaml; pages/records/PathBank_SMP0002100.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 24 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/trehalose-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Main 2011 and 2002 articles inspected as derived primary text; original 2011 supplement and 2006 PDF inspected separately.
- The 1994 article remains abstract-only and prior expression/purification protocols do not resolve all construct details.
- OtsB-specific Mn/Co/Zn primary tests remain unverified without the 2006 supplement; database alternatives retain their stated tier.
- Most OtsA isotope effects use a modified acceptor; stepwise/concerted chemistry and discrete intermediate identity remain unresolved.
- Physiological assembly, channeling, in vivo UDP feedback strength and osmotic-condition-specific flux are not established.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All three trehalose and Halomonas ectoine records were held unchanged during the required full suite. No authority additions were required; existing authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T145336Z-trehalose-pathbank-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Trehalose synthesis: exact source route and qualified OtsA/OtsB evidence'
started_at: '2026-12-10T14:24:33Z'
finished_at: '2026-12-10T14:53:36Z'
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
summary: The complete two-step source route retains balanced chemistry and native
  catalyst assignments. Qualified primary edges add OtsA/OtsB activity, Mg-supported
  OtsB catalysis and UDP inhibition while preserving construct, alternative-metal
  and mechanistic limitations.
source:
  git_revision: f9fdaae61b307bbf5c8a2a4a055674a8d38a3d31
  state: working_tree
  inputs:
  - path: data/pathways/trehalose-biosynthesis-i-escherichia-coli.yaml
    sha256: 7849824a2ab59840bfce27e77d5ac44b2ad44102858f3511598c50a271730482
    role: target
targets:
- target_id: PathBank:SMP0002100
  path: data/pathways/trehalose-biosynthesis-i-escherichia-coli.yaml
  kind: maintained
  label: Trehalose Biosynthesis I
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/trehalose-biosynthesis-i-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002100
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002100
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002100
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002100
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002100
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002100
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2503.95s (0:41:43) ===========
  target_ids:
  - PathBank:SMP0002100
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002100
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002100
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - PathBank:SMP0002100
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch7/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch7/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 24 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002100
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002100
evidence:
- evidence_id: native
  kind: database
  reference: PathBank:SMP0002100; RHEA:18890; RHEA:23421; ChEBI release 255
  locator: Complete PW002088.owl, all 105 native objects including chemical references,
    material/catalyst/step facts and adjacent diagram stubs. Rhea release 142 complete
    family/side/compound closure; independent ChEBI terms and restrictions.
  summary: Both equations balance atoms and charge, with nine unit material coefficients.
    Trehalose 6-phosphate is the shared intermediate. Neutral/ionic species are related
    by defined acid/base normalization, not exact identity. Adjacent pathways, fixed
    flux and physical channeling are not inferred.
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P31677; UniProtKB:P31678; MetaCyc:TREHALOSE6PSYN-MONOMER; MetaCyc:TREHALOSEPHOSPHASYN-MONOMER;
    structures 1GZ5/2WTX
  locator: Complete reviewed UniProt entries, source-specific MetaCyc protein unification/location;
    original mmCIF entity sequences and exact reference alignment.
  summary: Reference proteins are E. coli K-12; entry taxonomy is separated from assay
    strain. 2WTX entity matches the 474-residue P31677; 1GZ5 represents residues 2–457.
    Those sequences do not prove full experimental vectors or final purified termini.
    Cytosol is a database annotation.
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
- evidence_id: otsa
  kind: primary_source
  reference: PMID:21822275; DOI:10.1038/nchembio.628
  locator: Complete main article as derived author-upload text; original supplementary
    PDF, Tables 1/2 and pages S6–S8/S22–S27 inspected, including original table images.
  summary: Qualified recombinant WT catalysis and UDP inhibition are supported. Coupled
    and radioactive stopped assays have separate buffer conditions. Most isotope effects
    use a 2-deoxy acceptor; highly dissociative SNi transition state evidence does
    not distinguish stepwise from concerted chemistry or observe a discrete cation.
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
- evidence_id: otsb
  kind: primary_source
  reference: PMID:16990279; DOI:10.1074/jbc.M605449200
  locator: Original author-hosted article PDF; complete main Methods/Results; original
    Figure 1/Table 2 viewed.
  summary: 'HAD17/OtsB trehalose 6-P kinetics use Mg2+: Km 0.61 +/-0.07 mM, kcat 9.1
    +/-0.5 s-1. The adjacent 0.76 mM value is cited intracellular concentration. General
    cloning protocol applies to OtsB, but exact clone, host, tag/termini and alternative-metal
    supplement remain unresolved.'
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
- evidence_id: context
  kind: primary_source
  reference: PMID:3131312; PMID:8045430; PMID:12498887
  locator: All nine original 1988 page scans; 1994 indexed abstract; 2002 main article
    as derived primary text.
  summary: Historical native/toluene-treated-cell assays, gene-product assignment
    and conditional dimer/tetramer behavior provide context. None establishes a fixed
    physiological OtsA tetramer or OtsA-OtsB complex.
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/trehalose-biosynthesis-i-escherichia-coli.yaml; pages/records/PathBank_SMP0002100.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 24 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/trehalose-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T14:53:36Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact protein and preparation scope
  outcome: supported
  summary: The exact source identities and sequence comparisons are bounded by explicit
    experimental construct limits.
  evidence_ids:
  - identity
  - otsa
  - otsb
  dimensions:
  - name: taxon_condition
    value: E. coli native source route and K-12 reference entries; recombinant preparations
      are separately qualified. Assay conditions do not identify all final constructs.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: source_object
    value: PathBank:SMP0002100; original PW002088.owl; Rhea 18890/23421 and exact
      protein objects.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: component_role
    value: Two enzyme activities, nine material relations, product handoff and membership;
      database locations; annotated alternative cofactors; qualified activity/Mg/product-inhibition
      evidence.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: evidence_tier
    value: Native database assertions, indexed abstracts, derived main texts and original
      primary tables/methods remain distinguishable.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  target_ids:
  - PathBank:SMP0002100
- assessment_id: material
  area: graph
  topic: Two balanced reactions and intermediate handoff
  outcome: supported
  summary: All source material roles, selected directions and unit coefficients are
    preserved; acid/base normalization is explicit.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: E. coli native source route and K-12 reference entries; recombinant preparations
      are separately qualified. Assay conditions do not identify all final constructs.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: source_object
    value: PathBank:SMP0002100; original PW002088.owl; Rhea 18890/23421 and exact
      protein objects.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: component_role
    value: Two enzyme activities, nine material relations, product handoff and membership;
      database locations; annotated alternative cofactors; qualified activity/Mg/product-inhibition
      evidence.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: evidence_tier
    value: Native database assertions, indexed abstracts, derived main texts and original
      primary tables/methods remain distinguishable.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  target_ids:
  - PathBank:SMP0002100
- assessment_id: causality
  area: evidence
  topic: Catalysis, Mg and UDP inhibition
  outcome: supported
  summary: Qualified primary assays support these activity and inhibition claims;
    alternative metals and compartment remain source annotations.
  evidence_ids:
  - otsa
  - otsb
  - identity
  - context
  dimensions:
  - name: taxon_condition
    value: E. coli native source route and K-12 reference entries; recombinant preparations
      are separately qualified. Assay conditions do not identify all final constructs.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: source_object
    value: PathBank:SMP0002100; original PW002088.owl; Rhea 18890/23421 and exact
      protein objects.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: component_role
    value: Two enzyme activities, nine material relations, product handoff and membership;
      database locations; annotated alternative cofactors; qualified activity/Mg/product-inhibition
      evidence.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: evidence_tier
    value: Native database assertions, indexed abstracts, derived main texts and original
      primary tables/methods remain distinguishable.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  target_ids:
  - PathBank:SMP0002100
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All native internal reactions, catalysts and material roles are retained;
    adjacent pathway stubs and uncertain assemblies are explicitly bounded.
  evidence_ids:
  - native
  - identity
  - context
  dimensions:
  - name: taxon_condition
    value: E. coli native source route and K-12 reference entries; recombinant preparations
      are separately qualified. Assay conditions do not identify all final constructs.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: source_object
    value: PathBank:SMP0002100; original PW002088.owl; Rhea 18890/23421 and exact
      protein objects.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: component_role
    value: Two enzyme activities, nine material relations, product handoff and membership;
      database locations; annotated alternative cofactors; qualified activity/Mg/product-inhibition
      evidence.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: evidence_tier
    value: Native database assertions, indexed abstracts, derived main texts and original
      primary tables/methods remain distinguishable.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  target_ids:
  - PathBank:SMP0002100
- assessment_id: limits
  area: evidence
  topic: Remaining experimental uncertainties
  outcome: unknown
  summary: Full construct states, OtsB-specific alternative-metal assays, physiological
    oligomers and stepwise versus concerted chemistry remain unresolved.
  evidence_ids:
  - otsa
  - otsb
  - context
  dimensions:
  - name: taxon_condition
    value: E. coli native source route and K-12 reference entries; recombinant preparations
      are separately qualified. Assay conditions do not identify all final constructs.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: source_object
    value: PathBank:SMP0002100; original PW002088.owl; Rhea 18890/23421 and exact
      protein objects.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: component_role
    value: Two enzyme activities, nine material relations, product handoff and membership;
      database locations; annotated alternative cofactors; qualified activity/Mg/product-inhibition
      evidence.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  - name: evidence_tier
    value: Native database assertions, indexed abstracts, derived main texts and original
      primary tables/methods remain distinguishable.
    definition: Pathway scope checked against the listed source evidence.
    evidence_ids:
    - native
    - identity
    - otsa
    - otsb
    - context
  target_ids:
  - PathBank:SMP0002100
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002100
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Main 2011 and 2002 articles inspected as derived primary text; original 2011 supplement
  and 2006 PDF inspected separately.
- The 1994 article remains abstract-only and prior expression/purification protocols
  do not resolve all construct details.
- OtsB-specific Mn/Co/Zn primary tests remain unverified without the 2006 supplement;
  database alternatives retain their stated tier.
- Most OtsA isotope effects use a modified acceptor; stepwise/concerted chemistry
  and discrete intermediate identity remain unresolved.
- Physiological assembly, channeling, in vivo UDP feedback strength and osmotic-condition-specific
  flux are not established.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All three trehalose and Halomonas ectoine records were held unchanged during the
  required full suite. No authority additions were required; existing authority terms
  and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
