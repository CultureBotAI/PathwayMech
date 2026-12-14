from __future__ import annotations

import csv
from pathlib import Path

import pytest
import yaml
from sssom.parsers import parse_sssom_table

from pathwaymech.schema import PathwayRecord
from pathwaymech.sssom import SSSOM_COLUMNS, SssomRow, sssom_rows, write_sssom
from pathwaymech.yaml_io import load_pathway_records


def record(source_mappings: list[dict[str, str]] | None = None) -> PathwayRecord:
    return PathwayRecord(
        id="Reactome:R-TEST-12345",
        label="test pathway",
        description="A compact test pathway.",
        pathway_type="test",
        taxa=[],
        participants=[{"id": "UniProtKB:P12345", "label": "Mini enzyme"}],
        reactions=[],
        mechanistic_edges=[],
        references=[],
        source_mappings=source_mappings
        if source_mappings is not None
        else [
            {
                "subject_id": "UniProt:P12345",
                "subject_label": "Mini enzyme",
                "predicate_id": "skos:exactMatch",
                "object_id": "UniProtKB:P12345",
                "object_label": "Mini enzyme",
                "mapping_justification": "semapv:UnspecifiedMatching",
                "confidence": "1.0",
                "source_pathway_id": "Reactome:R-TEST-12345",
                "source_element_id": "mini_enzyme",
            }
        ],
    )


def test_sssom_rows_keep_source_context_in_deterministic_rows() -> None:
    assert sssom_rows([record()]) == [
        SssomRow(
            subject_id="UniProt:P12345",
            subject_label="Mini enzyme",
            predicate_id="skos:exactMatch",
            object_id="UniProtKB:P12345",
            object_label="Mini enzyme",
            mapping_justification="semapv:UnspecifiedMatching",
            confidence="1.0",
            comment=(
                "source_pathway_id=Reactome:R-TEST-12345; "
                "source_element_id=mini_enzyme"
            ),
        )
    ]


def test_write_sssom_uses_lf_tsv_with_stable_headers(tmp_path: Path) -> None:
    path = write_sssom([record()], tmp_path / "source_mappings.sssom.tsv")

    assert path.read_bytes().count(b"\r") == 0
    lines = path.read_text(encoding="utf-8").splitlines()
    assert [line for line in lines if line.startswith("# license:")] == [
        "# license: https://creativecommons.org/licenses/by/4.0/"
    ]
    assert "# curie_map:" in lines
    assert '#   CHEBI: "http://purl.obolibrary.org/obo/CHEBI_"' in lines
    assert '#   HMDB: "https://identifiers.org/hmdb:"' in lines
    assert '#   UniProt: "https://identifiers.org/uniprot:"' in lines
    assert '#   UniProtKB: "http://purl.uniprot.org/uniprot/"' in lines
    assert next(line for line in lines if not line.startswith("#")) == "\t".join(
        SSSOM_COLUMNS
    )
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t", fieldnames=SSSOM_COLUMNS))

    assert rows[-1]["subject_id"] == "UniProt:P12345"
    assert rows[-1]["object_id"] == "UniProtKB:P12345"


def test_write_sssom_uses_yaml_safe_curie_map_for_all_source_prefixes(
    tmp_path: Path,
) -> None:
    path = write_sssom(
        [
            record(
                [
                    dict(
                        record().source_mappings[0],
                        subject_id=f"{prefix}:{local_id}",
                        subject_label=prefix,
                        object_id=f"CHEBI:{index}",
                        object_label=f"ChEBI {index}",
                        source_element_id=prefix,
                    )
                    for index, (prefix, local_id) in enumerate(
                        [
                            ("CAS", "98-92-0"),
                            ("ChemSpider", "555"),
                            ("EcoCyc", "3-KETOBUTYRATE"),
                            ("Entrez", "945076"),
                            ("gomodel", "YeastPathways_PWY-5670-1/654d809000002591"),
                            ("HMDB", "HMDB0000223"),
                            ("KEGG", "C00197"),
                            ("MetaCyc", "MONOMER-17874"),
                            ("NCBIProtein", "WP_011418919.1"),
                            ("PathBank", "SMP0002123/Compound/PW_C000414"),
                            ("PubChem", "647"),
                            ("Reactome", "R-MTU-1989781"),
                            ("RHEA", "22837"),
                            ("SGD", "S000000207"),
                            ("UniProt", "P12345"),
                        ],
                        start=1,
                    )
                ]
            )
        ],
        tmp_path / "source_mappings.sssom.tsv",
    )

    lines = path.read_text(encoding="utf-8").splitlines()
    preamble = "\n".join(
        line.removeprefix("# ") for line in lines if line.startswith("#")
    )

    assert yaml.safe_load(preamble)["curie_map"] == {
        "CAS": "https://identifiers.org/cas:",
        "CHEBI": "http://purl.obolibrary.org/obo/CHEBI_",
        "ChemSpider": "https://identifiers.org/chemspider:",
        "EcoCyc": "https://ecocyc.org/gene?id=",
        "Entrez": "https://identifiers.org/ncbigene:",
        "gomodel": "http://model.geneontology.org/",
        "HMDB": "https://identifiers.org/hmdb:",
        "infores": "https://w3id.org/biolink/vocab/",
        "KEGG": "https://identifiers.org/kegg.compound:",
        "MetaCyc": "https://metacyc.org/META/NEW-IMAGE?object=",
        "NCBIProtein": "https://identifiers.org/ncbiprotein:",
        "PathBank": "https://w3id.org/culturebotai/pathwaymech/pathbank/",
        "PubChem": "https://identifiers.org/pubchem.compound:",
        "Reactome": "https://identifiers.org/reactome:",
        "RHEA": "https://www.rhea-db.org/rhea/",
        "semapv": "https://w3id.org/semapv/vocab/",
        "SGD": "https://identifiers.org/sgd:",
        "skos": "http://www.w3.org/2004/02/skos/core#",
        "UniProt": "https://identifiers.org/uniprot:",
        "UniProtKB": "http://purl.uniprot.org/uniprot/",
    }


def test_write_sssom_emits_standard_sssom_parseable_metadata(tmp_path: Path) -> None:
    path = write_sssom([record()], tmp_path / "source_mappings.sssom.tsv")

    assert len(parse_sssom_table(path).df) == 1


def test_committed_sssom_output_is_current(tmp_path: Path) -> None:
    expected = write_sssom(
        load_pathway_records(Path("data/pathways")),
        tmp_path / "source_mappings.sssom.tsv",
    )

    assert Path("output/sssom/source_mappings.sssom.tsv").read_text(
        encoding="utf-8"
    ) == expected.read_text(encoding="utf-8")

    parsed = parse_sssom_table(expected)
    row_count = len(parsed.df)
    parsed.clean_prefix_map()
    assert len(parsed.df) == row_count
    for field in ("subject_id", "object_id", "predicate_id", "mapping_justification"):
        assert all(parsed.converter.expand(value) for value in parsed.df[field])


@pytest.mark.parametrize(
    ("identifier", "uri"),
    [
        ("EcoCyc:3-KETOBUTYRATE", "https://ecocyc.org/gene?id=3-KETOBUTYRATE"),
        ("Entrez:945076", "https://identifiers.org/ncbigene:945076"),
        (
            "gomodel:YeastPathways_PWY-5670-1/654d809000002591",
            "http://model.geneontology.org/YeastPathways_PWY-5670-1/654d809000002591",
        ),
        (
            "MetaCyc:MONOMER-17874",
            "https://metacyc.org/META/NEW-IMAGE?object=MONOMER-17874",
        ),
        (
            "NCBIProtein:WP_011418919.1",
            "https://identifiers.org/ncbiprotein:WP_011418919.1",
        ),
        (
            "PathBank:SMP0002123/Compound/PW_C000414",
            "https://w3id.org/culturebotai/pathwaymech/pathbank/"
            "SMP0002123/Compound/PW_C000414",
        ),
        ("Reactome:R-MTU-1989781", "https://identifiers.org/reactome:R-MTU-1989781"),
        ("RHEA:22837", "https://www.rhea-db.org/rhea/22837"),
        ("SGD:S000000207", "https://identifiers.org/sgd:S000000207"),
    ],
)
@pytest.mark.parametrize("field", ["subject_id", "object_id"])
def test_sssom_expands_native_frame_and_scoped_instance_ids(
    tmp_path: Path, identifier: str, uri: str, field: str,
) -> None:
    mapping = dict(record().source_mappings[0], **{field: identifier})
    path = write_sssom([record([mapping])], tmp_path / "mappings.tsv")

    parsed = parse_sssom_table(path)
    parsed.clean_prefix_map()
    assert parsed.converter.expand(identifier) == uri


@pytest.mark.parametrize(
    "field", ["subject_id", "object_id", "predicate_id", "mapping_justification"],
)
def test_sssom_rejects_undeclared_prefix_before_replacing_output(
    tmp_path: Path, field: str,
) -> None:
    mapping = dict(record().source_mappings[0], **{field: "UnknownPrefix:123"})
    output = tmp_path / "mappings.tsv"
    output.write_text("previous valid export\n", encoding="utf-8")

    with pytest.raises(ValueError, match=rf"{field} prefix .* not declared"):
        write_sssom([record([mapping])], output)

    assert output.read_text(encoding="utf-8") == "previous valid export\n"


def test_sssom_rejects_label_only_subjects() -> None:
    bad_mapping = dict(record().source_mappings[0], subject_id="Mini enzyme")

    with pytest.raises(ValueError, match="subject_id must be a CURIE"):
        sssom_rows([record([bad_mapping])])


def test_sssom_rejects_empty_curie_prefixes() -> None:
    bad_mapping = dict(record().source_mappings[0], subject_id=":P12345")

    with pytest.raises(ValueError, match="subject_id must be a CURIE"):
        sssom_rows([record([bad_mapping])])


def test_sssom_rejects_final_curie_only_pseudo_mappings() -> None:
    bad_mapping = dict(record().source_mappings[0], subject_id="UniProtKB:P12345")

    with pytest.raises(ValueError, match="source mapping subject_id must differ"):
        sssom_rows([record([bad_mapping])])
