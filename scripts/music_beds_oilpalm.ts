import "@vibecodeapp/proxy";
import { writeFile } from "node:fs/promises";
const out = process.argv[2];
const beds: [string, number, string][] = [
  ["bedA", 190000, "Premium modern documentary score, warm and curious, soft felt piano motif, gentle plucked veena accents, light hand percussion, airy pads, 92 BPM, Indian rural morning feeling, clean and minimal, no vocals, understated under narration"],
  ["bedB", 200000, "Premium modern documentary score, focused and quietly driving, soft pulsing synth arpeggio, light tabla groove, warm cello, 96 BPM, feeling of counting money and progress, clean minimal, no vocals, understated under narration"],
  ["bedC", 120000, "Premium documentary score, quiet tension, low cello drone, sparse piano notes, soft distant percussion, 72 BPM, thoughtful and serious not scary, no vocals, understated under narration"],
  ["bedD", 150000, "Premium documentary score, hopeful warm resolution, bansuri flute melody over soft piano and strings, light percussion, 84 BPM, sunset over farmland, uplifting but understated, no vocals"],
];
await Promise.all(beds.map(async ([name, ms, prompt]) => {
  const r = await fetch("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192", { method: "POST", headers: { "xi-api-key": process.env.ELEVENLABS_API_KEY!, "Content-Type": "application/json" }, body: JSON.stringify({ prompt, music_length_ms: ms, model_id: "music_v1", force_instrumental: true }) });
  if (!r.ok) { console.error(name, r.status, (await r.text()).slice(0, 300)); return; }
  await writeFile(`${out}/${name}.mp3`, new Uint8Array(await r.arrayBuffer())); console.log("ok", name);
}));
