# PathBank:SMP0002091 acetol route: qualified enzymes, assemblies and molecular states

- Review: 20261210T131530Z-acetol-pathbank-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T12:35:50Z
- Finished UTC: 2026-12-10T13:15:30Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two-reaction acetol branch has complete balanced material flow, qualified purified/extract enzyme evidence and condition-specific GldA assembly observations. The S-diol assignment remains database evidence, separate from non-enantioselective product identification and engineered R-diol production.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 800642040ca8e9de0be44665f4848e6d87fb9ec3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002091 | data/pathways/methylglyoxal-degradation-iii-escherichia-coli.yaml | maintained | Methylglyoxal Degradation III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002091 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002091 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002091 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002091 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002091 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002091 | ========== 8252 passed, 3 skipped, 12 warnings in 2946.55s (0:49:06) =========== |
| just lint | passed | True | PathBank:SMP0002091 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002091 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002091 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch5/kgx | passed | True | PathBank:SMP0002091 | All 22 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002091 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact source branch and experimental proteins

identity: supported. Targets: PathBank:SMP0002091.

The exact native pathway boundary and reference identities are preserved; tagged, untagged and historically extended preparations remain qualified.

### Balanced molecular states and handoff

graph: supported. Targets: PathBank:SMP0002091.

The selected forward equations, material coefficients, membership and shared acetol are supported by exact native chemistry. Formal charge and conjugate-base projection are independently checked.

### Enzyme activity, metals and assembly

evidence: supported. Targets: PathBank:SMP0002091.

Primary preparations support methylglyoxal-to-acetol and acetol-to-diol activity. Measured tetramer/octamer conditions and observed zinc binding are distinct from universal requirements or modeled NAD binding.

### Complete two-step source coverage with stereochemical limit

graph: supported. Targets: PathBank:SMP0002091.

Both reactions are represented. Primary product detection does not independently establish S stereochemistry; the S assignment remains curated database evidence. Parallel AKRs are acknowledged rather than claimed absent.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002091.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| chemistry | MetaCyc:PWY-5453; PathBank:SMP0002091; RHEA:27988; RHEA:28668; Original native XML/BioPAX pathway, reaction/control/component projections and native Rhea142 closure; independent ChEBI255 molecular states and conjugate-base restrictions | supports | Both source reactions and all10 material coefficients balance. Native NADP+/NAD+ have charge+1; selected anions have explicit conjugate-base links. The source eight-subunit assertion is retained without imposing an invariant assembly count. Diagram-only transport is not inferred as a physiological pathway step. |
| gpr | PMID:16077126; DOI:10.1128/JB.187.16.5782-5789.2005; Original PMC Methods/Results, Tables1-3 and original Figures3/5 | supports | Untagged MG1655 YghZ in BL21(DE3) produces acetol from methylglyoxal/NADPH; purified AKRs do not produce detectable diol. Alternative AKRs and conditional CK281 whole/crude-extract observations do not establish unique Gpr necessity or purified Gpr-GldA reconstitution. |
| glda | PMID:10049880; PMID:18179582; DOI:10.1111/j.1574-6968.2007.01032.x; Altaras1999 derived full primary Methods/Results/Discussion and Tables1-6; Subedi2008 original LBNL Wiley PDF complete Methods/Results/Discussion and original pp.182-184 | supports | AG1 pNEA10 extracts reduce acetol; purified Table5 enzyme is Klebsiella. His-tagged pET21b GldA reduces hydroxyacetone with NADH and identifies diol without enantiomer assignment. Both historical primer starts match extended GldA; complete constructs/final termini remain unverified. |
| assembly | PMID:30839292; PMID:38483875; Zhang2019 original PMC Methods/Results3.1-3.6 and original Figures1/3; Park2024 original PDF Methods/assembly Results and Figures1-3, S1 caption only | supports | Zhang preparation is tetrameric in5% glycerol and resolves Zn/glycerol; NAD is modeled. Park reported N-terminal His6 GldA is octameric in crystal/HEPES size exclusion. Simulations do not prove octamerization is necessary for acetol reduction. |
| identity | UniProtKB:Q46851; UniProtKB:P0A9S5; NCBIProtein:AAC43051.1; Original retained full UniProt entries and GenPept translation; primary primer starts directly compared | supports | Historical GldA has a13-residue N-terminal extension relative to current367-residue protein, with UniProt erroneous-initiation caution. The historical X does not establish an experimental mutation. Reference protein identity is distinct from tested tagged or extended preparations. |
| projection | data/pathways/methylglyoxal-degradation-iii-escherichia-coli.yaml; pages/records/PathBank_SMP0002091.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 22 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ecoli-methylglyoxal-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The older direct GldA stereochemical studies were not all accessible as full texts.
- The two-reaction source branch is retained; other Ko2005 AKR alternatives are not claimed absent.
- Original Altaras1999 figures and Park2024 S1 image were not inspected.
- Historical GldA construct sequences and final termini were not independently verified.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four methylglyoxal records were held unchanged during the required full suite. No authority inputs changed in this batch.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T131530Z-acetol-pathbank-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'PathBank:SMP0002091 acetol route: qualified enzymes, assemblies and molecular
  states'
started_at: '2026-12-10T12:35:50Z'
finished_at: '2026-12-10T13:15:30Z'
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
summary: The two-reaction acetol branch has complete balanced material flow, qualified
  purified/extract enzyme evidence and condition-specific GldA assembly observations.
  The S-diol assignment remains database evidence, separate from non-enantioselective
  product identification and engineered R-diol production.
source:
  git_revision: 800642040ca8e9de0be44665f4848e6d87fb9ec3
  state: working_tree
  inputs:
  - path: data/pathways/methylglyoxal-degradation-iii-escherichia-coli.yaml
    sha256: ecdd6fba09b8eb38f8d763dd15236d2409cee53428db36b7827c073b5e556f10
    role: target
targets:
- target_id: PathBank:SMP0002091
  path: data/pathways/methylglyoxal-degradation-iii-escherichia-coli.yaml
  kind: maintained
  label: Methylglyoxal Degradation III
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylglyoxal-degradation-iii-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002091
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002091
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002091
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002091
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002091
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002091
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2946.55s (0:49:06) ===========
  target_ids:
  - PathBank:SMP0002091
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002091
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002091
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - PathBank:SMP0002091
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch5/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch5/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 22 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002091
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002091
evidence:
- evidence_id: chemistry
  kind: database
  reference: MetaCyc:PWY-5453; PathBank:SMP0002091; RHEA:27988; RHEA:28668
  locator: Original native XML/BioPAX pathway, reaction/control/component projections
    and native Rhea142 closure; independent ChEBI255 molecular states and conjugate-base
    restrictions
  summary: Both source reactions and all10 material coefficients balance. Native NADP+/NAD+
    have charge+1; selected anions have explicit conjugate-base links. The source
    eight-subunit assertion is retained without imposing an invariant assembly count.
    Diagram-only transport is not inferred as a physiological pathway step.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: gpr
  kind: primary_source
  reference: PMID:16077126; DOI:10.1128/JB.187.16.5782-5789.2005
  locator: Original PMC Methods/Results, Tables1-3 and original Figures3/5
  summary: Untagged MG1655 YghZ in BL21(DE3) produces acetol from methylglyoxal/NADPH;
    purified AKRs do not produce detectable diol. Alternative AKRs and conditional
    CK281 whole/crude-extract observations do not establish unique Gpr necessity or
    purified Gpr-GldA reconstitution.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: glda
  kind: primary_source
  reference: PMID:10049880; PMID:18179582; DOI:10.1111/j.1574-6968.2007.01032.x
  locator: Altaras1999 derived full primary Methods/Results/Discussion and Tables1-6;
    Subedi2008 original LBNL Wiley PDF complete Methods/Results/Discussion and original
    pp.182-184
  summary: AG1 pNEA10 extracts reduce acetol; purified Table5 enzyme is Klebsiella.
    His-tagged pET21b GldA reduces hydroxyacetone with NADH and identifies diol without
    enantiomer assignment. Both historical primer starts match extended GldA; complete
    constructs/final termini remain unverified.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: assembly
  kind: primary_source
  reference: PMID:30839292; PMID:38483875
  locator: Zhang2019 original PMC Methods/Results3.1-3.6 and original Figures1/3;
    Park2024 original PDF Methods/assembly Results and Figures1-3, S1 caption only
  summary: Zhang preparation is tetrameric in5% glycerol and resolves Zn/glycerol;
    NAD is modeled. Park reported N-terminal His6 GldA is octameric in crystal/HEPES
    size exclusion. Simulations do not prove octamerization is necessary for acetol
    reduction.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:Q46851; UniProtKB:P0A9S5; NCBIProtein:AAC43051.1
  locator: Original retained full UniProt entries and GenPept translation; primary
    primer starts directly compared
  summary: Historical GldA has a13-residue N-terminal extension relative to current367-residue
    protein, with UniProt erroneous-initiation caution. The historical X does not
    establish an experimental mutation. Reference protein identity is distinct from
    tested tagged or extended preparations.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/methylglyoxal-degradation-iii-escherichia-coli.yaml; pages/records/PathBank_SMP0002091.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 22 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ecoli-methylglyoxal-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact source branch and experimental proteins
  summary: The exact native pathway boundary and reference identities are preserved;
    tagged, untagged and historically extended preparations remain qualified.
  evidence_ids:
  - chemistry
  - gpr
  - glda
  - assembly
  - identity
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli source branch; MG1655-derived proteins in BL21(DE3), AG1 extracts,
      CK281 derivatives and separately tagged/untagged assembly preparations.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - gpr
    - glda
    - assembly
    - identity
  - name: source_object
    value: PathBank:SMP0002091 and matched native two-step acetol chemistry.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - gpr
    - glda
    - assembly
    - identity
  - name: component_role
    value: Substrates/products, Gpr and GldA enzyme activity, bound zinc, conditional
      GldA assembly and chemical handoff.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - gpr
    - glda
    - assembly
    - identity
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
    - gpr
    - glda
    - assembly
    - identity
  target_ids:
  - PathBank:SMP0002091
- assessment_id: material
  area: graph
  topic: Balanced molecular states and handoff
  summary: The selected forward equations, material coefficients, membership and shared
    acetol are supported by exact native chemistry. Formal charge and conjugate-base
    projection are independently checked.
  evidence_ids:
  - chemistry
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli source branch; MG1655-derived proteins in BL21(DE3), AG1 extracts,
      CK281 derivatives and separately tagged/untagged assembly preparations.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: source_object
    value: PathBank:SMP0002091 and matched native two-step acetol chemistry.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: component_role
    value: Substrates/products, Gpr and GldA enzyme activity, bound zinc, conditional
      GldA assembly and chemical handoff.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
  target_ids:
  - PathBank:SMP0002091
- assessment_id: causality
  area: evidence
  topic: Enzyme activity, metals and assembly
  summary: Primary preparations support methylglyoxal-to-acetol and acetol-to-diol
    activity. Measured tetramer/octamer conditions and observed zinc binding are distinct
    from universal requirements or modeled NAD binding.
  evidence_ids:
  - gpr
  - glda
  - assembly
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli source branch; MG1655-derived proteins in BL21(DE3), AG1 extracts,
      CK281 derivatives and separately tagged/untagged assembly preparations.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - gpr
    - glda
    - assembly
  - name: source_object
    value: PathBank:SMP0002091 and matched native two-step acetol chemistry.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - gpr
    - glda
    - assembly
  - name: component_role
    value: Substrates/products, Gpr and GldA enzyme activity, bound zinc, conditional
      GldA assembly and chemical handoff.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - gpr
    - glda
    - assembly
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - gpr
    - glda
    - assembly
  target_ids:
  - PathBank:SMP0002091
- assessment_id: coverage
  area: graph
  topic: Complete two-step source coverage with stereochemical limit
  summary: Both reactions are represented. Primary product detection does not independently
    establish S stereochemistry; the S assignment remains curated database evidence.
    Parallel AKRs are acknowledged rather than claimed absent.
  evidence_ids:
  - chemistry
  - gpr
  - glda
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli source branch; MG1655-derived proteins in BL21(DE3), AG1 extracts,
      CK281 derivatives and separately tagged/untagged assembly preparations.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - gpr
    - glda
  - name: source_object
    value: PathBank:SMP0002091 and matched native two-step acetol chemistry.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - gpr
    - glda
  - name: component_role
    value: Substrates/products, Gpr and GldA enzyme activity, bound zinc, conditional
      GldA assembly and chemical handoff.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - gpr
    - glda
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
    - gpr
    - glda
  target_ids:
  - PathBank:SMP0002091
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002091
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The older direct GldA stereochemical studies were not all accessible as full texts.
- The two-reaction source branch is retained; other Ko2005 AKR alternatives are not
  claimed absent.
- Original Altaras1999 figures and Park2024 S1 image were not inspected.
- Historical GldA construct sequences and final termini were not independently verified.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All four methylglyoxal records were held unchanged during the required full suite.
  No authority inputs changed in this batch.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
