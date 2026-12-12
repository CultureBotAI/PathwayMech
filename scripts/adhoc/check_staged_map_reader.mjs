// Validate a staged PathwayMech bundle with the supplied CLAW reader, #1448, 2026-12-12.
// Inputs: bundle and CLAW checkout. Output: checked frame, populations, links and indices.
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {readFile} from "node:fs/promises";
import path from "node:path";

const [bundle, claw] = process.argv.slice(2);
if (!bundle || !claw) throw new Error("Usage: node check_staged_map_reader.mjs BUNDLE CLAW");
const viewer = path.resolve(claw, "src/kg_microbe_embeddings/viewer/viewer.js");
// The shipped .js is a browser ES module even on Node versions that default to CommonJS.
const moduleBytes = await readFile(viewer);
const {readIndex, readSet} = await import("data:text/javascript;base64," + moduleBytes.toString("base64"));
const index = JSON.parse(await readFile(path.join(bundle, "index.json"), "utf8"));
readIndex(index);
const root = new URL("https://example.org/PathwayMech/pages/");
for (const entry of index.sets) {
  const bytes = await readFile(path.resolve(bundle, entry.path));
  assert.equal(createHash("sha256").update(bytes).digest("hex"), entry.sha256);
  const asset = JSON.parse(bytes);
  const result = readSet(entry, asset, null, root);
  assert.equal(result.defaultView, entry.default_view);
  assert.deepEqual(result.bounds, asset.frame);
  assert.equal(result.yDown, false);
  for (const [view, rows] of [[asset.view_id, asset.points],
                              ...(asset.layers || []).map(layer => [layer.id, layer.points])]) {
    const {points, coverage} = result.views.get(view);
    assert.equal(points.length, rows.length);
    assert.equal(coverage.shown, points.length);
    for (const [i, point] of points.entries()) {
      const row = rows[i];
      assert.deepEqual([point.id, point.x, point.y, point.href],
                       [row.id, row.x, row.y, new URL(row.page, root).href]);
      assert.deepEqual(point.links, (row.links || []).map(link => ({
        label: link.label, href: new URL(link.page, root).href})));
    }
    console.log(entry.id, view, points.length, "points and all record destinations accepted");
  }
}
