import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "profile"
COBALT = "#1746C8"
INK = "#F5F7FF"
SECONDARY = "#D7E2FF"


def curve(points, count=100):
    result = []
    for i in range(count):
        t = i / (count - 1)
        u = 1 - t
        x = u**3 * points[0][0] + 3 * u**2 * t * points[1][0] + 3 * u * t**2 * points[2][0] + t**3 * points[3][0]
        y = u**3 * points[0][1] + 3 * u**2 * t * points[1][1] + 3 * u * t**2 * points[2][1] + t**3 * points[3][1]
        result.append((round(x), round(y)))
    return result


def artwork(mobile, dark, progress, font_path):
    width, height = (480, 280) if mobile else (960, 300)
    scale = 2
    image = Image.new("RGB", (width * scale, height * scale), COBALT)
    draw = ImageDraw.Draw(image)

    def box(coords, fill, radius=0):
        coords = tuple(round(n * scale) for n in coords)
        draw.rounded_rectangle(coords, radius=radius * scale, fill=fill)

    def text(x, y, value, size, color=INK):
        font = ImageFont.truetype(font_path, size * scale)
        draw.text((x * scale, y * scale), value, font=font, fill=color, stroke_width=0)

    text(24 if mobile else 48, 36 if mobile else 54, "Dani", 50 if mobile else 68)
    text(24 if mobile else 48, 103 if mobile else 133, "Aprilyanto", 50 if mobile else 68)
    if not mobile:
        text(51, 244, "@danisec", 18, SECONDARY)
    panel = (342, 22, 458, 258) if mobile else (627, 24, 936, 276)
    box(panel, "#111E46" if dark else "#EDF2FF", 16)
    x0, y0, x1, y1 = panel
    panel_width, panel_height = x1 - x0, y1 - y0
    paths = []
    for start in (0.22, 0.5, 0.78):
        points = [
            (x0 + panel_width * 0.08, y0 + panel_height * start),
            (x0 + panel_width * 0.55, y0 + panel_height * start),
            (x0 + panel_width * 0.3, y0 + panel_height * 0.5),
            (x0 + panel_width * 0.87, y0 + panel_height * 0.5),
        ]
        paths.append(curve([(x * scale, y * scale) for x, y in points]))
    path_color = "#95B5FF" if dark else COBALT
    for index, path in enumerate(paths):
        amount = min(1, max(0, (progress - index * 0.12) / 0.76))
        amount = 1 - (1 - amount) ** 4
        count = max(1, round(amount * len(path)))
        if count > 1:
            draw.line(path[:count], fill=path_color, width=(4 if mobile else 6) * scale, joint="curve")
        x, y = path[0]
        radius = 4 * scale
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=path_color)
    if progress >= 0.85:
        x, y = paths[0][-1]
        radius = 7 * scale
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=path_color)
    return image.resize((width, height), Image.Resampling.LANCZOS)


def render(font_path):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for mobile in (False, True):
        for dark in (False, True):
            name = "banner" + ("-mobile" if mobile else "") + ("-dark" if dark else "-light")
            final = artwork(mobile, dark, 1, font_path)
            final.save(OUTPUT / f"{name}.png", optimize=True)
            palette = final.quantize(colors=128)
            frames = [
                artwork(mobile, dark, i / 29, font_path).quantize(palette=palette, dither=Image.Dither.NONE)
                for i in range(30)
            ]
            frames[0].save(
                OUTPUT / f"{name}.gif",
                save_all=True,
                append_images=frames[1:],
                duration=80,
                optimize=True,
                disposal=1,
            )
            print(f"{name}: PNG {final.width}x{final.height}, GIF plays once")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--font", default="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    arguments = parser.parse_args()
    if not Path(arguments.font).is_file():
        parser.error("Font not found. Pass --font with a path to DejaVuSans-Bold.ttf.")
    render(arguments.font)
