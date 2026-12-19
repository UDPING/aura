"""Compare renders, optionally checking regions expected to stay fixed. Requires Pillow."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps


def flatten(path, ground):
    with Image.open(path) as source:
        im = ImageOps.exif_transpose(source).convert("RGBA")
        base = Image.new("RGBA", im.size, ground)
        return Image.alpha_composite(base, im).convert("RGB")


def rectangle(spec, size):
    x, y, width, height = spec
    if min(x, y) < 0 or min(width, height) <= 0 or x + width > size[0] or y + height > size[1]:
        raise ValueError("Region must have positive dimensions and fit inside the capture")
    return x, y, x + width, y + height


def measure(delta, threshold, origin):
    histogram = delta.histogram()
    changed = sum(histogram[threshold + 1:])
    bounds = delta.point(lambda v: 255 if v > threshold else 0).getbbox()
    if bounds:
        bounds = [v + origin[i % 2] for i, v in enumerate(bounds)]
    return {
        "origin_xy": origin,
        "size_wh": delta.size,
        "threshold": threshold,
        "pixels_above_threshold": changed,
        "percent_above_threshold": round(100 * changed / (delta.width * delta.height), 5),
        "peak_channel_delta": delta.getextrema()[1],
        "bounds_ltrb_exclusive": bounds,
    }


def difference(a, b, threshold, origin, fixed):
    # Include color-only changes that disappear in grayscale.
    r, g, blue = ImageChops.difference(a, b).split()
    delta = ImageChops.lighter(ImageChops.lighter(r, g), blue)
    stats = measure(delta, threshold, origin)
    if fixed:
        stats["fixed_regions"] = [
            measure(delta.crop(box), threshold, box[:2]) for box in fixed
        ]
        stats["fixed_regions_pass"] = all(
            region["pixels_above_threshold"] == 0 for region in stats["fixed_regions"]
        )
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
    p.add_argument("--fixed", type=int, nargs=4, action="append", metavar=("X", "Y", "W", "H"),
                   help="With --diff, fail if this full-capture region changes above threshold. Repeatable.")
    p.add_argument("--threshold", type=int, default=None,
                   help="with --diff, count pixels with max RGB difference above this value (default 0)")
    args = p.parse_args()
    if not 120 <= args.width <= 1024 or len(args.images) > 6:
        p.error("Use a preview width of 120–1024 and at most six captures")
    if args.output.exists() or args.output.suffix.lower() != ".png":
        p.error("Choose a new PNG path for the proof")
    if not args.output.parent.is_dir():
        p.error("The output folder must exist")
    if args.threshold is not None and (not args.diff or not 0 <= args.threshold <= 255):
        p.error("--threshold requires --diff and an integer from 0 to 255")
    if args.fixed and (not args.diff or args.crop):
        p.error("--fixed needs --diff and full captures without --crop")
    try:
        originals = [flatten(path, args.ground) for path in args.images]
        if args.diff and (len(originals) != 2 or originals[0].size != originals[1].size):
            p.error("Difference view needs two matching capture sizes")
        origin = (0, 0)
        if args.crop:
            origin = tuple(args.crop[:2])
            originals = [im.crop(rectangle(args.crop, im.size)) for im in originals]
        if args.diff:
            fixed = [rectangle(spec, originals[0].size) for spec in args.fixed or []]
            heat, stats = difference(*originals, args.threshold or 0, origin, fixed)
    except (OSError, ValueError) as error:
        p.error(str(error))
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
    try:
        with args.output.open("xb") as target:
            sheet.save(target, "PNG")
    except OSError as error:
        p.error(str(error))
    if args.diff:
        print(json.dumps(stats))
        if stats.get("fixed_regions_pass") is False:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
