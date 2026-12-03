#!/usr/bin/env python3
"""Numbered review sheet for imported characters (assets/monsters/<id> or assets/npcs/<id>).

Each block: N. <id>, then the 8 poses, then every animation as rows (S, E, N, W) at 2x on a mid-grey
backdrop, so off-model frames, wrong facings and mirrored sides are easy to see.
  python3 tools/dec_art_review.py [--only hurt,death] docs/preview/dec-art/A1_monsters.png assets/monsters/naga_hatchling ...
"""
import json
import os
import sys

from PIL import Image, ImageDraw

BG = (70, 78, 70, 255)
S = 2
ROWS = ["south", "east", "north"]  # west = mirrored east


def block(path, n, only=None):
    m = json.load(open(os.path.join(path, "manifest.json")))
    parts = []
    c = m["cell"]["pose"][0]
    pose = Image.new("RGBA", (8 * c, c))
    for i, d in enumerate(m["directions"]):
        pose.paste(Image.open(os.path.join(path, f"pose_{d}.png")), (i * c, 0))
    parts.append(("pose S SE E NE N NW W SW", pose))
    for anim in m["frames"]:
        if anim == "pose" or (only and anim not in only):
            continue
        for d in ROWS:
            parts.append((f"{anim} {d} ({m['frames'][anim][d]}f)", Image.open(os.path.join(path, f"{anim}_{d}.png"))))
    w = max(p.width for _, p in parts) * S + 10
    h = 16 + sum(p.height * S + 12 for _, p in parts)
    out = Image.new("RGBA", (w, h), BG)
    dr = ImageDraw.Draw(out)
    dr.text((4, 2), f"{n}. {os.path.basename(path)}", fill=(255, 255, 160, 255))
    y = 16
    for label, p in parts:
        dr.text((4, y), label, fill=(220, 220, 220, 255))
        big = p.resize((p.width * S, p.height * S), Image.NEAREST)
        out.alpha_composite(big, (4, y + 10))
        y += p.height * S + 12
    return out


def main():
    args = sys.argv[1:]
    only = None
    if args[0] == "--only":  # e.g. --only hurt,death
        only, args = set(args[1].split(",")), args[2:]
    dst, dirs = args[0], args[1:]
    blocks = [block(p, i + 1, only) for i, p in enumerate(dirs)]
    w = max(b.width for b in blocks)
    sheet = Image.new("RGBA", (w, sum(b.height + 6 for b in blocks)), (30, 30, 30, 255))
    y = 0
    for b in blocks:
        sheet.paste(b, (0, y))
        y += b.height + 6
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    sheet.convert("RGB").save(dst, optimize=True)
    print(dst, sheet.size)


if __name__ == "__main__":
    main()
