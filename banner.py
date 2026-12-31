#!/usr/bin/env python3
"""Make the picture of a pack section from a GIF or a still PNG, and print the block "Banner".

python -I tools/packformat/banner.py <picture.gif|picture.png> <out.png>

The output PNG has the frames one below the other, and in more columns if one is too high. Pillow is necessary. Each pixel and each duration stays exact if the
format can hold it. If not, the tool prints what it changed.
"""

from __future__ import annotations

import argparse
import io
import json
import math
import site
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    # `python -I` removes the user site folder from the path. Pillow is frequently there.
    sys.path.append(site.getusersitepackages())
    try:
        from PIL import Image
    except ImportError:
        raise SystemExit("banner: Pillow is not installed. Run `python -m pip install Pillow`.")

WIDTH = 160
HEIGHTS = (16, 34, 52)
MAX_SIDE = 8192
MAX_FRAMES = 512
MIN_RATE, MAX_RATE = 0.1, 60.0
# The maximum change of the duration of a frame, if the durations have no common step: 50 ms and a quarter of the duration.
MAX_SHIFT, MAX_SHIFT_PART = 50, 0.25
SIZES = ", ".join(f"{WIDTH}x{h}" for h in HEIGHTS[:-1]) + f" or {WIDTH}x{HEIGHTS[-1]}"


class Refuse(Exception):
    """The input cannot make a correct picture."""


def load(path):
    """The frames of the file as RGBA pictures, and the duration of each frame in ms."""
    try:
        with Image.open(path) as image:
            return read_frames(path, image)
    except OSError as error:
        raise Refuse(f"Cannot read {path}: {error}. Use a GIF or a still PNG.")


def read_frames(path, image):
    if image.format not in ("GIF", "PNG"):
        raise Refuse(f"{path} is a {image.format} file. Use a GIF or a still PNG.")
    count = getattr(image, "n_frames", 1)
    if image.format == "PNG" and count > 1:
        raise Refuse(f"{path} is an animated PNG. Use a GIF or a still PNG.")
    frames, durations = [], []
    for index in range(count):
        image.seek(index)
        frames.append(clear_hidden(image.convert("RGBA")))
        durations.append(int(round(image.info.get("duration", 0))))
    return frames, durations


def clear_hidden(frame):
    """A fully transparent pixel has no colour. Make all of them equal."""
    mask = frame.getchannel("A").point(lambda a: 255 if a == 0 else 0)
    frame.paste((0, 0, 0, 0), (0, 0), mask)
    return frame


def reduce(frame, scale):
    return frame.resize((frame.width // scale, frame.height // scale), Image.Resampling.NEAREST)


def is_blocks(frame, scale):
    return reduce(frame, scale).resize(frame.size, Image.Resampling.NEAREST).tobytes() == frame.tobytes()


def largest_scale(frames):
    """The largest integer scale at which each frame is exact pixel blocks."""
    common = math.gcd(*frames[0].size)
    for scale in range(common, 1, -1):
        if common % scale == 0 and all(is_blocks(frame, scale) for frame in frames):
            return scale
    return 1


def note(text):
    print(f"banner: {text}", file=sys.stderr)


def detail(scale):
    """The file pixels for one GUI pixel, for art with parts finer than a GUI pixel. With 2 the parts change their width on the screen."""
    return next((keep for keep in (3, 2) if scale % keep == 0), scale)


def native(frames):
    """The frames at their correct size, or at a small multiple of it if they have finer parts."""
    width, height = frames[0].size
    largest = largest_scale(frames)
    # A picture with large flat areas is also exact blocks at a divisor of the largest scale.
    scale = width // WIDTH
    if width % WIDTH == 0 and scale > 0 and largest % scale == 0 and height // scale in HEIGHTS:
        return [reduce(frame, scale) for frame in frames]
    if width % WIDTH == 0 and height % scale == 0 and height // scale in HEIGHTS:
        keep = detail(scale)
        note(f"Some parts are finer than one pixel of a {WIDTH}x{height // scale} picture. "
             f"The PNG has {WIDTH * keep}x{height // scale * keep} px for a frame.")
        return [reduce(frame, scale // keep) for frame in frames]
    raise Refuse(f"The picture is {width // largest}x{height // largest} px (file {width}x{height}, "
                 f"scale {largest}). Draw it at {SIZES}, or enlarge one of these sizes by an integer.")


def near_step(durations, limit):
    """The longest step in ms that changes no duration by more than the maximum, or None."""
    for step in range(int(max(durations)), math.ceil(1000 / MAX_RATE) - 1, -1):
        shown = [max(1, round(duration / step)) * step for duration in durations]
        if all(abs(new - old) <= min(MAX_SHIFT, old * MAX_SHIFT_PART) for new, old in zip(shown, durations)):
            return step if sum(shown) // step <= limit else None
    return None


def timeline(frames, durations):
    """The frames at one equal step, and the frame rate. A still picture has no rate."""
    if len(frames) == 1:
        return frames, None
    if min(durations) <= 0:
        raise Refuse("A frame has no duration. Give each frame a duration.")
    step = math.gcd(*durations)
    width, height = frames[0].size
    limit = min(MAX_FRAMES, (MAX_SIDE // height) * (MAX_SIDE // width))
    if 1000 / step > MAX_RATE or sum(durations) // step > limit:
        near = near_step(durations, limit)
        if near is not None:
            shown = [max(1, round(duration / near)) * near for duration in durations]
            note(f"The durations have no usable common step. The step is {near} ms, and a frame changes by "
                 f"{max(abs(new - old) for new, old in zip(shown, durations))} ms at most.")
            step, durations = near, shown
    rate = 1000 / step
    if not MIN_RATE <= rate <= MAX_RATE:
        raise Refuse(f"The common step of the frame durations is {step} ms ({rate:g} frames a second). "
                     f"The limits are {MIN_RATE:g} to {MAX_RATE:g} frames a second. "
                     f"Use durations with a longer common step, for example 40 ms.")
    count = sum(durations) // step
    if count > limit:
        raise Refuse(f"The animation needs {count} frames. The limit for a height of {frames[0].height} px "
                     f"is {limit}. Use fewer frames.")
    out = [frame for frame, duration in zip(frames, durations) for _ in range(duration // step)]
    return out, int(rate) if rate.is_integer() else round(rate, 4)


def strip(frames):
    """The frames down the first column, then the next column to the right. The fewest columns apply."""
    width, height = frames[0].size
    columns = math.ceil(len(frames) / (MAX_SIDE // height))
    in_column = math.ceil(len(frames) / columns)
    out = Image.new("RGBA", (width * columns, height * in_column))
    for index, frame in enumerate(frames):
        out.paste(frame, (index // in_column * width, index % in_column * height))
    return out


def png(image, **options):
    buffer = io.BytesIO()
    image.save(buffer, "PNG", optimize=True, **options)
    return buffer.getvalue()


def palette_png(image):
    """The picture as a palette PNG, or None if it has more than 256 colours."""
    used = image.getcolors(256)
    if used is None:
        return None
    colors = sorted((color for _, color in used), key=lambda c: (c[3], c))
    index = {bytes(color): i for i, color in enumerate(colors)}
    raw = image.tobytes()
    data = bytes(index[raw[i:i + 4]] for i in range(0, len(raw), 4))
    out = Image.frombytes("P", image.size, data)
    out.putpalette([channel for color in colors for channel in color[:3]])
    options = {}
    if colors[0][3] < 255:
        options["transparency"] = bytes(color[3] for color in colors)
    encoded = png(out, **options)
    exact = Image.open(io.BytesIO(encoded)).convert("RGBA").tobytes() == raw
    return encoded if exact else None


def encode(image):
    """The smaller of the palette PNG and the RGBA PNG."""
    return min((data for data in (palette_png(image), png(image)) if data is not None), key=len)


def texture_path(out):
    """The path after assets/<pack>/, or None."""
    parts = Path(out).resolve().parts
    for i in range(len(parts) - 3, -1, -1):
        if parts[i] == "assets":
            return "/".join(parts[i + 2:])
    return None


def convert(source, out):
    """Write the picture to `out`. Return the block "Banner"."""
    if Path(out).suffix.lower() != ".png":
        raise Refuse(f"The output {out} is not a .png file. Give a name that ends with .png.")
    frames, durations = load(source)
    frames, rate = timeline(native(frames), durations)
    data = encode(strip(frames))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_bytes(data)
    banner = {"Texture": texture_path(out) or Path(out).name}
    if rate is not None:
        banner["Frames"] = len(frames)
        banner["FrameRate"] = rate
    return banner


def main(argv=None):
    parser = argparse.ArgumentParser(description="Make the picture of a pack section and print the block Banner.")
    parser.add_argument("source", help="a GIF or a still PNG")
    parser.add_argument("out", help="the PNG to write, usually assets/<pack>/textures/gui/tab/<name>.png")
    args = parser.parse_args(argv)
    try:
        banner = convert(args.source, args.out)
    except (Refuse, OSError) as error:
        print(f"banner: {error}", file=sys.stderr)
        return 1
    if texture_path(args.out) is None:
        print("banner: the output is not in assets/<pack>/. Move the PNG there and correct Texture.", file=sys.stderr)
    print('"Banner": ' + json.dumps(banner, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
