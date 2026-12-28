"""Redaction: details marked for removal, and pages left out, must not survive anywhere in the downloaded file, while everything else must.
Run: pip install playwright pymupdf && python -m playwright install chromium && python tests/test_redaction.py"""
import functools, http.server, re, tempfile, threading
from pathlib import Path
import pymupdf as fitz
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent.parent
tmp = Path(tempfile.mkdtemp()); src = tmp / "S1234567D case.pdf"
SECRET = ["S1234567D", "ZEBRAFISH", "tan.ahkow", "S7654321A", "T0123456G"]


def make():
    """Page 1 links to page 2, page 2 holds the details, page 3 has a form box and a comment, page 4 has a picture, a form box and a web link."""
    d = fitz.open(); [d.new_page() for _ in range(4)]; a, b, c, e = d[0], d[1], d[2], d[3]
    a.insert_text((72, 72), "Contents. See the case note on page 2, or page 4."); e.insert_text((72, 72), "Ordinary page KEEPME")
    b.insert_text((72, 72), "Client NRIC S1234567D, call 9123 4567, email tan.ahkow@example.com"); b.insert_text((72, 120), "Codeword ZEBRAFISH")
    for pg, name, val in ((c, "id", "S7654321A"), (e, "town", "Tampines")):
        w = fitz.Widget(); w.field_name = name; w.field_type = fitz.PDF_WIDGET_TYPE_TEXT; w.rect = fitz.Rect(72, 100, 300, 125); w.field_value = val; pg.add_widget(w)
    c.add_text_annot((72, 200), "Comment mentions T0123456G")
    pm = fitz.Pixmap(fitz.csRGB, fitz.IRect(0, 0, 40, 40)); pm.set_rect(pm.irect, (200, 30, 30)); e.insert_image(fitz.Rect(72, 200, 172, 300), pixmap=pm)
    for y, n in ((55, 1), (85, 3)): a.insert_link({"kind": fitz.LINK_GOTO, "from": fitz.Rect(72, y, 300, y + 20), "page": n, "to": fitz.Point(0, 0)})
    e.insert_link({"kind": fitz.LINK_URI, "from": fitz.Rect(72, 320, 300, 340), "uri": "https://example.org/"})
    d.set_metadata({"title": "Report on S1234567D"}); d.save(src)


def left(f):
    """Every secret still present in any object or decoded stream, reached or not, as plain, UTF-16 or hex text."""
    d = fitz.open(f); hit = set()
    for x in range(1, d.xref_length()):
        try: s = d.xref_object(x).encode() + (d.xref_stream(x) or b"")
        except Exception: continue
        hx = [re.sub(rb"\s", b"", h) for h in re.findall(rb"<([0-9A-Fa-f\s]+)>", s)]
        s += b"".join(bytes.fromhex(h.decode()) for h in hx if len(h) % 2 == 0)
        hit |= {w for w in SECRET if w.encode() in s or w.encode("utf-16-be") in s}
    return hit


def ordinary(d, n):
    """The ordinary page still has its text, its red picture, its form box and its web link."""
    p = d[n]; r = p.get_pixmap().pixel(120, 250)
    assert "KEEPME" in p.get_text() and r[0] > 150 and r[1] < 80, ("ordinary page damaged", p.get_text(), r)
    assert [w.field_value for w in p.widgets()] == ["Tampines"] and [l.get("uri") for l in p.get_links()] == ["https://example.org/"], "form box or link lost"


links = lambda d: [l["page"] for l in d[0].get_links()]  # where page 1's links lead: links to pages that are gone must go too
make(); assert left(src) == set(SECRET)
h = functools.partial(type("Q", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=str(ROOT))
s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h); threading.Thread(target=s.serve_forever, daemon=True).start()
U = f"http://127.0.0.1:{s.server_address[1]}/index.html"
with sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []

    def fresh():
        p = b.new_context(accept_downloads=True, viewport={"width": 1280, "height": 860}).new_page(); p.on("pageerror", lambda e: errs.append(str(e)))
        p.goto(U); p.wait_for_timeout(800); p.set_input_files("#fileIn", str(src)); p.wait_for_selector("[aria-label='Delete page 4']"); p.wait_for_timeout(500); return p

    def save(p, name, click="#dlBtn"):
        with p.expect_download() as d: p.click(click)
        d.value.save_as(tmp / name); fitz.TOOLS.mupdf_warnings(); doc = fitz.open(tmp / name); [x.get_pixmap() for x in doc]
        w = fitz.TOOLS.mupdf_warnings(); assert not w, ("damaged PDF", name, w); return doc

    p = fresh(); p.evaluate("()=>{const o=document.getElementById('optAutored'); if(!o.checked) o.click(); document.querySelector('[data-tool=autored]').click()}")
    p.fill("#arWords", "ZEBRAFISH"); p.click("#arFind"); p.wait_for_selector("#arMark")
    found = p.inner_text("#arOut"); assert "in a form box" in found and "in a comment" in found, found
    p.click("#arMark"); d = save(p, "redacted.pdf"); toast = p.inner_text("body")
    assert not left(tmp / "redacted.pdf") and len(d) == 4, left(tmp / "redacted.pdf")
    assert "S1234567D" not in (d.metadata["title"] or "") and "rename the file" in toast, (d.metadata, "no file name warning")
    pix = d[1].get_pixmap(); assert min(pix.samples) < 60 and max(pix.samples) > 240, "redacted page is blank"
    assert links(d) == [3], links(d); ordinary(d, 3); print("redacted: nothing left behind, ordinary page intact")

    p = fresh(); p.click("[aria-label='Delete page 3']"); p.click("[aria-label='Delete page 2']"); p.wait_for_timeout(300)
    d = save(p, "deleted.pdf"); assert len(d) == 2 and not left(tmp / "deleted.pdf") - {"S1234567D"}, left(tmp / "deleted.pdf")
    assert links(d) == [1], links(d)
    ordinary(d, 1); print("deleted pages: nothing left behind, ordinary page intact")

    p = fresh(); d = save(p, "whole.pdf"); assert len(d) == 4 and d[2].first_widget.field_value == "S7654321A"; assert links(d) == [1, 3], links(d); ordinary(d, 3); print("untouched file: all kept")
    p = fresh(); p.evaluate("""async () => { const { PDFDocument } = window.PDFLib, F = window.IfLeavesWeave; window.__b = [...await F.buildPdf()]; }""")
    (tmp / "again.pdf").write_bytes(bytes(p.evaluate("window.__b"))); assert b"IfLeavesWeavePage" not in (tmp / "again.pdf").read_bytes()
    p.set_input_files("#fileIn", str(tmp / "again.pdf")); p.wait_for_selector("[aria-label='Delete page 8']"); p.wait_for_timeout(400)
    d = save(p, "joined.pdf"); assert len(d) == 8 and links(d) == [1, 3] and [l["page"] for l in d[4].get_links()] == [5, 7], [l for x in d for l in x.get_links()]; ordinary(d, 7); print("two files joined: each keeps its own links")
    assert not errs, errs; b.close()
print("passed")
