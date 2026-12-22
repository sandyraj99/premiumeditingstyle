# Mix v4 (EP13 fix): softer music (compressed, low-passed, -17dB, deeper ducking). Based on Mix v3 (EP06): polished voice + music beds that switch at chapter cards + timed SFX from graphics/sfx.json -> -14 LUFS.
# MUTE="a-b,c-d" (seconds) drops the music to 4% in those windows (e.g. silence before the big reveal).
# usage: python3 mix_v3.py <episodeDir> bedA,bedB,bedC,bedD  (beds in audio/music/*.mp3, SFX in audio/sfx/*.mp3)
# Bed switch points: the chapter cards (cls "paper") listed in BEDS_AT (comma list of chapter numbers, default spread evenly).
import json, subprocess, os, sys
EP = os.path.abspath(sys.argv[1]); A = f"{EP}/audio"; names = sys.argv[2].split(",")
SC = json.load(open(f"{EP}/graphics/scenes.json")); DUR = SC[-1]["end"]
SFX = json.load(open(f"{EP}/graphics/sfx.json")) if os.path.exists(f"{EP}/graphics/sfx.json") else []
cards = [s["start"] for s in SC if "chapcard" in s.get("cls", "")]
at = [int(x) for x in os.environ.get("BEDS_AT", "").split(",") if x] or [round(len(cards) * k / len(names)) for k in range(1, len(names))]
cuts = [0.0] + [cards[i - 1] for i in at] + [DUR]
beds = [(names[i], max(0, cuts[i] - 0.5), min(DUR, cuts[i + 1] + 1.0)) for i in range(len(names))]
inp = ["-i", f"{A}/voice.wav"]; f = []
f.append(f"[0]highpass=f=75,equalizer=f=280:t=q:w=1.2:g=-2,equalizer=f=3800:t=q:w=1.5:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={DUR}[v]")
for i, (b, s, e) in enumerate(beds):
    inp += ["-stream_loop", "-1", "-i", f"{A}/music/{b}.mp3"]; L = e - s
    f.append(f"[{i+1}]atrim=0:{L},asetpts=N/SR/TB,loudnorm=I=-20:TP=-3,lowpass=f=7000,acompressor=threshold=-26dB:ratio=3:attack=30:release=400,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=1.5,afade=t=out:st={L-2.5}:d=2.5,adelay={int(s*1000)}|{int(s*1000)}[b{i}]")
f.append("".join(f"[b{i}]" for i in range(len(beds))) + f"amix=inputs={len(beds)}:normalize=0:duration=longest,volume=-17dB" + "".join(f",volume=enable='between(t,{x.split('-')[0]},{x.split('-')[1]})':volume=0.04" for x in os.environ.get("MUTE","").split(",") if x) + "[m]")
base = 1 + len(beds)
for j, x in enumerate(SFX):
    inp += ["-i", f"{A}/sfx/{x['name']}.mp3"]; d = int(x["t"] * 1000)
    f.append(f"[{base+j}]aresample=48000,aformat=channel_layouts=stereo,volume={x.get('gain',0)-8}dB,adelay={d}|{d}[s{j}]")
fx = ("".join(f"[s{j}]" for j in range(len(SFX))) + f"amix=inputs={len(SFX)}:normalize=0:duration=longest[fx];") if SFX else ""
f.append("[v]asplit=2[v1][sc]"); f.append("[m][sc]sidechaincompress=threshold=0.015:ratio=9:attack=30:release=600[md]")
f.append(fx + (f"[v1][md][fx]amix=inputs=3" if SFX else "[v1][md]amix=inputs=2") + f":normalize=0:duration=first,atrim=0:{DUR}[mix]")
subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *inp, "-filter_complex", ";".join(f), "-map", "[mix]", "-ar", "48000", f"{A}/mix_raw.wav"], check=True)
j = subprocess.run(["ffmpeg", "-nostdin", "-i", f"{A}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
d = json.loads(j[j.rindex("{"):j.rindex("}") + 1])
mi = f"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}"
subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", f"{A}/mix_raw.wav", "-af", f"loudnorm=I=-14:TP=-1.5:LRA=11:{mi}:linear=true,alimiter=limit=0.79:level=false", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", f"{A}/mix.m4a"], check=True)
print("beds", beds); print(subprocess.run(f"ffmpeg -nostdin -i {A}/mix.m4a -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|Peak:' | tail -2", shell=True, capture_output=True, text=True).stdout)
