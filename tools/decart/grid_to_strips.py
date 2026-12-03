"""Turn a workbench `join <anim> <anim> --as sheet --columns C` result (label strip on top, frames of each
animation in order) into one horizontal strip per animation, transparent where the sheet background #1f252c is.
python3 -I grid_to_strips.py SHEET.png CELL COLS FRAMES OUT1.png [OUT2.png ...]"""
import sys
from PIL import Image
src, cell, cols, frames = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
im = Image.open(src).convert('RGBA'); strip = im.height % cell
for a, out in enumerate(sys.argv[5:]):
    s = Image.new('RGBA', (cell * frames, cell))
    for f in range(frames):
        i = a * frames + f; x, y = (i % cols) * cell, strip + (i // cols) * cell
        c = im.crop((x, y, x + cell, y + cell))
        c.putdata([(0, 0, 0, 0) if p[:3] == (31, 37, 44) else p for p in c.getdata()])
        s.paste(c, (f * cell, 0))
    s.save(out); print(out, s.size)
