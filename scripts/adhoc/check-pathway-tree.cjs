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
    const theme = page.locator("#theme-toggle");
    await page.emulateMedia({colorScheme: "light"});
    await theme.press("Enter");
    assert.equal(await page.locator("html").getAttribute("data-theme"), "dark");
    await page.reload();
    await category.waitFor();
    assert.equal(await page.locator("html").getAttribute("data-theme"), "dark");
    await theme.click();
    assert.equal(await page.locator("html").getAttribute("data-theme"), "light");
    const {records} = await (await page.request.get(new URL("pathway_index.json", base).href)).json();
    assert.equal(new Set(records.map(row => row.id)).size, records.length);
    const sources = records.map(row => row.id.indexOf(":") > 0 ? row.id.split(":")[0] : "Source unassigned");
    assert.equal(await page.locator(".mt-branch").count(), new Set(sources).size);
    const expected = new Map();
    records.forEach((row, index) => {
      const key = JSON.stringify([sources[index], row.pathway_type || "No recorded pathway type"]);
      expected.set(key, (expected.get(key) || 0) + 1);
    });
    const actual = await page.locator(".mt-category").evaluateAll(links => links.map(link => {
      const params = new URLSearchParams(link.hash.slice(1));
      return [JSON.stringify([params.get("group"), params.get("category")]),
        Number(link.querySelector(".mt-count").textContent.replaceAll(",", ""))];
    }));
    assert.deepEqual(actual.sort(), [...expected].sort());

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
    await page.getByRole("heading", {level: 1, name: row.display_label ?? row.label, exact: true}).waitFor();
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
    const lookup = page.locator(".mt-lookup input");
    await lookup.fill("missing:unknown");
    await lookup.press("Enter");
    await page.getByText("This identifier has no local record.").waitFor();
    await page.locator(".mt-back").click();
    await full.waitFor();
    assert.equal(page.url(), deepLink);
    const other = records.find(record => record.id !== id);
    await lookup.fill(other.id);
    await lookup.press("Enter");
    await page.waitForURL(url => new URLSearchParams(url.hash.slice(1)).get("record") === other.id);
    await full.waitFor();
    assert.equal(await page.locator(".mt-primary-id").textContent(), other.id);
    assert.equal(await full.getAttribute("href"), new URL(other.page, base).href);
    assert.deepEqual(errors, []);
    // Force paging and a transient outage without changing the published data.
    const probe = await browser.newPage();
    const rows = Array.from({length: 51}, (_, n) => ({
      id: "Test:" + String(n).padStart(2, "0"), pathway_type: "Test", page: "index.html",
    }));
    rows[0].label = "Alpha-<i>D</i> synthesis";
    rows[0].display_label = "Alpha-D synthesis";
    await probe.route("**/pathway_index.json", route => route.fulfill({json: {records: rows}}));
    await probe.route("**/pathway_index.json", route => route.fulfill({status: 503}), {times: 1});
    await probe.goto(treeURL.href);
    await probe.getByRole("button", {name: "Retry"}).click();
    await probe.locator(".mt-chart-link").first().click();
    assert.equal(await probe.locator(".mt-record").first().textContent(),
      rows[0].display_label + rows[0].id);
    await probe.getByRole("link", {name: "Next", exact: true}).first().click();
    await probe.locator(".mt-id").filter({hasText: "Test:50"}).waitFor();
    assert.equal(await probe.locator(".mt-record").count(), 1);
    await probe.close();
    console.log("Verified Pathway tree, " + id + ", native record, history and direct link.");
  } finally { await browser.close(); }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
