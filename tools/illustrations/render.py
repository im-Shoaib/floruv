"""Re-render the site illustrations from these HTML mockups.
pip install playwright pillow && playwright install chromium, then: python tools/illustrations/render.py"""
import os, glob
from playwright.sync_api import sync_playwright
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "src", "assets", "img", "photos")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 800}, device_scale_factor=2)
    for f in sorted(glob.glob(os.path.join(HERE, "*.html"))):
        key = os.path.basename(f)[:-5]
        pg.goto("file://" + f); pg.wait_for_timeout(400)
        tmp = os.path.join(HERE, key + ".png"); pg.screenshot(path=tmp)
        im = Image.open(tmp).convert("RGB")
        for w, suf in ((1600, ""), (800, "-800")):
            im.resize((w, round(w * 2 / 3)), Image.LANCZOS).save(os.path.join(OUT, key + suf + ".webp"), "WEBP", quality=86, method=6)
        os.remove(tmp); print("ok", key)
    b.close()
