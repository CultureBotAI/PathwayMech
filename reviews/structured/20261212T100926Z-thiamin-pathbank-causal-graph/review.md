# Scientific self-review of the E. coli PathBank thiamine diphosphate mechanism

- Review: 20261212T100926Z-thiamin-pathbank-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:12Z
- Finished UTC: 2026-12-12T10:09:26Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

104 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002042 | data/pathways/thiamin-diphosphate-biosynthesis-escherichia-coli.yaml | maintained | Thiamin Diphosphate Biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002042 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | PathBank:SMP0002042 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | PathBank:SMP0002042 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | PathBank:SMP0002042 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | PathBank:SMP0002042 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | PathBank:SMP0002042 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | PathBank:SMP0002042 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002042 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002042 | All fourteen original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch57/kgx | passed | True | PathBank:SMP0002042 | All 104 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002042 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0002042.

Reviewed K-12 PurF/D/N/T/L/M and ThiC/D/E/L identities are separated from historical E. coli B preparations and recombinant constructs. PurF tetramer and PurM dimer memberships reuse exact inspected native component identities and primary evidence from the AIR records. PurL assembly/metal and PurT ATP-grasp preparation details retain their previously inspected scope. The indexed ThiD monomer and native four-subunit assignment remain unresolved; protein annotation taxonomy is not treated as assay taxonomy.

### Balanced chemistry and material handoffs

graph: supported. Targets: PathBank:SMP0002042.

Ten net reaction instances and 62 material roles independently replay against Rhea 142/ChEBI 255, including the reverse-to-master PurF direction and both PurN and PurT alternatives. Ten exact handoffs connect AIR synthesis to the four thiamine-pyrimidine/coupling/phosphorylation reactions. Native malformed or underspecified structure strings do not determine exact ionic identities. Pathway membership and source controller bindings are explicit; pathwayOrder does not provide a nextStep temporal sequence.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: PathBank:SMP0002042.

Exact source hashes reuse the inspected PurF feedback, PurM assembly, PurL activity and PurN/PurT catalysis evidence from the AIR curation. AMP/GMP inhibition remains preparation-specific, and native allostery is not inferred from PathBank ACTIVATION. ThiC cell-free E. coli reconstitution is supported at indexed-abstract scope, while modern Arabidopsis/Caulobacter mutant and analogue experiments constrain a separate proposed radical mechanism. ThiD, ThiE and ThiL evidence and magnesium attribution keep their distinct direct, inferred and metadata-only grades.

### Source and graph coverage

completeness: supported. Targets: PathBank:SMP0002042.

The exact 340-object PW002028 source contains ten reaction modules, including both PurN/PurT alternatives upstream of AIR and four ThiC/D/E/L steps. Thiazole is an external input; its biosynthesis branch is outside this native diagram. Ten unsupported precedes edges are removed; ten reaction memberships, two source-defined PurF/PurM assembly edges, native ThiL magnesium and two PurF feedback edges yield 104 final edges. All 62 material roles, ten handoffs and two assembly coefficients are checked. Exact previously inspected Pur enzyme originals and construct scopes are reused with hash provenance. ACTIVATION is preserved as native catalysis encoding, not experimental allostery.

### Remaining source and physiological limits

evidence: unknown. Targets: PathBank:SMP0002042.

The 1998 Reddick ThiD and 1995 Backstrom ThiE full texts were unavailable. ThiL 1972 remains citation metadata plus reviewed/native attribution. ThiD oligomer discrepancies, exact E. coli thiazole-tautomer specificity and transient elementary mechanisms are not resolved by these sources. Some primary sources remain abstract-only; selected images and all text are explicitly distinguished, and separate supplements were not inspected. Original PathBank bytes are recovered, but their historical release date is not independently verified. Exit 2 literature imports are durable locally with Drive publication pending.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002042.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | PathBank:SMP0002042; RHEA:14907; RHEA:17454; RHEA:15054; RHEA:24830; RHEA:17130; RHEA:23033; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; UniProtKB:P08178; UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P0AGG0; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P30136; UniProtKB:P30137; UniProtKB:P33221; UniProtKB:P76422; PMID:15326535; PMID:6284709; RHEA:14905; RHEA:15053; RHEA:15914; RHEA:17129; RHEA:17453; RHEA:19894; RHEA:23032; RHEA:24829; RHEA:24841; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:THI-P-KIN-MONOMER; MetaCyc:RXN-12611; PMID:372191; MetaCyc:GLYCRIBONUCSYN-MONOMER; PMID:2182115; PMID:2185839; PMID:350869; MetaCyc:GART-MONOMER; PMID:11953435; PMID:9184151; PMID:8117714; PMID:2659070; PMID:10508786; PMID:3530323; PMID:9514258; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; MetaCyc:AIRS-CPLX; PMID:7683680; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Ten net reaction instances and 62 material roles independently replay against Rhea 142/ChEBI 255, including the reverse-to-master PurF direction and both PurN and PurT alternatives. Ten exact handoffs connect AIR synthesis to the four thiamine-pyrimidine/coupling/phosphorylation reactions. Native malformed or underspecified structure strings do not determine exact ionic identities. Pathway membership and source controller bindings are explicit; pathwayOrder does not provide a nextStep temporal sequence. |
| identity | PathBank:SMP0002042; RHEA:14907; RHEA:17454; RHEA:15054; RHEA:24830; RHEA:17130; RHEA:23033; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; UniProtKB:P08178; UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P0AGG0; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P30136; UniProtKB:P30137; UniProtKB:P33221; UniProtKB:P76422; PMID:15326535; PMID:6284709; RHEA:14905; RHEA:15053; RHEA:15914; RHEA:17129; RHEA:17453; RHEA:19894; RHEA:23032; RHEA:24829; RHEA:24841; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:THI-P-KIN-MONOMER; MetaCyc:RXN-12611; PMID:372191; MetaCyc:GLYCRIBONUCSYN-MONOMER; PMID:2182115; PMID:2185839; PMID:350869; MetaCyc:GART-MONOMER; PMID:11953435; PMID:9184151; PMID:8117714; PMID:2659070; PMID:10508786; PMID:3530323; PMID:9514258; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; MetaCyc:AIRS-CPLX; PMID:7683680; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Reviewed K-12 PurF/D/N/T/L/M and ThiC/D/E/L identities are separated from historical E. coli B preparations and recombinant constructs. PurF tetramer and PurM dimer memberships reuse exact inspected native component identities and primary evidence from the AIR records. PurL assembly/metal and PurT ATP-grasp preparation details retain their previously inspected scope. The indexed ThiD monomer and native four-subunit assignment remain unresolved; protein annotation taxonomy is not treated as assay taxonomy. |
| primary | PathBank:SMP0002042; RHEA:14907; RHEA:17454; RHEA:15054; RHEA:24830; RHEA:17130; RHEA:23033; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; UniProtKB:P08178; UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P0AGG0; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P30136; UniProtKB:P30137; UniProtKB:P33221; UniProtKB:P76422; PMID:15326535; PMID:6284709; RHEA:14905; RHEA:15053; RHEA:15914; RHEA:17129; RHEA:17453; RHEA:19894; RHEA:23032; RHEA:24829; RHEA:24841; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:THI-P-KIN-MONOMER; MetaCyc:RXN-12611; PMID:372191; MetaCyc:GLYCRIBONUCSYN-MONOMER; PMID:2182115; PMID:2185839; PMID:350869; MetaCyc:GART-MONOMER; PMID:11953435; PMID:9184151; PMID:8117714; PMID:2659070; PMID:10508786; PMID:3530323; PMID:9514258; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; MetaCyc:AIRS-CPLX; PMID:7683680; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Exact source hashes reuse the inspected PurF feedback, PurM assembly, PurL activity and PurN/PurT catalysis evidence from the AIR curation. AMP/GMP inhibition remains preparation-specific, and native allostery is not inferred from PathBank ACTIVATION. ThiC cell-free E. coli reconstitution is supported at indexed-abstract scope, while modern Arabidopsis/Caulobacter mutant and analogue experiments constrain a separate proposed radical mechanism. ThiD, ThiE and ThiL evidence and magnesium attribution keep their distinct direct, inferred and metadata-only grades. |
| boundaries | PathBank:SMP0002042; RHEA:14907; RHEA:17454; RHEA:15054; RHEA:24830; RHEA:17130; RHEA:23033; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; UniProtKB:P08178; UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P0AGG0; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P30136; UniProtKB:P30137; UniProtKB:P33221; UniProtKB:P76422; PMID:15326535; PMID:6284709; RHEA:14905; RHEA:15053; RHEA:15914; RHEA:17129; RHEA:17453; RHEA:19894; RHEA:23032; RHEA:24829; RHEA:24841; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:THI-P-KIN-MONOMER; MetaCyc:RXN-12611; PMID:372191; MetaCyc:GLYCRIBONUCSYN-MONOMER; PMID:2182115; PMID:2185839; PMID:350869; MetaCyc:GART-MONOMER; PMID:11953435; PMID:9184151; PMID:8117714; PMID:2659070; PMID:10508786; PMID:3530323; PMID:9514258; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; MetaCyc:AIRS-CPLX; PMID:7683680; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 1998 Reddick ThiD and 1995 Backstrom ThiE full texts were unavailable. ThiL 1972 remains citation metadata plus reviewed/native attribution. ThiD oligomer discrepancies, exact E. coli thiazole-tautomer specificity and transient elementary mechanisms are not resolved by these sources. Some primary sources remain abstract-only; selected images and all text are explicitly distinguished, and separate supplements were not inspected. Original PathBank bytes are recovered, but their historical release date is not independently verified. Exit 2 literature imports are durable locally with Drive publication pending. |
| projection | data/pathways/thiamin-diphosphate-biosynthesis-escherichia-coli.yaml; pages/records/PathBank_SMP0002042.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 104 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thiamin-pathbank-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1998 Reddick ThiD and 1995 Backstrom ThiE full texts were unavailable. ThiL 1972 remains citation metadata plus reviewed/native attribution. ThiD oligomer discrepancies, exact E. coli thiazole-tautomer specificity and transient elementary mechanisms are not resolved by these sources. Some primary sources remain abstract-only; selected images and all text are explicitly distinguished, and separate supplements were not inspected. Original PathBank bytes are recovered, but their historical release date is not independently verified. Exit 2 literature imports are durable locally with Drive publication pending.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. The MetaCyc draft retains all92 prior edges and adds14 evidence-scoped relations; PathBank removes ten unsupported temporal edges and adds15 supported membership, assembly, cofactor and inhibition relations. The210 final edges include121 material roles,21 exact handoffs and six assembly coefficients. All14 original mappings remain. Exact native sources, primary preparations and inferred annotation scopes stay distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T100926Z-thiamin-pathbank-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of the E. coli PathBank thiamine diphosphate mechanism
started_at: '2026-12-12T09:27:12Z'
finished_at: '2026-12-12T10:09:26Z'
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
summary: 104 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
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
  - path: data/pathways/thiamin-diphosphate-biosynthesis-escherichia-coli.yaml
    sha256: eb58e2907dfaa6f442f3eda9200ed14deef650ce4ea03cf5c52361474aac96d4
    role: target
  - path: research/causal_graphs/2026-12-10/fifty-seventh-batch-authority-additions.json
    sha256: 6ce9223d1372d96aadef5c63a38dfe43f4590d076021efe0bf1a8bbd68d28333
    role: context
  - path: research/causal_graphs/2026-12-10/thiamin-pathbank-sources.json
    sha256: e075ca5e1ce7dd63dd26661ea4488c7a8d9de4c2a7e8ad64004b885f81526c16
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0002042
  path: data/pathways/thiamin-diphosphate-biosynthesis-escherichia-coli.yaml
  label: Thiamin Diphosphate Biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamin-diphosphate-biosynthesis-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002042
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
  - PathBank:SMP0002042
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
  - PathBank:SMP0002042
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
  - PathBank:SMP0002042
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
  - PathBank:SMP0002042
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
  - PathBank:SMP0002042
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - PathBank:SMP0002042
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002042
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002042
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All fourteen original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - PathBank:SMP0002042
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch57/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch57/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 104 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002042
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002042
evidence:
- evidence_id: native
  kind: database
  reference: PathBank:SMP0002042; RHEA:14907; RHEA:17454; RHEA:15054; RHEA:24830;
    RHEA:17130; RHEA:23033; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; UniProtKB:P08178;
    UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P0AGG0; UniProtKB:P15254; UniProtKB:P15640;
    UniProtKB:P30136; UniProtKB:P30137; UniProtKB:P33221; UniProtKB:P76422; PMID:15326535;
    PMID:6284709; RHEA:14905; RHEA:15053; RHEA:15914; RHEA:17129; RHEA:17453; RHEA:19894;
    RHEA:23032; RHEA:24829; RHEA:24841; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670;
    MetaCyc:HMP-P-KIN-CPLX; MetaCyc:THI-P-KIN-MONOMER; MetaCyc:RXN-12611; PMID:372191;
    MetaCyc:GLYCRIBONUCSYN-MONOMER; PMID:2182115; PMID:2185839; PMID:350869; MetaCyc:GART-MONOMER;
    PMID:11953435; PMID:9184151; PMID:8117714; PMID:2659070; PMID:10508786; PMID:3530323;
    PMID:9514258; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; MetaCyc:AIRS-CPLX; PMID:7683680
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Ten net reaction instances and 62 material roles independently replay against
    Rhea 142/ChEBI 255, including the reverse-to-master PurF direction and both PurN
    and PurT alternatives. Ten exact handoffs connect AIR synthesis to the four thiamine-pyrimidine/coupling/phosphorylation
    reactions. Native malformed or underspecified structure strings do not determine
    exact ionic identities. Pathway membership and source controller bindings are
    explicit; pathwayOrder does not provide a nextStep temporal sequence.
  accessed_at: '2026-12-12T10:09:26Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: PathBank:SMP0002042; RHEA:14907; RHEA:17454; RHEA:15054; RHEA:24830;
    RHEA:17130; RHEA:23033; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; UniProtKB:P08178;
    UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P0AGG0; UniProtKB:P15254; UniProtKB:P15640;
    UniProtKB:P30136; UniProtKB:P30137; UniProtKB:P33221; UniProtKB:P76422; PMID:15326535;
    PMID:6284709; RHEA:14905; RHEA:15053; RHEA:15914; RHEA:17129; RHEA:17453; RHEA:19894;
    RHEA:23032; RHEA:24829; RHEA:24841; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670;
    MetaCyc:HMP-P-KIN-CPLX; MetaCyc:THI-P-KIN-MONOMER; MetaCyc:RXN-12611; PMID:372191;
    MetaCyc:GLYCRIBONUCSYN-MONOMER; PMID:2182115; PMID:2185839; PMID:350869; MetaCyc:GART-MONOMER;
    PMID:11953435; PMID:9184151; PMID:8117714; PMID:2659070; PMID:10508786; PMID:3530323;
    PMID:9514258; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; MetaCyc:AIRS-CPLX; PMID:7683680
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Reviewed K-12 PurF/D/N/T/L/M and ThiC/D/E/L identities are separated from
    historical E. coli B preparations and recombinant constructs. PurF tetramer and
    PurM dimer memberships reuse exact inspected native component identities and primary
    evidence from the AIR records. PurL assembly/metal and PurT ATP-grasp preparation
    details retain their previously inspected scope. The indexed ThiD monomer and
    native four-subunit assignment remain unresolved; protein annotation taxonomy
    is not treated as assay taxonomy.
  accessed_at: '2026-12-12T10:09:26Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PathBank:SMP0002042; RHEA:14907; RHEA:17454; RHEA:15054; RHEA:24830;
    RHEA:17130; RHEA:23033; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; UniProtKB:P08178;
    UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P0AGG0; UniProtKB:P15254; UniProtKB:P15640;
    UniProtKB:P30136; UniProtKB:P30137; UniProtKB:P33221; UniProtKB:P76422; PMID:15326535;
    PMID:6284709; RHEA:14905; RHEA:15053; RHEA:15914; RHEA:17129; RHEA:17453; RHEA:19894;
    RHEA:23032; RHEA:24829; RHEA:24841; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670;
    MetaCyc:HMP-P-KIN-CPLX; MetaCyc:THI-P-KIN-MONOMER; MetaCyc:RXN-12611; PMID:372191;
    MetaCyc:GLYCRIBONUCSYN-MONOMER; PMID:2182115; PMID:2185839; PMID:350869; MetaCyc:GART-MONOMER;
    PMID:11953435; PMID:9184151; PMID:8117714; PMID:2659070; PMID:10508786; PMID:3530323;
    PMID:9514258; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; MetaCyc:AIRS-CPLX; PMID:7683680
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Exact source hashes reuse the inspected PurF feedback, PurM assembly, PurL
    activity and PurN/PurT catalysis evidence from the AIR curation. AMP/GMP inhibition
    remains preparation-specific, and native allostery is not inferred from PathBank
    ACTIVATION. ThiC cell-free E. coli reconstitution is supported at indexed-abstract
    scope, while modern Arabidopsis/Caulobacter mutant and analogue experiments constrain
    a separate proposed radical mechanism. ThiD, ThiE and ThiL evidence and magnesium
    attribution keep their distinct direct, inferred and metadata-only grades.
  accessed_at: '2026-12-12T10:09:26Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PathBank:SMP0002042; RHEA:14907; RHEA:17454; RHEA:15054; RHEA:24830;
    RHEA:17130; RHEA:23033; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; UniProtKB:P08178;
    UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P0AGG0; UniProtKB:P15254; UniProtKB:P15640;
    UniProtKB:P30136; UniProtKB:P30137; UniProtKB:P33221; UniProtKB:P76422; PMID:15326535;
    PMID:6284709; RHEA:14905; RHEA:15053; RHEA:15914; RHEA:17129; RHEA:17453; RHEA:19894;
    RHEA:23032; RHEA:24829; RHEA:24841; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670;
    MetaCyc:HMP-P-KIN-CPLX; MetaCyc:THI-P-KIN-MONOMER; MetaCyc:RXN-12611; PMID:372191;
    MetaCyc:GLYCRIBONUCSYN-MONOMER; PMID:2182115; PMID:2185839; PMID:350869; MetaCyc:GART-MONOMER;
    PMID:11953435; PMID:9184151; PMID:8117714; PMID:2659070; PMID:10508786; PMID:3530323;
    PMID:9514258; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; MetaCyc:AIRS-CPLX; PMID:7683680
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 1998 Reddick ThiD and 1995 Backstrom ThiE full texts were unavailable.
    ThiL 1972 remains citation metadata plus reviewed/native attribution. ThiD oligomer
    discrepancies, exact E. coli thiazole-tautomer specificity and transient elementary
    mechanisms are not resolved by these sources. Some primary sources remain abstract-only;
    selected images and all text are explicitly distinguished, and separate supplements
    were not inspected. Original PathBank bytes are recovered, but their historical
    release date is not independently verified. Exit 2 literature imports are durable
    locally with Drive publication pending.
  accessed_at: '2026-12-12T10:09:26Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/thiamin-diphosphate-biosynthesis-escherichia-coli.yaml;
    pages/records/PathBank_SMP0002042.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:09:26Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 104 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thiamin-pathbank-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:09:26Z'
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
  summary: Reviewed K-12 PurF/D/N/T/L/M and ThiC/D/E/L identities are separated from
    historical E. coli B preparations and recombinant constructs. PurF tetramer and
    PurM dimer memberships reuse exact inspected native component identities and primary
    evidence from the AIR records. PurL assembly/metal and PurT ATP-grasp preparation
    details retain their previously inspected scope. The indexed ThiD monomer and
    native four-subunit assignment remain unresolved; protein annotation taxonomy
    is not treated as assay taxonomy.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - PathBank:SMP0002042
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Ten net reaction instances and 62 material roles independently replay against
    Rhea 142/ChEBI 255, including the reverse-to-master PurF direction and both PurN
    and PurT alternatives. Ten exact handoffs connect AIR synthesis to the four thiamine-pyrimidine/coupling/phosphorylation
    reactions. Native malformed or underspecified structure strings do not determine
    exact ionic identities. Pathway membership and source controller bindings are
    explicit; pathwayOrder does not provide a nextStep temporal sequence.
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0002042
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Exact source hashes reuse the inspected PurF feedback, PurM assembly, PurL
    activity and PurN/PurT catalysis evidence from the AIR curation. AMP/GMP inhibition
    remains preparation-specific, and native allostery is not inferred from PathBank
    ACTIVATION. ThiC cell-free E. coli reconstitution is supported at indexed-abstract
    scope, while modern Arabidopsis/Caulobacter mutant and analogue experiments constrain
    a separate proposed radical mechanism. ThiD, ThiE and ThiL evidence and magnesium
    attribution keep their distinct direct, inferred and metadata-only grades.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - PathBank:SMP0002042
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: The exact 340-object PW002028 source contains ten reaction modules, including
    both PurN/PurT alternatives upstream of AIR and four ThiC/D/E/L steps. Thiazole
    is an external input; its biosynthesis branch is outside this native diagram.
    Ten unsupported precedes edges are removed; ten reaction memberships, two source-defined
    PurF/PurM assembly edges, native ThiL magnesium and two PurF feedback edges yield
    104 final edges. All 62 material roles, ten handoffs and two assembly coefficients
    are checked. Exact previously inspected Pur enzyme originals and construct scopes
    are reused with hash provenance. ACTIVATION is preserved as native catalysis encoding,
    not experimental allostery.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reviewed K-12 PurF/D/N/T/L/M and ThiC/D/E/L identities are separated from
      historical E. coli B preparations and recombinant constructs. PurF tetramer
      and PurM dimer memberships reuse exact inspected native component identities
      and primary evidence from the AIR records. PurL assembly/metal and PurT ATP-grasp
      preparation details retain their previously inspected scope. The indexed ThiD
      monomer and native four-subunit assignment remain unresolved; protein annotation
      taxonomy is not treated as assay taxonomy.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Ten net reaction instances and 62 material roles independently replay against
      Rhea 142/ChEBI 255, including the reverse-to-master PurF direction and both
      PurN and PurT alternatives. Ten exact handoffs connect AIR synthesis to the
      four thiamine-pyrimidine/coupling/phosphorylation reactions. Native malformed
      or underspecified structure strings do not determine exact ionic identities.
      Pathway membership and source controller bindings are explicit; pathwayOrder
      does not provide a nextStep temporal sequence.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: The exact 340-object PW002028 source contains ten reaction modules, including
      both PurN/PurT alternatives upstream of AIR and four ThiC/D/E/L steps. Thiazole
      is an external input; its biosynthesis branch is outside this native diagram.
      Ten unsupported precedes edges are removed; ten reaction memberships, two source-defined
      PurF/PurM assembly edges, native ThiL magnesium and two PurF feedback edges
      yield 104 final edges. All 62 material roles, ten handoffs and two assembly
      coefficients are checked. Exact previously inspected Pur enzyme originals and
      construct scopes are reused with hash provenance. ACTIVATION is preserved as
      native catalysis encoding, not experimental allostery.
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
  - PathBank:SMP0002042
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The 1998 Reddick ThiD and 1995 Backstrom ThiE full texts were unavailable.
    ThiL 1972 remains citation metadata plus reviewed/native attribution. ThiD oligomer
    discrepancies, exact E. coli thiazole-tautomer specificity and transient elementary
    mechanisms are not resolved by these sources. Some primary sources remain abstract-only;
    selected images and all text are explicitly distinguished, and separate supplements
    were not inspected. Original PathBank bytes are recovered, but their historical
    release date is not independently verified. Exit 2 literature imports are durable
    locally with Drive publication pending.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0002042
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002042
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 1998 Reddick ThiD and 1995 Backstrom ThiE full texts were unavailable. ThiL
  1972 remains citation metadata plus reviewed/native attribution. ThiD oligomer discrepancies,
  exact E. coli thiazole-tautomer specificity and transient elementary mechanisms
  are not resolved by these sources. Some primary sources remain abstract-only; selected
  images and all text are explicitly distinguished, and separate supplements were
  not inspected. Original PathBank bytes are recovered, but their historical release
  date is not independently verified. Exit 2 literature imports are durable locally
  with Drive publication pending.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. The MetaCyc draft
  retains all92 prior edges and adds14 evidence-scoped relations; PathBank removes
  ten unsupported temporal edges and adds15 supported membership, assembly, cofactor
  and inhibition relations. The210 final edges include121 material roles,21 exact
  handoffs and six assembly coefficients. All14 original mappings remain. Exact native
  sources, primary preparations and inferred annotation scopes stay distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
