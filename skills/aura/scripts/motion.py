"""Sample a local UI recording by cumulative visual change. Requires ffmpeg, ffprobe and Pillow."""
import argparse
import bisect
import json
import math
import subprocess
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageStat


def timestamps(path):
    info = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames",
        "-show_entries", "frame=best_effort_timestamp_time", "-of", "json", str(path)
    ])
    times = [float(f["best_effort_timestamp_time"]) for f in json.loads(info)["frames"]]
    if len(times) < 2 or any(b <= a for a, b in zip(times, times[1:])):
        raise ValueError("Need at least two frames with increasing timestamps")
    return [s - times[0] for s in times]


def frames(path, crop, first, last):
    filters = [f"trim=start_frame={first}:end_frame={last}"]
    if crop:
        x, y, w, h = crop
        filters.append(f"crop={w}:{h}:{x}:{y}:exact=1")
    filters.extend(["scale=288:240:force_original_aspect_ratio=decrease",
                    "pad=288:240:(ow-iw)/2:(oh-ih)/2:color=0x141619"])
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-map", "0:v:0",
           "-vf", ",".join(filters), "-fps_mode", "passthrough",
           "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    size = 288 * 240 * 3
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        for _ in range(last - first):
            data = proc.stdout.read(size)
            if len(data) != size:
                raise ValueError("Frame count disagrees with timestamps")
            yield Image.frombytes("RGB", (288, 240), data)
        if proc.wait():
            raise ValueError("Video decode failed")


def analyze(args):
    path = args.video.resolve(strict=True)
    times = timestamps(path)
    start, end = args.window or (0, times[-1])
    if not (math.isfinite(end) and 0 <= start < end):
        raise ValueError("Use a positive interval in seconds")
    first = bisect.bisect_left(times, start)
    last = bisect.bisect_right(times, end)
    if last - first < 2:
        raise ValueError("Window contains fewer than two frames")
    if args.crop:
        x, y, w, h = args.crop
        if min(x, y) < 0 or min(w, h) <= 0:
            raise ValueError("Invalid crop")
        probe = subprocess.check_output(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path),
                                         "-map", "0:v:0", "-frames:v", "1", "-f", "image2pipe",
                                         "-vcodec", "png", "-"])
        from io import BytesIO
        with Image.open(BytesIO(probe)) as im:
            if x+w > im.width or y+h > im.height:
                raise ValueError("Crop extends outside the frame")
    times = times[first:last]
    previous = None
    changes = [0.0]
    for frame in frames(path, args.crop, first, last):
        if previous is not None:
            r, g, b = ImageChops.difference(frame, previous).split()
            delta = ImageChops.lighter(ImageChops.lighter(r, g), b)
            changes.append(ImageStat.Stat(delta.point(lambda v: max(0, v-10))).mean[0])
        previous = frame
    total = sum(changes)
    if not total:
        raise ValueError("No visible change above the noise floor")
    cumulative = []
    value = 0
    for change in changes:
        value += change
        cumulative.append(value)
    indices = [0] + [bisect.bisect_left(cumulative, total*f) for f in (.1, .5, .9)] + [len(times)-1]
    result = dict(frames=len(times), seconds=[round(times[i], 4) for i in indices],
                  peak_seconds=round(times[changes.index(max(changes))], 4))
    if args.output:
        sheet = Image.new("RGB", (1440, 360), "#0e1117")
        draw = ImageDraw.Draw(sheet)
        for i, frame in enumerate(frames(path, args.crop, first, last)):
            for j, index in enumerate(indices):
                if i == index:
                    sheet.paste(frame, (288*j, 36))
                    label = ("Start", "10%", "50%", "90%", "End")[j]
                    draw.text((288*j+12, 10), f"{label}    {times[i]:.3f} s", fill="white")
        peak = max(changes)
        for t, change in zip(times, changes):
            x = round((t-times[0])/(times[-1]-times[0])*1439)
            draw.line((x, 349, x, 349-64*change/peak), fill="#a8d7ff")
        with args.output.open("xb") as target:
            sheet.save(target, "PNG")
    print(json.dumps(result))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--window", nargs=2, type=float, metavar=("START", "END"))
    parser.add_argument("--crop", nargs=4, type=int, metavar=("X", "Y", "W", "H"))
    parser.add_argument("-o", "--output", type=Path, help="New PNG contact sheet")
    options = parser.parse_args()
    try:
        analyze(options)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
