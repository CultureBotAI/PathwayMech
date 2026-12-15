"""Registered patent document numbers can support an edge as a reference."""
import csv
import io
import json

import pytest
from test_handle_references import set_reference

from pathwaymech.kgx import render_kgx
from pathwaymech.schema import ValidationError, validate_record
from pathwaymech.strict import TARGET_CLASS

pytest_plugins = ["test_handle_references"]


@pytest.mark.parametrize("document", ["US9080188B2", "US4145692", "USRE38117E1"])
def test_patent_reference_round_trip(record, checker, document):
    identifier = f"google.patent:{document}"
    set_reference(record, identifier)
    record["references"][0]["url"] = f"https://patents.google.com/patent/{document}"
    checked = validate_record(record)
    assert not checker.validate(record, TARGET_CLASS).results
    export = render_kgx([checked])
    edge, = csv.DictReader(io.StringIO(export["edges.tsv"]), delimiter="\t")
    assert json.loads(edge["reference_metadata"]) == record["references"]
    assert json.loads(edge["evidence"])[0]["reference_id"] == identifier
    assert identifier not in {row["id"] for row in csv.DictReader(
        io.StringIO(export["nodes.tsv"]), delimiter="\t"
    )}


@pytest.mark.parametrize("identifier", [
    "google.patent:", "google.patent:US", "google.patent:us9080188b2",
    "google.patent:US9080188B2/en", "google.patent:US9080188B2\n",
    "google.patent:US９０８０１８８B2", "patent:US9080188B2",
])
def test_invalid_patent_reference(record, checker, identifier):
    set_reference(record, identifier)
    with pytest.raises(ValidationError):
        validate_record(record)
    assert checker.validate(record, TARGET_CLASS).results


def test_patent_identifier_stays_reference_only(record, checker):
    identifier = "google.patent:US9080188B2"
    record["mechanistic_edges"][0]["evidence"][0]["reference_id"] = identifier
    with pytest.raises(ValidationError, match="reference"):
        validate_record(record)
    set_reference(record, identifier)
    record["participants"][0]["id"] = identifier
    record["mechanistic_edges"][0]["subject"] = identifier
    with pytest.raises(ValidationError, match="prefix"):
        validate_record(record)
    assert checker.validate(record, TARGET_CLASS).results
