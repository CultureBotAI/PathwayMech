# Scientific self-review of Pseudomonas arginine decarboxylase and AguA/AguB pathway

- Review: 20261212T030337Z-arginine-degradation-iv-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T02:14:46Z
- Finished UTC: 2026-12-12T03:03:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

30 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 62ebe82d5944b1aafdb6098687657caaba3593be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:ARGDEG-III-PWY | data/pathways/l-arginine-degradation-iv.yaml | maintained | L-arginine degradation IV (arginine decarboxylase/agmatine deiminase pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:ARGDEG-III-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:ARGDEG-III-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:ARGDEG-III-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:ARGDEG-III-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:ARGDEG-III-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:ARGDEG-III-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) =========== |
| just lint | passed | True | MetaCyc:ARGDEG-III-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:ARGDEG-III-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:ARGDEG-III-PWY | Four original mapping pairs retained with refreshed native locators; one exact AguB mapping added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch51/kgx | passed | True | MetaCyc:ARGDEG-III-PWY | All 30 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:ARGDEG-III-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:ARGDEG-III-PWY.

Native SpeA, AguA and AguB monomers explicitly unify with current PAO1 reference entries. AguB Q9I6J8 is active but unreviewed, so primary genetic and purified-enzyme evidence establishes function independently of review status. The AguA dimer and AguB hexamer have native component coefficients and direct abstract support; SpeA has no verified assembly coefficient.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:ARGDEG-III-PWY.

Three directed reactions and 14 material roles independently balance against Rhea 142 and ChEBI 255. Two exact intermediate handoffs and three pathway memberships preserve the native arginine/agmatine/N-carbamoylputrescine sequence. The two-proton amidase term is explicit.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:ARGDEG-III-PWY.

The complete 1980 crude-extract paper and inspected original Figures 1-2/Tables 1-3 support intermediate chemistry, Mg/PLP stimulation and putrescine activation of the measured decarboxylase activity. PAO1 and PAO630 genetic contexts remain separate. Complete 2001/2003 abstracts support aguBA identity, mutants, purified enzyme activity and assembly. The 1980 agmatine reagent contained about 25% putrescine; product recovery is not all newly formed product.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:ARGDEG-III-PWY.

All 23 baseline edges have dispositions, yielding 30 scoped edges. AguA activity moves to its source-defined homodimer; AguB protein, hexamer and catalytic assignment fill the missing catalyst. Seven new edges comprise three memberships, two assembly relations, AguB catalysis and preparation-specific putrescine stimulation. Two original mappings are refreshed and a third AguB mapping added; unsupported assay taxonomy is removed.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:ARGDEG-III-PWY.

Full 2001/2003 Methods and exact AguA/AguB constructs remain unavailable. SpeA binding stoichiometry, isolated-monomer sufficiency and physiological polyamine feedback strength are unmeasured. The fully read 2008 AphA study directly assays acetylputrescine; N-carbamoylputrescine bypass remains inferred and is not added as a causal edge.

### Native and generated agreement

representation: supported. Targets: MetaCyc:ARGDEG-III-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:ARGDEG-III-PWY; RHEA:17642; RHEA:18038; RHEA:22285; PMID:12634339; RHEA:17641; RHEA:18037; RHEA:22284; UniProtKB:Q9HUX1; UniProtKB:Q9I6J9; MetaCyc:ARGDECARBOX-RXN; MetaCyc:AGMATINE-DEIMINASE-RXN; MetaCyc:N-CARBAMOYLPUTRESCINE-AMIDASE-RXN; MetaCyc:MONOMER-12; MetaCyc:MONOMER-30; UniProtKB:Q9I6J8; MetaCyc:MONOMER-38; PMID:6768836; PMID:11673419; MetaCyc:ENZRXN-14; MetaCyc:ENZRXN-32; MetaCyc:ENZRXN-40; MetaCyc:CPLX-31; MetaCyc:CPLX-39; PMID:18192388; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three directed reactions and 14 material roles independently balance against Rhea 142 and ChEBI 255. Two exact intermediate handoffs and three pathway memberships preserve the native arginine/agmatine/N-carbamoylputrescine sequence. The two-proton amidase term is explicit. |
| identity | MetaCyc:ARGDEG-III-PWY; RHEA:17642; RHEA:18038; RHEA:22285; PMID:12634339; RHEA:17641; RHEA:18037; RHEA:22284; UniProtKB:Q9HUX1; UniProtKB:Q9I6J9; MetaCyc:ARGDECARBOX-RXN; MetaCyc:AGMATINE-DEIMINASE-RXN; MetaCyc:N-CARBAMOYLPUTRESCINE-AMIDASE-RXN; MetaCyc:MONOMER-12; MetaCyc:MONOMER-30; UniProtKB:Q9I6J8; MetaCyc:MONOMER-38; PMID:6768836; PMID:11673419; MetaCyc:ENZRXN-14; MetaCyc:ENZRXN-32; MetaCyc:ENZRXN-40; MetaCyc:CPLX-31; MetaCyc:CPLX-39; PMID:18192388; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Native SpeA, AguA and AguB monomers explicitly unify with current PAO1 reference entries. AguB Q9I6J8 is active but unreviewed, so primary genetic and purified-enzyme evidence establishes function independently of review status. The AguA dimer and AguB hexamer have native component coefficients and direct abstract support; SpeA has no verified assembly coefficient. |
| primary | MetaCyc:ARGDEG-III-PWY; RHEA:17642; RHEA:18038; RHEA:22285; PMID:12634339; RHEA:17641; RHEA:18037; RHEA:22284; UniProtKB:Q9HUX1; UniProtKB:Q9I6J9; MetaCyc:ARGDECARBOX-RXN; MetaCyc:AGMATINE-DEIMINASE-RXN; MetaCyc:N-CARBAMOYLPUTRESCINE-AMIDASE-RXN; MetaCyc:MONOMER-12; MetaCyc:MONOMER-30; UniProtKB:Q9I6J8; MetaCyc:MONOMER-38; PMID:6768836; PMID:11673419; MetaCyc:ENZRXN-14; MetaCyc:ENZRXN-32; MetaCyc:ENZRXN-40; MetaCyc:CPLX-31; MetaCyc:CPLX-39; PMID:18192388; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete 1980 crude-extract paper and inspected original Figures 1-2/Tables 1-3 support intermediate chemistry, Mg/PLP stimulation and putrescine activation of the measured decarboxylase activity. PAO1 and PAO630 genetic contexts remain separate. Complete 2001/2003 abstracts support aguBA identity, mutants, purified enzyme activity and assembly. The 1980 agmatine reagent contained about 25% putrescine; product recovery is not all newly formed product. |
| boundaries | MetaCyc:ARGDEG-III-PWY; RHEA:17642; RHEA:18038; RHEA:22285; PMID:12634339; RHEA:17641; RHEA:18037; RHEA:22284; UniProtKB:Q9HUX1; UniProtKB:Q9I6J9; MetaCyc:ARGDECARBOX-RXN; MetaCyc:AGMATINE-DEIMINASE-RXN; MetaCyc:N-CARBAMOYLPUTRESCINE-AMIDASE-RXN; MetaCyc:MONOMER-12; MetaCyc:MONOMER-30; UniProtKB:Q9I6J8; MetaCyc:MONOMER-38; PMID:6768836; PMID:11673419; MetaCyc:ENZRXN-14; MetaCyc:ENZRXN-32; MetaCyc:ENZRXN-40; MetaCyc:CPLX-31; MetaCyc:CPLX-39; PMID:18192388; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Full 2001/2003 Methods and exact AguA/AguB constructs remain unavailable. SpeA binding stoichiometry, isolated-monomer sufficiency and physiological polyamine feedback strength are unmeasured. The fully read 2008 AphA study directly assays acetylputrescine; N-carbamoylputrescine bypass remains inferred and is not added as a causal edge. |
| projection | data/pathways/l-arginine-degradation-iv.yaml; pages/records/MetaCyc_ARGDEG-III-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 30 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arginine-degradation-iv-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Full 2001/2003 Methods and exact AguA/AguB constructs remain unavailable. SpeA binding stoichiometry, isolated-monomer sufficiency and physiological polyamine feedback strength are unmeasured. The fully read 2008 AphA study directly assays acetylputrescine; N-carbamoylputrescine bypass remains inferred and is not added as a causal edge.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 51 baseline edges have explicit dispositions, producing 64 scoped edges. Seven net equations and 31 material roles independently balance; five handoffs and three source-defined assembly coefficients are supported. Five native protein unifications distinguish reference identities from experimental preparations. Unreviewed AguB function uses primary evidence; canonical R1 ArcA matches three published peptides without an invented native mapping. Carbamate phosphate transfer, spontaneous CO2 breakdown and overall bicarbonate chemistry remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T030337Z-arginine-degradation-iv-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Pseudomonas arginine decarboxylase and AguA/AguB
  pathway
started_at: '2026-12-12T02:14:46Z'
finished_at: '2026-12-12T03:03:37Z'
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
summary: 30 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: 62ebe82d5944b1aafdb6098687657caaba3593be
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: f26c2f7bc2e258a64b2b6f84c5b4993e941ce029853649de7bb52298ba9966c6
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 660ae82fc62445fb6cca93a861913b13f03294617146da36b6ed7c41bc718182
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c39a98e5e9f758db217c64b34ba6ba25f21366616f3e3c352f1142be0ab72967
    role: context
  - path: data/pathways/l-arginine-degradation-iv.yaml
    sha256: 117c91b6ef715b2498c8e2dbba50db3a682273ef42e003ec86fdb66bd0dd7a2d
    role: target
  - path: research/causal_graphs/2026-12-10/arginine-degradation-iv-sources.json
    sha256: 820aa3c2421b05462f831f7d80f8383dad281aaba8eb19070bde6951f627af74
    role: context
  - path: research/causal_graphs/2026-12-10/fifty-first-batch-authority-additions.json
    sha256: 2f6a5d7e105839986703063c2500b5210ff17de74136aa0414593b59ef9d988d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:ARGDEG-III-PWY
  path: data/pathways/l-arginine-degradation-iv.yaml
  label: L-arginine degradation IV (arginine decarboxylase/agmatine deiminase pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arginine-degradation-iv.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:ARGDEG-III-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) ===========
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Four original mapping pairs retained with refreshed native locators; one
    exact AguB mapping added. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch51/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch51/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 30 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:ARGDEG-III-PWY; RHEA:17642; RHEA:18038; RHEA:22285; PMID:12634339;
    RHEA:17641; RHEA:18037; RHEA:22284; UniProtKB:Q9HUX1; UniProtKB:Q9I6J9; MetaCyc:ARGDECARBOX-RXN;
    MetaCyc:AGMATINE-DEIMINASE-RXN; MetaCyc:N-CARBAMOYLPUTRESCINE-AMIDASE-RXN; MetaCyc:MONOMER-12;
    MetaCyc:MONOMER-30; UniProtKB:Q9I6J8; MetaCyc:MONOMER-38; PMID:6768836; PMID:11673419;
    MetaCyc:ENZRXN-14; MetaCyc:ENZRXN-32; MetaCyc:ENZRXN-40; MetaCyc:CPLX-31; MetaCyc:CPLX-39;
    PMID:18192388
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three directed reactions and 14 material roles independently balance against
    Rhea 142 and ChEBI 255. Two exact intermediate handoffs and three pathway memberships
    preserve the native arginine/agmatine/N-carbamoylputrescine sequence. The two-proton
    amidase term is explicit.
  accessed_at: '2026-12-12T03:03:37Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:ARGDEG-III-PWY; RHEA:17642; RHEA:18038; RHEA:22285; PMID:12634339;
    RHEA:17641; RHEA:18037; RHEA:22284; UniProtKB:Q9HUX1; UniProtKB:Q9I6J9; MetaCyc:ARGDECARBOX-RXN;
    MetaCyc:AGMATINE-DEIMINASE-RXN; MetaCyc:N-CARBAMOYLPUTRESCINE-AMIDASE-RXN; MetaCyc:MONOMER-12;
    MetaCyc:MONOMER-30; UniProtKB:Q9I6J8; MetaCyc:MONOMER-38; PMID:6768836; PMID:11673419;
    MetaCyc:ENZRXN-14; MetaCyc:ENZRXN-32; MetaCyc:ENZRXN-40; MetaCyc:CPLX-31; MetaCyc:CPLX-39;
    PMID:18192388
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Native SpeA, AguA and AguB monomers explicitly unify with current PAO1
    reference entries. AguB Q9I6J8 is active but unreviewed, so primary genetic and
    purified-enzyme evidence establishes function independently of review status.
    The AguA dimer and AguB hexamer have native component coefficients and direct
    abstract support; SpeA has no verified assembly coefficient.
  accessed_at: '2026-12-12T03:03:37Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:ARGDEG-III-PWY; RHEA:17642; RHEA:18038; RHEA:22285; PMID:12634339;
    RHEA:17641; RHEA:18037; RHEA:22284; UniProtKB:Q9HUX1; UniProtKB:Q9I6J9; MetaCyc:ARGDECARBOX-RXN;
    MetaCyc:AGMATINE-DEIMINASE-RXN; MetaCyc:N-CARBAMOYLPUTRESCINE-AMIDASE-RXN; MetaCyc:MONOMER-12;
    MetaCyc:MONOMER-30; UniProtKB:Q9I6J8; MetaCyc:MONOMER-38; PMID:6768836; PMID:11673419;
    MetaCyc:ENZRXN-14; MetaCyc:ENZRXN-32; MetaCyc:ENZRXN-40; MetaCyc:CPLX-31; MetaCyc:CPLX-39;
    PMID:18192388
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete 1980 crude-extract paper and inspected original Figures 1-2/Tables
    1-3 support intermediate chemistry, Mg/PLP stimulation and putrescine activation
    of the measured decarboxylase activity. PAO1 and PAO630 genetic contexts remain
    separate. Complete 2001/2003 abstracts support aguBA identity, mutants, purified
    enzyme activity and assembly. The 1980 agmatine reagent contained about 25% putrescine;
    product recovery is not all newly formed product.
  accessed_at: '2026-12-12T03:03:37Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:ARGDEG-III-PWY; RHEA:17642; RHEA:18038; RHEA:22285; PMID:12634339;
    RHEA:17641; RHEA:18037; RHEA:22284; UniProtKB:Q9HUX1; UniProtKB:Q9I6J9; MetaCyc:ARGDECARBOX-RXN;
    MetaCyc:AGMATINE-DEIMINASE-RXN; MetaCyc:N-CARBAMOYLPUTRESCINE-AMIDASE-RXN; MetaCyc:MONOMER-12;
    MetaCyc:MONOMER-30; UniProtKB:Q9I6J8; MetaCyc:MONOMER-38; PMID:6768836; PMID:11673419;
    MetaCyc:ENZRXN-14; MetaCyc:ENZRXN-32; MetaCyc:ENZRXN-40; MetaCyc:CPLX-31; MetaCyc:CPLX-39;
    PMID:18192388
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Full 2001/2003 Methods and exact AguA/AguB constructs remain unavailable.
    SpeA binding stoichiometry, isolated-monomer sufficiency and physiological polyamine
    feedback strength are unmeasured. The fully read 2008 AphA study directly assays
    acetylputrescine; N-carbamoylputrescine bypass remains inferred and is not added
    as a causal edge.
  accessed_at: '2026-12-12T03:03:37Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-arginine-degradation-iv.yaml; pages/records/MetaCyc_ARGDEG-III-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T03:03:37Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 30 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arginine-degradation-iv-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T03:03:37Z'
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
  summary: Native SpeA, AguA and AguB monomers explicitly unify with current PAO1
    reference entries. AguB Q9I6J8 is active but unreviewed, so primary genetic and
    purified-enzyme evidence establishes function independently of review status.
    The AguA dimer and AguB hexamer have native component coefficients and direct
    abstract support; SpeA has no verified assembly coefficient.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three directed reactions and 14 material roles independently balance against
    Rhea 142 and ChEBI 255. Two exact intermediate handoffs and three pathway memberships
    preserve the native arginine/agmatine/N-carbamoylputrescine sequence. The two-proton
    amidase term is explicit.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The complete 1980 crude-extract paper and inspected original Figures 1-2/Tables
    1-3 support intermediate chemistry, Mg/PLP stimulation and putrescine activation
    of the measured decarboxylase activity. PAO1 and PAO630 genetic contexts remain
    separate. Complete 2001/2003 abstracts support aguBA identity, mutants, purified
    enzyme activity and assembly. The 1980 agmatine reagent contained about 25% putrescine;
    product recovery is not all newly formed product.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 23 baseline edges have dispositions, yielding 30 scoped edges. AguA
    activity moves to its source-defined homodimer; AguB protein, hexamer and catalytic
    assignment fill the missing catalyst. Seven new edges comprise three memberships,
    two assembly relations, AguB catalysis and preparation-specific putrescine stimulation.
    Two original mappings are refreshed and a third AguB mapping added; unsupported
    assay taxonomy is removed.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native SpeA, AguA and AguB monomers explicitly unify with current PAO1
      reference entries. AguB Q9I6J8 is active but unreviewed, so primary genetic
      and purified-enzyme evidence establishes function independently of review status.
      The AguA dimer and AguB hexamer have native component coefficients and direct
      abstract support; SpeA has no verified assembly coefficient.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three directed reactions and 14 material roles independently balance against
      Rhea 142 and ChEBI 255. Two exact intermediate handoffs and three pathway memberships
      preserve the native arginine/agmatine/N-carbamoylputrescine sequence. The two-proton
      amidase term is explicit.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 23 baseline edges have dispositions, yielding 30 scoped edges. AguA
      activity moves to its source-defined homodimer; AguB protein, hexamer and catalytic
      assignment fill the missing catalyst. Seven new edges comprise three memberships,
      two assembly relations, AguB catalysis and preparation-specific putrescine stimulation.
      Two original mappings are refreshed and a third AguB mapping added; unsupported
      assay taxonomy is removed.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary full texts, inspected figures/scans, abstracts, original database
      assertions and inferred annotations retain their distinct scopes.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Full 2001/2003 Methods and exact AguA/AguB constructs remain unavailable.
    SpeA binding stoichiometry, isolated-monomer sufficiency and physiological polyamine
    feedback strength are unmeasured. The fully read 2008 AphA study directly assays
    acetylputrescine; N-carbamoylputrescine bypass remains inferred and is not added
    as a causal edge.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:ARGDEG-III-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Full 2001/2003 Methods and exact AguA/AguB constructs remain unavailable. SpeA binding
  stoichiometry, isolated-monomer sufficiency and physiological polyamine feedback
  strength are unmeasured. The fully read 2008 AphA study directly assays acetylputrescine;
  N-carbamoylputrescine bypass remains inferred and is not added as a causal edge.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 51 baseline
  edges have explicit dispositions, producing 64 scoped edges. Seven net equations
  and 31 material roles independently balance; five handoffs and three source-defined
  assembly coefficients are supported. Five native protein unifications distinguish
  reference identities from experimental preparations. Unreviewed AguB function uses
  primary evidence; canonical R1 ArcA matches three published peptides without an
  invented native mapping. Carbamate phosphate transfer, spontaneous CO2 breakdown
  and overall bicarbonate chemistry remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
