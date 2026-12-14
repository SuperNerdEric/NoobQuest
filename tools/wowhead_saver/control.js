// Wowhead Bulk Saver: control page logic.
// Drives one reusable "worker" tab in your normal Chrome profile: load page -> click "All eras"
// -> snapshot the live DOM -> save as HTML. Throttled to at most one page per N seconds.

const $ = (id) => document.getElementById(id);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
// Every call into the Wowhead tab gets a time limit. In Firefox, if the page reloads while a
// script is running in it (e.g. Wowhead swaps in a human check), the call can hang forever.
function withTimeout(promise, ms, what) {
  let timer;
  return Promise.race([
    promise,
    new Promise((_, reject) => { timer = setTimeout(() => reject(new Error(`${what} timed out after ${Math.round(ms / 1000)}s`)), ms); }),
  ]).finally(() => clearTimeout(timer));
}

let running = false;
let dirHandle = null;   // FileSystemDirectoryHandle when a folder is chosen
let workerTabId = null;
const cssCache = new Map(); // stylesheet URL -> CSS text (same sheets on every page, fetch once)

// ---------- UI helpers ----------
function log(msg, cls = "") {
  const line = document.createElement("div");
  if (cls) line.className = cls;
  line.textContent = `[${new Date().toLocaleTimeString()}] ${msg}`;
  $("log").appendChild(line);
  $("log").scrollTop = $("log").scrollHeight;
}
function status(msg) { $("status").textContent = msg; }

// The quest and mob lists are built in (quests.js / mobs.js, generated from QuestieDB Forever).
// Quests open at "#comments" so Wowhead opens the Comments tab itself; mobs open at "#drops".
const kind = () => ($("kindNpc").checked ? "npc" : "quest");
function linksFor(k) {
  return k === "npc"
    ? MOBS.map(([id]) => `https://www.wowhead.com/forever/npc=${id}#drops`)
    : QUESTS.map(([id]) => `https://www.wowhead.com/forever/quest=${id}#comments`);
}
function updateCount() {
  $("linkCount").textContent = kind() === "npc"
    ? `${MOBS.length} NPCs built in, mobs first (saved as npc-<id>.html).`
    : `${QUESTS.length} quests built in (saved as quest-<id>.html).`;
}

function fileNameFor(url) {
  const m = url.match(/[/?&](quest|npc|item|object|spell|zone|achievement|faction|itemset)=(\d+)/i);
  if (m) return `${m[1].toLowerCase()}-${m[2]}.html`;
  return url.replace(/^https?:\/\//, "").replace(/[^a-z0-9._-]+/gi, "_").slice(0, 150) + ".html";
}

// ---------- persist the chosen folder across sessions (IndexedDB) ----------
function idb() {
  return new Promise((res, rej) => {
    const r = indexedDB.open("wowhead-saver", 1);
    r.onupgradeneeded = () => r.result.createObjectStore("kv");
    r.onsuccess = () => res(r.result);
    r.onerror = () => rej(r.error);
  });
}
async function kvSet(k, v) {
  const db = await idb();
  return new Promise((res, rej) => {
    const tx = db.transaction("kv", "readwrite");
    tx.objectStore("kv").put(v, k);
    tx.oncomplete = res; tx.onerror = () => rej(tx.error);
  });
}
async function kvGet(k) {
  const db = await idb();
  return new Promise((res, rej) => {
    const r = db.transaction("kv").objectStore("kv").get(k);
    r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error);
  });
}
function showDir() {
  $("dirName").textContent = dirHandle
    ? `Saving to folder: ${dirHandle.name}`
    : "";
  if (!dirHandle) {
    $("dirName").append("No folder chosen: files go to Downloads/");
    $("dirName").append($("dlSub") || Object.assign(document.createElement("input"), { id: "dlSub", value: "wowhead_pages", size: 16 }));
  }
}

// ---------- worker tab ----------
async function ensureWorkerTab() {
  if (workerTabId !== null) {
    try { await chrome.tabs.get(workerTabId); return workerTabId; } catch { workerTabId = null; }
  }
  const tab = await chrome.tabs.create({ url: "about:blank", active: $("foreground").checked });
  workerTabId = tab.id;
  return workerTabId;
}

// If the tab is already on this quest, changing only the "#comments" part would not reload it,
// so step through about:blank first.
async function navigateAndWait(tabId, url, timeoutMs) {
  const strip = (u) => (u || "").replace(/#.*$/, "").replace(/((?:quest|npc)=\d+)\/[^?#]*/, "$1");
  const cur = await chrome.tabs.get(tabId).catch(() => null);
  if (cur && strip(cur.url) === strip(url)) {
    await withTimeout(chrome.tabs.update(tabId, { url: "about:blank" }), 10000, "clearing the tab");
    await sleep(300);
  }
  return navigateAndWaitRaw(tabId, url, timeoutMs);
}
function navigateAndWaitRaw(tabId, url, timeoutMs) {
  return new Promise((resolve, reject) => {
    let done = false;
    const finish = (err) => {
      if (done) return;
      done = true;
      chrome.tabs.onUpdated.removeListener(onUpd);
      clearTimeout(timer);
      err ? reject(err) : resolve();
    };
    const onUpd = (id, info, tab) => {
      if (id === tabId && info.status === "complete" && tab.url && !tab.url.startsWith("about:")) finish();
    };
    const timer = setTimeout(() => finish(new Error("page load timed out")), timeoutMs);
    chrome.tabs.onUpdated.addListener(onUpd);
    const props = { url };
    if ($("foreground").checked) props.active = true;
    chrome.tabs.update(tabId, props).catch((e) => finish(e));
  });
}

// ---------- runs INSIDE the Wowhead page ----------
async function captureInPage(settleMs, disableScripts, pageKind) {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const title = document.title || "";
  // Bot checks: Wowhead's Amazon WAF captcha ("Let's confirm you are human"), plus Cloudflare-style ones.
  const isBotCheck = () =>
    /confirm you are human|verify you are human|are you a robot|just a moment|attention required|captcha/i.test(document.title || "") ||
    !!document.querySelector('#captcha-container, .amzn-captcha-root, #amzn-captcha-verify-button, ' +
      '#challenge-form, #cf-challenge-running, .cf-turnstile, iframe[src*="captcha"], iframe[src*="challenges.cloudflare"]');
  if (isBotCheck()) return { challenge: true, title };

  // Mob pages: loot tables (Drops, Pickpocketing, Skinning, ...) show 50 rows a page. Open each
  // loot tab and walk every page, keeping copies of the rows. Paging is client-side (no page loads).
  // The rows are put back together at the end, after all tab clicks, so nothing re-renders them.
  const LOOT_TAB = /^(drops|pickpocketing|skinning|mining|herbalism|gathering|engineering|salvag\w*|fishing|disenchant\w*)$/;
  const tabKey = (t) => (t.dataset.href || "").replace(/^#/, "").replace(/;.*$/, "");
  const loot = [];
  let lootTabs = [];
  if (pageKind === "npc") {
    // Wait up to ~8s for the tab bar (the Comments tab is always there once it has rendered).
    for (let i = 0; i < 32; i++) {
      lootTabs = [...document.querySelectorAll('[role="tab"][data-href]')].filter((t) => LOOT_TAB.test(tabKey(t)));
      if (lootTabs.length || document.querySelector('[role="tab"][data-href="#comments"]')) break;
      await sleep(250);
    }
    for (const t of lootTabs) {
      const id = tabKey(t);
      const label = (t.textContent || "").match(/\(([\d,]+)\)/);
      const entry = { id, expected: label ? Number(label[1].replace(/,/g, "")) : null, rows: 0, pages: 0, collected: null };
      loot.push(entry);
      if (t.getAttribute("aria-selected") !== "true") t.click();
      const root = () => document.getElementById(`tab-${id}`);
      const body = () => root() && root().querySelector("table tbody");
      for (let i = 0; i < 50 && !(body() && body().children.length); i++) await sleep(100);
      if (!body()) continue;
      const navLink = (re) => [...root().querySelectorAll(".listview-nav a.listview-nav-link")]
        .find((a) => re.test(a.textContent.trim()) && a.dataset.visible !== "false" && a.offsetParent !== null);
      const sig = () => body().firstElementChild && body().firstElementChild.textContent;
      const turn = async (a) => {
        const before = sig();
        a.click();
        for (let i = 0; i < 50 && sig() === before; i++) await sleep(100);
        return sig() !== before;
      };
      const first = navLink(/first/i); // should already be on page 1; make sure
      if (first) await turn(first);
      const total = (root().querySelector(".listview-nav span")?.textContent || "").match(/of\s+([\d,]+)/);
      if (total) entry.expected = Number(total[1].replace(/,/g, ""));
      entry.collected = [...body().children].map((c) => c.cloneNode(true));
      entry.pages = 1;
      for (let guard = 0; guard < 200; guard++) {
        const nx = navLink(/^next/i);
        if (!nx || !(await turn(nx))) break;
        entry.pages++;
        entry.collected.push(...[...body().children].map((c) => c.cloneNode(true)));
      }
      entry.rows = entry.collected.length;
    }
  }

  // Wait up to ~8s for the comment scope toggle to render. On some pages another tab
  // ("See also", or none) is open by default and the toggle only appears once the
  // Comments tab is opened, so open it.
  const findBtn = () =>
    document.querySelector('.comment-source-scopes button[data-switcher-id="all"]') ||
    [...document.querySelectorAll("button")].find((b) => /^\s*all eras\b/i.test(b.textContent || ""));
  let btn = null;
  let openedCommentsTab = false;
  for (let i = 0; i < 32 && !btn; i++) {
    btn = findBtn();
    if (btn) break;
    const tab = document.querySelector('button.ugc-tab-comments, [role="tab"][data-href="#comments"]');
    if (tab && tab.getAttribute("aria-selected") !== "true") { tab.click(); openedCommentsTab = true; }
    if (!tab && i >= 12) break; // no Comments tab at all after 3s
    await sleep(250);
  }

  let allEras = "not-found";
  let expected = null;
  if (btn) {
    if (btn.dataset.active === "true" || btn.getAttribute("aria-pressed") === "true") {
      allEras = "already-active";
    } else {
      btn.click();
      allEras = "clicked";
    }
    await sleep(settleMs);
    if (btn.dataset.active && btn.dataset.active !== "true") allEras = "click-did-not-stick";
    const m = (btn.getAttribute("aria-label") || btn.textContent || "").match(/\((\d+)\)/);
    if (m) expected = Number(m[1]);
  }

  // Comments are paged 40 at a time ("Next ›"). Walk every page and put all of them on page one.
  let commentCount = 0;
  let pages = 0;
  const root = (btn && btn.closest("#tab-comments")) || document.querySelector("#tab-comments");
  const list = () => root && root.querySelector(".listview-mode-div");
  if (btn && list()) {
    // Wait (up to settleMs more) for the first page of comments if the count says there are some.
    for (let i = 0; i < 20 && expected && !list().querySelector(".comment-wrapper"); i++) await sleep(settleMs / 20);
    const nextLink = () => [...root.querySelectorAll(".listview-nav a.listview-nav-link")]
      .find((a) => /^next/i.test(a.textContent.trim()) && a.dataset.visible !== "false" && a.offsetParent !== null);
    const collected = [...list().children].map((c) => c.cloneNode(true));
    pages = 1;
    for (let guard = 0; guard < 100; guard++) {
      const nx = nextLink();
      if (!nx) break;
      const sig = list().firstElementChild && list().firstElementChild.textContent;
      nx.click();
      for (let i = 0; i < 50 && list().firstElementChild && list().firstElementChild.textContent === sig; i++) await sleep(100);
      if (!list().firstElementChild || list().firstElementChild.textContent === sig) break; // page did not change
      pages++;
      collected.push(...[...list().children].map((c) => c.cloneNode(true)));
    }
    if (pages > 1) {
      list().replaceChildren(...collected);
      root.querySelectorAll(".listview-nav").forEach((nav) => {
        nav.querySelectorAll("a.listview-nav-link").forEach((a) => { a.style.display = "none"; });
        const span = nav.querySelector("span");
        if (span) span.textContent = `All ${collected.length} comments (${pages} pages merged)`;
      });
    }
    commentCount = list().querySelectorAll(":scope > .comment-wrapper").length;
  }
  if (expected === 0) allEras = allEras === "click-did-not-stick" ? allEras : "no-comments";
  if (!btn && !document.querySelector('button.ugc-tab-comments, [role="tab"][data-href="#comments"]')) allEras = "no-comments-tab";

  // The check can also appear while we waited above; never save it.
  if (isBotCheck()) return { challenge: true, title: document.title };

  // Mob pages: open the first loot tab (Drops) again so the saved file shows it, then put each
  // loot table's rows from every page into one table.
  if (lootTabs.length) {
    lootTabs[0].click();
    await sleep(300);
    for (const e of loot) {
      const root = document.getElementById(`tab-${e.id}`);
      const body = root && root.querySelector("table tbody");
      if (!body || !e.collected) continue;
      if (e.pages > 1) {
        body.replaceChildren(...e.collected);
        root.querySelectorAll(".listview-nav").forEach((nav) => {
          nav.querySelectorAll("a.listview-nav-link").forEach((a) => { a.style.display = "none"; });
          const span = nav.querySelector("span");
          if (span) span.textContent = `All ${e.collected.length} (${e.pages} pages merged)`;
        });
      }
      e.rows = body.children.length;
      e.collected = null; // DOM nodes can't be sent back to the control page
    }
  }
  const lootShort = loot.some((e) => e.expected != null && e.rows < e.expected);
  const lootTag = pageKind === "npc"
    ? ` | loot:${loot.length ? loot.map((e) => `${e.id}=${e.rows}/${e.expected ?? "?"}`).join(",") : "none"}`
    : "";

  // Snapshot the live DOM (what you see), like Save Page WE.
  const clone = document.documentElement.cloneNode(true);
  // Live form state is not reflected in attributes; copy it over.
  const liveInputs = document.querySelectorAll("input, textarea, select");
  const cloneInputs = clone.querySelectorAll("input, textarea, select");
  liveInputs.forEach((el, i) => {
    const c = cloneInputs[i];
    if (!c) return;
    if (el.type === "checkbox" || el.type === "radio") el.checked ? c.setAttribute("checked", "") : c.removeAttribute("checked");
    else if (el.tagName === "TEXTAREA") c.textContent = el.value;
    else if (el.tagName === "SELECT") [...c.options].forEach((o, j) => el.options[j]?.selected ? o.setAttribute("selected", "") : o.removeAttribute("selected"));
    else c.setAttribute("value", el.value);
  });

  // Make every link/image resolve against the original site when opened from disk.
  const head = clone.querySelector("head") || clone.insertBefore(document.createElement("head"), clone.firstChild);
  clone.querySelectorAll("base").forEach((b) => b.remove());
  const base = document.createElement("base");
  base.href = location.href;
  head.insertBefore(base, head.firstChild);
  clone.querySelectorAll("link[href]").forEach((l) => l.setAttribute("href", new URL(l.getAttribute("href"), location.href).href));
  // Lazy images: promote data-src so they show offline.
  clone.querySelectorAll("img[data-src]").forEach((img) => { if (!img.getAttribute("src")) img.setAttribute("src", img.getAttribute("data-src")); });

  if (disableScripts) {
    // Keep the script text (Wowhead embeds useful data in it) but stop it from running when reopened.
    clone.querySelectorAll("script").forEach((s) => {
      if (!/json/i.test(s.type || "")) s.type = "text/x-saved-disabled";
    });
  }

  const meta = document.createElement("meta");
  meta.name = "saved-from";
  meta.content = `${location.href} | ${new Date().toISOString()} | all-eras:${allEras} | comments:${commentCount}/${expected ?? "?"}${lootTag}`;
  head.appendChild(meta);

  const doctype = document.doctype ? `<!DOCTYPE ${document.doctype.name}>` : "<!DOCTYPE html>";
  return { html: `${doctype}\n${clone.outerHTML}`, title, url: location.href, allEras, commentCount, expected, pages, openedCommentsTab, loot, lootShort };
}

// Runs INSIDE the page while paused: is the bot check still showing?
function botCheckStateInPage() {
  const check =
    /confirm you are human|verify you are human|are you a robot|just a moment|attention required|captcha/i.test(document.title || "") ||
    !!document.querySelector('#captcha-container, .amzn-captcha-root, #amzn-captcha-verify-button, ' +
      '#challenge-form, #cf-challenge-running, .cf-turnstile, iframe[src*="captcha"], iframe[src*="challenges.cloudflare"]');
  return { check, ready: document.readyState === "complete", url: location.href };
}

// ---------- pause on a bot check until you solve it ----------
function randomBetween(min, max) { return min + Math.random() * (max - min); }
// Sleep, but wake early if Stop is pressed.
async function sleepWhileRunning(ms) {
  const end = Date.now() + ms;
  while (running && Date.now() < end) await sleep(Math.min(500, end - Date.now()));
}
function readRange(minId, maxId, floor, scale) {
  let a = Math.max(floor, Number($(minId).value) || floor);
  let b = Math.max(floor, Number($(maxId).value) || a);
  if (b < a) [a, b] = [b, a];
  return { min: a * scale, max: b * scale };
}

let audioCtx = null;
function beep() {
  try {
    audioCtx = audioCtx || new AudioContext();
    const o = audioCtx.createOscillator(), g = audioCtx.createGain();
    o.frequency.value = 880; g.gain.value = 0.15;
    o.connect(g).connect(audioCtx.destination);
    o.start(); o.stop(audioCtx.currentTime + 0.25);
  } catch { /* sound is optional */ }
}

async function waitForHuman(tabId, url, title) {
  const ownTab = await chrome.tabs.getCurrent();
  log(`PAUSED: bot check ("${title}") on ${url}. Solve it in the Wowhead tab; the run continues by itself.`, "err");
  status("⚠ Paused: solve the human check in the Wowhead tab.");
  const oldTitle = document.title;
  document.title = "⚠ Solve the check – Wowhead Bulk Saver";
  beep();
  try {
    const tab = await chrome.tabs.update(tabId, { active: true });
    await chrome.windows.update(tab.windowId, { focused: true });
  } catch { /* tab may have been closed; ensureWorkerTab recreates it */ }

  let clearSince = 0;
  for (let n = 0; running; n++) {
    await sleep(2000);
    if (n > 0 && n % 30 === 0) beep(); // remind once a minute
    let state = null;
    try {
      [{ result: state }] = await withTimeout(
        chrome.scripting.executeScript({ target: { tabId }, func: botCheckStateInPage }), 10000, "checking the page");
    } catch {
      state = null; // page is mid-navigation, or the tab was closed
      try { await chrome.tabs.get(tabId); } catch { break; } // closed: a fresh tab is opened for the retry
    }
    if (state && !state.check && state.ready && /wowhead\.com/i.test(state.url)) {
      // Must stay clear for two checks in a row (the captcha reloads the page when solved).
      if (clearSince && Date.now() - clearSince >= 2000) break;
      clearSince = clearSince || Date.now();
    } else {
      clearSince = 0;
    }
  }
  document.title = oldTitle;
  if (!running) return;
  log("Check cleared. Continuing.", "ok");
  status("Continuing…");
  if (!$("foreground").checked && ownTab) chrome.tabs.update(ownTab.id, { active: true }).catch(() => {});
}

// ---------- optional: inline <link rel=stylesheet> (done here, where host permissions skip CORS) ----------
function absolutizeCssUrls(css, sheetUrl) {
  return css.replace(/url\(\s*(['"]?)([^'")]+)\1\s*\)/g, (m, q, u) => {
    if (/^(data:|https?:|#)/i.test(u)) return m;
    try { return `url("${new URL(u, sheetUrl).href}")`; } catch { return m; }
  }).replace(/@import\s+(['"])([^'"]+)\1/g, (m, q, u) => {
    try { return `@import "${new URL(u, sheetUrl).href}"`; } catch { return m; }
  });
}
async function inlineStylesheets(html) {
  const doc = new DOMParser().parseFromString(html, "text/html");
  for (const link of doc.querySelectorAll('link[rel~="stylesheet"][href]')) {
    const href = link.getAttribute("href");
    try {
      if (!cssCache.has(href)) {
        const r = await fetch(href, { credentials: "omit", signal: AbortSignal.timeout(20000) });
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        cssCache.set(href, absolutizeCssUrls(await r.text(), href));
      }
      const style = doc.createElement("style");
      style.setAttribute("data-saved-from", href);
      if (link.media) style.media = link.media;
      style.textContent = cssCache.get(href);
      link.replaceWith(style);
    } catch (e) {
      cssCache.set(href, null);
      // leave the <link> in place (absolute URL still works online)
    }
  }
  const dt = html.match(/^<!DOCTYPE[^>]*>/i)?.[0] || "<!DOCTYPE html>";
  return `${dt}\n${doc.documentElement.outerHTML}`;
}

// ---------- what is already saved ----------
// Files whose capture missed the "All eras" toggle are redone; everything else is skipped.
// "old-format" = saved by v1.0, which only kept the first 40 comments.
// "no-comments-tab" is retried too: every real quest page has one, and v1.3 gave that status to bot-check pages.
// "loot-short" = a mob page whose loot tables came out with fewer rows than Wowhead's count.
const BAD_STATUSES = new Set(["not-found", "click-did-not-stick", "old-format", "bot-check", "no-comments-tab", "loot-short"]);
let scannedFiles = null; // FileList from the "already saved" folder picker (works in Firefox too)

function statusFromHtml(text) {
  if (/<title>[^<]*(confirm you are human|verify you are human)|amzn-captcha-root/i.test(text)) return "bot-check";
  const m = text.match(/<meta name="saved-from" content="([^"]*)"/i);
  if (!m) return "unknown";
  const st = m[1].match(/all-eras:([a-z-]+)/i);
  if (!/\| comments:/.test(m[1])) return "old-format";
  const loot = m[1].match(/\| loot:([^|]*)/);
  if (loot && [...loot[1].matchAll(/=(\d+)\/(\d+)/g)].some(([, got, want]) => Number(got) < Number(want))) return "loot-short";
  return st ? st[1] : "unknown";
}
function dlSubfolder() {
  return ($("dlSub")?.value || "").trim().replace(/[\\:*?"<>|]+/g, "_").replace(/^\/+|\/+$/g, "");
}

// Returns Map(fileName -> status). Sources, best first: the chosen output folder (Chrome),
// the folder picked under "Already saved", then this browser's download history.
async function buildSavedIndex() {
  const index = new Map();
  if (dirHandle) {
    for await (const entry of dirHandle.values()) {
      if (entry.kind !== "file" || !entry.name.endsWith(".html")) continue;
      index.set(entry.name, statusFromHtml(await (await entry.getFile()).text()));
    }
    return { index, source: `folder ${dirHandle.name}` };
  }
  if (scannedFiles && scannedFiles.length) {
    for (const f of scannedFiles) {
      if (!f.name.endsWith(".html")) continue;
      index.set(f.name, statusFromHtml(await f.text()));
    }
    return { index, source: "the scanned folder" };
  }
  const sub = dlSubfolder().replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const items = await chrome.downloads.search({
    filenameRegex: sub ? `[\\\\/]${sub}[\\\\/][^\\\\/]+\\.html$` : `[\\\\/][^\\\\/]+\\.html$`,
    state: "complete",
    exists: true,
  });
  const { savedStatus = {} } = await chrome.storage.local.get("savedStatus");
  for (const it of items) {
    const name = it.filename.split(/[\\/]/).pop();
    index.set(name, savedStatus[name] || "unknown");
  }
  return { index, source: "download history" };
}
async function save(name, html, captureStatus) {
  if (dirHandle) {
    const fh = await dirHandle.getFileHandle(name, { create: true });
    const w = await fh.createWritable();
    await w.write(new Blob([html], { type: "text/html" }));
    await w.close();
    return `${dirHandle.name}/${name}`;
  }
  const sub = dlSubfolder();
  const blobUrl = URL.createObjectURL(new Blob([html], { type: "text/html" }));
  try {
    await chrome.downloads.download({ url: blobUrl, filename: sub ? `${sub}/${name}` : name, conflictAction: "overwrite", saveAs: false });
  } finally {
    setTimeout(() => URL.revokeObjectURL(blobUrl), 60000);
  }
  const { savedStatus = {} } = await chrome.storage.local.get("savedStatus");
  savedStatus[name] = captureStatus;
  await chrome.storage.local.set({ savedStatus });
  return `Downloads/${sub ? sub + "/" : ""}${name}`;
}

// ---------- main loop ----------
async function run() {
  const pageKind = kind();
  const links = linksFor(pageKind);
  if (!links.length) { log("No links to process.", "warn"); return; }
  log(`Saving ${pageKind === "npc" ? "mob" : "quest"} pages: ${links.length} in the list.`);

  if (dirHandle) {
    const perm = await dirHandle.requestPermission({ mode: "readwrite" });
    if (perm !== "granted") { log("Folder write permission was not granted.", "err"); return; }
  }

  running = true;
  $("start").disabled = true; $("stop").disabled = false;
  $("kindQuest").disabled = $("kindNpc").disabled = true;
  $("progress").max = links.length; $("progress").value = 0;

  const throttle = readRange("throttleMin", "throttleMax", 1, 1000); // seconds -> ms, floor 1s
  const settle = readRange("settleMin", "settleMax", 0, 1);          // ms
  log(`Waits: ${throttle.min / 1000}-${throttle.max / 1000}s between pages, ${settle.min}-${settle.max}ms after "All eras".`);
  const loadTimeoutMs = Math.max(5, Number($("loadTimeout").value) || 30) * 1000;
  const stats = { saved: 0, skipped: 0, redone: 0, failed: 0, noToggle: 0, short: 0, lootShort: 0, checks: 0 };
  const failures = [];
  let lastStart = 0;

  // Pacing. Bot checks come from how many pages load per minute, so besides the random gap:
  //  - take a random break every so many pages,
  //  - after each human check, stretch all waits 1.5x (max 4x), easing back after 30 clean pages.
  const breakEvery = readRange("breakEveryMin", "breakEveryMax", 1, 1);
  const breakLen = readRange("breakMin", "breakMax", 0, 1000);
  let pagesUntilBreak = Math.round(randomBetween(breakEvery.min, breakEvery.max));
  let slow = 1;
  let cleanPages = 0;
  log(`Breaks: every ${breakEvery.min}-${breakEvery.max} pages for ${breakLen.min / 1000}-${breakLen.max / 1000}s.`);

  let saved = new Map();
  if ($("skipExisting").checked) {
    status("Checking which pages are already saved…");
    try {
      const { index, source } = await buildSavedIndex();
      saved = index;
      const bad = [...index.values()].filter((s) => BAD_STATUSES.has(s)).length;
      log(`Found ${index.size} saved page(s) in ${source}` + (bad ? `; ${bad} missed "All eras" and will be redone.` : "."));
    } catch (e) {
      log(`Could not check saved pages (${e.message}); nothing will be skipped.`, "warn");
    }
  }

  for (let i = 0; i < links.length && running; i++) {
    const url = links[i];
    const name = fileNameFor(url);
    $("progress").value = i;
    status(`${i + 1}/${links.length}: ${url}`);

    if (saved.has(name)) {
      if (!BAD_STATUSES.has(saved.get(name))) { stats.skipped++; continue; }
      stats.redone++;
    }

    let attempt = 0;
    while (running) {
      attempt++;
      // Throttle: a random gap (from the min-max range, never under 1s) between page loads.
      if (pagesUntilBreak <= 0 && breakLen.max > 0) {
        const ms = randomBetween(breakLen.min, breakLen.max) * slow;
        status(`Taking a ${Math.round(ms / 1000)}s break…`);
        log(`Break: ${Math.round(ms / 1000)}s.`);
        await sleepWhileRunning(ms);
        pagesUntilBreak = Math.round(randomBetween(breakEvery.min, breakEvery.max));
        status(`${i + 1}/${links.length}: ${url}`);
      }
      const wait = lastStart + randomBetween(throttle.min, throttle.max) * slow - Date.now();
      if (wait > 0) await sleepWhileRunning(wait);
      if (!running) break;
      lastStart = Date.now();

      try {
        const tabId = await ensureWorkerTab();
        status(`${i + 1}/${links.length}: loading ${url}`);
        await navigateAndWait(tabId, url, loadTimeoutMs);
        status(`${i + 1}/${links.length}: capturing ${url}`);
        const [{ result }] = await withTimeout(chrome.scripting.executeScript({
          target: { tabId },
          func: captureInPage,
          args: [Math.round(randomBetween(settle.min, settle.max)), $("stripScripts").checked, pageKind],
        }), 90000, "capturing the page");
        if (!result) throw new Error("capture returned nothing");

        if (result.challenge) {
          // Never save a check page: pause until you solve it, then load this quest again.
          attempt--;
          stats.checks++;
          cleanPages = 0;
          slow = Math.min(4, slow * 1.5);
          await waitForHuman(tabId, url, result.title);
          log(`Slowing down: waits are now ${slow.toFixed(2)}x.`, "warn");
          await sleepWhileRunning(randomBetween(20000, 40000)); // short rest before loading again
          continue;
        }

        let html = result.html;
        if ($("inlineCss").checked) html = await inlineStylesheets(html);
        const captureStatus = result.lootShort ? "loot-short" : result.allEras;
        const where = await save(name, html, captureStatus);
        saved.set(name, captureStatus);
        stats.saved++;
        pagesUntilBreak--;
        if (slow > 1 && ++cleanPages >= 30) {
          cleanPages = 0;
          slow = Math.max(1, slow / 1.25);
          log(`No checks for a while: waits back to ${slow.toFixed(2)}x.`);
        }
        const bad = BAD_STATUSES.has(result.allEras);
        if (bad) stats.noToggle++;
        const missing = result.expected != null && result.commentCount < result.expected;
        if (missing) stats.short++;
        if (result.lootShort) stats.lootShort++;
        const counts = result.expected != null ? `, ${result.commentCount}/${result.expected} comments` +
          (result.pages > 1 ? ` from ${result.pages} pages` : "") : "";
        const loot = pageKind !== "npc" ? "" : result.loot.length
          ? "; loot " + result.loot.map((e) => `${e.id} ${e.rows}/${e.expected ?? "?"}` + (e.pages > 1 ? ` from ${e.pages} pages` : "")).join(", ")
          : "; no loot tabs";
        log(`Saved ${where}  (All eras: ${result.allEras}${counts}${result.openedCommentsTab && pageKind !== "npc" ? ", opened Comments tab" : ""}${loot})`,
          bad || missing || result.lootShort ? "warn" : "ok");
        break;
      } catch (e) {
        if (attempt < 3) {
          log(`Error on ${url}: ${e.message}. Retrying (${attempt}/3)…`, "warn");
          continue;
        }
        stats.failed++;
        failures.push(url);
        log(`FAILED ${url}: ${e.message}`, "err");
        break;
      }
    }
  }

  $("progress").value = running ? links.length : $("progress").value;
  const summary = `${running ? "Done" : "Stopped"}. Saved ${stats.saved} (${stats.redone} redone), skipped ${stats.skipped} already saved, failed ${stats.failed}` +
    (stats.noToggle ? `, ${stats.noToggle} still missed "All eras" (re-run to retry them)` : "") +
    (stats.short ? `, ${stats.short} saved fewer comments than Wowhead's count` : "") +
    (stats.lootShort ? `, ${stats.lootShort} saved fewer loot rows than Wowhead's count (re-run to retry them)` : "") +
    (stats.checks ? `, paused for ${stats.checks} human check(s)` : "") + ".";
  status(summary);
  log(summary, stats.failed ? "warn" : "ok");
  if (failures.length) log("Failed URLs (press Start again to retry them; saved pages are skipped):\n" + failures.join("\n"), "err");

  running = false;
  $("start").disabled = false; $("stop").disabled = true;
  $("kindQuest").disabled = $("kindNpc").disabled = false;
}

// ---------- wiring ----------
$("scanDir").addEventListener("change", (e) => {
  scannedFiles = e.target.files;
  const n = [...scannedFiles].filter((f) => f.name.endsWith(".html")).length;
  $("scanInfo").textContent = `${n} saved page(s) found; they are checked when you press Start.`;
});

$("pickDir").addEventListener("click", async () => {
  try {
    dirHandle = await window.showDirectoryPicker({ id: "wowhead-pages", mode: "readwrite" });
    await kvSet("dir", dirHandle);
    showDir();
    log(`Output folder: ${dirHandle.name}`);
  } catch (e) {
    if (e.name !== "AbortError") log(`Folder picker failed: ${e.message}`, "err");
  }
});

// Firefox treats host permissions as opt-in, so ask for them on the Start click
// (must happen synchronously inside the click). Chrome grants them at install and says yes at once.
const SITE_ACCESS = { origins: ["https://*.wowhead.com/*", "https://*.zamimg.com/*"] };
$("start").addEventListener("click", () => {
  chrome.permissions.request(SITE_ACCESS)
    .then((granted) => {
      if (!granted) { log("Site access to wowhead.com was not granted, so pages can't be read.", "err"); return; }
      return run();
    })
    .catch((e) => {
      log(`Run aborted: ${e.message}`, "err");
      running = false; $("start").disabled = false; $("stop").disabled = true;
      $("kindQuest").disabled = $("kindNpc").disabled = false;
    });
});
for (const id of ["kindQuest", "kindNpc"]) {
  $(id).addEventListener("change", () => {
    updateCount();
    chrome.storage.local.set({ [OPT_PREFIX + "kind"]: kind() });
  });
}
$("stop").addEventListener("click", () => { running = false; status("Stopping after the current page…"); });

// Persist option values.
// Prefix bumped in v1.5 so the old, faster saved wait settings are dropped in favour of the new defaults.
const OPT_PREFIX = "opt15_";
const optIds = ["throttleMin", "throttleMax", "settleMin", "settleMax", "breakEveryMin", "breakEveryMax", "breakMin", "breakMax", "loadTimeout", "stripScripts", "inlineCss", "foreground", "skipExisting"];
for (const id of optIds) {
  $(id).addEventListener("change", () => {
    const el = $(id);
    chrome.storage.local.set({ [OPT_PREFIX + id]: el.type === "checkbox" ? el.checked : el.value });
  });
}

(async () => {
  // Firefox has no folder picker for web pages: hide it and always use the Downloads subfolder.
  if (typeof window.showDirectoryPicker !== "function") {
    $("pickDir").hidden = true;
    $("dirName").prepend("(Firefox) ");
  }
  const stored = await chrome.storage.local.get(null);
  for (const id of optIds) {
    const v = stored[OPT_PREFIX + id];
    if (v === undefined) continue;
    if ($(id).type === "checkbox") $(id).checked = v; else $(id).value = v;
  }
  if (Number($("throttleMin").value) < 1) $("throttleMin").value = 1;
  if (stored[OPT_PREFIX + "kind"] === "npc") $("kindNpc").checked = true;
  updateCount();
  try {
    dirHandle = (await kvGet("dir")) || null;
  } catch { dirHandle = null; }
  if (dirHandle) showDir();
})();
