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

let clearModeLink;
function updateLinks() {
  archived.search = location.search;
  archived.hash = location.hash;
  if (clearModeLink) {
    const url = new URL(location.href);
    url.searchParams.delete('mode');
    clearModeLink.href = url.href;
  }
}

function unsupportedMode() {
  if (!modes.size) return false;
  const defaultMode = host.dataset.nativeDefaultMode;
  const values = new URL(location.href).searchParams.getAll('mode')
    .map(value => value || defaultMode);
  return values.some(value => !modes.has(value)) || new Set(values).size > 1;
}

function syncAtActivation(link) {
  for (const event of ['focus', 'pointerdown', 'click', 'auxclick', 'contextmenu']) {
    link.addEventListener(event, updateLinks);
  }
}
syncAtActivation(archived);
updateLinks();
for (const event of ['claw-map-status', 'input', 'change', 'click']) {
  window.addEventListener(event, () => queueMicrotask(updateLinks));
}
window.addEventListener('hashchange', updateLinks);
const unsupported = unsupportedMode();
for (const type of ['pageshow', 'popstate']) {
  window.addEventListener(type, event => {
    updateLinks();
    if (unsupportedMode() !== unsupported) {
      event.stopImmediatePropagation();
      location.reload();
    }
  });
}

const theme = document.getElementById('theme-toggle');
const systemTheme = matchMedia('(prefers-color-scheme: dark)');
let preference;
function applyTheme() {
  const value = preference || (systemTheme.matches ? 'dark' : 'light');
  document.documentElement.dataset.theme = value;
  theme.setAttribute('aria-pressed', String(value === 'dark'));
}
try {
  const value = localStorage.getItem('mech-theme');
  if (value === 'dark' || value === 'light') preference = value;
} catch { /* The map and theme control work without local storage. */ }
applyTheme();
systemTheme.addEventListener('change', applyTheme);
window.addEventListener('storage', event => {
  if (event.key !== 'mech-theme' && event.key !== null) return;
  preference = ['light', 'dark'].includes(event.newValue) ? event.newValue : null;
  applyTheme();
});
theme.addEventListener('click', () => {
  preference = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  applyTheme();
  try { localStorage.setItem('mech-theme', preference); } catch { /* Session-only theme. */ }
});

if (unsupported) {
  const note = document.createElement('p');
  note.setAttribute('role', 'status');
  note.textContent = 'This view is unavailable for the bookmarked projection mode.';
  clearModeLink = document.createElement('a');
  clearModeLink.textContent = 'Clear projection mode';
  syncAtActivation(clearModeLink);
  updateLinks();
  host.replaceChildren(note, clearModeLink);
} else {
  try {
    const {mountViewer} = await import('./viewer.js');
    host.setAttribute('data-claw-map', '');
    await mountViewer(host);
  } catch {
    host.removeAttribute('data-claw-map');
    host.setAttribute('role', 'status');
    host.textContent = 'The shared map could not be loaded. Open the native map above.';
  }
}
