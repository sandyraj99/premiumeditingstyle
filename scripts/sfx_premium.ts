import "@vibecodeapp/proxy";
import { writeFile } from "node:fs/promises";
const out = process.argv[2];
const sfx: [string, number, string][] = [
  ["whoosh", 1.0, "very soft airy cinematic swoosh transition, smooth, short, premium UI, subtle"],
  ["swish", 0.6, "soft gentle paper swish, short, clean, subtle"],
  ["tick", 1.0, "very soft subtle digital counter ticking, quiet, clean, short"],
  ["ding", 1.0, "soft elegant chime, single gentle bell tone, short, premium"],
  ["hit", 2.0, "soft deep cinematic low boom, warm sub impact, short tail, understated"],
  ["click", 0.5, "single crisp soft mouse click, clean"],
  ["bell", 0.8, "soft notification bell ding, short, clean"],
];
await Promise.all(sfx.map(async ([name, d, text]) => {
  const r = await fetch("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_192", { method: "POST", headers: { "xi-api-key": process.env.ELEVENLABS_API_KEY!, "Content-Type": "application/json" }, body: JSON.stringify({ text, duration_seconds: d, prompt_influence: 0.6 }) });
  if (!r.ok) { console.error(name, r.status); return; } await writeFile(`${out}/${name}.mp3`, new Uint8Array(await r.arrayBuffer())); console.log("ok", name);
}));
