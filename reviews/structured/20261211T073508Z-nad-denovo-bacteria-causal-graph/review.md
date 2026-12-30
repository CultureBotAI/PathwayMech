# Scientific self-review of bacterial aspartate-to-NAD causal graph

- Review: 20261211T073508Z-nad-denovo-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T06:06:15Z
- Finished UTC: 2026-12-11T07:35:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Six source reactions have seventy evidence-bearing edges and thirty-seven balanced material roles. Exact E. coli NadB/NadA/NadC/NadD/NadE and M. tuberculosis NadE examples retain organism and preparation scope. FAD, iron-sulfur and inhibition evidence is explicit; ammonia-dependent and glutamine-dependent amidation remain distinct alternatives.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f8fa31b6186360df84cd6ba2b5f9e4c4c7066cde.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PYRIDNUCSYN-PWY | data/pathways/nad-de-novo-biosynthesis-i-from-aspartate.yaml | maintained | NAD de novo biosynthesis I (from aspartate) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PYRIDNUCSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PYRIDNUCSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PYRIDNUCSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PYRIDNUCSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PYRIDNUCSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PYRIDNUCSYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) =========== |
| just lint | passed | True | MetaCyc:PYRIDNUCSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:PYRIDNUCSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PYRIDNUCSYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch24/kgx | passed | True | MetaCyc:PYRIDNUCSYN-PWY | All 70 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PYRIDNUCSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PYRIDNUCSYN-PWY.

Complete relevant scientific annotations were read for reviewed E. coli K12 NadB P10902, NadA P11458, NadC P30011, NadD P0A752 and NadE P18843, plus H37Rv NadE P9WJJ3. Current reference proteins are not silently equated to historical assay constructs. Mehl used E. coli B-derived pCLK1040 in Tuner(DE3); Willison used HB101 with pAP112; the M. tuberculosis mutagenesis abstract reports Origami(DE3). The current mycobacterial reference has 679 residues; the historical construct is not fully resolved.

### Complete material chemistry

graph: supported. Targets: MetaCyc:PYRIDNUCSYN-PWY.

All forty-eight baseline edges, the full source pathway frame, six complete Rhea families and relevant ChEBI formulas/charges were read. Thirty-seven material roles balance atoms and charge, including two waters from quinolinate synthesis and two consumed hydrons in reverse-oriented Rhea12735. Five temporal links become exact shared-intermediate handoffs. Six source pathway memberships retain source-defined scope; alternative terminal enzymes are not a complex or measured common pathway flux.

### Catalytic and cofactor evidence

evidence: supported. Targets: MetaCyc:PYRIDNUCSYN-PWY.

Nasu1982 primary abstract supports purified FAD-dependent NadB and NAD inhibition competitive with FAD. Saunders2005 and Rousset2008 abstracts support anaerobically purified NadA, one [4Fe-4S] cluster per polypeptide and C113/C200/C297 ligands. Cao1995 abstract supports purified NadC, ordered MgPRPP/quinolinate kinetics and NaMN inhibition competitive with PRPP. Mehl2000 full scientific text and original Figure1 support NadD NaMN-to-NaAD catalysis. Willison1994 original three-page scans establish purified E. coli NadE ammonia dependence and show that apparent glutamine activity matches spontaneous ammonia release. Mycobacterial mutagenesis and structural abstracts separately support glutamine use, coupling and a proposed catalytic triad/tunnel.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PYRIDNUCSYN-PWY.

Both whole baseline projections, every native edge, complete exact reaction families and all relevant reference protein annotations were inspected. Every native role is retained or explicitly refined; seventy curated edges include six primary catalytic relations, two cofactor relations and two inhibition relations. The freshly obtained de novo MetaCyc frame differs from the historical baseline hash; both originals and the comparison are retained. Unavailable full texts and rejected challenge/download pages remain access limitations, not evidence.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:PYRIDNUCSYN-PWY.

Abstract-only studies do not provide complete purification recipes or construct sequences. NadA C291/C294 redox cysteines are not assigned as cluster ligands. NadC residue119 sequence discrepancy remains explicit. Mehl Figure1B/C caption substrate labels conflict with plotted product peaks, so no B/C quantitative comparison is inferred; product identity and competition evidence remain usable. E. coli NadE apparent glutamine turnover does not establish an additional subunit or glutamine-dependent function. Mycobacterial triad atomic roles remain proposed and the historical construct identity is incomplete. Fumarate is an alternative NadB acceptor outside the selected oxygen reaction. No universal bacterial flux, fixed complex or compartment is inferred.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PYRIDNUCSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PYRIDNUCSYN-PWY; original native source; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | All forty-eight baseline edges, the full source pathway frame, six complete Rhea families and relevant ChEBI formulas/charges were read. Thirty-seven material roles balance atoms and charge, including two waters from quinolinate synthesis and two consumed hydrons in reverse-oriented Rhea12735. Five temporal links become exact shared-intermediate handoffs. Six source pathway memberships retain source-defined scope; alternative terminal enzymes are not a complex or measured common pathway flux. |
| identity | UniProtKB:P10902; UniProtKB:P11458; UniProtKB:P30011; UniProtKB:P18843; UniProtKB:P9WJJ3; UniProtKB:P0A752; Complete exact source objects and evidence annotations. | supports | Complete relevant scientific annotations were read for reviewed E. coli K12 NadB P10902, NadA P11458, NadC P30011, NadD P0A752 and NadE P18843, plus H37Rv NadE P9WJJ3. Current reference proteins are not silently equated to historical assay constructs. Mehl used E. coli B-derived pCLK1040 in Tuner(DE3); Willison used HB101 with pAP112; the M. tuberculosis mutagenesis abstract reports Origami(DE3). The current mycobacterial reference has 679 residues; the historical construct is not fully resolved. |
| primary | PMID:10894752; PMID:7033218; PMID:15898769; PMID:18674537; PMID:8561507; PMID:15748981; PMID:19270703; PMID:8195100; Original Europe PMC primary abstracts for PMID7033218,15898769,18674537,8561507,15748981,19270703 read. Complete Mehl2000 PMC scientific main text, Methods/Results and Figure1 caption read through preserved Tavily extraction; original Figure1 pixels inspected. Willison1994 original pages3400–3402 visually read, including Table1 and p3401 purified-enzyme experiment. No inaccessible mycobacterial full Methods claimed read. | supports | Nasu1982 primary abstract supports purified FAD-dependent NadB and NAD inhibition competitive with FAD. Saunders2005 and Rousset2008 abstracts support anaerobically purified NadA, one [4Fe-4S] cluster per polypeptide and C113/C200/C297 ligands. Cao1995 abstract supports purified NadC, ordered MgPRPP/quinolinate kinetics and NaMN inhibition competitive with PRPP. Mehl2000 full scientific text and original Figure1 support NadD NaMN-to-NaAD catalysis. Willison1994 original three-page scans establish purified E. coli NadE ammonia dependence and show that apparent glutamine activity matches spontaneous ammonia release. Mycobacterial mutagenesis and structural abstracts separately support glutamine use, coupling and a proposed catalytic triad/tunnel. |
| boundaries | PMID:10894752; PMID:7033218; PMID:15898769; PMID:18674537; PMID:8561507; PMID:15748981; PMID:19270703; PMID:8195100; Original Europe PMC primary abstracts for PMID7033218,15898769,18674537,8561507,15748981,19270703 read. Complete Mehl2000 PMC scientific main text, Methods/Results and Figure1 caption read through preserved Tavily extraction; original Figure1 pixels inspected. Willison1994 original pages3400–3402 visually read, including Table1 and p3401 purified-enzyme experiment. No inaccessible mycobacterial full Methods claimed read. | supports | Abstract-only studies do not provide complete purification recipes or construct sequences. NadA C291/C294 redox cysteines are not assigned as cluster ligands. NadC residue119 sequence discrepancy remains explicit. Mehl Figure1B/C caption substrate labels conflict with plotted product peaks, so no B/C quantitative comparison is inferred; product identity and competition evidence remain usable. E. coli NadE apparent glutamine turnover does not establish an additional subunit or glutamine-dependent function. Mycobacterial triad atomic roles remain proposed and the historical construct identity is incomplete. Fumarate is an alternative NadB acceptor outside the selected oxygen reaction. No universal bacterial flux, fixed complex or compartment is inferred. |
| projection | data/pathways/nad-de-novo-biosynthesis-i-from-aspartate.yaml; pages/records/MetaCyc_PYRIDNUCSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 70 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-denovo-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Several selected primaries were accessible only as abstracts; exact constructs, assay recipes and complete sequences remain unresolved where stated.
- NadB unstable intermediate identity was inferred from decay/coupled chemistry; oxygen is only the selected reaction variant.
- NadA cluster occupancy is preparation-specific and cluster mutants do not independently prove elementary chemistry or a fixed oligomer.
- Mehl 2000 Figure 1B/C caption assignments conflict with their peak labels; quantitative comparison uses text and competition observations instead.
- Purified E. coli NadE does not demonstrate direct glutamine use; M. tuberculosis domain mutagenesis supports function without proving every proposed atomic step.
- Historical MetaCyc source bytes differ from the fresh 22.5 denovo frame; original baseline hash remains explicit. Generic bacterial scope does not assert universal conservation.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected bacterial records were held unchanged during the required full suite. Eight exact reviewed UniProt identities were added with original source hashes; ten existing Rhea families were checked with current balanced chemistry. Seventy-three material roles and all ninety-six baseline edges remain accounted for. E. coli ammonia-dependent NadE, mycobacterial glutamine-dependent NadE and unidentified Salmonella hydrolases retain separate scope. PNC V/VI ambiguity and abstract-only evidence limits remain explicit. All prior authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T073508Z-nad-denovo-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial aspartate-to-NAD causal graph
started_at: '2026-12-11T06:06:15Z'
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
summary: Six source reactions have seventy evidence-bearing edges and thirty-seven
  balanced material roles. Exact E. coli NadB/NadA/NadC/NadD/NadE and M. tuberculosis
  NadE examples retain organism and preparation scope. FAD, iron-sulfur and inhibition
  evidence is explicit; ammonia-dependent and glutamine-dependent amidation remain
  distinct alternatives.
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
  - path: data/pathways/nad-de-novo-biosynthesis-i-from-aspartate.yaml
    sha256: 6c0b89aeb49e3270f1925c960af06e2c09dc4b5a1b11546f2f594e0390eeaf6d
    role: target
  - path: research/causal_graphs/2026-12-10/nad-denovo-bacteria-sources.json
    sha256: a2c443206654adc5c70522acc23e570587cb67df95b4ce879134b71c5e6eef14
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-fourth-batch-authority-additions.json
    sha256: 254e90165e6affcbe8d7e90cc18c4223289c9abda44e9a12244d123d1f3e4144
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PYRIDNUCSYN-PWY
  path: data/pathways/nad-de-novo-biosynthesis-i-from-aspartate.yaml
  label: NAD de novo biosynthesis I (from aspartate)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-de-novo-biosynthesis-i-from-aspartate.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 4339.34s (1:12:19) ===========
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch24/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch24/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 70 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PYRIDNUCSYN-PWY; original native source; Rhea142; ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: All forty-eight baseline edges, the full source pathway frame, six complete
    Rhea families and relevant ChEBI formulas/charges were read. Thirty-seven material
    roles balance atoms and charge, including two waters from quinolinate synthesis
    and two consumed hydrons in reverse-oriented Rhea12735. Five temporal links become
    exact shared-intermediate handoffs. Six source pathway memberships retain source-defined
    scope; alternative terminal enzymes are not a complex or measured common pathway
    flux.
  accessed_at: '2026-12-11T07:35:08Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P10902; UniProtKB:P11458; UniProtKB:P30011; UniProtKB:P18843;
    UniProtKB:P9WJJ3; UniProtKB:P0A752
  locator: Complete exact source objects and evidence annotations.
  summary: Complete relevant scientific annotations were read for reviewed E. coli
    K12 NadB P10902, NadA P11458, NadC P30011, NadD P0A752 and NadE P18843, plus H37Rv
    NadE P9WJJ3. Current reference proteins are not silently equated to historical
    assay constructs. Mehl used E. coli B-derived pCLK1040 in Tuner(DE3); Willison
    used HB101 with pAP112; the M. tuberculosis mutagenesis abstract reports Origami(DE3).
    The current mycobacterial reference has 679 residues; the historical construct
    is not fully resolved.
  accessed_at: '2026-12-11T07:35:08Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10894752; PMID:7033218; PMID:15898769; PMID:18674537; PMID:8561507;
    PMID:15748981; PMID:19270703; PMID:8195100
  locator: Original Europe PMC primary abstracts for PMID7033218,15898769,18674537,8561507,15748981,19270703
    read. Complete Mehl2000 PMC scientific main text, Methods/Results and Figure1
    caption read through preserved Tavily extraction; original Figure1 pixels inspected.
    Willison1994 original pages3400–3402 visually read, including Table1 and p3401
    purified-enzyme experiment. No inaccessible mycobacterial full Methods claimed
    read.
  summary: Nasu1982 primary abstract supports purified FAD-dependent NadB and NAD
    inhibition competitive with FAD. Saunders2005 and Rousset2008 abstracts support
    anaerobically purified NadA, one [4Fe-4S] cluster per polypeptide and C113/C200/C297
    ligands. Cao1995 abstract supports purified NadC, ordered MgPRPP/quinolinate kinetics
    and NaMN inhibition competitive with PRPP. Mehl2000 full scientific text and original
    Figure1 support NadD NaMN-to-NaAD catalysis. Willison1994 original three-page
    scans establish purified E. coli NadE ammonia dependence and show that apparent
    glutamine activity matches spontaneous ammonia release. Mycobacterial mutagenesis
    and structural abstracts separately support glutamine use, coupling and a proposed
    catalytic triad/tunnel.
  accessed_at: '2026-12-11T07:35:08Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:10894752; PMID:7033218; PMID:15898769; PMID:18674537; PMID:8561507;
    PMID:15748981; PMID:19270703; PMID:8195100
  locator: Original Europe PMC primary abstracts for PMID7033218,15898769,18674537,8561507,15748981,19270703
    read. Complete Mehl2000 PMC scientific main text, Methods/Results and Figure1
    caption read through preserved Tavily extraction; original Figure1 pixels inspected.
    Willison1994 original pages3400–3402 visually read, including Table1 and p3401
    purified-enzyme experiment. No inaccessible mycobacterial full Methods claimed
    read.
  summary: Abstract-only studies do not provide complete purification recipes or construct
    sequences. NadA C291/C294 redox cysteines are not assigned as cluster ligands.
    NadC residue119 sequence discrepancy remains explicit. Mehl Figure1B/C caption
    substrate labels conflict with plotted product peaks, so no B/C quantitative comparison
    is inferred; product identity and competition evidence remain usable. E. coli
    NadE apparent glutamine turnover does not establish an additional subunit or glutamine-dependent
    function. Mycobacterial triad atomic roles remain proposed and the historical
    construct identity is incomplete. Fumarate is an alternative NadB acceptor outside
    the selected oxygen reaction. No universal bacterial flux, fixed complex or compartment
    is inferred.
  accessed_at: '2026-12-11T07:35:08Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/nad-de-novo-biosynthesis-i-from-aspartate.yaml; pages/records/MetaCyc_PYRIDNUCSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T07:35:08Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 70 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-denovo-bacteria-sources.json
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
  summary: Complete relevant scientific annotations were read for reviewed E. coli
    K12 NadB P10902, NadA P11458, NadC P30011, NadD P0A752 and NadE P18843, plus H37Rv
    NadE P9WJJ3. Current reference proteins are not silently equated to historical
    assay constructs. Mehl used E. coli B-derived pCLK1040 in Tuner(DE3); Willison
    used HB101 with pAP112; the M. tuberculosis mutagenesis abstract reports Origami(DE3).
    The current mycobacterial reference has 679 residues; the historical construct
    is not fully resolved.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All forty-eight baseline edges, the full source pathway frame, six complete
    Rhea families and relevant ChEBI formulas/charges were read. Thirty-seven material
    roles balance atoms and charge, including two waters from quinolinate synthesis
    and two consumed hydrons in reverse-oriented Rhea12735. Five temporal links become
    exact shared-intermediate handoffs. Six source pathway memberships retain source-defined
    scope; alternative terminal enzymes are not a complex or measured common pathway
    flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Nasu1982 primary abstract supports purified FAD-dependent NadB and NAD
    inhibition competitive with FAD. Saunders2005 and Rousset2008 abstracts support
    anaerobically purified NadA, one [4Fe-4S] cluster per polypeptide and C113/C200/C297
    ligands. Cao1995 abstract supports purified NadC, ordered MgPRPP/quinolinate kinetics
    and NaMN inhibition competitive with PRPP. Mehl2000 full scientific text and original
    Figure1 support NadD NaMN-to-NaAD catalysis. Willison1994 original three-page
    scans establish purified E. coli NadE ammonia dependence and show that apparent
    glutamine activity matches spontaneous ammonia release. Mycobacterial mutagenesis
    and structural abstracts separately support glutamine use, coupling and a proposed
    catalytic triad/tunnel.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Both whole baseline projections, every native edge, complete exact reaction
    families and all relevant reference protein annotations were inspected. Every
    native role is retained or explicitly refined; seventy curated edges include six
    primary catalytic relations, two cofactor relations and two inhibition relations.
    The freshly obtained de novo MetaCyc frame differs from the historical baseline
    hash; both originals and the comparison are retained. Unavailable full texts and
    rejected challenge/download pages remain access limitations, not evidence.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Broad bacterial pathway scope is illustrated by exact E. coli reference
      proteins and a separate M. tuberculosis H37Rv glutamine-dependent NadE. Historical
      E. coli B, K12-derived experimental strains and heterologous expression hosts
      remain distinguished. The mycobacterial example does not imply a complete Salmonella
      PNC VI route.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All forty-eight baseline edges, the full source pathway frame, six complete
      Rhea families and relevant ChEBI formulas/charges were read. Thirty-seven material
      roles balance atoms and charge, including two waters from quinolinate synthesis
      and two consumed hydrons in reverse-oriented Rhea12735. Five temporal links
      become exact shared-intermediate handoffs. Six source pathway memberships retain
      source-defined scope; alternative terminal enzymes are not a complex or measured
      common pathway flux.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both whole baseline projections, every native edge, complete exact reaction
      families and all relevant reference protein annotations were inspected. Every
      native role is retained or explicitly refined; seventy curated edges include
      six primary catalytic relations, two cofactor relations and two inhibition relations.
      The freshly obtained de novo MetaCyc frame differs from the historical baseline
      hash; both originals and the comparison are retained. Unavailable full texts
      and rejected challenge/download pages remain access limitations, not evidence.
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
  - MetaCyc:PYRIDNUCSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Abstract-only studies do not provide complete purification recipes or construct
    sequences. NadA C291/C294 redox cysteines are not assigned as cluster ligands.
    NadC residue119 sequence discrepancy remains explicit. Mehl Figure1B/C caption
    substrate labels conflict with plotted product peaks, so no B/C quantitative comparison
    is inferred; product identity and competition evidence remain usable. E. coli
    NadE apparent glutamine turnover does not establish an additional subunit or glutamine-dependent
    function. Mycobacterial triad atomic roles remain proposed and the historical
    construct identity is incomplete. Fumarate is an alternative NadB acceptor outside
    the selected oxygen reaction. No universal bacterial flux, fixed complex or compartment
    is inferred.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PYRIDNUCSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Several selected primaries were accessible only as abstracts; exact constructs,
  assay recipes and complete sequences remain unresolved where stated.
- NadB unstable intermediate identity was inferred from decay/coupled chemistry; oxygen
  is only the selected reaction variant.
- NadA cluster occupancy is preparation-specific and cluster mutants do not independently
  prove elementary chemistry or a fixed oligomer.
- Mehl 2000 Figure 1B/C caption assignments conflict with their peak labels; quantitative
  comparison uses text and competition observations instead.
- Purified E. coli NadE does not demonstrate direct glutamine use; M. tuberculosis
  domain mutagenesis supports function without proving every proposed atomic step.
- Historical MetaCyc source bytes differ from the fresh 22.5 denovo frame; original
  baseline hash remains explicit. Generic bacterial scope does not assert universal
  conservation.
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
