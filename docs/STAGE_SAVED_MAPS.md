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
receipt in this checkout. To verify compatibility with the shared reader,
set `CLAW_CHECKOUT` to the path of a CLAW checkout containing the saved-coordinate
interface from #1449 and the pinned viewer revision used below.
Both checks run offline. Configure the eventual viewer's catalogue root to the
PathwayMech `pages/` directory so relative record links resolve as they do in
the native maps. The Node check verifies the shipped SHA-256 before loading the
current self-contained browser module. [Baseline receipt](../reports/map-viewer-baseline.json) · [Reader contract](https://github.com/CultureBotAI/culturebotai-claw/blob/main/docs/guides/SHARED_MAP_VIEWER.md)

```sh
uv run --locked python3 scripts/adhoc/check_staged_map_baseline.py --bundle .temp/map-stage-50559c47 \
  --baseline reports/map-viewer-baseline.json
node scripts/adhoc/check_staged_map_reader.mjs .temp/map-stage-50559c47 "$CLAW_CHECKOUT"
```

## Preview the original entry URLs

Build the route preview before running the browser check. The preview
includes the Pages tree from the same release as the coordinate bundle.
It loads the two shared reader files from the CLAW Git commit pinned in
`pathwaymech.staged_map_routes.VIEWER_REVISION` and verifies their release
checksums. Use a new output directory for each run.

```sh
uv run --locked pathwaymech-stage-saved-maps \
  --revision 50559c477d1b0e26b5b4de515d8b6ab29dda5e77 \
  --preview-with-claw "$CLAW_CHECKOUT" --out .temp/pathway-route-preview
```

Run the browser check with Chrome and Python Playwright installed. Use the
preview’s `PathwayMech/pages` directory so its catalogue matches the staged
release. The check verifies the viewer and coordinate files before launching
Chrome and serving the native record assets locally.

The check opens both sets and the centroid view, follows a secondary pathway
link, verifies its record ID and checks focus after Back. It also opens the
saved bookmark in a fresh browser context. Use a shared viewer build that
restores focus to linked records. The check covers desktop and mobile layouts
with the destination list expanded. A 390-pixel forced-colors run also checks
keyboard focus and visible destination links.

```sh
python3 scripts/adhoc/check_staged_map_browser.py --bundle .temp/map-stage-50559c47 \
  --pages .temp/pathway-route-preview/PathwayMech/pages --claw "$CLAW_CHECKOUT"
```

To explore the preview yourself, start a local server in another terminal.

```sh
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
Python Playwright with Chrome installed. These checks compare the shared viewer
with the native pages in the staged bundle. The optional `--live` argument
expects a server that serves the original native files at both map URLs.

```sh
python3 scripts/adhoc/check_staged_map_routes.py --preview .temp/pathway-route-preview \
  --canary --out .temp/pathway-route-canary.json
python3 scripts/adhoc/check_staged_map_routes.py --preview .temp/pathway-route-preview \
  --canary sequence --out .temp/pathway-sequence-canary.json
python3 scripts/adhoc/check_staged_map_routes.py --preview .temp/pathway-route-preview \
  --screenshots .temp/pathway-route-screens --out .temp/pathway-route-matrix.json
```

## Test pointer, keyboard and touch navigation

Add `--preview-viewport` to build both routes with the navigation controls released in
[CLAW #1477](https://github.com/CultureBotAI/culturebotai-claw/pull/1477)
and named previews for clustered points from [CLAW #1552](https://github.com/CultureBotAI/culturebotai-claw/pull/1552).
The CLI reads the JS and CSS from the pinned Git object and records their digests,
the revision and the enabled viewport mode in `PathwayMech/pages/map-preview/release.json`.
If the CLAW clone lacks the release commit, fetch its full revision.

```sh
git -C "$CLAW_CHECKOUT" fetch origin 94df088b0e488298dc2caff365e7db10b1f0c92b
uv run --locked pathwaymech-stage-saved-maps \
  --revision 50559c477d1b0e26b5b4de515d8b6ab29dda5e77 \
  --preview-with-claw "$CLAW_CHECKOUT" --preview-viewport --out .temp/device-preview
python3 scripts/adhoc/check_staged_map_viewport.py --preview .temp/device-preview \
  --canary --out .temp/viewport-canary.json
python3 scripts/adhoc/check_staged_map_viewport.py --preview .temp/device-preview \
  --out .temp/viewport-matrix.json
```

Use `--canary proteins` to exercise the desktop protein view alone. That
view checks a protein with the most destinations in the frozen source. It
tabs to the final link, opens the pathway and checks focus on Back.

For a device pass, open the staged `/PathwayMech/pages/map.html` and
`/PathwayMech/pages/sequence-map.html`, including `?mode=proteins` on the
sequence route. Record the device, OS, browser, assistive technology and viewer
revision alongside the observed result for each action.

- On a physical high-density touch display, select an isolated point and open its
  record. On a cluster, select a record from the list. Check that page scrolling
  and pinch work. Use the pan and zoom buttons, then reset and select a point again.
- With a screen reader, navigate to the viewport controls by name. Activate zoom,
  pan and reset. Check the spoken status, then open a record from the list and
  use Back. Confirm the reader returns to the originating link. In protein mode,
  also follow a secondary pathway destination and check the return.

Record physical and assistive-technology results in the
[deployment checklist](https://github.com/CultureBotAI/PathwayMech/issues/925).
The [December 13 Chrome receipt](../reports/map-viewport-chrome-20261213.json) records three views at
1,280, 390 and 320 CSS pixels. The two narrow contexts use emulated displays.
The 320-pixel run enables forced colors and checks navigation, hit targets,
keyboard focus and layout. Visual contrast and spoken feedback require separate checks.

## Rehearse the public switch and rollback

The Pages publisher checks the committed native site against its source records.
It fetches the pinned CLAW release and runs `pathwaymech-package-pages` with
`--shared-with-claw` to publish the shared text and sequence maps. The package
also includes the root redirect, catalogue, record pages and native map archives.
The device-testing workflow builds both native and shared artifacts. Download
`pathwaymech-map-rehearsal` from that workflow or build the two trees locally.

```sh
uv run --locked pathwaymech-check-pages
uv run --locked pathwaymech-package-pages --out .temp/map-rehearsal/native/PathwayMech
uv run --locked pathwaymech-package-pages --out .temp/map-rehearsal/shared/PathwayMech \
  --shared-with-claw "$CLAW_CHECKOUT"
```

The packaging command counts all files and sums their uncompressed sizes in
the final site directory before releasing it for upload. The shared command
above measured 359 files and 174,540,390 bytes on 2027-01-01, including the
root redirect and generated assets. Adding 25% and rounding up to the next
10 files and 10 million bytes gives limits of 450 files and 220,000,000 bytes.
Exceeding either limit stops packaging. Both workflows log usage and limits.

Both packages should use the same PathwayMech commit. Pass `--revision` to
package a particular commit. Each site goes in a new directory. Serve either
`native/` or `shared/` as the HTTP root, then open `/PathwayMech/`. The
project redirect, landing-page links and record pages use their public paths.
The shared artifact also includes the original maps as `pages/native-map.html`
and `pages/native-sequence-map.html`.

Run the Chrome comparison from a Python environment with Playwright installed:

```sh
python3 scripts/adhoc/check_map_pages_cutover.py --native .temp/map-rehearsal/native/PathwayMech \
  --shared .temp/map-rehearsal/shared/PathwayMech --canary --out .temp/map-switch-canary.json
python3 scripts/adhoc/check_map_pages_cutover.py --native .temp/map-rehearsal/native/PathwayMech \
  --shared .temp/map-rehearsal/shared/PathwayMech --out .temp/map-switch.json
```

The comparison checks every existing file and both archived maps. It verifies
the two shared map pages, their indexes, point files and viewer assets against
the checksums in the package. It serves
the native, shared and rollback artifacts successively at the same origin.
Fresh desktop and phone-size browser sessions follow all six homepage map
links and reopen the saved protein-view URL. The resulting JSON identifies
the source, viewer and file digests.

For a rollback, remove the CLAW checkout and the `--shared-with-claw` argument
from the Pages publishing workflow. Keep the native site-freshness check and
the successful-main-build guard. Rebuild from the current PathwayMech commit
so later catalogue edits are retained. Check both public map URLs and the
saved protein bookmark against the resulting native package.

## Reproduce the historical native maps

Follow [Reproduce the native receipt](MAP_VIEWER_BASELINE.md#reproduce-the-native-receipt)
to extract the December 2026 pages, compare the saved receipt and exercise
both native routes locally. The historical checks expect inline map data.
For the current viewer, use the published checks below.

## Verify the published shared maps

Download the `github-pages` artifact from the successful **Publish Pages** run.
Set `PAGES_RUN` to the run ID and `PUBLISHED_SHA` to the **Published
PathwayMech source commit** in that run's job summary. The publisher selects
main's current successful build, which can advance after the workflow is
triggered. Extract the site's tar archive, then run the canary and full check.

```sh
gh run download "$PAGES_RUN" -R CultureBotAI/PathwayMech -n github-pages -D .temp/published-archive
mkdir -p .temp/published-site
tar -xf .temp/published-archive/artifact.tar -C .temp/published-site
python3 scripts/adhoc/check_published_maps.py --site https://culturebotai.github.io/PathwayMech/ \
  --artifact .temp/published-site --revision "$PUBLISHED_SHA" --canary --out .temp/published-canary.json
python3 scripts/adhoc/check_published_maps.py --site https://culturebotai.github.io/PathwayMech/ \
  --artifact .temp/published-site --revision "$PUBLISHED_SHA" --out .temp/published-maps.json
```
