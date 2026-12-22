// Generate the channel's standard SFX kit once per episode (ElevenLabs sound-generation): tick, pop, ding, hit, whoosh, click.
// usage (from backend/): bun --env-file=.env tools/telugu/sfx_gen.ts tools/telugu/episodes/<slug>/audio/sfx
import "@vibecodeapp/proxy";
import { writeFile, mkdir } from "node:fs/promises";
const out = process.argv[2]; await mkdir(out, { recursive: true });
const sfx: [string, number, string][] = [
  ["whoosh", 1.2, "soft cinematic whoosh transition, airy, short, subtle"], ["pop", 0.5, "soft subtle UI pop, gentle, clean, short"],
  ["ding", 1.2, "soft cash register ding with coins, short, clean, not loud"], ["hit", 2.5, "deep cinematic low boom impact, dramatic but soft, short tail"],
  ["click", 0.5, "single soft mouse click, clean"], ["tick", 1.0, "soft mechanical counter ticking rolling numbers, short"]];
await Promise.all(sfx.map(async ([name, d, text]) => {
  const r = await fetch("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_192", { method: "POST", headers: { "xi-api-key": process.env.ELEVENLABS_API_KEY!, "Content-Type": "application/json" }, body: JSON.stringify({ text, duration_seconds: d, prompt_influence: 0.6 }) });
  if (!r.ok) { console.error(name, r.status); return; } await writeFile(`${out}/${name}.mp3`, new Uint8Array(await r.arrayBuffer())); console.log("ok", name);
}));
