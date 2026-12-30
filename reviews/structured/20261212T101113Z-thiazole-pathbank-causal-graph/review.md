# Scientific self-review of the E. coli PathBank thiazole biosynthesis mechanism

- Review: 20261212T101113Z-thiazole-pathbank-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:15Z
- Finished UTC: 2026-12-12T10:11:13Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

36 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002055 | data/pathways/thiazole-biosynthesis-i-escherichia-coli.yaml | maintained | Thiazole Biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002055 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | PathBank:SMP0002055 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | PathBank:SMP0002055 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | PathBank:SMP0002055 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | PathBank:SMP0002055 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | PathBank:SMP0002055 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | PathBank:SMP0002055 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002055 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002055 | All ten original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch58/kgx | passed | True | PathBank:SMP0002055 | All 36 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002055 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0002055.

Three original K-12 protein mapping pairs remain unchanged. Exact native Dxs dimer and six-copy ThiG/ThiH component identities are retained. LJ110/W3110-derived Dxs expressed in JM109 and anaerobic recombinant Fe-S-reconstituted ThiGH or isolated monomeric ThiH are distinguished from reference-protein taxonomy and physiological assemblies.

### Balanced chemistry and material handoffs

graph: supported. Targets: PathBank:SMP0002055.

Three directed Rhea 142 equations and 20 material roles independently balance against ChEBI 255. Whole ThiS thiocarboxylate and carboxylate states retain their protein carrier context. Native methylcatechol and proton discrepancies are explicitly normalized using independent chemistry. Two exact material handoffs join DXP and dehydroglycine inputs to ThiG; externally supplied ThiS thiocarboxylate bounds the diagram.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: PathBank:SMP0002055.

Complete Dxs and ThiH primary texts and selected original figures support DXP synthesis, thiamine-diphosphate dependence, anaerobic tyrosine cleavage and conditional glyoxylate inhibition. TLC, NMR and GCMS directly identify p-cresol and glyoxylate; dehydroglycine is an inferred unstable intermediate. The glyoxylate/ammonium titration yields an apparent IC50 while uncoupled SAM cleavage persists; text reports glyoxylate alone inhibits and ammonium alone does not. MTAN is part of that preparation.

### Source and graph coverage

completeness: supported. Targets: PathBank:SMP0002055.

All 37 baseline edges have dispositions. Two unsupported temporal-order assertions are removed and one preparation-scoped inhibition edge is added, yielding 36 edges. All 196 native BioPAX resources, three reactions, three assembly coefficients and two handoffs were inspected or independently replayed. Source pathwayOrder lacks nextStep links. Original protein mappings remain unchanged, and reference-organism assay-taxon annotations are removed.

### Remaining source and physiological limits

evidence: unknown. Targets: PathBank:SMP0002055.

The native six-plus-six ThiGH assembly is a source/preparation claim; isolated ThiH activity does not establish efficient whole-pathway synthesis without ThiG. Rhea net NADPH chemistry does not settle the immediate physiological donor. Exact E. coli thiazole tautomer specificity is not directly established by the Bacillus product-structure work. Magnesium occupancy and localization retain reviewed-annotation scope. Supplementary single-addition inhibition plots were not read; full primary text, selected pixels and abstract-only sources have separate scopes.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002055.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | PathBank:SMP0002055; RHEA:12605; RHEA:26361; RHEA:26297; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77488; PMID:19923213; PMID:17403671; PMID:9371765; PMID:17969213; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three directed Rhea 142 equations and 20 material roles independently balance against ChEBI 255. Whole ThiS thiocarboxylate and carboxylate states retain their protein carrier context. Native methylcatechol and proton discrepancies are explicitly normalized using independent chemistry. Two exact material handoffs join DXP and dehydroglycine inputs to ThiG; externally supplied ThiS thiocarboxylate bounds the diagram. |
| identity | PathBank:SMP0002055; RHEA:12605; RHEA:26361; RHEA:26297; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77488; PMID:19923213; PMID:17403671; PMID:9371765; PMID:17969213; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three original K-12 protein mapping pairs remain unchanged. Exact native Dxs dimer and six-copy ThiG/ThiH component identities are retained. LJ110/W3110-derived Dxs expressed in JM109 and anaerobic recombinant Fe-S-reconstituted ThiGH or isolated monomeric ThiH are distinguished from reference-protein taxonomy and physiological assemblies. |
| primary | PathBank:SMP0002055; RHEA:12605; RHEA:26361; RHEA:26297; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77488; PMID:19923213; PMID:17403671; PMID:9371765; PMID:17969213; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete Dxs and ThiH primary texts and selected original figures support DXP synthesis, thiamine-diphosphate dependence, anaerobic tyrosine cleavage and conditional glyoxylate inhibition. TLC, NMR and GCMS directly identify p-cresol and glyoxylate; dehydroglycine is an inferred unstable intermediate. The glyoxylate/ammonium titration yields an apparent IC50 while uncoupled SAM cleavage persists; text reports glyoxylate alone inhibits and ammonium alone does not. MTAN is part of that preparation. |
| boundaries | PathBank:SMP0002055; RHEA:12605; RHEA:26361; RHEA:26297; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77488; PMID:19923213; PMID:17403671; PMID:9371765; PMID:17969213; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The native six-plus-six ThiGH assembly is a source/preparation claim; isolated ThiH activity does not establish efficient whole-pathway synthesis without ThiG. Rhea net NADPH chemistry does not settle the immediate physiological donor. Exact E. coli thiazole tautomer specificity is not directly established by the Bacillus product-structure work. Magnesium occupancy and localization retain reviewed-annotation scope. Supplementary single-addition inhibition plots were not read; full primary text, selected pixels and abstract-only sources have separate scopes. |
| projection | data/pathways/thiazole-biosynthesis-i-escherichia-coli.yaml; pages/records/PathBank_SMP0002055.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 36 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thiazole-pathbank-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The native six-plus-six ThiGH assembly is a source/preparation claim; isolated ThiH activity does not establish efficient whole-pathway synthesis without ThiG. Rhea net NADPH chemistry does not settle the immediate physiological donor. Exact E. coli thiazole tautomer specificity is not directly established by the Bacillus product-structure work. Magnesium occupancy and localization retain reviewed-annotation scope. Supplementary single-addition inhibition plots were not read; full primary text, selected pixels and abstract-only sources have separate scopes.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. The 131 final edges include 60 Rhea material roles, six native ADT aggregate roles, three explicitly partial THI13 roles, 14 exact handoffs and three assembly coefficients. Two unsupported PathBank temporal assertions and the misassigned yeast Pho3 catalyst are removed; conditional glyoxylate inhibition and periplasmic Pho3 location are added. All ten original mappings remain. Three unresolved yeast mechanistic findings remain open.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101113Z-thiazole-pathbank-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of the E. coli PathBank thiazole biosynthesis mechanism
started_at: '2026-12-12T09:27:15Z'
finished_at: '2026-12-12T10:11:13Z'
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
summary: 36 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: 360e3121917390698bf60c4e4e1f37e21735f9e1
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5c00b62b9c4690b73a3f4b678059fc6105e6735352a52ec39c830ecf843f8050
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: efb8f62fcb2576567c8aa38e05d65dab6e0617016e80d2993c00b4bcf6a3f2b2
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d24f3d52475ce70b2d1edcbc60e65b520cf4ff77c7bf0ed064cdaf1a61197359
    role: context
  - path: data/pathways/thiazole-biosynthesis-i-escherichia-coli.yaml
    sha256: b90ad7f4a88e671edfb9734aca7aa95e6f60b13020fb4d293f31613a2ce2b041
    role: target
  - path: research/causal_graphs/2026-12-10/fifty-eighth-batch-authority-additions.json
    sha256: 9b8f905429cf6963f7589f5f046ee9cd0ef3a6c116f78563a5b0b7fab6a16e5e
    role: context
  - path: research/causal_graphs/2026-12-10/thiazole-pathbank-sources.json
    sha256: e3436ba7841dbc27a3fd152d193e9ee004fad819231b600dc6b6ad8245458a35
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0002055
  path: data/pathways/thiazole-biosynthesis-i-escherichia-coli.yaml
  label: Thiazole Biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiazole-biosynthesis-i-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002055
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - PathBank:SMP0002055
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - PathBank:SMP0002055
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - PathBank:SMP0002055
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - PathBank:SMP0002055
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - PathBank:SMP0002055
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - PathBank:SMP0002055
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002055
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002055
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All ten original mapping pairs preserved; all unrelated parsed export rows
    preserved.
  target_ids:
  - PathBank:SMP0002055
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch58/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch58/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 36 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002055
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002055
evidence:
- evidence_id: native
  kind: database
  reference: PathBank:SMP0002055; RHEA:12605; RHEA:26361; RHEA:26297; UniProtKB:P30139;
    UniProtKB:P30140; UniProtKB:P77488; PMID:19923213; PMID:17403671; PMID:9371765;
    PMID:17969213
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three directed Rhea 142 equations and 20 material roles independently balance
    against ChEBI 255. Whole ThiS thiocarboxylate and carboxylate states retain their
    protein carrier context. Native methylcatechol and proton discrepancies are explicitly
    normalized using independent chemistry. Two exact material handoffs join DXP and
    dehydroglycine inputs to ThiG; externally supplied ThiS thiocarboxylate bounds
    the diagram.
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: PathBank:SMP0002055; RHEA:12605; RHEA:26361; RHEA:26297; UniProtKB:P30139;
    UniProtKB:P30140; UniProtKB:P77488; PMID:19923213; PMID:17403671; PMID:9371765;
    PMID:17969213
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three original K-12 protein mapping pairs remain unchanged. Exact native
    Dxs dimer and six-copy ThiG/ThiH component identities are retained. LJ110/W3110-derived
    Dxs expressed in JM109 and anaerobic recombinant Fe-S-reconstituted ThiGH or isolated
    monomeric ThiH are distinguished from reference-protein taxonomy and physiological
    assemblies.
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PathBank:SMP0002055; RHEA:12605; RHEA:26361; RHEA:26297; UniProtKB:P30139;
    UniProtKB:P30140; UniProtKB:P77488; PMID:19923213; PMID:17403671; PMID:9371765;
    PMID:17969213
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete Dxs and ThiH primary texts and selected original figures support
    DXP synthesis, thiamine-diphosphate dependence, anaerobic tyrosine cleavage and
    conditional glyoxylate inhibition. TLC, NMR and GCMS directly identify p-cresol
    and glyoxylate; dehydroglycine is an inferred unstable intermediate. The glyoxylate/ammonium
    titration yields an apparent IC50 while uncoupled SAM cleavage persists; text
    reports glyoxylate alone inhibits and ammonium alone does not. MTAN is part of
    that preparation.
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PathBank:SMP0002055; RHEA:12605; RHEA:26361; RHEA:26297; UniProtKB:P30139;
    UniProtKB:P30140; UniProtKB:P77488; PMID:19923213; PMID:17403671; PMID:9371765;
    PMID:17969213
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The native six-plus-six ThiGH assembly is a source/preparation claim; isolated
    ThiH activity does not establish efficient whole-pathway synthesis without ThiG.
    Rhea net NADPH chemistry does not settle the immediate physiological donor. Exact
    E. coli thiazole tautomer specificity is not directly established by the Bacillus
    product-structure work. Magnesium occupancy and localization retain reviewed-annotation
    scope. Supplementary single-addition inhibition plots were not read; full primary
    text, selected pixels and abstract-only sources have separate scopes.
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/thiazole-biosynthesis-i-escherichia-coli.yaml; pages/records/PathBank_SMP0002055.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 36 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thiazole-pathbank-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:11:13Z'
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
  summary: Three original K-12 protein mapping pairs remain unchanged. Exact native
    Dxs dimer and six-copy ThiG/ThiH component identities are retained. LJ110/W3110-derived
    Dxs expressed in JM109 and anaerobic recombinant Fe-S-reconstituted ThiGH or isolated
    monomeric ThiH are distinguished from reference-protein taxonomy and physiological
    assemblies.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - PathBank:SMP0002055
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three directed Rhea 142 equations and 20 material roles independently balance
    against ChEBI 255. Whole ThiS thiocarboxylate and carboxylate states retain their
    protein carrier context. Native methylcatechol and proton discrepancies are explicitly
    normalized using independent chemistry. Two exact material handoffs join DXP and
    dehydroglycine inputs to ThiG; externally supplied ThiS thiocarboxylate bounds
    the diagram.
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0002055
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete Dxs and ThiH primary texts and selected original figures support
    DXP synthesis, thiamine-diphosphate dependence, anaerobic tyrosine cleavage and
    conditional glyoxylate inhibition. TLC, NMR and GCMS directly identify p-cresol
    and glyoxylate; dehydroglycine is an inferred unstable intermediate. The glyoxylate/ammonium
    titration yields an apparent IC50 while uncoupled SAM cleavage persists; text
    reports glyoxylate alone inhibits and ammonium alone does not. MTAN is part of
    that preparation.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - PathBank:SMP0002055
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 37 baseline edges have dispositions. Two unsupported temporal-order
    assertions are removed and one preparation-scoped inhibition edge is added, yielding
    36 edges. All 196 native BioPAX resources, three reactions, three assembly coefficients
    and two handoffs were inspected or independently replayed. Source pathwayOrder
    lacks nextStep links. Original protein mappings remain unchanged, and reference-organism
    assay-taxon annotations are removed.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Three original K-12 protein mapping pairs remain unchanged. Exact native
      Dxs dimer and six-copy ThiG/ThiH component identities are retained. LJ110/W3110-derived
      Dxs expressed in JM109 and anaerobic recombinant Fe-S-reconstituted ThiGH or
      isolated monomeric ThiH are distinguished from reference-protein taxonomy and
      physiological assemblies.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three directed Rhea 142 equations and 20 material roles independently balance
      against ChEBI 255. Whole ThiS thiocarboxylate and carboxylate states retain
      their protein carrier context. Native methylcatechol and proton discrepancies
      are explicitly normalized using independent chemistry. Two exact material handoffs
      join DXP and dehydroglycine inputs to ThiG; externally supplied ThiS thiocarboxylate
      bounds the diagram.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 37 baseline edges have dispositions. Two unsupported temporal-order
      assertions are removed and one preparation-scoped inhibition edge is added,
      yielding 36 edges. All 196 native BioPAX resources, three reactions, three assembly
      coefficients and two handoffs were inspected or independently replayed. Source
      pathwayOrder lacks nextStep links. Original protein mappings remain unchanged,
      and reference-organism assay-taxon annotations are removed.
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
  - PathBank:SMP0002055
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The native six-plus-six ThiGH assembly is a source/preparation claim; isolated
    ThiH activity does not establish efficient whole-pathway synthesis without ThiG.
    Rhea net NADPH chemistry does not settle the immediate physiological donor. Exact
    E. coli thiazole tautomer specificity is not directly established by the Bacillus
    product-structure work. Magnesium occupancy and localization retain reviewed-annotation
    scope. Supplementary single-addition inhibition plots were not read; full primary
    text, selected pixels and abstract-only sources have separate scopes.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0002055
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002055
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The native six-plus-six ThiGH assembly is a source/preparation claim; isolated ThiH
  activity does not establish efficient whole-pathway synthesis without ThiG. Rhea
  net NADPH chemistry does not settle the immediate physiological donor. Exact E.
  coli thiazole tautomer specificity is not directly established by the Bacillus product-structure
  work. Magnesium occupancy and localization retain reviewed-annotation scope. Supplementary
  single-addition inhibition plots were not read; full primary text, selected pixels
  and abstract-only sources have separate scopes.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. The 131 final edges
  include 60 Rhea material roles, six native ADT aggregate roles, three explicitly
  partial THI13 roles, 14 exact handoffs and three assembly coefficients. Two unsupported
  PathBank temporal assertions and the misassigned yeast Pho3 catalyst are removed;
  conditional glyoxylate inhibition and periplasmic Pho3 location are added. All ten
  original mappings remain. Three unresolved yeast mechanistic findings remain open.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
