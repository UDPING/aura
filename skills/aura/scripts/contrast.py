"""Check opaque sRGB ink on a solid color or a rendered background without text."""
import argparse
import json
import re
from pathlib import Path


def linear(v):
    v /= 255
    return v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4


CHANNEL = [linear(v) for v in range(256)]


def luminance(rgb):
    r, g, b = rgb
    return .2126 * CHANNEL[r] + .7152 * CHANNEL[g] + .0722 * CHANNEL[b]


def color(value):
    if not re.fullmatch("#?[0-9a-fA-F]{6}", value):
        raise argparse.ArgumentTypeError("Use six sRGB hex digits")
    return bytes.fromhex(value.lstrip("#"))


def pixels(args):
    if not args.image:
        yield args.background, None
        return
    from PIL import Image, ImageOps
    with Image.open(args.image) as original:
        im = ImageOps.exif_transpose(original)
        x, y, w, h = args.crop or (0, 0, *im.size)
        if min(x, y) < 0 or min(w, h) <= 0 or x+w > im.width or y+h > im.height:
            raise ValueError("Crop must fit inside the background")
        im = im.crop((x, y, x+w, y+h)).convert("RGBA")
        if im.getchannel("A").getextrema()[0] < 255:
            raise ValueError("Composite the background on its intended surface first")
        rgb = im.convert("RGB")
        for j in range(h):
            for i in range(w):
                yield rgb.getpixel((i, j)), (x+i, y+j)


def check(args):
    fg = luminance(args.ink) + .05
    lowest, count, failed = 22, 0, 0
    for rgb, point in pixels(args):
        bg = luminance(rgb) + .05
        ratio = max(fg, bg) / min(fg, bg)
        if ratio < lowest:
            lowest, where, worst = ratio, point, rgb
        count += 1
        failed += ratio < args.target
    return dict(minimum_ratio=round(lowest, 5), target=args.target, passes=failed == 0,
                below_target=failed, sampled=count, worst_xy=where,
                background="#" + bytes(worst).hex())


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("ink", type=color)
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--background", type=color)
    group.add_argument("--image", type=Path)
    p.add_argument("--crop", type=int, nargs=4, metavar=("X", "Y", "W", "H"))
    p.add_argument("--target", type=float, default=4.5)
    opts = p.parse_args()
    if not 1 <= opts.target <= 21 or (opts.crop and not opts.image):
        p.error("Use a target from 1 to 21 and crop only with --image")
    try:
        report = check(opts)
    except (ImportError, OSError, ValueError) as error:
        p.error(str(error))
    print(json.dumps(report))
    raise SystemExit(0 if report["passes"] else 1)
