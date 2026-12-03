"""Numbered review sheet: python3 -I sheet.py OUT.png SCALE COLS BG(hex) IMG1 [IMG2 ...]
Each picture is drawn at SCALE on a BG cell with its 1-based number in the corner (pick by number).
An IMG of form path@label adds a short label under the number."""
import sys
from PIL import Image, ImageDraw
out, scale, cols, bg = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
items = []
for a in sys.argv[5:]:
    p, _, lab = a.partition('@')
    items.append((Image.open(p).convert('RGBA'), lab))
cw = max(i.width for i, _ in items) * scale + 8
ch = max(i.height for i, _ in items) * scale + 22
rows = (len(items) + cols - 1) // cols
bgc = tuple(int(bg[k:k + 2], 16) for k in (0, 2, 4)) + (255,)
sh = Image.new('RGBA', (cols * cw, rows * ch), (20, 20, 24, 255))
d = ImageDraw.Draw(sh)
for n, (im, lab) in enumerate(items):
    x, y = (n % cols) * cw, (n // cols) * ch
    d.rectangle([x + 2, y + 2, x + cw - 3, y + ch - 3], fill=bgc)
    big = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    sh.alpha_composite(big, (x + 4 + (cw - 8 - big.width) // 2, y + 18 + (ch - 22 - big.height) // 2))
    d.rectangle([x + 2, y + 2, x + 2 + 8 + 7 * len(str(n + 1)) + 6 * len(lab), y + 15], fill=(200, 30, 30, 255))
    d.text((x + 5, y + 3), f"{n + 1} {lab}".strip(), fill=(255, 255, 255, 255))
sh.save(out)
print(out, sh.size)
