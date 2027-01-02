const assert = require('node:assert/strict'), fs = require('node:fs'), vm = require('node:vm');
const localeLower = String.prototype.toLocaleLowerCase;
String.prototype.toLocaleLowerCase = function () { return localeLower.call(this, 'tr'); };
function element(text = '') { return {textContent: text, hidden: false, value: '', events: {},
  addEventListener(name, fn) { this.events[name] = fn; }, focus() { this.focused = true; }}; }
const rows = [element('CHEBI:42 Compound'), element('CHEBI:99 Other')];
rows[0].dataset = {search: rows[0].textContent,
  content: 'publications:present|protein-grounded:present|reaction-mechanisms:missing|gene-clusters:missing',
  grounding: 'protein-grounded|curated-edges'};
rows[1].dataset = {search: rows[1].textContent,
  content: 'publications:present|protein-grounded:unassessed|reaction-mechanisms:missing|gene-clusters:present',
  grounding: 'gene-clusters'};
const contentFilters = ['publications', 'protein-grounded', 'reaction-mechanisms', 'gene-clusters'].map(key => {
  const control = element();
  control.dataset = {contentFilter: key};
  return control;
});
const group = {querySelectorAll() { return rows; }, hidden: false};
const elements = Object.fromEntries(['pathway-query','pathway-status','pathway-empty','pathway-search','legacy-grounding'].map(id => [id, element()]));
// A native select clears its selection when restored to an unknown value.
const type = elements['pathway-type'] = element();
const choices = ['', 'biosynthesis', 'degradation'];
Object.defineProperty(type, 'value', {
  get() { return choices[this.selectedIndex] || ''; },
  set(value) { this.selectedIndex = choices.indexOf(value); }
});
rows[0].dataset.type = choices[1];
rows[1].dataset.type = choices[2];
const ready = [], lifecycle = {};
global.window = {location: new URL('https://pathway.test/browse.html'),
  addEventListener(name, fn) { lifecycle[name] = fn; }};
global.history = {replaceState(_state, _title, url) {
  window.location.href = url.href;
}};
global.document = {getElementById(id) { return elements[id]; },
  querySelectorAll(selector) {
    if (selector === 'select[data-content-filter]') return contentFilters;
    return selector === '.browse-group' ? [group] : rows;
  },
  addEventListener(name, fn) { assert.equal(name, 'DOMContentLoaded'); ready.push(fn); }};
vm.runInThisContext(fs.readFileSync(process.argv[2], 'utf8'));
ready.forEach(fn => fn());
const query = elements['pathway-query'], form = elements['pathway-search'];
query.value = 'chebi:42'; query.events.input();
assert.equal(rows[0].hidden, false, 'ASCII identifiers must match in every user locale');
assert.equal(rows[1].hidden, true);
query.value = '<script>alert(1)</script>'; query.events.input();
assert(rows.every(row => row.hidden)); assert.equal(elements['pathway-empty'].hidden, false);
form.events.reset({preventDefault() {}});
assert(rows.every(row => !row.hidden)); assert.equal(query.value, ''); assert.equal(query.focused, true);
window.location.search = '?q=chebi%3A42'; query.value = ''; lifecycle.pageshow();
assert.equal(query.value, 'chebi:42'); assert.equal(rows[1].hidden, true);
window.location.search = '?grounding=protein-grounded'; lifecycle.pageshow();
assert.equal(contentFilters[1].value, 'present');
assert.deepEqual(rows.map(row => row.hidden), [false, true]);
contentFilters[3].value = 'missing'; contentFilters[3].events.change();
assert.equal(new URL(window.location.href).searchParams.get('missing'), 'gene-clusters');
assert.equal(new URL(window.location.href).searchParams.get('has'), 'protein-grounded');
assert.equal(window.location.searchParams.get('grounding'), null);
contentFilters[0].value = 'missing'; contentFilters[0].events.change();
assert(rows.every(row => row.hidden)); assert.equal(elements['pathway-empty'].hidden, false);
form.events.reset({preventDefault() {}});
assert.equal(window.location.search, ''); assert(rows.every(row => !row.hidden));
contentFilters[1].value = 'missing'; contentFilters[1].events.change();
assert(rows.every(row => row.hidden), 'Unassessed must not satisfy absence');
contentFilters[1].value = 'unassessed'; contentFilters[1].events.change();
assert.deepEqual(rows.map(row => row.hidden), [true, false]);
assert.equal(new URL(window.location.href).searchParams.get('unassessed'), 'protein-grounded');
contentFilters[1].value = ''; lifecycle.pageshow();
assert.equal(contentFilters[1].value, 'unassessed');
assert.deepEqual(rows.map(row => row.hidden), [true, false]);
window.location.search = '?grounding=curated-edges'; lifecycle.pageshow();
assert.equal(elements['legacy-grounding'].hidden, false);
assert.deepEqual(rows.map(row => row.hidden), [false, true]);
contentFilters[0].value = 'present'; contentFilters[0].events.change();
assert.equal(window.location.searchParams.get('grounding'), 'curated-edges');
assert.deepEqual(rows.map(row => row.hidden), [false, true]);
form.events.reset({preventDefault() {}});
assert.equal(window.location.searchParams.get('grounding'), null);
lifecycle.pageshow();
assert(rows.every(row => !row.hidden));
assert.equal(elements['legacy-grounding'].hidden, true);
window.location.search = '?type=biosynthesis'; lifecycle.pageshow();
assert.deepEqual(rows.map(row => row.hidden), [false, true]);
window.location.search = '?type=100+mechanistic+edges'; lifecycle.pageshow();
assert.equal(type.selectedIndex, 0, 'An obsolete count must select All pathway classes');
assert(rows.every(row => !row.hidden));
console.log('Literal locale-independent search and reset passed');
