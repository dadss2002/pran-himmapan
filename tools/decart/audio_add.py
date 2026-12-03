"""Record a PixelLab audio clip in assets/audio/dec/manifest.json (the sandbox cannot reach the CDN, so the
files are fetched later with tools/decart/fetch_audio.sh).
python3 -I audio_add.py FILE.ogg KIND(sfx|music) PIXELLAB_ID URL SECONDS GEN 'label' ['prompt']"""
import sys, json, os
p = os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'audio', 'dec', 'manifest.json')
m = json.load(open(p)) if os.path.exists(p) else {'_doc': 'PixelLab audio for set B (2026-12-03). url = PixelLab CDN; fetch_audio.sh downloads and converts to mono Ogg Vorbis. Licence: PixelLab ToS (generated with the owner\'s subscription).', 'clips': {}}
f, kind, cid, url, sec, gen, label = sys.argv[1:8]
m['clips'][f] = {'kind': kind, 'pixellab_id': cid, 'url': url, 'seconds': float(sec), 'gen': int(gen), 'label': label,
                 'prompt': sys.argv[8] if len(sys.argv) > 8 else '', 'downloaded': os.path.exists(os.path.join(os.path.dirname(p), f))}
json.dump(m, open(p, 'w'), ensure_ascii=False, indent=1)
print(len(m['clips']), 'clips')
