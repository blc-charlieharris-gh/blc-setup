#!/bin/zsh
# Hub dev server running first. voice/vN.mp3 come from script.json ("spoken"), one per shot. Needs: npm i --no-save puppeteer-core
set -e
cd "$(dirname "$0")"
node portal.mjs ${1:-http://localhost:5217}
node shoot_caps.mjs
mkdir -p clips
ffmpeg -v error -y -framerate 15 -i work/bokeh/%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p clips/bg.mp4
node anim.mjs
python3 edit.py
