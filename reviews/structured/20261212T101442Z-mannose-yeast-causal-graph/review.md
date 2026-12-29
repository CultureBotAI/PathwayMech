# Scientific self-review of Saccharomyces cerevisiae mannose degradation

- Review: 20261212T101442Z-mannose-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:49Z
- Finished UTC: 2026-12-12T10:14:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

34 edges have independently balanced chemistry, primary glucokinase and Pmi40 support, and distinct transcription evidence. Direct historical Hxk1/Hxk2 mannose assays remain unrecovered; these branches are not counted as fully supported mechanisms.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1743 | data/pathways/mannose-degradation.yaml | maintained | mannose degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1743 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1743 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1743 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1743 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1743 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1743 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1743 | All six original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch64/kgx | passed | True | gomodel:YeastPathways_PWY3O-1743 | All 34 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1743 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Four original SGD-UniProt mappings remain. Reviewed S288c identities are distinct from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant and revertant backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation and internal peptide evidence support its gene identity but do not sequence-match every historical preparation.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Four activities and seventeen material roles independently balance. Three alternative ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-) into Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate is anomer-unspecified rather than claiming exclusive beta-anomer specificity. Branches do not imply equal simultaneous cellular flux.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The complete 1985 biochemical article was inspected through an author-hosted web extraction. Partially purified native glucokinase phosphorylates mannose in a coupled isomerase/dehydrogenase assay with ATP-omission blanks; GLK1 cloning evidence is separately scoped. HXK1/HXK2 genetic abstracts identify their isozymes but do not directly assay mannose. The full transcription paper shows strong HXK2, weak HXK1 and undetected GLK1 transcript in mannose-grown DBY1315, without proving protein absence or catalytic flux. Pmi40 gene-function and zinc-dependence abstracts distinguish catalytic zinc from inhibition by added zinc.

### Source and graph coverage

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-1743.

All thirty-one original edges, twenty-nine native GO-CAM facts and four protein mappings remain, with three material handoffs added. The imported Hxk1/Hxk2 substrate assignments have native curated and published background support, but their direct historical mannose kinetic Methods were not recovered. These two branches retain a specific evidence finding rather than a fully supported graph verdict.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-1743.

Original Hxk1/Hxk2 mannose kinetic experiments remain unresolved. An Elsevier response for PMID332086 contains citation metadata only, and a returned PMID17248750 source is a CAPTCHA page; neither is treated as full text. Original glucokinase figure pixels were not obtained; several gene-function and metal studies are abstract-only. Transcription does not quantify pathway flux; Pmi40 transcript induction does not establish increased enzyme activity. Exact kinase assemblies and native metal occupancy remain unverified.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### hexokinase-mannose-assays: Direct Hxk1 and Hxk2 mannose assays remain uninspected

major / open / confirmed; issue key: mannose-yeast-20261212-hexokinase-mannose.

The imported kinase branches and transcription-paper background assign mannose phosphorylation to both isozymes. The inspected genetic abstract tests glucose/fructose phenotypes. The historical kinetic publication was retrieved only as metadata, so exact mannose substrate/product assays, controls and preparation identities have not been assessed. This is an evidence-access gap, not evidence of inactivity.

## Recommended Actions And Acceptance Checks

### inspect-hexokinase-mannose-assays

Recover and inspect the original Hxk1/Hxk2 mannose kinetic experiments or another exact primary characterization. Refine the retained alternatives only to the extent supported by enzyme identity, substrate/product measurements and controls.

- Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate, controls and experimental conditions.
- Update through native curation/history, regenerate projections, pass required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four activities and seventeen material roles independently balance. Three alternative ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-) into Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate is anomer-unspecified rather than claiming exclusive beta-anomer specificity. Branches do not imply equal simultaneous cellular flux. |
| identity | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four original SGD-UniProt mappings remain. Reviewed S288c identities are distinct from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant and revertant backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation and internal peptide evidence support its gene identity but do not sequence-match every historical preparation. |
| primary | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete 1985 biochemical article was inspected through an author-hosted web extraction. Partially purified native glucokinase phosphorylates mannose in a coupled isomerase/dehydrogenase assay with ATP-omission blanks; GLK1 cloning evidence is separately scoped. HXK1/HXK2 genetic abstracts identify their isozymes but do not directly assay mannose. The full transcription paper shows strong HXK2, weak HXK1 and undetected GLK1 transcript in mannose-grown DBY1315, without proving protein absence or catalytic flux. Pmi40 gene-function and zinc-dependence abstracts distinguish catalytic zinc from inhibition by added zinc. |
| boundaries | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Original Hxk1/Hxk2 mannose kinetic experiments remain unresolved. An Elsevier response for PMID332086 contains citation metadata only, and a returned PMID17248750 source is a CAPTCHA page; neither is treated as full text. Original glucokinase figure pixels were not obtained; several gene-function and metal studies are abstract-only. Transcription does not quantify pathway flux; Pmi40 transcript induction does not establish increased enzyme activity. Exact kinase assemblies and native metal occupancy remain unverified. |
| projection | data/pathways/mannose-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-1743.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 34 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mannose-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Original Hxk1/Hxk2 mannose kinetic experiments remain unresolved. An Elsevier response for PMID332086 contains citation metadata only, and a returned PMID17248750 source is a CAPTCHA page; neither is treated as full text. Original glucokinase figure pixels were not obtained; several gene-function and metal studies are abstract-only. Transcription does not quantify pathway flux; Pmi40 transcript induction does not establish increased enzyme activity. Exact kinase assemblies and native metal occupancy remain unverified.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 54 edges include 27 material roles and four chemical handoffs. Six modeled activities balance independently with explicit ionic forms. All six protein mappings and all 45 native GO-CAM facts remain. Direct recombinant Gre3 and Xyl2 evidence is distinguished from conditional engineered utilization, native glucokinase coupled assays, historical kinase abstracts and transcription experiments. Original Hxk1/Hxk2 mannose kinetic Methods remain a needs-curation finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101442Z-mannose-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae mannose degradation
started_at: '2026-12-12T09:27:49Z'
finished_at: '2026-12-12T10:14:42Z'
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
summary: 34 edges have independently balanced chemistry, primary glucokinase and Pmi40
  support, and distinct transcription evidence. Direct historical Hxk1/Hxk2 mannose
  assays remain unrecovered; these branches are not counted as fully supported mechanisms.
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
  - path: data/pathways/mannose-degradation.yaml
    sha256: 7efde41f373f5e3a4f10a2867e226f8f89f05e4986760e7bd7f97e50991a3b3a
    role: target
  - path: research/causal_graphs/2026-12-10/mannose-yeast-sources.json
    sha256: ee96b8fae003459751b2e2bb2a5b7d4c2a81ca339a44f435e2d749f47c4648de
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-fourth-batch-authority-additions.json
    sha256: 2acfb45e7d4ca4ba0af62daa0d92f040a36c5c1d8f43713d47b8eba858b3df46
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-1743
  path: data/pathways/mannose-degradation.yaml
  label: mannose degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-1743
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
  - gomodel:YeastPathways_PWY3O-1743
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
  - gomodel:YeastPathways_PWY3O-1743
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
  - gomodel:YeastPathways_PWY3O-1743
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
  - gomodel:YeastPathways_PWY3O-1743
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
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All six original mapping pairs preserved; all unrelated parsed export rows
    preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch64/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch64/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 34 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709;
    UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139;
    PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four activities and seventeen material roles independently balance. Three
    alternative ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-)
    into Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate
    is anomer-unspecified rather than claiming exclusive beta-anomer specificity.
    Branches do not imply equal simultaneous cellular flux.
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709;
    UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139;
    PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four original SGD-UniProt mappings remain. Reviewed S288c identities are
    distinct from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant
    and revertant backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation
    and internal peptide evidence support its gene identity but do not sequence-match
    every historical preparation.
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709;
    UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139;
    PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete 1985 biochemical article was inspected through an author-hosted
    web extraction. Partially purified native glucokinase phosphorylates mannose in
    a coupled isomerase/dehydrogenase assay with ATP-omission blanks; GLK1 cloning
    evidence is separately scoped. HXK1/HXK2 genetic abstracts identify their isozymes
    but do not directly assay mannose. The full transcription paper shows strong HXK2,
    weak HXK1 and undetected GLK1 transcript in mannose-grown DBY1315, without proving
    protein absence or catalytic flux. Pmi40 gene-function and zinc-dependence abstracts
    distinguish catalytic zinc from inhibition by added zinc.
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709;
    UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139;
    PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Original Hxk1/Hxk2 mannose kinetic experiments remain unresolved. An Elsevier
    response for PMID332086 contains citation metadata only, and a returned PMID17248750
    source is a CAPTCHA page; neither is treated as full text. Original glucokinase
    figure pixels were not obtained; several gene-function and metal studies are abstract-only.
    Transcription does not quantify pathway flux; Pmi40 transcript induction does
    not establish increased enzyme activity. Exact kinase assemblies and native metal
    occupancy remain unverified.
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mannose-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-1743.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 34 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mannose-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:14:42Z'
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
  summary: Four original SGD-UniProt mappings remain. Reviewed S288c identities are
    distinct from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant
    and revertant backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation
    and internal peptide evidence support its gene identity but do not sequence-match
    every historical preparation.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four activities and seventeen material roles independently balance. Three
    alternative ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-)
    into Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate
    is anomer-unspecified rather than claiming exclusive beta-anomer specificity.
    Branches do not imply equal simultaneous cellular flux.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The complete 1985 biochemical article was inspected through an author-hosted
    web extraction. Partially purified native glucokinase phosphorylates mannose in
    a coupled isomerase/dehydrogenase assay with ATP-omission blanks; GLK1 cloning
    evidence is separately scoped. HXK1/HXK2 genetic abstracts identify their isozymes
    but do not directly assay mannose. The full transcription paper shows strong HXK2,
    weak HXK1 and undetected GLK1 transcript in mannose-grown DBY1315, without proving
    protein absence or catalytic flux. Pmi40 gene-function and zinc-dependence abstracts
    distinguish catalytic zinc from inhibition by added zinc.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All thirty-one original edges, twenty-nine native GO-CAM facts and four
    protein mappings remain, with three material handoffs added. The imported Hxk1/Hxk2
    substrate assignments have native curated and published background support, but
    their direct historical mannose kinetic Methods were not recovered. These two
    branches retain a specific evidence finding rather than a fully supported graph
    verdict.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Four original SGD-UniProt mappings remain. Reviewed S288c identities are
      distinct from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant
      and revertant backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation
      and internal peptide evidence support its gene identity but do not sequence-match
      every historical preparation.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four activities and seventeen material roles independently balance. Three
      alternative ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-)
      into Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate
      is anomer-unspecified rather than claiming exclusive beta-anomer specificity.
      Branches do not imply equal simultaneous cellular flux.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All thirty-one original edges, twenty-nine native GO-CAM facts and four
      protein mappings remain, with three material handoffs added. The imported Hxk1/Hxk2
      substrate assignments have native curated and published background support,
      but their direct historical mannose kinetic Methods were not recovered. These
      two branches retain a specific evidence finding rather than a fully supported
      graph verdict.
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
  - gomodel:YeastPathways_PWY3O-1743
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Original Hxk1/Hxk2 mannose kinetic experiments remain unresolved. An Elsevier
    response for PMID332086 contains citation metadata only, and a returned PMID17248750
    source is a CAPTCHA page; neither is treated as full text. Original glucokinase
    figure pixels were not obtained; several gene-function and metal studies are abstract-only.
    Transcription does not quantify pathway flux; Pmi40 transcript induction does
    not establish increased enzyme activity. Exact kinase assemblies and native metal
    occupancy remain unverified.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - projection
findings:
- finding_id: hexokinase-mannose-assays
  issue_key: mannose-yeast-20261212-hexokinase-mannose
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Direct Hxk1 and Hxk2 mannose assays remain uninspected
  description: The imported kinase branches and transcription-paper background assign
    mannose phosphorylation to both isozymes. The inspected genetic abstract tests
    glucose/fructose phenotypes. The historical kinetic publication was retrieved
    only as metadata, so exact mannose substrate/product assays, controls and preparation
    identities have not been assessed. This is an evidence-access gap, not evidence
    of inactivity.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Gene identity, balanced chemistry and transcript abundance
    cannot substitute for directly inspected substrate-specific enzymology.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
actions:
- action_id: inspect-hexokinase-mannose-assays
  description: Recover and inspect the original Hxk1/Hxk2 mannose kinetic experiments
    or another exact primary characterization. Refine the retained alternatives only
    to the extent supported by enzyme identity, substrate/product measurements and
    controls.
  finding_ids:
  - hexokinase-mannose-assays
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate,
    controls and experimental conditions.
  - Update through native curation/history, regenerate projections, pass required
    checks and save a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- Original Hxk1/Hxk2 mannose kinetic experiments remain unresolved. An Elsevier response
  for PMID332086 contains citation metadata only, and a returned PMID17248750 source
  is a CAPTCHA page; neither is treated as full text. Original glucokinase figure
  pixels were not obtained; several gene-function and metal studies are abstract-only.
  Transcription does not quantify pathway flux; Pmi40 transcript induction does not
  establish increased enzyme activity. Exact kinase assemblies and native metal occupancy
  remain unverified.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 54 edges include 27
  material roles and four chemical handoffs. Six modeled activities balance independently
  with explicit ionic forms. All six protein mappings and all 45 native GO-CAM facts
  remain. Direct recombinant Gre3 and Xyl2 evidence is distinguished from conditional
  engineered utilization, native glucokinase coupled assays, historical kinase abstracts
  and transcription experiments. Original Hxk1/Hxk2 mannose kinetic Methods remain
  a needs-curation finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
