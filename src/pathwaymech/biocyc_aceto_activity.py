"""Two reviewed EcoCyc activities, retaining their complete issuing originals.

This is deliberately a frozen authority profile, not a general XML importer.
Independent digests pin the inspected release-27 originals. An upstream change
requires a new scientific review and explicit profile update; recomputing a
manifest hash cannot admit an unreviewed document. Labels and synonyms are
parsed from the issuing XML, never supplied by the profile or the caller.
"""

from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit
from xml.etree import ElementTree as ET

from pathwaymech.biocyc_carrier import (
    HOST,
    PROVENANCE,
    PROVENANCE_ORDER,
    keys,
    name,
    one,
    original_path,
    require,
)
from pathwaymech.biocyc_p321 import original_bytes

KIND = "ecocyc-aceto-activity-xml"
ACETO_ACTIVITY_KINDS = {KIND}
FIELD = "native_aceto_activity"
NODE_ROLES = {"native_aceto_activity": ("participants", {"molecular_activity"})}
ORIGINALS = {
    "EcoCyc:ACETOACETYL-COA-TRANSFER-ENZRXN": (
        "8c1c50f6f1e66eca6ea15987ae0beed12299dbebb399f81fade816a5f5059821"
    ),
    "EcoCyc:ACETYL-COA-ACETYLTRANSFER-ENZRXN": (
        "dd44f7847edf82835c962c1698b8ba9e3c8c3ddf2c3c54450230bd5d90ea8caa"
    ),
}


def document(body: bytes, source: dict, kind: str) -> dict:
    keys(source, PROVENANCE, "invalid activity provenance")
    require(kind == KIND, "unsupported activity source kind")
    require(
        all(isinstance(v, str) and v.strip() for v in source.values()), "empty activity provenance"
    )
    digest = hashlib.sha256(body).hexdigest()
    identities = [ident for ident, pinned in ORIGINALS.items() if pinned == digest]
    require(
        len(identities) == 1 and source["sha256"] == digest,
        "activity requires an independently pinned, reviewed complete original",
    )
    ident = identities[0]
    frame = ident.split(":", 1)[1]
    request = "ECOLI:" + frame
    require(
        source["url"] == f"https://{HOST}/getxml?id={request}", "activity request identity mismatch"
    )
    require(source["version"] == "27.0", "unsupported activity release")
    root = ET.fromstring(body)
    entity = one(root, "Enzymatic-Reaction")
    require(
        root.tag == "ptools-xml" and root.get("ptools-version") == "27.0" and len(root) == 2,
        "activity envelope mismatch",
    )
    require(
        entity.attrib == {"ID": request, "orgid": "ECOLI", "frameid": frame, "detail": "full"},
        "activity frame identity mismatch",
    )
    metadata = one(root, "metadata")
    db = one(metadata, "PGDB")
    require(
        one(metadata, "query").text == request
        and db.attrib == {"orgid": "ECOLI", "version": "27.0"}
        and one(db, "species").text == "Escherichia coli"
        and one(db, "strain").text == "K-12 substr. MG1655",
        "activity organism context mismatch",
    )
    label = name(one(entity, "common-name"), "")
    aliases = sorted({name(n, "") for n in entity.findall("synonym")} - {label})
    links = {}
    for slot, tag in (("enzyme", "Protein"), ("reaction", "Reaction")):
        target = one(one(entity, slot), tag)
        require(target.get("orgid") == "ECOLI", "activity link namespace mismatch")
        links[slot] = "EcoCyc:" + target.attrib["frameid"]
    return {
        "id": ident,
        "original_base64": base64.b64encode(body).decode("ascii"),
        "root_attributes": dict(root.attrib),
        "metadata_xml": ET.tostring(metadata, encoding="unicode"),
        "projection": {
            "id": ident,
            "native_type": entity.tag,
            "is_class": False,
            "label": label,
            "synonyms": aliases,
            **links,
            "slots": [
                {"ordinal": i, "name": n.tag, "xml": ET.tostring(n, encoding="unicode")}
                for i, n in enumerate(entity, 1)
            ],
        },
    }


def aceto_activity_metadata(entry: dict, cache_dir: Path) -> dict:
    keys(entry, PROVENANCE | {"key", "kind", "path"}, "invalid activity manifest")
    require(isinstance(entry["key"], str) and entry["key"].strip(), "empty source key")
    source = {k: entry[k] for k in PROVENANCE_ORDER}
    result = {
        **source,
        "kind": entry["kind"],
        FIELD: document(original_path(entry, cache_dir).read_bytes(), source, entry["kind"]),
    }
    validate_aceto_activity_metadata(result)
    return result


def validate_aceto_activity_metadata(metadata: dict) -> None:
    keys(metadata, PROVENANCE | {"kind", FIELD}, "invalid activity metadata")
    native = metadata[FIELD]
    keys(
        native,
        {"id", "original_base64", "root_attributes", "metadata_xml", "projection"},
        "incomplete activity original",
    )
    source = {k: metadata[k] for k in PROVENANCE_ORDER}
    expected = document(original_bytes(native["original_base64"]), source, metadata["kind"])
    require(
        json.dumps(native, sort_keys=True) == json.dumps(expected, sort_keys=True),
        "activity projection does not match the complete original",
    )


def aceto_activity_term(metadata: dict, source_key: str) -> tuple[str, dict]:
    validate_aceto_activity_metadata(metadata)
    native = metadata[FIELD]["projection"]
    return native["id"], {
        "label": native["label"],
        "synonyms": native["synonyms"],
        "source": source_key,
        "entity_type": "native_aceto_activity",
        "label_kind": "canonical",
    }


def validate_aceto_activity_assertions(sources: dict, claims: list[tuple[str, str]]) -> None:
    """Reject forged owners and downgrades before selection and when loading."""
    for metadata in sources.values():
        kind = metadata.get("kind")
        if kind == KIND:
            validate_aceto_activity_metadata(metadata)
        else:
            require(FIELD not in metadata, "activity metadata requires its exact typed kind")
        url = urlsplit(metadata.get("url", ""))
        if url.hostname not in {
            HOST,
            "biocyc.org",
            "www.biocyc.org",
            "ecocyc.org",
            "www.ecocyc.org",
            "metacyc.org",
            "www.metacyc.org",
        }:
            continue
        query = parse_qs(url.query)
        tokens = [v for key in ("id", "object") for v in query.get(key, [])]
        if url.path == "/getxml":
            tokens.extend(unquote(part) for part in url.query.split("&") if "=" not in part)
        public_gene = url.hostname in {"ecocyc.org", "www.ecocyc.org"} and url.path == "/gene"
        for token in tokens:
            if token.startswith("ECOLI:"):
                ident = "EcoCyc:" + token[6:]
            elif token.startswith("EcoCyc:"):
                ident = token
            elif public_gene or "/ECOLI/" in url.path.upper() or query.get("orgid") == ["ECOLI"]:
                ident = "EcoCyc:" + token
            else:
                continue
            if ident in ORIGINALS:
                require(
                    kind == KIND and metadata[FIELD]["id"] == ident,
                    "reviewed activity requires its complete typed owner",
                )
    for ident, source in claims:
        if ident in ORIGINALS:
            metadata = sources[source]
            require(
                metadata.get("kind") == KIND and metadata[FIELD]["id"] == ident,
                "claimed activity requires its complete typed owner",
            )
