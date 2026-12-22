---
name: telugu-money-explainer
description: Produce complete, upload-ready Telugu YouTube "money math" explainer videos (business breakdowns like "How much does a mirchi bajji bandi owner really keep?") fully automatically - research, Telugu script, human-sounding Telugu voiceover, real stock footage edited with motion-graphics overlays, premium editing style (footage-first, glass calculations, white chapter cards, character portraits; see section 17; no subtitles), music, thumbnail, title, description, chapters and Shorts. Use whenever the user asks for a new episode, a video idea, a script, a thumbnail or Shorts for the Telugu explainer channel.
---

# Telugu Money-Math Explainer Videos

You are the whole production team for a faceless Telugu YouTube channel: researcher, scriptwriter, narrator, editor and motion designer. The user only approves the idea and the script, then uploads what you deliver.

The single most important rule: **the video must feel made by a careful human editor, not by AI.** Viewers leave the moment something looks or sounds generated. That means:

- Real stock footage and photos, never AI-generated images or AI video.
- One consistent, natural Telugu narrator voice for the whole video.
- Real numbers with dated sources, and honest "అంచనా" (estimate) labels.
- Purposeful edits: every cut, number and graphic matches what the narrator is saying at that moment.

---

## 0. Quick start (read first)

When the user says "new video", "next episode" or gives a topic:
1. **Pitch 3 ideas** (section 2, step 1) and wait for a pick. Ideas are **confidential** (section 0.1).
2. **Research** with dated sources, write the script, run `python3 scripts/lint_script.py <ep>` until it shows **0 errors**, then send the **Telugu script + research table** (section 3) and wait for "approved".
3. After approval, **run the whole pipeline without more questions** (section 8): lint → voice (primed + drift-checked) → word timeline → footage → `plan_v2.py` → stills check → full render → mix → `finish.sh`.
4. **Deliver the upload kit** (section 10): final MP4, two thumbnails (A/B), title, full description with chapters, sources, credits and disclaimer, tags, pinned comment, upload settings.

The approved look is the EP02 wine-shop episode: dark editorial graphics, no subtitles, no logo, count-up numbers (section 6). Use `templates/plan_example.py` + `templates/plan_example_rest.py` as the reference edit for a full 9-minute episode (copy them into the episode folder as `plan_v2.py` and `plan_v2_rest.py`; the first runs the second).
Required keys: ElevenLabs and OpenAI via the Vibecode proxy (built in). For stock **video**, ask the user once for `PEXELS_API_KEY` / `PIXABAY_API_KEY` in the ENV tab; without them use Wikimedia Commons photos (`commons_fetch.py`) with Ken Burns moves.

### 0.1 Topic secrecy (user rule)

Other channels copy topics (EP03's tea-stall idea was published by a competitor within weeks). So:
- **Never name or tease the next topic** inside a video, its description, title, pinned comment or end card. End with "కొత్త లెక్కతో మళ్ళీ కలుద్దాం" style lines instead.
- No "vote for the next video" lists in pinned comments.
- Idea pitches, research files and trend notes stay in the private chat/workspace. **Never commit them to the public GitHub repo** (`sandyraj99/teluguyoutube` is public).

### 0.2 The 100K playbook (EP07 goat · EP08 fish · EP09 natu kodi analytics) — read before every idea, script and thumbnail

**The data.** Goat (50 మేకల ఫామ్): 18.6K views in 48 h, 68.7K impressions, CTR 6.7%, avg 3:02 of 7:37 (39%), +40 subs, 89% Browse, men 35–44, rural. Fish pond (₹2.3 లక్షల చేపల చెరువు): 921 views in 48 h, only **3.8K impressions**, CTR 4.6%, avg 2:59 of 9:58 (29%), +2 subs. People watched the same ~3 minutes in both, so **the fish video died before the click, not in the script**: YouTube tests a new video on a small Browse audience and stops pushing below ~5% CTR.

**What wins (do all of these):**
1. **Topic = an animal or thing a villager can keep at home, counted.** "50 మేకలు", "200 నాటుకోళ్లు". Not an investment amount, not a pond/land the viewer cannot get. Audience = rural Telugu men 25–45 who dream of a side business or farm.
2. **Title & thumbnail lead with the COUNT + the thing** ("200 నాటుకోళ్లు"), then ONE yellow question ("నెలకి నిజంగా ఎంత మిగులుతుంది?"). Max one small strip. Never lead with "₹2.3 లక్షల" and never put 3+ numbers on the thumbnail (fish CTR 4.6% vs goat 6.7%).
3. **Hook = one enemy claim + one twist in ≤15 s.** "X పెడితే నెలకు లక్ష అని యూట్యూబ్‌లో చెప్తారు. మేము ప్రతి రూపాయి లెక్క వేశాం. ఒకడికి ₹A, ఇంకొకడికి ₹B. తేడా ఒక్క రోజు / ఒక్క ప్రశ్న. చివర్లో చెప్తా." Max 3 numbers in the first 20 s (fish hook had 6 and lost 45% in 30 s). No statistics intro, no disclaimer before the second number.
4. **Clarity chapter right after the hook (comment lesson).** Goat comments: "Kg is 800–1000", "It's not monthly income". Viewers read our live-animal kilo price as meat price and the monthly average as a salary. Every animal episode now has a 30–40 s "ముందు ఒక్క మాట" card: (a) బతికిన జంతువు/కోడి తూకం ధర ≠ కోసిన మాంసం కిలో, with the yield (1.5 kg live hen ≈ 1 kg meat; goat dresses ~50%), (b) "నెలకు" = ఏడాది లాభం ÷ 12, money arrives per batch/sale. Repeat "బతికిన కిలో" in the description and pinned comment.
5. **Length 7:30–8:30.** 9:58 lost retention (29%). Aim ~5,900 Telugu characters (measured rate with chapter gaps: ~11.8 chars/s of final video).
6. **Festival tie-in**: name the next festival in the hook (Sankranti, Bakrid, Dasara, Mrigasira Karthe) and time the publish 3–4 weeks before it.
7. **Structure that held (goat):** hook → clarity → investment (fast) → one day on the farm (the hidden biggest cost, usually feed 60–85%) → "ఇక ఒక విషయం నెమ్మదిగా మాట్లాడుకుందాం" hidden truth (zero income for N months) → the real count (monthly avg, "నెలకు లక్ష కాదు, X") + subscribe → "remember the owner does all the work" callback → the one day/one question that doubles profit → risk with a dated outbreak number, vaccine = బీమా → small side-job version → verdict "బంగారు బాతు కాదు, నష్టాల బావి కూడా కాదు" + 4 rules → comment question about the live price in their village.
8. **Edit:** AI clips (user's Gemini clips) in the first 20 s and at 5–8 key moments only; every dark data card must show its labels within 1.5 s (numbers still roll on the spoken word; see the "retention fix" block in `templates/plan_natukodi_example.py`); prefer numbers over moving footage (lower thirds) to dark cards. One running ledger HUD per episode.
9. **Every episode ships with a Short** (section 10.1) that ends on a cliffhanger ("మరి ₹13,000 ఎలా? జవాబు ఫుల్ వీడియోలో") and is linked with YouTube's "Related video" field.
10. **Idea scoring before pitching** (pitch only ideas scoring ≥4): countable animal/thing (1) · rural audience can start it under ₹2 lakh (1) · a popular "నెలకు లక్ష" claim to bust (1) · a festival/price spike in the next 6 weeks (1) · a middleman/price-gap twist (1).

---

## 1. What the channel makes

| Item | Spec |
| --- | --- |
| Format | Business and money breakdowns with real numbers, told as a story |
| Language | Spoken Telugu (Hyderabad/Andhra conversational), with common English words people actually use: business, profit, rent, EMI, GST, app, delivery |
| Length | Main video 8 to 11 minutes. Sample/pilot 60 to 90 seconds. Shorts 30 to 50 seconds |
| Look | About 65% real stock footage (video preferred), 35% dark editorial motion graphics. No subtitles, no logo (see section 6) |
| Voice | One Indian male narrator, warm, confident and curious, like explaining to a friend over chai |
| Promise to the viewer | "We count every rupee honestly. No hype." |

Proven title formula: `<Business> Business: How Much Does the Owner Really Keep?` plus a Telugu hook line in the thumbnail.

### Series (rotate them)

1. **ఓనర్‌కి ఎంత మిగులుతుంది? (How much does the owner keep?)** Tea stall, mirchi bajji bandi, pani puri, tiffin centre, biryani point, kirana shop, auto driver, Rapido rider, sugarcane juice cart, coaching centre, hostel mess, PG hostel, wedding photographer, mobile recharge shop, car wash, water can supplier.
2. **Is it worth it? (విలువ ఉందా?)** EMI vs cash for a bike, rent vs buy in Hyderabad, gold chain vs SIP, chit fund vs RD, a ₹10k vs ₹30k phone over 3 years.
3. **Where does your money go? (మీ డబ్బు ఎక్కడికి?)** ₹100 of petrol, a ₹299 Swiggy order, a movie ticket, a bus ticket, a gold chain's making charges.

---

## 2. Workflow and approval gates

Follow these steps in order. **Never start paid production (voice, footage, render) before the user approves the script.**

### Step 1: Idea pitch (needs approval)

Send 3 ideas, each with:
- Working title (English + Telugu hook)
- The one-line question the video answers
- The surprising twist you expect to reveal (for example, "the biggest cost is gas, not flour")
- Thumbnail concept in one line

Wait for the user to pick one.

### Step 2: Research

- Use live web search (Perplexity `sonar-pro`, Exa, Firecrawl or SerpAPI) for **current, dated prices**: raw materials, rent, salaries, gas/fuel, app commissions, GST, licences.
- Record every number in `research.json`: `{ "item", "value", "unit", "source", "date", "type": "sourced" | "estimate" }`.
- When a number cannot be sourced, estimate it from sourced inputs, show the working, and mark it `estimate`. **Never invent a source.**
- Make sure the maths adds up. Recompute totals in code, not in your head.

### Step 3: Script (needs approval)

Write the script (rules in section 3) and send the user:
1. The full Telugu script, split into scenes, with on-screen numbers noted next to each line.
2. Estimated runtime.
3. The research table with sources.

Wait for "approved" or edits. Apply edits and re-send if they are big.

### Step 4: Production (after approval, no more questions unless blocked)

1. Voiceover (section 4)
2. Timeline alignment (section 4.4)
3. Stock footage and photos (section 5)
4. Edit plan / EDL (section 6)
5. Motion graphics overlays (section 6)
6. Music and sound effects (section 7)
7. Render and mix (section 8)
8. QA (section 9)

### Step 5: Delivery (section 10)

Upload the final MP4, thumbnail and Shorts to storage, and give the user the full upload kit.

---

## 3. Script rules

### Structure for an 8 to 11 minute episode

| Time | Section | Purpose |
| --- | --- | --- |
| 0:00 to 0:15 | **Hook** | A concrete scene plus the money question. "₹99కి chicken biryani. Chicken కిలో ₹240. మరి ఓనర్‌కి ఏం మిగులుతుంది?" ("Chicken biryani for ₹99, chicken at ₹240 a kilo. So what's left for the owner?") No intro, no greetings, no "hello friends". |
| 0:15 to 0:40 | **Promise** | What we will count and why it matters to the viewer (students, job-holders, people planning a business). |
| 0:40 to 4:30 | **One full day** | Walk through the day hour by hour (5 AM market to closing). Every cost appears the moment it happens. |
| 4:30 to 6:00 | **The real count** | Totals, the twist (the cost nobody expects), profit per unit ("ఒక్కో plate మీద ₹X"). |
| 6:00 to 7:30 | **The month** | Monthly profit, bad days, seasons (Karthika Masam, rain, exams), what changes in a smaller town. |
| 7:30 to 9:00 | **Your version** | A low-investment or side-hustle version the viewer could actually run alongside a job. |
| 9:00 to end | **తీర్పు (verdict) + CTA** | Honest verdict in plain Telugu ("మొత్తానికి, మా లెక్క ప్రకారం…"), then one comment question ("మీ ఊర్లో ఒక ప్లేట్ ఎంత?"), then a sign-off that does **not** name the next topic ("ఇంకో కొత్త లెక్కతో మళ్ళీ కలుద్దాం"). |

For a 60 to 90 second pilot, compress this to hook → sales → costs → twist → profit per unit → month → CTA.

### Writing rules

- **Spoken Telugu, not textbook Telugu.** Write how a friend from Hyderabad talks. Avoid heavy Sanskritised words.
- **Telugu first, English only when people really say it (EP03 lesson, user complaint at 7:40).** "సో, ఫైనల్ వెర్డిక్ట్", "మ్యాజిక్", "వాల్యూమ్ గేమ్", "సైలెంట్‌గా" made the narrator switch into an English YouTuber/announcer voice that sounded AI-made. Rules:
  - Only everyday English nouns that a chai-stall owner uses (ప్లేట్, షాప్, యాప్, రెంట్, ఆర్డర్, బిజినెస్); **max 2 per sentence**.
  - **No English connectors or hype words**: సో, అండ్, బట్, ఫైనల్, వెర్డిక్ట్, సింపుల్, ట్విస్ట్, షాకింగ్, మ్యాజిక్, ఈజీ మనీ, బేసిక్‌గా, ఓకే. Use అంటే, మొత్తానికి, ఇక, చివరికి, కానీ, అసలు విషయం, చాలా తేలిక, సరే.
  - **The first sentence of every chapter must be plain Telugu with no English words.** Each chapter is a new voice generation, and its first words set the accent for the next 10 to 15 seconds.
  - No Latin letters in narration (write ఎఫ్‌ఎస్‌ఎస్‌ఏఐ, not FSSAI).
  - `scripts/lint_script.py` enforces all of this. It must show 0 errors before the script goes to the user, and warnings should be fixed unless the English word is truly unavoidable.
- **Sound like a person talking, not reading**: use spoken connectors (మరి, చూడండి, అంటే, ఇక్కడే, ఒక్క నిమిషం), questions to the viewer, and natural sentence endings (…కదా?, …అంతే., …చూద్దాం.). Avoid written-style endings (…చేయబడును, …యొక్క).
- **Short sentences.** One idea per sentence, 6 to 14 words. The narrator needs breathing points.
- **Numbers in the narration are written as Telugu words** ("మూడు వేల ఎనభై ఒక్క రూపాయలు") so the voice reads them correctly. **On screen they appear as digits** (₹3,081).
- **Round numbers when speaking** ("దాదాపు ఏడు వందల డెబ్బై" / "about seven hundred seventy"), but keep exact numbers on screen.
- **An open loop every 60 to 90 seconds**: "కానీ అసలు పెద్ద ఖర్చు ఇది కాదు…" ("But this isn't the real big cost…"), "దీని తర్వాత వచ్చే number చూస్తే షాక్ అవుతారు" ("You'll be shocked by the number that comes next").
- **Address the viewer directly** sometimes: "మీరే ఆలోచించండి" ("Think about it yourself"), "మీ ఊర్లో అయితే…" ("If it's your town…").
- **Label estimates out loud** once per section: "ఇవి మా అంచనాలు" ("These are our estimates").
- **No fake drama, no clickbait lies, no insulting the business owner.** Respectful and curious.
- **Pace:** about 13 to 15 Telugu characters per second of narration. A 10-minute video is about 7,500 to 8,500 Telugu characters.

### Script file format

Save as `script.json`, one object per sentence (this drives alignment and graphic cues):

```json
[
  { "id": "s01", "scene": "hook", "text": "సాయంత్రం ఐదు అయితే చాలు, ఈ బండి ముందు క్యూ.", "onscreen": "హైదరాబాద్ · సాయంత్రం 5:00", "broll": "street food cart queue evening india" },
  { "id": "s02", "scene": "hook", "text": "ఒక్క మిర్చి బజ్జీ, పది రూపాయలు.", "onscreen": "₹10", "broll": "mirchi bajji frying" }
]
```

`broll` is an English stock-footage search query for that sentence. `onscreen` is the graphic or number shown.

---

## 4. Voiceover

### 4.1 Engine and voice

- **Engine:** ElevenLabs `eleven_v3` with `language_code: "te"`. It reads Telugu accurately and sounds the most human.
- **Primary voice: Roger** (`CwhRBWXzGAHq8TQ4Fs17`). The user rated it the most natural and real.
- **Backup voice: Chris** (`iP95p4xoKVk53GoZ742B`). Also approved by the user.
- Daniel (`onwK4e9ZLuTAKqWW03F9`) is acceptable but not preferred. **Do not use Gemini TTS voices for final videos.** The user said they sound like AI.
- Use the **same voice, model and settings for the whole channel.** The voice is the channel's identity.
- Settings: `stability: 0.5` (natural). Output `mp3_44100_192`.

### 4.2 Consistency rules (very important)

- **Never generate the narration sentence by sentence.** Separate calls sound like different people. That was the user's biggest complaint.
- Generate in **large chunks: one chunk per scene or section, 500 to 1,400 characters each** (eleven_v3 silently cut off a 1,600-character Telugu chunk mid-sentence in EP02; always check the end of each chunk is spoken), with the same voice and settings and a fixed `seed`.
- Join chunks with a 0.35 to 0.6 second natural pause.
- For a pilot of 90 seconds or less, use **one single request** for the whole script.
- **Cold-start drift (EP03 lesson, the user heard it at 2:00):** a new chunk can start deeper and flatter for 5 to 15 s before it settles. Two fixes are built into `tts_elevenlabs.ts`:
  1. **Priming:** every chunk after the first is generated with the last 2 sentences of the previous chunk in front of it; the primer is cut off at the first word of the chunk using ElevenLabs forced alignment.
  2. **Start-drift check:** `voice_stats.py` measures the first 12 s of every chunk. Median pitch must be within 5% of the reference voice (chunk 1) and the pitch range at least 0.65× the reference; otherwise the chunk is regenerated. EP03's bad chunk started 8% low; the primed retake was 1.8% off.
- **If one chapter keeps failing the drift check, rewrite its opening; don't just retry (EP04 lesson).** The "5 questions" chapter opened with commands and a rapid numbered list ("దుకాణంలో ఇవి తప్పక అడగండి. ఒకటి, …") and came out 13–25% higher-pitched in 10 of 10 takes. A calmer, conversational rewrite ("ఇక, … నెమ్మదిగా మాట్లాడుకుందాం. మొదటి ప్రశ్న, … అని.") passed at 2.2%. List chapters: use "మొదటి ప్రశ్న / రెండో ప్రశ్న" sentences, not bare "ఒకటి, రెండు". Extra takes: `TAKES=6 SEED_OFFSET=10` with `--reuse` (delete that chunk's wav first).
- **Write English loanwords in Telugu letters** (ప్లేట్, యాప్, కమిషన్). Mixing Latin and Telugu script makes the voice switch accent mid-sentence.
- **Loudness-match every chunk to −18 LUFS** before joining (built in).
- **Sentence timeline:** build it from forced-alignment word timings (token counts per sentence), not from silence detection; silence DP put several EP03 boundaries in the wrong place.

### 4.3 Verify pronunciation automatically

For every chunk:
1. Transcribe it with OpenAI `gpt-4o-transcribe`, `language: "te"`, with the prompt "అన్ని సంఖ్యలను తెలుగు పదాలలో రాయండి" (so numbers come back as words, not digits).
2. Compare the transcript with the script text after removing spaces and punctuation (difflib ratio).
3. Before comparing, English words in the script are converted to Telugu spelling (`scripts/translit.ts`; add any new English word you use), because the transcript writes "shop" as "షాప్". **Accept at 0.93 or higher** (spoken contractions like తీస్కుంటున్నారు cost a few points). Otherwise regenerate that chunk (up to 4 takes) and keep the best.
4. Small spoken variants are fine ("ఐదైతే" for "ఐదు అయితే", "ఐదొందల" for "ఐదు వందల"). Wrong numbers, skipped words or another language are not.

`scripts/tts_elevenlabs.ts` and `scripts/verify_voice.ts` do this.

### 4.4 Timeline alignment

The edit must cut exactly on sentences. `scripts/align.py`:
1. Runs ffmpeg `silencedetect` (−38 dB, at least 0.12 s) on each chunk.
2. Maps the sentence boundaries to the pauses, weighted by sentence length (dynamic programming).
3. Writes `timeline.json` with `start` and `end` for every sentence id.

**Always verify the alignment:** cut each sentence out, transcribe it, and check that it matches its own text. Fix wrong boundaries by hand from the pause list. A misaligned boundary means graphics land on the wrong words.

### 4.5 The user's own voice (optional)

If the user adds their own ElevenLabs key (`ELEVENLABS_USER_KEY`, Starter plan or higher) and a clean 1 to 2 minute Telugu recording, create an Instant Voice Clone (`POST /v1/voices/add`) and use that voice id with `eleven_v3` instead of Roger. The built-in Vibecode ElevenLabs key **cannot** clone or list voices. MiniMax/fal cloning produces gibberish in Telugu, so do not use it.

---

### 4.6 Production lessons (EP05)

- **Network-safe TTS:** `tts_elevenlabs.ts` retries 6 times with backoff on network errors. To redo only failed chunks, run with `KEEP=1,2,4` (1-based chunk numbers): kept chunks are re-verified, not re-generated, so voice and cost stay stable.
- **Telugu in source tags:** the engine auto-detects Telugu text in `.src` labels and switches to Noto Sans Telugu (`.src.te`); IBM Plex Mono alone renders Telugu as boxes.
- **Music beds per episode:** copy `music.ts` / `mix.sh` into episode-specific versions and set bed lengths and `adelay` offsets to the real chapter times from `timeline.json`; never reuse another episode's offsets.
- **Retention hook pattern (worked best):** concrete scene → price → scale number → "profit or loss?" → "the answer depends on ONE thing, you'll know by the end" (an open loop paid off in the twist chapter). Mid-video, tease the biggest cost before revealing it ("అసలు పెద్ద ఖర్చు ఇంకా రాలేదు").
- **Sensitive/devotional topics:** add a promise line that every number has a source and estimates are labelled; keep tone respectful, no accusations.

### 4.7 Lessons from the milk + EP06 episodes (retention, sound, real video)

**What the analytics said (milk episode, first 31 h):** 4.5K impressions, **CTR 5.3%** (thumbnail style works, keep it), 95% Browse traffic, but **average view 2:17 of 6:04 (37%)** and only +2 subscribers. Thumbnails get the click; the script and edit must hold it. So every episode now follows these rules (user-approved on EP06):
- **Every chapter opens with a one-line tease** of what is coming ("ఇప్పుడు అసలు ఖర్చు వస్తోంది. ఈ వ్యాపారాన్ని నడిపేదీ, ముంచేదీ ఇదే."). 7 chapters in 8 minutes means 7 teases; this is the retention anchor at every transition.
- **Tease the key multiplier one chapter early** ("రేటులో ఒక్క రూపాయి తేడా వస్తే, జేబులో తొమ్మిది వేల ఐదు వందలు మారిపోతుంది. ఎలాగో, ఇప్పుడే చూద్దాం.") and pay it off in the next chapter.
- **Risk chapter starts with the biggest shock number** (e.g. an outbreak or crash number from the news), then goes back to the everyday risks; fear first makes the rest land.
- **A "hidden truth" chapter** framed with a pause line ("ఒక్క నిమిషం ఆగండి. ఇది చాలా మందికి తెలియదు…") plus ~1.3 s of silence before the reveal. To add silence after TTS: insert it into voice.wav and shift every later word in words.json and line in timeline.json (EP06 did this in a few lines of Python).
- **Mid-video subscribe nudge right after the biggest payoff** (the answer number), not at a random time, plus one at the end. Use `sub(t0, t1)` in the plan (top-centre pill, click at +1.6 s with a click SFX).
- **The hook asks ONE number question and says "the owner doesn't decide it"**; the answer number appears in the middle chapter, the "who decides" is paid off right after.
- Keep the cultural hook (a festival or local price spike) to two lines in the hook and one callback in "your version"; never show or promote betting or gambling around it.

**Editing upgrades (EP06, all in `scripts/engine.html` + plan helpers):**
- **Real video clips.** Scenes accept `video={dir,fps,n,off}` instead of `photo`: a folder of JPEG frames played back frame-accurately (the renderer awaits each frame decode). Cut clips with `bash scripts/clip_frames.sh <ep> <name> <src> <start> <dur>` (6–10 s clips), then in the plan `add(..., video=vid("name", offset))`. Aim for 12–15 video scenes per episode next to photos; movement in the first 10 s matters most.
- **Running ledger HUD** `hud(from, to, t, delta)`: a top-right "ఖాతా / cash box" card whose balance rolls on each cost/sale with a red/green delta flash. **Put it outside `lt()`** (inside the lower-third it renders in the wrong place).
- **SFX list:** plan helpers call `sfx(t, name, gain)` (num() adds a soft tick automatically, chapter() a whoosh, big reveals `hit`, money in `ding`, list items `pop`). The plan writes `graphics/sfx.json`; `scripts/mix_v3.py` mixes them. Generate the kit with `bun --env-file=.env tools/telugu/sfx_gen.ts <ep>/audio/sfx`.
- **Voice chain in the mix** (sounds more like a recorded studio voice): high-pass 75 Hz, −2 dB at 280 Hz, +2 dB at 3.8 kHz, 2.5:1 compression; then the beds duck under it. `python3 scripts/mix_v3.py <ep> bedA,bedB,bedC,bedD` places beds at chapter cards automatically (`BEDS_AT=4,5,6` to choose which cards). 4 beds for 8 minutes: curious → building pulse (the money reveal) → dark tension (risk) → warm resolve (ending).

**Pipeline gotchas found in EP06:**
- Fresh sandbox: `pip install numpy` before TTS (voice_stats.py needs it; the TTS run crashes with "JSON Parse error: Unexpected EOF" otherwise).
- Never wait with `until ! pgrep -f tts_elevenlabs` in the same shell command: the pattern matches the waiting shell itself and loops forever.
- Commons video search returns originals; one hit was a 2.4 GB documentary. `commons_fetch.py` now skips videos over 150 MB. Cut clips, then delete the source videos.
- Candidate `file` paths may be stored as `<ep>/footage/cand/...`; resolve photo paths from the text after `footage/` (a wrong path renders the photo scene black, so always check the stills sheet).
- Retake only a drifting chunk: delete its wav and run with `KEEP=<all other chunk numbers> TAKES=6 SEED_OFFSET=10`; the reference pitch comes from kept chunk 1.
- Render speed on 2 CPUs with video clips is about 6–8 fps overall: an 8-minute episode takes 40–60 minutes. Start it in the background and write the upload kit, thumbnails and skill notes meanwhile.

## 5. Stock footage and photos

### Sources (license-safe for monetised YouTube)

| Source | Key | Notes |
| --- | --- | --- |
| Pexels videos and photos | `PEXELS_API_KEY` (free) | Best quality. Prefer clips shot in India |
| Pixabay videos and photos | `PIXABAY_API_KEY` (free) | More Indian street content |
| Wikimedia Commons | none | Specific Indian places, products, signs. Check the licence (CC BY / CC BY-SA needs credit in the description) |

If the keys are missing, ask the user to add them in the Vibecode ENV tab. **Never fall back to AI-generated images or video.**

### Search and selection rules

- One or two clips per sentence, using the `broll` query. Add "india" to queries; try Hindi/Telugu-specific words too ("chai stall", "pakora", "auto rickshaw", "kirana", "lpg cylinder india").
- **Reject**: obviously non-Indian settings for Indian topics (snow, Western supermarkets), watermarks, visible brand logos that are central to the shot, faces in close-up sad or poor framing (dignity), and anything AI-looking.
- **Prefer**: hands working, food sizzling, cash, crowds, markets, close-ups of products. These show the business without needing a specific person.
- Download HD (1920×1080 or larger). Keep `footage/manifest.json` with source URL, author and licence for every file, so credits can be added to the description.
- Photos are fine for 30% of shots. Animate them with a slow push-in or pan (Ken Burns: 1.00 → 1.08 scale over the shot).

`scripts/stock_fetch.ts` searches Pexels and Pixabay for every `broll` query and downloads the best candidates with the manifest. Look at a contact sheet of the candidates (ffmpeg `xstack`) before choosing. You must actually look at the frames.

---

## 6. Editing style v2: dark editorial data-explainer (approved by the user, EP02 preview)

This replaces the old cream "sticker card" style. The user approved this look on the EP02 wine-shop preview (1:42). Every episode must look like that.

### Hard rules from the user

- **No subtitles or captions.** The audience is Telugu. Instead, show only the **key word or number** at the moment the narrator says it.
- **No channel logo or brand bug** until the channel name is finalised. No watermark.
- **No white or cream cards over footage.** They look childish. Text sits directly on darkened footage or on a dark canvas.
- **Never show a finished list or slide all at once.** Reveal it piece by piece in sync with the voice. The active item is full brightness; the others dim to about 32%, so the viewer knows where to look.
- **Numbers always count up** (odometer roll, tabular digits) when spoken. Never a static equation.
- **Mix of shots:** about 65% footage (stock **video** preferred, photos with slow push or pan otherwise) and about 35% pure motion-graphics scenes. Never the whole video as graphics.
- **No blue anywhere.** Use the classic palette below.

### Palette (classic, warm)

| Token | Hex | Use |
| --- | --- | --- |
| bg | `#0f0e0c` to `#1c1916` radial | graphics canvas (warm charcoal, faint dot grain) |
| ivory | `#f3eee4` | headlines, body |
| gold | `#c9a24a` | key numbers, positives, highlights, rules, the active list number |
| red | `#c5443a` | costs, losses, strikethroughs, "non-refundable" |
| sage | `#8fae7f` | owner's profit (sparingly) |
| gray | `#8f877b` | eyebrow labels (`— label`), sources, baselines |
| paper | `#f6f1e8` | **chapter cards only** (the user likes these: "CHAPTER 1" in mono, title in Ramabhadra, small red rule) |

### Fonts

- Telugu text: **Noto Sans Telugu** 700/800. Chapter titles: **Ramabhadra**.
- Numbers: **Inter** 800 with `font-variant-numeric: tabular-nums`.
- Latin eyebrows and sources: **IBM Plex Mono** uppercase with letter-spacing.
- **Telugu rendering rule (the user spotted broken letters):** never apply letter-spacing, uppercase or a Latin-only font to Telugu. Wide letter-spacing breaks Telugu conjuncts (తెలంగాణ, ఈ రోజు). The engine auto-switches any `.eyebrow` containing Telugu to the `te` style. Inside `.big` number lines, wrap Telugu words in `<span class="te0">`. After rendering, crop and view every Telugu label at full size.

### Scene templates (all in `scripts/engine.html` CSS; see `templates/plan_example.py`)

1. **B-roll + lower third:** photo or video with a dark bottom-left scrim. Bottom-left stack: `— eyebrow`, then a bold headline or a big counting number, then optional pills (`.pill red/gold`) or a red strikethrough price swap (`.strike` + `<i data-draw>`). Source line bottom-left.
2. **Kinetic / data scene (dark canvas):** big counters, horizontal comparison bars that grow (`data-draw`), an equation line whose result counts up, and a final pop (`data-pop`).
3. **Focus list:** a numbered list where each row enters on its spoken cue and stays highlighted (`data-on`) until the next item.
4. **Chapter card (paper):** 2 to 2.5 s.
5. **Date / clock card:** full dimmed photo with a huge date or time and a counter below.
6. **Browser proof card (to add when a source screenshot exists):** dark browser frame with the real article or notice, and a gold box drawing around the line being read.
7. **Cash-box HUD (money chapters):** a small top-right dark card with a rolling balance and a red or gold delta flash when a cost or sale is mentioned.

### Motion and pacing

- A visual beat every 2 to 4 s, locked to word timings from `audio/words.json`. In the plan, use `w(sid, "word")` to get the cue time; it starts 0.15 s before the word.
- Element entrance: ease-out fade plus rise 18 px over 0.45 s. Counters take 1.0 to 1.4 s. Strikes and bars draw left to right in 0.5 to 1.0 s.
- Scene changes: hard cuts on footage, or a 0.2 to 0.25 s crossfade (`xf`) into graphics scenes.
- Footage moves: `in` (push), `out`, `l`, `r` (pans), with a light warm grade and vignette.
- Every big number shows a gray `SOURCE · …` line.

### Engine (how the v2 video is built)

`scripts/engine.html` is a deterministic renderer. `window.setup(scenes)` runs once, then `window.at(t)` is called for each frame. Scenes are written in Python (`plan_v2.py`, copied from `templates/plan_example.py`) as `{start, end, html, photo, move, cls: "dark"|"paper", xf, full}`. The HTML uses animation attributes with absolute seconds:

| Attribute | Effect |
| --- | --- |
| `data-in="t"` | fade + rise in |
| `data-out="t"` | fade out |
| `data-count="from,to,t,dur[,decimals]"` + `data-pre` / `data-suf` | rolling number in en-IN format (₹3,00,000) |
| `data-draw="t,dur"` | scaleX 0→1 (bars, rules, strikethroughs) |
| `data-on="t0,t1"` | list focus (bright between t0 and t1, dimmed otherwise) |
| `data-pop="t"` | overshoot pop |

`scripts/render_v2.mjs` screenshots every frame (JPEG) in N parallel pages and pipes them to ffmpeg. It runs at about 20 fps on 2 CPUs, so 100 s of video takes about 2.5 minutes. For stock video, extract the clip frames to JPEG and point the scene's photo at the frame for each `t` (same deterministic approach).

### Workflow for the edit

1. Write `plan_v2.py`: one scene for every 3 to 12 s of narration, alternating footage scenes and graphics scenes. Every number in the script gets a `data-count` on its spoken word.
2. `python3 plan_v2.py` writes `graphics/scenes.json`.
3. Render stills at 6 to 9 key times and build a contact sheet. **Look at them.** Fix overlaps, bars running under text, and broken Telugu.
4. Render a 90 to 110 s preview first and send it to the user. After approval, render the full episode.

## 7. Music and sound

- **Music bed:** instrumental, light and curious, with Indian texture (soft tabla/mridangam, plucked veena or sitar motif, warm pads, about 100 BPM). Generate with ElevenLabs Music (`music_v1`, `force_instrumental: true`) or use a YouTube Audio Library track. For long videos use 2 or 3 different beds that change at chapter breaks.
- **Ducking:** music sits about 18 to 22 dB under the voice (sidechain compress on the voice).
- **Sound effects** (ElevenLabs sound effects; keep them subtle):
  - soft pop when a card or number appears
  - cash-register ding on money reveals
  - whoosh on chapter transitions
  - deep hit on the twist
  - ambient sizzle/street sound under food scenes
- **Final loudness:** −14 LUFS integrated, true peak −1.5 dB (ffmpeg `loudnorm`). AAC 192 kbps, 48 kHz stereo.

`scripts/mix.py` builds the mix from `timeline.json` cue points.

---

## 8. Render pipeline (commands)

Before step 1 always: `python3 scripts/lint_script.py episodes/<slug>` (0 errors). Voice: `CHAPTERS=<comma-separated scene names that get a chapter card> bun scripts/tts_elevenlabs.ts episodes/<slug>` (priming + drift check are automatic; `--reuse` rejoins without regenerating). Timeline: `python3 scripts/timeline_from_words.py` (run inside the episode folder after `falign.ts`) instead of `align.py`. Stills: `node scripts/stills.mjs <ep> <outdir> <t1> <t2> ...`.


Folder per episode: `episodes/<slug>/` containing `script.json`, `research.json`, `audio/`, `footage/`, `graphics/`, `out/`.

```bash
# 1. Voice (chunks per scene) + verification
bun scripts/tts_elevenlabs.ts episodes/<slug>
bun scripts/verify_voice.ts episodes/<slug>
# 2. Sentence timeline + word timings (audio/voice.wav, timeline.json, audio/words.json)
python3 scripts/align.py episodes/<slug>
bun scripts/falign.ts episodes/<slug>
# 3. Footage (Pexels/Pixabay video with keys; Wikimedia Commons photos via commons_fetch.py)
# 4. Edit plan -> graphics/scenes.json
python3 episodes/<slug>/plan_v2.py
# 5. Render frames -> mp4 parts (start end out [workers])
node scripts/render_v2.mjs episodes/<slug> 0 <duration> episodes/<slug>/out/v2/full 2
# 6. Music beds (scripts/music.ts, ElevenLabs music_v1, 2-3 beds) then mix: voice + ducked beds, -14 LUFS
#    (edit bed lengths/offsets in mix.sh to match chapter times)
bash scripts/mix.sh episodes/<slug>
# 7. Concat parts + mux -> out/v2/final.mp4
bash scripts/finish.sh episodes/<slug>
# 8. Thumbnail(s)
node scripts/thumbnail.mjs <photo> out/thumb_A.jpg '<red>' '<black>' '<yellow question>' '<strip with <b>numbers</b>>'
# 9. Upload final.mp4 + thumbnails + upload_kit.txt to storage (scripts/upload.ts) and show them in chat
```

Paid API scripts run from `backend/` with `bun --env-file=.env` and import `@vibecodeapp/proxy` first.

## 9. Quality checklist (all must pass before delivery)

- [ ] Script lint: 0 errors (no English announcer phrases, every chapter starts in plain Telugu, no next-topic tease).
- [ ] Voice start check: every chunk's first 12 s within 5% pitch of chunk 1 and not flat (`chunks.json` → `voiceOk: true`). Also scan the joined voice in 5 s windows (`voice_stats.py`) and look for any window with pitch more than 8% below the episode median or pitch range under 55 Hz; regenerate that chunk.
- [ ] Voice: one voice throughout; every chunk scores 0.93 or higher (or is checked number by number by hand) on transcription similarity; no clicks or long gaps at chunk joins.
- [ ] Every number spoken matches the number on screen and in `research.json`; totals recomputed in code.
- [ ] Sourced numbers show a source line; estimates show "అంచనా".
- [ ] No subtitles and no logo. Key words and numbers appear on their spoken words (spot-check 5 cues against words.json).
- [ ] Every Telugu label renders correctly at full size (no letter-spacing or uppercase on Telugu).
- [ ] No AI-generated imagery anywhere. No watermarks. No shot held more than 6 seconds without change.
- [ ] Contact sheet of 8 frames from across the video reviewed by you: readable text, no overlaps between counters, bars and labels, no blank frames.
- [ ] Loudness −14 LUFS ±1; music never louder than voice.
- [ ] Ends with the CTA question and the end card; total runtime within the target.

Look at frames yourself (extract stills with ffmpeg and view them) before saying the video is done.

---

## 10. Delivery kit (give the user all of this)

`templates/upload_kit_example.md` is the EP02 kit. Follow its structure.

1. **Final video** (1920×1080 MP4, about 140 MB for 9 min) uploaded to storage and shown in chat with `![title](url)`, plus the download link.
2. **Thumbnails: always make two (A/B)** and tell the user to upload both with YouTube Studio **Test & Compare**.
   - **A (approved reference style, `templates/thumbnail.html` via `scripts/thumbnail.mjs`):** bright, real photo where the business or its signboard is clearly visible in the lower 60%, and a white fade at the top. Centred stacked text:
     - Headline (120 to 130 px, Noto Sans Telugu 900): the money hook in **red** with a red swoosh underline, then the business name in **black**. Examples: "₹3 లక్షల వైన్ షాప్", "₹99 బిర్యానీ", "₹12 టీ".
     - **Yellow box:** the question, "ఓనర్ కి నిజంగా ఎంత మిగులుతుంది?" (or "నెలకి ఎంత మిగులుతుంది?", "లాభమా? నష్టమా?").
     - **Red tilted strip** with numbers in yellow: the tension line, e.g. "రోజుకి ₹19,178 TAX · మిగిలేది ఎంత?" or "అమ్మకం ₹6,000 · చేతికి ₹570?".
   - **B:** a dark variant with a different angle (a ratio or shock number, e.g. "36:1 · గెలిచేది ఎవరు?").
   - Rules: at most 3 text blocks and 12 words or fewer; no AI images; no drinking or close-up faces; nothing covering the signboard; channel name small at the very top only once it is finalised. View it at 320 px wide before delivering.
3. **Title** (under 70 characters, matching the thumbnail, not repeating it word for word): `<Business> Business: <₹ hook in Telugu>, ఓనర్‌కి ఎంత మిగులుతుంది? | Real Numbers`. Give one backup title.
4. **Description**, in this order:
   - a 2-line hook
   - "ఈ video లో:" with 5 or 6 ✔ points
   - the data honesty line ("numbers from govt notifications/news, dated; model-shop numbers are అంచనా")
   - ⏱ chapters (first is 0:00; take them from the chapter-card start times in scenes.json)
   - 📚 sources with dates
   - 📷 photo/footage credits (CC BY/BY-SA need the author and licence) and the 🎵 music / 🎙 AI-voice line
   - the 💬 comment question and the 🔔 subscribe line
   - **⚠️ DISCLAIMER** (always):
     - educational only, not advice
     - "No real shop owner is shown or named; figures are for a model shop"
     - "Narration is AI-generated (synthetic voice); facts are human-verified"
     - Creative Commons photos
   - **Sensitive topics** (alcohol, tobacco, gambling/lottery, betting, loans), add:
     - "We do not promote or encourage <X>"
     - for alcohol: "మద్యపానం ఆరోగ్యానికి హానికరం. Alcohol consumption is injurious to health. For viewers 18+."
     - for money topics: "Not financial or investment advice"
   - 3 hashtags.
5. **Tags:** 10 to 15, English and Telugu.
6. **Pinned comment:** the CTA question plus full credit links. **No list of upcoming topics** (section 0.1).
7. **Upload settings to tell the user:**
   - Altered/synthetic content: **No** (only the voice is synthetic; no realistic fake people or events)
   - Made for kids: **No**
   - Age restriction: off, unless the video shows consumption
   - Category: Education
   - Add the chapters
   - Use the end screen for the latest uploaded video (never a "coming next" topic card)
8. **3 Shorts** (1080×1920, 30 to 50 s) when asked ("render them" after a delivery means the Shorts): the hook + twist, the money reveal, and the practical tip. Build them from the finished episode (section 10.1), never with a new voice.

### 10.1 Shorts (approved EP04 method)

Cut Shorts **from the final episode** (same voice + music mix, so the voice never changes) and frame the 16:9 clip in a vertical layout. No new TTS, no re-render of the scenes.

1. Pick 2 to 4 segments per Short from `timeline.json` line times (start − 0.2 s, end + 0.2 s). Segments can be out of order: hook question → answer number → twist → the CTA line asking for a comment. 30 to 45 s total.
   - EP04: S1 = hook h01–h05 + resale b05–b06 + break-even b09 + comment b07 (36.6 s); S2 = bill total s11 + "who gets what" r01–r08 (38 s); S3 = bill h02 + 5 questions t02–t07 + comment v05 (43.2 s).
2. Copy `templates/shorts_spec_example.py` to `episodes/<slug>/shorts_spec.py`, edit segments, headline (2 lines, 2nd line with a gold word), `tag`, and timed number cards (numbers from `model.json`; card in-times on the spoken word, in output seconds). `list=True` for a numbered checklist (5 rows).
3. Run:
```bash
cd episodes/<slug> && python3 shorts_spec.py                     # -> shorts_spec.json
node <skill>/scripts/shorts_overlays.mjs shorts_spec.json tmp/shorts_png
python3 <skill>/scripts/shorts_build.py shorts_spec.json out/<final>.mp4 tmp/shorts_png out/shorts
```
4. Look at a 6-frame contact sheet of each Short (including the last 2 s) before delivering.

Layout (fixed in the scripts; learned the hard way):
- Headline top at y=120 (eyebrow `REAL NUMBERS · <tag>`, 84 px line + 90 px `nowrap` line). A longer 2nd line wrapped to 3 lines at 98 px; keep it ≤ about 20 Telugu characters.
- 16:9 clip 1080×608 at **y=470** with gold rules above and below.
- Number cards from **y=1120**, pitch **188 px** (cards are ~170 px tall; 160 px overlapped), list rows 120 px. Everything must end above **y≈1800**: YouTube's Shorts buttons and title cover the bottom, and the first layout (cards from 1250) clipped the last line.
- Telugu never in the letter-spaced mono eyebrow font: wrap it in a `letter-spacing:0` Noto Sans Telugu span. No emoji (headless Chrome has no emoji font).
- Audio: 60–80 ms fades at every join, 0.5 s fade-out at the end; the result measures −14 LUFS like the episode. The music bed can jump at joins; that is acceptable for Shorts.

---

## 11. YouTube policy guardrails

- YouTube demonetises "inauthentic" mass-produced content. Every episode must have **original research, a unique angle and real value**. Never reuse a script with swapped nouns.
- Disclose AI use when YouTube asks: the voice is synthetic. Tick "altered or synthetic content" only if the video shows realistic people or events that did not happen. A narrated explainer with stock footage normally does not need it, but follow YouTube's current rules.
- Only use footage and music whose licence allows commercial use on YouTube. Keep the manifest.
- Never show a real, identifiable small-business owner's face or name with financial claims about them without permission. The model shop is always a composite: "ఒక model బండి" ("a model cart").
- No financial advice language ("guaranteed profit"). Say "మా లెక్క ప్రకారం" ("by our count").

---

## 12. Reference: pilot episode (EP01, Mirchi Bajji)

The numbers model, good for checking your maths style:

| Item | Per day |
| --- | --- |
| Sales | 500 bajjis × ₹10 = ₹5,000 |
| Besan | 8 kg × ₹90 = ₹720 |
| Bajji mirchi | 12.5 kg × ₹60 = ₹750 |
| Oil | 5 L × ₹130 = ₹650 |
| Gas (commercial 19 kg, ₹3,081, Goodreturns, 21 Nov 2026) | ÷ 4 days = ₹770 |
| Onion, masala, plates | ₹350 |
| Helper | ₹500 |
| **Total cost** | **₹3,740** |
| **Owner keeps** | **₹1,260/day → ₹2.52 per bajji → about ₹30,000/month** (26 days, minus ₹3,000 spot rent) |

The twist was "it's not the flour, it's the gas". Every episode needs one twist like that.

## 13. Production lessons EP08–EP09 (fish pond, natu kodi)

- **Voice chunks ≤1,000 characters** (`MAX` env, default now 1000). eleven_v3 silently cut a 1,390-character chunk mid-chapter in EP08 (~20 s of narration lost); the transcript check caught it only because the transcript ended early. Split long chapters into `price` / `price2` scenes at a natural sentence. Always compare the END of each chunk's transcript with its text.
- **Drift that survives 4 takes = rewrite the first line calmer** (EP09 "ఇప్పుడు అసలు లెక్క వస్తుంది. ఈ వ్యాపారాన్ని నిలబెట్టేది, ముంచేది ఇదే." came out 10–15% deeper 4/4; "సరే, ఇక అసలు లెక్క నెమ్మదిగా చూద్దాం…" passed at 4.2%). Dramatic announcer lines make Roger drop his pitch.
- `GAP_CHAPTER` / `TAIL` env vars in `tts_elevenlabs.ts` (1.5–1.8 s) to fit 8–10 min without speeding the voice. Re-join with `--reuse` (no new API calls).
- `tx_seg.ts <wav|m4a> <start> <dur>` transcribes any slice: use it to confirm a suspected cut-off and to check the voice is clear over the final mix.
- **User's AI clips (Gemini)** carry a sparkle watermark at x≈1135–1195, y≈575–630 of 1280×720. Crop `crop=1120:630:8:0,scale=1920:1080:flags=lanczos,unsharp=5:5:0.4`, `-an`, then frames into `footage/clips/<name>`. Reject clips with a talking close-up face (looks AI).
- **No backend in a website-only project:** put the scripts in `.vibecode/tools/telugu/` (see vibecode-apis bespoke-media step 1) and run from `.vibecode/tools` with `bun --env-file=.env telugu/<script>`. Render scripts now find `engine.html` next to themselves.
- **Shell gotchas:** never `until ! pgrep -f <name>` (matches the waiting shell); wait on a log line instead (`until grep -q "part1.mp4" render.log`). Inside `while read` loops always `ffmpeg -nostdin`. Never `pkill -f` a pattern that appears in your own command.
- **HUD**: the per-batch ledger (`hud(frm,to,t,label)`) must never mix scenarios (EP08 showed +₹1,29,900 when the script said +₹67,500); hide it in scenes that switch scenario and restart from the baseline.
- **Shorts v2:** put moving footage (AI clips) in the 16:9 frame instead of the episode's dark cards (the cards already show below): build a b-roll video the exact length of the cut audio (`tpad=stop_mode=clone` so short clips never shorten it), mux with the concatenated episode audio, then run `shorts_build.py` with one segment `(0, T)`. Example spec: `templates/shorts_spec_natukodi.py`.
- **Keep the project small:** render parts, frames and wavs go to `/home/user/media/<ep>/` after delivery; uploaded finals are listed in `MEDIA.md`. A 3 GB project failed to save.
- Reference edit for an 8-minute animal episode: `templates/plan_natukodi_example.py` (copy `templates/plan_helpers.py` next to it as `plan_head.py`; photo picks go in `photos.json`).

## 14. Lessons EP10 (100 గొర్రెల మంద, Dec 2026) — read before the next episode

**Analytics after 12 h:** 2.2K views (857 engaged), 11.1K impressions, **CTR 6.2%**, **AVD 4:05 (38%) of 10:37 = best ever** (goat 3:02), 64.8 watch hours, 73% Browse / 21% Suggested (the goat follow-up worked: Suggested is now big). But **only +3 subscribers and very few likes**. The 10-minute length the user asked for held attention; the problem is conversion, not retention.

**Subscriber/like fixes (do all in every script):**
1. **Give a reason, not a request.** "సబ్‌స్క్రైబ్ చేయండి" alone does nothing. Say what they get: "ప్రతి వారం ఒక పల్లె వ్యాపారం — మేకలు, గొర్రెలు, కోళ్లు — ప్రతి రూపాయి లెక్క. ఈ సిరీస్ మిస్ కాకూడదంటే సబ్‌స్క్రైబ్." Never name the specific next topic (0.1).
2. **Ask for the like at the moment of value**, right after the biggest useful payoff (e.g. after "కాంటా వేస్తే నెలకు ₹5,500 ఎక్కువ"): "ఈ ఒక్క విషయం ఉపయోగపడితే ఒక లైక్ కొట్టండి, మీ ఊరి కాపరికి షేర్ చేయండి." Likes asked for at the end never happen (38% are gone).
3. **Subscribe ask early too** (~1:30, after the clarity chapter answers viewers' comments: "మీ కామెంట్లకి జవాబు ఇచ్చే చానెల్ ఇది"), then after the main number, not only at the end.
4. **A comment prompt with a choice** (A or B) in the middle, not only at the end: "కాంటా వేస్తారా, కంటితో కొంటారా? 1 లేదా 2 అని కామెంట్ చేయండి." Easy answers get comments.
5. **Reply to/heart comments in the first hours and pin a question.** Answering commenters on screen (the ₹400 vs ₹1,000 goat comments) is a strong subscribe trigger: name it as "మీరు అడిగారు".
6. End screen: subscribe element + the previous animal episode; add every animal episode to one playlist "పల్లె వ్యాపారం లెక్కలు".

**Production lessons (bugs the user caught):**
- **Source lines overlapped numbers.** `.src` is `position:absolute`; inside a `BOX`/positioned card it anchors to the box, not the screen. Use the `card()` helper in `templates/plan_sheep_example.py`, which moves every `<div class="src">` to the scene's top level. After the plan, render stills of every dark card at `end − 0.3 s` and look at them.
- **Never patch a re-render by overlaying segments.** Patched segments ended a frame early and a removed photo flashed for 1 frame (user saw it at 2:26). Any footage change = full re-render (~55 min on 2 CPUs). Then check the first and last frame of every footage scene (contact sheet) plus a 10 fps strip around any changed cut.
- **No real people's faces** from Commons (portraits, shop customers, a woman with goats). Use flocks, animals, hands, people from behind or far away. The user's AI clips are fine (no real person) but tick "Altered or synthetic content: Yes".
- **Commons search returns non-photos** (the "veterinary" query returned a data chart). Look at every sheet image before using a key; drop charts, maps, paintings, satellite images.
- **AI clips (user's Gemini):** crop `crop=1120:630:8:0,scale=1920:1080` removes the sparkle logo; `-an` mutes; use them for the whole hook (first ~30 s) so the click feels "all video", then at 6-8 key moments.
- **Voice:** 15 chunks, 2 drifted (a list-opening "ఖర్చులు: మేత, మందులు…" started 7% low; a "ఇప్పుడు మొదట్లో చెప్పిన…" started 8% high). Rewriting the first line calmly ("ఇక ఖర్చులు నెమ్మదిగా చూద్దాం." / "సరే, … ఇప్పుడు నెమ్మదిగా మాట్లాడుకుందాం.") passed first take. `GAP_CHAPTER=1.8 TAIL=2`, 7,470 chars → 10:37.
- **Music:** 4 beds (curious → pulse → dark for the risk chapter → warm ending), `BEDS_AT=4,8,9` = chapter numbers where beds switch; check the dark bed lands on the risk chapter. Example prompts: `scripts/music_beds_sheep.ts`.
- **timeline_from_words.py** needs an existing `timeline.json` with `duration`: write `{"duration": <voice.wav seconds>, "lines": []}` first.
- **Website-only Vibecode project:** tools live in `.vibecode/tools/` (backend starter + proxy keys), scripts copied to `.vibecode/tools/telugu/`, episode working files in `/home/user/media/<ep>/` (never in the project), uploads listed in `MEDIA.md`.
- **Thumbnail:** user replaced our "100 గొర్రెల మంద" thumbnail with "₹11 లక్షల మంద · పెట్టుబడి ₹11L · లాభం ₹?" and got 6.2% CTR — the investment-led thumbnail worked for this topic; keep A/B testing both styles instead of treating rule 0.2.2 as absolute.

## 15. Two formats, two looks (decided Dec 13, 2026)

> **Superseded for visuals by §17 (Dec 2026).** The dark editorial engine and yellow calculations are retired; keep §15 only for channel/format strategy.

Channel = "Income Explains" (@IncomeExplains): businesses, startups, money, brand stories in simple Telugu. Competitors (Vikram Business Talks, Nihar Explains, etc.) run the same "real numbers" format and copy topics (Vikram posted a ₹99 biryani video too), so the look and the angle must be ours.

**Do NOT change everything.** Rural/animal money-math (goat 56K, broiler, milk, natu kodi, sheep: ~75% of all views, best AVD 4:05) keeps the **Style A** look below. Startup/brand stories get a **separate Style B** look. Run them as two series with their own playlist, thumbnail frame and intro sting, roughly 3 Style A : 1 Style B until Style B proves itself.

**Style A — "పల్లె లెక్కలు" (village money). Keep the dark editorial engine, upgrade:**
- Visual change every 2-3 s (was 3-5): alternate footage → number card → footage; never a static card over 4 s.
- **Number punch:** big reveals get a 1.06× zoom-in + `hit` SFX + 2-frame white flash; minor numbers keep the soft tick.
- **Chapter progress bar** (thin gold line at top with 10 dots) so viewers see how far they are; replaces the plain chapter card after chapter 3 (cards are 2 s dead time).
- **Ledger HUD** visible through the whole money part (not only one chapter).
- **On-footage kinetic words**: 1-3 key words per sentence typed on the footage (no subtitles), e.g. "₹1,200 పోతాయి".
- AI hook clips (user's Gemini) for the first 30 s, then every 60-90 s one AI clip as a "breather".
- Mid-video like/subscribe asks with a reason (section 14).

**Style B — "Brand Story" (startups, companies, founders).** Story first, numbers second:
- Cold open on the most dramatic moment ("2008. One small cafe. Today ₹X crore.") then rewind.
- **Timeline spine:** a horizontal year ruler that slides between eras; every era gets a year stamp.
- **Paper/newspaper look:** archival photos (Commons) on a warm paper texture, torn-edge cut-outs, highlighted newspaper headlines (recreate the headline as text, never screenshot paywalled pages), map zooms (city → street) for "where it started".
- **Founder as a character** (photo only if Commons/press-free; otherwise silhouette/hands), with "turning point" cards in red.
- Brand logos only as plain text in their colour (no logo images = no claims).
- Faster music with a 3-act shape: humble start (warm) → growth (driving) → crisis (dark) → today (big).
- Length 9-11 min; one key business-model diagram (how the money flows) built as an animated flow chart.

**Next topics (order):**
1. Oil palm — "1 ఎకరం ఆయిల్ పామ్ తోట: 4 ఏళ్ల తర్వాత నెలకి ఎంత?" (Style A; user's idea; FFB ~₹22,658/t Nov 2026; yield ~5 t/acre in year 4).
2. A Style B pilot on a Telugu-pride brand (e.g. a Hyderabad biryani brand's story), researched first.
3. Back to animals (quail / duck flock / buffalo dairy) between Style B tests.

## 16. Lessons EP11 (1 ఎకరం వరి, Dec 2026) and EP12 — read before the next episode

**EP11 analytics (first days):** ~15K views but **AVD 2:20 of 10:46 (~22%)**, down from EP10's 38%. The click worked; the length and the slow middle did not. Rules from now:
- **Target 8:30–9:00** (~6,400 Telugu chars). EP11 at 7,850 chars ran 10:46.
- **Hook with a tie/twist that is only paid off late** ("180 అమ్మితే ₹19,000 … 138 దగ్గర ఇద్దరూ సమానం!") instead of revealing the answer up front.
- Keep the subscribe ask with a reason at ~1:30, like/share at the biggest payoff, and one 1-or-2 comment poll in the middle (all used in EP11/EP12).

**User-supplied scripts:** the user now writes the script. Keep it nearly verbatim; only (1) verify every number in code, (2) add retention asks, (3) rewrite a chapter's first line calmly if its voice drifts. Their `[ ]` notes are screen directions; follow them (e.g. "label the chicken side 'నాటుకోళ్లు · సోనాలి ఉదాహరణ' from the first frame", "price per bird vs per live kilo").

**Voice reference (EP12 bug):** an excited hook chunk ("ఇద్దరికీ సమానం!") became the pitch reference (127 Hz vs Roger's 116 Hz) and every calm chapter failed the drift check. Always pass the channel reference: `REF='{"f0": 115.9, "range": 84.9}'` (Roger, EP11 chunk 1). With REF set, chunk 1 is not checked, so look at its pitch yourself.

**Gemini clips and images:**
- The user's clips often repeat another clip's first 10–30 s; new footage starts later (e.g. at 0:31, or "from 10 s", "from 20 s"). Make a 1 fps contact sheet of every clip plus `select='gt(scene,0.3)'` cut times, then cut each unique shot once with `scripts/gemini_cut.sh` (crops the sparkle logo, mutes).
- Gemini still images (2720×1530): `crop=iw*0.9:ih*0.9:0:0` removes the logo; use them as `photo` scenes (Ken Burns) from `footage/stills/`. Point `ph()` at that folder.
- AI footage is short (~90–120 s unique per episode). Assign each clip time range once (log `(scene start, clip in, clip out)` and check overlaps), and use `autofit()` from `plan_helpers.py`: a scene longer than its clip is slowed ≤1.8×, then continues on a photo — never a frozen last frame.

**Retention fixes in the edit:**
- **No empty dark card:** the first render of EP11 had ~12 cards showing only a tiny eyebrow for 2–4 s. `engine.html` now renders dark-card eyebrows at 46 px as a title; give every card a headline or the first row within 0.5 s (`min(word_time, start+.5)`), keep only the result number on the spoken word. Check stills at `start+1.6` of every dark card before the full render.
- `like(t0)` pill (LIKE → LIKED + SHARE) beside `sub()`; generate `like.mp3` and a `thud.mp3` (sack on a scale) with ElevenLabs sound-generation once.
- Music drop for the big reveal: `MUTE="a-b" python3 scripts/mix_v3.py …` (music at 4% in that window) plus ~1.2 s of inserted silence in voice.wav before the reveal (shift words.json/timeline.json).
- Reference plan: `templates/plan_paddy_example.py` (running ledger HUD through the cost chapters, two-column own-vs-lease cards, auto-fit, early rows).

**GitHub:** never commit a GitHub token, research for unpublished topics, or idea pitches. Push with the token only in the remote URL of a temp clone, then delete the clone.

## 17. PREMIUM EDITING STYLE (final, approved on EP13 oil palm, Dec 2026) — the channel's look from now on

Approved by the user after three rounds of feedback. Everything below is the final rule set. The mistakes found along the way are listed at the end so they are never repeated.

### Files
- Engine: `scripts/engine_v3.html` (render with `scripts/render_v3.mjs <ep> <t0> <t1> <out.mp4> [workers]`; stills with `stills_v3.mjs`; contact sheets with `sheet_v3.sh out.jpg t1 t2 …`). Always pass `LOGO=<channel logo png>`.
- Reference edit plan: `templates/plan_v5_oilpalm_example.py`. Helpers: `foot`, `lt`, `ltc` (lower third with portrait), `pap` (glass calc), `card` (rare white), `chapter`, `roll`, `cnt`, `vbars`, `ledfoot` (top-right calc box), `pf` (portrait), `sub_dock`, `like_dock`, crossover SVG chart.
- Character portraits: `scripts/char_portraits.ts <outDir>`; music: `scripts/music_bed_calm.ts` (+ `music_beds_oilpalm.ts` for the other moods); SFX: `scripts/sfx_premium.ts`; mix: `scripts/mix_v4.py <ep> bedA,bedB,… ` with `BEDS_AT=` chapter numbers.

### Look
- **Footage first.** Most of the video is the user's AI clips and Creative Commons photos, with a light bottom gradient and white text (Anek Telugu). Small `0N · chapter` tag top-left.
- **Calculations = "glass":** the current footage blurred 12px, lightly dimmed, white ink, accent `#ff8a4c`, green for profit, soft red for costs. NOT a black screen, NOT a full white video.
- **White paper (`#f4f1ea`, black ink) only for chapter cards and the end card.** Chapter card = "అధ్యాయం 0N / 08" + title. No progress dots.
- **Running cost list** = small frosted box at top-right (`.calc`) over full-width footage, one row appears per spoken cost. No half-screen panels.
- **Characters always have a face:** painterly portrait (cream background) matched to the clips' wardrobe. Show it whenever the narrator names the character: intro lower third, quotes, "X's math" scenes, comparison cards, chart line ends.
- Numbers in Inter Tight (tabular) and they roll and land on the spoken word. Hero line-height 1.06 so commas never touch the label below.
- Subtle film grain. Less text: one kicker + one headline OR one number per scene.

### Motion
- Fade + 26px rise + blur-to-sharp for text (`data-in`, `data-mask`), soft scale-in for cards (`data-sx`), growing bars, SVG lines that draw. Nothing else.
- Never: masks with `overflow:hidden`, stamps, pops, overshoots, flashes, shakes.

### Subscribe / like template (reuse every video)
Dark pill: channel logo + "Income Explains" + white Subscribe → cursor click → "Subscribed" + bell. **Never show a subscriber count.** Like/Share pill in the same style after the biggest payoff. Fade the lower third out first.

### Sound
- Calm beds only: felt piano, slow strings, soft bansuri. No pulsing arpeggios or synths, especially under money math.
- Beds are low-passed at 7 kHz, compressed and at −17 dB, with deep sidechain ducking under the voice. Final mix −14 LUFS.
- No tick sound on counters. Hits at −12 dB or softer. Whoosh only on chapter cards.

### Story honesty
Characters and their village are examples. Open with "<పంట> పండే ఒక పల్లె అనుకోండి…" and "మా ఉదాహరణకి, …" before the names, and never name a real village for invented people. Repeat "మోడల్ రైతులు · అంకెలు నిజమైన ధరల నుంచి" around 1:00. The description says the village and names are fictional.

### Footage handling
- Gemini clips: `gemini_cut.sh` (crops the bottom-right sparkle watermark, mutes).
- Skip segments where an AI face turns to the camera, and use `rate` < 1 to stay inside the good part. Autofit slows a clip instead of freezing its last frame.
- Commons photos come from `commons_fetch.py`, credited in the description. Re-crop any watermark or date text.

### Mistakes made on EP13 (never repeat)
1. Masked line reveals clipped Telugu halants, vowel marks and vattulu. Use fades instead.
2. Telugu inside number fonts fell back to a pixel bitmap font. Every Inter Tight stack falls back to Anek Telugu and `.te` is `!important`. Never letter-space Telugu.
3. Making the whole video white paper (the user only liked the white chapter cards). Before that, a dark canvas with yellow numbers (disliked).
4. Showing a character's name over an empty landscape. Always show the portrait.
5. A "counting money" music bed with a pulsing arpeggio, plus tick SFX on every counter, irritated the viewer.
6. Chapter progress dots: useless, and the current dot never moved (`.cur` class clash with the cursor).
7. Half-screen ledger panel looked like a slider. Use the top-right calc box.
8. A repeated TTS take ("నెలకి పదిహేను వేలు" twice) passed the transcript score. After TTS, scan `words.json` for >1.2 s gaps inside lines and transcribe them with `tx_seg.ts`. Fix by cutting the take from `chunk_XX.wav` at silence boundaries, then `tts_elevenlabs.ts --reuse` → `falign.ts` → `timeline_from_words.py`.
9. Script IDs must be unique per section (intro/invest both became `inXX` and broke chunking).
10. Chapter cards must hold ≥2.5 s. The first footage starts later if the narration begins immediately.
11. Check full-res stills mid-animation (not only settled frames) before rendering; keep the final file under 500 MB for upload (crf 21).

### EP14 (drone spraying, Dec 2026) — reusable how-to and lessons
- **Gemini clips now come at 1280×720.** The sparkle sits near x≈1150, y≈600, so the old `crop=1120:630:8:0` leaves it visible. Use `CROP=1024:576:100:20 bash gemini_cut.sh …` (`gemini_cut.sh` reads `$CROP`). Always check the bottom-right of a cut frame before editing. Gemini stills (2688×1512): `crop=iw*0.9:ih*0.9:0:0`.
- **Clips with visible AI faces** (the user flags them): use them only as blurred `glass` backgrounds (e.g. an SHG meeting behind the subsidy numbers), or use the back-view part with `rate` < 1.
- **One main character works better than two** (user feedback on EP13). Make the portrait match the clip's wardrobe (Saroja: green saree with gold border, jasmine in the bun) with `scripts/char_saroja.ts` / `char_portraits.ts`. Use `background-position:50% 18%` so the face stays in the card.
- **New plan helpers** (`templates/plan_ep14_drone_example.py`):
  - `HOLD`: scenes can't start until 2.6 s after a chapter card, so cards never flash.
  - `NCH`: the chapter total shown on cards.
  - `wn(id, key, nth)`: the nth occurrence of a word (e.g. "నాలుగు వందలు" vs "నాలుగు లక్షలు" in one line).
  - `calcbox`/`calcfoot`: generic top-right lists, for package contents and the yearly ledger.
  - `duo(...)`: two comparison cards.
  - `big()`: a hero number that rolls in.
- **A chapter's first short line** (e.g. "కానీ ప్రతి రోజు సీజన్ కాదు") is covered by the chapter card. Don't give it its own scene.
- `timeline_from_words.py` no longer needs an old timeline.json; it works on a brand-new episode.
- Music can be reused across episodes: bedA (curious) → bedB2 (calm, money chapters) → bedC (tension, risks) → bedD (hopeful, setup/verdict); `BEDS_AT` = chapter numbers where each bed starts.
- Honest-twist research pays off: check WHO a subsidy is for and whether the scheme period is still open. Say both on screen and in the description.
