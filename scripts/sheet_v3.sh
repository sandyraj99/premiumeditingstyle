#!/bin/bash
# usage: sheet.sh <out.jpg> t1 t2 ...  (renders stills via engine v3 and tiles them 3 per row)
E=/home/user/media/ep13-oilpalm; out=$1; shift; d=$(mktemp -d)
cd /home/user/workspace/.vibecode/tools/telugu && LOGO=$E/footage/stills/logo.png node stills_v3.mjs $E $d "$@" >/dev/null 2>&1
i=0; for t in "$@"; do printf -v n "%03d" $i; ffmpeg -nostdin -v error -y -i $d/st_$t.jpg -vf "scale=640:360,drawtext=text='$t':fontsize=22:fontcolor=red:x=6:y=6" $d/s_$n.jpg; i=$((i+1)); done
rows=$(( (i+2)/3 )); ffmpeg -nostdin -v error -y -i $d/s_%03d.jpg -vf tile=3x$rows -frames:v 1 $out; rm -rf $d
