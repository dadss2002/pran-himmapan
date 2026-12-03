#!/usr/bin/env python3
"""Import a PixelLab character whose animations have per-direction canvases (v3 custom clips).

Same output as tools/import_monster.py (<anim>_<dir>.png strips + manifest.json in the wolf's format),
but each animation sheet is a `join character:<id>:<dir>:<anim> x5 --as rows` (rows S, SE, E, NE, N).
v3 stores each direction on its own canvas (e.g. 64, 64, 64, 68, 68); `join` pads the smaller ones
centred horizontally but on the BOTTOM edge. --canvas gives the native sizes so they are re-centred
vertically too (the character is centred in its v3 canvas).

Big canvases (6 frames x 172 px > 1024) use --grid with one `inspect` sheet per direction.

  python3 tools/import_char_v3.py assets/monsters/naga --cell 48 --pose pose.png \
      --anim run=run.png:6:64,64,64,68,68 --anim attack=atk.png:8:64,64,64,68,68 --fps run=12 attack=12
"""
import argparse
import json
import os

from PIL import Image

BG = (31, 37, 44)
GEN = ["south", "south-east", "east", "north-east", "north"]
MIRROR = {"south-west": "south-east", "west": "east", "north-west": "north-east"}
ORDER = ["south", "south-east", "east", "north-east", "north", "north-west", "west", "south-west"]


def key(im):
    im = im.convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            if px[x, y][:3] == BG:
                px[x, y] = (0, 0, 0, 0)
    return im


def flip_strip(strip, c, frames):
    s = Image.new("RGBA", strip.size)
    for f in range(frames):
        s.paste(strip.crop((f * c, 0, (f + 1) * c, c)).transpose(Image.FLIP_LEFT_RIGHT), (f * c, 0))
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--cell", type=int, default=48)
    ap.add_argument("--pose", required=True)
    ap.add_argument("--anim", action="append", default=[])
    ap.add_argument("--fps", nargs="*", default=[])
    ap.add_argument("--grid", action="append", default=[],
                    help="name:frames:c1,..,c5:inspect_S.png,..,inspect_N.png (one inspect sheet per direction)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    c = a.cell
    man = {"directions": ORDER, "cell": {}, "fps": {"pose": 1}, "anchor": {}, "frames": {}}
    fps = dict(f.split("=") for f in a.fps)

    sheet = Image.open(a.pose)
    pose = key(sheet.crop((0, sheet.height - c, 5 * c, sheet.height)))
    cells = {d: pose.crop((i * c, 0, (i + 1) * c, c)) for i, d in enumerate(GEN)}
    for d, src in MIRROR.items():
        cells[d] = cells[src].transpose(Image.FLIP_LEFT_RIGHT)
    for d in ORDER:
        cells[d].save(os.path.join(a.out, f"pose_{d}.png"))
    bb = cells["south"].getbbox()
    man["cell"]["pose"] = [c, c]
    man["anchor"]["pose"] = [c // 2, bb[3] - 2]
    man["frames"]["pose"] = {d: 1 for d in ORDER}

    for spec in a.anim:
        name, rest = spec.split("=", 1)
        path, frames, canv = rest.rsplit(":", 2)
        frames = int(frames)
        canv, _, first = canv.partition("@")  # @<row>: this clip's 5 rows start at that row (rows joined as one sheet)
        canv = [int(v) for v in canv.split(",")]
        C = max(canv)
        sheet = Image.open(path)
        top = sheet.height - (sheet.height // C) * C + int(first or 0) * C if first else sheet.height - 5 * C
        grid = key(sheet.crop((0, top, sheet.width, top + 5 * C)))
        strips = {}
        for i, d in enumerate(GEN):
            lift = (C - canv[i]) // 2  # bottom-padded by join -> centre it
            strip = Image.new("RGBA", (frames * C, C))
            row = grid.crop((0, i * C, frames * C, (i + 1) * C))
            strip.paste(row, (0, -lift))
            strips[d] = strip
        for d, src in MIRROR.items():
            strips[d] = flip_strip(strips[src], C, frames)
        for d in ORDER:
            strips[d].save(os.path.join(a.out, f"{name}_{d}.png"))
        f0 = strips["south"].crop((0, 0, C, C)).getbbox()
        man["cell"][name] = [C, C]
        man["anchor"][name] = [C // 2, f0[3] - 2]
        man["fps"][name] = int(fps.get(name, 12))
        man["frames"][name] = {d: frames for d in ORDER}
    # Big canvases (boss): one `inspect character:<id>:<dir>:<anim>` sheet per direction, frames in a grid
    # with an 18 px label strip above each row of cells.
    for spec in a.grid:
        name, frames, canv, paths = spec.split(":", 3)
        frames = int(frames)
        canv = [int(v) for v in canv.split(",")]
        paths = paths.split(",")
        C = max(canv)
        strips = {}
        for i, d in enumerate(GEN):
            c, im = canv[i], Image.open(paths[i])
            cols = im.width // c
            assert im.height == -(-frames // cols) * (c + 18), (paths[i], im.size, c)
            strip = Image.new("RGBA", (frames * C, C))
            off = (C - c) // 2
            for f in range(frames):
                x, y = (f % cols) * c, (f // cols) * (c + 18) + 18
                strip.paste(key(im.crop((x, y, x + c, y + c))), (f * C + off, off))
            strips[d] = strip
        for d, src in MIRROR.items():
            strips[d] = flip_strip(strips[src], C, frames)
        for d in ORDER:
            strips[d].save(os.path.join(a.out, f"{name}_{d}.png"))
        f0 = strips["south"].crop((0, 0, C, C)).getbbox()
        man["cell"][name] = [C, C]
        man["anchor"][name] = [C // 2, f0[3] - 2]
        man["fps"][name] = int(fps.get(name, 12))
        man["frames"][name] = {d: frames for d in ORDER}
    with open(os.path.join(a.out, "manifest.json"), "w") as f:
        json.dump(man, f, indent=1)
    print(a.out, "anims", {k: v for k, v in man["cell"].items()}, "anchors", man["anchor"])


if __name__ == "__main__":
    main()
