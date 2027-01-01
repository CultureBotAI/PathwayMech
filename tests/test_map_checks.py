"""Offline regressions for the map rehearsal checks."""

import pytest

from scripts.adhoc import check_staged_route_points as points


@pytest.mark.parametrize("counts", [(0, 2), (1, 0), (0, 0)])
def test_populated_scalar_must_match_in_at_least_one_view(counts):
    fields = {
        "taxon": {"populated": 1, "query": "Test species"},
        "gene_symbol": {"populated": 0, "query": None},
    }
    cases = [
        {"view": view, "constraints": {"q": "Test species"}, "count": count}
        for view, count in zip(("pathways", "proteins"), counts, strict=True)
    ]
    # An unrelated positive result cannot satisfy the sampled query.
    cases.append({"view": "proteins", "constraints": {"q": "another"}, "count": 1})
    if any(counts):
        points.verify_scalar_matches(fields, cases)
    else:
        with pytest.raises(AssertionError, match="taxon"):
            points.verify_scalar_matches(fields, cases)


def test_one_populated_scalar_cannot_mask_another():
    fields = {
        "taxon": {"populated": 1, "query": "Test species"},
        "gene_symbol": {"populated": 1, "query": "geneA"},
    }
    cases = [
        {"view": view, "constraints": {"q": query}, "count": count}
        for view in ("pathways", "proteins")
        for query, count in [("Test species", 1), ("geneA", 0)]
    ]
    with pytest.raises(AssertionError, match="gene_symbol"):
        points.verify_scalar_matches(fields, cases)
