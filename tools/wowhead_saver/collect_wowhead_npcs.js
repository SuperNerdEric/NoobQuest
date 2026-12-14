// Lists every NPC on Wowhead's WoW Forever NPC database, for build_mob_list.py.
//
// Wowhead's NPC list shows at most 1000 rows, so this asks for ID ranges (filter criterion 37 = ID)
// and splits any range that comes back full. One request every ~3 seconds (about 40 in all).
//
// Use: open https://www.wowhead.com/forever/npcs, paste this whole file into the browser console
// (F12 -> Console) and press Enter. When it finishes it downloads wowhead_npcs.json; put that file
// next to this one and run `python build_mob_list.py`.
(async () => {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const MAX_ID = 1000000;
  const found = new Map(); // id -> [name, minlevel, maxlevel, react, classification]
  let requests = 0;

  async function fetchRange(lo, hi) { // IDs lo..hi inclusive
    await sleep(2500 + Math.random() * 1500);
    requests++;
    const url = `/forever/npcs?filter=37:37;2:4;${lo}:${hi}`; // ID >= lo and ID <= hi
    const html = await fetch(url).then((r) => r.text());
    if (/confirm you are human|captcha/i.test(html.slice(0, 5000))) throw new Error(`human check on ${url}: solve it in a tab, then run again`);
    const start = html.indexOf('"data":[', html.indexOf('new Listview({"'));
    if (start < 0) return []; // no results: the page has no npc list
    const end = html.indexOf('}],"extraCols"', start);
    const rows = JSON.parse(html.slice(start + 7, end >= 0 ? end + 2 : html.indexOf("]});", start) + 1));
    return rows;
  }

  async function walk(lo, hi) {
    const rows = await fetchRange(lo, hi);
    if (rows.length >= 1000 && hi > lo) { // capped: split the range
      const mid = Math.floor((lo + hi) / 2);
      await walk(lo, mid);
      await walk(mid + 1, hi);
      return;
    }
    for (const r of rows) found.set(r.id, [r.name, r.minlevel ?? null, r.maxlevel ?? null, r.react ?? null, r.classification ?? null]);
    console.log(`IDs ${lo}-${hi}: ${rows.length} (total ${found.size}, ${requests} requests)`);
  }

  // Start from ranges sized for how dense the IDs are, so few requests hit the cap.
  const starts = [1, 2000, 4000, 6000, 8000, 10000, 12000, 14000, 16000, 20000, 100000, 200000, 230000, 250000, 260000, 270000, 280000, MAX_ID + 1];
  for (let i = 0; i + 1 < starts.length; i++) await walk(starts[i], starts[i + 1] - 1);

  const out = {
    _doc: "Every NPC on Wowhead's WoW Forever database, from collect_wowhead_npcs.js. id -> [name, minlevel, maxlevel, react [A, H] (-1 hostile, 0 neutral, 1 friendly), classification]",
    collected: new Date().toISOString(),
    npcs: Object.fromEntries([...found.entries()].sort((a, b) => a[0] - b[0])),
  };
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify(out, null, 0)], { type: "application/json" }));
  a.download = "wowhead_npcs.json";
  a.click();
  console.log(`Done: ${found.size} NPCs in ${requests} requests. Saved wowhead_npcs.json.`);
  window.__whNpcs = out;
})();
