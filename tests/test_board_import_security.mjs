/* Regression tests for the Board #import= XSS fix (security audit 27 Dec 2026, finding 1).
   Run: node tests/test_board_import_security.mjs   (no dependencies, no network) */
import assert from "node:assert";
import { readFileSync } from "node:fs";
import vm from "node:vm";
import zlib from "node:zlib";

const root = new URL("..", import.meta.url).pathname;
const read = p => readFileSync(root + p, "utf8");

/* Load board.js and wallcode.js the way the page does, with only the globals they touch at load. */
let n = 0;
const sandbox = {
  console, TextEncoder, TextDecoder, Blob, Response, URL, atob, btoa,
  CompressionStream, DecompressionStream,
  Modules: {}, uid: () => "id" + (++n).toString(36) + "x".repeat(4),
  esc: s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])),
  INKS: ["#1E2A2F"], ICONS: {}, h: () => { throw new Error("no DOM in tests"); },
};
vm.createContext(sandbox);
vm.runInContext(read("studio/js/board.js"), sandbox);
vm.runInContext(read("studio/js/wallcode.js"), sandbox);
const clean = sandbox.Modules.board.clean;
const WallCode = vm.runInContext("WallCode", sandbox);
assert.equal(typeof clean, "function", "Modules.board.clean is exported");

/* A legitimate board (the AI Benar action-board shape) survives intact. */
const legit = clean({
  view: "table",
  columns: [{ id: "todo", name: "To do", color: "#2F6DB5" }, { id: "done", name: "Done", color: "#2F7D4F" }],
  labels: [{ id: "urgent-l", name: "Urgent", color: "#C2413A" }],
  people: ["Aisha", "Ben"],
  cards: [{ id: "c1", col: "todo", title: "Fix the thing", desc: "Details", labels: ["urgent-l"],
            owner: "Aisha", start: "2026-12-27", due: "2027-01-05", priority: "high",
            checklist: [{ id: "k1", t: "Step one", done: true }], created: 1766000000000 }],
});
assert.equal(legit.view, "table");
assert.deepEqual(legit.columns.map(c => c.id), ["todo", "done"]);
assert.equal(legit.cards[0].col, "todo");
assert.deepEqual(legit.cards[0].labels, ["urgent-l"]);
assert.equal(legit.cards[0].due, "2027-01-05");
assert.equal(legit.cards[0].priority, "high");
assert.equal(legit.cards[0].checklist[0].done, true);

/* Crafted payload: every field that used to reach innerHTML unescaped. */
const evil = clean(JSON.parse(JSON.stringify({
  view: '"><svg onload=alert(1)>',
  columns: [{ id: '"><img src=x onerror=alert(1)>', name: "<b>Col</b>", color: 'red"><svg onload=alert(1)>' },
            { id: "ok-col", name: "OK", color: "#123abc" }],
  labels: [{ id: "l1", name: "L", color: "expression(alert(1))" }],
  people: ["<script>alert(1)</script>", "A".repeat(500)],
  cards: [{ id: 'x" onerror="alert(1)', col: "no-such-column", title: "T", desc: "D",
            labels: ["l1", "ghost", '"><svg>'], owner: '"><svg onload=alert(1)>',
            start: '2026-01-01"><svg onload=alert(1)>', due: "2026-02-30", priority: "__proto__",
            checklist: [{ id: '"><svg>', t: "item", done: "yes" }], created: "not a number",
            extra: "<svg onload=alert(1)>" }],
  injected: { polluted: true },
})));
/* Text fields may keep markup as inert text (escaped at render); ids, colours and dates may not. */
for (const x of [...evil.columns, ...evil.labels, ...evil.cards, ...evil.cards[0].checklist])
  assert.match(x.id, /^[\w-]{1,64}$/, "every id is allowlisted: " + x.id);
assert.equal(evil.view, "kanban", "view is allowlisted");
assert.match(evil.columns[0].id, /^[\w-]{1,64}$/);
assert.match(evil.columns[0].color, /^#[0-9a-fA-F]{6}$/, "column colour is a plain hex value");
assert.equal(evil.columns[1].color, "#123abc", "a valid hex colour is kept");
assert.match(evil.labels[0].color, /^#[0-9a-fA-F]{6}$/);
assert.equal(evil.cards[0].col, evil.columns[0].id, "card in a missing column lands in the first column");
assert.deepEqual(evil.cards[0].labels, ["l1"], "only labels that exist are kept");
assert.equal(evil.cards[0].start, "", "markup in a date is dropped");
assert.equal(evil.cards[0].due, "", "2026-02-30 is not a real date");
assert.equal(evil.cards[0].priority, "medium", "__proto__ is not a priority");
assert.equal(evil.cards[0].checklist[0].done, true);
assert.ok(!("extra" in evil.cards[0]) && !("injected" in evil), "unknown fields are dropped");
assert.ok(evil.people.every(p => p.length <= 120), "people are capped");
assert.equal({}.polluted, undefined, "no prototype pollution");

/* Duplicate ids are reissued, sizes are capped, non-boards are refused. */
const dup = clean({ columns: [{ id: "same", name: "A" }, { id: "same", name: "B" }],
                    cards: [{ id: "same", col: "same", title: "x" }], labels: [], people: [] });
assert.equal(new Set([...dup.columns, ...dup.cards].map(x => x.id)).size, 3, "ids are unique");
const big = clean({ columns: Array.from({ length: 500 }, (_, i) => ({ id: "c" + i, name: "C" })),
                    cards: Array.from({ length: 5000 }, (_, i) => ({ id: "k" + i, col: "c0", title: "x".repeat(5000),
                      checklist: Array.from({ length: 500 }, () => ({ t: "y" })) })), labels: [], people: [] });
assert.equal(big.columns.length, 40);
assert.equal(big.cards.length, 2000);
assert.equal(big.cards[0].title.length, 300);
assert.equal(big.cards[0].checklist.length, 200);
for (const bad of [null, undefined, "board", [], {}, { columns: [], cards: [] }, { columns: [{}] }, { cards: [] }])
  assert.equal(clean(bad), null, "refused: " + JSON.stringify(bad));

/* Decompression is capped while streaming: a small code that expands past the cap is refused. */
const bomb = "z" + zlib.deflateRawSync(Buffer.alloc(WallCode.MAX_UNPACKED + 1e6, 97)).toString("base64url");
await assert.rejects(() => WallCode.unpack(bomb), /too large/, "wall code bomb refused");
const gzBomb = zlib.gzipSync(Buffer.alloc(WallCode.MAX_UNPACKED + 1e6, 97));
await assert.rejects(
  () => WallCode.throughCapped(new DecompressionStream("gzip"), new Uint8Array(gzBomb)),
  /too large/, "#import= gzip bomb refused");
const roundTrip = await WallCode.unpack(await WallCode.pack({ hello: "wall" }));
assert.equal(roundTrip.hello, "wall", "ordinary wall codes still unpack");

/* Static regression guards: the import door cleans, confirms, caps; pages carry a CSP and no inline script. */
const app = read("studio/js/app.js"), board = read("studio/js/board.js");
assert.ok(app.includes("Modules.board.clean(doc.data)"), "link/file import cleans boards");
assert.ok(app.includes("throughCapped"), "link import decompression is capped");
assert.ok(app.indexOf("Save and open") < app.indexOf("docs.push(doc); await Store.put(doc); open(doc.id);"),
  "confirmation happens before anything is saved");
assert.ok(!board.includes("background:${l.color}") && !board.includes("background:${cl.color}"),
  "colours are escaped where they reach style attributes");
for (const page of ["boards.html", "canvas.html", "genogram.html", "maps.html", "prototype.html", "sociogram.html", "wall.html"]) {
  const html = read(page);
  assert.ok(html.includes('http-equiv="Content-Security-Policy"'), page + " carries a CSP");
  assert.ok(html.includes("script-src 'self'"), page + " CSP forbids inline script");
  assert.ok(!/<script>/.test(html), page + " has no inline script for the CSP to break");
}
console.log("board import security: all tests passed");
