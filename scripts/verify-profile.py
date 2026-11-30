import json
import re
from pathlib import Path

from PIL import Image, ImageChops


ROOT = Path(__file__).resolve().parents[1]
readme = (ROOT / "README.md").read_text()
assets = ROOT / "assets" / "profile"
report = []

for filename in sorted(assets.glob("*.gif")):
    image = Image.open(filename)
    assert "loop" not in image.info, f"Unexpected repeat: {filename.name}"
    region = (0, 0, 480, 100) if "mobile" in filename.name else (0, 0, 610, 300)
    initial = image.convert("RGB").crop(region)
    duration = 0
    for index in range(image.n_frames):
        image.seek(index)
        duration += image.info.get("duration", 0)
        current = image.convert("RGB").crop(region)
        assert ImageChops.difference(initial, current).getbbox() is None, filename.name
    assert duration == 2400, f"Unexpected duration: {filename.name}"
    static = Image.open(filename.with_suffix(".png"))
    assert image.size == static.size
    name_pixels = static.convert("RGB").crop(region)
    rows = [y for y in range(name_pixels.height) if any(min(name_pixels.getpixel((x, y))) > 230 for x in range(name_pixels.width))]
    assert rows and max(rows) - min(rows) < 60, f"Name must occupy one line: {filename.name}"
    assert filename.stat().st_size < 50_000
    report.append(f"{filename.name}: once, {duration}ms, stable single-line identity, under 50KB")

assert len(report) == 4
for local in set(re.findall(r'(?:src|srcset|href)="(assets/[^"?#]+)', readme)):
    assert (ROOT / local).is_file(), f"Missing asset: {local}"
assert "prefers-reduced-motion: reduce" in readme
assert "(max-width: 600px)" in readme
assert "<table" not in readme
assert "—" not in readme
assert not any(line.endswith(" ") for line in readme.splitlines())
print(json.dumps({"artwork": report, "readme": "local assets exist; responsive and motion sources present; no layout tables or trailing spaces"}, indent=2))
