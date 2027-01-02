"""Verify a staged route's point asset against its saved-map index, for #987 (2026-12-13).

Inputs are both index entries and their file bytes. Raises on changed canonical data,
an unexpected routed checksum, or a transformation outside the native taxon fallback.
"""

import hashlib
import json


def verify_scalar_matches(fields, cases):
    """A sampled value must match somewhere, even if one native view has no hits."""
    for name, sample in fields.items():
        if sample["populated"]:
            query = sample["query"]
            assert any(
                case["constraints"] == {"q": query} and case["count"] > 0 for case in cases
            ), f"No native matches for {name} query {query!r}"


def verify_points(canonical_entry, canonical, routed_entry, routed):
    for name in ("id", "path"):
        if canonical_entry[name] != routed_entry[name]:
            raise ValueError(f"Routed point asset {name} differs from its canonical entry")
    if hashlib.sha256(canonical).hexdigest() != canonical_entry["sha256"]:
        raise ValueError("Canonical point asset checksum differs from the saved-map index")
    if hashlib.sha256(routed).hexdigest() != routed_entry["sha256"]:
        raise ValueError("Routed point asset checksum differs from the route index")
    if routed_entry["id"] != "protein-sequence":
        if routed != canonical:
            raise ValueError("Only sequence points may differ from canonical data")
        return
    expected = json.loads(canonical)
    changed = False
    for view in [expected, *expected["layers"]]:
        for row in view["points"]:
            meta = row["metadata"]
            if meta.get("taxa") is None and meta.get("taxon"):
                meta["taxa"] = [meta["taxon"]]
                changed = True
    if changed and json.loads(routed) != expected:
        raise ValueError("Routed sequence points differ from the native taxon fallback")
    if not changed and routed != canonical:
        raise ValueError("Sequence points with no taxon fallback must retain canonical bytes")
