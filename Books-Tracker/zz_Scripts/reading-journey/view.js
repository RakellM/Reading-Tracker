// Reading Journey timeline for Obsidian (DataviewJS)
//
// Where it lives:  <vault>/zz_Scripts/reading-journey/view.js
//                  <vault>/zz_Scripts/reading-journey/view.css   (same folder)
//
// How a book note uses it, under "## Reading Journey":
//
//   ```dataviewjs
//   await dv.view("zz_Scripts/reading-journey");
//   ```
//
// Optional settings, passed as a second argument:
//
//   await dv.view("zz_Scripts/reading-journey", { dailyFolder: "Daily", showBar: true });
//
// It reads the lines in your daily notes (files named YYYY-MM-DD) that link to
// this book note:
//
//   - Started [Title](Books/Title.md)
//   - Read [Title](Books/Title.md) : 64
//   - Finished [Title](Books/Title.md)
//
// "Reading" is accepted in place of "Read", and [[wikilinks]] work too.

const cfg = Object.assign(
  {
    dailyFolder: "", // limit the scan to one folder, for example "Daily"; empty scans the vault
    newestFirst: false, // with several reads: show the latest read first
    showBar: false, // thin progress bar under each reading entry (needs the "pages" property)
    locale: undefined, // for example "pt-BR"; undefined uses your system language
  },
  input || {}
);

const L = Object.assign(
  {
    started: "Started reading",
    finished: "Finished",
    page: "Page",
    pages: "pages",
    read: "Read",
    to: "to",
    day: "day",
    days: "days",
    inProgress: "in progress",
    none: "No reading entries found for this book yet.",
  },
  cfg.labels || {}
);

const DATE_RE = /^(\d{4})-(\d{2})-(\d{2})$/;
const DAY_MS = 86400000;
const LINE_RE = /^\s*(Started|Reading|Read|Finished)\b\s*(.*)$/i;
const MD_LINK_RE = /\[[^\]]*\]\(((?:[^()]|\([^()]*\))*)\)/;
const WIKI_LINK_RE = /\[\[([^\]]+)\]\]/;

function dirOf(path) {
  const i = path.lastIndexOf("/");
  return i < 0 ? "" : path.slice(0, i);
}

// Turns the target of a link into a lower-case vault path without ".md".
function resolveTarget(fromPath, raw) {
  let p = String(raw).trim();
  if (p.startsWith("<") && p.endsWith(">")) p = p.slice(1, -1);
  p = p.split("#")[0]; // drop a heading anchor (an encoded # is %23 and survives this)
  try {
    p = decodeURIComponent(p);
  } catch (e) {
    // keep the text as typed
  }
  p = p.split("|")[0]; // wikilink alias
  if (p.startsWith("./") || p.startsWith("../")) {
    const parts = dirOf(fromPath).split("/").filter(Boolean);
    for (const seg of p.split("/")) {
      if (seg === "." || seg === "") continue;
      if (seg === "..") parts.pop();
      else parts.push(seg);
    }
    p = parts.join("/");
  }
  return p.replace(/^\/+/, "").replace(/\.md$/i, "").toLowerCase();
}

function parseLine(text, fromPath) {
  const m = LINE_RE.exec(text || "");
  if (!m) return null;
  const rest = m[2];
  const md = MD_LINK_RE.exec(rest);
  const wiki = WIKI_LINK_RE.exec(rest);
  let target;
  let after;
  if (md && (!wiki || md.index < wiki.index)) {
    target = md[1];
    after = rest.slice(md.index + md[0].length);
  } else if (wiki) {
    target = wiki[1];
    after = rest.slice(wiki.index + wiki[0].length);
  } else {
    return null;
  }
  const word = m[1].toLowerCase();
  const kind = word === "started" ? "started" : word === "finished" ? "finished" : "read";
  const num = /^\s*:\s*(\d+)/.exec(after);
  return { kind, key: resolveTarget(fromPath, target), progress: num ? Number(num[1]) : null };
}

const me = dv.current();
const myPath = me.file.path.replace(/\.md$/i, "").toLowerCase();
const myName = me.file.name.replace(/\.md$/i, "").toLowerCase();
const pointsToMe = (key) => key === myPath || (!key.includes("/") && key === myName);
const totalPages = Number(me.pages) || 0;

// 1. Collect this book's lines from the daily notes.
const source = cfg.dailyFolder ? dv.pages('"' + cfg.dailyFolder + '"') : dv.pages();
const entries = [];
for (const page of source) {
  const d = DATE_RE.exec(page.file.name);
  if (!d) continue;
  const date = Date.UTC(Number(d[1]), Number(d[2]) - 1, Number(d[3]));
  for (const item of page.file.lists) {
    const parsed = parseLine(item.text, page.file.path);
    if (!parsed || !pointsToMe(parsed.key)) continue;
    entries.push({ date, line: item.line || 0, kind: parsed.kind, progress: parsed.progress });
  }
}
entries.sort((a, b) => a.date - b.date || a.line - b.line);

// 2. Split the lines into reads. A Started line begins a read; so does a page
//    number lower than the previous one (a re-read logged without a Started line).
const reads = [];
let current = null;
const openRead = (date) => {
  current = { start: date, end: null, last: 0, steps: [] };
  reads.push(current);
};
for (const e of entries) {
  if (e.kind === "started") {
    openRead(e.date);
    current.steps.push({ type: "started", date: e.date });
  } else if (e.kind === "read") {
    if (e.progress === null) continue;
    if (!current || e.progress < current.last) openRead(e.date);
    current.steps.push({
      type: "read",
      date: e.date,
      progress: e.progress,
      delta: e.progress - current.last,
      first: current.last === 0,
    });
    current.last = e.progress;
  } else {
    if (!current) openRead(e.date);
    current.end = e.date;
    current.steps.push({ type: "finished", date: e.date });
  }
}

// 3. Draw it.
if (reads.length === 0) {
  dv.paragraph(L.none);
} else {
  const fmtDate = (ms) =>
    new Date(ms).toLocaleDateString(cfg.locale, { year: "numeric", month: "long", day: "numeric", timeZone: "UTC" });
  const fmtPercent = (value) => Number(Math.min(100, value).toFixed(2)) + "%";

  const root = dv.container.createDiv({ cls: "rj" });
  const order = cfg.newestFirst ? reads.slice().reverse() : reads;

  for (const r of order) {
    const box = root.createDiv({ cls: "rj-read" });
    const head = box.createDiv({ cls: "rj-head" });
    if (reads.length > 1) head.createSpan({ cls: "rj-read-no", text: L.read + " " + (reads.indexOf(r) + 1) });
    if (r.end) {
      head.createSpan({ cls: "rj-range", text: fmtDate(r.start) + " " + L.to + " " + fmtDate(r.end) });
      const n = Math.round((r.end - r.start) / DAY_MS) + 1;
      head.createSpan({ cls: "rj-length", text: n + " " + (n === 1 ? L.day : L.days) });
    } else {
      head.createSpan({ cls: "rj-range", text: fmtDate(r.start) + " (" + L.inProgress + ")" });
    }

    const list = box.createEl("ul", { cls: "rj-steps" });
    for (const s of r.steps) {
      const li = list.createEl("li", { cls: "rj-step rj-" + s.type });
      li.createSpan({ cls: "rj-date", text: fmtDate(s.date) });
      if (s.type === "started") {
        li.createSpan({ cls: "rj-label", text: L.started });
      } else if (s.type === "finished") {
        li.createSpan({ cls: "rj-label", text: L.finished });
      } else {
        li.createSpan({ cls: "rj-label", text: L.page + " " + s.progress });
        if (!s.first && s.delta > 0) li.createSpan({ cls: "rj-extra", text: "+" + s.delta + " " + L.pages });
        if (totalPages > 0) {
          const percent = (s.progress / totalPages) * 100;
          li.createSpan({ cls: "rj-extra", text: fmtPercent(percent) });
          if (cfg.showBar) {
            const bar = li.createDiv({ cls: "rj-bar" });
            const fill = bar.createDiv({ cls: "rj-bar-fill" });
            fill.style.width = Math.min(100, percent) + "%";
          }
        }
      }
    }
  }
}
