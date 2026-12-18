const DEFAULTS = { enabled: true, idleMinutes: 5, mode: 'both', intervalSec: 12 };

async function applyIdleInterval() {
  const { idleMinutes } = await chrome.storage.sync.get(DEFAULTS);
  // Chrome enforces a minimum of 15 seconds.
  chrome.idle.setDetectionInterval(Math.max(15, Math.round(idleMinutes * 60)));
}

async function openScreensaver() {
  const { saverWindowId } = await chrome.storage.session.get('saverWindowId');
  if (saverWindowId != null) {
    try {
      await chrome.windows.get(saverWindowId);
      return;
    } catch {
      // Window no longer exists; open a new one.
    }
  }
  const win = await chrome.windows.create({
    url: chrome.runtime.getURL('screensaver.html'),
    type: 'popup',
    state: 'fullscreen',
    focused: true
  });
  await chrome.storage.session.set({ saverWindowId: win.id });
}

applyIdleInterval();
chrome.runtime.onInstalled.addListener(applyIdleInterval);
chrome.runtime.onStartup.addListener(applyIdleInterval);

chrome.storage.onChanged.addListener((changes, area) => {
  if (area === 'sync' && changes.idleMinutes) applyIdleInterval();
});

chrome.idle.onStateChanged.addListener(async (state) => {
  if (state !== 'idle') return;
  const { enabled } = await chrome.storage.sync.get(DEFAULTS);
  if (enabled) openScreensaver();
});

chrome.windows.onRemoved.addListener(async (windowId) => {
  const { saverWindowId } = await chrome.storage.session.get('saverWindowId');
  if (windowId === saverWindowId) chrome.storage.session.remove('saverWindowId');
});

chrome.runtime.onMessage.addListener((msg, sender) => {
  if (msg?.type === 'preview') {
    openScreensaver();
  } else if (msg?.type === 'close' && sender.tab) {
    chrome.windows.remove(sender.tab.windowId);
  }
});
