const DEFAULTS = { enabled: true, idleMinutes: 5, mode: 'both', intervalSec: 12, jokeLanguage: 'en' };
const fields = ['enabled', 'mode', 'jokeLanguage', 'idleMinutes', 'intervalSec'];
const status = document.getElementById('status');

function clamp(value, min, max, fallback) {
  const n = Number(value);
  return Number.isFinite(n) ? Math.min(max, Math.max(min, n)) : fallback;
}

async function load() {
  const settings = await chrome.storage.sync.get(DEFAULTS);
  for (const id of fields) {
    const el = document.getElementById(id);
    if (el.type === 'checkbox') el.checked = settings[id];
    else el.value = settings[id];
  }
}

async function save() {
  const settings = {
    enabled: document.getElementById('enabled').checked,
    mode: document.getElementById('mode').value,
    jokeLanguage: document.getElementById('jokeLanguage').value,
    idleMinutes: clamp(document.getElementById('idleMinutes').value, 1, 120, DEFAULTS.idleMinutes),
    intervalSec: clamp(document.getElementById('intervalSec').value, 5, 120, DEFAULTS.intervalSec)
  };
  await chrome.storage.sync.set(settings);
  status.textContent = 'Saved';
  setTimeout(() => (status.textContent = ''), 1200);
}

for (const id of fields) {
  document.getElementById(id).addEventListener('change', save);
}

document.getElementById('preview').addEventListener('click', () => {
  chrome.runtime.sendMessage({ type: 'preview' });
  window.close();
});

load();
