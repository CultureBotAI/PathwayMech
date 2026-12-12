# Stage the saved PathwayMech maps

The staging command reads five Git blobs from one PathwayMech commit. It takes the
display labels, metadata and page URLs from the published text map, sequence map
and catalogue. It verifies each position and its record destinations against the
two source coordinate files. It writes a complete bundle to a new directory
outside `pages/`.

```sh
uv run --locked pathwaymech-stage-saved-maps \
  --revision 50559c477d1b0e26b5b4de515d8b6ab29dda5e77 \
  --out .temp/map-stage-50559c47
```

The index describes two independent sets. The text set shows 270 of 330
catalogue records. The sequence set has 994 plotted proteins, including 142
with multiple record destinations. Its default view has 216 pathway centroids,
each computed in the original unit-square protein frame with positive Y up.
Each centroid keeps the ordered IDs of the proteins used for its mean. The
primary destination can appear anywhere in the ordered link list. Search terms and
native metadata retain the source inputs for a later viewer integration.

The assets record each source Git revision, relative path, SHA-256, encoder and
projection method. The coordinate files document the plotted population. They
do not supply complete eligibility or embedding counts or a projection distance
metric for this release. The bundle therefore gives reasons for each unknown
coverage count and omits the unspecified distance.

To compare a staged release with the migration baseline, supply the saved JSON
receipt from PathwayMech #906. To verify compatibility with the shared reader,
supply a CLAW checkout containing the saved-coordinate interface from #1449.
Both checks run offline. Configure the eventual viewer's catalogue root to the
PathwayMech `pages/` directory so relative record links resolve as they do in
the native maps. [Baseline receipt](https://github.com/CultureBotAI/PathwayMech/blob/4e8a6d536ee6f98725c54b154146a8724a2ebc64/reports/map-viewer-baseline.json) · [Reader contract](https://github.com/CultureBotAI/culturebotai-claw/blob/dcbc1bc6ad93c9c485e1492b0691ce0fb420fbce/docs/guides/SHARED_MAP_VIEWER.md)

```sh
python3 scripts/adhoc/check_staged_map_baseline.py --bundle .temp/map-stage-50559c47 \
  --baseline "$PATHWAY_BASELINE_CHECKOUT/reports/map-viewer-baseline.json"
node scripts/adhoc/check_staged_map_reader.mjs .temp/map-stage-50559c47 "$CLAW_CHECKOUT"
```

To exercise the staged reader at the PathwayMech project path, run the browser
check with Chrome and Python Playwright installed. Use the `pages/` directory
from the same native release as the catalogue. The check opens both independent
sets and the centroid view, follows a secondary pathway link, checks its record
identifier, and restores the protein bookmark on desktop and mobile. It serves
the preview on localhost for the duration of the check.

```sh
python scripts/adhoc/check_staged_map_browser.py --bundle .temp/map-stage-50559c47 \
  --pages pages --claw "$CLAW_CHECKOUT"
```
