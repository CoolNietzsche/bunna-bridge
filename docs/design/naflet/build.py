"""Builds the Naflet Coffee story page.

- naflet-preview.html (this folder): every photo inlined, opens anywhere.
- bunna-bridge-frontend/public/demo/naflet/: the live copy, with resized images and srcset.

Templates mark images as src="{{IMG:name}}" (an <img>) or srcset="{{SET:name}}" (a <source>).
Run: python3 docs/design/naflet/build.py
"""

import base64
import io
import re
import shutil
from pathlib import Path

from PIL import Image

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
LIVE_DIR = ROOT / "bunna-bridge-frontend/public/demo/naflet"

WIDTHS = {
    "hero-bags": [800, 1280],
    "bag-standing": [480, 720],
    "drying-team": [640, 1000],
    "hands-beds": [720, 1280],
    "blossom": [540, 810],
    "tree-cherries": [540, 810],
    "hand-cherries": [540, 810],
    "sorting-scoop": [540, 810],
    "red-rows": [540, 810],
    "sunset-beds": [540, 810],
    "roasted-beans": [640, 1280],
    "espresso": [640, 1280],
    "ground-spoon": [640, 1280],
    "iced": [480, 720],
    "beds-wide": [720, 1080],
    "beds-tall": [540, 810],
    "dried-rows": [540, 810],
    "logo-gold": [96, 320],
    "merry-jar": [480, 800, 1066],
}


def resized(name, width):
    im = Image.open(HERE / "assets" / f"{name}.webp")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    if name.startswith("logo-"):
        im.save(buf, "WEBP", quality=90, method=6, alpha_quality=100)
    else:
        im.save(buf, "WEBP", quality=76, method=6)
    return buf.getvalue()


def data_uri(name):
    return "data:image/webp;base64," + base64.b64encode(resized(name, WIDTHS[name][-1])).decode()


def srcset(name):
    return ", ".join(f"img/{name}-{w}.webp {w}w" for w in WIDTHS[name])


IMG = re.compile(r'src="\{\{IMG:([a-z-]+)\}\}"')
SET = re.compile(r'srcset="\{\{SET:([a-z-]+)\}\}"')
template = (HERE / "naflet-template.html").read_text()
# Hambela Wamena woreda boundary (OpenStreetMap relation 21303831, simplified) and a local Leaflet copy.
template = template.replace("{{WOREDA_GEOJSON}}", (HERE / "assets" / "hambela-wamena.geojson").read_text().strip())
VENDOR = HERE / "vendor"


def vendor_uri(name, mime):
    return f"data:{mime};base64," + base64.b64encode((VENDOR / name).read_bytes()).decode()

preview_t = template.replace("{{LEAFLET_JS}}", vendor_uri("leaflet.js", "text/javascript")).replace("{{LEAFLET_CSS}}", vendor_uri("leaflet.css", "text/css"))
preview = SET.sub(lambda m: f'srcset="{data_uri(m.group(1))}"', IMG.sub(lambda m: f'src="{data_uri(m.group(1))}"', preview_t))
(HERE / "naflet-preview.html").write_text(preview)
print("preview", f"{len(preview) // 1024} KB")

if LIVE_DIR.exists():
    shutil.rmtree(LIVE_DIR)
(LIVE_DIR / "img").mkdir(parents=True)
total = 0
for name, widths in WIDTHS.items():
    for w in widths:
        data = resized(name, w)
        (LIVE_DIR / "img" / f"{name}-{w}.webp").write_bytes(data)
        total += len(data)
(LIVE_DIR / "vendor").mkdir()
for f in ("leaflet.js", "leaflet.css"):
    shutil.copy(VENDOR / f, LIVE_DIR / "vendor" / f)
live_t = template.replace("{{LEAFLET_JS}}", "vendor/leaflet.js").replace("{{LEAFLET_CSS}}", "vendor/leaflet.css")
live = SET.sub(lambda m: f'srcset="{srcset(m.group(1))}"',
               IMG.sub(lambda m: f'src="img/{m.group(1)}-{WIDTHS[m.group(1)][0]}.webp" srcset="{srcset(m.group(1))}"', live_t))
(LIVE_DIR / "index.html").write_text(live)
print("live", LIVE_DIR, f"page {len(live) // 1024} KB, images {total // 1024} KB")
