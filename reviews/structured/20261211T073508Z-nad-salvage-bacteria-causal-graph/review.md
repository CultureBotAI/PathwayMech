# Scientific self-review of bacterial source-defined PNC VI salvage graph

- Review: 20261211T073508Z-nad-salvage-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T06:06:20Z
- Finished UTC: 2026-12-11T07:35:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Six source reactions have fifty-nine evidence-bearing edges and thirty-six balanced material roles. All six cyclic handoffs match exact ionic intermediates. Reviewed E. coli PncA/PncB/NadD examples retain evidence tier; the Salmonella NMN glycohydrolase remains unidentified. The primary Foster paper explicitly leaves the non-PNC-IV fraction as PNC V, PNC VI or both, preventing a claim that this six-step route predominates.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f8fa31b6186360df84cd6ba2b5f9e4c4c7066cde.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PYRIDNUCSAL-PWY | data/pathways/nad-salvage-pathway-i-pnc-vi-cycle.yaml | maintained | NAD salvage pathway I (PNC VI cycle) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PYRIDNUCSAL-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PYRIDNUCSAL-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PYRIDNUCSAL-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PYRIDNUCSAL-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PYRIDNUCSAL-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PYRIDNUCSAL-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) =========== |
| just lint | passed | True | MetaCyc:PYRIDNUCSAL-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:PYRIDNUCSAL-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PYRIDNUCSAL-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch24/kgx | passed | True | MetaCyc:PYRIDNUCSAL-PWY | All 59 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PYRIDNUCSAL-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PYRIDNUCSAL-PWY.

Reviewed E. coli PncA P21369, PncB P18133 and NadD P0A752 are exact reference examples with distinct experimental support. PncA zinc annotation inferred from yeast homology is not promoted to measured E. coli evidence. PncB overexpression activity does not independently establish its ATP-coupling stoichiometry or His220 phosphorylation. The historical Salmonella approximately67-kDa NMN glycohydrolase and approximately120-kDa NAD-pyrophosphatase fractions have no verified protein identity. Modern E. coli NudC P32664 was inspected as a candidate but is not assigned to Salmonella pnuE or those fractions.

### Complete material chemistry

graph: supported. Targets: MetaCyc:PYRIDNUCSAL-PWY.

All forty-eight baseline edges, the exact historical MetaCyc frame, six Rhea families and chemical formulas/charges were read. Thirty-six material roles balance atoms and charge, including two hydrons in NAD hydrolysis. Six temporal links become exact chemical handoffs and six memberships carry both source-topology evidence and the original primary caveat. The source glutamine-dependent terminal reaction is retained without assigning E. coli NadE to it.

### Catalytic and cofactor evidence

evidence: supported. Targets: MetaCyc:PYRIDNUCSAL-PWY.

Foster1981 original eight page scans support NMN glycosidic cleavage through radiolabeled nicotinamide trapping, subsequent nicotinamidase conversion and NAD inhibition in partially purified Salmonella LT2-derived trpA49 fractions. Table3 reports73.2% inhibition at1mM NAD. The routine assay is37C for30minutes, distinct from the20minute product-identification trapping experiment. Historical NAD pyrophosphatase activity and Park1988 pnuE genetics retain preparation and exogenous-NAD scope. Mehl2000 directly supports E. coli NadD NaMN-to-NaAD catalysis; Wubbolts1990 abstract supports increased PncB activity after multicopy expression.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PYRIDNUCSAL-PWY.

Both whole baseline projections, all forty-eight native claims, exact frame bytes, complete reaction families and three full reference annotation projections were read. Fifty-nine curated edges include three exact protein enables relations, one preparation-scoped NadD catalysis and one unidentified-activity inhibition relation. Every material role is retained and all six pathway memberships cite the primary route caveat. Hillyard1981 PDF was only partly read and serves bounded supporting context; no complete Methods reading is claimed. Rejected reCAPTCHA/download payloads are not selected evidence.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:PYRIDNUCSAL-PWY.

Foster p1008 explicitly revises30–39% of recycling to PNC V or PNC VI or both. Its NAD pyrophosphatase fraction was not distinguished from DNA-ligase-associated activity; modern NudC/UshA identity and periplasmic location are unestablished. The NMN glycohydrolase is distinct from PncC/NMN deamidase. Rhea supplies ribose-phosphate stoichiometry beyond the trapping assay. Competitive inhibition and cellular feedback are proposals rather than structural or in vivo threshold measurements. Full PncA Methods and Park1988 full text were unavailable. PncB phosphorylation/ATP coupling and a complete glutamine-dependent Salmonella cycle are not independently measured here. NadD Figure1B/C caption/peak conflict remains explicit.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PYRIDNUCSAL-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PYRIDNUCSAL-PWY; original native source; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | All forty-eight baseline edges, the exact historical MetaCyc frame, six Rhea families and chemical formulas/charges were read. Thirty-six material roles balance atoms and charge, including two hydrons in NAD hydrolysis. Six temporal links become exact chemical handoffs and six memberships carry both source-topology evidence and the original primary caveat. The source glutamine-dependent terminal reaction is retained without assigning E. coli NadE to it. |
| identity | UniProtKB:P21369; UniProtKB:P18133; UniProtKB:P0A752; Complete exact source objects and evidence annotations. | supports | Reviewed E. coli PncA P21369, PncB P18133 and NadD P0A752 are exact reference examples with distinct experimental support. PncA zinc annotation inferred from yeast homology is not promoted to measured E. coli evidence. PncB overexpression activity does not independently establish its ATP-coupling stoichiometry or His220 phosphorylation. The historical Salmonella approximately67-kDa NMN glycohydrolase and approximately120-kDa NAD-pyrophosphatase fractions have no verified protein identity. Modern E. coli NudC P32664 was inspected as a candidate but is not assigned to Salmonella pnuE or those fractions. |
| primary | PMID:10894752; PMID:6109709; PMID:2211655; PMID:2841298; Foster1981 all original pages1002–1009 visually read, including Figures1–3 and Tables1–5; p1008 route ambiguity and p1004/p1005 timing distinction rechecked. Mehl2000 whole scientific text and Figure1 inspected as for de novo record. Wubbolts1990 PMID2211655 and Park1988 PMID2841298 original primary abstracts read; PncA PMID4399474 resolved bibliographically with no available abstract. | supports | Foster1981 original eight page scans support NMN glycosidic cleavage through radiolabeled nicotinamide trapping, subsequent nicotinamidase conversion and NAD inhibition in partially purified Salmonella LT2-derived trpA49 fractions. Table3 reports73.2% inhibition at1mM NAD. The routine assay is37C for30minutes, distinct from the20minute product-identification trapping experiment. Historical NAD pyrophosphatase activity and Park1988 pnuE genetics retain preparation and exogenous-NAD scope. Mehl2000 directly supports E. coli NadD NaMN-to-NaAD catalysis; Wubbolts1990 abstract supports increased PncB activity after multicopy expression. |
| boundaries | PMID:10894752; PMID:6109709; PMID:2211655; PMID:2841298; Foster1981 all original pages1002–1009 visually read, including Figures1–3 and Tables1–5; p1008 route ambiguity and p1004/p1005 timing distinction rechecked. Mehl2000 whole scientific text and Figure1 inspected as for de novo record. Wubbolts1990 PMID2211655 and Park1988 PMID2841298 original primary abstracts read; PncA PMID4399474 resolved bibliographically with no available abstract. | supports | Foster p1008 explicitly revises30–39% of recycling to PNC V or PNC VI or both. Its NAD pyrophosphatase fraction was not distinguished from DNA-ligase-associated activity; modern NudC/UshA identity and periplasmic location are unestablished. The NMN glycohydrolase is distinct from PncC/NMN deamidase. Rhea supplies ribose-phosphate stoichiometry beyond the trapping assay. Competitive inhibition and cellular feedback are proposals rather than structural or in vivo threshold measurements. Full PncA Methods and Park1988 full text were unavailable. PncB phosphorylation/ATP coupling and a complete glutamine-dependent Salmonella cycle are not independently measured here. NadD Figure1B/C caption/peak conflict remains explicit. |
| projection | data/pathways/nad-salvage-pathway-i-pnc-vi-cycle.yaml; pages/records/MetaCyc_PYRIDNUCSAL-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 59 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-salvage-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native MetaCyc claims major Salmonella PNC VI, but Foster data place 60–69% through PNC IV and revise the remaining fraction to V, VI or both.
- The NMN glycohydrolase is a partially purified activity without an exact sequence. It must not be renamed PncC, which performs deamidation.
- NAD diphosphatase identity and cellular localization are unresolved for the historic fractions; pnuE genetics do not justify a modern NudC/UshA identity.
- The source glutamine-dependent terminal reaction does not establish E. coli NadE glutamine use or a measured complete Salmonella cycle.
- PncA primary fulltext was unavailable; PncB overexpression supports activity but does not independently establish ATP coupling or phosphorylation mechanism.
- Mehl 2000 NadD Figure 1B/C caption-versus-peak conflict remains explicit. Historical strain/construct scope is distinct from current reference protein identity.
- Balanced topology and preparation-specific inhibition do not prove measured whole-cell flux, obligatory channeling or a common compartment.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected bacterial records were held unchanged during the required full suite. Eight exact reviewed UniProt identities were added with original source hashes; ten existing Rhea families were checked with current balanced chemistry. Seventy-three material roles and all ninety-six baseline edges remain accounted for. E. coli ammonia-dependent NadE, mycobacterial glutamine-dependent NadE and unidentified Salmonella hydrolases retain separate scope. PNC V/VI ambiguity and abstract-only evidence limits remain explicit. All prior authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T073508Z-nad-salvage-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial source-defined PNC VI salvage graph
started_at: '2026-12-11T06:06:20Z'
finished_at: '2026-12-11T07:35:08Z'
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
summary: Six source reactions have fifty-nine evidence-bearing edges and thirty-six
  balanced material roles. All six cyclic handoffs match exact ionic intermediates.
  Reviewed E. coli PncA/PncB/NadD examples retain evidence tier; the Salmonella NMN
  glycohydrolase remains unidentified. The primary Foster paper explicitly leaves
  the non-PNC-IV fraction as PNC V, PNC VI or both, preventing a claim that this six-step
  route predominates.
source:
  git_revision: f8fa31b6186360df84cd6ba2b5f9e4c4c7066cde
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5b4b35a8a6599326b239e3b5e2d577f61709ce1522c5be2db787f87926609ed5
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 4a8238e17e06189fcfb48ab17a592409bc6cb6be47598045c77144d28b7dc492
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 7624a19b572cfdfe8e702d7a0cc866d2783a629a39ca37a2bffc06d2aae010af
    role: context
  - path: data/pathways/nad-salvage-pathway-i-pnc-vi-cycle.yaml
    sha256: 5b5f7498696ee3f673ceba29692b3fbe070dd87bc87032a2b8ee9923455cc824
    role: target
  - path: research/causal_graphs/2026-12-10/nad-salvage-bacteria-sources.json
    sha256: 5295c174970945da3016211c8d32f65e71069dae8ec8fd25dedb0e4cfb31af60
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-fourth-batch-authority-additions.json
    sha256: 254e90165e6affcbe8d7e90cc18c4223289c9abda44e9a12244d123d1f3e4144
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PYRIDNUCSAL-PWY
  path: data/pathways/nad-salvage-pathway-i-pnc-vi-cycle.yaml
  label: NAD salvage pathway I (PNC VI cycle)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-salvage-pathway-i-pnc-vi-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) ===========
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch24/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch24/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 59 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PYRIDNUCSAL-PWY; original native source; Rhea142; ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: All forty-eight baseline edges, the exact historical MetaCyc frame, six
    Rhea families and chemical formulas/charges were read. Thirty-six material roles
    balance atoms and charge, including two hydrons in NAD hydrolysis. Six temporal
    links become exact chemical handoffs and six memberships carry both source-topology
    evidence and the original primary caveat. The source glutamine-dependent terminal
    reaction is retained without assigning E. coli NadE to it.
  accessed_at: '2026-12-11T07:35:08Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P21369; UniProtKB:P18133; UniProtKB:P0A752
  locator: Complete exact source objects and evidence annotations.
  summary: Reviewed E. coli PncA P21369, PncB P18133 and NadD P0A752 are exact reference
    examples with distinct experimental support. PncA zinc annotation inferred from
    yeast homology is not promoted to measured E. coli evidence. PncB overexpression
    activity does not independently establish its ATP-coupling stoichiometry or His220
    phosphorylation. The historical Salmonella approximately67-kDa NMN glycohydrolase
    and approximately120-kDa NAD-pyrophosphatase fractions have no verified protein
    identity. Modern E. coli NudC P32664 was inspected as a candidate but is not assigned
    to Salmonella pnuE or those fractions.
  accessed_at: '2026-12-11T07:35:08Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10894752; PMID:6109709; PMID:2211655; PMID:2841298
  locator: Foster1981 all original pages1002–1009 visually read, including Figures1–3
    and Tables1–5; p1008 route ambiguity and p1004/p1005 timing distinction rechecked.
    Mehl2000 whole scientific text and Figure1 inspected as for de novo record. Wubbolts1990
    PMID2211655 and Park1988 PMID2841298 original primary abstracts read; PncA PMID4399474
    resolved bibliographically with no available abstract.
  summary: Foster1981 original eight page scans support NMN glycosidic cleavage through
    radiolabeled nicotinamide trapping, subsequent nicotinamidase conversion and NAD
    inhibition in partially purified Salmonella LT2-derived trpA49 fractions. Table3
    reports73.2% inhibition at1mM NAD. The routine assay is37C for30minutes, distinct
    from the20minute product-identification trapping experiment. Historical NAD pyrophosphatase
    activity and Park1988 pnuE genetics retain preparation and exogenous-NAD scope.
    Mehl2000 directly supports E. coli NadD NaMN-to-NaAD catalysis; Wubbolts1990 abstract
    supports increased PncB activity after multicopy expression.
  accessed_at: '2026-12-11T07:35:08Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:10894752; PMID:6109709; PMID:2211655; PMID:2841298
  locator: Foster1981 all original pages1002–1009 visually read, including Figures1–3
    and Tables1–5; p1008 route ambiguity and p1004/p1005 timing distinction rechecked.
    Mehl2000 whole scientific text and Figure1 inspected as for de novo record. Wubbolts1990
    PMID2211655 and Park1988 PMID2841298 original primary abstracts read; PncA PMID4399474
    resolved bibliographically with no available abstract.
  summary: Foster p1008 explicitly revises30–39% of recycling to PNC V or PNC VI or
    both. Its NAD pyrophosphatase fraction was not distinguished from DNA-ligase-associated
    activity; modern NudC/UshA identity and periplasmic location are unestablished.
    The NMN glycohydrolase is distinct from PncC/NMN deamidase. Rhea supplies ribose-phosphate
    stoichiometry beyond the trapping assay. Competitive inhibition and cellular feedback
    are proposals rather than structural or in vivo threshold measurements. Full PncA
    Methods and Park1988 full text were unavailable. PncB phosphorylation/ATP coupling
    and a complete glutamine-dependent Salmonella cycle are not independently measured
    here. NadD Figure1B/C caption/peak conflict remains explicit.
  accessed_at: '2026-12-11T07:35:08Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/nad-salvage-pathway-i-pnc-vi-cycle.yaml; pages/records/MetaCyc_PYRIDNUCSAL-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T07:35:08Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 59 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-salvage-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T07:35:08Z'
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
  summary: Reviewed E. coli PncA P21369, PncB P18133 and NadD P0A752 are exact reference
    examples with distinct experimental support. PncA zinc annotation inferred from
    yeast homology is not promoted to measured E. coli evidence. PncB overexpression
    activity does not independently establish its ATP-coupling stoichiometry or His220
    phosphorylation. The historical Salmonella approximately67-kDa NMN glycohydrolase
    and approximately120-kDa NAD-pyrophosphatase fractions have no verified protein
    identity. Modern E. coli NudC P32664 was inspected as a candidate but is not assigned
    to Salmonella pnuE or those fractions.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All forty-eight baseline edges, the exact historical MetaCyc frame, six
    Rhea families and chemical formulas/charges were read. Thirty-six material roles
    balance atoms and charge, including two hydrons in NAD hydrolysis. Six temporal
    links become exact chemical handoffs and six memberships carry both source-topology
    evidence and the original primary caveat. The source glutamine-dependent terminal
    reaction is retained without assigning E. coli NadE to it.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Foster1981 original eight page scans support NMN glycosidic cleavage through
    radiolabeled nicotinamide trapping, subsequent nicotinamidase conversion and NAD
    inhibition in partially purified Salmonella LT2-derived trpA49 fractions. Table3
    reports73.2% inhibition at1mM NAD. The routine assay is37C for30minutes, distinct
    from the20minute product-identification trapping experiment. Historical NAD pyrophosphatase
    activity and Park1988 pnuE genetics retain preparation and exogenous-NAD scope.
    Mehl2000 directly supports E. coli NadD NaMN-to-NaAD catalysis; Wubbolts1990 abstract
    supports increased PncB activity after multicopy expression.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Both whole baseline projections, all forty-eight native claims, exact frame
    bytes, complete reaction families and three full reference annotation projections
    were read. Fifty-nine curated edges include three exact protein enables relations,
    one preparation-scoped NadD catalysis and one unidentified-activity inhibition
    relation. Every material role is retained and all six pathway memberships cite
    the primary route caveat. Hillyard1981 PDF was only partly read and serves bounded
    supporting context; no complete Methods reading is claimed. Rejected reCAPTCHA/download
    payloads are not selected evidence.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Broad bacterial source chemistry has exact E. coli protein examples and
      separate Salmonella LT2-derived fraction/genetic evidence. They are not combined
      into an experimentally demonstrated pathway in one strain or compartment. The
      glutamine-dependent diagram does not imply glutamine use by E. coli NadE.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All forty-eight baseline edges, the exact historical MetaCyc frame, six
      Rhea families and chemical formulas/charges were read. Thirty-six material roles
      balance atoms and charge, including two hydrons in NAD hydrolysis. Six temporal
      links become exact chemical handoffs and six memberships carry both source-topology
      evidence and the original primary caveat. The source glutamine-dependent terminal
      reaction is retained without assigning E. coli NadE to it.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both whole baseline projections, all forty-eight native claims, exact frame
      bytes, complete reaction families and three full reference annotation projections
      were read. Fifty-nine curated edges include three exact protein enables relations,
      one preparation-scoped NadD catalysis and one unidentified-activity inhibition
      relation. Every material role is retained and all six pathway memberships cite
      the primary route caveat. Hillyard1981 PDF was only partly read and serves bounded
      supporting context; no complete Methods reading is claimed. Rejected reCAPTCHA/download
      payloads are not selected evidence.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated assertions, reviewed homology, primary genetics/biochemistry
      and proposed mechanisms remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Foster p1008 explicitly revises30–39% of recycling to PNC V or PNC VI or
    both. Its NAD pyrophosphatase fraction was not distinguished from DNA-ligase-associated
    activity; modern NudC/UshA identity and periplasmic location are unestablished.
    The NMN glycohydrolase is distinct from PncC/NMN deamidase. Rhea supplies ribose-phosphate
    stoichiometry beyond the trapping assay. Competitive inhibition and cellular feedback
    are proposals rather than structural or in vivo threshold measurements. Full PncA
    Methods and Park1988 full text were unavailable. PncB phosphorylation/ATP coupling
    and a complete glutamine-dependent Salmonella cycle are not independently measured
    here. NadD Figure1B/C caption/peak conflict remains explicit.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PYRIDNUCSAL-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Native MetaCyc claims major Salmonella PNC VI, but Foster data place 60–69% through
  PNC IV and revise the remaining fraction to V, VI or both.
- The NMN glycohydrolase is a partially purified activity without an exact sequence.
  It must not be renamed PncC, which performs deamidation.
- NAD diphosphatase identity and cellular localization are unresolved for the historic
  fractions; pnuE genetics do not justify a modern NudC/UshA identity.
- The source glutamine-dependent terminal reaction does not establish E. coli NadE
  glutamine use or a measured complete Salmonella cycle.
- PncA primary fulltext was unavailable; PncB overexpression supports activity but
  does not independently establish ATP coupling or phosphorylation mechanism.
- Mehl 2000 NadD Figure 1B/C caption-versus-peak conflict remains explicit. Historical
  strain/construct scope is distinct from current reference protein identity.
- Balanced topology and preparation-specific inhibition do not prove measured whole-cell
  flux, obligatory channeling or a common compartment.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected bacterial records were held unchanged during the required full suite.
  Eight exact reviewed UniProt identities were added with original source hashes;
  ten existing Rhea families were checked with current balanced chemistry. Seventy-three
  material roles and all ninety-six baseline edges remain accounted for. E. coli ammonia-dependent
  NadE, mycobacterial glutamine-dependent NadE and unidentified Salmonella hydrolases
  retain separate scope. PNC V/VI ambiguity and abstract-only evidence limits remain
  explicit. All prior authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
