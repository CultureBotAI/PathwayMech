# PathwayMech map migration baseline

The text and protein maps use separate PaCMAP projections. The text map shows
270 of the 330 pathways in the catalogue. The sequence map shows 994 proteins.
Its second view places 216 pathways in that same protein coordinate system. Each
pathway sits at the mean of its plotted member positions, rounded to four decimal
places. Of the 994 proteins, 142 link to more than one catalogue record. Keep
both their primary destination and the ordered list of all their destinations.

The machine-readable baseline records the model for each projection, the two
input file hashes and the ordered identities, coordinates and links in all three
views. The centroid fingerprint also covers every member ID in its published
order. Each view has a second fingerprint that includes all the published point
metadata, including its display labels. The catalogue has a separate fingerprint
for the mapping between IDs and record routes. [Baseline receipt](../reports/map-viewer-baseline.json)

The original public pages matched the map payloads in PathwayMech commit
`782f2dba25c9cace9a32858a11e023d041ca4d90` on 12 December 2026 UTC.
From a checkout containing this verifier and receipt, extract just the five inputs
from the historical commit to reproduce the result offline. The commands below
use a fresh directory under the repository’s ignored `.temp/`.

```sh
mkdir -p .temp
baseline_dir=$(mktemp -d .temp/pathway-map-baseline.XXXXXX)
git archive 782f2dba25c9cace9a32858a11e023d041ca4d90 \
  pages/browse.html pages/map.html pages/sequence-map.html \
  data/embeddings/corpus_map.json data/embeddings/sequence_map.json | tar -x -C "$baseline_dir"
python3 scripts/adhoc/check_map_viewer_baseline.py --pages "$baseline_dir/pages" \
  --embeddings "$baseline_dir/data/embeddings" > "$baseline_dir/receipt.json"
diff -u reports/map-viewer-baseline.json "$baseline_dir/receipt.json"
```

The browser checks exercise the live map links from the landing page in Chrome
at 390 and 1,280 CSS pixels. The sequence check selects both a parent protein
with multiple record destinations and one of its pathway centroids. It checks
the bookmarked mode and query, the record reached by clicking each marker,
return navigation and reset.

```sh
uv run --no-project --with playwright python scripts/adhoc/check_text_map_coverage.py https://culturebotai.github.io/PathwayMech/pages/
uv run --no-project --with playwright python scripts/adhoc/check_sequence_map_views.py https://culturebotai.github.io/PathwayMech/pages/
```

For a viewer cutover, reproduce the two ordered point populations and the
derived layer against this receipt. Compare each coordinate in its own frame.
The source maps give observed plotted counts. The eligible and fully embedded
denominators for the complete protein population remain unknown. Preserve the
bookmarked query, class, taxon and colour on both existing routes, protein
grounding on the text route, and the selected protein or centroid view on the
sequence route. [Text map](https://culturebotai.github.io/PathwayMech/pages/map.html) · [Sequence map](https://culturebotai.github.io/PathwayMech/pages/sequence-map.html)
