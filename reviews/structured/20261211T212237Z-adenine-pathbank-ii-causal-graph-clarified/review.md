# Scientific self-review of E. coli adenine and adenosine salvage II

- Review: 20261211T212237Z-adenine-pathbank-ii-causal-graph-clarified
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T21:22:37Z
- Finished UTC: 2026-12-11T21:22:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

60 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base fb30eb7799b71edadd65603f7c71be3b1ff2aca2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002083 | data/pathways/adenine-and-adenosine-salvage-ii.yaml | maintained | Adenine and Adenosine Salvage II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002083 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002083 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002083 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002083 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002083 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002083 | ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) =========== |
| just lint | passed | True | PathBank:SMP0002083 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002083 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002083 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch47/kgx | passed | True | PathBank:SMP0002083 | All 60 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002083 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0002083.

The exact recovered PathBank OWL, historical NCBI Gene XML and current reviewed proteins identify DeoD, Add, Gsk, AdeP/PurP/yieG and PurR. Gene 948224/b3714/P31466 and Gene 945851/b1623/P22333 retain MG1655 reference scope. Source taxon 679895 versus K-12 wording is not used as assay-strain evidence. Gsk JM109 untagged, BL21(DE3) traceless SUMO-cleaved and GSH-scar crystal preparations are distinct.

### Balanced chemistry and material handoffs

graph: supported. Targets: PathBank:SMP0002083.

Three directed equations and 14 material roles independently balance using Rhea 142 and ChEBI 255. Three handoffs include import and consecutive salvage. Source proton transport coefficients do not establish a measured coupling ratio. The recovered OWL explicitly labels Cytoplasm IMP as SubPathwayInput, preserving the opaque Aspartate Metabolism boundary without an invented Cytosol-to-Cytoplasm reaction.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: PathBank:SMP0002083.

Original Gsk biochemical studies directly support inosine phosphorylation and preparation-specific dimer assembly. GDP cleanup controls coupled-reporter inhibition; GDP/ppGpp shift assembly in concentration-dependent assays. Crystallographic K association has a distinct construct qualifier. The 1979 mutant table retains residual inosine kinase activity. AdeP uptake uses BAD-tagged PurP in JW3692; MG1655 PurR occupancy and transcript data support conditional adeP repression and indirect adenine-induced add transcription.

### Source and graph coverage

completeness: supported. Targets: PathBank:SMP0002083.

All 59 original edge endpoints, source mappings, reactions and participants remain; one Gsk potassium association is added and K is typed as cofactor. Three component coefficients and all 168 native RDF objects were checked. Unsupported assay-taxon assignments are removed. Unrecovered PWML is excluded from active citations; the same input edge remains supported directly by exact OWL.

### Remaining source and physiological limits

evidence: unknown. Targets: PathBank:SMP0002083.

The 1995 Gsk abstract does not report K/Cu/Zn effects, which remain reviewed-source annotations. The 2000 GTP experiment uses guanosine and is not introduced as an inosine-specific edge. DeoD historical preparation equivalence, Add native assembly/zinc occupancy and transporter proton ratio remain unresolved. Only seven selected PurR supplemental pages were read; the 1983 transport study is abstract-only.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002083.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P0AEW6; UniProtKB:P31466; UniProtKB:P0ACP7; MetaCyc:DEOD-CPLX; MetaCyc:CPLX0-322; MetaCyc:PC00033; Entrez:948224; Entrez:945851; PathBank:SMP0002083; RHEA:27644; RHEA:24409; RHEA:21141; PMID:32857952; PMID:24214977; PMID:21572102; PMID:30337572; PMID:765747; PMID:6198438; MetaCyc:GSK-MONOMER; MetaCyc:PD00219; RHEA:21140; RHEA:24408; RHEA:27642; PMID:10879466; PMID:7665468; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three directed equations and 14 material roles independently balance using Rhea 142 and ChEBI 255. Three handoffs include import and consecutive salvage. Source proton transport coefficients do not establish a measured coupling ratio. The recovered OWL explicitly labels Cytoplasm IMP as SubPathwayInput, preserving the opaque Aspartate Metabolism boundary without an invented Cytosol-to-Cytoplasm reaction. |
| identity | UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P0AEW6; UniProtKB:P31466; UniProtKB:P0ACP7; MetaCyc:DEOD-CPLX; MetaCyc:CPLX0-322; MetaCyc:PC00033; Entrez:948224; Entrez:945851; PathBank:SMP0002083; RHEA:27644; RHEA:24409; RHEA:21141; PMID:32857952; PMID:24214977; PMID:21572102; PMID:30337572; PMID:765747; PMID:6198438; MetaCyc:GSK-MONOMER; MetaCyc:PD00219; RHEA:21140; RHEA:24408; RHEA:27642; PMID:10879466; PMID:7665468; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The exact recovered PathBank OWL, historical NCBI Gene XML and current reviewed proteins identify DeoD, Add, Gsk, AdeP/PurP/yieG and PurR. Gene 948224/b3714/P31466 and Gene 945851/b1623/P22333 retain MG1655 reference scope. Source taxon 679895 versus K-12 wording is not used as assay-strain evidence. Gsk JM109 untagged, BL21(DE3) traceless SUMO-cleaved and GSH-scar crystal preparations are distinct. |
| primary | UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P0AEW6; UniProtKB:P31466; UniProtKB:P0ACP7; MetaCyc:DEOD-CPLX; MetaCyc:CPLX0-322; MetaCyc:PC00033; Entrez:948224; Entrez:945851; PathBank:SMP0002083; RHEA:27644; RHEA:24409; RHEA:21141; PMID:32857952; PMID:24214977; PMID:21572102; PMID:30337572; PMID:765747; PMID:6198438; MetaCyc:GSK-MONOMER; MetaCyc:PD00219; RHEA:21140; RHEA:24408; RHEA:27642; PMID:10879466; PMID:7665468; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Original Gsk biochemical studies directly support inosine phosphorylation and preparation-specific dimer assembly. GDP cleanup controls coupled-reporter inhibition; GDP/ppGpp shift assembly in concentration-dependent assays. Crystallographic K association has a distinct construct qualifier. The 1979 mutant table retains residual inosine kinase activity. AdeP uptake uses BAD-tagged PurP in JW3692; MG1655 PurR occupancy and transcript data support conditional adeP repression and indirect adenine-induced add transcription. |
| boundaries | UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P0AEW6; UniProtKB:P31466; UniProtKB:P0ACP7; MetaCyc:DEOD-CPLX; MetaCyc:CPLX0-322; MetaCyc:PC00033; Entrez:948224; Entrez:945851; PathBank:SMP0002083; RHEA:27644; RHEA:24409; RHEA:21141; PMID:32857952; PMID:24214977; PMID:21572102; PMID:30337572; PMID:765747; PMID:6198438; MetaCyc:GSK-MONOMER; MetaCyc:PD00219; RHEA:21140; RHEA:24408; RHEA:27642; PMID:10879466; PMID:7665468; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 1995 Gsk abstract does not report K/Cu/Zn effects, which remain reviewed-source annotations. The 2000 GTP experiment uses guanosine and is not introduced as an inosine-specific edge. DeoD historical preparation equivalence, Add native assembly/zinc occupancy and transporter proton ratio remain unresolved. Only seven selected PurR supplemental pages were read; the 1983 transport study is abstract-only. |
| projection | data/pathways/adenine-and-adenosine-salvage-ii.yaml; pages/records/PathBank_SMP0002083.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 60 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenine-pathbank-ii-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1995 Gsk abstract does not report K/Cu/Zn effects, which remain reviewed-source annotations. The 2000 GTP experiment uses guanosine and is not introduced as an inosine-specific edge. DeoD historical preparation equivalence, Add native assembly/zinc occupancy and transporter proton ratio remain unresolved. Only seven selected PurR supplemental pages were read; the 1983 transport study is abstract-only.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 112 original edges are retained, with one construct-specific Gsk potassium relation added. Nine equations and 47 material roles independently balance; nine handoffs and four assembly coefficients retain source scope. The recovered PathBank OWL directly labels its opaque IMP input. Gsk assay, crystal, inhibition and transcriptional regulation evidence remains conditional. Rut net chemistry, explicit intermediates, coupled RutC measurements, spontaneous reactions, YdfG structure and inferred RutE are distinguished. Source access, construct and growth-condition limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.
- This observation corrects spacing in the linked predecessor. The complete preceding assessment and unchanged input hashes were rechecked; no maintained record, verdict or test result changed. The predecessor remains immutable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T212237Z-adenine-pathbank-ii-causal-graph-clarified
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli adenine and adenosine salvage II
started_at: '2026-12-11T21:22:37Z'
finished_at: '2026-12-11T21:22:37Z'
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
summary: 60 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: fb30eb7799b71edadd65603f7c71be3b1ff2aca2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5ed4013830212cfe9516cdd686fed67bfbeeb436f540aac30dfe8979643b40e8
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 562995f653c7f3eb947f59963d4846bc108a3a34f7759d185e842f5c8abee3fb
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a63e58419486ce657b80345c694cc35c467095d1676ec007162df49323b33529
    role: context
  - path: data/pathways/adenine-and-adenosine-salvage-ii.yaml
    sha256: 2d735560de571198c7e05d20b3adcb08cab752466fadf708b6de99c65c443f24
    role: target
  - path: research/causal_graphs/2026-12-10/adenine-pathbank-ii-sources.json
    sha256: 8234f4d72a6bda1e46dfb0994694d4d333be6235fbbe91d3d4aca72f051b70f4
    role: context
  - path: research/causal_graphs/2026-12-10/forty-seventh-batch-authority-additions.json
    sha256: 120165aab0027b9818c6a2aa2c1d10e8823f6613ba7ac72e3618af7f131615a8
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0002083
  path: data/pathways/adenine-and-adenosine-salvage-ii.yaml
  label: Adenine and Adenosine Salvage II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenine-and-adenosine-salvage-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002083
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) ===========
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch47/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch47/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 60 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002083
evidence:
- evidence_id: native
  kind: database
  reference: UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P0AEW6; UniProtKB:P31466;
    UniProtKB:P0ACP7; MetaCyc:DEOD-CPLX; MetaCyc:CPLX0-322; MetaCyc:PC00033; Entrez:948224;
    Entrez:945851; PathBank:SMP0002083; RHEA:27644; RHEA:24409; RHEA:21141; PMID:32857952;
    PMID:24214977; PMID:21572102; PMID:30337572; PMID:765747; PMID:6198438; MetaCyc:GSK-MONOMER;
    MetaCyc:PD00219; RHEA:21140; RHEA:24408; RHEA:27642; PMID:10879466; PMID:7665468
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three directed equations and 14 material roles independently balance using
    Rhea 142 and ChEBI 255. Three handoffs include import and consecutive salvage.
    Source proton transport coefficients do not establish a measured coupling ratio.
    The recovered OWL explicitly labels Cytoplasm IMP as SubPathwayInput, preserving
    the opaque Aspartate Metabolism boundary without an invented Cytosol-to-Cytoplasm
    reaction.
  accessed_at: '2026-12-11T21:21:14Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P0AEW6; UniProtKB:P31466;
    UniProtKB:P0ACP7; MetaCyc:DEOD-CPLX; MetaCyc:CPLX0-322; MetaCyc:PC00033; Entrez:948224;
    Entrez:945851; PathBank:SMP0002083; RHEA:27644; RHEA:24409; RHEA:21141; PMID:32857952;
    PMID:24214977; PMID:21572102; PMID:30337572; PMID:765747; PMID:6198438; MetaCyc:GSK-MONOMER;
    MetaCyc:PD00219; RHEA:21140; RHEA:24408; RHEA:27642; PMID:10879466; PMID:7665468
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The exact recovered PathBank OWL, historical NCBI Gene XML and current
    reviewed proteins identify DeoD, Add, Gsk, AdeP/PurP/yieG and PurR. Gene 948224/b3714/P31466
    and Gene 945851/b1623/P22333 retain MG1655 reference scope. Source taxon 679895
    versus K-12 wording is not used as assay-strain evidence. Gsk JM109 untagged,
    BL21(DE3) traceless SUMO-cleaved and GSH-scar crystal preparations are distinct.
  accessed_at: '2026-12-11T21:21:14Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P0AEW6; UniProtKB:P31466;
    UniProtKB:P0ACP7; MetaCyc:DEOD-CPLX; MetaCyc:CPLX0-322; MetaCyc:PC00033; Entrez:948224;
    Entrez:945851; PathBank:SMP0002083; RHEA:27644; RHEA:24409; RHEA:21141; PMID:32857952;
    PMID:24214977; PMID:21572102; PMID:30337572; PMID:765747; PMID:6198438; MetaCyc:GSK-MONOMER;
    MetaCyc:PD00219; RHEA:21140; RHEA:24408; RHEA:27642; PMID:10879466; PMID:7665468
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Original Gsk biochemical studies directly support inosine phosphorylation
    and preparation-specific dimer assembly. GDP cleanup controls coupled-reporter
    inhibition; GDP/ppGpp shift assembly in concentration-dependent assays. Crystallographic
    K association has a distinct construct qualifier. The 1979 mutant table retains
    residual inosine kinase activity. AdeP uptake uses BAD-tagged PurP in JW3692;
    MG1655 PurR occupancy and transcript data support conditional adeP repression
    and indirect adenine-induced add transcription.
  accessed_at: '2026-12-11T21:21:14Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P0AEW6; UniProtKB:P31466;
    UniProtKB:P0ACP7; MetaCyc:DEOD-CPLX; MetaCyc:CPLX0-322; MetaCyc:PC00033; Entrez:948224;
    Entrez:945851; PathBank:SMP0002083; RHEA:27644; RHEA:24409; RHEA:21141; PMID:32857952;
    PMID:24214977; PMID:21572102; PMID:30337572; PMID:765747; PMID:6198438; MetaCyc:GSK-MONOMER;
    MetaCyc:PD00219; RHEA:21140; RHEA:24408; RHEA:27642; PMID:10879466; PMID:7665468
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 1995 Gsk abstract does not report K/Cu/Zn effects, which remain reviewed-source
    annotations. The 2000 GTP experiment uses guanosine and is not introduced as an
    inosine-specific edge. DeoD historical preparation equivalence, Add native assembly/zinc
    occupancy and transporter proton ratio remain unresolved. Only seven selected
    PurR supplemental pages were read; the 1983 transport study is abstract-only.
  accessed_at: '2026-12-11T21:21:14Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/adenine-and-adenosine-salvage-ii.yaml; pages/records/PathBank_SMP0002083.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T21:21:14Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 60 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenine-pathbank-ii-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T21:21:14Z'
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
  summary: The exact recovered PathBank OWL, historical NCBI Gene XML and current
    reviewed proteins identify DeoD, Add, Gsk, AdeP/PurP/yieG and PurR. Gene 948224/b3714/P31466
    and Gene 945851/b1623/P22333 retain MG1655 reference scope. Source taxon 679895
    versus K-12 wording is not used as assay-strain evidence. Gsk JM109 untagged,
    BL21(DE3) traceless SUMO-cleaved and GSH-scar crystal preparations are distinct.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - PathBank:SMP0002083
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three directed equations and 14 material roles independently balance using
    Rhea 142 and ChEBI 255. Three handoffs include import and consecutive salvage.
    Source proton transport coefficients do not establish a measured coupling ratio.
    The recovered OWL explicitly labels Cytoplasm IMP as SubPathwayInput, preserving
    the opaque Aspartate Metabolism boundary without an invented Cytosol-to-Cytoplasm
    reaction.
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0002083
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Original Gsk biochemical studies directly support inosine phosphorylation
    and preparation-specific dimer assembly. GDP cleanup controls coupled-reporter
    inhibition; GDP/ppGpp shift assembly in concentration-dependent assays. Crystallographic
    K association has a distinct construct qualifier. The 1979 mutant table retains
    residual inosine kinase activity. AdeP uptake uses BAD-tagged PurP in JW3692;
    MG1655 PurR occupancy and transcript data support conditional adeP repression
    and indirect adenine-induced add transcription.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - PathBank:SMP0002083
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 59 original edge endpoints, source mappings, reactions and participants
    remain; one Gsk potassium association is added and K is typed as cofactor. Three
    component coefficients and all 168 native RDF objects were checked. Unsupported
    assay-taxon assignments are removed. Unrecovered PWML is excluded from active
    citations; the same input edge remains supported directly by exact OWL.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: The exact recovered PathBank OWL, historical NCBI Gene XML and current
      reviewed proteins identify DeoD, Add, Gsk, AdeP/PurP/yieG and PurR. Gene 948224/b3714/P31466
      and Gene 945851/b1623/P22333 retain MG1655 reference scope. Source taxon 679895
      versus K-12 wording is not used as assay-strain evidence. Gsk JM109 untagged,
      BL21(DE3) traceless SUMO-cleaved and GSH-scar crystal preparations are distinct.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three directed equations and 14 material roles independently balance using
      Rhea 142 and ChEBI 255. Three handoffs include import and consecutive salvage.
      Source proton transport coefficients do not establish a measured coupling ratio.
      The recovered OWL explicitly labels Cytoplasm IMP as SubPathwayInput, preserving
      the opaque Aspartate Metabolism boundary without an invented Cytosol-to-Cytoplasm
      reaction.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 59 original edge endpoints, source mappings, reactions and participants
      remain; one Gsk potassium association is added and K is typed as cofactor. Three
      component coefficients and all 168 native RDF objects were checked. Unsupported
      assay-taxon assignments are removed. Unrecovered PWML is excluded from active
      citations; the same input edge remains supported directly by exact OWL.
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
  - PathBank:SMP0002083
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The 1995 Gsk abstract does not report K/Cu/Zn effects, which remain reviewed-source
    annotations. The 2000 GTP experiment uses guanosine and is not introduced as an
    inosine-specific edge. DeoD historical preparation equivalence, Add native assembly/zinc
    occupancy and transporter proton ratio remain unresolved. Only seven selected
    PurR supplemental pages were read; the 1983 transport study is abstract-only.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0002083
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002083
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 1995 Gsk abstract does not report K/Cu/Zn effects, which remain reviewed-source
  annotations. The 2000 GTP experiment uses guanosine and is not introduced as an
  inosine-specific edge. DeoD historical preparation equivalence, Add native assembly/zinc
  occupancy and transporter proton ratio remain unresolved. Only seven selected PurR
  supplemental pages were read; the 1983 transport study is abstract-only.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 112 original
  edges are retained, with one construct-specific Gsk potassium relation added. Nine
  equations and 47 material roles independently balance; nine handoffs and four assembly
  coefficients retain source scope. The recovered PathBank OWL directly labels its
  opaque IMP input. Gsk assay, crystal, inhibition and transcriptional regulation
  evidence remains conditional. Rut net chemistry, explicit intermediates, coupled
  RutC measurements, spontaneous reactions, YdfG structure and inferred RutE are distinguished.
  Source access, construct and growth-condition limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
- This observation corrects spacing in the linked predecessor. The complete preceding
  assessment and unchanged input hashes were rechecked; no maintained record, verdict
  or test result changed. The predecessor remains immutable.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261211T212114Z-adenine-pathbank-ii-causal-graph
  relationship: supersedes
```
