# Scientific self-review of bacterial pseudouridine degradation

- Review: 20261211T192008Z-pseudouridine-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T18:20:07Z
- Finished UTC: 2026-12-11T19:20:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Eighteen edges preserve pseudouridine phosphorylation and PsiMP cleavage with independently balanced chemistry. Updated primary evidence distinguishes K12 PsuG reverse kinetics and Mn structures from strain B/BL21 PsuK constructs, and explicitly grades the older attributed Fe/Co comparison.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 69ab312e2c2e3a7540b92a760a5780adc25d6d03.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6019 | data/pathways/pseudouridine-degradation.yaml | maintained | pseudouridine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6019 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6019 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6019 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6019 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6019 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6019 | ========== 8251 passed, 3 skipped, 12 warnings in 3557.16s (0:59:17) =========== |
| just lint | passed | True | MetaCyc:PWY-6019 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6019 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6019 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch42/kgx | passed | True | MetaCyc:PWY-6019 | All 18 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6019 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6019.

K12 reference identity remains separate from BL21 genomic A0A140N873 and strain B WP_001208132.1 kinase preparations. Six reference-organism assay qualifiers are removed. K12 yeiN in pTHT has an N-terminal His6/TEV site, with cleavage not described; kinase structural and activity tags are explicitly distinguished.

### Balanced chemistry and selected direction

graph: supported. Targets: MetaCyc:PWY-6019.

All nine material roles match the two selected Rhea directions and balance against independent ChEBI formulas and charges. PsiMP is the precise product-to-substrate handoff. Source ordering does not establish enzyme association or measured cellular flux.

### Preparation-specific primary causal evidence

evidence: supported. Targets: MetaCyc:PWY-6019.

The 2012 PsuG study directly measures reverse PsiMP synthesis and reports residual K166A activity, with Mn-treated crystals supporting one metal site per subunit. The 2022 kinase studies support activity and dimeric structures in their own preparations. Kim structural protein is tag-cleaved while activity/fluorescence protein retains the tag; Li His6-SUMO is Ulp1-cleaved. Putative Mg sites and alternate substrates do not establish native occupancy.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY-6019.

All 18 baseline edges and every source mapping remain. The exact source PsuG component coefficient is three. Fe/Co alternatives retain reviewed and source-attributed support; the 2012 paper cites2008 work rather than performing a new metal comparison. Exact original bytes match all five native frame references.

### Unresolved native physiology and preparation

evidence: unknown. Targets: MetaCyc:PWY-6019.

The 2008 full Methods and original2012 figure pixels/supplement were not acquired through the inspected routes. K12 PsuK assembly, native metal occupancy, exact forward elementary steps and cellular flux remain unresolved. Comparative kinase structures do not change the selected taxon or establish sequence equivalence.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6019.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc 22.5 PWY-6019 and four exact associated frames; reviewed UniProtKB:P30235,P33025; Rhea 142 directions 22449,18339 and ChEBI 255; PMID18591240,23066817,35783380,35346685; All native scientific frame projections and complete reviewed protein annotations; complete BioC/JATS scientific bodies, main tables and captions for three primary studies; five selected original kinase figures; complete indexed2008 abstract. | supports | All nine material roles match the two selected Rhea directions and balance against independent ChEBI formulas and charges. PsiMP is the precise product-to-substrate handoff. Source ordering does not establish enzyme association or measured cellular flux. |
| identity | MetaCyc 22.5 PWY-6019 and four exact associated frames; reviewed UniProtKB:P30235,P33025; Rhea 142 directions 22449,18339 and ChEBI 255; PMID18591240,23066817,35783380,35346685; All native scientific frame projections and complete reviewed protein annotations; complete BioC/JATS scientific bodies, main tables and captions for three primary studies; five selected original kinase figures; complete indexed2008 abstract. | supports | K12 reference identity remains separate from BL21 genomic A0A140N873 and strain B WP_001208132.1 kinase preparations. Six reference-organism assay qualifiers are removed. K12 yeiN in pTHT has an N-terminal His6/TEV site, with cleavage not described; kinase structural and activity tags are explicitly distinguished. |
| primary | MetaCyc 22.5 PWY-6019 and four exact associated frames; reviewed UniProtKB:P30235,P33025; Rhea 142 directions 22449,18339 and ChEBI 255; PMID18591240,23066817,35783380,35346685; All native scientific frame projections and complete reviewed protein annotations; complete BioC/JATS scientific bodies, main tables and captions for three primary studies; five selected original kinase figures; complete indexed2008 abstract. | supports | The 2012 PsuG study directly measures reverse PsiMP synthesis and reports residual K166A activity, with Mn-treated crystals supporting one metal site per subunit. The 2022 kinase studies support activity and dimeric structures in their own preparations. Kim structural protein is tag-cleaved while activity/fluorescence protein retains the tag; Li His6-SUMO is Ulp1-cleaved. Putative Mg sites and alternate substrates do not establish native occupancy. |
| boundaries | MetaCyc 22.5 PWY-6019 and four exact associated frames; reviewed UniProtKB:P30235,P33025; Rhea 142 directions 22449,18339 and ChEBI 255; PMID18591240,23066817,35783380,35346685; All native scientific frame projections and complete reviewed protein annotations; complete BioC/JATS scientific bodies, main tables and captions for three primary studies; five selected original kinase figures; complete indexed2008 abstract. | supports | The 2008 full Methods and original2012 figure pixels/supplement were not acquired through the inspected routes. K12 PsuK assembly, native metal occupancy, exact forward elementary steps and cellular flux remain unresolved. Comparative kinase structures do not change the selected taxon or establish sequence equivalence. |
| projection | data/pathways/pseudouridine-degradation.yaml; pages/records/MetaCyc_PWY-6019.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 18 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pseudouridine-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2008 full Methods and original2012 figure pixels/supplement were not acquired through the inspected routes. K12 PsuK assembly, native metal occupancy, exact forward elementary steps and cellular flux remain unresolved. Comparative kinase structures do not change the selected taxon or establish sequence equivalence.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Thirty-nine edges preserve two microbial nucleoside routes, independently balance four reactions and specify two chemical handoffs. Primary evidence distinguishes strain, construct, direction, ligand and assay conditions. AMP inhibition is added with exact native regulation and separately scoped ABLA-extract evidence; source-only alternatives and unresolved physiological claims remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T192008Z-pseudouridine-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial pseudouridine degradation
started_at: '2026-12-11T18:20:07Z'
finished_at: '2026-12-11T19:20:08Z'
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
summary: Eighteen edges preserve pseudouridine phosphorylation and PsiMP cleavage
  with independently balanced chemistry. Updated primary evidence distinguishes K12
  PsuG reverse kinetics and Mn structures from strain B/BL21 PsuK constructs, and
  explicitly grades the older attributed Fe/Co comparison.
source:
  git_revision: 69ab312e2c2e3a7540b92a760a5780adc25d6d03
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5ed4013830212cfe9516cdd686fed67bfbeeb436f540aac30dfe8979643b40e8
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 41561c392d071fcce6e806366d14e2026bd990f920c35eb17a3aa636ddd1ef37
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a63e58419486ce657b80345c694cc35c467095d1676ec007162df49323b33529
    role: context
  - path: data/pathways/pseudouridine-degradation.yaml
    sha256: e6b6654e14cd93cb720fce81f26a47db453f785c7a30d70ad48c001020608074
    role: target
  - path: research/causal_graphs/2026-12-10/forty-second-batch-authority-additions.json
    sha256: 3f2c3bca6880de423e4cea024f07528673cc8196f9091031a893f8b6c109a47e
    role: context
  - path: research/causal_graphs/2026-12-10/pseudouridine-bacteria-sources.json
    sha256: 66671c328d9a44ff7068eef043c027626dc3eb64934f6a72fec8bd80e6d944da
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6019
  path: data/pathways/pseudouridine-degradation.yaml
  label: pseudouridine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pseudouridine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6019
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6019
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6019
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6019
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6019
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6019
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3557.16s (0:59:17) ===========
  target_ids:
  - MetaCyc:PWY-6019
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6019
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6019
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - MetaCyc:PWY-6019
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch42/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch42/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 18 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6019
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6019
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc 22.5 PWY-6019 and four exact associated frames; reviewed UniProtKB:P30235,P33025;
    Rhea 142 directions 22449,18339 and ChEBI 255; PMID18591240,23066817,35783380,35346685
  locator: All native scientific frame projections and complete reviewed protein annotations;
    complete BioC/JATS scientific bodies, main tables and captions for three primary
    studies; five selected original kinase figures; complete indexed2008 abstract.
  summary: All nine material roles match the two selected Rhea directions and balance
    against independent ChEBI formulas and charges. PsiMP is the precise product-to-substrate
    handoff. Source ordering does not establish enzyme association or measured cellular
    flux.
  accessed_at: '2026-12-11T19:20:08Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc 22.5 PWY-6019 and four exact associated frames; reviewed UniProtKB:P30235,P33025;
    Rhea 142 directions 22449,18339 and ChEBI 255; PMID18591240,23066817,35783380,35346685
  locator: All native scientific frame projections and complete reviewed protein annotations;
    complete BioC/JATS scientific bodies, main tables and captions for three primary
    studies; five selected original kinase figures; complete indexed2008 abstract.
  summary: K12 reference identity remains separate from BL21 genomic A0A140N873 and
    strain B WP_001208132.1 kinase preparations. Six reference-organism assay qualifiers
    are removed. K12 yeiN in pTHT has an N-terminal His6/TEV site, with cleavage not
    described; kinase structural and activity tags are explicitly distinguished.
  accessed_at: '2026-12-11T19:20:08Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc 22.5 PWY-6019 and four exact associated frames; reviewed UniProtKB:P30235,P33025;
    Rhea 142 directions 22449,18339 and ChEBI 255; PMID18591240,23066817,35783380,35346685
  locator: All native scientific frame projections and complete reviewed protein annotations;
    complete BioC/JATS scientific bodies, main tables and captions for three primary
    studies; five selected original kinase figures; complete indexed2008 abstract.
  summary: The 2012 PsuG study directly measures reverse PsiMP synthesis and reports
    residual K166A activity, with Mn-treated crystals supporting one metal site per
    subunit. The 2022 kinase studies support activity and dimeric structures in their
    own preparations. Kim structural protein is tag-cleaved while activity/fluorescence
    protein retains the tag; Li His6-SUMO is Ulp1-cleaved. Putative Mg sites and alternate
    substrates do not establish native occupancy.
  accessed_at: '2026-12-11T19:20:08Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc 22.5 PWY-6019 and four exact associated frames; reviewed UniProtKB:P30235,P33025;
    Rhea 142 directions 22449,18339 and ChEBI 255; PMID18591240,23066817,35783380,35346685
  locator: All native scientific frame projections and complete reviewed protein annotations;
    complete BioC/JATS scientific bodies, main tables and captions for three primary
    studies; five selected original kinase figures; complete indexed2008 abstract.
  summary: The 2008 full Methods and original2012 figure pixels/supplement were not
    acquired through the inspected routes. K12 PsuK assembly, native metal occupancy,
    exact forward elementary steps and cellular flux remain unresolved. Comparative
    kinase structures do not change the selected taxon or establish sequence equivalence.
  accessed_at: '2026-12-11T19:20:08Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pseudouridine-degradation.yaml; pages/records/MetaCyc_PWY-6019.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T19:20:08Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 18 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pseudouridine-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T19:20:08Z'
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
  summary: K12 reference identity remains separate from BL21 genomic A0A140N873 and
    strain B WP_001208132.1 kinase preparations. Six reference-organism assay qualifiers
    are removed. K12 yeiN in pTHT has an N-terminal His6/TEV site, with cleavage not
    described; kinase structural and activity tags are explicitly distinguished.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6019
- assessment_id: material
  area: graph
  topic: Balanced chemistry and selected direction
  outcome: supported
  summary: All nine material roles match the two selected Rhea directions and balance
    against independent ChEBI formulas and charges. PsiMP is the precise product-to-substrate
    handoff. Source ordering does not establish enzyme association or measured cellular
    flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6019
- assessment_id: causality
  area: evidence
  topic: Preparation-specific primary causal evidence
  outcome: supported
  summary: The 2012 PsuG study directly measures reverse PsiMP synthesis and reports
    residual K166A activity, with Mn-treated crystals supporting one metal site per
    subunit. The 2022 kinase studies support activity and dimeric structures in their
    own preparations. Kim structural protein is tag-cleaved while activity/fluorescence
    protein retains the tag; Li His6-SUMO is Ulp1-cleaved. Putative Mg sites and alternate
    substrates do not establish native occupancy.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6019
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 18 baseline edges and every source mapping remain. The exact source
    PsuG component coefficient is three. Fe/Co alternatives retain reviewed and source-attributed
    support; the 2012 paper cites2008 work rather than performing a new metal comparison.
    Exact original bytes match all five native frame references.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K12 reference proteins, UTI89 knockout observations and B/BL21 kinase experiments
      retain separate scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All nine material roles match the two selected Rhea directions and balance
      against independent ChEBI formulas and charges. PsiMP is the precise product-to-substrate
      handoff. Source ordering does not establish enzyme association or measured cellular
      flux.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 18 baseline edges and every source mapping remain. The exact source
      PsuG component coefficient is three. Fe/Co alternatives retain reviewed and
      source-attributed support; the 2012 paper cites2008 work rather than performing
      a new metal comparison. Exact original bytes match all five native frame references.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Complete primary bodies and selected figure/scanned-page pixels, indexed
      abstracts and uncoded/source annotations retain distinct scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6019
- assessment_id: limits
  area: evidence
  topic: Unresolved native physiology and preparation
  outcome: unknown
  summary: The 2008 full Methods and original2012 figure pixels/supplement were not
    acquired through the inspected routes. K12 PsuK assembly, native metal occupancy,
    exact forward elementary steps and cellular flux remain unresolved. Comparative
    kinase structures do not change the selected taxon or establish sequence equivalence.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6019
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6019
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 2008 full Methods and original2012 figure pixels/supplement were not acquired
  through the inspected routes. K12 PsuK assembly, native metal occupancy, exact forward
  elementary steps and cellular flux remain unresolved. Comparative kinase structures
  do not change the selected taxon or establish sequence equivalence.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Thirty-nine edges
  preserve two microbial nucleoside routes, independently balance four reactions and
  specify two chemical handoffs. Primary evidence distinguishes strain, construct,
  direction, ligand and assay conditions. AMP inhibition is added with exact native
  regulation and separately scoped ABLA-extract evidence; source-only alternatives
  and unresolved physiological claims remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
