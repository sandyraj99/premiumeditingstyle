#!/bin/bash
# Cut a stock/Commons video into a JPEG frame clip the engine can play (scene field video=vid(name)).
# usage: bash clip_frames.sh <episodeDir> <name> <source video> <start s> <dur s>   -> <ep>/footage/clips/<name>/f_00001.jpg ...
# Keep clips 6-10 s; delete the source video afterwards (Commons originals can be 100 MB+ and bloat the project).
set -e; d="$1/footage/clips/$2"; mkdir -p "$d"
ffmpeg -nostdin -loglevel error -y -ss "$4" -t "$5" -i "$3" -vf "fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080" -q:v 3 "$d/f_%05d.jpg"
echo "$2: $(ls "$d" | wc -l) frames"
