const DEFAULTS = { mode: 'both', intervalSec: 12, jokeLanguage: 'en' };
const FADE_MS = 800;
const EXIT_GRACE_MS = 1500;
const MOUSE_THRESHOLD_PX = 20;

const card = document.getElementById('card');
const tag = document.getElementById('tag');
const mainText = document.getElementById('main-text');
const subText = document.getElementById('sub-text');
const JOKES_BY_LANGUAGE = {
  en: JOKES,
  es: JOKES_ES,
  hi: JOKES_HI,
  kn: JOKES_KN,
  de: JOKES_DE
};

let pool = [];
let queue = [];
let revealTimer = null;

function buildPool(mode, jokeLanguage) {
  const jokeSource = JOKES_BY_LANGUAGE[jokeLanguage] || JOKES;
  const jokes = jokeSource.map((j) => ({ kind: 'joke', ...j }));
  const quotes = QUOTES.map((q) => ({ kind: 'quote', ...q }));
  if (mode === 'jokes') return jokes;
  if (mode === 'quotes') return quotes;
  return [...jokes, ...quotes];
}

function shuffle(arr) {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

function nextItem() {
  if (queue.length === 0) queue = shuffle([...pool]);
  return queue.pop();
}

function show(item, intervalMs) {
  card.classList.remove('show');
  subText.classList.remove('show');
  clearTimeout(revealTimer);

  setTimeout(() => {
    document.documentElement.style.setProperty('--hue', Math.floor(Math.random() * 360));
    card.className = item.kind;

    if (item.kind === 'joke') {
      tag.textContent = 'AI Joke';
      mainText.textContent = item.setup;
      subText.textContent = item.punchline;
      revealTimer = setTimeout(() => subText.classList.add('show'), intervalMs * 0.4);
    } else {
      tag.textContent = 'Quote';
      mainText.textContent = item.text;
      subText.textContent = '\u2014 ' + item.author;
      subText.classList.add('show');
    }

    card.classList.add('show');
  }, FADE_MS);
}

function updateClock() {
  const now = new Date();
  document.getElementById('time').textContent =
    now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  document.getElementById('date').textContent =
    now.toLocaleDateString([], { weekday: 'long', month: 'long', day: 'numeric' });
}

function createStars(count) {
  const container = document.getElementById('stars');
  for (let i = 0; i < count; i++) {
    const s = document.createElement('div');
    const size = Math.random() * 3 + 1;
    s.className = 'star';
    s.style.width = s.style.height = size + 'px';
    s.style.left = Math.random() * 100 + '%';
    s.style.top = Math.random() * 100 + '%';
    s.style.animationDuration = 4 + Math.random() * 8 + 's';
    s.style.animationDelay = Math.random() * 8 + 's';
    container.appendChild(s);
  }
}

function setupExit() {
  const start = Date.now();
  let origin = null;
  let exiting = false;

  const exit = () => {
    if (exiting || Date.now() - start < EXIT_GRACE_MS) return;
    exiting = true;
    chrome.runtime.sendMessage({ type: 'close' }).catch(() => window.close());
  };

  window.addEventListener('keydown', exit);
  window.addEventListener('mousedown', exit);
  window.addEventListener('wheel', exit);
  window.addEventListener('touchstart', exit);
  window.addEventListener('mousemove', (e) => {
    if (Date.now() - start < EXIT_GRACE_MS) return;
    if (!origin) {
      origin = { x: e.screenX, y: e.screenY };
      return;
    }
    if (Math.hypot(e.screenX - origin.x, e.screenY - origin.y) > MOUSE_THRESHOLD_PX) exit();
  });
}

async function init() {
  const { mode, intervalSec, jokeLanguage } = await chrome.storage.sync.get(DEFAULTS);
  const intervalMs = Math.max(5, intervalSec) * 1000;
  pool = buildPool(mode, jokeLanguage);

  createStars(60);
  updateClock();
  setInterval(updateClock, 1000);

  show(nextItem(), intervalMs);
  setInterval(() => show(nextItem(), intervalMs), intervalMs);

  setupExit();
}

init();
