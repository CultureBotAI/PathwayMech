// Connect a staged PathwayMech entry to the shared reader and its original native page.
const host = document.getElementById('map-host');
const archived = document.getElementById('native-map');
const modes = new Set(host.dataset.nativeModes.split(' ').filter(Boolean));

// Focus the landmark for an explicit skip action. A passive fragment on Back
// must leave focus available for the shared reader's originating record link.
document.querySelector('.skip-link').addEventListener('click', event => {
  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  const main = document.getElementById('main-content');
  main.tabIndex = -1;
  main.focus();
  main.addEventListener('blur', () => main.removeAttribute('tabindex'), {once: true});
});

function updateNativeLink() {
  archived.search = location.search;
  archived.hash = location.hash;
}

function unsupportedMode() {
  const value = new URL(location.href).searchParams.get('mode');
  return value && !modes.has(value) ? value : '';
}

updateNativeLink();
for (const event of ['pageshow', 'popstate', 'hashchange', 'claw-map-status', 'input', 'change', 'click']) {
  window.addEventListener(event, () => queueMicrotask(updateNativeLink));
}
// A browser may restore a document from its back/forward cache with a new address.
const unsupported = unsupportedMode();
window.addEventListener('popstate', event => {
  if (unsupportedMode() !== unsupported) {
    event.stopImmediatePropagation();
    location.reload();
  }
});

const theme = document.getElementById('theme-toggle');
function applyTheme(value) {
  document.documentElement.dataset.theme = value;
  theme.setAttribute('aria-pressed', String(value === 'dark'));
}
try {
  const value = localStorage.getItem('mech-theme');
  if (value === 'dark' || value === 'light') applyTheme(value);
} catch { /* The map and theme control work without local storage. */ }
theme.addEventListener('click', () => {
  const value = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  applyTheme(value);
  try { localStorage.setItem('mech-theme', value); } catch { /* Session-only theme. */ }
});

if (unsupported) {
  const note = document.createElement('p');
  note.setAttribute('role', 'status');
  note.textContent = 'This view is unavailable for the bookmarked projection mode.';
  const reset = document.createElement('a');
  const url = new URL(location.href);
  url.searchParams.delete('mode');
  reset.href = url.href;
  reset.textContent = 'Clear projection mode';
  host.replaceChildren(note, reset);
} else {
  try {
    const {mountViewer} = await import('./viewer.js');
    host.setAttribute('data-claw-map', '');
    mountViewer(host);
  } catch {
    host.setAttribute('role', 'status');
    host.textContent = 'The shared map could not be loaded. Open the native map above.';
  }
}
