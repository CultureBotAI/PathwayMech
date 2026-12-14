# Scientific self-review of Bna5 extract evidence in the yeast kynurenine pathway

- Review: 20261214T011523Z-bna5-substrate-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T00:30:54Z
- Finished UTC: 2026-12-14T01:15:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 51 directed edges and 24 balanced material roles are retained. Original BNA5 deletion/rescue assays now support hydroxylated-substrate turnover in W303-derived cell extracts, with racemic substrate and construct limits. Exact L-specific turnover, PLP dependence, Bna1 allele equivalence and Bna4 membrane orientation remain unresolved.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded follow-up changes.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base be723828a3713ce92dc732cd31bbccdcb9ef005b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5651 | data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml | maintained | L-tryptophan degradation to 2-amino-3-carboxymuconate semialdehyde |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5651 | Actual check exited0 at 2026-12-14T00:15:06.514198+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5651 | Actual check exited0 at 2026-12-14T00:16:10.414704+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-bna5-glcb/kgx | passed | True | gomodel:YeastPathways_PWY-5651 | Actual check exited0 at 2026-12-14T00:17:07.163188+00:00. Scientific support is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-5651 | Actual check exited0 at 2026-12-14T00:17:07.604411+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5651 | Actual check exited0 at 2026-12-14T00:18:31.103425+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5651 | Actual check exited0 at 2026-12-14T00:19:36.791086+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5651 | Actual check exited0 at 2026-12-14T00:19:50.672911+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5651 | Actual check exited0 at 2026-12-14T00:21:50.530716+00:00. Scientific support is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5651 | Actual check exited0 at 2026-12-14T00:28:24.166733+00:00. Scientific support is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5651 | ========== 8294 passed, 3 skipped, 12 warnings in 2810.00s (0:46:49) =========== |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5651 | No whitespace errors. |

## Scientific And Domain Assessments

### Pathway, protein and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-5651.

The yeast kynurenine route and five reference-protein mappings are retained. BNA5-dependent extract activity is explicitly distinguished from a purified S288C protein and from enantiopure L specificity.

### Material balance and pathway connections

graph: supported. Targets: gomodel:YeastPathways_PWY-5651.

All 51 triples and 24 material roles retain five balanced equations, two conditional cytosolic handoffs and two broad pathway-order edges. Unresolved transfer across the Bna4 membrane is not represented as a measured transport mechanism.

### Integration of available Bna5 primary assays

evidence: supported. Targets: gomodel:YeastPathways_PWY-5651.

The original deletion/rescue experiment now directly supports the limited BNA5-dependent hydroxylated-substrate claim in edge 037. The earlier omission of available full-text evidence is corrected without promoting exact stereochemistry, purified turnover or PLP to experimental facts.

### Retained enzyme and construct scope

evidence: supported. Targets: gomodel:YeastPathways_PWY-5651.

The unchanged Bna4 deletion preparation, Bna1 structural mismatch and abstract-only studies retain their earlier evidence grades and explicit limits. No new native-metal or structural-mechanism claim is added.

### Remaining biological questions

evidence: unknown. Targets: gomodel:YeastPathways_PWY-5651.

Purified L-specific Bna5 activity and PLP dependence, exact W303/S288C allele equality, Bna1 structural allele equivalence and Bna4 active-site orientation remain unknown.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5651.

The complete generated projection and every target KGX edge preserve the native assertions and their scope, including numeric coefficients where explicitly declared.

## Findings

### bna5-substrate: Available Bna5 extract assays are integrated with their experimental limits

major / resolved / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna5-substrate.

The updated edge 037 includes the original Table 2 deletion/rescue data and W303/DL-substrate/mixed-extract qualifier. Purified L-specific turnover and PLP dependence remain unestablished and are not represented as newly measured facts.

Disposition: The scoped record defect was omission of the available original extract-assay evidence and its preparation context. Native curation now includes those exact results and retains rule grades on the L-specific equation and PLP; the original experimental limits remain explicit. This closes the integration task, not the separate unresolved biology.

### bna1-structural-allele: Resolve bna1 structural allele evidence

minor / open / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna1-structural-allele.

The nickel-bound2006 structural construct has Asp47 whereas current P47096 has Gly47. Exact allele equivalence and physiological metal occupancy are not resolved; modeled intermediates and nickel catalysis are not asserted.

### bna4-compartment: Resolve bna4 compartment evidence

minor / open / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna4-compartment.

Outer-membrane localization does not identify the active-site-facing compartment. Two broad pathway-order edges avoid asserting direct metabolite transfer across this unresolved boundary.

## Recommended Actions And Acceptance Checks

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
| native | gomodel:YeastPathways_PWY-5651; UniProtKB:P47096/P38169/P47039/Q05979/Q04066/P47125; RHEA:13009/17953/20545/24536/25143; Whole previously inspected GO-CAM/native pathway objects, protein entries, chemistry verification and source archive; unchanged 51 edge triples and five reference-protein mappings. | supports | Exact original source objects and current native baseline are reverified. Five equations,24 material roles and four qualified pathway connections are unchanged. Bna1 retains valid CHEBI:994 plus hydron; the pathway ends at the semialdehyde. |
| prior-primary | DOI:10.1038/nature12039; DOI:10.1110/ps.051967906; selected primary abstracts cited by the prior kynurenine review; Previously inspected 2013 original XML,2006 original HTML and explicitly abstract-only study objects; prior review and source-reading receipts. | supports | Bna4 activity and FAD evidence remain limited to the codon-optimized C-terminal deletion. Nickel-bound Bna1 has Asp47 versus current P47096 Gly47; no observed catalytic intermediate, physiological nickel dependence or exact allele equivalence is inferred. BNA7 methods and some other primary studies remain abstract-only. |
| bna5-extract | DOI:10.1016/S0014-5793(02)02585-1; PMID:12062417; Registered six-page original publisher PDF: printed97 Methods2.1-2.3,98 Table 1,100 Table 2 and 100-101 section3.5; selected original Table 2 pixels; source SHA256 affce6b53ab715e8441067368bc743e97de3f11fcc86c6977787cba875ad75d0. | supports | Table 2 reports hydroxykynurenine activity 17.4(4.4),0,21.3(5.1) and kynurenine 9.2(2.4),0,10.9(4.7), respectively in wild type, bna5 deletion and rescue; units IU x 10^-4/mg protein, S.D. Methods use DL-3-OH-kynurenine and mixed extracts from W303-derived CN008-1A/MNY03-1C with centromeric pMN231. This supports gene-dependent extract turnover, not purified enantiopure L-specific activity or PLP dependence. |
| curation | mechanistic_edges[edge-037]; DOI full-text reference; bna5-glcb-trx-followup-curation.json; Complete candidate delta and 10 changed rendered lines, reconstructed against the exact fully read baseline; native history and final projection receipt. | supports | Original Table 2 cells and exact locator are added to edge 037, together with a construct qualifier distinguishing W303 extracts, racemic substrate and pMN231. All 51 triples, coefficients, other claims and mappings remain unchanged. The exact L equation and PLP retain rule-supported grades. |
| projection | gomodel:YeastPathways_PWY-5651 native YAML and generated page/KGX exports; Final semantic projection and complete KGX comparison, including the corrected explicit coefficient column. | supports | Final endpoints, predicates, coefficients, descriptions, evidence, reference metadata and construct qualifiers equal native values. Unspecified coefficients remain blank; no values are invented. Final residual history/template changes are read before saving this review. |

## Limits And Additional Notes

- Same-agent scientific self-review; no independent or human approval.
- A terminal finding disposition concerns the corrected record assertion, not proof of a previously unavailable biological effect. Remaining experimental questions are stated separately.
- Only the declared source, text, figure and supplement reading scopes are claimed. Exact source-file reuse does not broaden the earlier inspection.
- Original local library objects are hash-verified. Historical publication receipts are retained; pending Drive publication is not reported as successful sharing.
- This assessment covers one maintained record. Other corpus records require their own completed assessment.
- Bna1 structural Table 1/figure pixels, Bna4 figure pixels and supplements remain uninspected. Other selected studies retain their prior abstract-only scope.
- The Bna5 original was read only for selected Methods, Tables 1-2, section3.5 and discussion pages. The online three-experiment footnote is not visible in the retained PDF and is not added to native evidence.
- Two minor findings remain open: Bna1 structural-allele equivalence and Bna4 membrane orientation. These limits are already retained in the graph descriptions and construct scope.
- All285 native files and the three changed technical inputs remained unchanged throughout the full test run.
- Earlier complete source/record/projection readings are reused only through exact baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable primary experiments or imply whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T011523Z-bna5-substrate-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Bna5 extract evidence in the yeast kynurenine pathway
started_at: '2026-12-14T00:30:54Z'
finished_at: '2026-12-14T01:15:23Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed the complete target; no independent
    or human approval.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: All 51 directed edges and 24 balanced material roles are retained. Original
  BNA5 deletion/rescue assays now support hydroxylated-substrate turnover in W303-derived
  cell extracts, with racemic substrate and construct limits. Exact L-specific turnover,
  PLP dependence, Bna1 allele equivalence and Bna4 membrane orientation remain unresolved.
source:
  git_revision: be723828a3713ce92dc732cd31bbccdcb9ef005b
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
    sha256: 3fa35e9635e9791ff6f062e6efab042452f473d18665ad96dbd5f9a42adaf6f1
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/bna5-glcb-trx-followup-curation.json
    sha256: 1d99343588b9c25faabe462cc34258beb2c3f64aef1405441c696acf0a2105b8
    role: context
  - path: research/causal_graphs/2026-12-10/bna5-glcb-trx-followup-serialization.json
    sha256: 61be0f694e86f835834ea2609928b6eeac0696d49f6f993a49789c408194dd6e
    role: context
  - path: research/causal_graphs/2026-12-10/kgx-coefficient-export-check.json
    sha256: 9580f9d24fb8d325ca2a7a0818c1434adb2927c6481a14787f68e45cbab93cd8
    role: context
  - path: research/causal_graphs/2026-12-10/kynurenine-yeast-sources.json
    sha256: b6fbe403a7646a7b5c28101852ae68a968f157ddaba7cdb26e2fede481a424fe
    role: context
  - path: reviews/structured/20261214T001105Z-kynurenine-yeast-causal-graph/review.yaml
    sha256: 733de07ac6bb2979bf2af4c638909023cef37f97c1c81eb8766eb2a75126e7fe
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
  - path: tests/test_kgx_export.py
    sha256: 0e6d9623fc85adb6e34aa4160214dd9d09d7b130e00a5878e8dc5aab7a4d719f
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
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded follow-up changes.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5651
checks:
- check_id: gate-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:15:06.514198+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:16:10.414704+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-bna5-glcb/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-bna5-glcb/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:17:07.163188+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:17:07.604411+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:18:31.103425+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:19:36.791086+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:19:50.672911+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:21:50.530716+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:28:24.166733+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2810.00s (0:46:49) ===========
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
  reference: gomodel:YeastPathways_PWY-5651; UniProtKB:P47096/P38169/P47039/Q05979/Q04066/P47125;
    RHEA:13009/17953/20545/24536/25143
  locator: Whole previously inspected GO-CAM/native pathway objects, protein entries,
    chemistry verification and source archive; unchanged 51 edge triples and five
    reference-protein mappings.
  summary: Exact original source objects and current native baseline are reverified.
    Five equations,24 material roles and four qualified pathway connections are unchanged.
    Bna1 retains valid CHEBI:994 plus hydron; the pathway ends at the semialdehyde.
  support: supports
  accessed_at: '2026-12-13T21:09:09Z'
- evidence_id: prior-primary
  kind: primary_source
  reference: DOI:10.1038/nature12039; DOI:10.1110/ps.051967906; selected primary abstracts
    cited by the prior kynurenine review
  locator: Previously inspected 2013 original XML,2006 original HTML and explicitly
    abstract-only study objects; prior review and source-reading receipts.
  summary: Bna4 activity and FAD evidence remain limited to the codon-optimized C-terminal
    deletion. Nickel-bound Bna1 has Asp47 versus current P47096 Gly47; no observed
    catalytic intermediate, physiological nickel dependence or exact allele equivalence
    is inferred. BNA7 methods and some other primary studies remain abstract-only.
  support: supports
  accessed_at: '2026-12-13T21:09:09Z'
- evidence_id: bna5-extract
  kind: primary_source
  reference: DOI:10.1016/S0014-5793(02)02585-1; PMID:12062417
  locator: 'Registered six-page original publisher PDF: printed97 Methods2.1-2.3,98
    Table 1,100 Table 2 and 100-101 section3.5; selected original Table 2 pixels;
    source SHA256 affce6b53ab715e8441067368bc743e97de3f11fcc86c6977787cba875ad75d0.'
  summary: Table 2 reports hydroxykynurenine activity 17.4(4.4),0,21.3(5.1) and kynurenine
    9.2(2.4),0,10.9(4.7), respectively in wild type, bna5 deletion and rescue; units
    IU x 10^-4/mg protein, S.D. Methods use DL-3-OH-kynurenine and mixed extracts
    from W303-derived CN008-1A/MNY03-1C with centromeric pMN231. This supports gene-dependent
    extract turnover, not purified enantiopure L-specific activity or PLP dependence.
  support: supports
  accessed_at: '2026-12-13T21:09:09Z'
- evidence_id: curation
  kind: record_content
  reference: mechanistic_edges[edge-037]; DOI full-text reference; bna5-glcb-trx-followup-curation.json
  locator: Complete candidate delta and 10 changed rendered lines, reconstructed against
    the exact fully read baseline; native history and final projection receipt.
  summary: Original Table 2 cells and exact locator are added to edge 037, together
    with a construct qualifier distinguishing W303 extracts, racemic substrate and
    pMN231. All 51 triples, coefficients, other claims and mappings remain unchanged.
    The exact L equation and PLP retain rule-supported grades.
  support: supports
  accessed_at: '2026-12-13T21:09:09Z'
- evidence_id: projection
  kind: record_content
  reference: gomodel:YeastPathways_PWY-5651 native YAML and generated page/KGX exports
  locator: Final semantic projection and complete KGX comparison, including the corrected
    explicit coefficient column.
  summary: Final endpoints, predicates, coefficients, descriptions, evidence, reference
    metadata and construct qualifiers equal native values. Unspecified coefficients
    remain blank; no values are invented. Final residual history/template changes
    are read before saving this review.
  support: supports
  accessed_at: '2026-12-14T00:19:46Z'
assessments:
- assessment_id: identity
  area: identity
  topic: Pathway, protein and experimental identity
  outcome: supported
  summary: The yeast kynurenine route and five reference-protein mappings are retained.
    BNA5-dependent extract activity is explicitly distinguished from a purified S288C
    protein and from enantiopure L specificity.
  evidence_ids:
  - native
  - bna5-extract
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- assessment_id: chemistry
  area: graph
  topic: Material balance and pathway connections
  outcome: supported
  summary: All 51 triples and 24 material roles retain five balanced equations, two
    conditional cytosolic handoffs and two broad pathway-order edges. Unresolved transfer
    across the Bna4 membrane is not represented as a measured transport mechanism.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- assessment_id: bna5-support
  area: evidence
  topic: Integration of available Bna5 primary assays
  outcome: supported
  summary: The original deletion/rescue experiment now directly supports the limited
    BNA5-dependent hydroxylated-substrate claim in edge 037. The earlier omission
    of available full-text evidence is corrected without promoting exact stereochemistry,
    purified turnover or PLP to experimental facts.
  evidence_ids:
  - bna5-extract
  - curation
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- assessment_id: other-catalysts
  area: evidence
  topic: Retained enzyme and construct scope
  outcome: supported
  summary: The unchanged Bna4 deletion preparation, Bna1 structural mismatch and abstract-only
    studies retain their earlier evidence grades and explicit limits. No new native-metal
    or structural-mechanism claim is added.
  evidence_ids:
  - prior-primary
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- assessment_id: boundaries
  area: evidence
  topic: Remaining biological questions
  outcome: unknown
  summary: Purified L-specific Bna5 activity and PLP dependence, exact W303/S288C
    allele equality, Bna1 structural allele equivalence and Bna4 active-site orientation
    remain unknown.
  evidence_ids:
  - bna5-extract
  - prior-primary
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The complete generated projection and every target KGX edge preserve the
    native assertions and their scope, including numeric coefficients where explicitly
    declared.
  evidence_ids:
  - projection
  target_ids:
  - gomodel:YeastPathways_PWY-5651
findings:
- finding_id: bna5-substrate
  issue_key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna5-substrate
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Available Bna5 extract assays are integrated with their experimental limits
  description: The updated edge 037 includes the original Table 2 deletion/rescue
    data and W303/DL-substrate/mixed-extract qualifier. Purified L-specific turnover
    and PLP dependence remain unestablished and are not represented as newly measured
    facts.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  field_paths:
  - mechanistic_edges[edge-037]
  evidence_ids:
  - bna5-extract
  - curation
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  disposition_reason: The scoped record defect was omission of the available original
    extract-assay evidence and its preparation context. Native curation now includes
    those exact results and retains rule grades on the L-specific equation and PLP;
    the original experimental limits remain explicit. This closes the integration
    task, not the separate unresolved biology.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-kynurenine-yeast-causal-graph
    finding_id: bna5-substrate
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
  - prior-primary
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-kynurenine-yeast-causal-graph
    finding_id: bna1-structural-allele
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
  - prior-primary
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-kynurenine-yeast-causal-graph
    finding_id: bna4-compartment
actions:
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
- Same-agent scientific self-review; no independent or human approval.
- A terminal finding disposition concerns the corrected record assertion, not proof
  of a previously unavailable biological effect. Remaining experimental questions
  are stated separately.
- Only the declared source, text, figure and supplement reading scopes are claimed.
  Exact source-file reuse does not broaden the earlier inspection.
- Original local library objects are hash-verified. Historical publication receipts
  are retained; pending Drive publication is not reported as successful sharing.
- This assessment covers one maintained record. Other corpus records require their
  own completed assessment.
- Bna1 structural Table 1/figure pixels, Bna4 figure pixels and supplements remain
  uninspected. Other selected studies retain their prior abstract-only scope.
- The Bna5 original was read only for selected Methods, Tables 1-2, section3.5 and
  discussion pages. The online three-experiment footnote is not visible in the retained
  PDF and is not added to native evidence.
- 'Two minor findings remain open: Bna1 structural-allele equivalence and Bna4 membrane
  orientation. These limits are already retained in the graph descriptions and construct
  scope.'
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T001105Z-kynurenine-yeast-causal-graph
  relationship: Successor observation of the updated complete target. Every prior
    finding is explicitly continued or disposed with stable issue key and exact predecessor
    identity; immutable history is preserved.
notes:
- All285 native files and the three changed technical inputs remained unchanged throughout
  the full test run.
- Earlier complete source/record/projection readings are reused only through exact
  baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable
  primary experiments or imply whole-corpus completion.
```
