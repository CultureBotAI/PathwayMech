# Scientific self-review of E. coli adenine and adenosine salvage III

- Review: 20261211T211835Z-adenine-metacyc-iii-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T20:17:45Z
- Finished UTC: 2026-12-11T21:18:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

45 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base fb30eb7799b71edadd65603f7c71be3b1ff2aca2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6609 | data/pathways/adenine-and-adenosine-salvage-iii.yaml | maintained | adenine and adenosine salvage III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6609 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6609 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6609 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6609 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6609 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6609 | ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) =========== |
| just lint | passed | True | MetaCyc:PWY-6609 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6609 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6609 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch46/kgx | passed | True | MetaCyc:PWY-6609 | All 45 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6609 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6609.

Reviewed DeoD, Add, Hpt and Gpt reference identities are distinct from experimental preparations. Hpt was expressed from DE3 hpt in Sphi606 using pT7-7; the historical 182-residue sequence differs by four N-terminal residues from current 178-residue P0A9M2. No tag or residue-coordinate conversion is invented. Gpt 1983 apparent trimer and the later C59A structural tetramer retain separate preparation scopes. The selected E. coli K-12 record is not expanded to every organism in the broad MetaCyc taxonomic range.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-6609.

Four directed equations and seventeen material roles independently balance against Rhea 142 and ChEBI 255. Adenine ribosylation and hypoxanthine phosphoribosylation use reverse-to-master directions; adenosine deamination includes hydron and ammonium. Native chemical representations are contextual protonation bridges, without false exact equivalence or inferred enzyme channeling. Five exact chemical handoffs include consecutive salvage and phosphate/ribose-phosphate recycling, without an imported transport step.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-6609.

Purified Hpt catalysis and preparation-specific tetrameric mass are supported by the complete article. IMP and GMP Ki values of 247 +/-55 and 526 +/-68 micromolar are reported in kinetic Results, not Table 1. Inhibition assays use pH 7.4 and 12 mM MgCl2; Table 1 substrate kinetics use pH 8.5 and the stated 0.11 M MgCl2. No competitive model is inferred. Add genetic/enzyme activity supports deamination, while zinc remains HAMAP-inferred. DeoD phosphate-dependent kinetics do not establish a separate phosphate cofactor.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-6609.

All 44 original edges, participants, reactions and source mappings are retained; one GMP inhibition edge and its chemical participant are added. Eighteen unsupported assay-taxon annotations are removed. Three native component coefficients, exact MetaCyc reaction orientations and all selected protein/source joins were checked.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-6609.

Gpt 1983 and 1997 sources are abstract-only; exact donor/host conditions remain unavailable. Historical Hpt construct length and crystal metal occupancy cannot be projected onto all native cells. Add active oligomerization and native zinc occupancy remain unresolved. Reference-organism annotations do not establish experimental strain or physiological flux.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6609.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENODEAMIN-MONOMER; MetaCyc:ADENODEAMIN-RXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:ADENPHOSPHOR-RXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-RXN; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN; MetaCyc:INOPHOSPHOR-ENZRXN; MetaCyc:INOPHOSPHOR-RXN; MetaCyc:PWY-6609; PMID:12070315; PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four directed equations and seventeen material roles independently balance against Rhea 142 and ChEBI 255. Adenine ribosylation and hypoxanthine phosphoribosylation use reverse-to-master directions; adenosine deamination includes hydron and ammonium. Native chemical representations are contextual protonation bridges, without false exact equivalence or inferred enzyme channeling. Five exact chemical handoffs include consecutive salvage and phosphate/ribose-phosphate recycling, without an imported transport step. |
| identity | MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENODEAMIN-MONOMER; MetaCyc:ADENODEAMIN-RXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:ADENPHOSPHOR-RXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-RXN; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN; MetaCyc:INOPHOSPHOR-ENZRXN; MetaCyc:INOPHOSPHOR-RXN; MetaCyc:PWY-6609; PMID:12070315; PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Reviewed DeoD, Add, Hpt and Gpt reference identities are distinct from experimental preparations. Hpt was expressed from DE3 hpt in Sphi606 using pT7-7; the historical 182-residue sequence differs by four N-terminal residues from current 178-residue P0A9M2. No tag or residue-coordinate conversion is invented. Gpt 1983 apparent trimer and the later C59A structural tetramer retain separate preparation scopes. The selected E. coli K-12 record is not expanded to every organism in the broad MetaCyc taxonomic range. |
| primary | MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENODEAMIN-MONOMER; MetaCyc:ADENODEAMIN-RXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:ADENPHOSPHOR-RXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-RXN; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN; MetaCyc:INOPHOSPHOR-ENZRXN; MetaCyc:INOPHOSPHOR-RXN; MetaCyc:PWY-6609; PMID:12070315; PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Purified Hpt catalysis and preparation-specific tetrameric mass are supported by the complete article. IMP and GMP Ki values of 247 +/-55 and 526 +/-68 micromolar are reported in kinetic Results, not Table 1. Inhibition assays use pH 7.4 and 12 mM MgCl2; Table 1 substrate kinetics use pH 8.5 and the stated 0.11 M MgCl2. No competitive model is inferred. Add genetic/enzyme activity supports deamination, while zinc remains HAMAP-inferred. DeoD phosphate-dependent kinetics do not establish a separate phosphate cofactor. |
| boundaries | MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENODEAMIN-MONOMER; MetaCyc:ADENODEAMIN-RXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:ADENPHOSPHOR-RXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-RXN; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN; MetaCyc:INOPHOSPHOR-ENZRXN; MetaCyc:INOPHOSPHOR-RXN; MetaCyc:PWY-6609; PMID:12070315; PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Gpt 1983 and 1997 sources are abstract-only; exact donor/host conditions remain unavailable. Historical Hpt construct length and crystal metal occupancy cannot be projected onto all native cells. Add active oligomerization and native zinc occupancy remain unresolved. Reference-organism annotations do not establish experimental strain or physiological flux. |
| projection | data/pathways/adenine-and-adenosine-salvage-iii.yaml; pages/records/MetaCyc_PWY-6609.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 45 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenine-metacyc-iii-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Gpt 1983 and 1997 sources are abstract-only; exact donor/host conditions remain unavailable. Historical Hpt construct length and crystal metal occupancy cannot be projected onto all native cells. Add active oligomerization and native zinc occupancy remain unresolved. Reference-organism annotations do not establish experimental strain or physiological flux.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 104 original edges are preserved, with two preparation-specific GMP inhibition relations added. Four equations and seventeen material roles per record independently balance. Eleven handoffs and six assembly coefficients retain source scope. Hpt historical construct length and assay conditions, abstract-only Gpt preparation differences and inferred Add zinc remain explicit. Exact adeP/add identities replace unrelated gene frames; conditional PurR occupancy plus repression is separated from indirect adenine-induced add transcription.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T211835Z-adenine-metacyc-iii-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli adenine and adenosine salvage III
started_at: '2026-12-11T20:17:45Z'
finished_at: '2026-12-11T21:18:35Z'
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
summary: 45 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/adenine-and-adenosine-salvage-iii.yaml
    sha256: b3040cb1348c8a3b5b6c58e4caeb438edfcb44ed7768a2ca093d54898275bf24
    role: target
  - path: research/causal_graphs/2026-12-10/adenine-metacyc-iii-sources.json
    sha256: 3d86eca3a184f66a6228e5ddbbdc1148497a32c7a136c6a9b0b7fbc7041eae20
    role: context
  - path: research/causal_graphs/2026-12-10/forty-sixth-batch-authority-additions.json
    sha256: 19a382235a33e0da56a85879cf37f759d8b1a179bfdf1ec0570fd126983d848b
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6609
  path: data/pathways/adenine-and-adenosine-salvage-iii.yaml
  label: adenine and adenosine salvage III
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenine-and-adenosine-salvage-iii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6609
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6609
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6609
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6609
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6609
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6609
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) ===========
  target_ids:
  - MetaCyc:PWY-6609
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6609
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6609
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - MetaCyc:PWY-6609
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch46/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch46/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 45 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6609
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6609
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENODEAMIN-MONOMER; MetaCyc:ADENODEAMIN-RXN;
    MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:ADENPHOSPHOR-RXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX;
    MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN;
    MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-RXN; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN;
    MetaCyc:INOPHOSPHOR-ENZRXN; MetaCyc:INOPHOSPHOR-RXN; MetaCyc:PWY-6609; PMID:12070315;
    PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409;
    RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8;
    UniProtKB:P22333; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four directed equations and seventeen material roles independently balance
    against Rhea 142 and ChEBI 255. Adenine ribosylation and hypoxanthine phosphoribosylation
    use reverse-to-master directions; adenosine deamination includes hydron and ammonium.
    Native chemical representations are contextual protonation bridges, without false
    exact equivalence or inferred enzyme channeling. Five exact chemical handoffs
    include consecutive salvage and phosphate/ribose-phosphate recycling, without
    an imported transport step.
  accessed_at: '2026-12-11T21:18:35Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENODEAMIN-MONOMER; MetaCyc:ADENODEAMIN-RXN;
    MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:ADENPHOSPHOR-RXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX;
    MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN;
    MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-RXN; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN;
    MetaCyc:INOPHOSPHOR-ENZRXN; MetaCyc:INOPHOSPHOR-RXN; MetaCyc:PWY-6609; PMID:12070315;
    PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409;
    RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8;
    UniProtKB:P22333; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Reviewed DeoD, Add, Hpt and Gpt reference identities are distinct from
    experimental preparations. Hpt was expressed from DE3 hpt in Sphi606 using pT7-7;
    the historical 182-residue sequence differs by four N-terminal residues from current
    178-residue P0A9M2. No tag or residue-coordinate conversion is invented. Gpt 1983
    apparent trimer and the later C59A structural tetramer retain separate preparation
    scopes. The selected E. coli K-12 record is not expanded to every organism in
    the broad MetaCyc taxonomic range.
  accessed_at: '2026-12-11T21:18:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENODEAMIN-MONOMER; MetaCyc:ADENODEAMIN-RXN;
    MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:ADENPHOSPHOR-RXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX;
    MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN;
    MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-RXN; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN;
    MetaCyc:INOPHOSPHOR-ENZRXN; MetaCyc:INOPHOSPHOR-RXN; MetaCyc:PWY-6609; PMID:12070315;
    PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409;
    RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8;
    UniProtKB:P22333; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Purified Hpt catalysis and preparation-specific tetrameric mass are supported
    by the complete article. IMP and GMP Ki values of 247 +/-55 and 526 +/-68 micromolar
    are reported in kinetic Results, not Table 1. Inhibition assays use pH 7.4 and
    12 mM MgCl2; Table 1 substrate kinetics use pH 8.5 and the stated 0.11 M MgCl2.
    No competitive model is inferred. Add genetic/enzyme activity supports deamination,
    while zinc remains HAMAP-inferred. DeoD phosphate-dependent kinetics do not establish
    a separate phosphate cofactor.
  accessed_at: '2026-12-11T21:18:35Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENODEAMIN-MONOMER; MetaCyc:ADENODEAMIN-RXN;
    MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:ADENPHOSPHOR-RXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX;
    MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN;
    MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-RXN; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN;
    MetaCyc:INOPHOSPHOR-ENZRXN; MetaCyc:INOPHOSPHOR-RXN; MetaCyc:PWY-6609; PMID:12070315;
    PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409;
    RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8;
    UniProtKB:P22333; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Gpt 1983 and 1997 sources are abstract-only; exact donor/host conditions
    remain unavailable. Historical Hpt construct length and crystal metal occupancy
    cannot be projected onto all native cells. Add active oligomerization and native
    zinc occupancy remain unresolved. Reference-organism annotations do not establish
    experimental strain or physiological flux.
  accessed_at: '2026-12-11T21:18:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/adenine-and-adenosine-salvage-iii.yaml; pages/records/MetaCyc_PWY-6609.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T21:18:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 45 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenine-metacyc-iii-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T21:18:35Z'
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
  summary: Reviewed DeoD, Add, Hpt and Gpt reference identities are distinct from
    experimental preparations. Hpt was expressed from DE3 hpt in Sphi606 using pT7-7;
    the historical 182-residue sequence differs by four N-terminal residues from current
    178-residue P0A9M2. No tag or residue-coordinate conversion is invented. Gpt 1983
    apparent trimer and the later C59A structural tetramer retain separate preparation
    scopes. The selected E. coli K-12 record is not expanded to every organism in
    the broad MetaCyc taxonomic range.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6609
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four directed equations and seventeen material roles independently balance
    against Rhea 142 and ChEBI 255. Adenine ribosylation and hypoxanthine phosphoribosylation
    use reverse-to-master directions; adenosine deamination includes hydron and ammonium.
    Native chemical representations are contextual protonation bridges, without false
    exact equivalence or inferred enzyme channeling. Five exact chemical handoffs
    include consecutive salvage and phosphate/ribose-phosphate recycling, without
    an imported transport step.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6609
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Purified Hpt catalysis and preparation-specific tetrameric mass are supported
    by the complete article. IMP and GMP Ki values of 247 +/-55 and 526 +/-68 micromolar
    are reported in kinetic Results, not Table 1. Inhibition assays use pH 7.4 and
    12 mM MgCl2; Table 1 substrate kinetics use pH 8.5 and the stated 0.11 M MgCl2.
    No competitive model is inferred. Add genetic/enzyme activity supports deamination,
    while zinc remains HAMAP-inferred. DeoD phosphate-dependent kinetics do not establish
    a separate phosphate cofactor.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6609
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 44 original edges, participants, reactions and source mappings are
    retained; one GMP inhibition edge and its chemical participant are added. Eighteen
    unsupported assay-taxon annotations are removed. Three native component coefficients,
    exact MetaCyc reaction orientations and all selected protein/source joins were
    checked.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reviewed DeoD, Add, Hpt and Gpt reference identities are distinct from
      experimental preparations. Hpt was expressed from DE3 hpt in Sphi606 using pT7-7;
      the historical 182-residue sequence differs by four N-terminal residues from
      current 178-residue P0A9M2. No tag or residue-coordinate conversion is invented.
      Gpt 1983 apparent trimer and the later C59A structural tetramer retain separate
      preparation scopes. The selected E. coli K-12 record is not expanded to every
      organism in the broad MetaCyc taxonomic range.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four directed equations and seventeen material roles independently balance
      against Rhea 142 and ChEBI 255. Adenine ribosylation and hypoxanthine phosphoribosylation
      use reverse-to-master directions; adenosine deamination includes hydron and
      ammonium. Native chemical representations are contextual protonation bridges,
      without false exact equivalence or inferred enzyme channeling. Five exact chemical
      handoffs include consecutive salvage and phosphate/ribose-phosphate recycling,
      without an imported transport step.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 44 original edges, participants, reactions and source mappings are
      retained; one GMP inhibition edge and its chemical participant are added. Eighteen
      unsupported assay-taxon annotations are removed. Three native component coefficients,
      exact MetaCyc reaction orientations and all selected protein/source joins were
      checked.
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
  - MetaCyc:PWY-6609
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Gpt 1983 and 1997 sources are abstract-only; exact donor/host conditions
    remain unavailable. Historical Hpt construct length and crystal metal occupancy
    cannot be projected onto all native cells. Add active oligomerization and native
    zinc occupancy remain unresolved. Reference-organism annotations do not establish
    experimental strain or physiological flux.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6609
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6609
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Gpt 1983 and 1997 sources are abstract-only; exact donor/host conditions remain
  unavailable. Historical Hpt construct length and crystal metal occupancy cannot
  be projected onto all native cells. Add active oligomerization and native zinc occupancy
  remain unresolved. Reference-organism annotations do not establish experimental
  strain or physiological flux.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 104 original
  edges are preserved, with two preparation-specific GMP inhibition relations added.
  Four equations and seventeen material roles per record independently balance. Eleven
  handoffs and six assembly coefficients retain source scope. Hpt historical construct
  length and assay conditions, abstract-only Gpt preparation differences and inferred
  Add zinc remain explicit. Exact adeP/add identities replace unrelated gene frames;
  conditional PurR occupancy plus repression is separated from indirect adenine-induced
  add transcription.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
