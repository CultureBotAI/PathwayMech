# Scientific successor review of Peptidoglycan cytoplasmic synthesis and recycling pathways

- Review: 20261215T110447Z-mlta-pbp1b-primary-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T11:04:23.232876Z
- Finished UTC: 2026-12-15T11:04:47.609133Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The E. coli graph now links soluble MltA to the release of an observed anhydromuropeptide from isolated sacculi and ties the PBP1B gamma role to separate polymerization and peptide-product assays. All 212 earlier relations retain their endpoints and coefficients. Periplasmic polymer remodeling and the sugar-state and phosphotransfer handoffs still require curation.

## Scope And Provenance

The assessment covers the complete maintained microbial record, the generated projection, the three primary studies and both predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 698d2ee6f2e91eff8eaac60e0ed0d560898a12b1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP5060 | data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml | maintained | Peptidoglycan cytoplasmic synthesis and recycling pathways |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP5060 | The check passed on the applied record and its dependent files. |
| just sssom-export | passed | True | WikiPathways:WP5060 | The check passed on the applied record and its dependent files. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pg-assembly1/kgx | passed | True | WikiPathways:WP5060 | The check passed on the applied record and its dependent files. |
| just lint | passed | True | WikiPathways:WP5060 | The check passed on the applied record and its dependent files. |
| just validate-strict | passed | True | WikiPathways:WP5060 | The check passed on the applied record and its dependent files. |
| just check-identifiers | passed | True | WikiPathways:WP5060 | The check passed on the applied record and its dependent files. |
| just validate-history | passed | True | WikiPathways:WP5060 | The check passed on the applied record and its dependent files. |
| just check-pages | passed | True | WikiPathways:WP5060 | The check passed on the applied record and its dependent files. |
| just validate | passed | True | WikiPathways:WP5060 | The check passed on the applied record and its dependent files. |
| just test | passed | True | WikiPathways:WP5060 | 8405 passed, 3 skipped, 22 warnings in 7123.45s (1:58:43) |
| git diff --check | passed | True | WikiPathways:WP5060 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP5060.

The E. coli graph now links soluble MltA to the release of an observed anhydromuropeptide from isolated sacculi and ties the PBP1B gamma role to separate polymerization and peptide-product assays. All 212 earlier relations retain their endpoints and coefficients. Periplasmic polymer remodeling and the sugar-state and phosphotransfer handoffs still require curation.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP5060.

Lee et al. identified the represented tetrapeptide anhydromuropeptide among products from isolated K-12 sacculi exposed to soluble MG1655-derived MltA. The recombinant protein lacks the lipid anchor of native MltA. Terrak et al. measured glycan polymerization with one PBP1B gamma preparation and characterized peptide cross-links and hydrolysis using mixed tetra- and pentapeptide lipid-linked precursors. Egan et al. used a thrombin-treated preparation. Its transpeptidase-domain endpoint included both cross-links and minor carboxypeptidase products, and a separate dansylated lipid II assay measured glycosyltransferase activity. These data support the specific roles represented on the three revised native edges and the added MltA role.

### Explicit predecessor finding reassessment

completeness: concern. Targets: WikiPathways:WP5060.

Both predecessor findings remain open. MltA links the sacculus to a measured product, and separate PBP1B assays support glycan polymerization and peptide processing. The source event d89b1 still combines flipping, polymerization and cross-linking. The experiments do not measure the complete native wall-remodeling sequence. The NagB and MurP sugar-state gaps and the physiological MurP phosphotransfer sequence persist.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP5060.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### periplasmic-assembly-remodeling: Periplasmic assembly and remodeling remain aggregated despite direct catalyst evidence

major / open / confirmed; issue key: peptidoglycan-wikipathways-20261213-periplasmic-assembly-remodeling.

The d89b1 event still combines lipid II flipping, glycan polymerization and peptide cross-linking. The existing PBP1B role now has preparation-specific primary evidence, and f4fde has an MltA catalyst with direct isolated-sacculus product support. These experiments do not resolve the complete native polymer turnover, every bond-level step, or a unique stoichiometry for the source aggregate.

### sugar-and-pts-handoffs: Sugar-state and phosphotransfer connections remain unresolved

major / open / confirmed; issue key: peptidoglycan-wikipathways-20261213-sugar-and-pts-handoffs.

NagB alpha/beta-specific chemical states and MurP beta-muramate phosphate differ from neighboring broader sugar classes. The new MltA and PBP1B experiments do not establish a connecting mutarotation step or identify all physiological partners and transfers behind the generic MurP phosphohistidyl carrier.

## Recommended Actions And Acceptance Checks

### resolve-periplasmic-assembly-remodeling

Preserve the newly supported, construct-qualified MltA and PBP1B roles. Resolve source-specific flipping, glycan elongation, cross-linking and wall-cleavage contexts with exact molecular states and edge-local evidence; distinguish proposed catalytic intermediates from observed products. Preserve issued source events when adding supported detailed contexts.

- Bind exact source files with edge-specific support, construct and compartment scope.
- Validate chemical roles and identities, regenerate projections, and save a successor scientific assessment through native history.

### resolve-sugar-and-pts-handoffs

Inspect exact E. coli sugar-state and PTS-transfer evidence before connecting anomer-specific and broader pools or replacing generic histidyl carrier states. Keep physiological MurP-dependent growth evidence distinct from direct phosphate-transfer measurements.

- Bind exact source files with edge-specific support, construct and compartment scope.
- Validate chemical roles and identities, regenerate projections, and save a successor scientific assessment through native history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 213 top-level edges, 0 detailed contexts, and 137 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T011152Z-murp-primary-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Both predecessor findings remain open. MltA links the sacculus to a measured product, and separate PBP1B assays support glycan polymerization and peptide processing. The source event d89b1 still combines flipping, polymerization and cross-linking. The experiments do not measure the complete native wall-remodeling sequence. The NagB and MurP sugar-state gaps and the physiological MurP phosphotransfer sequence persist. |
| projection | Final generated record page and KGX export for WikiPathways:WP5060; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pg-assembly1/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pg-assembly1/final-output-checks.json | supports | The record page adds one history entry to the reviewed projection. All 213 exported edges retain their native evidence, endpoint qualifiers, coefficients and cited reference metadata. The MltA identifier addition is supported by the reviewed UniProt entry. |
| source-bindings | research/causal_graphs/2026-12-10/pg-assembly-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Lee et al. identified the represented tetrapeptide anhydromuropeptide among products from isolated K-12 sacculi exposed to soluble MG1655-derived MltA. The recombinant protein lacks the lipid anchor of native MltA. Terrak et al. measured glycan polymerization with one PBP1B gamma preparation and characterized peptide cross-links and hydrolysis using mixed tetra- and pentapeptide lipid-linked precursors. Egan et al. used a thrombin-treated preparation. Its transpeptidase-domain endpoint included both cross-links and minor carboxypeptidase products, and a separate dansylated lipid II assay measured glycosyltransferase activity. These data support the specific roles represented on the three revised native edges and the added MltA role. |
| primary | PMID:23421439; DOI:10.1021/ja309036q; Lee et al., CONICET author manuscript NIHMS449467, Chart 1 and Table 1, with original page images 6–11. The ACS supplement identifies product 4 and provides its fragmentation assignment in Figures S2C and S3. | supports | Construct-qualified soluble MltA from MG1655 releases the represented TetraA1 muropeptide from isolated K12 sacculi among other products. This directly supports the catalytic role and product presence, not a complete polymer equation or exclusive product. |
| pbp1b-retained-tag | PMID:10564478; DOI:10.1046/j.1365-2958.1999.01612.x; Terrak et al., ORBi 2268/3610 author postprint. The 18-page postprint describes the preparation, glycosyltransferase assay, mixed lipid II precursors and peptide-product analysis. Figures 1, 2, 3, 8 and 9 were inspected as page images. | supports | Retained-tag PBP1B M46-N844 from pDML924 supports meso-DAP lipidII glycan polymerization and benzylpenicillin-sensitive peptide-cross-linking/hydrolysis. Distinct assays and mixed precursors prevent interpreting all endpoints as one native turnover. |
| pbp1b-thrombin-treated | PMID:30044025; DOI:10.1111/mmi.14082; Egan et al., official PMC BioC conversion, preparation and assay methods, results and Figure 3 caption at passage offsets 23749, 25337, 69206, 72068 and 81765. Supporting Tables 1–3 and Figure 3 were also inspected. | supports | His6-thrombin precursor PBP1B46-844 undergoes thrombin treatment and ion-exchange purification. Combined TP products include peptide cross-links and minor carboxypeptidase products; the separate dansylated-lipidII assay measures GT activity. |
| source-definition | UniProtKB:P0A935; Reviewed UniProt entry P0A935, entry version 150 and sequence version 1, annotated 2026-11-04. The gene and locus fields identify mltA, b2813 and JW2784. The feature table identifies residues 1–20 as the signal peptide and Cys21 as the lipidated residue. | supports | The native MltA identity and reference-sequence boundaries support a qualified gene-product join. The experimentally truncated S23M/LEHHHHHH preparation remains distinct from the native anchored protein. |

## Limits And Additional Notes

- This assessment is an agent self-review.
- The d89b1 assembly and f4fde wall-cleavage boundaries remain aggregate representations, with no complete native polymer equation or exhaustive remodeling enzyme inventory.
- The 2013 soluble MltA construct lacks the native signal peptide and lipid-anchor cysteine. The sacculus source is K12 without an independently established more specific substrain; product peak areas are not stoichiometric coefficients or native fluxes.
- The 1999 PBP1B gamma preparation retains its His tag, while the 2018 preparation reports thrombin treatment. Complete insert sequences and residual terminal residues are not independently reconstructed, and BL21(DE3) is the expression host rather than a proven donor allele.
- The 1999 peptide-product assay used mixed pentapeptide and tetrapeptide precursors and incomplete product recovery. The 2018 total TP endpoint includes cross-linking and minor carboxypeptidase products. Neither defines one native cross-link fraction.
- For the 2018 article, the reading covers selected passages in the official PMC BioC conversion, the Figure 3 image and the original Supporting Tables 1–3. The preparation assignment is limited to the information reported there.
- No PBP1B-mediated flipping, observed microscopic catalytic intermediate, exact 2018 stem identity inferred solely from the word native, or essential Mg requirement for MltA is asserted.
- The previously inspected 22 small-molecule equations and generic MurP-carrier equation retain their exact ionic and whole-protein balance limits. Several source-native muropeptides lack exact formula/protonation assignments.
- The existing source-specific support and limitations for AmpG, MurJ, MurP, Mpl, GlmU, NagA and other unchanged roles remain in the immutable predecessor. New periplasmic sources do not resolve sugar-state or physiological PTS-chain gaps.
- The selected original source objects and local catalog entries match their recorded hashes. Drive publication is pending.
- The native correction was validated before this self-review.
- The linked predecessor preserves the historical evidence. The counts and source-access observations in this assessment apply to revision 698d2ee6f2e91eff8eaac60e0ed0d560898a12b1.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T110447Z-mlta-pbp1b-primary-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Peptidoglycan cytoplasmic synthesis and recycling
  pathways
started_at: '2026-12-15T11:04:23.232876Z'
finished_at: '2026-12-15T11:04:47.609133Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The assessment uses the primary-source readings and curation
    performed within the same Codex session.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The E. coli graph now links soluble MltA to the release of an observed anhydromuropeptide
  from isolated sacculi and ties the PBP1B gamma role to separate polymerization and
  peptide-product assays. All 212 earlier relations retain their endpoints and coefficients.
  Periplasmic polymer remodeling and the sugar-state and phosphotransfer handoffs
  still require curation.
source:
  git_revision: 698d2ee6f2e91eff8eaac60e0ed0d560898a12b1
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 36b1ee69bbeafbad65690fa2d8a4aa6c9d949989b9e5c206df5f1f5a8ba13c06
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 8f10bf47b5084bcad62d5bc3ddc09638152e366068941df6debf215dcc4cf1d0
    role: context
  - path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    sha256: 20e7990197552e6c3587e61ccb8774c5d7d933a1e5bbd70ebe571925834c7d15
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/pg-assembly-followup.json
    sha256: 6a2cc59dc1aad2b48c84b67218913a3c80483d375095c98f674615bb3c0ae896
    role: context
  - path: reviews/structured/20261215T011152Z-murp-primary-followup/review.yaml
    sha256: 88ace209165559cb698ff7a2c3b6b156857a25511b2a5fadb52db3983d74f352
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 6b405883e9f4acc68a659cc2f880510cf522294f664a2fcfe1d513af97851484
    role: context
targets:
- target_id: WikiPathways:WP5060
  path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
  label: Peptidoglycan cytoplasmic synthesis and recycling pathways
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
scope:
  description: The assessment covers the complete maintained microbial record, the
    generated projection, the three primary studies and both predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP5060
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the applied record and its dependent files.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the applied record and its dependent files.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pg-assembly1/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pg-assembly1/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the applied record and its dependent files.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the applied record and its dependent files.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the applied record and its dependent files.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the applied record and its dependent files.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the applied record and its dependent files.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the applied record and its dependent files.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The check passed on the applied record and its dependent files.
  target_ids:
  - WikiPathways:WP5060
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 7123.45s (1:58:43)
  target_ids:
  - WikiPathways:WP5060
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP5060
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T11:04:47.609133Z'
  support: supports
  snapshot_sha256: 20e7990197552e6c3587e61ccb8774c5d7d933a1e5bbd70ebe571925834c7d15
  summary: The current native record has 213 top-level edges, 0 detailed contexts,
    and 137 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T011152Z-murp-primary-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T11:04:47.609133Z'
  support: context_only
  snapshot_sha256: 88ace209165559cb698ff7a2c3b6b156857a25511b2a5fadb52db3983d74f352
  summary: Both predecessor findings remain open. MltA links the sacculus to a measured
    product, and separate PBP1B assays support glycan polymerization and peptide processing.
    The source event d89b1 still combines flipping, polymerization and cross-linking.
    The experiments do not measure the complete native wall-remodeling sequence. The
    NagB and MurP sugar-state gaps and the physiological MurP phosphotransfer sequence
    persist.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP5060
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pg-assembly1/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/pg-assembly1/final-output-checks.json
  accessed_at: '2026-12-15T11:04:47.609133Z'
  support: supports
  summary: The record page adds one history entry to the reviewed projection. All
    213 exported edges retain their native evidence, endpoint qualifiers, coefficients
    and cited reference metadata. The MltA identifier addition is supported by the
    reviewed UniProt entry.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/pg-assembly-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T11:04:47.609133Z'
  support: supports
  snapshot_sha256: 6a2cc59dc1aad2b48c84b67218913a3c80483d375095c98f674615bb3c0ae896
  summary: Lee et al. identified the represented tetrapeptide anhydromuropeptide among
    products from isolated K-12 sacculi exposed to soluble MG1655-derived MltA. The
    recombinant protein lacks the lipid anchor of native MltA. Terrak et al. measured
    glycan polymerization with one PBP1B gamma preparation and characterized peptide
    cross-links and hydrolysis using mixed tetra- and pentapeptide lipid-linked precursors.
    Egan et al. used a thrombin-treated preparation. Its transpeptidase-domain endpoint
    included both cross-links and minor carboxypeptidase products, and a separate
    dansylated lipid II assay measured glycosyltransferase activity. These data support
    the specific roles represented on the three revised native edges and the added
    MltA role.
- evidence_id: primary
  kind: primary_source
  reference: PMID:23421439; DOI:10.1021/ja309036q
  locator: Lee et al., CONICET author manuscript NIHMS449467, Chart 1 and Table 1,
    with original page images 6–11. The ACS supplement identifies product 4 and provides
    its fragmentation assignment in Figures S2C and S3.
  support: supports
  snapshot_sha256: 05cedbaf94336e8c0037d6019e283078dc8a04e5491de81f989e4f1402b16749
  summary: Construct-qualified soluble MltA from MG1655 releases the represented TetraA1
    muropeptide from isolated K12 sacculi among other products. This directly supports
    the catalytic role and product presence, not a complete polymer equation or exclusive
    product.
  accessed_at: '2026-12-15T11:04:47.609133Z'
- evidence_id: pbp1b-retained-tag
  kind: primary_source
  reference: PMID:10564478; DOI:10.1046/j.1365-2958.1999.01612.x
  locator: Terrak et al., ORBi 2268/3610 author postprint. The 18-page postprint describes
    the preparation, glycosyltransferase assay, mixed lipid II precursors and peptide-product
    analysis. Figures 1, 2, 3, 8 and 9 were inspected as page images.
  support: supports
  snapshot_sha256: f5a0304297488cb2b6b160836f097fd4283f2b9c9e02ebeb600c4c5afbdb68df
  summary: Retained-tag PBP1B M46-N844 from pDML924 supports meso-DAP lipidII glycan
    polymerization and benzylpenicillin-sensitive peptide-cross-linking/hydrolysis.
    Distinct assays and mixed precursors prevent interpreting all endpoints as one
    native turnover.
  accessed_at: '2026-12-15T11:04:47.609133Z'
- evidence_id: pbp1b-thrombin-treated
  kind: primary_source
  reference: PMID:30044025; DOI:10.1111/mmi.14082
  locator: Egan et al., official PMC BioC conversion, preparation and assay methods,
    results and Figure 3 caption at passage offsets 23749, 25337, 69206, 72068 and
    81765. Supporting Tables 1–3 and Figure 3 were also inspected.
  support: supports
  snapshot_sha256: 09e39f70a588c21cfa00ceadac5aac9fc6c7311deed5a3f71079409ebf9eb374
  summary: His6-thrombin precursor PBP1B46-844 undergoes thrombin treatment and ion-exchange
    purification. Combined TP products include peptide cross-links and minor carboxypeptidase
    products; the separate dansylated-lipidII assay measures GT activity.
  accessed_at: '2026-12-15T11:04:47.609133Z'
- evidence_id: source-definition
  kind: database
  reference: UniProtKB:P0A935
  locator: Reviewed UniProt entry P0A935, entry version 150 and sequence version 1,
    annotated 2026-11-04. The gene and locus fields identify mltA, b2813 and JW2784.
    The feature table identifies residues 1–20 as the signal peptide and Cys21 as
    the lipidated residue.
  support: supports
  snapshot_sha256: 61d9aa26e3ea289910a6be058754a707abe524a6a134b09a472131b5c5359147
  summary: The native MltA identity and reference-sequence boundaries support a qualified
    gene-product join. The experimentally truncated S23M/LEHHHHHH preparation remains
    distinct from the native anchored protein.
  accessed_at: '2026-12-15T11:04:47.609133Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The E. coli graph now links soluble MltA to the release of an observed
    anhydromuropeptide from isolated sacculi and ties the PBP1B gamma role to separate
    polymerization and peptide-product assays. All 212 earlier relations retain their
    endpoints and coefficients. Periplasmic polymer remodeling and the sugar-state
    and phosphotransfer handoffs still require curation.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - native
  - primary
  - pbp1b-retained-tag
  - pbp1b-thrombin-treated
  - source-definition
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Lee et al. identified the represented tetrapeptide anhydromuropeptide among
    products from isolated K-12 sacculi exposed to soluble MG1655-derived MltA. The
    recombinant protein lacks the lipid anchor of native MltA. Terrak et al. measured
    glycan polymerization with one PBP1B gamma preparation and characterized peptide
    cross-links and hydrolysis using mixed tetra- and pentapeptide lipid-linked precursors.
    Egan et al. used a thrombin-treated preparation. Its transpeptidase-domain endpoint
    included both cross-links and minor carboxypeptidase products, and a separate
    dansylated lipid II assay measured glycosyltransferase activity. These data support
    the specific roles represented on the three revised native edges and the added
    MltA role.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - native
  - primary
  - pbp1b-retained-tag
  - pbp1b-thrombin-treated
  - source-definition
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Both predecessor findings remain open. MltA links the sacculus to a measured
    product, and separate PBP1B assays support glycan polymerization and peptide processing.
    The source event d89b1 still combines flipping, polymerization and cross-linking.
    The experiments do not measure the complete native wall-remodeling sequence. The
    NagB and MurP sugar-state gaps and the physiological MurP phosphotransfer sequence
    persist.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - native
  - primary
  - pbp1b-retained-tag
  - pbp1b-thrombin-treated
  - source-definition
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - projection
findings:
- finding_id: periplasmic-assembly-remodeling
  issue_key: peptidoglycan-wikipathways-20261213-periplasmic-assembly-remodeling
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Periplasmic assembly and remodeling remain aggregated despite direct catalyst
    evidence
  description: The d89b1 event still combines lipid II flipping, glycan polymerization
    and peptide cross-linking. The existing PBP1B role now has preparation-specific
    primary evidence, and f4fde has an MltA catalyst with direct isolated-sacculus
    product support. These experiments do not resolve the complete native polymer
    turnover, every bond-level step, or a unique stoichiometry for the source aggregate.
  target_ids:
  - WikiPathways:WP5060
  field_paths:
  - reactions
  - mechanistic_edges[causal-review-95]
  - mechanistic_edges[causal-review-43]
  - mechanistic_edges[causal-review-44]
  - participants
  - mechanistic_edges[mlta-2013-sacculus-assay]
  evidence_ids:
  - native
  - primary
  - pbp1b-retained-tag
  - pbp1b-thrombin-treated
  - source-definition
  - predecessor
  normalization_reason: Direct catalyst and measured-product evidence closes part
    of the earlier evidence gap while the compound source events remain mechanistically
    unresolved.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000813Z-peptidoglycan-wikipathways-causal-graph
    finding_id: periplasmic-assembly-remodeling
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-murp-primary-followup
    finding_id: periplasmic-assembly-remodeling
- finding_id: sugar-and-pts-handoffs
  issue_key: peptidoglycan-wikipathways-20261213-sugar-and-pts-handoffs
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Sugar-state and phosphotransfer connections remain unresolved
  description: NagB alpha/beta-specific chemical states and MurP beta-muramate phosphate
    differ from neighboring broader sugar classes. The new MltA and PBP1B experiments
    do not establish a connecting mutarotation step or identify all physiological
    partners and transfers behind the generic MurP phosphohistidyl carrier.
  target_ids:
  - WikiPathways:WP5060
  field_paths:
  - mechanistic_edges
  - reactions
  - participants
  evidence_ids:
  - native
  - predecessor
  normalization_reason: The new periplasmic evidence does not address the independent
    sugar-state and PTS-chain gaps.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000813Z-peptidoglycan-wikipathways-causal-graph
    finding_id: sugar-and-pts-handoffs
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-murp-primary-followup
    finding_id: sugar-and-pts-handoffs
actions:
- action_id: resolve-periplasmic-assembly-remodeling
  description: Preserve the newly supported, construct-qualified MltA and PBP1B roles.
    Resolve source-specific flipping, glycan elongation, cross-linking and wall-cleavage
    contexts with exact molecular states and edge-local evidence; distinguish proposed
    catalytic intermediates from observed products. Preserve issued source events
    when adding supported detailed contexts.
  finding_ids:
  - periplasmic-assembly-remodeling
  target_ids:
  - WikiPathways:WP5060
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  acceptance_checks:
  - Bind exact source files with edge-specific support, construct and compartment
    scope.
  - Validate chemical roles and identities, regenerate projections, and save a successor
    scientific assessment through native history.
- action_id: resolve-sugar-and-pts-handoffs
  description: Inspect exact E. coli sugar-state and PTS-transfer evidence before
    connecting anomer-specific and broader pools or replacing generic histidyl carrier
    states. Keep physiological MurP-dependent growth evidence distinct from direct
    phosphate-transfer measurements.
  finding_ids:
  - sugar-and-pts-handoffs
  target_ids:
  - WikiPathways:WP5060
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  acceptance_checks:
  - Bind exact source files with edge-specific support, construct and compartment
    scope.
  - Validate chemical roles and identities, regenerate projections, and save a successor
    scientific assessment through native history.
limitations:
- This assessment is an agent self-review.
- The d89b1 assembly and f4fde wall-cleavage boundaries remain aggregate representations,
  with no complete native polymer equation or exhaustive remodeling enzyme inventory.
- The 2013 soluble MltA construct lacks the native signal peptide and lipid-anchor
  cysteine. The sacculus source is K12 without an independently established more specific
  substrain; product peak areas are not stoichiometric coefficients or native fluxes.
- The 1999 PBP1B gamma preparation retains its His tag, while the 2018 preparation
  reports thrombin treatment. Complete insert sequences and residual terminal residues
  are not independently reconstructed, and BL21(DE3) is the expression host rather
  than a proven donor allele.
- The 1999 peptide-product assay used mixed pentapeptide and tetrapeptide precursors
  and incomplete product recovery. The 2018 total TP endpoint includes cross-linking
  and minor carboxypeptidase products. Neither defines one native cross-link fraction.
- For the 2018 article, the reading covers selected passages in the official PMC BioC
  conversion, the Figure 3 image and the original Supporting Tables 1–3. The preparation
  assignment is limited to the information reported there.
- No PBP1B-mediated flipping, observed microscopic catalytic intermediate, exact 2018
  stem identity inferred solely from the word native, or essential Mg requirement
  for MltA is asserted.
- The previously inspected 22 small-molecule equations and generic MurP-carrier equation
  retain their exact ionic and whole-protein balance limits. Several source-native
  muropeptides lack exact formula/protonation assignments.
- The existing source-specific support and limitations for AmpG, MurJ, MurP, Mpl,
  GlmU, NagA and other unchanged roles remain in the immutable predecessor. New periplasmic
  sources do not resolve sugar-state or physiological PTS-chain gaps.
- The selected original source objects and local catalog entries match their recorded
  hashes. Drive publication is pending.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T011152Z-murp-primary-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction was validated before this self-review.
- The linked predecessor preserves the historical evidence. The counts and source-access
  observations in this assessment apply to revision 698d2ee6f2e91eff8eaac60e0ed0d560898a12b1.
```
