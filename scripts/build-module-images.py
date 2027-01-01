# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow==12.0.0"]
# ///
"""Build the annotated panel images in images/ from the base photos.

Usage, from any folder:

    uv run scripts/build-module-images.py            Build all images
    uv run scripts/build-module-images.py NAME ...   Build only the named images

The data is in module-images.json, next to this script:

- photos:  base photos in images/. All coordinates are pixels in the base photo.
- regions: named polygons, for example the outline of a submodule.
- images:  one entry for each output image.
    photo     Name of the base photo.
    crop      [left, top, right, bottom]
    height    Height of the cropped photo in the output image, in pixels.
    focus     Region that stays bright. The area outside it becomes darker.
    outlines  List of {region, color, label, at}. "at" is the center of the label.
    callouts  List of {text, side, targets, y}. "side" is "left" or "right".
              A target is a circle [x, y, radius] or a box [left, top, right, bottom].
              "y" is optional. It moves the text up or down.
              "line_to": "first" is optional. Only the first target then gets a line.
    marks     List of {text, at}: short text on the photo, for example an index number.
"""

import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SCRIPT_DIR = Path(__file__).resolve().parent
IMAGE_DIR = SCRIPT_DIR.parent / "images"

OVERSAMPLE = 2  # Draw at a larger size, then reduce, for smooth lines.
FONT_SIZE = 20
LINE_WIDTH = 2.5
MARGIN_PADDING = 12
LEADER_LENGTH = 24  # Shortest line between the callout text and the photo.
DIM = 0.6  # Opacity of the black layer outside the focus region.

MARGIN_COLOR = "#0d1117"  # Dark mode: a dark background with light text.
TEXT_COLOR = "#e6edf3"
CALLOUT_COLOR = "#ff7a1a"
JPEG_OPTIONS = {"quality": 88, "subsampling": 0, "optimize": True}


def text_size(font, text):
    left, top, right, bottom = font.getbbox(text)
    return right - left, bottom - top


def draw_text_box(draw, center, text, font, color):
    """Draw light text on a dark box with a colored edge."""
    width, _ = text_size(font, text)
    x, y = center
    half_width = width / 2 + font.size * 0.4
    half_height = font.size * 0.7
    draw.rounded_rectangle(
        (x - half_width, y - half_height, x + half_width, y + half_height),
        radius=font.size * 0.3, fill="#101418", outline=color, width=round(font.size / 10))
    draw.text((x, y), text, font=font, fill="white", anchor="mm")


def target_center(target):
    if len(target) == 3:
        return target[0], target[1]
    left, top, right, bottom = target
    return (left + right) / 2, (top + bottom) / 2


def edge_point(target, start):
    """Return the point on the edge of the target where a line from start stops."""
    center_x, center_y = target_center(target)
    delta_x, delta_y = start[0] - center_x, start[1] - center_y
    if len(target) == 3:
        ratio = target[2] / max((delta_x**2 + delta_y**2) ** 0.5, 1e-6)
    else:
        half_width, half_height = (target[2] - target[0]) / 2, (target[3] - target[1]) / 2
        ratio = min(half_width / abs(delta_x) if delta_x else float("inf"),
                    half_height / abs(delta_y) if delta_y else float("inf"))
    ratio = min(ratio, 1)
    return center_x + delta_x * ratio, center_y + delta_y * ratio


def place_labels(callouts, to_y, gap, limit):
    """Return the y position of each callout text, without overlaps."""
    def wanted(callout):
        if "y" in callout:
            return to_y(callout["y"])
        centers = [target_center(target)[1] for target in callout["targets"]]
        return to_y(sum(centers) / len(centers))

    placed = []
    previous = -gap / 2
    for callout in sorted(callouts, key=wanted):
        previous = max(wanted(callout), previous + gap)
        placed.append((callout, previous))
    if placed and placed[-1][1] > limit - gap / 2:
        raise SystemExit(f"No space for the callout: {placed[-1][0]['text']}")
    return placed


def build(spec, photos, regions):
    left, top, right, bottom = spec["crop"]
    scale = spec["height"] * OVERSAMPLE / (bottom - top)
    size = round((right - left) * scale), round((bottom - top) * scale)
    with Image.open(IMAGE_DIR / photos[spec["photo"]]) as source:
        photo = source.convert("RGB").resize(size, Image.LANCZOS, box=(left, top, right, bottom))

    def on_photo(point):
        return (point[0] - left) * scale, (point[1] - top) * scale

    if "focus" in spec:
        mask = Image.new("L", size, round(255 * DIM))
        ImageDraw.Draw(mask).polygon([on_photo(p) for p in regions[spec["focus"]]], fill=0)
        photo.paste("black", (0, 0), mask)

    font = ImageFont.load_default(FONT_SIZE * OVERSAMPLE)
    line = round(LINE_WIDTH * OVERSAMPLE)

    draw = ImageDraw.Draw(photo)
    for outline in spec.get("outlines", []):
        points = [on_photo(p) for p in regions[outline["region"]]]
        draw.line(points + points[:2], fill=outline["color"], width=line * 2, joint="curve")
    for outline in spec.get("outlines", []):
        if "label" in outline:
            draw_text_box(draw, on_photo(outline["at"]), outline["label"], font, outline["color"])
    for mark in spec.get("marks", []):
        draw_text_box(draw, on_photo(mark["at"]), mark["text"], font, CALLOUT_COLOR)

    callouts = spec.get("callouts", [])
    padding, leader = MARGIN_PADDING * OVERSAMPLE, LEADER_LENGTH * OVERSAMPLE
    margins = {}
    for side in ("left", "right"):
        widths = [text_size(font, c["text"])[0] for c in callouts if c["side"] == side]
        margins[side] = round(max(widths) + padding * 2 + leader) if widths else 0

    canvas = Image.new("RGB", (margins["left"] + size[0] + margins["right"], size[1]), MARGIN_COLOR)
    canvas.paste(photo, (margins["left"], 0))
    draw = ImageDraw.Draw(canvas)

    def on_canvas(target):
        x, y = on_photo(target[:2])
        if len(target) == 3:
            return [x + margins["left"], y, target[2] * scale]
        x2, y2 = on_photo(target[2:])
        return [x + margins["left"], y, x2 + margins["left"], y2]

    for side in ("left", "right"):
        on_side = [c for c in callouts if c["side"] == side]
        for callout, y in place_labels(
                on_side, lambda value: (value - top) * scale, font.size * 1.5, size[1]):
            width, _ = text_size(font, callout["text"])
            if side == "left":
                anchor, text_x = "rm", margins["left"] - leader
                start = text_x + padding / 2, y
            else:
                anchor, text_x = "lm", margins["left"] + size[0] + leader
                start = text_x - padding / 2, y
            draw.text((text_x, y), callout["text"], font=font, fill=TEXT_COLOR, anchor=anchor)
            for index, target in enumerate(map(on_canvas, callout["targets"])):
                if len(target) == 3:
                    x, center_y, radius = target
                    draw.ellipse((x - radius, center_y - radius, x + radius, center_y + radius),
                                 outline=CALLOUT_COLOR, width=line)
                else:
                    draw.rounded_rectangle(target, radius=line * 2, outline=CALLOUT_COLOR, width=line)
                if index == 0 or callout.get("line_to") != "first":
                    draw.line([start, edge_point(target, start)], fill=CALLOUT_COLOR, width=line)

    canvas = canvas.resize((canvas.width // OVERSAMPLE, canvas.height // OVERSAMPLE), Image.LANCZOS)
    path = IMAGE_DIR / f"{spec['name']}.jpg"
    canvas.save(path, **JPEG_OPTIONS)
    print(f"{path.name}: {canvas.width} x {canvas.height}, {path.stat().st_size // 1024} KB")


def main(names):
    data = json.loads((SCRIPT_DIR / "module-images.json").read_text(encoding="utf-8"))
    unknown = set(names) - {spec["name"] for spec in data["images"]}
    if unknown:
        raise SystemExit(f"Not in module-images.json: {', '.join(sorted(unknown))}")
    for spec in data["images"]:
        if not names or spec["name"] in names:
            build(spec, data["photos"], data["regions"])


if __name__ == "__main__":
    main(sys.argv[1:])
