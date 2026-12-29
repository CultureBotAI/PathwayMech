# Scientific successor review of mannose degradation

- Review: 20261215T011152Z-mannose-primary-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T01:11:45.802689Z
- Finished UTC: 2026-12-15T01:11:52.320725Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 41-edge yeast graph now integrates the 1989 Hxk2 mannose experiments and recombinant Emi2 capacity. Hxk1 direct evidence and the Hxk2 mannose-specific coupling and product-identification limits remain open; expression reporting does not establish endogenous mannose flux.

## Scope And Provenance

Complete current microbial record and generated projection; source-specific followup and explicit predecessor finding reassessment.

Selection: One exact record from the thirteen applied primary-evidence followups.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 825efba96231630de7b4173074d13bceb224ada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1743 | data/pathways/mannose-degradation.yaml | maintained | mannose degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1743 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx | passed | True | gomodel:YeastPathways_PWY3O-1743 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1743 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1743 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1743 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1743 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1743 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1743 | 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1743 | No whitespace errors. |

## Scientific And Domain Assessments

### Current microbial pathway and source-scoped causal representation

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The 41-edge yeast graph now integrates the 1989 Hxk2 mannose experiments and recombinant Emi2 capacity. Hxk1 direct evidence and the Hxk2 mannose-specific coupling and product-identification limits remain open; expression reporting does not establish endogenous mannose flux.

### Followup experiments, identity and preparation limits

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The 1989 Hxk2 original is now integrated with its wild-type/truncation and assay-coupling limits. The 2021 Emi2 study adds recombinant mannose capacity; its expression reporter does not establish endogenous mannose flux.

### Finding disposition and remaining scientific limits

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-1743.

Narrow the existing hexokinase-mannose finding to uninspected direct Hxk1 evidence and residual Hxk2 assay/product limits. Remove the obsolete statement that Hxk2 primary evidence is still absent from the native record. Retain the immediate and older finding lineage.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Complete final projection reading and all target edge comparisons preserve the current biological assertions and their qualifications.

## Findings

### hexokinase-mannose-assays: Direct Hxk1 evidence and Hxk2 assay-specific limits remain unresolved

major / open / confirmed; issue key: mannose-yeast-20261212-hexokinase-mannose.

The 1989 Hxk2 wild-type and N-terminal-deletion mannose kinetics and double-null-host growth rescue are now integrated into the native record. The mannose-specific coupling procedure and independent product identification remain unclear. Direct Hxk1 mannose characterization is still uninspected. Recombinant Emi2 mannose capacity provides a separate assay-supported activity; its expression reporter does not establish endogenous flux. The earlier native-integration defect is repaired while the remaining enzymology limits stay open.

## Recommended Actions And Acceptance Checks

### inspect-hexokinase-mannose-assays

Recover and inspect direct Hxk1 mannose characterization and the Hxk2 mannose-specific coupling procedure. Preserve the distinctions among reported capacity, independently identified product and physiological flux; native integration of the inspected 1989 Hxk2 evidence is already complete.

- Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate, controls and experimental conditions.
- Update through native curation/history, regenerate projections, pass required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup: Four activities and seventeen material roles independently balance. Three alternative ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-) into Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate is anomer-unspecified rather than claiming exclusive beta-anomer specificity. Branches do not imply equal simultaneous cellular flux. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| identity | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup: Four original SGD-UniProt mappings remain. Reviewed S288c identities are distinct from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant and revertant backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation and internal peptide evidence support its gene identity but do not sequence-match every historical preparation. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| primary | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup: The complete 1985 biochemical article was inspected through an author-hosted web extraction. Partially purified native glucokinase phosphorylates mannose in a coupled isomerase/dehydrogenase assay with ATP-omission blanks; GLK1 cloning evidence is separately scoped. HXK1/HXK2 genetic abstracts identify their isozymes but do not directly assay mannose. The full transcription paper shows strong HXK2, weak HXK1 and undetected GLK1 transcript in mannose-grown DBY1315, without proving protein absence or catalytic flux. Pmi40 gene-function and zinc-dependence abstracts distinguish catalytic zinc from inhibition by added zinc. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| boundaries | gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709; UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139; PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup: At the earlier source-access pass, original Hxk1/Hxk2 mannose kinetic experiments remain unresolved. An Elsevier response for PMID332086 contains citation metadata only, and a returned PMID17248750 source is a CAPTCHA page; neither is treated as full text. Selected original PMID:7732723 pages 2–3 were later visually inspected; original glucokinase figure pixels remain unavailable; several gene-function and metal studies are abstract-only. Transcription does not quantify pathway flux; Pmi40 transcript induction does not establish increased enzyme activity. Exact kinase assemblies and native metal occupancy remain unverified. The later hxk2-1989-mannose evidence below narrows the Hxk2 portion without changing that historical access date. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| projection | data/pathways/mannose-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-1743.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup: The final maintained page and KGX export preserve all 34 target edges, all 17 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mannose-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup: Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| followup | .temp/causal-graphs-2026-12-10/mannose-evidence-format-followup/draft.yaml; .temp/causal-graphs-2026-12-10/mannose-evidence-format-followup/reading-receipt.json; SHA256 f77867d19312669fa00c2a8976dd2b9deb6d726ebc95e548e44d6bd997b47e05 | supports | Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup: Fifteen evidence representations on five edges were checked against four complete indexed abstracts, PMID:7732723 original pages 1–5 with pages 2–3 visually inspected, and selected PMID:3906028 derived Methods/Results. The Hxk1/Hxk2 mannose kinetic finding remains open. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| hxk2-1989-mannose | PMID:2674934; DOI:10.1002/prot.340050305; Original licensed Wiley PDF, all six pages text and images; printed pp.218-223, especially Methods p.220 and Table II/III/IV p.222. SHA256 e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3 | supports | Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup: Table II reports mannose Km 0.08+/-0.01 mM and specific activity 133 unit/mg for wild-type Hxk2; the first-15-residue deletion gives 0.067+/-0.003 mM and 211 unit/mg. S288C-derived hxk1/hxk2 double-null cultures are complemented by wild-type or shortened HXK2. Table IV uses fructose for all enzyme assays, so its culture-carbon-source columns are not mannose kinetic measurements. The short form is a PGK1-promoter/HXK2-codon16 construct, not a PGK1 protein fusion. The stated Methods omit an explicit mannose-specific coupling step; complete peptide sequence, independent product structure, Hxk1 catalysis and physiological flux are not established. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| current-native | data/pathways/mannose-degradation.yaml; Complete applied native record, including all participants, reactions, edge evidence, source references and qualifiers. | supports | The current record has 41 edges and 16 references. Exact final inputs were inspected; new claims retain the source and preparation limits documented in the current curation report. |
| current-followup | research/causal_graphs/2026-12-10/final-primary-followups-curation.json; The mannose record, exact source-specific candidate and primary-evidence bindings; corresponding native edge and nested-mechanism evidence locators. | supports | The 1989 Hxk2 original is now integrated with its wild-type/truncation and assay-coupling limits. The 2021 Emi2 study adds recombinant mannose capacity; its expression reporter does not establish endogenous mannose flux. |
| current-projection | Final generated page and KGX export for gomodel:YeastPathways_PWY3O-1743; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json | supports | The full candidate projection and all final residual changes and new history were read. Final edge endpoints, predicates, coefficients, references, evidence and qualifiers agree with the native record. |
| predecessor-lineage | reviews/structured/20261214T120535Z-mannose-evidence-followup/review.yaml; Exact immutable predecessor and its linked finding history. | context_only | Narrow the existing hexokinase-mannose finding to uninspected direct Hxk1 evidence and residual Hxk2 assay/product limits. Remove the obsolete statement that Hxk2 primary evidence is still absent from the native record. Retain the immediate and older finding lineage. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Hxk1 direct mannose experiments remain uninspected. The newly recovered 1989 Hxk2 original supplies Table II mannose kinetics, but its Methods do not explicitly specify the mannose-specific coupling step or independently identify the phosphate product. The inspected Hxk2 evidence is now incorporated into the native record. Earlier PMID332086 metadata and PMID17248750 CAPTCHA retrievals remain non-full-text; original glucokinase figure pixels, several full gene-function/metal studies, universal assemblies, native metal occupancy and physiological flux remain unresolved.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor observations. Current native and followup entries identify the changed representation; historical counts and access statements are not asserted as current facts.
- Narrow the existing hexokinase-mannose finding to uninspected direct Hxk1 evidence and residual Hxk2 assay/product limits. Remove the obsolete statement that Hxk2 primary evidence is still absent from the native record. Retain the immediate and older finding lineage.
- The native correction and fresh full verification precede this assessment. This document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T011152Z-mannose-primary-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of mannose degradation
started_at: '2026-12-15T01:11:45.802689Z'
finished_at: '2026-12-15T01:11:52.320725Z'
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
summary: The 41-edge yeast graph now integrates the 1989 Hxk2 mannose experiments
  and recombinant Emi2 capacity. Hxk1 direct evidence and the Hxk2 mannose-specific
  coupling and product-identification limits remain open; expression reporting does
  not establish endogenous mannose flux.
source:
  git_revision: 825efba96231630de7b4173074d13bceb224ada7
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: db56ff7ab31244928e68075cc7f43fbff4e1bae2a436459ab84ed878b4e26fac
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d17d8449012eff692edff30ac44decb859bca9e4b961d6c96f9fe408e7d5612a
    role: context
  - path: data/pathways/mannose-degradation.yaml
    sha256: a226a6cae3b7ca65bb8049436f26ba969098712166a2eb15efe59e23dbb119dd
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
    sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
    role: context
  - path: reviews/structured/20261214T120535Z-mannose-evidence-followup/review.yaml
    sha256: 66e0d9389dba2cd429560cfd77029187c94ae3f96afb4a1f48c44be793beb0bd
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: bb3b43f2ec8d7129f26faae8faeffd2311cda490ad380052c971323de12d26af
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
  description: Complete current microbial record and generated projection; source-specific
    followup and explicit predecessor finding reassessment.
  selection: One exact record from the thirteen applied primary-evidence followups.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-1743
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49)
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-1743; UniProtKB:P29952; UniProtKB:P17709;
    UniProtKB:P04806; UniProtKB:P04807; RHEA:11028; RHEA:12356; PMID:1377774; PMID:8448139;
    PMID:17248750; PMID:3072253; PMID:7732723; PMID:3906028
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup:
    Four activities and seventeen material roles independently balance. Three alternative
    ATP-dependent kinase activities feed the same mannopyranose 6-phosphate(2-) into
    Pmi40; three new chemical handoffs express this connection. Fructose 6-phosphate
    is anomer-unspecified rather than claiming exclusive beta-anomer specificity.
    Branches do not imply equal simultaneous cellular flux. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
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
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup:
    Four original SGD-UniProt mappings remain. Reviewed S288c identities are distinct
    from native G-517 (CECT 1317) glucokinase fractions, hxk1/hxk2 mutant and revertant
    backgrounds, and the DBY1315 transcription experiment. Pmi40 complementation and
    internal peptide evidence support its gene identity but do not sequence-match
    every historical preparation. The current followup assessment below supersedes
    any changed source availability, counts or mechanistic scope.'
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
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup:
    The complete 1985 biochemical article was inspected through an author-hosted web
    extraction. Partially purified native glucokinase phosphorylates mannose in a
    coupled isomerase/dehydrogenase assay with ATP-omission blanks; GLK1 cloning evidence
    is separately scoped. HXK1/HXK2 genetic abstracts identify their isozymes but
    do not directly assay mannose. The full transcription paper shows strong HXK2,
    weak HXK1 and undetected GLK1 transcript in mannose-grown DBY1315, without proving
    protein absence or catalytic flux. Pmi40 gene-function and zinc-dependence abstracts
    distinguish catalytic zinc from inhibition by added zinc. The current followup
    assessment below supersedes any changed source availability, counts or mechanistic
    scope.'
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
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup:
    At the earlier source-access pass, original Hxk1/Hxk2 mannose kinetic experiments
    remain unresolved. An Elsevier response for PMID332086 contains citation metadata
    only, and a returned PMID17248750 source is a CAPTCHA page; neither is treated
    as full text. Selected original PMID:7732723 pages 2–3 were later visually inspected;
    original glucokinase figure pixels remain unavailable; several gene-function and
    metal studies are abstract-only. Transcription does not quantify pathway flux;
    Pmi40 transcript induction does not establish increased enzyme activity. Exact
    kinase assemblies and native metal occupancy remain unverified. The later hxk2-1989-mannose
    evidence below narrows the Hxk2 portion without changing that historical access
    date. The current followup assessment below supersedes any changed source availability,
    counts or mechanistic scope.'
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
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup:
    The final maintained page and KGX export preserve all 34 target edges, all 17
    declared coefficients, exact evidence, endpoint qualifiers and reference metadata.
    Every final projection change was inspected. These representation checks do not
    close the separately stated scientific gaps. The current followup assessment below
    supersedes any changed source availability, counts or mechanistic scope.'
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mannose-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:14:42Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup:
    Selected evidence files and truthful provenance are retained. A pending Drive
    publication is not claimed as shared availability. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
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
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup:
    Fifteen evidence representations on five edges were checked against four complete
    indexed abstracts, PMID:7732723 original pages 1–5 with pages 2–3 visually inspected,
    and selected PMID:3906028 derived Methods/Results. The Hxk1/Hxk2 mannose kinetic
    finding remains open. The current followup assessment below supersedes any changed
    source availability, counts or mechanistic scope.'
- evidence_id: hxk2-1989-mannose
  kind: primary_source
  reference: PMID:2674934; DOI:10.1002/prot.340050305
  locator: Original licensed Wiley PDF, all six pages text and images; printed pp.218-223,
    especially Methods p.220 and Table II/III/IV p.222. SHA256 e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  accessed_at: '2026-12-14T11:09:02.833783Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mannose-evidence-followup:
    Table II reports mannose Km 0.08+/-0.01 mM and specific activity 133 unit/mg for
    wild-type Hxk2; the first-15-residue deletion gives 0.067+/-0.003 mM and 211 unit/mg.
    S288C-derived hxk1/hxk2 double-null cultures are complemented by wild-type or
    shortened HXK2. Table IV uses fructose for all enzyme assays, so its culture-carbon-source
    columns are not mannose kinetic measurements. The short form is a PGK1-promoter/HXK2-codon16
    construct, not a PGK1 protein fusion. The stated Methods omit an explicit mannose-specific
    coupling step; complete peptide sequence, independent product structure, Hxk1
    catalysis and physiological flux are not established. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
- evidence_id: current-native
  kind: record_content
  reference: data/pathways/mannose-degradation.yaml
  locator: Complete applied native record, including all participants, reactions,
    edge evidence, source references and qualifiers.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: a226a6cae3b7ca65bb8049436f26ba969098712166a2eb15efe59e23dbb119dd
  summary: The current record has 41 edges and 16 references. Exact final inputs were
    inspected; new claims retain the source and preparation limits documented in the
    current curation report.
- evidence_id: current-followup
  kind: record_content
  reference: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
  locator: The mannose record, exact source-specific candidate and primary-evidence
    bindings; corresponding native edge and nested-mechanism evidence locators.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
  summary: The 1989 Hxk2 original is now integrated with its wild-type/truncation
    and assay-coupling limits. The 2021 Emi2 study adds recombinant mannose capacity;
    its expression reporter does not establish endogenous mannose flux.
- evidence_id: current-projection
  kind: record_content
  reference: Final generated page and KGX export for gomodel:YeastPathways_PWY3O-1743
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  summary: The full candidate projection and all final residual changes and new history
    were read. Final edge endpoints, predicates, coefficients, references, evidence
    and qualifiers agree with the native record.
- evidence_id: predecessor-lineage
  kind: record_content
  reference: reviews/structured/20261214T120535Z-mannose-evidence-followup/review.yaml
  locator: Exact immutable predecessor and its linked finding history.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: context_only
  snapshot_sha256: 66e0d9389dba2cd429560cfd77029187c94ae3f96afb4a1f48c44be793beb0bd
  summary: Narrow the existing hexokinase-mannose finding to uninspected direct Hxk1
    evidence and residual Hxk2 assay/product limits. Remove the obsolete statement
    that Hxk2 primary evidence is still absent from the native record. Retain the
    immediate and older finding lineage.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Current microbial pathway and source-scoped causal representation
  outcome: supported
  summary: The 41-edge yeast graph now integrates the 1989 Hxk2 mannose experiments
    and recombinant Emi2 capacity. Hxk1 direct evidence and the Hxk2 mannose-specific
    coupling and product-identification limits remain open; expression reporting does
    not establish endogenous mannose flux.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - current-native
  - current-followup
  - predecessor-lineage
- assessment_id: current-evidence
  area: evidence
  topic: Followup experiments, identity and preparation limits
  outcome: supported
  summary: The 1989 Hxk2 original is now integrated with its wild-type/truncation
    and assay-coupling limits. The 2021 Emi2 study adds recombinant mannose capacity;
    its expression reporter does not establish endogenous mannose flux.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - current-followup
  - current-native
- assessment_id: remaining-scope
  area: completeness
  topic: Finding disposition and remaining scientific limits
  outcome: concern
  summary: Narrow the existing hexokinase-mannose finding to uninspected direct Hxk1
    evidence and residual Hxk2 assay/product limits. Remove the obsolete statement
    that Hxk2 primary evidence is still absent from the native record. Retain the
    immediate and older finding lineage.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - current-followup
  - predecessor-lineage
  - current-native
- assessment_id: current-projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: Complete final projection reading and all target edge comparisons preserve
    the current biological assertions and their qualifications.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - current-projection
findings:
- finding_id: hexokinase-mannose-assays
  issue_key: mannose-yeast-20261212-hexokinase-mannose
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Direct Hxk1 evidence and Hxk2 assay-specific limits remain unresolved
  description: The 1989 Hxk2 wild-type and N-terminal-deletion mannose kinetics and
    double-null-host growth rescue are now integrated into the native record. The
    mannose-specific coupling procedure and independent product identification remain
    unclear. Direct Hxk1 mannose characterization is still uninspected. Recombinant
    Emi2 mannose capacity provides a separate assay-supported activity; its expression
    reporter does not establish endogenous flux. The earlier native-integration defect
    is repaired while the remaining enzymology limits stay open.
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
  - current-native
  - current-followup
  - predecessor-lineage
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-mannose-evidence-followup
    finding_id: hexokinase-mannose-assays
actions:
- action_id: inspect-hexokinase-mannose-assays
  description: Recover and inspect direct Hxk1 mannose characterization and the Hxk2
    mannose-specific coupling procedure. Preserve the distinctions among reported
    capacity, independently identified product and physiological flux; native integration
    of the inspected 1989 Hxk2 evidence is already complete.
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
  The inspected Hxk2 evidence is now incorporated into the native record. Earlier
  PMID332086 metadata and PMID17248750 CAPTCHA retrievals remain non-full-text; original
  glucokinase figure pixels, several full gene-function/metal studies, universal assemblies,
  native metal occupancy and physiological flux remain unresolved.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor
  observations. Current native and followup entries identify the changed representation;
  historical counts and access statements are not asserted as current facts.
- Narrow the existing hexokinase-mannose finding to uninspected direct Hxk1 evidence
  and residual Hxk2 assay/product limits. Remove the obsolete statement that Hxk2
  primary evidence is still absent from the native record. Retain the immediate and
  older finding lineage.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T120535Z-mannose-evidence-followup
  relationship: Scientific successor retaining every prior finding and its exact lineage.
notes:
- The native correction and fresh full verification precede this assessment. This
  document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.
```
