# Scientific self-review of E. coli adenine and adenosine salvage I

- Review: 20261211T211835Z-adenine-pathbank-i-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T20:17:41Z
- Finished UTC: 2026-12-11T21:18:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

61 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base fb30eb7799b71edadd65603f7c71be3b1ff2aca2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002081 | data/pathways/adenine-and-adenosine-salvage-i-escherichia-coli.yaml | maintained | Adenine and Adenosine Salvage I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002081 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002081 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002081 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002081 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002081 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002081 | ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) =========== |
| just lint | passed | True | PathBank:SMP0002081 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002081 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002081 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch46/kgx | passed | True | PathBank:SMP0002081 | All 61 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002081 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0002081.

Reviewed DeoD, Add, Hpt and Gpt reference identities are distinct from experimental preparations. Hpt was expressed from DE3 hpt in Sphi606 using pT7-7; the historical 182-residue sequence differs by four N-terminal residues from current 178-residue P0A9M2. No tag or residue-coordinate conversion is invented. Gpt 1983 apparent trimer and the later C59A structural tetramer retain separate preparation scopes. AdeP is adeP/purP/yieG, b3714, GeneID 948224, MetaCyc EG11724 and P31466; Add is b1623, GeneID 945851, EG10030 and P22333. G7842 and G6871 are excluded from these gene assignments.

### Balanced chemistry and material handoffs

graph: supported. Targets: PathBank:SMP0002081.

Four directed equations and seventeen material roles independently balance against Rhea 142 and ChEBI 255. Adenine ribosylation and hypoxanthine phosphoribosylation use reverse-to-master directions; adenosine deamination includes hydron and ammonium. Native chemical representations are contextual protonation bridges, without false exact equivalence or inferred enzyme channeling. Six handoffs include adenine import, consecutive reactions and phosphate/ribose-phosphate recycling. Native proton transport coefficient one is retained as source-defined stoichiometry, without a measured microscopic coupling ratio.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: PathBank:SMP0002081.

Purified Hpt catalysis and preparation-specific tetrameric mass are supported by the complete article. IMP and GMP Ki values of 247 +/-55 and 526 +/-68 micromolar are reported in kinetic Results, not Table 1. Inhibition assays use pH 7.4 and 12 mM MgCl2; Table 1 substrate kinetics use pH 8.5 and the stated 0.11 M MgCl2. No competitive model is inferred. Add genetic/enzyme activity supports deamination, while zinc remains HAMAP-inferred. DeoD phosphate-dependent kinetics do not establish a separate phosphate cofactor. The complete transporter study supports BAD-tagged PurP uptake in complemented JW3692 at specified conditions. Cho2011 PurR occupancy and WT/deletion transcripts support direct adeP/yieG repression. Exogenous adenine increases add transcript through an unresolved intermediary; it is not direct PurR regulation of add.

### Source and graph coverage

completeness: supported. Targets: PathBank:SMP0002081.

All 60 original edges, participant identities and source mappings are retained; one GMP inhibition edge and its chemical participant are added. Twenty-two unsupported assay-taxon annotations are removed. Three component coefficients and every one of 177 original PathBank objects were checked. The unrelated Cra/cyoA and DksA/rrsA regulation frames are removed from active evidence, with original files and dispositions retained.

### Remaining source and physiological limits

evidence: unknown. Targets: PathBank:SMP0002081.

Gpt 1983 and 1997 sources are abstract-only; exact donor/host conditions remain unavailable. Historical Hpt construct length and crystal metal occupancy cannot be projected onto all native cells. Add active oligomerization and native zinc occupancy remain unresolved. Reference-organism annotations do not establish experimental strain or physiological flux. Only seven selected pages of the 93-page PurR supplement were read. E. coli B energetic uptake and activity induction do not establish modern AdeP identity or K-12 transcript regulation. The transporter article is original PMC HTML; selected-byte reading receipts are distinct from an earlier different-byte acquisition receipt.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002081.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN; MetaCyc:INOPHOSPHOR-ENZRXN; PathBank:SMP0002081; PMID:12070315; PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P31466; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; PMID:24214977; PMID:21572102; PMID:413544; MetaCyc:EG11724; MetaCyc:EG10030; MetaCyc:PC00033; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four directed equations and seventeen material roles independently balance against Rhea 142 and ChEBI 255. Adenine ribosylation and hypoxanthine phosphoribosylation use reverse-to-master directions; adenosine deamination includes hydron and ammonium. Native chemical representations are contextual protonation bridges, without false exact equivalence or inferred enzyme channeling. Six handoffs include adenine import, consecutive reactions and phosphate/ribose-phosphate recycling. Native proton transport coefficient one is retained as source-defined stoichiometry, without a measured microscopic coupling ratio. |
| identity | MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN; MetaCyc:INOPHOSPHOR-ENZRXN; PathBank:SMP0002081; PMID:12070315; PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P31466; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; PMID:24214977; PMID:21572102; PMID:413544; MetaCyc:EG11724; MetaCyc:EG10030; MetaCyc:PC00033; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Reviewed DeoD, Add, Hpt and Gpt reference identities are distinct from experimental preparations. Hpt was expressed from DE3 hpt in Sphi606 using pT7-7; the historical 182-residue sequence differs by four N-terminal residues from current 178-residue P0A9M2. No tag or residue-coordinate conversion is invented. Gpt 1983 apparent trimer and the later C59A structural tetramer retain separate preparation scopes. AdeP is adeP/purP/yieG, b3714, GeneID 948224, MetaCyc EG11724 and P31466; Add is b1623, GeneID 945851, EG10030 and P22333. G7842 and G6871 are excluded from these gene assignments. |
| primary | MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN; MetaCyc:INOPHOSPHOR-ENZRXN; PathBank:SMP0002081; PMID:12070315; PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P31466; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; PMID:24214977; PMID:21572102; PMID:413544; MetaCyc:EG11724; MetaCyc:EG10030; MetaCyc:PC00033; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Purified Hpt catalysis and preparation-specific tetrameric mass are supported by the complete article. IMP and GMP Ki values of 247 +/-55 and 526 +/-68 micromolar are reported in kinetic Results, not Table 1. Inhibition assays use pH 7.4 and 12 mM MgCl2; Table 1 substrate kinetics use pH 8.5 and the stated 0.11 M MgCl2. No competitive model is inferred. Add genetic/enzyme activity supports deamination, while zinc remains HAMAP-inferred. DeoD phosphate-dependent kinetics do not establish a separate phosphate cofactor. The complete transporter study supports BAD-tagged PurP uptake in complemented JW3692 at specified conditions. Cho2011 PurR occupancy and WT/deletion transcripts support direct adeP/yieG repression. Exogenous adenine increases add transcript through an unresolved intermediary; it is not direct PurR regulation of add. |
| boundaries | MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:CPLX0-7685; MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER; MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN; MetaCyc:INOPHOSPHOR-ENZRXN; PathBank:SMP0002081; PMID:12070315; PMID:30337572; PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647; UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P31466; RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; PMID:24214977; PMID:21572102; PMID:413544; MetaCyc:EG11724; MetaCyc:EG10030; MetaCyc:PC00033; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Gpt 1983 and 1997 sources are abstract-only; exact donor/host conditions remain unavailable. Historical Hpt construct length and crystal metal occupancy cannot be projected onto all native cells. Add active oligomerization and native zinc occupancy remain unresolved. Reference-organism annotations do not establish experimental strain or physiological flux. Only seven selected pages of the 93-page PurR supplement were read. E. coli B energetic uptake and activity induction do not establish modern AdeP identity or K-12 transcript regulation. The transporter article is original PMC HTML; selected-byte reading receipts are distinct from an earlier different-byte acquisition receipt. |
| projection | data/pathways/adenine-and-adenosine-salvage-i-escherichia-coli.yaml; pages/records/PathBank_SMP0002081.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 61 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenine-pathbank-i-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Gpt 1983 and 1997 sources are abstract-only; exact donor/host conditions remain unavailable. Historical Hpt construct length and crystal metal occupancy cannot be projected onto all native cells. Add active oligomerization and native zinc occupancy remain unresolved. Reference-organism annotations do not establish experimental strain or physiological flux. Only seven selected pages of the 93-page PurR supplement were read. E. coli B energetic uptake and activity induction do not establish modern AdeP identity or K-12 transcript regulation. The transporter article is original PMC HTML; selected-byte reading receipts are distinct from an earlier different-byte acquisition receipt.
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
review_id: 20261211T211835Z-adenine-pathbank-i-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli adenine and adenosine salvage I
started_at: '2026-12-11T20:17:41Z'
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
summary: 61 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/adenine-and-adenosine-salvage-i-escherichia-coli.yaml
    sha256: c73ce9c0b04c0983b3f0e90b143639e6f5e8e6a251d103d9883882410ffd10f1
    role: target
  - path: research/causal_graphs/2026-12-10/adenine-pathbank-i-sources.json
    sha256: 94685f0688bc708e6708922a9aacbd60b4ec3587d71f36f86f0d81f597fd3a91
    role: context
  - path: research/causal_graphs/2026-12-10/forty-sixth-batch-authority-additions.json
    sha256: 19a382235a33e0da56a85879cf37f759d8b1a179bfdf1ec0570fd126983d848b
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0002081
  path: data/pathways/adenine-and-adenosine-salvage-i-escherichia-coli.yaml
  label: Adenine and Adenosine Salvage I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenine-and-adenosine-salvage-i-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002081
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002081
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002081
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002081
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002081
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002081
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) ===========
  target_ids:
  - PathBank:SMP0002081
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002081
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002081
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - PathBank:SMP0002081
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch46/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch46/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 61 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002081
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002081
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:CPLX0-7685;
    MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER;
    MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN;
    MetaCyc:INOPHOSPHOR-ENZRXN; PathBank:SMP0002081; PMID:12070315; PMID:30337572;
    PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647;
    UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P31466;
    RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; PMID:24214977; PMID:21572102;
    PMID:413544; MetaCyc:EG11724; MetaCyc:EG10030; MetaCyc:PC00033
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four directed equations and seventeen material roles independently balance
    against Rhea 142 and ChEBI 255. Adenine ribosylation and hypoxanthine phosphoribosylation
    use reverse-to-master directions; adenosine deamination includes hydron and ammonium.
    Native chemical representations are contextual protonation bridges, without false
    exact equivalence or inferred enzyme channeling. Six handoffs include adenine
    import, consecutive reactions and phosphate/ribose-phosphate recycling. Native
    proton transport coefficient one is retained as source-defined stoichiometry,
    without a measured microscopic coupling ratio.
  accessed_at: '2026-12-11T21:18:35Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:CPLX0-7685;
    MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER;
    MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN;
    MetaCyc:INOPHOSPHOR-ENZRXN; PathBank:SMP0002081; PMID:12070315; PMID:30337572;
    PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647;
    UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P31466;
    RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; PMID:24214977; PMID:21572102;
    PMID:413544; MetaCyc:EG11724; MetaCyc:EG10030; MetaCyc:PC00033
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Reviewed DeoD, Add, Hpt and Gpt reference identities are distinct from
    experimental preparations. Hpt was expressed from DE3 hpt in Sphi606 using pT7-7;
    the historical 182-residue sequence differs by four N-terminal residues from current
    178-residue P0A9M2. No tag or residue-coordinate conversion is invented. Gpt 1983
    apparent trimer and the later C59A structural tetramer retain separate preparation
    scopes. AdeP is adeP/purP/yieG, b3714, GeneID 948224, MetaCyc EG11724 and P31466;
    Add is b1623, GeneID 945851, EG10030 and P22333. G7842 and G6871 are excluded
    from these gene assignments.
  accessed_at: '2026-12-11T21:18:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:CPLX0-7685;
    MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER;
    MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN;
    MetaCyc:INOPHOSPHOR-ENZRXN; PathBank:SMP0002081; PMID:12070315; PMID:30337572;
    PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647;
    UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P31466;
    RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; PMID:24214977; PMID:21572102;
    PMID:413544; MetaCyc:EG11724; MetaCyc:EG10030; MetaCyc:PC00033
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Purified Hpt catalysis and preparation-specific tetrameric mass are supported
    by the complete article. IMP and GMP Ki values of 247 +/-55 and 526 +/-68 micromolar
    are reported in kinetic Results, not Table 1. Inhibition assays use pH 7.4 and
    12 mM MgCl2; Table 1 substrate kinetics use pH 8.5 and the stated 0.11 M MgCl2.
    No competitive model is inferred. Add genetic/enzyme activity supports deamination,
    while zinc remains HAMAP-inferred. DeoD phosphate-dependent kinetics do not establish
    a separate phosphate cofactor. The complete transporter study supports BAD-tagged
    PurP uptake in complemented JW3692 at specified conditions. Cho2011 PurR occupancy
    and WT/deletion transcripts support direct adeP/yieG repression. Exogenous adenine
    increases add transcript through an unresolved intermediary; it is not direct
    PurR regulation of add.
  accessed_at: '2026-12-11T21:18:35Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:ADENODEAMIN-ENZRXN; MetaCyc:ADENPHOSPHOR-ENZRXN; MetaCyc:CPLX0-7685;
    MetaCyc:DEOD-CPLX; MetaCyc:DEOD-MONOMER; MetaCyc:GPT-CPLX; MetaCyc:GPT-MONOMER;
    MetaCyc:HYPOXANPRIBOSYLTRAN-ENZRXN; MetaCyc:HYPOXANPRIBOSYLTRAN-MONOMER; MetaCyc:HYPXPRIBOSYLTRAN-ENZRXN;
    MetaCyc:INOPHOSPHOR-ENZRXN; PathBank:SMP0002081; PMID:12070315; PMID:30337572;
    PMID:6305942; PMID:765747; PMID:9100006; RHEA:17975; RHEA:24409; RHEA:27644; RHEA:27647;
    UniProtKB:P0A9M2; UniProtKB:P0A9M5; UniProtKB:P0ABP8; UniProtKB:P22333; UniProtKB:P31466;
    RHEA:17973; RHEA:24408; RHEA:27642; RHEA:27646; PMID:24214977; PMID:21572102;
    PMID:413544; MetaCyc:EG11724; MetaCyc:EG10030; MetaCyc:PC00033
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Gpt 1983 and 1997 sources are abstract-only; exact donor/host conditions
    remain unavailable. Historical Hpt construct length and crystal metal occupancy
    cannot be projected onto all native cells. Add active oligomerization and native
    zinc occupancy remain unresolved. Reference-organism annotations do not establish
    experimental strain or physiological flux. Only seven selected pages of the 93-page
    PurR supplement were read. E. coli B energetic uptake and activity induction do
    not establish modern AdeP identity or K-12 transcript regulation. The transporter
    article is original PMC HTML; selected-byte reading receipts are distinct from
    an earlier different-byte acquisition receipt.
  accessed_at: '2026-12-11T21:18:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/adenine-and-adenosine-salvage-i-escherichia-coli.yaml;
    pages/records/PathBank_SMP0002081.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T21:18:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 61 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/adenine-pathbank-i-sources.json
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
    scopes. AdeP is adeP/purP/yieG, b3714, GeneID 948224, MetaCyc EG11724 and P31466;
    Add is b1623, GeneID 945851, EG10030 and P22333. G7842 and G6871 are excluded
    from these gene assignments.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - PathBank:SMP0002081
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four directed equations and seventeen material roles independently balance
    against Rhea 142 and ChEBI 255. Adenine ribosylation and hypoxanthine phosphoribosylation
    use reverse-to-master directions; adenosine deamination includes hydron and ammonium.
    Native chemical representations are contextual protonation bridges, without false
    exact equivalence or inferred enzyme channeling. Six handoffs include adenine
    import, consecutive reactions and phosphate/ribose-phosphate recycling. Native
    proton transport coefficient one is retained as source-defined stoichiometry,
    without a measured microscopic coupling ratio.
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0002081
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
    a separate phosphate cofactor. The complete transporter study supports BAD-tagged
    PurP uptake in complemented JW3692 at specified conditions. Cho2011 PurR occupancy
    and WT/deletion transcripts support direct adeP/yieG repression. Exogenous adenine
    increases add transcript through an unresolved intermediary; it is not direct
    PurR regulation of add.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - PathBank:SMP0002081
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 60 original edges, participant identities and source mappings are retained;
    one GMP inhibition edge and its chemical participant are added. Twenty-two unsupported
    assay-taxon annotations are removed. Three component coefficients and every one
    of 177 original PathBank objects were checked. The unrelated Cra/cyoA and DksA/rrsA
    regulation frames are removed from active evidence, with original files and dispositions
    retained.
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
      preparation scopes. AdeP is adeP/purP/yieG, b3714, GeneID 948224, MetaCyc EG11724
      and P31466; Add is b1623, GeneID 945851, EG10030 and P22333. G7842 and G6871
      are excluded from these gene assignments.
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
      without false exact equivalence or inferred enzyme channeling. Six handoffs
      include adenine import, consecutive reactions and phosphate/ribose-phosphate
      recycling. Native proton transport coefficient one is retained as source-defined
      stoichiometry, without a measured microscopic coupling ratio.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 60 original edges, participant identities and source mappings are retained;
      one GMP inhibition edge and its chemical participant are added. Twenty-two unsupported
      assay-taxon annotations are removed. Three component coefficients and every
      one of 177 original PathBank objects were checked. The unrelated Cra/cyoA and
      DksA/rrsA regulation frames are removed from active evidence, with original
      files and dispositions retained.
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
  - PathBank:SMP0002081
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Gpt 1983 and 1997 sources are abstract-only; exact donor/host conditions
    remain unavailable. Historical Hpt construct length and crystal metal occupancy
    cannot be projected onto all native cells. Add active oligomerization and native
    zinc occupancy remain unresolved. Reference-organism annotations do not establish
    experimental strain or physiological flux. Only seven selected pages of the 93-page
    PurR supplement were read. E. coli B energetic uptake and activity induction do
    not establish modern AdeP identity or K-12 transcript regulation. The transporter
    article is original PMC HTML; selected-byte reading receipts are distinct from
    an earlier different-byte acquisition receipt.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0002081
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002081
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
  strain or physiological flux. Only seven selected pages of the 93-page PurR supplement
  were read. E. coli B energetic uptake and activity induction do not establish modern
  AdeP identity or K-12 transcript regulation. The transporter article is original
  PMC HTML; selected-byte reading receipts are distinct from an earlier different-byte
  acquisition receipt.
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
