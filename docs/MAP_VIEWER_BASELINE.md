# PathwayMech map migration baseline

For the **current site**, follow [Verify the published shared maps](STAGE_SAVED_MAPS.md#verify-the-published-shared-maps).
The shared viewer loads an external index. The checks below read JSON embedded
in the native HTML served on 12 December 2026.

The text and protein maps use separate PaCMAP projections. The text map shows
270 of the 330 pathways in the catalogue. The sequence map shows 994 proteins.
Its second view places 216 pathways in that same protein coordinate system. Each
pathway sits at the mean of its plotted member positions, using Python's
round-to-nearest, ties-to-even rule at four decimal places. The legacy canvas
uses normalized coordinates from zero to one on both axes. The geometry and
point metadata hashes treat equal coordinates, including signed zero, as
the same position. The source hashes still identify the exact input bytes.
Of the 994 proteins, 142 link to more than one catalogue record. Keep
both their primary destination and the ordered list of all their destinations.
The counts describe plotted points. The eligible and fully embedded totals
for the complete protein population remain unknown.

The receipt records the embedding model and dimension for each projection.
The text input omits the dimension, so the displayed value is unspecified
(`null`). The sequence input and display both give 1280. The checker uses
the same dimension rules as the saved map exporter. The receipt also includes
both input file hashes and the ordered identities, coordinates and links in all three
views. The centroid fingerprint also covers every member ID in its published
order. Each view has a second fingerprint that includes all the published point
metadata, including its display labels. The catalogue has a separate fingerprint
for the mapping between IDs and record routes. [Baseline receipt](../reports/map-viewer-baseline.json)

## Reproduce the native receipt

Run these Bash commands from the repository root with the verifier and
receipt in this checkout. Use Python 3.13 for this frozen receipt. Floating
point sums on Python 3.11 can produce different rounded centroids.
If a shallow checkout lacks the historical revision, obtain it once with
`git fetch --depth=1 origin 782f2dba25c9cace9a32858a11e023d041ca4d90`.

The receipt needs the catalogue, both native maps, all 330 record pages and
the two embedding files. The verifier checks each input against the historical
Git tree. The same archive includes the home page, stylesheet and record
assets for the browser checks below.

```bash
set -euo pipefail
baseline_rev=782f2dba25c9cace9a32858a11e023d041ca4d90
git cat-file -e "$baseline_rev^{commit}"
mkdir -p .temp
baseline_dir=$(mktemp -d .temp/pathway-map-baseline.XXXXXX)
trap 'rm -r -- "$baseline_dir"' EXIT
git archive "$baseline_rev" \
  pages/index.html pages/browse.html pages/map.html pages/sequence-map.html \
  pages/records pages/style.css pages/assets \
  data/embeddings/corpus_map.json data/embeddings/sequence_map.json | tar -x -C "$baseline_dir"
uv run --locked --python 3.13 python scripts/adhoc/check_map_viewer_baseline.py --pages "$baseline_dir/pages" \
  --embeddings "$baseline_dir/data/embeddings" > "$baseline_dir/receipt.json"
diff -u reports/map-viewer-baseline.json "$baseline_dir/receipt.json"
```

## Check the archived site in a browser

Keep the first shell open so the archive remains available. In that shell,
serve the extracted files on the loopback interface.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory "$baseline_dir"
```

In another shell at the repository root, run the comparison and both
browser checks. The latter require Chrome and Python Playwright. Despite
its name, `--published-url` expects an archived native site.

```sh
archive_url=http://127.0.0.1:8000/pages/
uv run --locked --python 3.13 python scripts/adhoc/check_map_viewer_baseline.py --published-url "$archive_url"
python3 scripts/adhoc/check_text_map_coverage.py "$archive_url"
python3 scripts/adhoc/check_sequence_map_views.py "$archive_url"
```

The comparison checks the catalogue and all three plotted populations
against the receipt. At 390 and 1,280 CSS pixels the browser checks open
cold bookmarks and verify query, class, taxon and colour, plus text grounding
or the selected sequence view. They follow markers before and after Back,
verify record identity and inspect the reset controls. The sequence check visits every destination
of its sampled multi-record protein. Stop the server with Ctrl-C and exit
the first shell to remove the archive.
