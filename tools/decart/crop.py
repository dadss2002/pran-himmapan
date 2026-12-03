"""Cut a pixelart_workbench `join ... --as sheet` result (saved PNG with an 18 px label strip on top)
into its cells.  python3 -I crop.py SHEET.png CELL_W CELL_H COLS OUT1.png [OUT2.png ...]
An OUT of '-' skips that cell.  Cells are read left-to-right, top-to-bottom.
The workbench paints transparent pixels as the sheet background #1f252c; with --key they become transparent
again (only for art drawn with a fixed palette that does not hold that colour)."""
import sys
from PIL import Image
args = [a for a in sys.argv[1:] if a != '--key']
key = '--key' in sys.argv
src, cw, ch, cols = args[0], int(args[1]), int(args[2]), int(args[3])
outs = args[4:]
im = Image.open(src).convert('RGBA')
strip = im.height - (im.height // ch) * ch   # label strip height
for i, out in enumerate(outs):
    if out == '-':
        continue
    x, y = (i % cols) * cw, strip + (i // cols) * ch
    c = im.crop((x, y, x + cw, y + ch))
    if key:
        c.putdata([(0, 0, 0, 0) if p[:3] == (31, 37, 44) else p for p in c.getdata()])
    c.save(out)
    print(out, (x, y), 'strip', strip)
