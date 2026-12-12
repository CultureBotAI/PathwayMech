# Stage the saved PathwayMech maps

Run the staging command in a PathwayMech working checkout. It reads five Git
blobs from one commit and takes the
display labels, metadata and page URLs from the published text map, sequence map
and catalogue. It verifies each position and its record destinations against the
two source coordinate files. It writes a complete bundle to a new directory
outside `pages/`.

```sh
uv run --locked pathwaymech-stage-saved-maps \
  --revision 50559c477d1b0e26b5b4de515d8b6ab29dda5e77 \
  --out .temp/map-stage-50559c47
```

For release `50559c477d1b0e26b5b4de515d8b6ab29dda5e77`, the index describes
two independent sets. The text set shows 270 of 330
catalogue records. The sequence set has 994 plotted proteins, including 142
with multiple record destinations. Its default view has 216 pathway centroids,
each computed in the original unit-square protein frame with positive Y up.
Each centroid keeps the ordered IDs of the proteins used for its mean. The
primary destination can appear anywhere in the ordered link list. Search terms and
native metadata retain the source inputs for a later viewer integration.

The index binds the paths and SHA-256 digests of the catalogue, both native map
pages and both coordinate files to the recorded Git commit. Each point set
records its own encoder, projection method and coordinate source. This release
documents plotted points. Its eligible and embedded populations are unknown,
as are the protein population total and the projection distance. Each point set
records a reason for its unknown population counts and leaves the distance
unspecified. The derived centroid layer reports only its plotted count and the
catalogue denominator. A source that introduces explicit coverage fields needs
an updated adapter before publication.

To compare a staged release with the migration baseline, supply the saved JSON
receipt from PathwayMech #906. To verify compatibility with the shared reader,
supply a CLAW checkout containing the saved-coordinate interface from #1449.
Both checks run offline. Configure the eventual viewer's catalogue root to the
PathwayMech `pages/` directory so relative record links resolve as they do in
the native maps. The Node check verifies the shipped SHA-256 before loading the
current self-contained browser module. [Baseline receipt](https://github.com/CultureBotAI/PathwayMech/blob/243631bf126c75c1ee8c7253d8fe8acc9e239548/reports/map-viewer-baseline.json) · [Reader contract](https://github.com/CultureBotAI/culturebotai-claw/blob/124edbb27304679080b3161b56c16294eb547b1c/docs/guides/SHARED_MAP_VIEWER.md)

```sh
uv run --locked python3 scripts/adhoc/check_staged_map_baseline.py --bundle .temp/map-stage-50559c47 \
  --baseline "$PATHWAY_BASELINE_CHECKOUT/reports/map-viewer-baseline.json"
node scripts/adhoc/check_staged_map_reader.mjs .temp/map-stage-50559c47 "$CLAW_CHECKOUT"
```

To exercise the staged reader at the PathwayMech project path, run the browser
check with Chrome and Python Playwright installed. Use the `pages/` directory
from the same native release as the catalogue. The check opens both independent
sets and the centroid view, follows a secondary pathway link, checks its record
identifier, checks the focused secondary destination after Back, and opens the
saved bookmark in a fresh browser context. Use a shared viewer build that implements
return focus for linked records. The check covers
desktop and mobile layout across all views, including the expanded destination
list. A 390-pixel forced-colors run also verifies keyboard focus and visible
destination links. The local preview serves the native record assets and verifies the viewer
and coordinate files before launching Chrome.

```sh
python3 scripts/adhoc/check_staged_map_browser.py --bundle .temp/map-stage-50559c47 \
  --pages pages --claw "$CLAW_CHECKOUT"
```
