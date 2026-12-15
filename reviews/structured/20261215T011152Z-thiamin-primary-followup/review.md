# Scientific successor review of thiamine biosynthesis

- Review: 20261215T011152Z-thiamin-primary-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T01:11:45.802689Z
- Finished UTC: 2026-12-15T01:11:52.320725Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 96-edge yeast graph includes recombinant Cto1 TMP-phosphatase capacity with explicit allele, compartment and physiological-role limits. THI13 net chemistry, ADT conversion and the physiological cytosolic TMP-dephosphorylation assignment remain unresolved.

## Scope And Provenance

Complete current microbial record and generated projection; source-specific followup and explicit predecessor finding reassessment.

Selection: One exact record from the thirteen applied primary-evidence followups.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 825efba96231630de7b4173074d13bceb224ada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-17 | data/pathways/thiamine-biosynthesis.yaml | maintained | thiamine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-17 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx | passed | True | gomodel:YeastPathways_PWY3O-17 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-17 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-17 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-17 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-17 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-17 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-17 | 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-17 | No whitespace errors. |

## Scientific And Domain Assessments

### Current microbial pathway and source-scoped causal representation

graph: supported. Targets: gomodel:YeastPathways_PWY3O-17.

The 96-edge yeast graph includes recombinant Cto1 TMP-phosphatase capacity with explicit allele, compartment and physiological-role limits. THI13 net chemistry, ADT conversion and the physiological cytosolic TMP-dephosphorylation assignment remain unresolved.

### Followup experiments, identity and preparation limits

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-17.

Cto1/YCR015C has in vitro TMP-phosphatase capacity. Exact protein identity is grounded independently, while the experimental allele and cellular location remain unresolved; the study does not establish a physiological cytosolic de novo role.

### Finding disposition and remaining scientific limits

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-17.

Continue all three findings: THI13 net chemistry, ADT conversion and physiological cytosolic TMP dephosphorylation. Update the last finding to acknowledge Cto1 capacity without equating it with a demonstrated native pathway role.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-17.

Complete final projection reading and all target edge comparisons preserve the current biological assertions and their qualifications.

## Findings

### thi13-net-chemistry: THI13 complete net chemistry remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-thi13-net-chemistry.

THI13 roles are bounded similarity inferences. Genetic redundancy and direct THI5 homolog experiments do not establish complete THI13 products, oxygen/redox balance or coefficients. This is an evidence gap, not evidence that yeast lacks the overall biosynthetic capacity.

### adt-conversion: The ADT conversion has no assigned enzyme or verified component sequence

major / open / confirmed; issue key: thiamin-yeast-20261211-adt-conversion.

The native six-role ADT conversion is a formally balanced aggregate. Inspected Candida THI6 assays are negative for ADT cleavage and do not identify the Saccharomyces enzyme or sequence. This is an evidence gap, not evidence that yeast lacks the overall biosynthetic capacity.

### cytosolic-tmp-phosphatase: The physiological cytosolic TMP phosphatase remains unassigned

major / open / confirmed; issue key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase.

The inspected Cto1/YCR015C experiment supports in vitro TMP-phosphatase capacity and is now represented with independently grounded protein identity. The experimental allele and cellular location remain unresolved, and this activity does not establish a physiological cytosolic de novo role. Pho3 periplasmic salvage evidence remains distinct. The finding is narrowed to the native pathway assignment, not an absence of any candidate enzyme capacity.

## Recommended Actions And Acceptance Checks

### resolve-thi13-net-chemistry

Inspect direct THI13 biochemical and construct evidence and resolve the complete balanced reaction only if supported. Preserve the THI5 versus THI13 distinction and alternative protein-bound products.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

### resolve-adt-conversion

Find and inspect direct yeast ADT-conversion evidence, including exact enzyme identity, products and assay conditions; otherwise retain the explicit unassigned aggregate.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

### resolve-cytosolic-tmp-phosphatase

Inspect direct Saccharomyces de novo TMP-dephosphorylation evidence with compartment and catalyst identity. Add a verified assignment only when supported and keep external salvage separate.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835; PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202; PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514; PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294; PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534; RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph: Eight activity instances match six unique balanced Rhea reactions, covering 40 material roles. Whole Thi4 cysteine/dehydroalanine states replace detached residue states and the ionic diphosphate product is normalized. A separate six-role ADT-to-thiazole-phosphate aggregate balances formally but has no assigned enzyme. Three partial THI13-family roles retain no asserted coefficients or complete redox balance; the older complete Rhea THI5 equation is a quarantined comparison. Twelve exact shared intermediates define qualified model handoffs. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| identity | gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835; PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202; PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514; PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294; PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534; RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph: Seven original SGD-to-UniProt mapping pairs remain unchanged. Direct Saccharomyces Thi20/Thi21, Thi4, Thi6 and Thi80 experiments are separated from reference S288c sequences and Candida homolog preparations. The direct Saccharomyces THI5 structural/complementation studies and Candida THI5 Fe(II)/oxygen mechanism do not constitute purified THI13 experiments. Protein localization, activity location and external phosphate salvage remain distinct. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| primary | gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835; PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202; PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514; PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294; PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534; RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph: Complete inspected Thi20/Thi21 and Thi4 texts with selected original figures support the preparation-specific kinase assays and single-turnover Cys205 sulfur donation. Thi4 native-yeast labeling is separate from recombinant reconstitution. Thi6 genetic and coupled-assay evidence supports TMP synthesis; Candida THI6 does not cleave ADT in the reported assay. Pho3 abstracts establish periplasmic hydrolysis of external thiamin phosphates, not the cytosolic de novo phosphatase. The 2023 Candida THI5 text and eight original figures show Fe(II)/oxygen chemistry and alternative modified-protein products; those products are not transferred as a complete THI13 equation. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| boundaries | gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835; PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202; PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514; PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294; PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534; RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph: Complete THI13 products, redox balance and preparation-specific mechanism remain unverified. The responsible ADT-conversion enzyme and component sequence remain unassigned. The presumed cytosolic de novo TMP phosphatase remains unknown; Pho3 supports a different periplasmic salvage context. The 2022 THI5 source is abstract-only, PMID1849514 is an abstract landing page rather than inspected scanned full text, and several supplements and original structural figures remain unread. Assembly, iron/magnesium occupancy and compartment-specific flux are not generalized from homolog annotations or assay additions. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| projection | data/pathways/thiamine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-17.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph: Complete target and generated semantic projection read; all 95 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thiamin-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph: Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| current-native | data/pathways/thiamine-biosynthesis.yaml; Complete applied native record, including all participants, reactions, edge evidence, source references and qualifiers. | supports | The current record has 96 edges and 36 references. Exact final inputs were inspected; new claims retain the source and preparation limits documented in the current curation report. |
| current-followup | research/causal_graphs/2026-12-10/final-primary-followups-curation.json; The thiamin record, exact source-specific candidate and primary-evidence bindings; corresponding native edge and nested-mechanism evidence locators. | supports | Cto1/YCR015C has in vitro TMP-phosphatase capacity. Exact protein identity is grounded independently, while the experimental allele and cellular location remain unresolved; the study does not establish a physiological cytosolic de novo role. |
| current-projection | Final generated page and KGX export for gomodel:YeastPathways_PWY3O-17; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json | supports | The full candidate projection and all final residual changes and new history were read. Final edge endpoints, predicates, coefficients, references, evidence and qualifiers agree with the native record. |
| predecessor-lineage | reviews/structured/20261212T101113Z-thiamin-yeast-causal-graph/review.yaml; Exact immutable predecessor and its linked finding history. | context_only | Continue all three findings: THI13 net chemistry, ADT conversion and physiological cytosolic TMP dephosphorylation. Update the last finding to acknowledge Cto1 capacity without equating it with a demonstrated native pathway role. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Complete THI13 products, redox balance and preparation-specific mechanism remain unverified. The responsible ADT-conversion enzyme and component sequence remain unassigned. The presumed cytosolic de novo TMP phosphatase remains unknown; Pho3 supports a different periplasmic salvage context. The 2022 THI5 source is abstract-only, PMID1849514 is an abstract landing page rather than inspected scanned full text, and several supplements and original structural figures remain unread. Assembly, iron/magnesium occupancy and compartment-specific flux are not generalized from homolog annotations or assay additions.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor observations. Current native and followup entries identify the changed representation; historical counts and access statements are not asserted as current facts.
- Continue all three findings: THI13 net chemistry, ADT conversion and physiological cytosolic TMP dephosphorylation. Update the last finding to acknowledge Cto1 capacity without equating it with a demonstrated native pathway role.
- The native correction and fresh full verification precede this assessment. This document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T011152Z-thiamin-primary-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of thiamine biosynthesis
started_at: '2026-12-15T01:11:45.802689Z'
finished_at: '2026-12-15T01:11:52.320725Z'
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
summary: The 96-edge yeast graph includes recombinant Cto1 TMP-phosphatase capacity
  with explicit allele, compartment and physiological-role limits. THI13 net chemistry,
  ADT conversion and the physiological cytosolic TMP-dephosphorylation assignment
  remain unresolved.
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
  - path: data/pathways/thiamine-biosynthesis.yaml
    sha256: d4bf1fbacbd7d676854d85efc3dd38317a3f1a722c24dc46fd9bf67fcb94ea8e
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
    sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
    role: context
  - path: reviews/structured/20261212T101113Z-thiamin-yeast-causal-graph/review.yaml
    sha256: 1f003da4983f238ba24dce94b579dbe0778fb913ae5bfba70ee5a58bc1fc3848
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
- target_id: gomodel:YeastPathways_PWY3O-17
  path: data/pathways/thiamine-biosynthesis.yaml
  label: thiamine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete current microbial record and generated projection; source-specific
    followup and explicit predecessor finding reassessment.
  selection: One exact record from the thirteen applied primary-evidence followups.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-17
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
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49)
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835;
    PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202;
    PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514;
    PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294;
    PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534;
    RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: 'Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph:
    Eight activity instances match six unique balanced Rhea reactions, covering 40
    material roles. Whole Thi4 cysteine/dehydroalanine states replace detached residue
    states and the ionic diphosphate product is normalized. A separate six-role ADT-to-thiazole-phosphate
    aggregate balances formally but has no assigned enzyme. Three partial THI13-family
    roles retain no asserted coefficients or complete redox balance; the older complete
    Rhea THI5 equation is a quarantined comparison. Twelve exact shared intermediates
    define qualified model handoffs. The current followup assessment below supersedes
    any changed source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835;
    PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202;
    PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514;
    PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294;
    PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534;
    RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: 'Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph:
    Seven original SGD-to-UniProt mapping pairs remain unchanged. Direct Saccharomyces
    Thi20/Thi21, Thi4, Thi6 and Thi80 experiments are separated from reference S288c
    sequences and Candida homolog preparations. The direct Saccharomyces THI5 structural/complementation
    studies and Candida THI5 Fe(II)/oxygen mechanism do not constitute purified THI13
    experiments. Protein localization, activity location and external phosphate salvage
    remain distinct. The current followup assessment below supersedes any changed
    source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835;
    PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202;
    PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514;
    PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294;
    PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534;
    RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: 'Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph:
    Complete inspected Thi20/Thi21 and Thi4 texts with selected original figures support
    the preparation-specific kinase assays and single-turnover Cys205 sulfur donation.
    Thi4 native-yeast labeling is separate from recombinant reconstitution. Thi6 genetic
    and coupled-assay evidence supports TMP synthesis; Candida THI6 does not cleave
    ADT in the reported assay. Pho3 abstracts establish periplasmic hydrolysis of
    external thiamin phosphates, not the cytosolic de novo phosphatase. The 2023 Candida
    THI5 text and eight original figures show Fe(II)/oxygen chemistry and alternative
    modified-protein products; those products are not transferred as a complete THI13
    equation. The current followup assessment below supersedes any changed source
    availability, counts or mechanistic scope.'
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-17; UniProtKB:P32318; UniProtKB:Q07748; UniProtKB:P41835;
    PMID:35675507; UniProtKB:Q08975; UniProtKB:Q08224; UniProtKB:P24031; UniProtKB:P35202;
    PMID:11435118; PMID:12777485; PMID:15614489; PMID:15967475; PMID:16964967; PMID:1849514;
    PMID:20968298; PMID:21904031; PMID:22031445; PMID:22568620; PMID:23048037; PMID:2407294;
    PMID:2665373; PMID:2676709; PMID:36802573; PMID:7982968; PMID:8394343; UniProtKB:P43534;
    RHEA:11576; RHEA:19893; RHEA:22328; RHEA:23096; RHEA:47948; RHEA:55708
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: 'Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph:
    Complete THI13 products, redox balance and preparation-specific mechanism remain
    unverified. The responsible ADT-conversion enzyme and component sequence remain
    unassigned. The presumed cytosolic de novo TMP phosphatase remains unknown; Pho3
    supports a different periplasmic salvage context. The 2022 THI5 source is abstract-only,
    PMID1849514 is an abstract landing page rather than inspected scanned full text,
    and several supplements and original structural figures remain unread. Assembly,
    iron/magnesium occupancy and compartment-specific flux are not generalized from
    homolog annotations or assay additions. The current followup assessment below
    supersedes any changed source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/thiamine-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-17.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph:
    Complete target and generated semantic projection read; all 95 KGX edges compared
    against maintained endpoints, evidence arrays and construct qualifiers. The current
    followup assessment below supersedes any changed source availability, counts or
    mechanistic scope.'
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thiamin-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:11:13Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261212T101113Z-thiamin-yeast-causal-graph:
    Selected evidence files and truthful provenance are retained. A pending Drive
    publication is not claimed as shared availability. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: current-native
  kind: record_content
  reference: data/pathways/thiamine-biosynthesis.yaml
  locator: Complete applied native record, including all participants, reactions,
    edge evidence, source references and qualifiers.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: d4bf1fbacbd7d676854d85efc3dd38317a3f1a722c24dc46fd9bf67fcb94ea8e
  summary: The current record has 96 edges and 36 references. Exact final inputs were
    inspected; new claims retain the source and preparation limits documented in the
    current curation report.
- evidence_id: current-followup
  kind: record_content
  reference: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
  locator: The thiamin record, exact source-specific candidate and primary-evidence
    bindings; corresponding native edge and nested-mechanism evidence locators.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
  summary: Cto1/YCR015C has in vitro TMP-phosphatase capacity. Exact protein identity
    is grounded independently, while the experimental allele and cellular location
    remain unresolved; the study does not establish a physiological cytosolic de novo
    role.
- evidence_id: current-projection
  kind: record_content
  reference: Final generated page and KGX export for gomodel:YeastPathways_PWY3O-17
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  summary: The full candidate projection and all final residual changes and new history
    were read. Final edge endpoints, predicates, coefficients, references, evidence
    and qualifiers agree with the native record.
- evidence_id: predecessor-lineage
  kind: record_content
  reference: reviews/structured/20261212T101113Z-thiamin-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor and its linked finding history.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: context_only
  snapshot_sha256: 1f003da4983f238ba24dce94b579dbe0778fb913ae5bfba70ee5a58bc1fc3848
  summary: 'Continue all three findings: THI13 net chemistry, ADT conversion and physiological
    cytosolic TMP dephosphorylation. Update the last finding to acknowledge Cto1 capacity
    without equating it with a demonstrated native pathway role.'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Current microbial pathway and source-scoped causal representation
  outcome: supported
  summary: The 96-edge yeast graph includes recombinant Cto1 TMP-phosphatase capacity
    with explicit allele, compartment and physiological-role limits. THI13 net chemistry,
    ADT conversion and the physiological cytosolic TMP-dephosphorylation assignment
    remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - current-native
  - current-followup
  - predecessor-lineage
- assessment_id: current-evidence
  area: evidence
  topic: Followup experiments, identity and preparation limits
  outcome: supported
  summary: Cto1/YCR015C has in vitro TMP-phosphatase capacity. Exact protein identity
    is grounded independently, while the experimental allele and cellular location
    remain unresolved; the study does not establish a physiological cytosolic de novo
    role.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - current-followup
  - current-native
- assessment_id: remaining-scope
  area: completeness
  topic: Finding disposition and remaining scientific limits
  outcome: concern
  summary: 'Continue all three findings: THI13 net chemistry, ADT conversion and physiological
    cytosolic TMP dephosphorylation. Update the last finding to acknowledge Cto1 capacity
    without equating it with a demonstrated native pathway role.'
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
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
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - current-projection
findings:
- finding_id: thi13-net-chemistry
  issue_key: thiamin-yeast-20261211-thi13-net-chemistry
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: THI13 complete net chemistry remains unresolved
  description: THI13 roles are bounded similarity inferences. Genetic redundancy and
    direct THI5 homolog experiments do not establish complete THI13 products, oxygen/redox
    balance or coefficients. This is an evidence gap, not evidence that yeast lacks
    the overall biosynthetic capacity.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: Formal reaction balance or homolog evidence cannot complete
    the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: thi13-net-chemistry
- finding_id: adt-conversion
  issue_key: thiamin-yeast-20261211-adt-conversion
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The ADT conversion has no assigned enzyme or verified component sequence
  description: The native six-role ADT conversion is a formally balanced aggregate.
    Inspected Candida THI6 assays are negative for ADT cleavage and do not identify
    the Saccharomyces enzyme or sequence. This is an evidence gap, not evidence that
    yeast lacks the overall biosynthetic capacity.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: Formal reaction balance or homolog evidence cannot complete
    the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: adt-conversion
- finding_id: cytosolic-tmp-phosphatase
  issue_key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The physiological cytosolic TMP phosphatase remains unassigned
  description: The inspected Cto1/YCR015C experiment supports in vitro TMP-phosphatase
    capacity and is now represented with independently grounded protein identity.
    The experimental allele and cellular location remain unresolved, and this activity
    does not establish a physiological cytosolic de novo role. Pho3 periplasmic salvage
    evidence remains distinct. The finding is narrowed to the native pathway assignment,
    not an absence of any candidate enzyme capacity.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: Formal reaction balance or homolog evidence cannot complete
    the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: cytosolic-tmp-phosphatase
actions:
- action_id: resolve-thi13-net-chemistry
  description: Inspect direct THI13 biochemical and construct evidence and resolve
    the complete balanced reaction only if supported. Preserve the THI5 versus THI13
    distinction and alternative protein-bound products.
  finding_ids:
  - thi13-net-chemistry
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
- action_id: resolve-adt-conversion
  description: Find and inspect direct yeast ADT-conversion evidence, including exact
    enzyme identity, products and assay conditions; otherwise retain the explicit
    unassigned aggregate.
  finding_ids:
  - adt-conversion
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
- action_id: resolve-cytosolic-tmp-phosphatase
  description: Inspect direct Saccharomyces de novo TMP-dephosphorylation evidence
    with compartment and catalyst identity. Add a verified assignment only when supported
    and keep external salvage separate.
  finding_ids:
  - cytosolic-tmp-phosphatase
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
limitations:
- Agent self-review, not independent or human approval.
- Complete THI13 products, redox balance and preparation-specific mechanism remain
  unverified. The responsible ADT-conversion enzyme and component sequence remain
  unassigned. The presumed cytosolic de novo TMP phosphatase remains unknown; Pho3
  supports a different periplasmic salvage context. The 2022 THI5 source is abstract-only,
  PMID1849514 is an abstract landing page rather than inspected scanned full text,
  and several supplements and original structural figures remain unread. Assembly,
  iron/magnesium occupancy and compartment-specific flux are not generalized from
  homolog annotations or assay additions.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor
  observations. Current native and followup entries identify the changed representation;
  historical counts and access statements are not asserted as current facts.
- 'Continue all three findings: THI13 net chemistry, ADT conversion and physiological
  cytosolic TMP dephosphorylation. Update the last finding to acknowledge Cto1 capacity
  without equating it with a demonstrated native pathway role.'
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T101113Z-thiamin-yeast-causal-graph
  relationship: Scientific successor retaining every prior finding and its exact lineage.
notes:
- The native correction and fresh full verification precede this assessment. This
  document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.
```
