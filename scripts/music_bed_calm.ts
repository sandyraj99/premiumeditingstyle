import "@vibecodeapp/proxy";
import { writeFile } from "node:fs/promises";
const [out, name, ms] = [process.argv[2], process.argv[3], +process.argv[4]];
const prompt = "Calm minimal documentary underscore, warm soft felt piano chords and slow sustained string pads, gentle and steady, 78 BPM, no arpeggios, no synths, no percussion hits, no risers, nothing sharp or bright, very understated background music for Telugu narration about farming and money, no vocals";
for (let a = 0; a < 3; a++) {
  const r = await fetch("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192", { method: "POST", headers: { "xi-api-key": process.env.ELEVENLABS_API_KEY!, "Content-Type": "application/json" }, body: JSON.stringify({ prompt, music_length_ms: ms, model_id: "music_v1", force_instrumental: true }) });
  if (!r.ok) { console.error(r.status, (await r.text()).slice(0, 200)); await new Promise(s => setTimeout(s, 20000)); continue; }
  await writeFile(`${out}/${name}.mp3`, new Uint8Array(await r.arrayBuffer())); console.log("ok", name); break;
}
