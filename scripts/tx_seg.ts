import "./common.ts";
import { transcribeTelugu } from "./common.ts";
import { readFile } from "node:fs/promises";
import { spawnSync } from "node:child_process";
const [f, ss, t] = process.argv.slice(2);
spawnSync("ffmpeg", ["-nostdin","-loglevel","error","-y","-ss",ss,"-t",t,"-i",f,"-ar","16000","-ac","1","/tmp/seg.wav"]);
console.log(await transcribeTelugu(new Uint8Array(await readFile("/tmp/seg.wav")), "seg.wav"));
