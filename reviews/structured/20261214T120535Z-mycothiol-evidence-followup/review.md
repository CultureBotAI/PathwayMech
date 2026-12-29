# Mycothiol amidase free-substrate and conjugate reaction scope

- Review: 20261214T120535Z-mycothiol-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 19-edge candidate separates experimentally measured free-mycothiol hydrolysis from conjugate hydrolysis, preserves the issued Reactome identity for the former, and corrects its product to N-acetyl-L-cysteine. Both source-scoped reactions have independently balanced chemical states; metal occupancy and physiological turnover remain limited to the evidence.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| Reactome:R-MTU-879325 | data/pathways/mycothiol-catabolism.yaml | maintained | mycothiol and S-conjugate catabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | Reactome:R-MTU-879325 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | Reactome:R-MTU-879325 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | Reactome:R-MTU-879325 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | Reactome:R-MTU-879325 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | Reactome:R-MTU-879325 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | Reactome:R-MTU-879325 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | Reactome:R-MTU-879325 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | Reactome:R-MTU-879325 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | Reactome:R-MTU-879325 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | Reactome:R-MTU-879325 | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
| git diff --check | passed | True | Reactome:R-MTU-879325 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: Reactome:R-MTU-879325.

P9WJN1 denotes the H37Rv reference. The 2003 H37Rv NCTC7416 insert was expressed from pET16b without a His tag; complete expressed-sequence equivalence is unverified. The 2015 recombinant preparation has its own unspecified donor-strain, BL21(DE3) host and Halo-TEV context; His-MBP is a separate control and partial peptide coverage does not establish complete sequence equivalence.

### Material chemistry and reaction scope

graph: supported. Targets: Reactome:R-MTU-879325.

Two distinct reactions have eight unit material coefficients. The issued Reactome:R-MTU-879281 retains free mycothiol hydrolysis, with its product corrected to N-acetyl-L-cysteine rather than S-acetylcysteine. RHEA:36544 separately represents S-conjugate hydrolysis. The neutral free-MSH equation and ionic variable-substituent conjugate equation each balance independently.

### Bounded primary causal evidence

evidence: supported. Targets: Reactome:R-MTU-879325.

Recovered complete indexed 2003 text supports purified Mca hydrolysis of free MSH with nonlinear kinetics and the N-acetylcysteine product. The 2015 original nine-page paper supports condition-dependent metal occupancy and activity; selected Methods, Results and Table 2 were reread. Aerobic/anaerobic medium and iron/zinc enrichment are preparation conditions, not universal physiological occupancy.

### Bidirectional source coverage

completeness: supported. Targets: Reactome:R-MTU-879325.

The nineteen-edge candidate separates two reactions while preserving traceable dispositions of the former fourteen-edge graph. Eight material roles, conditional catalytic/cofactor scope and the original protein mapping remain explicit. The earlier interpretation excluding free-MSH hydrolysis and repurposing its issued Reactome identity is superseded by recovered primary text.

### Unresolved preparation and physiological scope

evidence: unknown. Targets: Reactome:R-MTU-879325.

Original 2003 PDF bytes and figure pixels were not recovered; complete indexed transcription is explicitly a derived representation. Complete insert sequence, native metal occupancy and physiological free-MSH turnover remain unestablished. Conflicting dissociation constants are not adopted; supplementary data and historical Reactome originals remain limited by prior documented access.

### Native and generated agreement

representation: supported. Targets: Reactome:R-MTU-879325.

The final maintained page and KGX export preserve all 19 target edges, all 8 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Corrected reaction and annotation scope

evidence: supported. Targets: Reactome:R-MTU-879325.

Two distinct reactions have eight unit material coefficients. The issued Reactome:R-MTU-879281 retains free mycothiol hydrolysis, with its product corrected to N-acetyl-L-cysteine rather than S-acetylcysteine. RHEA:36544 separately represents S-conjugate hydrolysis. The neutral free-MSH equation and ionic variable-substituent conjugate equation each balance independently. Recovered complete indexed 2003 text supports purified Mca hydrolysis of free MSH with nonlinear kinetics and the N-acetylcysteine product. The 2015 original nine-page paper supports condition-dependent metal occupancy and activity; selected Methods, Results and Table 2 were reread. Aerobic/anaerobic medium and iron/zinc enrichment are preparation conditions, not universal physiological occupancy.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544 and ChEBI255; PMID26044118 and PMID14556638; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/mycothiol-primary-followup/candidate-reading-receipt.json; original source-specific locators in the maintained candidate references and edges | supports | Two distinct reactions have eight unit material coefficients. The issued Reactome:R-MTU-879281 retains free mycothiol hydrolysis, with its product corrected to N-acetyl-L-cysteine rather than S-acetylcysteine. RHEA:36544 separately represents S-conjugate hydrolysis. The neutral free-MSH equation and ionic variable-substituent conjugate equation each balance independently. |
| identity | Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544 and ChEBI255; PMID26044118 and PMID14556638; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/mycothiol-primary-followup/candidate-reading-receipt.json; original source-specific locators in the maintained candidate references and edges | supports | P9WJN1 denotes the H37Rv reference. The 2003 H37Rv NCTC7416 insert was expressed from pET16b without a His tag; complete expressed-sequence equivalence is unverified. The 2015 recombinant preparation has its own unspecified donor-strain, BL21(DE3) host and Halo-TEV context; His-MBP is a separate control and partial peptide coverage does not establish complete sequence equivalence. |
| primary | Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544 and ChEBI255; PMID26044118 and PMID14556638; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/mycothiol-primary-followup/candidate-reading-receipt.json; original source-specific locators in the maintained candidate references and edges | supports | Recovered complete indexed 2003 text supports purified Mca hydrolysis of free MSH with nonlinear kinetics and the N-acetylcysteine product. The 2015 original nine-page paper supports condition-dependent metal occupancy and activity; selected Methods, Results and Table 2 were reread. Aerobic/anaerobic medium and iron/zinc enrichment are preparation conditions, not universal physiological occupancy. |
| boundaries | Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544 and ChEBI255; PMID26044118 and PMID14556638; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/mycothiol-primary-followup/candidate-reading-receipt.json; original source-specific locators in the maintained candidate references and edges | supports | Original 2003 PDF bytes and figure pixels were not recovered; complete indexed transcription is explicitly a derived representation. Complete insert sequence, native metal occupancy and physiological free-MSH turnover remain unestablished. Conflicting dissociation constants are not adopted; supplementary data and historical Reactome originals remain limited by prior documented access. |
| projection | data/pathways/mycothiol-catabolism.yaml; pages/records/Reactome_R-MTU-879325.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 19 target edges, all 8 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mycothiol-catabolism-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | PMID:14556638; PMID:26044118; Reactome:R-MTU-879281; RHEA:36544; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/mycothiol-primary-followup/candidate-reading-receipt.json; SHA256 91832f1de2d7e12128740663f98a35bfd3cc3fbc6e2743f4925ce006bf199ece | supports | Two distinct reactions have eight unit material coefficients. The issued Reactome:R-MTU-879281 retains free mycothiol hydrolysis, with its product corrected to N-acetyl-L-cysteine rather than S-acetylcysteine. RHEA:36544 separately represents S-conjugate hydrolysis. The neutral free-MSH equation and ionic variable-substituent conjugate equation each balance independently. Recovered complete indexed 2003 text supports purified Mca hydrolysis of free MSH with nonlinear kinetics and the N-acetylcysteine product. The 2015 original nine-page paper supports condition-dependent metal occupancy and activity; selected Methods, Results and Table 2 were reread. Aerobic/anaerobic medium and iron/zinc enrichment are preparation conditions, not universal physiological occupancy. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- No original 2003 PDF bytes or figure pixels were recovered; indexed text is labelled as a derived representation.
- The complete expressed insert sequence and native physiological metal occupancy remain unestablished.
- Purified-protein free-MSH activity does not establish intracellular turnover or a dominant physiological pathway.
- Variable conjugate substituents and assay-dependent rates do not establish universal catalytic specificity or flux.
- Prior conflicting dissociation constants, supplementary-data scope and historical-source recovery limits remain explicit.
- Only successful library receipts establish shared publication; selected local evidence may remain pending Drive publication.
- The prior review remains immutable. Its support for excluding free mycothiol as a substrate and reassigning Reactome:R-MTU-879281 to conjugate hydrolysis is superseded by the recovered 2003 primary text. The corrected native graph retains free-mycothiol hydrolysis separately from conjugate hydrolysis.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-mycothiol-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Mycothiol amidase free-substrate and conjugate reaction scope
started_at: '2026-12-14T12:04:25.183205Z'
finished_at: '2026-12-14T12:05:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The 19-edge candidate separates experimentally measured free-mycothiol hydrolysis
  from conjugate hydrolysis, preserves the issued Reactome identity for the former,
  and corrects its product to N-acetyl-L-cysteine. Both source-scoped reactions have
  independently balanced chemical states; metal occupancy and physiological turnover
  remain limited to the evidence.
source:
  git_revision: 7db529a2124263baf50f773640415f8621ab223e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d84c3f3a3030d35762ab0cb318bcbec6b166019c6ccf47bcce96d533bfef5040
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/mycothiol-catabolism.yaml
    sha256: 441b2661368cfd0ccc0643a2d8bc0ee28ec0ccc4835e804a4b3f54b5983c89d7
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261211T172402Z-mycothiol-catabolism-causal-graph/review.yaml
    sha256: f783e5b21a330095caa3c7a107f30f3c043d3b77ab838d4f5d9385649fbfce86
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: Reactome:R-MTU-879325
  path: data/pathways/mycothiol-catabolism.yaml
  label: mycothiol and S-conjugate catabolism
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycothiol-catabolism.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - Reactome:R-MTU-879325
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - Reactome:R-MTU-879325
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - Reactome:R-MTU-879325
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - Reactome:R-MTU-879325
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - Reactome:R-MTU-879325
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - Reactome:R-MTU-879325
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - Reactome:R-MTU-879325
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - Reactome:R-MTU-879325
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - Reactome:R-MTU-879325
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - Reactome:R-MTU-879325
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - Reactome:R-MTU-879325
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - Reactome:R-MTU-879325
  summary: No whitespace errors.
evidence:
- evidence_id: native
  kind: database
  reference: Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544
    and ChEBI255; PMID26044118 and PMID14556638
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/mycothiol-primary-followup/candidate-reading-receipt.json;
    original source-specific locators in the maintained candidate references and edges
  summary: Two distinct reactions have eight unit material coefficients. The issued
    Reactome:R-MTU-879281 retains free mycothiol hydrolysis, with its product corrected
    to N-acetyl-L-cysteine rather than S-acetylcysteine. RHEA:36544 separately represents
    S-conjugate hydrolysis. The neutral free-MSH equation and ionic variable-substituent
    conjugate equation each balance independently.
  accessed_at: '2026-12-13T18:39:41.807604Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544
    and ChEBI255; PMID26044118 and PMID14556638
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/mycothiol-primary-followup/candidate-reading-receipt.json;
    original source-specific locators in the maintained candidate references and edges
  summary: P9WJN1 denotes the H37Rv reference. The 2003 H37Rv NCTC7416 insert was
    expressed from pET16b without a His tag; complete expressed-sequence equivalence
    is unverified. The 2015 recombinant preparation has its own unspecified donor-strain,
    BL21(DE3) host and Halo-TEV context; His-MBP is a separate control and partial
    peptide coverage does not establish complete sequence equivalence.
  accessed_at: '2026-12-13T18:39:41.807604Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544
    and ChEBI255; PMID26044118 and PMID14556638
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/mycothiol-primary-followup/candidate-reading-receipt.json;
    original source-specific locators in the maintained candidate references and edges
  summary: Recovered complete indexed 2003 text supports purified Mca hydrolysis of
    free MSH with nonlinear kinetics and the N-acetylcysteine product. The 2015 original
    nine-page paper supports condition-dependent metal occupancy and activity; selected
    Methods, Results and Table 2 were reread. Aerobic/anaerobic medium and iron/zinc
    enrichment are preparation conditions, not universal physiological occupancy.
  accessed_at: '2026-12-13T18:39:41.807604Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Reactome:R-MTU-879325 current original export; UniProtKB:P9WJN1; Rhea36543/36544
    and ChEBI255; PMID26044118 and PMID14556638
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/mycothiol-primary-followup/candidate-reading-receipt.json;
    original source-specific locators in the maintained candidate references and edges
  summary: Original 2003 PDF bytes and figure pixels were not recovered; complete
    indexed transcription is explicitly a derived representation. Complete insert
    sequence, native metal occupancy and physiological free-MSH turnover remain unestablished.
    Conflicting dissociation constants are not adopted; supplementary data and historical
    Reactome originals remain limited by prior documented access.
  accessed_at: '2026-12-13T18:39:41.807604Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mycothiol-catabolism.yaml; pages/records/Reactome_R-MTU-879325.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 19 target edges,
    all 8 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mycothiol-catabolism-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T17:24:02Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: record_content
  reference: PMID:14556638; PMID:26044118; Reactome:R-MTU-879281; RHEA:36544
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/mycothiol-primary-followup/candidate-reading-receipt.json;
    SHA256 91832f1de2d7e12128740663f98a35bfd3cc3fbc6e2743f4925ce006bf199ece
  accessed_at: '2026-12-13T18:39:41.807604Z'
  support: supports
  summary: Two distinct reactions have eight unit material coefficients. The issued
    Reactome:R-MTU-879281 retains free mycothiol hydrolysis, with its product corrected
    to N-acetyl-L-cysteine rather than S-acetylcysteine. RHEA:36544 separately represents
    S-conjugate hydrolysis. The neutral free-MSH equation and ionic variable-substituent
    conjugate equation each balance independently. Recovered complete indexed 2003
    text supports purified Mca hydrolysis of free MSH with nonlinear kinetics and
    the N-acetylcysteine product. The 2015 original nine-page paper supports condition-dependent
    metal occupancy and activity; selected Methods, Results and Table 2 were reread.
    Aerobic/anaerobic medium and iron/zinc enrichment are preparation conditions,
    not universal physiological occupancy.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: P9WJN1 denotes the H37Rv reference. The 2003 H37Rv NCTC7416 insert was
    expressed from pET16b without a His tag; complete expressed-sequence equivalence
    is unverified. The 2015 recombinant preparation has its own unspecified donor-strain,
    BL21(DE3) host and Halo-TEV context; His-MBP is a separate control and partial
    peptide coverage does not establish complete sequence equivalence.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - Reactome:R-MTU-879325
- assessment_id: material
  area: graph
  topic: Material chemistry and reaction scope
  outcome: supported
  summary: Two distinct reactions have eight unit material coefficients. The issued
    Reactome:R-MTU-879281 retains free mycothiol hydrolysis, with its product corrected
    to N-acetyl-L-cysteine rather than S-acetylcysteine. RHEA:36544 separately represents
    S-conjugate hydrolysis. The neutral free-MSH equation and ionic variable-substituent
    conjugate equation each balance independently.
  evidence_ids:
  - native
  target_ids:
  - Reactome:R-MTU-879325
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: Recovered complete indexed 2003 text supports purified Mca hydrolysis of
    free MSH with nonlinear kinetics and the N-acetylcysteine product. The 2015 original
    nine-page paper supports condition-dependent metal occupancy and activity; selected
    Methods, Results and Table 2 were reread. Aerobic/anaerobic medium and iron/zinc
    enrichment are preparation conditions, not universal physiological occupancy.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - Reactome:R-MTU-879325
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: The nineteen-edge candidate separates two reactions while preserving traceable
    dispositions of the former fourteen-edge graph. Eight material roles, conditional
    catalytic/cofactor scope and the original protein mapping remain explicit. The
    earlier interpretation excluding free-MSH hydrolysis and repurposing its issued
    Reactome identity is superseded by recovered primary text.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: P9WJN1 denotes the H37Rv reference. The 2003 H37Rv NCTC7416 insert was
      expressed from pET16b without a His tag; complete expressed-sequence equivalence
      is unverified. The 2015 recombinant preparation has its own unspecified donor-strain,
      BL21(DE3) host and Halo-TEV context; His-MBP is a separate control and partial
      peptide coverage does not establish complete sequence equivalence.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two distinct reactions have eight unit material coefficients. The issued
      Reactome:R-MTU-879281 retains free mycothiol hydrolysis, with its product corrected
      to N-acetyl-L-cysteine rather than S-acetylcysteine. RHEA:36544 separately represents
      S-conjugate hydrolysis. The neutral free-MSH equation and ionic variable-substituent
      conjugate equation each balance independently.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: The nineteen-edge candidate separates two reactions while preserving traceable
      dispositions of the former fourteen-edge graph. Eight material roles, conditional
      catalytic/cofactor scope and the original protein mapping remain explicit. The
      earlier interpretation excluding free-MSH hydrolysis and repurposing its issued
      Reactome identity is superseded by recovered primary text.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original 2015 preparation data, complete derived 2003 indexed text, independently
      checked chemical states and scoped database assertions remain distinct.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - Reactome:R-MTU-879325
- assessment_id: limits
  area: evidence
  topic: Unresolved preparation and physiological scope
  outcome: unknown
  summary: Original 2003 PDF bytes and figure pixels were not recovered; complete
    indexed transcription is explicitly a derived representation. Complete insert
    sequence, native metal occupancy and physiological free-MSH turnover remain unestablished.
    Conflicting dissociation constants are not adopted; supplementary data and historical
    Reactome originals remain limited by prior documented access.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - Reactome:R-MTU-879325
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 19 target edges,
    all 8 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - Reactome:R-MTU-879325
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Corrected reaction and annotation scope
  outcome: supported
  summary: Two distinct reactions have eight unit material coefficients. The issued
    Reactome:R-MTU-879281 retains free mycothiol hydrolysis, with its product corrected
    to N-acetyl-L-cysteine rather than S-acetylcysteine. RHEA:36544 separately represents
    S-conjugate hydrolysis. The neutral free-MSH equation and ionic variable-substituent
    conjugate equation each balance independently. Recovered complete indexed 2003
    text supports purified Mca hydrolysis of free MSH with nonlinear kinetics and
    the N-acetylcysteine product. The 2015 original nine-page paper supports condition-dependent
    metal occupancy and activity; selected Methods, Results and Table 2 were reread.
    Aerobic/anaerobic medium and iron/zinc enrichment are preparation conditions,
    not universal physiological occupancy.
  evidence_ids:
  - followup
  target_ids:
  - Reactome:R-MTU-879325
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- No original 2003 PDF bytes or figure pixels were recovered; indexed text is labelled
  as a derived representation.
- The complete expressed insert sequence and native physiological metal occupancy
  remain unestablished.
- Purified-protein free-MSH activity does not establish intracellular turnover or
  a dominant physiological pathway.
- Variable conjugate substituents and assay-dependent rates do not establish universal
  catalytic specificity or flux.
- Prior conflicting dissociation constants, supplementary-data scope and historical-source
  recovery limits remain explicit.
- Only successful library receipts establish shared publication; selected local evidence
  may remain pending Drive publication.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261211T172402Z-mycothiol-catabolism-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- The prior review remains immutable. Its support for excluding free mycothiol as
  a substrate and reassigning Reactome:R-MTU-879281 to conjugate hydrolysis is superseded
  by the recovered 2003 primary text. The corrected native graph retains free-mycothiol
  hydrolysis separately from conjugate hydrolysis.
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
