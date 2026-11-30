"""Images to PDF with a paper size: A4 and US Letter pages (landscape for wide images), or pages the shape of each image.
Run: pip install playwright pillow && python -m playwright install chromium && python tests/test_images_to_pdf.py"""
import functools, http.server, subprocess, tempfile, threading
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent.parent
tmp = Path(tempfile.mkdtemp()); imgs = []
for n, (w, h), c in (("tall", (600, 1000), "#1f77b4"), ("wide", (1200, 600), "#ff7f0e"), ("square", (800, 800), "#2ca02c")):
    im = Image.new("RGB", (w, h), c); ImageDraw.Draw(im).text((20, 20), n, fill="white"); im.save(tmp / f"{n}.jpg"); imgs.append(str(tmp / f"{n}.jpg"))
h = functools.partial(type("Q", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=str(ROOT))
s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h); threading.Thread(target=s.serve_forever, daemon=True).start()
U = f"http://127.0.0.1:{s.server_address[1]}/index.html"
EXPECT = {"a4": ["595.28 x 841.89", "841.89 x 595.28", "595.28 x 841.89"], "letter": ["612 x 792", "792 x 612", "612 x 792"], "fit": ["450 x 750", "842 x 421", "600 x 600"]}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for size, margin in (("a4", "small"), ("letter", "none"), ("fit", "none")):
        ctx = b.new_context(accept_downloads=True, viewport={"width": 1280, "height": 860}); p = ctx.new_page(); errs = []
        p.on("pageerror", lambda e: errs.append(str(e)))
        p.goto(U); p.wait_for_timeout(1200); p.click("button.task:has-text('Images to PDF')"); p.wait_for_selector("dialog.paperdlg")
        p.check(f"dialog.paperdlg input[name=sz][value={size}]"); p.check(f"dialog.paperdlg input[name=mg][value={margin}]")
        with p.expect_file_chooser() as fc: p.click("dialog.paperdlg .ppGo")
        fc.value.set_files(imgs); p.wait_for_timeout(2500)
        with p.expect_download(timeout=30000) as dl: p.click("#dlBtn")
        out = tmp / f"{size}.pdf"; dl.value.save_as(out); ctx.close()
        info = subprocess.run(["pdfinfo", "-f", "1", "-l", "3", str(out)], capture_output=True, text=True).stdout
        sizes = [l.split(":", 1)[1].split(" pts")[0].strip() for l in info.splitlines() if l.startswith("Page") and "size" in l]
        assert sizes == EXPECT[size] and not errs, (size, sizes, errs)
        print(f"{size}, {margin} margins: {sizes}")
    b.close()
print("passed")
