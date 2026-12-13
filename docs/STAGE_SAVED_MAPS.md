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

## Preview the original entry URLs

The optional route preview builds a local copy of the committed Pages tree.
It loads the two shared reader files from the CLAW Git commit pinned in
`pathwaymech.staged_map_routes.VIEWER_REVISION` and verifies their release
checksums. The same command still writes the standalone coordinate bundle.
Use a new output directory for each run.

```sh
uv run --locked pathwaymech-stage-saved-maps \
  --revision 50559c477d1b0e26b5b4de515d8b6ab29dda5e77 \
  --preview-with-claw "$CLAW_CHECKOUT" --out .temp/pathway-route-preview
python3 -m http.server 8080 --bind 127.0.0.1 --directory .temp/pathway-route-preview
```

Open `/PathwayMech/pages/map.html` for text embeddings or
`/PathwayMech/pages/sequence-map.html` for sequence embeddings. The text
route offers the native menu order, captions and full set of 12 classes, 100
taxon choices and both grounding states. It searches the native display label,
record ID and listed taxa. The map's matching count tracks the selected
records. Each color legend counts the entire plotted view. When a view has
more than ten categories, its legend lists the top ten and reports the
remaining count separately. In high contrast, the reader lists each row's
category and explains the monochrome display.

The sequence route starts with 216 centroids. A `?mode=proteins` bookmark
opens 994 saved protein points, with their original ordered record links.
Both views support the native free-text search and the pathway class and
organism menus. An accession search can find the protein itself in protein mode
and the pathways containing it in centroid mode. Each result retains its original
record destinations. Sequence free text uses the native point label, ID, linked
pathway labels, member protein IDs, gene symbol and scalar organism when present.
The browser receipt records the number of populated scalar organisms and gene
symbols and tests a native bookmark for each populated field in both views.
The current release has 994 scalar organisms and no populated gene symbols.
The organism filter uses the recorded taxon list and falls back to the scalar
organism when that list is absent. A saved empty list stays empty.
The text map's `grounding` parameter remains unavailable on the sequence map.

Within either route, changing a normal control replaces the current history
entry. Opening a record creates a normal navigation. Back restores the map
and its originating record link. Reset restores the route default and keeps
unrelated query parameters and the fragment. Opening or reloading a native
bookmark preserves its original query string, including explicit defaults.
The text route also preserves the host's `mode` parameter. Retired class or taxon
choices stay visible with zero matches on either route, and an unavailable color is identified explicitly.
An unknown or conflicting sequence mode offers a way to clear it. The native pages' treatment
of retired values can differ when restoring an old URL.

The local `native-map.html` and `native-sequence-map.html` companions are the
unchanged bytes of the two original routes. The release receipt at
`PathwayMech/pages/map-preview/release.json` identifies both native digests
and the shared reader. Building this preview writes only under the requested
output directory.

To check one actual text cohort and then exercise the full route matrix, use
Python Playwright with Chrome installed. Pass `--live` to compare the native
page bytes with their current public URLs. Omit it for an offline replay.

```sh
python3 scripts/adhoc/check_staged_map_routes.py --preview .temp/pathway-route-preview \
  --live https://culturebotai.github.io/PathwayMech/pages/ \
  --canary --out .temp/pathway-route-canary.json
python3 scripts/adhoc/check_staged_map_routes.py --preview .temp/pathway-route-preview \
  --live https://culturebotai.github.io/PathwayMech/pages/ \
  --canary sequence --out .temp/pathway-sequence-canary.json
python3 scripts/adhoc/check_staged_map_routes.py --preview .temp/pathway-route-preview \
  --live https://culturebotai.github.io/PathwayMech/pages/ \
  --screenshots .temp/pathway-route-screens --out .temp/pathway-route-matrix.json
```
