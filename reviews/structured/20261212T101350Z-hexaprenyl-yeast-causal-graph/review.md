# Scientific self-review of Saccharomyces cerevisiae Coq1 net elongation and Bts1 branch

- Review: 20261212T101350Z-hexaprenyl-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:33Z
- Finished UTC: 2026-12-12T10:13:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

33 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_HEXPPSYN-PWY-2 | data/pathways/hexaprenyl-diphosphate-biosynthesis.yaml | maintained | hexaprenyl diphosphate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_HEXPPSYN-PWY-2 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_HEXPPSYN-PWY-2 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_HEXPPSYN-PWY-2 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_HEXPPSYN-PWY-2 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_HEXPPSYN-PWY-2 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_HEXPPSYN-PWY-2 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_HEXPPSYN-PWY-2 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_HEXPPSYN-PWY-2 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_HEXPPSYN-PWY-2 | All five original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch61/kgx | passed | True | gomodel:YeastPathways_HEXPPSYN-PWY-2 | All 33 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_HEXPPSYN-PWY-2 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_HEXPPSYN-PWY-2.

All three exact SGD-to-UniProt mapping pairs remain. Modern S288c proteins are separated from W303-derived GST-Coq1 in E. coli KO229, N-terminal beta-galactosidase-tagged Bts1 in JM101, and EEF-tagged Erg20. The 1989 Erg20 sequence length differs from the current reference and is not asserted identical. The supported new Coq1 net activity uses issued RHEA:27559; removed C20/C25 activity identifiers are not repurposed.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_HEXPPSYN-PWY-2.

Four activities have 16 complete Rhea-backed material roles, independently balanced against ChEBI, with three shared-intermediate handoffs. Coq1 net elongation consumes FPP plus three IPP and yields C30 hexaprenyl diphosphate plus three diphosphates. An obligatory Bts1-to-Coq1 route, free C20/C25 intermediates and the imported unnamed C25 catalyst are not supported by the inspected experiments. Bts1 remains a distinct FPP-to-GGPP branch without obligatory ubiquinone membership.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_HEXPPSYN-PWY-2.

Direct yeast COQ1 complementation supports C30-PHB in a coupled assay; the later GST-Coq1 product assay in an E. coli ispB disruptant supports FPP-primed C30 product after phosphatase treatment. Original product Figure 7B lane 4 was inspected. Coq1 native inner-mitochondrial-membrane matrix-side association is independently supported by fractionation, protease protection and carbonate extraction. The engineered Coq1-Dps1 heterotetramer belongs to S. pombe. Bts1 GGPP product is distinguished from vector-background DMAPP activity; structural magnesium occupancy and dimer-disrupting mutations retain their specific experimental scope.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_HEXPPSYN-PWY-2.

All 44 baseline edges have dispositions: 18 unsupported or over-specific assertions are quarantined, 26 remain and seven new net-reaction or connection edges give 33. Full retained native facts and endpoints were inspected and replayed. Native rule-inferred Erg20 cytosol locations remain qualified; a GFP-derived Bts1 mitochondrial catalytic inference is removed without denying protein localization data. Source mappings, all reference hashes and balanced material roles have been verified.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_HEXPPSYN-PWY-2.

Several primary texts are web-derived extractions because original downloads failed; their figure pixels were not inspected. Bts1 dimer-mutagenesis papers are indexed-abstract only. Coq1 native oligomer stoichiometry, free intermediate release, intercompartmental transport and whole-cell flux remain unmeasured. Magnesium-containing assays do not establish fixed native metal occupancy, and current similarity annotations are not direct measurements.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_HEXPPSYN-PWY-2.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_HEXPPSYN-PWY-2; UniProtKB:Q12051; UniProtKB:P18900; UniProtKB:P08524; RHEA:17653; RHEA:19361; RHEA:22408; RHEA:27559; PMID:2198286; PMID:15548532; PMID:18540885; PMID:7665600; PMID:17535895; PMID:16554305; PMID:19245203; PMID:9708911; PMID:10760477; PMID:2681213; PMID:8159703; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four activities have 16 complete Rhea-backed material roles, independently balanced against ChEBI, with three shared-intermediate handoffs. Coq1 net elongation consumes FPP plus three IPP and yields C30 hexaprenyl diphosphate plus three diphosphates. An obligatory Bts1-to-Coq1 route, free C20/C25 intermediates and the imported unnamed C25 catalyst are not supported by the inspected experiments. Bts1 remains a distinct FPP-to-GGPP branch without obligatory ubiquinone membership. |
| identity | gomodel:YeastPathways_HEXPPSYN-PWY-2; UniProtKB:Q12051; UniProtKB:P18900; UniProtKB:P08524; RHEA:17653; RHEA:19361; RHEA:22408; RHEA:27559; PMID:2198286; PMID:15548532; PMID:18540885; PMID:7665600; PMID:17535895; PMID:16554305; PMID:19245203; PMID:9708911; PMID:10760477; PMID:2681213; PMID:8159703; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | All three exact SGD-to-UniProt mapping pairs remain. Modern S288c proteins are separated from W303-derived GST-Coq1 in E. coli KO229, N-terminal beta-galactosidase-tagged Bts1 in JM101, and EEF-tagged Erg20. The 1989 Erg20 sequence length differs from the current reference and is not asserted identical. The supported new Coq1 net activity uses issued RHEA:27559; removed C20/C25 activity identifiers are not repurposed. |
| primary | gomodel:YeastPathways_HEXPPSYN-PWY-2; UniProtKB:Q12051; UniProtKB:P18900; UniProtKB:P08524; RHEA:17653; RHEA:19361; RHEA:22408; RHEA:27559; PMID:2198286; PMID:15548532; PMID:18540885; PMID:7665600; PMID:17535895; PMID:16554305; PMID:19245203; PMID:9708911; PMID:10760477; PMID:2681213; PMID:8159703; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Direct yeast COQ1 complementation supports C30-PHB in a coupled assay; the later GST-Coq1 product assay in an E. coli ispB disruptant supports FPP-primed C30 product after phosphatase treatment. Original product Figure 7B lane 4 was inspected. Coq1 native inner-mitochondrial-membrane matrix-side association is independently supported by fractionation, protease protection and carbonate extraction. The engineered Coq1-Dps1 heterotetramer belongs to S. pombe. Bts1 GGPP product is distinguished from vector-background DMAPP activity; structural magnesium occupancy and dimer-disrupting mutations retain their specific experimental scope. |
| boundaries | gomodel:YeastPathways_HEXPPSYN-PWY-2; UniProtKB:Q12051; UniProtKB:P18900; UniProtKB:P08524; RHEA:17653; RHEA:19361; RHEA:22408; RHEA:27559; PMID:2198286; PMID:15548532; PMID:18540885; PMID:7665600; PMID:17535895; PMID:16554305; PMID:19245203; PMID:9708911; PMID:10760477; PMID:2681213; PMID:8159703; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Several primary texts are web-derived extractions because original downloads failed; their figure pixels were not inspected. Bts1 dimer-mutagenesis papers are indexed-abstract only. Coq1 native oligomer stoichiometry, free intermediate release, intercompartmental transport and whole-cell flux remain unmeasured. Magnesium-containing assays do not establish fixed native metal occupancy, and current similarity annotations are not direct measurements. |
| projection | data/pathways/hexaprenyl-diphosphate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_HEXPPSYN-PWY-2.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 33 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/hexaprenyl-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Several primary texts are web-derived extractions because original downloads failed; their figure pixels were not inspected. Bts1 dimer-mutagenesis papers are indexed-abstract only. Coq1 native oligomer stoichiometry, free intermediate release, intercompartmental transport and whole-cell flux remain unmeasured. Magnesium-containing assays do not establish fixed native metal occupancy, and current similarity annotations are not direct measurements.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 62 final edges include 25 Rhea-backed material roles, six additional formal generic-redox roles, five handoffs and one terbinafine inhibition edge. Seven complete activities independently balance against ChEBI. Coq1 net elongation replaces unsupported separate C20/C25 activities without repurposing their identifiers; all historical native dispositions remain. Erg9 consumes two FPP molecules. Erg1 electron-transfer partner identity remains a needs-curation finding. All five original protein mappings remain.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101350Z-hexaprenyl-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae Coq1 net elongation and
  Bts1 branch
started_at: '2026-12-12T09:27:33Z'
finished_at: '2026-12-12T10:13:50Z'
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
summary: 33 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/hexaprenyl-diphosphate-biosynthesis.yaml
    sha256: 78fbab7cd310642923faccc29b6b27b1592764c57d943f288c5df725c0e5b399
    role: target
  - path: research/causal_graphs/2026-12-10/hexaprenyl-yeast-sources.json
    sha256: c92830a49bcd792876abd5a4b97e2d465017645040d9af7e705e560342ef2fb5
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-first-batch-authority-additions.json
    sha256: 4b235427c09ac338d11c71ccb86af603992c05faea42dd1e96a37e619fa8a738
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_HEXPPSYN-PWY-2
  path: data/pathways/hexaprenyl-diphosphate-biosynthesis.yaml
  label: hexaprenyl diphosphate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/hexaprenyl-diphosphate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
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
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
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
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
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
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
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
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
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
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All five original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch61/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch61/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 33 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_HEXPPSYN-PWY-2; UniProtKB:Q12051; UniProtKB:P18900;
    UniProtKB:P08524; RHEA:17653; RHEA:19361; RHEA:22408; RHEA:27559; PMID:2198286;
    PMID:15548532; PMID:18540885; PMID:7665600; PMID:17535895; PMID:16554305; PMID:19245203;
    PMID:9708911; PMID:10760477; PMID:2681213; PMID:8159703
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four activities have 16 complete Rhea-backed material roles, independently
    balanced against ChEBI, with three shared-intermediate handoffs. Coq1 net elongation
    consumes FPP plus three IPP and yields C30 hexaprenyl diphosphate plus three diphosphates.
    An obligatory Bts1-to-Coq1 route, free C20/C25 intermediates and the imported
    unnamed C25 catalyst are not supported by the inspected experiments. Bts1 remains
    a distinct FPP-to-GGPP branch without obligatory ubiquinone membership.
  accessed_at: '2026-12-12T10:13:50Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_HEXPPSYN-PWY-2; UniProtKB:Q12051; UniProtKB:P18900;
    UniProtKB:P08524; RHEA:17653; RHEA:19361; RHEA:22408; RHEA:27559; PMID:2198286;
    PMID:15548532; PMID:18540885; PMID:7665600; PMID:17535895; PMID:16554305; PMID:19245203;
    PMID:9708911; PMID:10760477; PMID:2681213; PMID:8159703
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: All three exact SGD-to-UniProt mapping pairs remain. Modern S288c proteins
    are separated from W303-derived GST-Coq1 in E. coli KO229, N-terminal beta-galactosidase-tagged
    Bts1 in JM101, and EEF-tagged Erg20. The 1989 Erg20 sequence length differs from
    the current reference and is not asserted identical. The supported new Coq1 net
    activity uses issued RHEA:27559; removed C20/C25 activity identifiers are not
    repurposed.
  accessed_at: '2026-12-12T10:13:50Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_HEXPPSYN-PWY-2; UniProtKB:Q12051; UniProtKB:P18900;
    UniProtKB:P08524; RHEA:17653; RHEA:19361; RHEA:22408; RHEA:27559; PMID:2198286;
    PMID:15548532; PMID:18540885; PMID:7665600; PMID:17535895; PMID:16554305; PMID:19245203;
    PMID:9708911; PMID:10760477; PMID:2681213; PMID:8159703
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Direct yeast COQ1 complementation supports C30-PHB in a coupled assay;
    the later GST-Coq1 product assay in an E. coli ispB disruptant supports FPP-primed
    C30 product after phosphatase treatment. Original product Figure 7B lane 4 was
    inspected. Coq1 native inner-mitochondrial-membrane matrix-side association is
    independently supported by fractionation, protease protection and carbonate extraction.
    The engineered Coq1-Dps1 heterotetramer belongs to S. pombe. Bts1 GGPP product
    is distinguished from vector-background DMAPP activity; structural magnesium occupancy
    and dimer-disrupting mutations retain their specific experimental scope.
  accessed_at: '2026-12-12T10:13:50Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_HEXPPSYN-PWY-2; UniProtKB:Q12051; UniProtKB:P18900;
    UniProtKB:P08524; RHEA:17653; RHEA:19361; RHEA:22408; RHEA:27559; PMID:2198286;
    PMID:15548532; PMID:18540885; PMID:7665600; PMID:17535895; PMID:16554305; PMID:19245203;
    PMID:9708911; PMID:10760477; PMID:2681213; PMID:8159703
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Several primary texts are web-derived extractions because original downloads
    failed; their figure pixels were not inspected. Bts1 dimer-mutagenesis papers
    are indexed-abstract only. Coq1 native oligomer stoichiometry, free intermediate
    release, intercompartmental transport and whole-cell flux remain unmeasured. Magnesium-containing
    assays do not establish fixed native metal occupancy, and current similarity annotations
    are not direct measurements.
  accessed_at: '2026-12-12T10:13:50Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/hexaprenyl-diphosphate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_HEXPPSYN-PWY-2.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:13:50Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 33 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/hexaprenyl-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:13:50Z'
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
  summary: All three exact SGD-to-UniProt mapping pairs remain. Modern S288c proteins
    are separated from W303-derived GST-Coq1 in E. coli KO229, N-terminal beta-galactosidase-tagged
    Bts1 in JM101, and EEF-tagged Erg20. The 1989 Erg20 sequence length differs from
    the current reference and is not asserted identical. The supported new Coq1 net
    activity uses issued RHEA:27559; removed C20/C25 activity identifiers are not
    repurposed.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four activities have 16 complete Rhea-backed material roles, independently
    balanced against ChEBI, with three shared-intermediate handoffs. Coq1 net elongation
    consumes FPP plus three IPP and yields C30 hexaprenyl diphosphate plus three diphosphates.
    An obligatory Bts1-to-Coq1 route, free C20/C25 intermediates and the imported
    unnamed C25 catalyst are not supported by the inspected experiments. Bts1 remains
    a distinct FPP-to-GGPP branch without obligatory ubiquinone membership.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Direct yeast COQ1 complementation supports C30-PHB in a coupled assay;
    the later GST-Coq1 product assay in an E. coli ispB disruptant supports FPP-primed
    C30 product after phosphatase treatment. Original product Figure 7B lane 4 was
    inspected. Coq1 native inner-mitochondrial-membrane matrix-side association is
    independently supported by fractionation, protease protection and carbonate extraction.
    The engineered Coq1-Dps1 heterotetramer belongs to S. pombe. Bts1 GGPP product
    is distinguished from vector-background DMAPP activity; structural magnesium occupancy
    and dimer-disrupting mutations retain their specific experimental scope.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: 'All 44 baseline edges have dispositions: 18 unsupported or over-specific
    assertions are quarantined, 26 remain and seven new net-reaction or connection
    edges give 33. Full retained native facts and endpoints were inspected and replayed.
    Native rule-inferred Erg20 cytosol locations remain qualified; a GFP-derived Bts1
    mitochondrial catalytic inference is removed without denying protein localization
    data. Source mappings, all reference hashes and balanced material roles have been
    verified.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: All three exact SGD-to-UniProt mapping pairs remain. Modern S288c proteins
      are separated from W303-derived GST-Coq1 in E. coli KO229, N-terminal beta-galactosidase-tagged
      Bts1 in JM101, and EEF-tagged Erg20. The 1989 Erg20 sequence length differs
      from the current reference and is not asserted identical. The supported new
      Coq1 net activity uses issued RHEA:27559; removed C20/C25 activity identifiers
      are not repurposed.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four activities have 16 complete Rhea-backed material roles, independently
      balanced against ChEBI, with three shared-intermediate handoffs. Coq1 net elongation
      consumes FPP plus three IPP and yields C30 hexaprenyl diphosphate plus three
      diphosphates. An obligatory Bts1-to-Coq1 route, free C20/C25 intermediates and
      the imported unnamed C25 catalyst are not supported by the inspected experiments.
      Bts1 remains a distinct FPP-to-GGPP branch without obligatory ubiquinone membership.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'All 44 baseline edges have dispositions: 18 unsupported or over-specific
      assertions are quarantined, 26 remain and seven new net-reaction or connection
      edges give 33. Full retained native facts and endpoints were inspected and replayed.
      Native rule-inferred Erg20 cytosol locations remain qualified; a GFP-derived
      Bts1 mitochondrial catalytic inference is removed without denying protein localization
      data. Source mappings, all reference hashes and balanced material roles have
      been verified.'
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
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Several primary texts are web-derived extractions because original downloads
    failed; their figure pixels were not inspected. Bts1 dimer-mutagenesis papers
    are indexed-abstract only. Coq1 native oligomer stoichiometry, free intermediate
    release, intercompartmental transport and whole-cell flux remain unmeasured. Magnesium-containing
    assays do not establish fixed native metal occupancy, and current similarity annotations
    are not direct measurements.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_HEXPPSYN-PWY-2
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Several primary texts are web-derived extractions because original downloads failed;
  their figure pixels were not inspected. Bts1 dimer-mutagenesis papers are indexed-abstract
  only. Coq1 native oligomer stoichiometry, free intermediate release, intercompartmental
  transport and whole-cell flux remain unmeasured. Magnesium-containing assays do
  not establish fixed native metal occupancy, and current similarity annotations are
  not direct measurements.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 62 final edges include
  25 Rhea-backed material roles, six additional formal generic-redox roles, five handoffs
  and one terbinafine inhibition edge. Seven complete activities independently balance
  against ChEBI. Coq1 net elongation replaces unsupported separate C20/C25 activities
  without repurposing their identifiers; all historical native dispositions remain.
  Erg9 consumes two FPP molecules. Erg1 electron-transfer partner identity remains
  a needs-curation finding. All five original protein mappings remain.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
