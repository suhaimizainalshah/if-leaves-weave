/* If Leaves Weave: keeps the tools working without internet.
   With internet, you always get the newest version and a copy is kept. Without it, or if it is very slow, the kept copy is used.
   Only the site's own files and libraries are kept here, never your documents. tests/test_offline.py checks that both lists are complete. */
const CACHE = "ilw-offline-1", SLOW = 5000;
const PAGES = [
  "./", "app.js", "boards.html", "canvas.html", "cards.html", "chronology.html", "cite.html", "compact.js", "ecomap.html", "extras.js", "flip-tts.js",
  "fonts/caveat-latin-400-normal.woff2", "fonts/caveat-latin-600-normal.woff2", "fonts/caveat-latin-700-normal.woff2",
  "fonts/caveat-latin-ext-400-normal.woff2", "fonts/caveat-latin-ext-600-normal.woff2", "fonts/caveat-latin-ext-700-normal.woff2",
  "fonts/dancing-script-latin-400-normal.woff2", "fonts/dancing-script-latin-600-normal.woff2", "fonts/dancing-script-latin-700-normal.woff2",
  "fonts/dancing-script-latin-ext-400-normal.woff2", "fonts/dancing-script-latin-ext-600-normal.woff2",
  "fonts/dancing-script-latin-ext-700-normal.woff2", "fonts/fonts.css", "fonts/great-vibes-latin-400-normal.woff2",
  "fonts/great-vibes-latin-ext-400-normal.woff2", "fonts/hanken-grotesk-latin-400-normal.woff2", "fonts/hanken-grotesk-latin-500-normal.woff2",
  "fonts/hanken-grotesk-latin-600-normal.woff2", "fonts/hanken-grotesk-latin-700-normal.woff2", "fonts/hanken-grotesk-latin-800-normal.woff2",
  "fonts/hanken-grotesk-latin-ext-400-normal.woff2", "fonts/hanken-grotesk-latin-ext-500-normal.woff2",
  "fonts/hanken-grotesk-latin-ext-600-normal.woff2", "fonts/hanken-grotesk-latin-ext-700-normal.woff2",
  "fonts/hanken-grotesk-latin-ext-800-normal.woff2", "genogram.html", "home.html", "index.html", "kit.css", "kit.js", "logo.png",
  "manifest.webmanifest", "maps.html", "marking.html", "markkit.js", "maths.html", "offline.js", "practitioners.html", "prototype.html",
  "qbank-core.js", "qbank-xlsx.js", "questions.html", "rubric.html", "seating.html", "sociogram.html", "studio/js/app.js", "studio/js/board.js",
  "studio/js/core.js", "studio/js/genogram.js", "studio/js/mindmap.js", "studio/js/prototype.js", "studio/js/sna.js", "studio/js/sociogram.js",
  "studio/js/wall.js", "studio/js/wallcode.js", "studio/js/whiteboard.js", "studio/studio.css", "wall-link.html", "wall.html"
];
/* larger libraries: kept when a tool first uses them, or all at once with "Keep everything for offline" */
const LARGE = [
  "vendor/compute-engine/chunks/chunk-3D4WY464.js", "vendor/compute-engine/chunks/chunk-5F4XXNWQ.js", "vendor/compute-engine/chunks/chunk-6C3VZ7DD.js",
  "vendor/compute-engine/chunks/chunk-6JNSRQRH.js", "vendor/compute-engine/chunks/chunk-7C6576VS.js", "vendor/compute-engine/chunks/chunk-BIUZE6AJ.js",
  "vendor/compute-engine/chunks/chunk-CR526YWH.js", "vendor/compute-engine/chunks/chunk-D3Y5NZEE.js", "vendor/compute-engine/chunks/chunk-DDRV37J7.js",
  "vendor/compute-engine/chunks/chunk-HXB6LVIA.js", "vendor/compute-engine/chunks/chunk-I7YXKCV7.js", "vendor/compute-engine/chunks/chunk-ISCHR3OY.js",
  "vendor/compute-engine/chunks/chunk-JI3C76OX.js", "vendor/compute-engine/chunks/chunk-JPQEWZLG.js", "vendor/compute-engine/chunks/chunk-L4BUCB2S.js",
  "vendor/compute-engine/chunks/chunk-NWQDVBTZ.js", "vendor/compute-engine/chunks/chunk-OV4KMFZP.js", "vendor/compute-engine/chunks/chunk-SQCSOEOL.js",
  "vendor/compute-engine/chunks/chunk-UTIX3CAE.js", "vendor/compute-engine/chunks/chunk-VJJNCX3B.js", "vendor/compute-engine/chunks/chunk-W4PQYOQW.js",
  "vendor/compute-engine/chunks/chunk-XSQMBGIV.js", "vendor/compute-engine/chunks/chunk-ZHSHNBKT.js", "vendor/compute-engine/chunks/chunk-ZQNNQCZW.js",
  "vendor/compute-engine/compile.js", "vendor/compute-engine/compute-engine.js", "vendor/docx.umd.min.js", "vendor/function-plot/function-plot.js",
  "vendor/html2canvas.min.js", "vendor/jspdf.umd.min.js", "vendor/jszip.min.js", "vendor/mammoth.browser.min.js", "vendor/mathjax/tex-svg.js",
  "vendor/mathlive/fonts/KaTeX_AMS-Regular.woff2", "vendor/mathlive/fonts/KaTeX_Caligraphic-Bold.woff2",
  "vendor/mathlive/fonts/KaTeX_Caligraphic-Regular.woff2", "vendor/mathlive/fonts/KaTeX_Fraktur-Bold.woff2",
  "vendor/mathlive/fonts/KaTeX_Fraktur-Regular.woff2", "vendor/mathlive/fonts/KaTeX_Main-Bold.woff2",
  "vendor/mathlive/fonts/KaTeX_Main-BoldItalic.woff2", "vendor/mathlive/fonts/KaTeX_Main-Italic.woff2",
  "vendor/mathlive/fonts/KaTeX_Main-Regular.woff2", "vendor/mathlive/fonts/KaTeX_Math-BoldItalic.woff2",
  "vendor/mathlive/fonts/KaTeX_Math-Italic.woff2", "vendor/mathlive/fonts/KaTeX_SansSerif-Bold.woff2",
  "vendor/mathlive/fonts/KaTeX_SansSerif-Italic.woff2", "vendor/mathlive/fonts/KaTeX_SansSerif-Regular.woff2",
  "vendor/mathlive/fonts/KaTeX_Script-Regular.woff2", "vendor/mathlive/fonts/KaTeX_Size1-Regular.woff2",
  "vendor/mathlive/fonts/KaTeX_Size2-Regular.woff2", "vendor/mathlive/fonts/KaTeX_Size3-Regular.woff2",
  "vendor/mathlive/fonts/KaTeX_Size4-Regular.woff2", "vendor/mathlive/fonts/KaTeX_Typewriter-Regular.woff2", "vendor/mathlive/mathlive.min.js",
  "vendor/pdf-lib.min.js", "vendor/pdf.min.mjs", "vendor/pdf.worker.min.mjs", "vendor/pptxgen.bundle.js", "vendor/ts-fsrs/ts-fsrs.umd.js"
];
/* Text recognition comes from jsDelivr the first time it is used. Its addresses hold a version number, so a saved copy never goes stale. */
const LIB = /^https:\/\/cdn\.jsdelivr\.net\/npm\//;
const here = new URL("./", self.location).href, keep = async (req, res) => { if (res.ok && res.status === 200 || res.type === "opaque") await (await caches.open(CACHE)).put(req, res); };
self.addEventListener("install", e => { self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(c => Promise.allSettled(PAGES.map(f => c.add(new Request(f, { cache: "no-cache" })))))); });
self.addEventListener("activate", e => e.waitUntil((async () => { for (const k of await caches.keys()) if (k.startsWith("ilw-offline-") && k !== CACHE) await caches.delete(k); await self.clients.claim(); })()));
self.addEventListener("fetch", e => {
  const r = e.request; if (r.method !== "GET" || r.headers.has("range")) return;
  if (LIB.test(r.url)) return e.respondWith((async () => { const hit = await caches.match(r); if (hit) return hit; const res = await fetch(r); e.waitUntil(keep(r, res.clone()).catch(() => {})); return res; })());
  if (!r.url.startsWith(here)) return;
  e.respondWith((async () => {
    const old = () => caches.open(CACHE).then(c => c.match(r, { ignoreSearch: true }));
    const net = fetch(r).then(res => { if (res.ok && !new URL(r.url).search) e.waitUntil(keep(r, res.clone()).catch(() => {})); return res; });
    net.catch(() => {});
    try {
      const first = await Promise.race([net, new Promise(ok => setTimeout(ok, SLOW))]); if (first) return first;
      return await old() || await net;
    } catch (err) { const hit = await old(); if (hit) return hit; throw err; }
  })());
});
/* "keep": save the files a page loaded before this was running. "all": save everything, reporting progress. "status": is everything saved? */
self.addEventListener("message", e => e.waitUntil((async () => {
  const c = await caches.open(CACHE), port = e.ports[0], need = async l => { const out = []; for (const f of l) if (!await c.match(f)) out.push(f); return out; };
  if (e.data?.type === "keep") for (const u of e.data.urls) if (u.startsWith(here) && !await c.match(u)) await c.add(u).catch(() => {});
  if (e.data?.type === "status") port.postMessage({ left: (await need([...PAGES, ...LARGE])).length });
  if (e.data?.type === "all") { const list = await need([...PAGES, ...LARGE]); let done = 0, failed = 0;
    for (const f of list) { await c.add(f).catch(() => failed++); port.postMessage({ done: ++done, total: list.length }); }
    port.postMessage({ finished: true, failed }); }
})()));
