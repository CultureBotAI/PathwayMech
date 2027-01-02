# Yeast kynurenine chemistry and construct-scoped catalyst evidence

- Review: 20261214T001105Z-kynurenine-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T23:27:23Z
- Finished UTC: 2026-12-14T00:11:05Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The51-edge graph has24 balanced material roles, five exact protein mappings and four scoped pathway connections. Direct Bna4 activity/FAD evidence is qualified to a deletion construct. Valid Bna1 protonation is retained; exact BNA5 substrate activity and BNA1 structural allele transfer remain unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base b3ce91bbda4d82d5b8a337231ca402a3ca8549a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5651 | data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml | maintained | L-tryptophan degradation to 2-amino-3-carboxymuconate semialdehyde |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5651 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5651 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5651 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5651 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5651 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5651 | ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-5651 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5651 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5651 | Eight existing mapping locators refreshed and one verified protein mapping pair added; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch104/kgx | passed | True | gomodel:YeastPathways_PWY-5651 | All 51 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5651 | No whitespace errors. |

## Scientific And Domain Assessments

### Balanced native chemistry and conditional pathway connections

graph: supported. Targets: gomodel:YeastPathways_PWY-5651.

Twenty-four material roles independently balance elements and charge. Valid Bna1 protonation and four scoped pathway connections are preserved. Balance alone does not assign an exact catalyst or establish transport across the unresolved Bna4 membrane boundary.

### Distinct experimental constructs and conflicting evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY-5651.

Bna4 activity and FAD evidence retain the active C-terminal-deletion preparation. Bna1 nickel-bound structural data retain the Asp47 versus current Gly47 mismatch; modeled intermediates are not asserted as observed. The prepared Bna5 follow-up distinguishes W303-derived cell extracts and racemic substrate from purified S288C L-specific turnover.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5651.

The selected page graph retains declared coefficients. KGX endpoints, predicates, descriptions, evidence, references and qualifiers match the native record; the missing separate coefficient column remains a known technical limitation.

## Findings

### bna5-substrate: Integrate Bna5 extract assays and preserve stereochemical limits

major / open / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna5-substrate.

The native edge still relies on pathway genetics and HAMAP for the hydroxylated reaction. Newly inspected original Methods/Table2 show BNA5-dependent turnover of DL-3-hydroxykynurenine in W303-derived extracts, with deletion and centromeric pMN231 rescue. These available primary assay data and construct context should be integrated. Purified L-specific turnover, exact S288C allele equivalence and direct PLP dependence remain unresolved.

### bna1-structural-allele: Resolve bna1 structural allele evidence

minor / open / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna1-structural-allele.

The nickel-bound2006 structural construct has Asp47 whereas current P47096 has Gly47. Exact allele equivalence and physiological metal occupancy are not resolved; modeled intermediates and nickel catalysis are not asserted.

### bna4-compartment: Resolve bna4 compartment evidence

minor / open / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna4-compartment.

Outer-membrane localization does not identify the active-site-facing compartment. Two broad pathway-order edges avoid asserting direct metabolite transfer across this unresolved boundary.

## Recommended Actions And Acceptance Checks

### resolve-bna5-substrate

Integrate the prepared, fully read Bna5 follow-up through native history, then regenerate and review. Preserve the DL-substrate, cell-extract and W303 experimental scope; assess purified stereospecific activity and PLP separately.

- Represent the original Table2 deletion/rescue results and Methods2.3 racemic substrate accurately.
- Record W303-derived CN008-1A/MNY03-1C and centromeric pMN231; do not equate these with a purified S288C reference protein.
- Preserve rule grades on the exact L-substrate equation and PLP assignment unless separate primary evidence resolves them.

### resolve-bna1-structural-allele

Inspect exact primary assays and experimental constructs; refine source-limited assertions while preserving archived originals. Do not infer uncharacterized membrane transfer or native activity from structural models.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-bna4-compartment

Inspect exact primary assays and experimental constructs; refine source-limited assertions while preserving archived originals. Do not infer uncharacterized membrane transfer or native activity from structural models.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-5651; UniProtKB:P47096; UniProtKB:P38169; UniProtKB:P47039; UniProtKB:Q05979; UniProtKB:Q04066; UniProtKB:P47125; RHEA:13009; RHEA:17953; RHEA:20545; RHEA:24536; RHEA:25143; gomodel-reading-receipt.json; protein-reading-receipt.json; chemistry-reading-receipt.json; exact authority proposals | supports | Whole selected GO-CAM model and native pathway XML, the selected current UniProt fields and independently balanced directional Rhea roles were inspected. Five exact source-to-protein mappings are preserved; Bna1 structural allele equivalence is not inferred from the current protein identity. |
| primary | https://doi.org/10.1016/s0014-5793(98)00153-7; https://doi.org/10.1021/bi701172v; https://doi.org/10.1007/s00239-010-9412-5; https://doi.org/10.1016/s0014-5793(02)02585-1; https://doi.org/10.1016/j.chembiol.2018.01.008; https://doi.org/10.1038/nature12039; https://doi.org/10.1110/ps.051967906; PMID-specific reading receipts; primary-abstract-reading-receipt.json | supports | The 2013 original XML supports active Bna4 C-terminal-deletion preparations and FAD-dependent enzyme scope; the 2006 original HTML supports nickel-bound Bna1 structural observations with a sequence mismatch. Other selected publication objects in the maintained record are explicitly abstract-only. The separately listed 2002 Bna5 full-text follow-up supports stronger extract-level evidence not yet integrated in this native version. |
| bna5-followup | https://doi.org/10.1016/S0014-5793(02)02585-1; Original publisher PDF pp97-98 and100-101; Methods2.1-2.3, Table1, Table2 and section3.5. Primary-reading-receipt.json in bna5-substrate-primary-followup. | supports | The already registered full-text original supports BNA5-dependent DL-3-hydroxykynurenine turnover in W303-derived cell extracts: deletion removes activity and pMN231 restores it. These full-text data were identified after batch104 native curation; the reviewed native record still cites only the abstract. A fully read follow-up candidate is prepared but not yet applied. |
| projection | data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml; pages/records/gomodel_YeastPathways_PWY-5651.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 51 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/kynurenine-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Some primary methods remain unavailable; only recorded reading scopes are claimed.
- Exact S288C experimental allele equivalence and membrane topology are not universally established.
- Bna1 structural Table1 and figure pixels, Bna4 figure pixels and supplements remain uninspected.
- A newly inspected Bna5 original supports stronger extract-level evidence than the maintained abstract-only description. The prepared follow-up is not native-applied and does not close purified or stereochemical limits.
- The current KGX export omits the separate native coefficient field. Native YAML and SVG diagrams retain declared coefficients; numeric source assertions remain in exported evidence. A guarded technical correction is prepared but not applied. Export agreement here covers endpoints, predicates, descriptions, evidence, references and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify44 material roles and9 protein mappings; add Crc1 exchange and CAT2 isoform scope, narrow YAT1 localization, remove the disputed YAT2 connection and preserve Bna1 protonation and construct limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T001105Z-kynurenine-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast kynurenine chemistry and construct-scoped catalyst evidence
started_at: '2026-12-13T23:27:23Z'
finished_at: '2026-12-14T00:11:05Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The51-edge graph has24 balanced material roles, five exact protein mappings
  and four scoped pathway connections. Direct Bna4 activity/FAD evidence is qualified
  to a deletion construct. Valid Bna1 protonation is retained; exact BNA5 substrate
  activity and BNA1 structural allele transfer remain unresolved.
source:
  git_revision: b3ce91bbda4d82d5b8a337231ca402a3ca8549a4
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 0d358ac1e5569ccbcdb8276c1c58f8e1742558aafc8611d83696186c7c20c250
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    sha256: 7ce83a6995cf7e2df024d9d7e1863cea7be907a4d6169f6d1eaf9e459202f6fe
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-fourth-batch-authority-additions.json
    sha256: e074fe89c411189bbcc691f56c64d747714df6f758efbe67070ad44a1d99d5e4
    role: context
  - path: research/causal_graphs/2026-12-10/kynurenine-yeast-sources.json
    sha256: b6fbe403a7646a7b5c28101852ae68a968f157ddaba7cdb26e2fede481a424fe
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-5651
  path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
  label: L-tryptophan degradation to 2-amino-3-carboxymuconate semialdehyde
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5651
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Eight existing mapping locators refreshed and one verified protein mapping
    pair added; all unrelated parsed export rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch104/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch104/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 51 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-5651; UniProtKB:P47096; UniProtKB:P38169; UniProtKB:P47039;
    UniProtKB:Q05979; UniProtKB:Q04066; UniProtKB:P47125; RHEA:13009; RHEA:17953;
    RHEA:20545; RHEA:24536; RHEA:25143
  locator: gomodel-reading-receipt.json; protein-reading-receipt.json; chemistry-reading-receipt.json;
    exact authority proposals
  summary: Whole selected GO-CAM model and native pathway XML, the selected current
    UniProt fields and independently balanced directional Rhea roles were inspected.
    Five exact source-to-protein mappings are preserved; Bna1 structural allele equivalence
    is not inferred from the current protein identity.
  accessed_at: '2026-12-14T00:11:05Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1016/s0014-5793(98)00153-7; https://doi.org/10.1021/bi701172v;
    https://doi.org/10.1007/s00239-010-9412-5; https://doi.org/10.1016/s0014-5793(02)02585-1;
    https://doi.org/10.1016/j.chembiol.2018.01.008; https://doi.org/10.1038/nature12039;
    https://doi.org/10.1110/ps.051967906
  locator: PMID-specific reading receipts; primary-abstract-reading-receipt.json
  summary: The 2013 original XML supports active Bna4 C-terminal-deletion preparations
    and FAD-dependent enzyme scope; the 2006 original HTML supports nickel-bound Bna1
    structural observations with a sequence mismatch. Other selected publication objects
    in the maintained record are explicitly abstract-only. The separately listed 2002
    Bna5 full-text follow-up supports stronger extract-level evidence not yet integrated
    in this native version.
  accessed_at: '2026-12-14T00:11:05Z'
  support: supports
- evidence_id: bna5-followup
  kind: primary_source
  reference: https://doi.org/10.1016/S0014-5793(02)02585-1
  locator: Original publisher PDF pp97-98 and100-101; Methods2.1-2.3, Table1, Table2
    and section3.5. Primary-reading-receipt.json in bna5-substrate-primary-followup.
  snapshot_sha256: affce6b53ab715e8441067368bc743e97de3f11fcc86c6977787cba875ad75d0
  summary: 'The already registered full-text original supports BNA5-dependent DL-3-hydroxykynurenine
    turnover in W303-derived cell extracts: deletion removes activity and pMN231 restores
    it. These full-text data were identified after batch104 native curation; the reviewed
    native record still cites only the abstract. A fully read follow-up candidate
    is prepared but not yet applied.'
  accessed_at: '2026-12-14T00:11:05Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml;
    pages/records/gomodel_YeastPathways_PWY-5651.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T00:11:05Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 51 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/kynurenine-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T00:11:05Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Balanced native chemistry and conditional pathway connections
  outcome: supported
  summary: Twenty-four material roles independently balance elements and charge. Valid
    Bna1 protonation and four scoped pathway connections are preserved. Balance alone
    does not assign an exact catalyst or establish transport across the unresolved
    Bna4 membrane boundary.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- assessment_id: scope
  area: evidence
  topic: Distinct experimental constructs and conflicting evidence
  outcome: supported
  summary: Bna4 activity and FAD evidence retain the active C-terminal-deletion preparation.
    Bna1 nickel-bound structural data retain the Asp47 versus current Gly47 mismatch;
    modeled intermediates are not asserted as observed. The prepared Bna5 follow-up
    distinguishes W303-derived cell extracts and racemic substrate from purified S288C
    L-specific turnover.
  evidence_ids:
  - primary
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected page graph retains declared coefficients. KGX endpoints, predicates,
    descriptions, evidence, references and qualifiers match the native record; the
    missing separate coefficient column remains a known technical limitation.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  evidence_ids:
  - projection
findings:
- finding_id: bna5-substrate
  issue_key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna5-substrate
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Integrate Bna5 extract assays and preserve stereochemical limits
  description: The native edge still relies on pathway genetics and HAMAP for the
    hydroxylated reaction. Newly inspected original Methods/Table2 show BNA5-dependent
    turnover of DL-3-hydroxykynurenine in W303-derived extracts, with deletion and
    centromeric pMN231 rescue. These available primary assay data and construct context
    should be integrated. Purified L-specific turnover, exact S288C allele equivalence
    and direct PLP dependence remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  field_paths:
  - mechanistic_edges[edge-037]
  evidence_ids:
  - native
  - primary
  - bna5-followup
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
- finding_id: bna1-structural-allele
  issue_key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna1-structural-allele
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Resolve bna1 structural allele evidence
  description: The nickel-bound2006 structural construct has Asp47 whereas current
    P47096 has Gly47. Exact allele equivalence and physiological metal occupancy are
    not resolved; modeled intermediates and nickel catalysis are not asserted.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  field_paths:
  - mechanistic_edges[edge-012]
  - mechanistic_edges[cofactor-aad2d86e86e3]
  evidence_ids:
  - native
  - primary
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
- finding_id: bna4-compartment
  issue_key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna4-compartment
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Resolve bna4 compartment evidence
  description: Outer-membrane localization does not identify the active-site-facing
    compartment. Two broad pathway-order edges avoid asserting direct metabolite transfer
    across this unresolved boundary.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  field_paths:
  - mechanistic_edges[location-815c04a28bf2]
  - mechanistic_edges[bna7-to-bna4]
  - mechanistic_edges[bna4-to-bna5]
  evidence_ids:
  - native
  - primary
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
actions:
- action_id: resolve-bna5-substrate
  description: Integrate the prepared, fully read Bna5 follow-up through native history,
    then regenerate and review. Preserve the DL-substrate, cell-extract and W303 experimental
    scope; assess purified stereospecific activity and PLP separately.
  finding_ids:
  - bna5-substrate
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  acceptance_checks:
  - Represent the original Table2 deletion/rescue results and Methods2.3 racemic substrate
    accurately.
  - Record W303-derived CN008-1A/MNY03-1C and centromeric pMN231; do not equate these
    with a purified S288C reference protein.
  - Preserve rule grades on the exact L-substrate equation and PLP assignment unless
    separate primary evidence resolves them.
- action_id: resolve-bna1-structural-allele
  description: Inspect exact primary assays and experimental constructs; refine source-limited
    assertions while preserving archived originals. Do not infer uncharacterized membrane
    transfer or native activity from structural models.
  finding_ids:
  - bna1-structural-allele
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-bna4-compartment
  description: Inspect exact primary assays and experimental constructs; refine source-limited
    assertions while preserving archived originals. Do not infer uncharacterized membrane
    transfer or native activity from structural models.
  finding_ids:
  - bna4-compartment
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
limitations:
- Agent self-review, not independent or human approval.
- Some primary methods remain unavailable; only recorded reading scopes are claimed.
- Exact S288C experimental allele equivalence and membrane topology are not universally
  established.
- Bna1 structural Table1 and figure pixels, Bna4 figure pixels and supplements remain
  uninspected.
- A newly inspected Bna5 original supports stronger extract-level evidence than the
  maintained abstract-only description. The prepared follow-up is not native-applied
  and does not close purified or stereochemical limits.
- The current KGX export omits the separate native coefficient field. Native YAML
  and SVG diagrams retain declared coefficients; numeric source assertions remain
  in exported evidence. A guarded technical correction is prepared but not applied.
  Export agreement here covers endpoints, predicates, descriptions, evidence, references
  and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify44 material roles
  and9 protein mappings; add Crc1 exchange and CAT2 isoform scope, narrow YAT1 localization,
  remove the disputed YAT2 connection and preserve Bna1 protonation and construct
  limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
