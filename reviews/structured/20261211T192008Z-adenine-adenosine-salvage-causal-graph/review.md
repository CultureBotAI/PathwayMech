# Scientific self-review of bacterial adenine and adenosine salvage

- Review: 20261211T192008Z-adenine-adenosine-salvage-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T18:20:11Z
- Finished UTC: 2026-12-11T19:20:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Twenty-one edges preserve adenosine phosphorolysis and adenine salvage with exact ionic balances, and add AMP product inhibition. Native regulation and direct ABLA-extract inhibition remain separate evidence supports; recombinant constructs, K12 mutant extracts and ligand-analog structures are explicitly scoped.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 69ab312e2c2e3a7540b92a760a5780adc25d6d03.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:P121-PWY | data/pathways/adenine-and-adenosine-salvage-i.yaml | maintained | adenine and adenosine salvage I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:P121-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:P121-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:P121-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:P121-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:P121-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:P121-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 3557.16s (0:59:17) =========== |
| just lint | passed | True | MetaCyc:P121-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:P121-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:P121-PWY | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch42/kgx | passed | True | MetaCyc:P121-PWY | All 21 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:P121-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:P121-PWY.

K12 Apt/DeoD reference identities remain distinct from the unspecified recombinant donor strains, BL21-AI Apt expression, K12-derived SO312/SO446 extracts and ABLA crude extracts. Seven source-organism assay qualifiers are removed. Apt retains its N-terminal His6/thrombin-site tag;2018 DeoD preparation details rely on an earlier uninspected paper.

### Balanced chemistry and selected direction

graph: supported. Targets: MetaCyc:P121-PWY.

All eight material roles match the two selected Rhea directions and independently balance. Adenine is the exact handoff. Three-dimer DeoD and dimeric Apt component counts remain source-supported assembly claims with primary preparation limits; an apparent gel-filtration mass is not used as subunit count.

### Preparation-specific primary causal evidence

evidence: supported. Targets: MetaCyc:P121-PWY.

Wildtype DeoD directly phosphorolyzes adenosine under the described phosphate conditions; D204A/R217A retains low activity. Formycin A and phosphate/sulfate crystal ambiguity remain separate from that assay. Recombinant Apt produces AMP in a coupled assay, while K12-derived mutant extracts and ABLA radiolabeled chromatography give separate native-extract support. Direct ABLA AMP inhibition is competitive against PRPP with Ki 26 micromolar under its assay conditions.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:P121-PWY.

All 20 baseline edges and all source mappings are retained. New AMP inhibition matches native REG0-7230 regulator, negative mode and Apt enzyme target. The direct1972 primary comparison distinguishes E. coli from M. mycoides. Seven of eight freshly retrieved native frames match historical hashes; changed DEOD-CPLX bytes are represented with truthful current provenance.

### Unresolved native physiology and preparation

evidence: unknown. Targets: MetaCyc:P121-PWY.

The 1971 purified K12 Apt full article and the prior DeoD construct paper were not acquired. Quantitative ABLA inhibition is not transferred to exact K12 sequence or cellular feedback. Apt Mn and homodimer support retain annotation grade; Mg assay inclusion is not a bound-metal measurement. The 1978 location evidence is abstract-only, and dominant pathway flux remains unresolved.

### Native and generated agreement

representation: supported. Targets: MetaCyc:P121-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc 22.5 P121-PWY and seven associated frames; UniProtKB:P69503,P0ABP8; Rhea 142 directions 27643,16611 and ChEBI 255; PMID30337572,21111048,765747,4562405,365172; All native frame scientific projections and complete reviewed protein annotations; full 2018 JATS and2011 BioC scientific bodies; original1975 seven-page PDF text plus pages 85,86,87,90 pixels; all six 1972 original page scans; two original2018 figures; complete 1978 indexed abstract. | supports | All eight material roles match the two selected Rhea directions and independently balance. Adenine is the exact handoff. Three-dimer DeoD and dimeric Apt component counts remain source-supported assembly claims with primary preparation limits; an apparent gel-filtration mass is not used as subunit count. |
| identity | MetaCyc 22.5 P121-PWY and seven associated frames; UniProtKB:P69503,P0ABP8; Rhea 142 directions 27643,16611 and ChEBI 255; PMID30337572,21111048,765747,4562405,365172; All native frame scientific projections and complete reviewed protein annotations; full 2018 JATS and2011 BioC scientific bodies; original1975 seven-page PDF text plus pages 85,86,87,90 pixels; all six 1972 original page scans; two original2018 figures; complete 1978 indexed abstract. | supports | K12 Apt/DeoD reference identities remain distinct from the unspecified recombinant donor strains, BL21-AI Apt expression, K12-derived SO312/SO446 extracts and ABLA crude extracts. Seven source-organism assay qualifiers are removed. Apt retains its N-terminal His6/thrombin-site tag;2018 DeoD preparation details rely on an earlier uninspected paper. |
| primary | MetaCyc 22.5 P121-PWY and seven associated frames; UniProtKB:P69503,P0ABP8; Rhea 142 directions 27643,16611 and ChEBI 255; PMID30337572,21111048,765747,4562405,365172; All native frame scientific projections and complete reviewed protein annotations; full 2018 JATS and2011 BioC scientific bodies; original1975 seven-page PDF text plus pages 85,86,87,90 pixels; all six 1972 original page scans; two original2018 figures; complete 1978 indexed abstract. | supports | Wildtype DeoD directly phosphorolyzes adenosine under the described phosphate conditions; D204A/R217A retains low activity. Formycin A and phosphate/sulfate crystal ambiguity remain separate from that assay. Recombinant Apt produces AMP in a coupled assay, while K12-derived mutant extracts and ABLA radiolabeled chromatography give separate native-extract support. Direct ABLA AMP inhibition is competitive against PRPP with Ki 26 micromolar under its assay conditions. |
| boundaries | MetaCyc 22.5 P121-PWY and seven associated frames; UniProtKB:P69503,P0ABP8; Rhea 142 directions 27643,16611 and ChEBI 255; PMID30337572,21111048,765747,4562405,365172; All native frame scientific projections and complete reviewed protein annotations; full 2018 JATS and2011 BioC scientific bodies; original1975 seven-page PDF text plus pages 85,86,87,90 pixels; all six 1972 original page scans; two original2018 figures; complete 1978 indexed abstract. | supports | The 1971 purified K12 Apt full article and the prior DeoD construct paper were not acquired. Quantitative ABLA inhibition is not transferred to exact K12 sequence or cellular feedback. Apt Mn and homodimer support retain annotation grade; Mg assay inclusion is not a bound-metal measurement. The 1978 location evidence is abstract-only, and dominant pathway flux remains unresolved. |
| projection | data/pathways/adenine-and-adenosine-salvage-i.yaml; pages/records/MetaCyc_P121-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 21 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenine-adenosine-salvage-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1971 purified K12 Apt full article and the prior DeoD construct paper were not acquired. Quantitative ABLA inhibition is not transferred to exact K12 sequence or cellular feedback. Apt Mn and homodimer support retain annotation grade; Mg assay inclusion is not a bound-metal measurement. The 1978 location evidence is abstract-only, and dominant pathway flux remains unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Thirty-nine edges preserve two microbial nucleoside routes, independently balance four reactions and specify two chemical handoffs. Primary evidence distinguishes strain, construct, direction, ligand and assay conditions. AMP inhibition is added with exact native regulation and separately scoped ABLA-extract evidence; source-only alternatives and unresolved physiological claims remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T192008Z-adenine-adenosine-salvage-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial adenine and adenosine salvage
started_at: '2026-12-11T18:20:11Z'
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
summary: Twenty-one edges preserve adenosine phosphorolysis and adenine salvage with
  exact ionic balances, and add AMP product inhibition. Native regulation and direct
  ABLA-extract inhibition remain separate evidence supports; recombinant constructs,
  K12 mutant extracts and ligand-analog structures are explicitly scoped.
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
  - path: data/pathways/adenine-and-adenosine-salvage-i.yaml
    sha256: 68dd08fbec696c5c4e8d98d57d649b9cdd6c8693de0b6a335158d8e0db6f804b
    role: target
  - path: research/causal_graphs/2026-12-10/adenine-adenosine-salvage-sources.json
    sha256: 8c8c28034472ac9c4fc53294da0fb3f7e1d58cbc4f693d97c3e2cb5778417383
    role: context
  - path: research/causal_graphs/2026-12-10/forty-second-batch-authority-additions.json
    sha256: 3f2c3bca6880de423e4cea024f07528673cc8196f9091031a893f8b6c109a47e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:P121-PWY
  path: data/pathways/adenine-and-adenosine-salvage-i.yaml
  label: adenine and adenosine salvage I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenine-and-adenosine-salvage-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:P121-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P121-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P121-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P121-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P121-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P121-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3557.16s (0:59:17) ===========
  target_ids:
  - MetaCyc:P121-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:P121-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:P121-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - MetaCyc:P121-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch42/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch42/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 21 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:P121-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:P121-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc 22.5 P121-PWY and seven associated frames; UniProtKB:P69503,P0ABP8;
    Rhea 142 directions 27643,16611 and ChEBI 255; PMID30337572,21111048,765747,4562405,365172
  locator: All native frame scientific projections and complete reviewed protein annotations;
    full 2018 JATS and2011 BioC scientific bodies; original1975 seven-page PDF text
    plus pages 85,86,87,90 pixels; all six 1972 original page scans; two original2018
    figures; complete 1978 indexed abstract.
  summary: All eight material roles match the two selected Rhea directions and independently
    balance. Adenine is the exact handoff. Three-dimer DeoD and dimeric Apt component
    counts remain source-supported assembly claims with primary preparation limits;
    an apparent gel-filtration mass is not used as subunit count.
  accessed_at: '2026-12-11T19:20:08Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc 22.5 P121-PWY and seven associated frames; UniProtKB:P69503,P0ABP8;
    Rhea 142 directions 27643,16611 and ChEBI 255; PMID30337572,21111048,765747,4562405,365172
  locator: All native frame scientific projections and complete reviewed protein annotations;
    full 2018 JATS and2011 BioC scientific bodies; original1975 seven-page PDF text
    plus pages 85,86,87,90 pixels; all six 1972 original page scans; two original2018
    figures; complete 1978 indexed abstract.
  summary: K12 Apt/DeoD reference identities remain distinct from the unspecified
    recombinant donor strains, BL21-AI Apt expression, K12-derived SO312/SO446 extracts
    and ABLA crude extracts. Seven source-organism assay qualifiers are removed. Apt
    retains its N-terminal His6/thrombin-site tag;2018 DeoD preparation details rely
    on an earlier uninspected paper.
  accessed_at: '2026-12-11T19:20:08Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc 22.5 P121-PWY and seven associated frames; UniProtKB:P69503,P0ABP8;
    Rhea 142 directions 27643,16611 and ChEBI 255; PMID30337572,21111048,765747,4562405,365172
  locator: All native frame scientific projections and complete reviewed protein annotations;
    full 2018 JATS and2011 BioC scientific bodies; original1975 seven-page PDF text
    plus pages 85,86,87,90 pixels; all six 1972 original page scans; two original2018
    figures; complete 1978 indexed abstract.
  summary: Wildtype DeoD directly phosphorolyzes adenosine under the described phosphate
    conditions; D204A/R217A retains low activity. Formycin A and phosphate/sulfate
    crystal ambiguity remain separate from that assay. Recombinant Apt produces AMP
    in a coupled assay, while K12-derived mutant extracts and ABLA radiolabeled chromatography
    give separate native-extract support. Direct ABLA AMP inhibition is competitive
    against PRPP with Ki 26 micromolar under its assay conditions.
  accessed_at: '2026-12-11T19:20:08Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc 22.5 P121-PWY and seven associated frames; UniProtKB:P69503,P0ABP8;
    Rhea 142 directions 27643,16611 and ChEBI 255; PMID30337572,21111048,765747,4562405,365172
  locator: All native frame scientific projections and complete reviewed protein annotations;
    full 2018 JATS and2011 BioC scientific bodies; original1975 seven-page PDF text
    plus pages 85,86,87,90 pixels; all six 1972 original page scans; two original2018
    figures; complete 1978 indexed abstract.
  summary: The 1971 purified K12 Apt full article and the prior DeoD construct paper
    were not acquired. Quantitative ABLA inhibition is not transferred to exact K12
    sequence or cellular feedback. Apt Mn and homodimer support retain annotation
    grade; Mg assay inclusion is not a bound-metal measurement. The 1978 location
    evidence is abstract-only, and dominant pathway flux remains unresolved.
  accessed_at: '2026-12-11T19:20:08Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/adenine-and-adenosine-salvage-i.yaml; pages/records/MetaCyc_P121-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T19:20:08Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 21 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenine-adenosine-salvage-sources.json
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
  summary: K12 Apt/DeoD reference identities remain distinct from the unspecified
    recombinant donor strains, BL21-AI Apt expression, K12-derived SO312/SO446 extracts
    and ABLA crude extracts. Seven source-organism assay qualifiers are removed. Apt
    retains its N-terminal His6/thrombin-site tag;2018 DeoD preparation details rely
    on an earlier uninspected paper.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:P121-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and selected direction
  outcome: supported
  summary: All eight material roles match the two selected Rhea directions and independently
    balance. Adenine is the exact handoff. Three-dimer DeoD and dimeric Apt component
    counts remain source-supported assembly claims with primary preparation limits;
    an apparent gel-filtration mass is not used as subunit count.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:P121-PWY
- assessment_id: causality
  area: evidence
  topic: Preparation-specific primary causal evidence
  outcome: supported
  summary: Wildtype DeoD directly phosphorolyzes adenosine under the described phosphate
    conditions; D204A/R217A retains low activity. Formycin A and phosphate/sulfate
    crystal ambiguity remain separate from that assay. Recombinant Apt produces AMP
    in a coupled assay, while K12-derived mutant extracts and ABLA radiolabeled chromatography
    give separate native-extract support. Direct ABLA AMP inhibition is competitive
    against PRPP with Ki 26 micromolar under its assay conditions.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:P121-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 20 baseline edges and all source mappings are retained. New AMP inhibition
    matches native REG0-7230 regulator, negative mode and Apt enzyme target. The direct1972
    primary comparison distinguishes E. coli from M. mycoides. Seven of eight freshly
    retrieved native frames match historical hashes; changed DEOD-CPLX bytes are represented
    with truthful current provenance.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K12 native annotation, defined K12-derived mutants, unspecified recombinant
      donor strains and ABLA extracts remain distinct; M. mycoides findings are not
      transferred.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight material roles match the two selected Rhea directions and independently
      balance. Adenine is the exact handoff. Three-dimer DeoD and dimeric Apt component
      counts remain source-supported assembly claims with primary preparation limits;
      an apparent gel-filtration mass is not used as subunit count.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 20 baseline edges and all source mappings are retained. New AMP inhibition
      matches native REG0-7230 regulator, negative mode and Apt enzyme target. The
      direct1972 primary comparison distinguishes E. coli from M. mycoides. Seven
      of eight freshly retrieved native frames match historical hashes; changed DEOD-CPLX
      bytes are represented with truthful current provenance.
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
  - MetaCyc:P121-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved native physiology and preparation
  outcome: unknown
  summary: The 1971 purified K12 Apt full article and the prior DeoD construct paper
    were not acquired. Quantitative ABLA inhibition is not transferred to exact K12
    sequence or cellular feedback. Apt Mn and homodimer support retain annotation
    grade; Mg assay inclusion is not a bound-metal measurement. The 1978 location
    evidence is abstract-only, and dominant pathway flux remains unresolved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:P121-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:P121-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 1971 purified K12 Apt full article and the prior DeoD construct paper were not
  acquired. Quantitative ABLA inhibition is not transferred to exact K12 sequence
  or cellular feedback. Apt Mn and homodimer support retain annotation grade; Mg assay
  inclusion is not a bound-metal measurement. The 1978 location evidence is abstract-only,
  and dominant pathway flux remains unresolved.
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
