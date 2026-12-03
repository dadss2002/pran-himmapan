"""Fit style-variant tiles (create_tiles_pro sheet, 32 px cells) to their Wang set's full tile (0 gen):
shift each tile's median colour to the base tile's median, then snap every pixel to the nearest colour of the
palette JSON (all ramps). An edge line (outer 2 px) whose mean colour differs sharply from the line inside it (a drawn seam)
is replaced by that inner line.  python3 -I match_var.py VARSHEET.png BASE_SHEET.png BX,BY PALETTE.json OUT.png [MOCK.png]"""
import sys, json, random
from PIL import Image
var = Image.open(sys.argv[1]).convert('RGBA')
bx, by = (int(v) for v in sys.argv[3].split(','))
base = Image.open(sys.argv[2]).convert('RGBA').crop((bx, by, bx + 32, by + 32))
pal = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for k, v in json.load(open(sys.argv[4])).items() if k != '_doc' for c in v]
def mean(im):   # per-channel median: an object on the tile does not drag the ground colour
    px = [im.getpixel((x, y)) for y in range(im.height) for x in range(im.width)]
    return [sorted(p[i] for p in px)[len(px) // 2] for i in range(3)]
bm = mean(base)
near = lambda c: min(pal, key=lambda p: sum((p[i] - c[i]) ** 2 for i in range(3)))
out = Image.new('RGBA', var.size)
for ty in range(var.height // 32):
    for tx in range(var.width // 32):
        t = var.crop((tx * 32, ty * 32, tx * 32 + 32, ty * 32 + 32))
        px = t.load()
        def line(i, horiz):
            q = [px[k, i] if horiz else px[i, k] for k in range(32)]
            return [sum(c[j] for c in q) / 32 for j in range(3)]
        for h in (True, False):   # seam lines up to 2 px wide at each edge
            for e, f in ((30, 29), (31, 30), (1, 2), (0, 1)):
                if sum(abs(u - v) for u, v in zip(line(e, h), line(f, h))) > 30:
                    for k in range(32):
                        if h: px[k, e] = px[k, f]
                        else: px[e, k] = px[f, k]
        tm = mean(t); d = [bm[i] - tm[i] for i in range(3)]
        for y in range(32):
            for x in range(32):
                r, g, b, a = px[x, y]
                px[x, y] = near((r + d[0], g + d[1], b + d[2])) + (255,)
        out.paste(t, (tx * 32, ty * 32))
out.save(sys.argv[5])
if len(sys.argv) > 6:
    n = (var.width // 32) * (var.height // 32); c = Image.new('RGBA', (320, 128)); random.seed(1)
    for y in range(4):
        for x in range(10):
            i = (y * 10 + x) % n
            c.paste(base if (x + y) % 2 else out.crop(((i % 8) * 32, (i // 8) * 32, (i % 8) * 32 + 32, (i // 8) * 32 + 32)), (x * 32, y * 32))
    c.resize((640, 256), Image.NEAREST).save(sys.argv[6])
