# Scientific self-review of the E. coli MetaCyc thiamine diphosphate mechanism

- Review: 20261212T100926Z-thiamin-metacyc-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:08Z
- Finished UTC: 2026-12-12T10:09:26Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

106 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:THISYN-PWY | data/pathways/thiamine-diphosphate-biosynthesis-i.yaml | maintained | superpathway of thiamine diphosphate biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:THISYN-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | MetaCyc:THISYN-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | MetaCyc:THISYN-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | MetaCyc:THISYN-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | MetaCyc:THISYN-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | MetaCyc:THISYN-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | MetaCyc:THISYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:THISYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:THISYN-PWY | All fourteen original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch57/kgx | passed | True | MetaCyc:THISYN-PWY | All 106 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:THISYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:THISYN-PWY.

Reviewed E. coli K-12 reference proteins remain distinct from recombinant preparations. Dxs derives from LJ110/W3110 and was expressed in JM109; the later 2O1S BL21(DE3) SeMet sample has a terminal extension. The ThiFS crystal uses BL834(DE3)/pCLK1405, and PDB entities confirm ThiF versus ThiS chain identities. Anaerobic Fe-S-reconstituted ThiGH and monomeric ThiH preparations remain separate from cellular pathway flux. ThiD monomer versus native four-subunit assignments remain unresolved.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:THISYN-PWY.

Every directed Rhea 142 equation and ChEBI 255 material role was independently replayed. Five sulfur-carrier states denote whole proteins, with unchanged carrier-family cancellation in formal atom and charge accounting. Native two-step ThiI relay chemistry is not duplicated alongside the current net sulfur-transfer equation. Net NADPH or generic donor assignments do not settle immediate physiological electron transfer. Reaction handoffs express shared material, not channeling or compulsory temporal order.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:THISYN-PWY.

Complete ThiF/ThiS, ThiGH, Dxs and selected modern ThiC article text was inspected with explicitly recorded figure and supplement limits. ThiF C184S loses acyldisulfide formation and thiazole complementation but retains ThiS thiocarboxylation. ThiH assays directly measure p-cresol and glyoxylate; dehydroglycine is an inferred unstable intermediate. Glyoxylate inhibition is preparation-specific and preserves uncoupled SAM cleavage; ammonium alone did not inhibit. MTAN was included in inhibition assays. Modern Arabidopsis/Caulobacter ThiC mechanisms are not E. coli-specific elementary measurements.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:THISYN-PWY.

All 92 original edges remain, with 14 supported additions: 11 exact material handoffs, native ThiL magnesium attribution, isolated monomeric ThiH activity and conditional glyoxylate inhibition. Ten net reactions, 59 material roles and four assembly coefficients are checked. All four original protein mappings remain. Eleven native child reactions are represented with the two sulfur-relay steps collapsed into one current net reaction. ThiI stimulation is retained without asserting universal indispensability; six-plus-six ThiGH assembly is preparation-specific.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:THISYN-PWY.

The 1998 Reddick ThiD and 1995 Backstrom ThiE full texts were unavailable. ThiL 1972 remains citation metadata plus reviewed/native attribution. ThiD oligomer discrepancies, exact E. coli thiazole-tautomer specificity and transient elementary mechanisms are not resolved by these sources. Some primary sources remain abstract-only; selected images and all text are explicitly distinguished, and separate supplements were not inspected. Original PathBank bytes are recovered, but their historical release date is not independently verified. Exit 2 literature imports are durable locally with Drive publication pending.

### Native and generated agreement

representation: supported. Targets: MetaCyc:THISYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | UniProtKB:P30136; UniProtKB:P76422; UniProtKB:P30137; UniProtKB:P0AGG0; UniProtKB:P30138; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77718; UniProtKB:P77488; UniProtKB:P0A6B7; UniProtKB:O32583; MetaCyc:THISYN-PWY; MetaCyc:PWY-6890; MetaCyc:PWY-6892; MetaCyc:PWY-6894; MetaCyc:CPLX0-248; MetaCyc:CPLX0-743; MetaCyc:CPLX0-3949; RHEA:17457; RHEA:43344; RHEA:43340; RHEA:12605; RHEA:26361; RHEA:26297; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; MetaCyc:RXN0-308; MetaCyc:RXN-9789; MetaCyc:DXS-RXN; MetaCyc:RXN-11319; MetaCyc:THIAZOLSYN2-RXN; MetaCyc:PYRIMSYN1-RXN; MetaCyc:PYRIMSYN3-RXN; MetaCyc:RXN-12611; MetaCyc:THI-P-KIN-RXN; MetaCyc:RXN-14382; MetaCyc:RXN-9788; PMID:12860127; PMID:9632726; PMID:10781607; PMID:11438688; PMID:19923213; PMID:17403671; PMID:15326535; PMID:6284709; PMID:16388576; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:G7325-MONOMER; MetaCyc:DXS-MONOMER; MetaCyc:THIG-MONOMER; MetaCyc:THIH-MONOMER; RHEA:12606; RHEA:15914; RHEA:17458; RHEA:19894; RHEA:24841; RHEA:26298; RHEA:26362; RHEA:43341; RHEA:43345; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:THI-P-KIN-MONOMER; PMID:9371765; PMID:17969213; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Every directed Rhea 142 equation and ChEBI 255 material role was independently replayed. Five sulfur-carrier states denote whole proteins, with unchanged carrier-family cancellation in formal atom and charge accounting. Native two-step ThiI relay chemistry is not duplicated alongside the current net sulfur-transfer equation. Net NADPH or generic donor assignments do not settle immediate physiological electron transfer. Reaction handoffs express shared material, not channeling or compulsory temporal order. |
| identity | UniProtKB:P30136; UniProtKB:P76422; UniProtKB:P30137; UniProtKB:P0AGG0; UniProtKB:P30138; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77718; UniProtKB:P77488; UniProtKB:P0A6B7; UniProtKB:O32583; MetaCyc:THISYN-PWY; MetaCyc:PWY-6890; MetaCyc:PWY-6892; MetaCyc:PWY-6894; MetaCyc:CPLX0-248; MetaCyc:CPLX0-743; MetaCyc:CPLX0-3949; RHEA:17457; RHEA:43344; RHEA:43340; RHEA:12605; RHEA:26361; RHEA:26297; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; MetaCyc:RXN0-308; MetaCyc:RXN-9789; MetaCyc:DXS-RXN; MetaCyc:RXN-11319; MetaCyc:THIAZOLSYN2-RXN; MetaCyc:PYRIMSYN1-RXN; MetaCyc:PYRIMSYN3-RXN; MetaCyc:RXN-12611; MetaCyc:THI-P-KIN-RXN; MetaCyc:RXN-14382; MetaCyc:RXN-9788; PMID:12860127; PMID:9632726; PMID:10781607; PMID:11438688; PMID:19923213; PMID:17403671; PMID:15326535; PMID:6284709; PMID:16388576; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:G7325-MONOMER; MetaCyc:DXS-MONOMER; MetaCyc:THIG-MONOMER; MetaCyc:THIH-MONOMER; RHEA:12606; RHEA:15914; RHEA:17458; RHEA:19894; RHEA:24841; RHEA:26298; RHEA:26362; RHEA:43341; RHEA:43345; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:THI-P-KIN-MONOMER; PMID:9371765; PMID:17969213; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Reviewed E. coli K-12 reference proteins remain distinct from recombinant preparations. Dxs derives from LJ110/W3110 and was expressed in JM109; the later 2O1S BL21(DE3) SeMet sample has a terminal extension. The ThiFS crystal uses BL834(DE3)/pCLK1405, and PDB entities confirm ThiF versus ThiS chain identities. Anaerobic Fe-S-reconstituted ThiGH and monomeric ThiH preparations remain separate from cellular pathway flux. ThiD monomer versus native four-subunit assignments remain unresolved. |
| primary | UniProtKB:P30136; UniProtKB:P76422; UniProtKB:P30137; UniProtKB:P0AGG0; UniProtKB:P30138; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77718; UniProtKB:P77488; UniProtKB:P0A6B7; UniProtKB:O32583; MetaCyc:THISYN-PWY; MetaCyc:PWY-6890; MetaCyc:PWY-6892; MetaCyc:PWY-6894; MetaCyc:CPLX0-248; MetaCyc:CPLX0-743; MetaCyc:CPLX0-3949; RHEA:17457; RHEA:43344; RHEA:43340; RHEA:12605; RHEA:26361; RHEA:26297; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; MetaCyc:RXN0-308; MetaCyc:RXN-9789; MetaCyc:DXS-RXN; MetaCyc:RXN-11319; MetaCyc:THIAZOLSYN2-RXN; MetaCyc:PYRIMSYN1-RXN; MetaCyc:PYRIMSYN3-RXN; MetaCyc:RXN-12611; MetaCyc:THI-P-KIN-RXN; MetaCyc:RXN-14382; MetaCyc:RXN-9788; PMID:12860127; PMID:9632726; PMID:10781607; PMID:11438688; PMID:19923213; PMID:17403671; PMID:15326535; PMID:6284709; PMID:16388576; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:G7325-MONOMER; MetaCyc:DXS-MONOMER; MetaCyc:THIG-MONOMER; MetaCyc:THIH-MONOMER; RHEA:12606; RHEA:15914; RHEA:17458; RHEA:19894; RHEA:24841; RHEA:26298; RHEA:26362; RHEA:43341; RHEA:43345; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:THI-P-KIN-MONOMER; PMID:9371765; PMID:17969213; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete ThiF/ThiS, ThiGH, Dxs and selected modern ThiC article text was inspected with explicitly recorded figure and supplement limits. ThiF C184S loses acyldisulfide formation and thiazole complementation but retains ThiS thiocarboxylation. ThiH assays directly measure p-cresol and glyoxylate; dehydroglycine is an inferred unstable intermediate. Glyoxylate inhibition is preparation-specific and preserves uncoupled SAM cleavage; ammonium alone did not inhibit. MTAN was included in inhibition assays. Modern Arabidopsis/Caulobacter ThiC mechanisms are not E. coli-specific elementary measurements. |
| boundaries | UniProtKB:P30136; UniProtKB:P76422; UniProtKB:P30137; UniProtKB:P0AGG0; UniProtKB:P30138; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77718; UniProtKB:P77488; UniProtKB:P0A6B7; UniProtKB:O32583; MetaCyc:THISYN-PWY; MetaCyc:PWY-6890; MetaCyc:PWY-6892; MetaCyc:PWY-6894; MetaCyc:CPLX0-248; MetaCyc:CPLX0-743; MetaCyc:CPLX0-3949; RHEA:17457; RHEA:43344; RHEA:43340; RHEA:12605; RHEA:26361; RHEA:26297; RHEA:24840; RHEA:19893; RHEA:47844; RHEA:15913; MetaCyc:RXN0-308; MetaCyc:RXN-9789; MetaCyc:DXS-RXN; MetaCyc:RXN-11319; MetaCyc:THIAZOLSYN2-RXN; MetaCyc:PYRIMSYN1-RXN; MetaCyc:PYRIMSYN3-RXN; MetaCyc:RXN-12611; MetaCyc:THI-P-KIN-RXN; MetaCyc:RXN-14382; MetaCyc:RXN-9788; PMID:12860127; PMID:9632726; PMID:10781607; PMID:11438688; PMID:19923213; PMID:17403671; PMID:15326535; PMID:6284709; PMID:16388576; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:G7325-MONOMER; MetaCyc:DXS-MONOMER; MetaCyc:THIG-MONOMER; MetaCyc:THIH-MONOMER; RHEA:12606; RHEA:15914; RHEA:17458; RHEA:19894; RHEA:24841; RHEA:26298; RHEA:26362; RHEA:43341; RHEA:43345; RHEA:47845; PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:THI-P-KIN-MONOMER; PMID:9371765; PMID:17969213; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 1998 Reddick ThiD and 1995 Backstrom ThiE full texts were unavailable. ThiL 1972 remains citation metadata plus reviewed/native attribution. ThiD oligomer discrepancies, exact E. coli thiazole-tautomer specificity and transient elementary mechanisms are not resolved by these sources. Some primary sources remain abstract-only; selected images and all text are explicitly distinguished, and separate supplements were not inspected. Original PathBank bytes are recovered, but their historical release date is not independently verified. Exit 2 literature imports are durable locally with Drive publication pending. |
| projection | data/pathways/thiamine-diphosphate-biosynthesis-i.yaml; pages/records/MetaCyc_THISYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 106 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thiamin-metacyc-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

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
review_id: 20261212T100926Z-thiamin-metacyc-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of the E. coli MetaCyc thiamine diphosphate mechanism
started_at: '2026-12-12T09:27:08Z'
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
summary: 106 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/thiamine-diphosphate-biosynthesis-i.yaml
    sha256: c0c550b52baf8f96847802e51e0e5fc5073b27290177c0dbc0c0b1499472e8f1
    role: target
  - path: research/causal_graphs/2026-12-10/fifty-seventh-batch-authority-additions.json
    sha256: 6ce9223d1372d96aadef5c63a38dfe43f4590d076021efe0bf1a8bbd68d28333
    role: context
  - path: research/causal_graphs/2026-12-10/thiamin-metacyc-sources.json
    sha256: 94dc2ca3b53e672a77f235252775b679b193fdd80df884d66fb8abb6e15a6f8e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:THISYN-PWY
  path: data/pathways/thiamine-diphosphate-biosynthesis-i.yaml
  label: superpathway of thiamine diphosphate biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-diphosphate-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:THISYN-PWY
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
  - MetaCyc:THISYN-PWY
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
  - MetaCyc:THISYN-PWY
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
  - MetaCyc:THISYN-PWY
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
  - MetaCyc:THISYN-PWY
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
  - MetaCyc:THISYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - MetaCyc:THISYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:THISYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:THISYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All fourteen original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - MetaCyc:THISYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch57/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch57/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 106 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:THISYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:THISYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: UniProtKB:P30136; UniProtKB:P76422; UniProtKB:P30137; UniProtKB:P0AGG0;
    UniProtKB:P30138; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77718; UniProtKB:P77488;
    UniProtKB:P0A6B7; UniProtKB:O32583; MetaCyc:THISYN-PWY; MetaCyc:PWY-6890; MetaCyc:PWY-6892;
    MetaCyc:PWY-6894; MetaCyc:CPLX0-248; MetaCyc:CPLX0-743; MetaCyc:CPLX0-3949; RHEA:17457;
    RHEA:43344; RHEA:43340; RHEA:12605; RHEA:26361; RHEA:26297; RHEA:24840; RHEA:19893;
    RHEA:47844; RHEA:15913; MetaCyc:RXN0-308; MetaCyc:RXN-9789; MetaCyc:DXS-RXN; MetaCyc:RXN-11319;
    MetaCyc:THIAZOLSYN2-RXN; MetaCyc:PYRIMSYN1-RXN; MetaCyc:PYRIMSYN3-RXN; MetaCyc:RXN-12611;
    MetaCyc:THI-P-KIN-RXN; MetaCyc:RXN-14382; MetaCyc:RXN-9788; PMID:12860127; PMID:9632726;
    PMID:10781607; PMID:11438688; PMID:19923213; PMID:17403671; PMID:15326535; PMID:6284709;
    PMID:16388576; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:G7325-MONOMER; MetaCyc:DXS-MONOMER;
    MetaCyc:THIG-MONOMER; MetaCyc:THIH-MONOMER; RHEA:12606; RHEA:15914; RHEA:17458;
    RHEA:19894; RHEA:24841; RHEA:26298; RHEA:26362; RHEA:43341; RHEA:43345; RHEA:47845;
    PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:THI-P-KIN-MONOMER; PMID:9371765;
    PMID:17969213
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Every directed Rhea 142 equation and ChEBI 255 material role was independently
    replayed. Five sulfur-carrier states denote whole proteins, with unchanged carrier-family
    cancellation in formal atom and charge accounting. Native two-step ThiI relay
    chemistry is not duplicated alongside the current net sulfur-transfer equation.
    Net NADPH or generic donor assignments do not settle immediate physiological electron
    transfer. Reaction handoffs express shared material, not channeling or compulsory
    temporal order.
  accessed_at: '2026-12-12T10:09:26Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P30136; UniProtKB:P76422; UniProtKB:P30137; UniProtKB:P0AGG0;
    UniProtKB:P30138; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77718; UniProtKB:P77488;
    UniProtKB:P0A6B7; UniProtKB:O32583; MetaCyc:THISYN-PWY; MetaCyc:PWY-6890; MetaCyc:PWY-6892;
    MetaCyc:PWY-6894; MetaCyc:CPLX0-248; MetaCyc:CPLX0-743; MetaCyc:CPLX0-3949; RHEA:17457;
    RHEA:43344; RHEA:43340; RHEA:12605; RHEA:26361; RHEA:26297; RHEA:24840; RHEA:19893;
    RHEA:47844; RHEA:15913; MetaCyc:RXN0-308; MetaCyc:RXN-9789; MetaCyc:DXS-RXN; MetaCyc:RXN-11319;
    MetaCyc:THIAZOLSYN2-RXN; MetaCyc:PYRIMSYN1-RXN; MetaCyc:PYRIMSYN3-RXN; MetaCyc:RXN-12611;
    MetaCyc:THI-P-KIN-RXN; MetaCyc:RXN-14382; MetaCyc:RXN-9788; PMID:12860127; PMID:9632726;
    PMID:10781607; PMID:11438688; PMID:19923213; PMID:17403671; PMID:15326535; PMID:6284709;
    PMID:16388576; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:G7325-MONOMER; MetaCyc:DXS-MONOMER;
    MetaCyc:THIG-MONOMER; MetaCyc:THIH-MONOMER; RHEA:12606; RHEA:15914; RHEA:17458;
    RHEA:19894; RHEA:24841; RHEA:26298; RHEA:26362; RHEA:43341; RHEA:43345; RHEA:47845;
    PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:THI-P-KIN-MONOMER; PMID:9371765;
    PMID:17969213
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Reviewed E. coli K-12 reference proteins remain distinct from recombinant
    preparations. Dxs derives from LJ110/W3110 and was expressed in JM109; the later
    2O1S BL21(DE3) SeMet sample has a terminal extension. The ThiFS crystal uses BL834(DE3)/pCLK1405,
    and PDB entities confirm ThiF versus ThiS chain identities. Anaerobic Fe-S-reconstituted
    ThiGH and monomeric ThiH preparations remain separate from cellular pathway flux.
    ThiD monomer versus native four-subunit assignments remain unresolved.
  accessed_at: '2026-12-12T10:09:26Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: UniProtKB:P30136; UniProtKB:P76422; UniProtKB:P30137; UniProtKB:P0AGG0;
    UniProtKB:P30138; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77718; UniProtKB:P77488;
    UniProtKB:P0A6B7; UniProtKB:O32583; MetaCyc:THISYN-PWY; MetaCyc:PWY-6890; MetaCyc:PWY-6892;
    MetaCyc:PWY-6894; MetaCyc:CPLX0-248; MetaCyc:CPLX0-743; MetaCyc:CPLX0-3949; RHEA:17457;
    RHEA:43344; RHEA:43340; RHEA:12605; RHEA:26361; RHEA:26297; RHEA:24840; RHEA:19893;
    RHEA:47844; RHEA:15913; MetaCyc:RXN0-308; MetaCyc:RXN-9789; MetaCyc:DXS-RXN; MetaCyc:RXN-11319;
    MetaCyc:THIAZOLSYN2-RXN; MetaCyc:PYRIMSYN1-RXN; MetaCyc:PYRIMSYN3-RXN; MetaCyc:RXN-12611;
    MetaCyc:THI-P-KIN-RXN; MetaCyc:RXN-14382; MetaCyc:RXN-9788; PMID:12860127; PMID:9632726;
    PMID:10781607; PMID:11438688; PMID:19923213; PMID:17403671; PMID:15326535; PMID:6284709;
    PMID:16388576; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:G7325-MONOMER; MetaCyc:DXS-MONOMER;
    MetaCyc:THIG-MONOMER; MetaCyc:THIH-MONOMER; RHEA:12606; RHEA:15914; RHEA:17458;
    RHEA:19894; RHEA:24841; RHEA:26298; RHEA:26362; RHEA:43341; RHEA:43345; RHEA:47845;
    PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:THI-P-KIN-MONOMER; PMID:9371765;
    PMID:17969213
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete ThiF/ThiS, ThiGH, Dxs and selected modern ThiC article text was
    inspected with explicitly recorded figure and supplement limits. ThiF C184S loses
    acyldisulfide formation and thiazole complementation but retains ThiS thiocarboxylation.
    ThiH assays directly measure p-cresol and glyoxylate; dehydroglycine is an inferred
    unstable intermediate. Glyoxylate inhibition is preparation-specific and preserves
    uncoupled SAM cleavage; ammonium alone did not inhibit. MTAN was included in inhibition
    assays. Modern Arabidopsis/Caulobacter ThiC mechanisms are not E. coli-specific
    elementary measurements.
  accessed_at: '2026-12-12T10:09:26Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: UniProtKB:P30136; UniProtKB:P76422; UniProtKB:P30137; UniProtKB:P0AGG0;
    UniProtKB:P30138; UniProtKB:P30139; UniProtKB:P30140; UniProtKB:P77718; UniProtKB:P77488;
    UniProtKB:P0A6B7; UniProtKB:O32583; MetaCyc:THISYN-PWY; MetaCyc:PWY-6890; MetaCyc:PWY-6892;
    MetaCyc:PWY-6894; MetaCyc:CPLX0-248; MetaCyc:CPLX0-743; MetaCyc:CPLX0-3949; RHEA:17457;
    RHEA:43344; RHEA:43340; RHEA:12605; RHEA:26361; RHEA:26297; RHEA:24840; RHEA:19893;
    RHEA:47844; RHEA:15913; MetaCyc:RXN0-308; MetaCyc:RXN-9789; MetaCyc:DXS-RXN; MetaCyc:RXN-11319;
    MetaCyc:THIAZOLSYN2-RXN; MetaCyc:PYRIMSYN1-RXN; MetaCyc:PYRIMSYN3-RXN; MetaCyc:RXN-12611;
    MetaCyc:THI-P-KIN-RXN; MetaCyc:RXN-14382; MetaCyc:RXN-9788; PMID:12860127; PMID:9632726;
    PMID:10781607; PMID:11438688; PMID:19923213; PMID:17403671; PMID:15326535; PMID:6284709;
    PMID:16388576; MetaCyc:HMP-P-KIN-CPLX; MetaCyc:G7325-MONOMER; MetaCyc:DXS-MONOMER;
    MetaCyc:THIG-MONOMER; MetaCyc:THIH-MONOMER; RHEA:12606; RHEA:15914; RHEA:17458;
    RHEA:19894; RHEA:24841; RHEA:26298; RHEA:26362; RHEA:43341; RHEA:43345; RHEA:47845;
    PMID:10075431; PMID:4567662; PMID:38799670; MetaCyc:THI-P-KIN-MONOMER; PMID:9371765;
    PMID:17969213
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
  reference: data/pathways/thiamine-diphosphate-biosynthesis-i.yaml; pages/records/MetaCyc_THISYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:09:26Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 106 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thiamin-metacyc-sources.json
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
  summary: Reviewed E. coli K-12 reference proteins remain distinct from recombinant
    preparations. Dxs derives from LJ110/W3110 and was expressed in JM109; the later
    2O1S BL21(DE3) SeMet sample has a terminal extension. The ThiFS crystal uses BL834(DE3)/pCLK1405,
    and PDB entities confirm ThiF versus ThiS chain identities. Anaerobic Fe-S-reconstituted
    ThiGH and monomeric ThiH preparations remain separate from cellular pathway flux.
    ThiD monomer versus native four-subunit assignments remain unresolved.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:THISYN-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Every directed Rhea 142 equation and ChEBI 255 material role was independently
    replayed. Five sulfur-carrier states denote whole proteins, with unchanged carrier-family
    cancellation in formal atom and charge accounting. Native two-step ThiI relay
    chemistry is not duplicated alongside the current net sulfur-transfer equation.
    Net NADPH or generic donor assignments do not settle immediate physiological electron
    transfer. Reaction handoffs express shared material, not channeling or compulsory
    temporal order.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:THISYN-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete ThiF/ThiS, ThiGH, Dxs and selected modern ThiC article text was
    inspected with explicitly recorded figure and supplement limits. ThiF C184S loses
    acyldisulfide formation and thiazole complementation but retains ThiS thiocarboxylation.
    ThiH assays directly measure p-cresol and glyoxylate; dehydroglycine is an inferred
    unstable intermediate. Glyoxylate inhibition is preparation-specific and preserves
    uncoupled SAM cleavage; ammonium alone did not inhibit. MTAN was included in inhibition
    assays. Modern Arabidopsis/Caulobacter ThiC mechanisms are not E. coli-specific
    elementary measurements.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:THISYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: 'All 92 original edges remain, with 14 supported additions: 11 exact material
    handoffs, native ThiL magnesium attribution, isolated monomeric ThiH activity
    and conditional glyoxylate inhibition. Ten net reactions, 59 material roles and
    four assembly coefficients are checked. All four original protein mappings remain.
    Eleven native child reactions are represented with the two sulfur-relay steps
    collapsed into one current net reaction. ThiI stimulation is retained without
    asserting universal indispensability; six-plus-six ThiGH assembly is preparation-specific.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reviewed E. coli K-12 reference proteins remain distinct from recombinant
      preparations. Dxs derives from LJ110/W3110 and was expressed in JM109; the later
      2O1S BL21(DE3) SeMet sample has a terminal extension. The ThiFS crystal uses
      BL834(DE3)/pCLK1405, and PDB entities confirm ThiF versus ThiS chain identities.
      Anaerobic Fe-S-reconstituted ThiGH and monomeric ThiH preparations remain separate
      from cellular pathway flux. ThiD monomer versus native four-subunit assignments
      remain unresolved.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Every directed Rhea 142 equation and ChEBI 255 material role was independently
      replayed. Five sulfur-carrier states denote whole proteins, with unchanged carrier-family
      cancellation in formal atom and charge accounting. Native two-step ThiI relay
      chemistry is not duplicated alongside the current net sulfur-transfer equation.
      Net NADPH or generic donor assignments do not settle immediate physiological
      electron transfer. Reaction handoffs express shared material, not channeling
      or compulsory temporal order.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'All 92 original edges remain, with 14 supported additions: 11 exact material
      handoffs, native ThiL magnesium attribution, isolated monomeric ThiH activity
      and conditional glyoxylate inhibition. Ten net reactions, 59 material roles
      and four assembly coefficients are checked. All four original protein mappings
      remain. Eleven native child reactions are represented with the two sulfur-relay
      steps collapsed into one current net reaction. ThiI stimulation is retained
      without asserting universal indispensability; six-plus-six ThiGH assembly is
      preparation-specific.'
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
  - MetaCyc:THISYN-PWY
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
  - MetaCyc:THISYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:THISYN-PWY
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
