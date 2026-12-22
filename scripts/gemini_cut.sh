#!/bin/bash
# Cut one user Gemini AI clip into an engine frame clip: crops the sparkle logo (bottom-right), mutes, upscales.
# usage: bash gemini_cut.sh <episodeDir> <name> <src.mp4> <start s> <dur s>
# Find duplicate shots first: user's clips often repeat the first 10-30 s of another clip. Run
#   ffmpeg -i src.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
# and a 1 fps contact sheet; use each unique shot once.
set -e; d="$1/footage/clips/$2"; rm -rf "$d"; mkdir -p "$d"
ffmpeg -nostdin -loglevel error -y -ss "$4" -t "$5" -i "$3" -an -vf "crop=${CROP:-1024:576:100:20},scale=1920:1080:flags=lanczos,unsharp=5:5:0.4,fps=30" -q:v 3 "$d/f_%05d.jpg"
echo "$2: $(ls "$d" | wc -l) frames"
# Gemini still images (2720x1530): crop 10% off the right and bottom to drop the logo:
#   ffmpeg -i img.png -vf "crop=iw*0.9:ih*0.9:0:0,scale=2112:1188" -q:v 2 footage/stills/<name>.jpg
