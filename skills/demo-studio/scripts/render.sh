#!/usr/bin/env bash
# DemoStudio — render a project in one command.
# Runs: lint -> render -> re-encode -> (optional) build sound -> (optional) mux.
#
#   ./scripts/render.sh <project-dir> [--sound]
#   ./scripts/render.sh example                # silent MP4
#   ./scripts/render.sh example --sound        # + build master.wav and mux it on
#
# Output lands in <project-dir>/out/. The silent master and the -sound version are kept separate
# so you can A/B or take the silent one into a video editor.
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
PROJ="${1:-example}"
SOUND=false; [ "${2:-}" = "--sound" ] && SOUND=true

[ -f "$PROJ/index.html" ] || { echo "No $PROJ/index.html found. Pass a project directory containing index.html."; exit 1; }
mkdir -p "$PROJ/out"

echo "▶ Linting $PROJ/index.html"
( cd "$PROJ" && npx --yes hyperframes@latest lint )

echo "▶ Rendering (this captures every frame; ~15s for the example)"
( cd "$PROJ" && npx --yes hyperframes@latest render --output out/raw.mp4 -q high )

echo "▶ Re-encoding (HyperFrames writes sparse keyframes; this makes it seekable/playable)"
ffmpeg -y -loglevel error -i "$PROJ/out/raw.mp4" \
  -c:v libx264 -pix_fmt yuv420p -g 30 -keyint_min 30 -sc_threshold 0 -r 30 -crf 17 \
  -movflags +faststart "$PROJ/out/video.mp4"
echo "  → $PROJ/out/video.mp4 (silent)"

if $SOUND; then
  echo "▶ Building the sound track from templates/build_audio_kit.py"
  ( cd "$PROJ" && python3 "$REPO/templates/build_audio_kit.py" master.wav )
  echo "▶ Muxing sound onto the video"
  ffmpeg -y -loglevel error -i "$PROJ/out/video.mp4" -i "$PROJ/master.wav" \
    -c:v copy -c:a aac -b:a 256k -shortest "$PROJ/out/video-sound.mp4"
  echo "  → $PROJ/out/video-sound.mp4 (with sound)"
fi

echo "✓ Done."
