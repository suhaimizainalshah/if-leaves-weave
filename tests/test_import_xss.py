"""Files made by someone else (signature request PDFs, saved marking, chronologies, ecomaps, rubrics and cards) must never run code when opened.
Every value in each file is swapped, one at a time, for a harmless piece of markup that would set a flag if it ran. Normal files must still open.
Run: pip install playwright pymupdf && python -m playwright install chromium && python tests/test_import_xss.py"""
import base64, copy, functools, http.server, json, threading
from pathlib import Path
import pymupdf as fitz
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent.parent
EVIL = 'x"><img src=x onerror="window.__xss=1">'

h = functools.partial(type("Q", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=str(ROOT))
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h); threading.Thread(target=srv.serve_forever, daemon=True).start()
U = f"http://127.0.0.1:{srv.server_address[1]}/"


def as_json(o): return {"name": "shared.json", "mimeType": "application/json", "buffer": json.dumps(o).encode()}


def as_pdf(req=None):
    d = fitz.open(); d.new_page().insert_text((72, 72), "Made up page")
    if req: d.embfile_add("ifleavesweave-signing.json", json.dumps(req).encode(), filename="ifleavesweave-signing.json")
    return {"name": "work.pdf", "mimeType": "application/pdf", "buffer": d.tobytes()}


def leaves(o, at=()):
    if isinstance(o, (dict, list)):
        for k, v in (o.items() if isinstance(o, dict) else enumerate(o)): yield from leaves(v, at + (k,))
    else: yield at


def swapped(o, at, value):
    o = copy.deepcopy(o); t = o
    for k in at[:-1]: t = t[k]
    t[at[-1]] = value; return o


def choose(p, button, o):
    with p.expect_file_chooser() as fc: p.evaluate("b => document.querySelector(b).click()", button)
    fc.value.set_files(as_json(o)); p.wait_for_timeout(120)


def signing(p, o): p.set_input_files("#fileIn", as_pdf(o)); p.wait_for_selector("#reqInfo p", state="attached"); p.wait_for_timeout(150)
def opened(p, o): choose(p, "#open", o)


def rubric(p, o):
    opened(p, o); p.evaluate("document.querySelectorAll('[role=tab], [data-m], [data-mode]').forEach(b => b.click())"); p.wait_for_timeout(60)


def cards(p, o): choose(p, "#jsonIn", o); p.evaluate("[...document.querySelectorAll('[data-d]')].pop().click()"); p.wait_for_timeout(60)


def marking(p, o):
    p.set_input_files("#resumeIn", as_json(o)); p.wait_for_timeout(60); p.set_input_files("#fileIn", as_pdf()); p.wait_for_function("window.__kit")
    page = p.evaluate("window.__kit.feedbackHTML()"); q = p.context.new_page(); q.set_content(page); q.wait_for_timeout(60)  # the page a student is sent
    assert q.evaluate("window.__xss") is None, "the feedback page for the student ran code"
    q.close()


AUDIO = "data:audio/webm;codecs=opus;base64," + base64.b64encode(b"made up").decode()
at = {"page": 0, "x": 30, "y": 30, "color": "#1a7f37"}
CASES = {
    "signature request": ("index.html", signing, {"app": "ifleavesweave", "type": "signature-request", "v": 1, "id": "r1", "title": "Form", "created": "2026-12-28T00:00:00Z", "baseCount": 1, "message": "Hello", "sender": {"name": "Aisha", "email": "a@example.com"}, "values": {}, "events": [],
        "signers": [{"id": "s1", "name": "Ben", "email": "b@example.com", "color": "#1a7f37"}, {"id": "s2", "name": "Chong", "email": "c@example.com", "color": "#1f4fd1"}],
        "fields": [{"id": "f1", "page": 0, "signer": "s1", "kind": "sign", "x": .1, "y": .1, "w": .3, "h": .05}, {"id": "f2", "page": 0, "signer": "s2", "kind": "text", "x": .1, "y": .3, "w": .3, "h": .05}]}, {"app", "type", "baseCount", "created"}, "#whoList [data-me]"),
    "marking": ("marking.html", marking, {"kind": "ifleavesweave-marking", "v": 1, "file": "work.pdf", "title": "Essay", "student": "Ben", "overall": "Good", "outOf": 10, "annots": [
        {**at, "id": "a", "type": "pen", "pts": [[1, 1], [9, 9]], "width": 4}, {**at, "id": "b", "type": "text", "text": "Nice", "size": 20}, {**at, "id": "c", "type": "mark", "value": 3}, {**at, "id": "d", "type": "audio", "src": AUDIO, "dur": 3, "mime": "audio/webm"},
        {**at, "id": "e", "type": "rect", "w": 9, "h": 9}, {**at, "id": "f", "type": "arrow", "x1": 1, "y1": 1, "x2": 9, "y2": 9, "width": 4}, {**at, "id": "g", "type": "stamp", "kind": "tick", "size": 30}]}, {"kind", "type"}, ".mk-page g"),
    "chronology": ("chronology.html", opened, {"kind": "ilw-chronology", "name": "Case", "entries": [{"id": "e", "date": "2026-01-01", "time": "10:00", "approx": False, "cat": "x", "what": "Met", "src": "Note", "sig": "high", "act": "None"}]}, {"kind"}, "#rows [data-edit]"),
    "ecomap": ("ecomap.html", opened, {"kind": "ilw-ecomap", "title": "Map", "centre": "Ben", "nodes": [{"id": "n", "label": "Aunt", "cat": "other", "tie": "strong", "flow": "both", "ring": 2, "note": "", "x": 90, "y": 90, "moved": True}]}, {"kind", "tie", "flow"}, "#map .node"),
    "rubric": ("rubric.html", rubric, {"kind": "ilw-rubric", "title": "Essay", "levels": [{"n": "Good", "p": 2}, {"n": "Fair", "p": 1}], "crit": [{"id": "c", "n": "Ideas", "d": ["Clear", "Some"]}], "marks": {"Ben": {"c": 0}}, "names": "Ben"}, {"kind"}, "#rub [data-lp]"),
    "cards": ("cards.html", cards, {"kind": "ilw-cards", "decks": [{"name": "Deck", "cards": [{"id": "c", "front": "Q", "back": "A", "s": {"due": "2026-01-01T00:00:00Z", "reps": 1}}]}]}, {"kind", "due"}, "#cards [data-del]"),
}
with sync_playwright() as pw:
    b = pw.chromium.launch()

    def run(page, act, o, shows=None):
        c = b.new_context(service_workers="block"); c.route("**/abacus.jasoncameron.dev/**", lambda r: r.abort()); p = c.new_page(); p.set_default_timeout(8000); p.on("dialog", lambda d: d.accept())
        p.goto(U + page); act(p, o)
        ran = p.evaluate("window.__xss === 1"); count = p.locator(shows).count() if shows else None; extra = p.evaluate("window.__kit ? JSON.stringify(window.__kit.state()) : ''"); c.close(); return ran, count, extra
    for name, (page, act, good, skip, shows) in CASES.items():
        _, count, state = run(page, act, good, shows); assert count, f"{name}: a normal file no longer opens"
        if name == "marking": assert json.loads(state)["annots"] == good["annots"] and json.loads(state)["total"] == 3, "marking: a normal file was changed on opening"
        tried = [at for at in leaves(good) if at[-1] not in skip]; bad = [".".join(map(str, at)) for at in tried if run(page, act, swapped(good, at, EVIL))[0]]
        assert not bad, f"{name}: these values ran code: {bad}"
        print(f"{name}: opens, and {len(tried)} values stay harmless")
    # a signer and field that agree with each other, so the crafted id reaches every list
    o = swapped(CASES["signature request"][2], ("signers", 0, "id"), EVIL); o["fields"][0]["signer"] = EVIL; assert not run("index.html", signing, o)[0], "signer id ran code"
    # a mark that is not a number counts as 0 and no longer stops the page
    o = swapped(CASES["marking"][2], ("annots", 2, "value"), "abc"); assert json.loads(run("marking.html", marking, o)[2])["total"] == 0
    b.close()
print("passed")
