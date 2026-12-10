"""Turn the images you generated into fast web photos for the site.

1. Put your PNG/JPG files in the folder  photos-src/  named exactly like the keys in photos.py
   (for example  roofing-website-design.png).
2. Run:  pip install pillow   (once)   then   python tools/prepare_photos.py
3. Run:  python build.py   and commit.

Each image is cropped to the right shape and saved as <key>.webp (1600px) and <key>-800.webp (800px)
in src/assets/img/photos/.
"""
import os, sys
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from photos import PHOTOS

SRC = os.path.join(ROOT, "photos-src")
OUT = os.path.join(ROOT, "src", "assets", "img", "photos")
os.makedirs(OUT, exist_ok=True)

done = 0
for name in sorted(os.listdir(SRC)) if os.path.isdir(SRC) else []:
    key, ext = os.path.splitext(name)
    if ext.lower() not in (".png", ".jpg", ".jpeg", ".webp"):
        continue
    if key not in PHOTOS:
        print("skip (name not in photos.py):", name)
        continue
    ratio = (2, 3) if "2:3" in PHOTOS[key]["ratio"] else (3, 2)
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, name))).convert("RGB")
    for width, suffix in ((1600, ""), (800, "-800")):
        size = (width, round(width * ratio[1] / ratio[0]))
        ImageOps.fit(im, size, Image.LANCZOS).save(os.path.join(OUT, key + suffix + ".webp"), "WEBP", quality=78, method=6)
    done += 1
    print("ok:", key)
missing = [k for k in PHOTOS if not os.path.exists(os.path.join(OUT, k + ".webp"))]
print(f"\n{done} photo(s) prepared. Still missing: {', '.join(missing) if missing else 'none'}")
