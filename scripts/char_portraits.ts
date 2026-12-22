import "@vibecodeapp/proxy";
import { writeFile } from "node:fs/promises";
const out = process.argv[2];
const style = "Warm painterly editorial character illustration, soft gouache and digital paint texture, gentle rim light, head-and-shoulders bust portrait facing three-quarters toward camera, centered, plain warm cream background (#efe9dd) with no scenery, no text, no border. Telangana village farmer character, dignified and natural, not a caricature.";
const chars: [string, string][] = [
  ["ramulu", "Ramulu: a lean 42-year-old Telugu farmer, short black hair, thin moustache, sun-darkened skin, wearing a dark charcoal sleeveless cotton vest with a red-and-white checked cotton towel over his left shoulder, a hopeful determined calm expression."],
  ["sattayya", "Sattayya: a sturdy 56-year-old Telugu paddy farmer, grey thick moustache, greying short hair, white cotton towel tied loosely around his head, white cotton half-sleeve shirt, a few green paddy stalks visible at the bottom edge, a knowing amused skeptical half-smile."],
  ["lakshmi", "Lakshmi: a 38-year-old Telugu village woman, black hair in a low bun, small gold earrings, a maroon cotton saree with a thin gold border draped over her shoulder, a thoughtful slightly worried expression."],
];
await Promise.all(chars.map(async ([name, p]) => {
  for (let a = 0; a < 3; a++) {
    const r = await fetch("https://api.openai.com/v1/images/generations", { method: "POST", headers: { Authorization: `Bearer ${process.env.OPENAI_API_KEY}`, "Content-Type": "application/json" },
      body: JSON.stringify({ model: "gpt-image-2.6-flare", prompt: `${style} ${p}`, size: "1024x1024", quality: "high", output_format: "png" }) });
    if (!r.ok) { console.error(name, r.status, (await r.text()).slice(0, 200)); continue; }
    const j: any = await r.json(); await writeFile(`${out}/${name}.png`, Buffer.from(j.data[0].b64_json, "base64")); console.log("ok", name); return;
  }
}));
