import "@vibecodeapp/proxy";
import { writeFile } from "node:fs/promises";
const out = process.argv[2];
const beds: [string, number, string][] = [
  ["bedA", 230000, "Instrumental documentary background music, warm early-morning Telugu village mood, soft tabla, gentle plucked veena motif, light shaker, rooster-morning feel, around 98 BPM, understated, no vocals, loopable, under a narrator explaining a poultry business"],
  ["bedB", 200000, "Instrumental documentary background music, building curiosity and momentum, steady soft tabla groove, low strings pulse, santoor plucks, around 100 BPM, Indian texture, understated, no vocals, under a narrator revealing money calculations"],
  ["bedS", 140000, "Instrumental festive but understated South Indian Sankranti mood music, light nadaswaram-like melody played softly, dholak and tabla groove, warm and hopeful, around 104 BPM, no vocals, background under narration"],
  ["bedC", 90000, "Instrumental documentary background music, quiet tension, low drone, soft heartbeat percussion, sparse distant flute, restrained, around 80 BPM, Indian texture, no vocals, under narration about a disease outbreak"],
  ["bedD", 160000, "Instrumental documentary background music, hopeful and warm, bansuri flute melody over tanpura drone and light tabla, around 88 BPM, gentle resolution at the end, no vocals, understated under narration"],
];
await Promise.all(beds.map(async ([name, ms, prompt]) => {
  const r = await fetch("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192", { method: "POST", headers: { "xi-api-key": process.env.ELEVENLABS_API_KEY!, "Content-Type": "application/json" }, body: JSON.stringify({ prompt, music_length_ms: ms, model_id: "music_v1", force_instrumental: true }) });
  if (!r.ok) { console.error(name, r.status, (await r.text()).slice(0, 300)); return; }
  await writeFile(`${out}/${name}.mp3`, new Uint8Array(await r.arrayBuffer())); console.log("ok", name);
}));
