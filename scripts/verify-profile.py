import json
import re
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
readme = (ROOT / "README.md").read_text()
assets = ROOT / "assets" / "profile"

# Expected 2x export sizes from design/profile.figcraft.
SIZES = {
    "banner.png": (1920, 600),
    "banner-mobile.png": (960, 480),
    "project-equran.png": (1920, 400),
    "project-equran-mobile.png": (960, 288),
    "project-hoyolab-mcp.png": (1920, 400),
    "project-hoyolab-mcp-mobile.png": (960, 288),
    "contact.png": (1920, 288),
    "contact-mobile.png": (960, 256),
}
MAX_BYTES = 50_000

report = []
for name, size in SIZES.items():
    path = assets / name
    assert path.is_file(), f"Missing artwork: {name}"
    image = Image.open(path)
    assert image.size == size, f"{name}: expected {size}, got {image.size}"
    assert path.stat().st_size < MAX_BYTES, f"{name}: over {MAX_BYTES} bytes"
    report.append(f"{name}: {size[0]}x{size[1]}, {path.stat().st_size} bytes")

assert not list(assets.glob("*.gif")), "Artwork is static; remove GIFs"
unused = {p.name for p in assets.glob("*.png")} - set(SIZES)
assert not unused, f"Unlisted artwork: {sorted(unused)}"

referenced = set(re.findall(r'(?:src|srcset|href)="(assets/[^"?#]+)', readme))
for local in referenced:
    assert (ROOT / local).is_file(), f"Missing asset: {local}"
assert {f"assets/profile/{name}" for name in SIZES} <= referenced, "README must use every artwork file"

for picture in re.findall(r"<picture>.*?</picture>", readme, re.S):
    if "assets/profile/" in picture:
        assert "(max-width: 600px)" in picture, "Each local picture needs a mobile source"
for tag in re.findall(r"<img [^>]*>", readme):
    assert re.search(r'alt="[^"]+"', tag), f"Image without alt text: {tag}"

assert "<table" not in readme
assert "—" not in readme
assert not any(line.endswith(" ") for line in readme.splitlines())
print(json.dumps({"artwork": report, "readme": "all artwork referenced with mobile sources and alt text; no layout tables or trailing spaces"}, indent=2))
