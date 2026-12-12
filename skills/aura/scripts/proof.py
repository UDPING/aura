"""Compare rendered screenshots at equal width. Requires Pillow."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps


def flatten(path, ground):
    with Image.open(path) as source:
        im = ImageOps.exif_transpose(source).convert("RGBA")
        base = Image.new("RGBA", im.size, ground)
        return Image.alpha_composite(base, im).convert("RGB")


def difference(a, b, threshold, origin):
    # Keep bright and dark changes equally visible, including color-only changes.
    r, g, blue = ImageChops.difference(a, b).split()
    delta = ImageChops.lighter(ImageChops.lighter(r, g), blue)
    histogram = delta.histogram()
    changed = sum(histogram[threshold + 1:])
    bounds = delta.point(lambda v: 255 if v > threshold else 0).getbbox()
    if bounds:
        bounds = [v + origin[i % 2] for i, v in enumerate(bounds)]
    stats = {
        "origin_xy": origin,
        "size_wh": a.size,
        "threshold": threshold,
        "pixels_above_threshold": changed,
        "percent_above_threshold": round(100 * changed / (a.width * a.height), 5),
        "peak_channel_delta": delta.getextrema()[1],
        "bounds_ltrb_exclusive": bounds,
    }
    return ImageOps.colorize(delta, "#0b111c", "#ffe4ab", "#408fe8"), stats


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("images", nargs="+", type=Path)
    p.add_argument("-o", "--output", required=True, type=Path)
    p.add_argument("--width", type=int, default=320, help="preview width in px")
    p.add_argument("--ground", choices=["black", "white"], default="white")
    p.add_argument("--diff", action="store_true", help="two identically sized captures only")
    p.add_argument("--crop", type=int, nargs=4, metavar=("X", "Y", "W", "H"),
                   help="inspect the same rectangle in each source, in capture pixels")
    p.add_argument("--threshold", type=int, default=None,
                   help="with --diff, count pixels with max RGB difference above this value (default 0)")
    args = p.parse_args()
    if not 120 <= args.width <= 1024 or len(args.images) > 6:
        p.error("Use a preview width of 120–1024 and at most six captures")
    if args.output.exists() or args.output.suffix.lower() != ".png":
        p.error("Choose a new PNG path for the proof")
    if args.threshold is not None and (not args.diff or not 0 <= args.threshold <= 255):
        p.error("--threshold requires --diff and an integer from 0 to 255")
    originals = [flatten(path, args.ground) for path in args.images]
    if args.diff and (len(originals) != 2 or originals[0].size != originals[1].size):
        p.error("Difference view needs two matching capture sizes")
    x = y = 0
    if args.crop:
        x, y, cw, ch = args.crop
        if min(x,y) < 0 or min(cw,ch) <= 0 or any(
                x+cw > im.width or y+ch > im.height for im in originals):
            p.error("Crop must have positive dimensions and fit inside every capture")
        originals = [im.crop((x,y,x+cw,y+ch)) for im in originals]
    if args.diff:
        heat, stats = difference(*originals, args.threshold or 0, (x, y))
    w, margin = args.width, 16
    columns = 4 if args.diff else 3
    rows = []
    for i, original in enumerate(originals):
        h = max(1, round(w * original.height / original.width))
        preview = original.resize((w, h), Image.Resampling.LANCZOS)
        value = preview.convert("L")
        views = [preview, value, value.filter(ImageFilter.GaussianBlur(min(w,h)*.027))]
        if args.diff:
            pair = Image.blend(*originals, .5) if i == 0 else heat
            views.append(pair.resize((w, h), Image.Resampling.LANCZOS))
        rows.append(views)
    sheet = Image.new("RGB", ((w+margin)*columns+margin,
                              sum(row[0].height+40 for row in rows)+margin), "#171b21")
    draw = ImageDraw.Draw(sheet)
    y = 0
    for i, views in enumerate(rows):
        titles = ["Color", "Gray", "Soft gray", "Overlay 50%" if i == 0 else "Difference"]
        for col, view in enumerate(views):
            x = margin+col*(w+margin)
            draw.text((x, y+14), f"{i+1} / {titles[col]}", fill="#e2ecfe")
            sheet.paste(view, (x, y+40))
        y += 40+views[0].height
    with args.output.open("xb") as target:
        sheet.save(target, "PNG")
    if args.diff:
        print(json.dumps(stats))


if __name__ == "__main__":
    main()
