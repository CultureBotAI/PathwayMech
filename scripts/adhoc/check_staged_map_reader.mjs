// Validate a staged PathwayMech bundle with the reader in CLAW #1449, 2026-12-12.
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
const release = JSON.parse(await readFile(path.join(path.dirname(viewer), "release.json"), "utf8"));
assert.equal(createHash("sha256").update(moduleBytes).digest("hex"), release.files["viewer.js"]);
const {readIndex, readSet} = await import("data:text/javascript;base64," + moduleBytes.toString("base64"));
const index = readIndex(JSON.parse(await readFile(path.join(bundle, "index.json"), "utf8")));
assert.deepEqual(index.sets.map(set => set.id), ["pathway-text", "protein-sequence"]);
assert.equal(index.default_set, "pathway-text");
const root = new URL("https://example.org/PathwayMech/pages/");
for (const entry of index.sets) {
  assert.equal(entry.path, entry.id + ".json");
  const bytes = await readFile(path.resolve(bundle, entry.path));
  assert.equal(createHash("sha256").update(bytes).digest("hex"), entry.sha256);
  const asset = JSON.parse(bytes);
  const result = readSet(entry, asset, null, root);
  const expectedViews = entry.id === "pathway-text" ? ["texts"] : ["proteins", "pathways"];
  assert.deepEqual([...result.views.keys()], expectedViews);
  assert.equal(result.defaultView, expectedViews.at(-1));
  assert.deepEqual(result.bounds, {xmin: 0, xmax: 1, ymin: 0, ymax: 1, y_direction: "up"});
  assert.equal(result.yDown, false);
  for (const [view, rows, expected] of [[asset.view_id, asset.points, entry.coverage],
                              ...(asset.layers || []).map(layer => [layer.id, layer.points, layer.coverage])]) {
    const {points, coverage} = result.views.get(view);
    assert.equal(points.length, rows.length);
    assert.deepEqual(coverage, expected);
    assert.equal(coverage.shown, points.length);
    if (view === "pathways") {
      assert.deepEqual(Object.keys(coverage).sort(), ["shown", "total"]);
    } else {
      const unknown = view === "proteins" ? ["embedded", "eligible", "total"] : ["embedded", "eligible"];
      for (const field of unknown) {
        assert.equal(coverage[field], null);
        assert.equal(typeof coverage.reasons[field], "string");
        assert.ok(coverage.reasons[field].trim());
      }
    }
    if (view !== "proteins") assert.ok(Number.isSafeInteger(coverage.total) && coverage.total >= coverage.shown);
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
