# Scientific self-review of Saccharomyces cerevisiae mannose degradation

- Review: 20261214T120535Z-mannose-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Retain 34 edges and replace 15 primary-evidence representations with source-checked excerpts and locators. A later inspected 1989 study now supplies reported Hxk2 mannose kinetics, pending native incorporation; Hxk1 direct mannose assays and specific methodological limits keep the existing finding open.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1743 | data/pathways/mannose-degradation.yaml | maintained | mannose degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1743 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | gomodel:YeastPathways_PWY3O-1743 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1743 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1743 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1743 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1743 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1743 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1743 | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1743 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Four original SGD-UniProt mappings remain. Reviewed S288c identities are distinct from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant and revertant backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation and internal peptide evidence support its gene identity but do not sequence-match every historical preparation.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Four activities and seventeen material roles independently balance. Three alternative ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-) into Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate is anomer-unspecified rather than claiming exclusive beta-anomer specificity. Branches do not imply equal simultaneous cellular flux.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The complete 1985 biochemical article was inspected through an author-hosted web extraction. Partially purified native glucokinase phosphorylates mannose in a coupled isomerase/dehydrogenase assay with ATP-omission blanks; GLK1 cloning evidence is separately scoped. HXK1/HXK2 genetic abstracts identify their isozymes but do not directly assay mannose. The full transcription paper shows strong HXK2, weak HXK1 and undetected GLK1 transcript in mannose-grown DBY1315, without proving protein absence or catalytic flux. Pmi40 gene-function and zinc-dependence abstracts distinguish catalytic zinc from inhibition by added zinc.

### Source and graph coverage

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-1743.

All thirty-one original edges, twenty-nine native GO-CAM facts and four protein mappings remain, with three material handoffs added. The newly inspected 1989 Hxk2 paper reports mannose kinetics and growth rescue in defined constructs, but that source is not yet incorporated in the maintained graph. Hxk1 direct mannose support remains uninspected. Hxk2 assay-coupling detail, independent product identification and complete construct-sequence equivalence remain limited; the graph therefore still needs curation.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-1743.

Hxk1 direct mannose experiments remain uninspected. The newly recovered 1989 Hxk2 original supplies Table II mannose kinetics, but its Methods do not explicitly specify the mannose-specific coupling step or independently identify the phosphate product. Incorporation of that evidence into the native Hxk2 edge is pending. Earlier PMID332086 metadata and PMID17248750 CAPTCHA retrievals remain non-full-text; original glucokinase figure pixels, several full gene-function/metal studies, universal assemblies, native metal occupancy and physiological flux remain unresolved.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The final maintained page and KGX export preserve all 34 target edges, all 17 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Scoped follow-up evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Fifteen evidence representations on five edges were checked against four complete indexed abstracts, PMID:7732723 original pages 1–5 with pages 2–3 visually inspected, and selected PMID:3906028 derived Methods/Results. The Hxk1/Hxk2 mannose kinetic finding remains open.

### Hxk2 mannose kinetics and preparation limits

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Table II reports mannose Km 0.08+/-0.01 mM and specific activity 133 unit/mg for wild-type Hxk2; the first-15-residue deletion gives 0.067+/-0.003 mM and 211 unit/mg. S288C-derived hxk1/hxk2 double-null cultures are complemented by wild-type or shortened HXK2. Table IV uses fructose for all enzyme assays, so its culture-carbon-source columns are not mannose kinetic measurements. The short form is a PGK1-promoter/HXK2-codon16 construct, not a PGK1 protein fusion. The stated Methods omit an explicit mannose-specific coupling step; complete peptide sequence, independent product structure, Hxk1 catalysis and physiological flux are not established.

## Findings

### hexokinase-mannose-assays: Hxk1 mannose assays and native integration of Hxk2 evidence remain incomplete

major / open / confirmed; issue key: mannose-yeast-20261212-hexokinase-mannose.

The inspected 1989 Hxk2 original reports wild-type and N-terminal-deletion mannose kinetics and double-null-host growth rescue. The current native Hxk2 edge still lacks this source and says direct historical mannose experiments were not recovered. Its mannose-specific coupling step and independent product identification remain unclear. Direct Hxk1 mannose characterization is still uninspected. Narrow this existing finding to those remaining gaps; the new Hxk2 evidence does not establish Hxk1 activity or complete cellular flux.

## Recommended Actions And Acceptance Checks

### inspect-hexokinase-mannose-assays

Incorporate the inspected 1989 Hxk2 mannose kinetics with its preparation and assay limits through native curation/history. Recover direct Hxk1 mannose characterization and, where accessible, resolve the Hxk2 mannose-specific coupling procedure. Preserve the distinction between reported enzymatic capacity, measured product identity and physiological flux.

- Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate, controls and experimental conditions.
- Update through native curation/history, regenerate projections, pass required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four activities and seventeen material roles independently balance. Three alternative ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-) into Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate is anomer-unspecified rather than claiming exclusive beta-anomer specificity. Branches do not imply equal simultaneous cellular flux. |
| identity | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four original SGD-UniProt mappings remain. Reviewed S288c identities are distinct from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant and revertant backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation and internal peptide evidence support its gene identity but do not sequence-match every historical preparation. |
| primary | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete 1985 biochemical article was inspected through an author-hosted web extraction. Partially purified native glucokinase phosphorylates mannose in a coupled isomerase/dehydrogenase assay with ATP-omission blanks; GLK1 cloning evidence is separately scoped. HXK1/HXK2 genetic abstracts identify their isozymes but do not directly assay mannose. The full transcription paper shows strong HXK2, weak HXK1 and undetected GLK1 transcript in mannose-grown DBY1315, without proving protein absence or catalytic flux. Pmi40 gene-function and zinc-dependence abstracts distinguish catalytic zinc from inhibition by added zinc. |
| boundaries | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | At the earlier source-access pass, original Hxk1/Hxk2 mannose kinetic experiments remain unresolved. An Elsevier response for PMID332086 contains citation metadata only, and a returned PMID17248750 source is a CAPTCHA page; neither is treated as full text. Selected original PMID:7732723 pages 2–3 were later visually inspected; original glucokinase figure pixels remain unavailable; several gene-function and metal studies are abstract-only. Transcription does not quantify pathway flux; Pmi40 transcript induction does not establish increased enzyme activity. Exact kinase assemblies and native metal occupancy remain unverified. The later hxk2-1989-mannose evidence below narrows the Hxk2 portion without changing that historical access date. |
| projection | data/pathways/mannose-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-1743.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 34 target edges, all 17 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mannose-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | .temp/causal-graphs-2026-12-10/mannose-evidence-format-followup/draft.yaml; .temp/causal-graphs-2026-12-10/mannose-evidence-format-followup/reading-receipt.json; SHA256 f77867d19312669fa00c2a8976dd2b9deb6d726ebc95e548e44d6bd997b47e05 | supports | Fifteen evidence representations on five edges were checked against four complete indexed abstracts, PMID:7732723 original pages 1–5 with pages 2–3 visually inspected, and selected PMID:3906028 derived Methods/Results. The Hxk1/Hxk2 mannose kinetic finding remains open. |
| hxk2-1989-mannose | PMID:2674934; DOI:10.1002/prot.340050305; Original licensed Wiley PDF, all six pages text and images; printed pp.218-223, especially Methods p.220 and Table II/III/IV p.222. SHA256 e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3 | supports | Table II reports mannose Km 0.08+/-0.01 mM and specific activity 133 unit/mg for wild-type Hxk2; the first-15-residue deletion gives 0.067+/-0.003 mM and 211 unit/mg. S288C-derived hxk1/hxk2 double-null cultures are complemented by wild-type or shortened HXK2. Table IV uses fructose for all enzyme assays, so its culture-carbon-source columns are not mannose kinetic measurements. The short form is a PGK1-promoter/HXK2-codon16 construct, not a PGK1 protein fusion. The stated Methods omit an explicit mannose-specific coupling step; complete peptide sequence, independent product structure, Hxk1 catalysis and physiological flux are not established. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Hxk1 direct mannose experiments remain uninspected. The newly recovered 1989 Hxk2 original supplies Table II mannose kinetics, but its Methods do not explicitly specify the mannose-specific coupling step or independently identify the phosphate product. Incorporation of that evidence into the native Hxk2 edge is pending. Earlier PMID332086 metadata and PMID17248750 CAPTCHA retrievals remain non-full-text; original glucokinase figure pixels, several full gene-function/metal studies, universal assemblies, native metal occupancy and physiological flux remain unresolved.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Retain all 17 material coefficients, three alternate kinase branches and their shared intermediate handoffs.
- Original figure and abstract access remains scoped by the linked reading receipts; the follow-up does not resolve kinase assemblies, native metal occupancy or cellular flux.
- A later bounded PMID:332086 recovery attempt supplied no original paper; see mannose-kinetics-primary-followup/research-handoff.json. It does not change the earlier source-access dates.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-mannose-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae mannose degradation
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
verdict: needs_curation
scientific_review: true
summary: Retain 34 edges and replace 15 primary-evidence representations with source-checked
  excerpts and locators. A later inspected 1989 study now supplies reported Hxk2 mannose
  kinetics, pending native incorporation; Hxk1 direct mannose assays and specific
  methodological limits keep the existing finding open.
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
  - path: data/pathways/mannose-degradation.yaml
    sha256: abd8f1b5f4ce84d68f36f1b434de27fc9f6494490f41b5363b2b46c91e2514bc
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261212T101442Z-mannose-yeast-causal-graph/review.yaml
    sha256: bf53a28d33fea64f9c0507bbffc10f87fcc66fe10cd6b055ada07f20c1bd03a8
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
- target_id: gomodel:YeastPathways_PWY3O-1743
  path: data/pathways/mannose-degradation.yaml
  label: mannose degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-1743
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  summary: No whitespace errors.
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709;
    UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139;
    PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four activities and seventeen material roles independently balance. Three
    alternative ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-)
    into Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate
    is anomer-unspecified rather than claiming exclusive beta-anomer specificity.
    Branches do not imply equal simultaneous cellular flux.
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709;
    UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139;
    PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four original SGD-UniProt mappings remain. Reviewed S288c identities are
    distinct from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant
    and revertant backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation
    and internal peptide evidence support its gene identity but do not sequence-match
    every historical preparation.
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709;
    UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139;
    PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete 1985 biochemical article was inspected through an author-hosted
    web extraction. Partially purified native glucokinase phosphorylates mannose in
    a coupled isomerase/dehydrogenase assay with ATP-omission blanks; GLK1 cloning
    evidence is separately scoped. HXK1/HXK2 genetic abstracts identify their isozymes
    but do not directly assay mannose. The full transcription paper shows strong HXK2,
    weak HXK1 and undetected GLK1 transcript in mannose-grown DBY1315, without proving
    protein absence or catalytic flux. Pmi40 gene-function and zinc-dependence abstracts
    distinguish catalytic zinc from inhibition by added zinc.
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709;
    UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139;
    PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: At the earlier source-access pass, original Hxk1/Hxk2 mannose kinetic experiments
    remain unresolved. An Elsevier response for PMID332086 contains citation metadata
    only, and a returned PMID17248750 source is a CAPTCHA page; neither is treated
    as full text. Selected original PMID:7732723 pages 2–3 were later visually inspected;
    original glucokinase figure pixels remain unavailable; several gene-function and
    metal studies are abstract-only. Transcription does not quantify pathway flux;
    Pmi40 transcript induction does not establish increased enzyme activity. Exact
    kinase assemblies and native metal occupancy remain unverified. The later hxk2-1989-mannose
    evidence below narrows the Hxk2 portion without changing that historical access
    date.
  accessed_at: '2026-12-13T17:52:52.776200Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mannose-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-1743.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 34 target edges,
    all 17 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mannose-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: record_content
  reference: .temp/causal-graphs-2026-12-10/mannose-evidence-format-followup/draft.yaml
  locator: .temp/causal-graphs-2026-12-10/mannose-evidence-format-followup/reading-receipt.json;
    SHA256 f77867d19312669fa00c2a8976dd2b9deb6d726ebc95e548e44d6bd997b47e05
  accessed_at: '2026-12-13T17:52:52.776200Z'
  support: supports
  summary: Fifteen evidence representations on five edges were checked against four
    complete indexed abstracts, PMID:7732723 original pages 1–5 with pages 2–3 visually
    inspected, and selected PMID:3906028 derived Methods/Results. The Hxk1/Hxk2 mannose
    kinetic finding remains open.
- evidence_id: hxk2-1989-mannose
  kind: primary_source
  reference: PMID:2674934; DOI:10.1002/prot.340050305
  locator: Original licensed Wiley PDF, all six pages text and images; printed pp.218-223,
    especially Methods p.220 and Table II/III/IV p.222. SHA256 e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  accessed_at: '2026-12-14T11:09:02.833783Z'
  support: supports
  summary: Table II reports mannose Km 0.08+/-0.01 mM and specific activity 133 unit/mg
    for wild-type Hxk2; the first-15-residue deletion gives 0.067+/-0.003 mM and 211
    unit/mg. S288C-derived hxk1/hxk2 double-null cultures are complemented by wild-type
    or shortened HXK2. Table IV uses fructose for all enzyme assays, so its culture-carbon-source
    columns are not mannose kinetic measurements. The short form is a PGK1-promoter/HXK2-codon16
    construct, not a PGK1 protein fusion. The stated Methods omit an explicit mannose-specific
    coupling step; complete peptide sequence, independent product structure, Hxk1
    catalysis and physiological flux are not established.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Four original SGD-UniProt mappings remain. Reviewed S288c identities are
    distinct from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant
    and revertant backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation
    and internal peptide evidence support its gene identity but do not sequence-match
    every historical preparation.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four activities and seventeen material roles independently balance. Three
    alternative ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-)
    into Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate
    is anomer-unspecified rather than claiming exclusive beta-anomer specificity.
    Branches do not imply equal simultaneous cellular flux.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The complete 1985 biochemical article was inspected through an author-hosted
    web extraction. Partially purified native glucokinase phosphorylates mannose in
    a coupled isomerase/dehydrogenase assay with ATP-omission blanks; GLK1 cloning
    evidence is separately scoped. HXK1/HXK2 genetic abstracts identify their isozymes
    but do not directly assay mannose. The full transcription paper shows strong HXK2,
    weak HXK1 and undetected GLK1 transcript in mannose-grown DBY1315, without proving
    protein absence or catalytic flux. Pmi40 gene-function and zinc-dependence abstracts
    distinguish catalytic zinc from inhibition by added zinc.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All thirty-one original edges, twenty-nine native GO-CAM facts and four
    protein mappings remain, with three material handoffs added. The newly inspected
    1989 Hxk2 paper reports mannose kinetics and growth rescue in defined constructs,
    but that source is not yet incorporated in the maintained graph. Hxk1 direct mannose
    support remains uninspected. Hxk2 assay-coupling detail, independent product identification
    and complete construct-sequence equivalence remain limited; the graph therefore
    still needs curation.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  - hxk2-1989-mannose
  dimensions:
  - name: taxon_condition
    value: Four original SGD-UniProt mappings remain. Reviewed S288c identities are
      distinct from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant
      and revertant backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation
      and internal peptide evidence support its gene identity but do not sequence-match
      every historical preparation.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four activities and seventeen material roles independently balance. Three
      alternative ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-)
      into Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate
      is anomer-unspecified rather than claiming exclusive beta-anomer specificity.
      Branches do not imply equal simultaneous cellular flux.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All thirty-one original edges, twenty-nine native GO-CAM facts and four
      protein mappings remain, with three material handoffs added. The newly inspected
      1989 Hxk2 paper reports mannose kinetics and growth rescue in defined constructs,
      but that source is not yet incorporated in the maintained graph. Hxk1 direct
      mannose support remains uninspected. Hxk2 assay-coupling detail, independent
      product identification and complete construct-sequence equivalence remain limited;
      the graph therefore still needs curation.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
    - hxk2-1989-mannose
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
  - gomodel:YeastPathways_PWY3O-1743
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Hxk1 direct mannose experiments remain uninspected. The newly recovered
    1989 Hxk2 original supplies Table II mannose kinetics, but its Methods do not
    explicitly specify the mannose-specific coupling step or independently identify
    the phosphate product. Incorporation of that evidence into the native Hxk2 edge
    is pending. Earlier PMID332086 metadata and PMID17248750 CAPTCHA retrievals remain
    non-full-text; original glucokinase figure pixels, several full gene-function/metal
    studies, universal assemblies, native metal occupancy and physiological flux remain
    unresolved.
  evidence_ids:
  - boundaries
  - primary
  - hxk2-1989-mannose
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 34 target edges,
    all 17 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Scoped follow-up evidence
  outcome: supported
  summary: Fifteen evidence representations on five edges were checked against four
    complete indexed abstracts, PMID:7732723 original pages 1–5 with pages 2–3 visually
    inspected, and selected PMID:3906028 derived Methods/Results. The Hxk1/Hxk2 mannose
    kinetic finding remains open.
  evidence_ids:
  - followup
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- assessment_id: hxk2-reported-mannose-capacity
  area: evidence
  topic: Hxk2 mannose kinetics and preparation limits
  outcome: supported
  summary: Table II reports mannose Km 0.08+/-0.01 mM and specific activity 133 unit/mg
    for wild-type Hxk2; the first-15-residue deletion gives 0.067+/-0.003 mM and 211
    unit/mg. S288C-derived hxk1/hxk2 double-null cultures are complemented by wild-type
    or shortened HXK2. Table IV uses fructose for all enzyme assays, so its culture-carbon-source
    columns are not mannose kinetic measurements. The short form is a PGK1-promoter/HXK2-codon16
    construct, not a PGK1 protein fusion. The stated Methods omit an explicit mannose-specific
    coupling step; complete peptide sequence, independent product structure, Hxk1
    catalysis and physiological flux are not established.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - hxk2-1989-mannose
findings:
- finding_id: hexokinase-mannose-assays
  issue_key: mannose-yeast-20261212-hexokinase-mannose
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Hxk1 mannose assays and native integration of Hxk2 evidence remain incomplete
  description: The inspected 1989 Hxk2 original reports wild-type and N-terminal-deletion
    mannose kinetics and double-null-host growth rescue. The current native Hxk2 edge
    still lacks this source and says direct historical mannose experiments were not
    recovered. Its mannose-specific coupling step and independent product identification
    remain unclear. Direct Hxk1 mannose characterization is still uninspected. Narrow
    this existing finding to those remaining gaps; the new Hxk2 evidence does not
    establish Hxk1 activity or complete cellular flux.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  - hxk2-1989-mannose
  normalization_reason: Gene identity, balanced chemistry and transcript abundance
    cannot substitute for directly inspected substrate-specific enzymology.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101442Z-mannose-yeast-causal-graph
    finding_id: hexokinase-mannose-assays
actions:
- action_id: inspect-hexokinase-mannose-assays
  description: Incorporate the inspected 1989 Hxk2 mannose kinetics with its preparation
    and assay limits through native curation/history. Recover direct Hxk1 mannose
    characterization and, where accessible, resolve the Hxk2 mannose-specific coupling
    procedure. Preserve the distinction between reported enzymatic capacity, measured
    product identity and physiological flux.
  finding_ids:
  - hexokinase-mannose-assays
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate,
    controls and experimental conditions.
  - Update through native curation/history, regenerate projections, pass required
    checks and save a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- Hxk1 direct mannose experiments remain uninspected. The newly recovered 1989 Hxk2
  original supplies Table II mannose kinetics, but its Methods do not explicitly specify
  the mannose-specific coupling step or independently identify the phosphate product.
  Incorporation of that evidence into the native Hxk2 edge is pending. Earlier PMID332086
  metadata and PMID17248750 CAPTCHA retrievals remain non-full-text; original glucokinase
  figure pixels, several full gene-function/metal studies, universal assemblies, native
  metal occupancy and physiological flux remain unresolved.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T101442Z-mannose-yeast-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- Retain all 17 material coefficients, three alternate kinase branches and their shared
  intermediate handoffs.
- Original figure and abstract access remains scoped by the linked reading receipts;
  the follow-up does not resolve kinase assemblies, native metal occupancy or cellular
  flux.
- A later bounded PMID:332086 recovery attempt supplied no original paper; see mannose-kinetics-primary-followup/research-handoff.json.
  It does not change the earlier source-access dates.
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
