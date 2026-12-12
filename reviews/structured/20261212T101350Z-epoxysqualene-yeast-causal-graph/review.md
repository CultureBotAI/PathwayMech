# Scientific self-review of Saccharomyces cerevisiae Erg9 and Erg1 pathway with an unresolved redox partner

- Review: 20261212T101350Z-epoxysqualene-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:35Z
- Finished UTC: 2026-12-12T10:13:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

29 evidence-scoped edges correct Erg9 stoichiometry, connect the activities and preserve conditional Erg1 inhibition. The physiological yeast redox partner remains unresolved and generic donor equivalents do not complete that mechanism.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5670-1 | data/pathways/epoxysqualene-biosynthesis.yaml | maintained | epoxysqualene biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5670-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5670-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5670-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5670-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5670-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_PWY-5670-1 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-5670-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5670-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5670-1 | All five original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch61/kgx | passed | True | gomodel:YeastPathways_PWY-5670-1 | All 29 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5670-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

Both exact original SGD-to-UniProt mappings and all three native activity identities remain. Full-length 444-residue Erg9 is separated from the soluble C-terminal-truncated recombinant assay preparation, whose precise boundary and tag are not specified in the inspected paper. Erg1 microsomal preparations are untagged and strain-unspecified in the 1993 assay; native localization experiments use distinct yeast strains and genetic controls. Neutral E-terbinafine connectivity and stereochemistry match the inspected original structure.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

The two Erg9 half-reactions have nine complete Rhea-backed material roles; first condensation consumes two FPP molecules. The selected second-step NADPH branch is separately supported and balanced, without excluding other reductants under other conditions. Erg1 has six formal balanced roles with a generic H2A/A pair; these are not identified protein molecules or free flavin states. Two product/substrate handoffs link PSPP and squalene. The seven-activity batch balance includes this explicitly formal redox representation; no exact yeast CPR reaction is claimed.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

Full original Erg9 kinetics distinguish PSPP and squalene assays, sequential two-FPP addition and NADPH-dependent downstream conversion. Forty-fold stimulation of PSPP turnover does not alone establish independent allostery. All four original Erg1 assay pages support NADPH-dependent microsomal epoxidation and noncompetitive terbinafine inhibition with Ki 75 nM and IC50 180 nM. FAD addition is not obligatory in that assay. Erg1 protein occurs in ER and lipid particles, but isolated lipid particles lack detectable activity; partial rescue uses overexpressing pAF22 lipid particles plus erg1-null KLN microsomes at 1:10 protein ratio.

### Source and graph coverage

completeness: unknown. Targets: gomodel:YeastPathways_PWY-5670-1.

All 26 original edges remain, with qualified source evidence and corrected material identities. Two chemical handoffs and one conditional inhibition edge give 29. All three historical cytosolic activity exclusions remain excluded. Native source facts, two protein mappings and every reference hash are retained. The physiological yeast electron-transfer partner remains unresolved, so the graph is not counted as fully mechanistically resolved.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY-5670-1.

Reviewed CPR-class and FAD annotations cannot identify a yeast-specific electron-transfer protein or prove bound FAD occupancy. Rat reductase reconstitution cannot be transferred to yeast. Generic H2A/A represents formal reducing equivalents, not a directly measured molecular donor. Several early Erg9 publications remain abstract-only; full truncation sequence and native membrane assembly are unresolved. Printed 100 micromolar Tris is retained rather than silently corrected. No intracellular terbinafine flux-control coefficient, universal assay behavior or organelle-contact mechanism is inferred.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5670-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### erg1-redox-partner: Yeast Erg1 electron-transfer partner remains unidentified

major / open / confirmed; issue key: epoxysqualene-yeast-20261212-erg1-donor.

Microsomal NADPH-supported epoxidation and ER-dependent rescue establish activity but do not identify the intervening donor protein or its molecular redox stoichiometry. The graph retains formal H2A/A equivalents and does not equate them with a particular yeast CPR, cytochrome b5 or free flavin.

## Recommended Actions And Acceptance Checks

### resolve-erg1-redox-partner

Find direct yeast Erg1 donor reconstitution, genetic and biochemical evidence that resolves the partner identity and states; then refine the reaction representation through native curation/history without repurposing an issued class reaction or transferring animal reductase evidence.

- Verify exact yeast protein, construct, donor redox states, coefficients and assay conditions against inspected primary evidence.
- Regenerate projections, pass required checks and save a successor scientific assessment preserving this review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-5670-1; UniProtKB:P29704; UniProtKB:P32476; RHEA:22232; RHEA:22672; PMID:1807826; PMID:2068081; PMID:3277535; PMID:3805037; PMID:8323279; PMID:8157649; PMID:8358382; PMID:9450962; CHEBI:17499; CHEBI:13193; CHEBI:9448; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The two Erg9 half-reactions have nine complete Rhea-backed material roles; first condensation consumes two FPP molecules. The selected second-step NADPH branch is separately supported and balanced, without excluding other reductants under other conditions. Erg1 has six formal balanced roles with a generic H2A/A pair; these are not identified protein molecules or free flavin states. Two product/substrate handoffs link PSPP and squalene. The seven-activity batch balance includes this explicitly formal redox representation; no exact yeast CPR reaction is claimed. |
| identity | gomodel:YeastPathways_PWY-5670-1; UniProtKB:P29704; UniProtKB:P32476; RHEA:22232; RHEA:22672; PMID:1807826; PMID:2068081; PMID:3277535; PMID:3805037; PMID:8323279; PMID:8157649; PMID:8358382; PMID:9450962; CHEBI:17499; CHEBI:13193; CHEBI:9448; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Both exact original SGD-to-UniProt mappings and all three native activity identities remain. Full-length 444-residue Erg9 is separated from the soluble C-terminal-truncated recombinant assay preparation, whose precise boundary and tag are not specified in the inspected paper. Erg1 microsomal preparations are untagged and strain-unspecified in the 1993 assay; native localization experiments use distinct yeast strains and genetic controls. Neutral E-terbinafine connectivity and stereochemistry match the inspected original structure. |
| primary | gomodel:YeastPathways_PWY-5670-1; UniProtKB:P29704; UniProtKB:P32476; RHEA:22232; RHEA:22672; PMID:1807826; PMID:2068081; PMID:3277535; PMID:3805037; PMID:8323279; PMID:8157649; PMID:8358382; PMID:9450962; CHEBI:17499; CHEBI:13193; CHEBI:9448; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Full original Erg9 kinetics distinguish PSPP and squalene assays, sequential two-FPP addition and NADPH-dependent downstream conversion. Forty-fold stimulation of PSPP turnover does not alone establish independent allostery. All four original Erg1 assay pages support NADPH-dependent microsomal epoxidation and noncompetitive terbinafine inhibition with Ki 75 nM and IC50 180 nM. FAD addition is not obligatory in that assay. Erg1 protein occurs in ER and lipid particles, but isolated lipid particles lack detectable activity; partial rescue uses overexpressing pAF22 lipid particles plus erg1-null KLN microsomes at 1:10 protein ratio. |
| boundaries | gomodel:YeastPathways_PWY-5670-1; UniProtKB:P29704; UniProtKB:P32476; RHEA:22232; RHEA:22672; PMID:1807826; PMID:2068081; PMID:3277535; PMID:3805037; PMID:8323279; PMID:8157649; PMID:8358382; PMID:9450962; CHEBI:17499; CHEBI:13193; CHEBI:9448; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Reviewed CPR-class and FAD annotations cannot identify a yeast-specific electron-transfer protein or prove bound FAD occupancy. Rat reductase reconstitution cannot be transferred to yeast. Generic H2A/A represents formal reducing equivalents, not a directly measured molecular donor. Several early Erg9 publications remain abstract-only; full truncation sequence and native membrane assembly are unresolved. Printed 100 micromolar Tris is retained rather than silently corrected. No intracellular terbinafine flux-control coefficient, universal assay behavior or organelle-contact mechanism is inferred. |
| projection | data/pathways/epoxysqualene-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-5670-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 29 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/epoxysqualene-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Reviewed CPR-class and FAD annotations cannot identify a yeast-specific electron-transfer protein or prove bound FAD occupancy. Rat reductase reconstitution cannot be transferred to yeast. Generic H2A/A represents formal reducing equivalents, not a directly measured molecular donor. Several early Erg9 publications remain abstract-only; full truncation sequence and native membrane assembly are unresolved. Printed 100 micromolar Tris is retained rather than silently corrected. No intracellular terbinafine flux-control coefficient, universal assay behavior or organelle-contact mechanism is inferred.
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
review_id: 20261212T101350Z-epoxysqualene-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae Erg9 and Erg1 pathway with
  an unresolved redox partner
started_at: '2026-12-12T09:27:35Z'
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
verdict: needs_curation
scientific_review: true
summary: 29 evidence-scoped edges correct Erg9 stoichiometry, connect the activities
  and preserve conditional Erg1 inhibition. The physiological yeast redox partner
  remains unresolved and generic donor equivalents do not complete that mechanism.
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
  - path: data/pathways/epoxysqualene-biosynthesis.yaml
    sha256: f0b870e4ade8b826f5703ed9b8087bdd7a9420ee7e1cf3338d5d4212b4b1869f
    role: target
  - path: research/causal_graphs/2026-12-10/epoxysqualene-yeast-sources.json
    sha256: 22a6a15e83e5331254919249c5e0a7177aa64a1fcdec303216e782db079ea5c8
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-first-batch-authority-additions.json
    sha256: 4b235427c09ac338d11c71ccb86af603992c05faea42dd1e96a37e619fa8a738
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-5670-1
  path: data/pathways/epoxysqualene-biosynthesis.yaml
  label: epoxysqualene biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5670-1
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
  - gomodel:YeastPathways_PWY-5670-1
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
  - gomodel:YeastPathways_PWY-5670-1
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
  - gomodel:YeastPathways_PWY-5670-1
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
  - gomodel:YeastPathways_PWY-5670-1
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
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All five original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch61/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch61/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 29 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-5670-1; UniProtKB:P29704; UniProtKB:P32476;
    RHEA:22232; RHEA:22672; PMID:1807826; PMID:2068081; PMID:3277535; PMID:3805037;
    PMID:8323279; PMID:8157649; PMID:8358382; PMID:9450962; CHEBI:17499; CHEBI:13193;
    CHEBI:9448
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The two Erg9 half-reactions have nine complete Rhea-backed material roles;
    first condensation consumes two FPP molecules. The selected second-step NADPH
    branch is separately supported and balanced, without excluding other reductants
    under other conditions. Erg1 has six formal balanced roles with a generic H2A/A
    pair; these are not identified protein molecules or free flavin states. Two product/substrate
    handoffs link PSPP and squalene. The seven-activity batch balance includes this
    explicitly formal redox representation; no exact yeast CPR reaction is claimed.
  accessed_at: '2026-12-12T10:13:50Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY-5670-1; UniProtKB:P29704; UniProtKB:P32476;
    RHEA:22232; RHEA:22672; PMID:1807826; PMID:2068081; PMID:3277535; PMID:3805037;
    PMID:8323279; PMID:8157649; PMID:8358382; PMID:9450962; CHEBI:17499; CHEBI:13193;
    CHEBI:9448
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Both exact original SGD-to-UniProt mappings and all three native activity
    identities remain. Full-length 444-residue Erg9 is separated from the soluble
    C-terminal-truncated recombinant assay preparation, whose precise boundary and
    tag are not specified in the inspected paper. Erg1 microsomal preparations are
    untagged and strain-unspecified in the 1993 assay; native localization experiments
    use distinct yeast strains and genetic controls. Neutral E-terbinafine connectivity
    and stereochemistry match the inspected original structure.
  accessed_at: '2026-12-12T10:13:50Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-5670-1; UniProtKB:P29704; UniProtKB:P32476;
    RHEA:22232; RHEA:22672; PMID:1807826; PMID:2068081; PMID:3277535; PMID:3805037;
    PMID:8323279; PMID:8157649; PMID:8358382; PMID:9450962; CHEBI:17499; CHEBI:13193;
    CHEBI:9448
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Full original Erg9 kinetics distinguish PSPP and squalene assays, sequential
    two-FPP addition and NADPH-dependent downstream conversion. Forty-fold stimulation
    of PSPP turnover does not alone establish independent allostery. All four original
    Erg1 assay pages support NADPH-dependent microsomal epoxidation and noncompetitive
    terbinafine inhibition with Ki 75 nM and IC50 180 nM. FAD addition is not obligatory
    in that assay. Erg1 protein occurs in ER and lipid particles, but isolated lipid
    particles lack detectable activity; partial rescue uses overexpressing pAF22 lipid
    particles plus erg1-null KLN microsomes at 1:10 protein ratio.
  accessed_at: '2026-12-12T10:13:50Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-5670-1; UniProtKB:P29704; UniProtKB:P32476;
    RHEA:22232; RHEA:22672; PMID:1807826; PMID:2068081; PMID:3277535; PMID:3805037;
    PMID:8323279; PMID:8157649; PMID:8358382; PMID:9450962; CHEBI:17499; CHEBI:13193;
    CHEBI:9448
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Reviewed CPR-class and FAD annotations cannot identify a yeast-specific
    electron-transfer protein or prove bound FAD occupancy. Rat reductase reconstitution
    cannot be transferred to yeast. Generic H2A/A represents formal reducing equivalents,
    not a directly measured molecular donor. Several early Erg9 publications remain
    abstract-only; full truncation sequence and native membrane assembly are unresolved.
    Printed 100 micromolar Tris is retained rather than silently corrected. No intracellular
    terbinafine flux-control coefficient, universal assay behavior or organelle-contact
    mechanism is inferred.
  accessed_at: '2026-12-12T10:13:50Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/epoxysqualene-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-5670-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:13:50Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 29 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/epoxysqualene-yeast-sources.json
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
  summary: Both exact original SGD-to-UniProt mappings and all three native activity
    identities remain. Full-length 444-residue Erg9 is separated from the soluble
    C-terminal-truncated recombinant assay preparation, whose precise boundary and
    tag are not specified in the inspected paper. Erg1 microsomal preparations are
    untagged and strain-unspecified in the 1993 assay; native localization experiments
    use distinct yeast strains and genetic controls. Neutral E-terbinafine connectivity
    and stereochemistry match the inspected original structure.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: The two Erg9 half-reactions have nine complete Rhea-backed material roles;
    first condensation consumes two FPP molecules. The selected second-step NADPH
    branch is separately supported and balanced, without excluding other reductants
    under other conditions. Erg1 has six formal balanced roles with a generic H2A/A
    pair; these are not identified protein molecules or free flavin states. Two product/substrate
    handoffs link PSPP and squalene. The seven-activity batch balance includes this
    explicitly formal redox representation; no exact yeast CPR reaction is claimed.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Full original Erg9 kinetics distinguish PSPP and squalene assays, sequential
    two-FPP addition and NADPH-dependent downstream conversion. Forty-fold stimulation
    of PSPP turnover does not alone establish independent allostery. All four original
    Erg1 assay pages support NADPH-dependent microsomal epoxidation and noncompetitive
    terbinafine inhibition with Ki 75 nM and IC50 180 nM. FAD addition is not obligatory
    in that assay. Erg1 protein occurs in ER and lipid particles, but isolated lipid
    particles lack detectable activity; partial rescue uses overexpressing pAF22 lipid
    particles plus erg1-null KLN microsomes at 1:10 protein ratio.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 26 original edges remain, with qualified source evidence and corrected
    material identities. Two chemical handoffs and one conditional inhibition edge
    give 29. All three historical cytosolic activity exclusions remain excluded. Native
    source facts, two protein mappings and every reference hash are retained. The
    physiological yeast electron-transfer partner remains unresolved, so the graph
    is not counted as fully mechanistically resolved.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Both exact original SGD-to-UniProt mappings and all three native activity
      identities remain. Full-length 444-residue Erg9 is separated from the soluble
      C-terminal-truncated recombinant assay preparation, whose precise boundary and
      tag are not specified in the inspected paper. Erg1 microsomal preparations are
      untagged and strain-unspecified in the 1993 assay; native localization experiments
      use distinct yeast strains and genetic controls. Neutral E-terbinafine connectivity
      and stereochemistry match the inspected original structure.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The two Erg9 half-reactions have nine complete Rhea-backed material roles;
      first condensation consumes two FPP molecules. The selected second-step NADPH
      branch is separately supported and balanced, without excluding other reductants
      under other conditions. Erg1 has six formal balanced roles with a generic H2A/A
      pair; these are not identified protein molecules or free flavin states. Two
      product/substrate handoffs link PSPP and squalene. The seven-activity batch
      balance includes this explicitly formal redox representation; no exact yeast
      CPR reaction is claimed.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 26 original edges remain, with qualified source evidence and corrected
      material identities. Two chemical handoffs and one conditional inhibition edge
      give 29. All three historical cytosolic activity exclusions remain excluded.
      Native source facts, two protein mappings and every reference hash are retained.
      The physiological yeast electron-transfer partner remains unresolved, so the
      graph is not counted as fully mechanistically resolved.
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
  - gomodel:YeastPathways_PWY-5670-1
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Reviewed CPR-class and FAD annotations cannot identify a yeast-specific
    electron-transfer protein or prove bound FAD occupancy. Rat reductase reconstitution
    cannot be transferred to yeast. Generic H2A/A represents formal reducing equivalents,
    not a directly measured molecular donor. Several early Erg9 publications remain
    abstract-only; full truncation sequence and native membrane assembly are unresolved.
    Printed 100 micromolar Tris is retained rather than silently corrected. No intracellular
    terbinafine flux-control coefficient, universal assay behavior or organelle-contact
    mechanism is inferred.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  evidence_ids:
  - projection
findings:
- finding_id: erg1-redox-partner
  issue_key: epoxysqualene-yeast-20261212-erg1-donor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Yeast Erg1 electron-transfer partner remains unidentified
  description: Microsomal NADPH-supported epoxidation and ER-dependent rescue establish
    activity but do not identify the intervening donor protein or its molecular redox
    stoichiometry. The graph retains formal H2A/A equivalents and does not equate
    them with a particular yeast CPR, cytochrome b5 or free flavin.
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Whole-protein Rhea carrier classes, similarity annotations
    and experiments in another organism do not establish the yeast donor identity.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
actions:
- action_id: resolve-erg1-redox-partner
  description: Find direct yeast Erg1 donor reconstitution, genetic and biochemical
    evidence that resolves the partner identity and states; then refine the reaction
    representation through native curation/history without repurposing an issued class
    reaction or transferring animal reductase evidence.
  finding_ids:
  - erg1-redox-partner
  target_ids:
  - gomodel:YeastPathways_PWY-5670-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, construct, donor redox states, coefficients and assay
    conditions against inspected primary evidence.
  - Regenerate projections, pass required checks and save a successor scientific assessment
    preserving this review.
limitations:
- Agent self-review, not independent or human approval.
- Reviewed CPR-class and FAD annotations cannot identify a yeast-specific electron-transfer
  protein or prove bound FAD occupancy. Rat reductase reconstitution cannot be transferred
  to yeast. Generic H2A/A represents formal reducing equivalents, not a directly measured
  molecular donor. Several early Erg9 publications remain abstract-only; full truncation
  sequence and native membrane assembly are unresolved. Printed 100 micromolar Tris
  is retained rather than silently corrected. No intracellular terbinafine flux-control
  coefficient, universal assay behavior or organelle-contact mechanism is inferred.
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
native_verdict: evidence_limited
```
