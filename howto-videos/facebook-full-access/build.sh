#!/bin/zsh
# Renders everything the edit needs: captions/cards/bokeh, then each shot's frames -> clips/sN.mp4. Then: python3 edit.py
set -e
cd "$(dirname "$0")"
node shoot_caps.mjs
mkdir -p clips
ffmpeg -v error -y -framerate 30 -i work/bokeh/%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p clips/bg.mp4
for n in 2 3 4 5 6 7 8 9; do node anim.mjs $n & done; wait
for n in 2 3 4 5 6 7 8 9; do ffmpeg -v error -y -framerate 30 -i anim/s$n/%04d.png -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p clips/s$n.mp4; done
echo built
