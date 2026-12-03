"""Store picked PixelLab object candidates (native-size PNGs saved from get_object previews) and update the
folder's props_manifest.json (same fields as assets/map/bigmap/props/props_manifest.json plus provenance).
python3 -I save_obj.py OUT_DIR OBJECT_ID SRC.png:name:frame:label [SRC.png:name:frame:label ...]
The manifest is OUT_DIR/props_manifest.json, or OUT_DIR/<MANIFEST> when the env var MANIFEST is set."""
import sys, os, json, shutil
from PIL import Image
out, oid = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
mp = os.path.join(out, os.environ.get('MANIFEST', 'props_manifest.json'))
man = json.load(open(mp)) if os.path.exists(mp) else {}
for a in sys.argv[3:]:
    src, name, frame, label = a.split(':', 3)
    im = Image.open(src).convert('RGBA')
    bb = im.getbbox()
    a_ = im.getchannel('A').crop(bb)
    opaque = sum(1 for v in a_.getdata() if v > 0) / (a_.width * a_.height)
    im.save(os.path.join(out, name + '.png'))
    man[name] = {'size': im.width if im.width == im.height else [im.width, im.height], 'bbox': list(bb),
                 'opaque': round(opaque, 2), 'label': label, 'pixellab_object': oid, 'frame': int(frame)}
    print(name, im.size, bb)
json.dump(dict(sorted(man.items())), open(mp, 'w'), ensure_ascii=False, indent=1)
