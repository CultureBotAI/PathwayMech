# Scientific self-review of the evidence-limited Saccharomyces thiamine mechanism

- Review: 20261212T101113Z-thiamin-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:18Z
- Finished UTC: 2026-12-12T10:11:13Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

95 evidence-scoped edges preserve supported yeast thiamine reactions while removing a misassigned Pho3 catalyst. Complete THI13 chemistry, ADT conversion and the cytosolic TMP phosphatase remain unresolved; this is not a fully supported complete microbial graph.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-17 | data/pathways/thiamine-biosynthesis.yaml | maintained | thiamine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-17 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-17 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-17 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-17 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-17 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-17 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-17 | All ten original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch58/kgx | passed | True | gomodel:YeastPathways_PWY3O-17 | All 95 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-17 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-17.

Seven original SGD-to-UniProt mapping pairs remain unchanged. Direct Saccharomyces Thi20/Thi21, Thi4, Thi6 and Thi80 experiments are separated from reference S288c sequences and Candida homolog preparations. The direct Saccharomyces THI5 structural/complementation studies and Candida THI5 Fe(II)/oxygen mechanism do not constitute purified THI13 experiments. Protein localization, activity location and external phosphate salvage remain distinct.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-17.

Eight activity instances match six unique balanced Rhea reactions, covering 40 material roles. Whole Thi4 cysteine/dehydroalanine states replace detached residue states and the ionic diphosphate product is normalized. A separate six-role ADT-to-thiazole-phosphate aggregate balances formally but has no assigned enzyme. Three partial THI13-family roles retain no asserted coefficients or complete redox balance; the older complete Rhea THI5 equation is a quarantined comparison. Twelve exact shared intermediates define qualified model handoffs.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-17.

Complete inspected Thi20/Thi21 and Thi4 texts with selected original figures support the preparation-specific kinase assays and single-turnover Cys205 sulfur donation. Thi4 native-yeast labeling is separate from recombinant reconstitution. Thi6 genetic and coupled-assay evidence supports TMP synthesis; Candida THI6 does not cleave ADT in the reported assay. Pho3 abstracts establish periplasmic hydrolysis of external thiamin phosphates, not the cytosolic de novo phosphatase. The 2023 Candida THI5 text and eight original figures show Fe(II)/oxygen chemistry and alternative modified-protein products; those products are not transferred as a complete THI13 equation.

### Source and graph coverage

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-17.

All 95 baseline edges have dispositions. The unsupported Pho3-to-cytosolic-phosphatase enablement is removed and an experimentally grounded periplasmic Pho3 location is added, retaining 95 edges. All 152 native individual identities and 87 facts were read; 77 retained native fact edges replay against the exact selected model. Imported occurs-in assertions are identified as model inferences. The graph explicitly preserves three unresolved mechanistic gaps and is not counted as a fully supported complete microbial pathway.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-17.

Complete THI13 products, redox balance and preparation-specific mechanism remain unverified. The responsible ADT-conversion enzyme and component sequence remain unassigned. The presumed cytosolic de novo TMP phosphatase remains unknown; Pho3 supports a different periplasmic salvage context. The 2022 THI5 source is abstract-only, PMID1849514 is an abstract landing page rather than inspected scanned full text, and several supplements and original structural figures remain unread. Assembly, iron/magnesium occupancy and compartment-specific flux are not generalized from homolog annotations or assay additions.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-17.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### thi13-net-chemistry: THI13 complete net chemistry remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-thi13-net-chemistry.

THI13 roles are bounded similarity inferences. Genetic redundancy and direct THI5 homolog experiments do not establish complete THI13 products, oxygen/redox balance or coefficients. This is an evidence gap, not evidence that yeast lacks the overall biosynthetic capacity.

### adt-conversion: The ADT conversion has no assigned enzyme or verified component sequence

major / open / confirmed; issue key: thiamin-yeast-20261211-adt-conversion.

The native six-role ADT conversion is a formally balanced aggregate. Inspected Candida THI6 assays are negative for ADT cleavage and do not identify the Saccharomyces enzyme or sequence. This is an evidence gap, not evidence that yeast lacks the overall biosynthetic capacity.

### cytosolic-tmp-phosphatase: The presumed cytosolic TMP phosphatase remains unidentified

major / open / confirmed; issue key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase.

The native pathway presumes nonspecific cytosolic TMP dephosphorylation. Pho3 evidence supports periplasmic external-phosphate salvage and cannot identify the de novo cytosolic catalyst. This is an evidence gap, not evidence that yeast lacks the overall biosynthetic capacity.

## Recommended Actions And Acceptance Checks

### resolve-thi13-net-chemistry

Inspect direct THI13 biochemical and construct evidence and resolve the complete balanced reaction only if supported. Preserve the THI5 versus THI13 distinction and alternative protein-bound products.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

### resolve-adt-conversion

Find and inspect direct yeast ADT-conversion evidence, including exact enzyme identity, products and assay conditions; otherwise retain the explicit unassigned aggregate.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

### resolve-cytosolic-tmp-phosphatase

Inspect direct Saccharomyces de novo TMP-dephosphorylation evidence with compartment and catalyst identity. Add a verified assignment only when supported and keep external salvage separate.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835; PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202; PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514; PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294; PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534; RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eight activity instances match six unique balanced Rhea reactions, covering 40 material roles. Whole Thi4 cysteine/dehydroalanine states replace detached residue states and the ionic diphosphate product is normalized. A separate six-role ADT-to-thiazole-phosphate aggregate balances formally but has no assigned enzyme. Three partial THI13-family roles retain no asserted coefficients or complete redox balance; the older complete Rhea THI5 equation is a quarantined comparison. Twelve exact shared intermediates define qualified model handoffs. |
| identity | gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835; PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202; PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514; PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294; PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534; RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Seven original SGD-to-UniProt mapping pairs remain unchanged. Direct Saccharomyces Thi20/Thi21, Thi4, Thi6 and Thi80 experiments are separated from reference S288c sequences and Candida homolog preparations. The direct Saccharomyces THI5 structural/complementation studies and Candida THI5 Fe(II)/oxygen mechanism do not constitute purified THI13 experiments. Protein localization, activity location and external phosphate salvage remain distinct. |
| primary | gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835; PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202; PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514; PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294; PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534; RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete inspected Thi20/Thi21 and Thi4 texts with selected original figures support the preparation-specific kinase assays and single-turnover Cys205 sulfur donation. Thi4 native-yeast labeling is separate from recombinant reconstitution. Thi6 genetic and coupled-assay evidence supports TMP synthesis; Candida THI6 does not cleave ADT in the reported assay. Pho3 abstracts establish periplasmic hydrolysis of external thiamin phosphates, not the cytosolic de novo phosphatase. The 2023 Candida THI5 text and eight original figures show Fe(II)/oxygen chemistry and alternative modified-protein products; those products are not transferred as a complete THI13 equation. |
| boundaries | gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835; PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202; PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514; PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294; PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534; RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete THI13 products, redox balance and preparation-specific mechanism remain unverified. The responsible ADT-conversion enzyme and component sequence remain unassigned. The presumed cytosolic de novo TMP phosphatase remains unknown; Pho3 supports a different periplasmic salvage context. The 2022 THI5 source is abstract-only, PMID1849514 is an abstract landing page rather than inspected scanned full text, and several supplements and original structural figures remain unread. Assembly, iron/magnesium occupancy and compartment-specific flux are not generalized from homolog annotations or assay additions. |
| projection | data/pathways/thiamine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-17.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 95 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thiamin-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Complete THI13 products, redox balance and preparation-specific mechanism remain unverified. The responsible ADT-conversion enzyme and component sequence remain unassigned. The presumed cytosolic de novo TMP phosphatase remains unknown; Pho3 supports a different periplasmic salvage context. The 2022 THI5 source is abstract-only, PMID1849514 is an abstract landing page rather than inspected scanned full text, and several supplements and original structural figures remain unread. Assembly, iron/magnesium occupancy and compartment-specific flux are not generalized from homolog annotations or assay additions.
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
review_id: 20261212T101113Z-thiamin-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of the evidence-limited Saccharomyces thiamine mechanism
started_at: '2026-12-12T09:27:18Z'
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
verdict: needs_curation
scientific_review: true
summary: 95 evidence-scoped edges preserve supported yeast thiamine reactions while
  removing a misassigned Pho3 catalyst. Complete THI13 chemistry, ADT conversion and
  the cytosolic TMP phosphatase remain unresolved; this is not a fully supported complete
  microbial graph.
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
  - path: data/pathways/thiamine-biosynthesis.yaml
    sha256: 484f515df92fe7da25d3d66018fa6e765a0ee568995d7d5070aea2ba3eddfc74
    role: target
  - path: research/causal_graphs/2026-12-10/fifty-eighth-batch-authority-additions.json
    sha256: 9b8f905429cf6963f7589f5f046ee9cd0ef3a6c116f78563a5b0b7fab6a16e5e
    role: context
  - path: research/causal_graphs/2026-12-10/thiamin-yeast-sources.json
    sha256: 3f105ca294d23ddc328eee9b28f6638a5278ac85e70a3dc022ed490f1ced356e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-17
  path: data/pathways/thiamine-biosynthesis.yaml
  label: thiamine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-17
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
  - gomodel:YeastPathways_PWY3O-17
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
  - gomodel:YeastPathways_PWY3O-17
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
  - gomodel:YeastPathways_PWY3O-17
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
  - gomodel:YeastPathways_PWY3O-17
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
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All ten original mapping pairs preserved; all unrelated parsed export rows
    preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch58/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch58/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 95 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835;
    PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202;
    PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514;
    PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294;
    PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534;
    RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eight activity instances match six unique balanced Rhea reactions, covering
    40 material roles. Whole Thi4 cysteine/dehydroalanine states replace detached
    residue states and the ionic diphosphate product is normalized. A separate six-role
    ADT-to-thiazole-phosphate aggregate balances formally but has no assigned enzyme.
    Three partial THI13-family roles retain no asserted coefficients or complete redox
    balance; the older complete Rhea THI5 equation is a quarantined comparison. Twelve
    exact shared intermediates define qualified model handoffs.
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835;
    PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202;
    PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514;
    PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294;
    PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534;
    RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Seven original SGD-to-UniProt mapping pairs remain unchanged. Direct Saccharomyces
    Thi20/Thi21, Thi4, Thi6 and Thi80 experiments are separated from reference S288c
    sequences and Candida homolog preparations. The direct Saccharomyces THI5 structural/complementation
    studies and Candida THI5 Fe(II)/oxygen mechanism do not constitute purified THI13
    experiments. Protein localization, activity location and external phosphate salvage
    remain distinct.
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835;
    PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202;
    PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514;
    PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294;
    PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534;
    RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete inspected Thi20/Thi21 and Thi4 texts with selected original figures
    support the preparation-specific kinase assays and single-turnover Cys205 sulfur
    donation. Thi4 native-yeast labeling is separate from recombinant reconstitution.
    Thi6 genetic and coupled-assay evidence supports TMP synthesis; Candida THI6 does
    not cleave ADT in the reported assay. Pho3 abstracts establish periplasmic hydrolysis
    of external thiamin phosphates, not the cytosolic de novo phosphatase. The 2023
    Candida THI5 text and eight original figures show Fe(II)/oxygen chemistry and
    alternative modified-protein products; those products are not transferred as a
    complete THI13 equation.
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835;
    PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202;
    PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514;
    PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294;
    PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534;
    RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete THI13 products, redox balance and preparation-specific mechanism
    remain unverified. The responsible ADT-conversion enzyme and component sequence
    remain unassigned. The presumed cytosolic de novo TMP phosphatase remains unknown;
    Pho3 supports a different periplasmic salvage context. The 2022 THI5 source is
    abstract-only, PMID1849514 is an abstract landing page rather than inspected scanned
    full text, and several supplements and original structural figures remain unread.
    Assembly, iron/magnesium occupancy and compartment-specific flux are not generalized
    from homolog annotations or assay additions.
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/thiamine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-17.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 95 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thiamin-yeast-sources.json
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
  summary: Seven original SGD-to-UniProt mapping pairs remain unchanged. Direct Saccharomyces
    Thi20/Thi21, Thi4, Thi6 and Thi80 experiments are separated from reference S288c
    sequences and Candida homolog preparations. The direct Saccharomyces THI5 structural/complementation
    studies and Candida THI5 Fe(II)/oxygen mechanism do not constitute purified THI13
    experiments. Protein localization, activity location and external phosphate salvage
    remain distinct.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Eight activity instances match six unique balanced Rhea reactions, covering
    40 material roles. Whole Thi4 cysteine/dehydroalanine states replace detached
    residue states and the ionic diphosphate product is normalized. A separate six-role
    ADT-to-thiazole-phosphate aggregate balances formally but has no assigned enzyme.
    Three partial THI13-family roles retain no asserted coefficients or complete redox
    balance; the older complete Rhea THI5 equation is a quarantined comparison. Twelve
    exact shared intermediates define qualified model handoffs.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete inspected Thi20/Thi21 and Thi4 texts with selected original figures
    support the preparation-specific kinase assays and single-turnover Cys205 sulfur
    donation. Thi4 native-yeast labeling is separate from recombinant reconstitution.
    Thi6 genetic and coupled-assay evidence supports TMP synthesis; Candida THI6 does
    not cleave ADT in the reported assay. Pho3 abstracts establish periplasmic hydrolysis
    of external thiamin phosphates, not the cytosolic de novo phosphatase. The 2023
    Candida THI5 text and eight original figures show Fe(II)/oxygen chemistry and
    alternative modified-protein products; those products are not transferred as a
    complete THI13 equation.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 95 baseline edges have dispositions. The unsupported Pho3-to-cytosolic-phosphatase
    enablement is removed and an experimentally grounded periplasmic Pho3 location
    is added, retaining 95 edges. All 152 native individual identities and 87 facts
    were read; 77 retained native fact edges replay against the exact selected model.
    Imported occurs-in assertions are identified as model inferences. The graph explicitly
    preserves three unresolved mechanistic gaps and is not counted as a fully supported
    complete microbial pathway.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Seven original SGD-to-UniProt mapping pairs remain unchanged. Direct Saccharomyces
      Thi20/Thi21, Thi4, Thi6 and Thi80 experiments are separated from reference S288c
      sequences and Candida homolog preparations. The direct Saccharomyces THI5 structural/complementation
      studies and Candida THI5 Fe(II)/oxygen mechanism do not constitute purified
      THI13 experiments. Protein localization, activity location and external phosphate
      salvage remain distinct.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Eight activity instances match six unique balanced Rhea reactions, covering
      40 material roles. Whole Thi4 cysteine/dehydroalanine states replace detached
      residue states and the ionic diphosphate product is normalized. A separate six-role
      ADT-to-thiazole-phosphate aggregate balances formally but has no assigned enzyme.
      Three partial THI13-family roles retain no asserted coefficients or complete
      redox balance; the older complete Rhea THI5 equation is a quarantined comparison.
      Twelve exact shared intermediates define qualified model handoffs.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 95 baseline edges have dispositions. The unsupported Pho3-to-cytosolic-phosphatase
      enablement is removed and an experimentally grounded periplasmic Pho3 location
      is added, retaining 95 edges. All 152 native individual identities and 87 facts
      were read; 77 retained native fact edges replay against the exact selected model.
      Imported occurs-in assertions are identified as model inferences. The graph
      explicitly preserves three unresolved mechanistic gaps and is not counted as
      a fully supported complete microbial pathway.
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
  - gomodel:YeastPathways_PWY3O-17
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Complete THI13 products, redox balance and preparation-specific mechanism
    remain unverified. The responsible ADT-conversion enzyme and component sequence
    remain unassigned. The presumed cytosolic de novo TMP phosphatase remains unknown;
    Pho3 supports a different periplasmic salvage context. The 2022 THI5 source is
    abstract-only, PMID1849514 is an abstract landing page rather than inspected scanned
    full text, and several supplements and original structural figures remain unread.
    Assembly, iron/magnesium occupancy and compartment-specific flux are not generalized
    from homolog annotations or assay additions.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - projection
findings:
- finding_id: thi13-net-chemistry
  issue_key: thiamin-yeast-20261211-thi13-net-chemistry
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: THI13 complete net chemistry remains unresolved
  description: THI13 roles are bounded similarity inferences. Genetic redundancy and
    direct THI5 homolog experiments do not establish complete THI13 products, oxygen/redox
    balance or coefficients. This is an evidence gap, not evidence that yeast lacks
    the overall biosynthetic capacity.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Formal reaction balance or homolog evidence cannot complete
    the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
- finding_id: adt-conversion
  issue_key: thiamin-yeast-20261211-adt-conversion
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The ADT conversion has no assigned enzyme or verified component sequence
  description: The native six-role ADT conversion is a formally balanced aggregate.
    Inspected Candida THI6 assays are negative for ADT cleavage and do not identify
    the Saccharomyces enzyme or sequence. This is an evidence gap, not evidence that
    yeast lacks the overall biosynthetic capacity.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Formal reaction balance or homolog evidence cannot complete
    the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
- finding_id: cytosolic-tmp-phosphatase
  issue_key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The presumed cytosolic TMP phosphatase remains unidentified
  description: The native pathway presumes nonspecific cytosolic TMP dephosphorylation.
    Pho3 evidence supports periplasmic external-phosphate salvage and cannot identify
    the de novo cytosolic catalyst. This is an evidence gap, not evidence that yeast
    lacks the overall biosynthetic capacity.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Formal reaction balance or homolog evidence cannot complete
    the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
actions:
- action_id: resolve-thi13-net-chemistry
  description: Inspect direct THI13 biochemical and construct evidence and resolve
    the complete balanced reaction only if supported. Preserve the THI5 versus THI13
    distinction and alternative protein-bound products.
  finding_ids:
  - thi13-net-chemistry
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
- action_id: resolve-adt-conversion
  description: Find and inspect direct yeast ADT-conversion evidence, including exact
    enzyme identity, products and assay conditions; otherwise retain the explicit
    unassigned aggregate.
  finding_ids:
  - adt-conversion
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
- action_id: resolve-cytosolic-tmp-phosphatase
  description: Inspect direct Saccharomyces de novo TMP-dephosphorylation evidence
    with compartment and catalyst identity. Add a verified assignment only when supported
    and keep external salvage separate.
  finding_ids:
  - cytosolic-tmp-phosphatase
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
limitations:
- Agent self-review, not independent or human approval.
- Complete THI13 products, redox balance and preparation-specific mechanism remain
  unverified. The responsible ADT-conversion enzyme and component sequence remain
  unassigned. The presumed cytosolic de novo TMP phosphatase remains unknown; Pho3
  supports a different periplasmic salvage context. The 2022 THI5 source is abstract-only,
  PMID1849514 is an abstract landing page rather than inspected scanned full text,
  and several supplements and original structural figures remain unread. Assembly,
  iron/magnesium occupancy and compartment-specific flux are not generalized from
  homolog annotations or assay additions.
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
native_verdict: evidence_limited
```
