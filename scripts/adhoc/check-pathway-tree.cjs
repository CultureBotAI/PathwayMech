// Verify the Pathway tree and its native record links (2026-12-15).
// Input: served Pages directory URL. Output: checked category, record and navigation status.
const assert = require("node:assert/strict");
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || "playwright");

async function main() {
  const base = new URL(process.argv[2]);
  if (!base.pathname.endsWith("/")) base.pathname += "/";
  const browser = await chromium.launch({channel: process.env.PLAYWRIGHT_CHANNEL || "chrome"});
  const page = await browser.newPage({viewport: {width: 320, height: 900}});
  const errors = [];
  const fits = () => page.evaluate(() => document.documentElement.scrollWidth <= innerWidth);
  page.on("pageerror", error => errors.push(error.message));
  page.on("response", response => { if (response.status() >= 400) errors.push(response.url()); });
  page.on("requestfailed", request => { if (request.failure()?.errorText !== "net::ERR_ABORTED") errors.push(request.url()); });
  try {
    await page.goto(new URL("index.html", base).href);
    const treeURL = new URL("pathway-tree.html", base);
    const entry = page.getByRole("link", {name: "Explore the pathway tree"});
    assert.equal(await entry.getAttribute("href"), "pathway-tree.html");
    await page.goto(new URL("browse.html", base).href);
    await Promise.all([page.waitForURL(treeURL.href), entry.click()]);
    const category = page.locator(".mt-chart-link").first();
    await category.waitFor();
    assert.ok(await fits());
    const {records} = await (await page.request.get(new URL("pathway_index.json", base).href)).json();
    const sources = records.map(row => row.id.indexOf(":") > 0 ? row.id.split(":")[0] : "Source unassigned");
    assert.equal(await page.locator(".mt-branch").count(), new Set(sources).size);

    await category.focus();
    await page.keyboard.press("Enter");
    const first = page.locator(".mt-record").first();
    await first.waitFor();
    assert.ok(await fits());
    const categoryURL = page.url();
    const id = await first.locator(".mt-id").textContent();
    assert.ok(id.trim());
    const row = records.find(record => record.id === id);
    assert.ok(row);
    await first.click();
    const full = page.getByRole("link", {name: "Open full record"});
    await full.waitFor();
    const destination = await full.getAttribute("href");
    assert.equal(destination, new URL(row.page, base).href);
    const deepLink = page.url();
    await Promise.all([page.waitForURL(destination), full.click()]);
    await page.getByRole("heading", {level: 1, name: row.label, exact: true}).waitFor();
    await page.goBack();
    await full.waitFor();
    assert.equal(await page.locator(".mt-primary-id").textContent(), id);
    await page.goBack();
    await first.waitFor();
    assert.equal(page.url(), categoryURL);
    await page.goto("about:blank");
    await page.goto(deepLink);
    await full.waitFor();
    await page.locator(".skip-link").focus();
    await page.keyboard.press("Enter");
    assert.equal(page.url(), deepLink);
    assert.ok(await page.locator("#main-content").evaluate(main => main === document.activeElement));
    assert.equal(await page.locator(".mt-primary-id").textContent(), id);
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    assert.deepEqual(errors, []);
    console.log("Verified Pathway tree, " + id + ", native record, history and direct link.");
  } finally { await browser.close(); }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
