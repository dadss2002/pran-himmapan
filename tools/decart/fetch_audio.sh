#!/bin/sh
# Download the set-B PixelLab audio listed in assets/audio/dec/manifest.json and convert to mono Ogg Vorbis
# (~96 kbps, same as assets/audio/). Run from the repo root on a machine that can reach the PixelLab CDN.
# Clips without a "url" in the manifest: open https://www.pixellab.ai (library -> sounds / music), search the
# name in the clip's label (e.g. "PRAN yaksha cry"), copy its link into the manifest, then rerun.
# Needs python3, curl and ffmpeg.  Usage: sh tools/decart/fetch_audio.sh
set -eu
M=assets/audio/dec/manifest.json
python3 -I - "$M" <<'PY' | while IFS='|' read -r f url; do
import json, sys
for f, c in json.load(open(sys.argv[1]))['clips'].items():
    print(f + '|' + (c['url'] if c['url'] not in ('', '-') else ''))
PY
  out="assets/audio/dec/$f"
  if [ -z "$url" ]; then echo "no url yet: $f"; continue; fi
  if [ -f "$out" ]; then continue; fi
  mkdir -p "$(dirname "$out")"; tmp=$(mktemp)
  curl -fsSL "$url" -o "$tmp" && ffmpeg -loglevel error -y -i "$tmp" -ac 1 -c:a libvorbis -q:a 3 "$out" && echo "ok $f"
  rm -f "$tmp"
done
