# Personal Branding — Master Asset Map, Video Analysis & Editing Plan

> **Status:** Analysis & planning only. **No video files, audio files, or project folders have been modified or rendered.**
> **Generated:** 2026-12-30
> **Workspace:** `c:\Users\pnara\Downloads\Personal Branding`

---

## 1. Standing Rules & Preferences for This Series

1. **Remove repeated words / false starts ONLY.** Do **not** cut empty, silent, or "staying still" pauses.
2. **Keep originals untouched.** Always write edits to a new output file (e.g., `exports/reel_01_master.mp4`).
3. **Target platform:** Instagram Reels (`1080×1920`, 9:16 vertical, `30 fps` CFR, H.264 `yuv420p`, AAC stereo 48 kHz, `-14.0 LUFS`).
4. **Always keep universal 9:16 safe zones** so captions/graphics survive Instagram Reels, TikTok, and YouTube Shorts UI overlays.
5. **Align SFX by peak transient**, not file start: `sfx_start_time = visual_event_time - peak_time_s`.

---

## 2. Workspace Inventory Summary

| Item | Path | Count / Size | Notes |
| --- | --- | --- | --- |
| **Source Reel Video** | `IMG_2112-esv2-71p-bg-15p-music-41p.mov` | 1 file · 90.28 MB · 79.25 s | Voice-enhanced (`esv2`) iPhone portrait MOV |
| **Background Songs** | `Viewcci Background Songs/` | **32 MP3s** across 4 mood folders | Mix of cinematic, ambient, synth, hip-hop, indie |
| **Sound Effects** | `Viewcci Sound Effects/` | **20 MP3s** across 5 function folders | Popup, Reveal, Suspense, Transition, Zoom |

---

## 3. Source Video Analysis (`IMG_2112-esv2-71p-bg-15p-music-41p.mov`)

### 3.1 Technical Specs (`ffprobe` + `librosa` + `ebur128`)

| Property | Measured Value | Editing Implication |
| --- | --- | --- |
| **Container / Size** | QuickTime `.mov` · 90.28 MB (`90,277,685` B) · `9.11 Mbps` | Standard export to `.mp4` with `+faststart` |
| **Video Codec / Pixel** | H.264 (High@L4.0) · `yuv420p` · 8-bit · SDR (`bt709`) | No HDR/Dolby Vision conversion needed |
| **Coded vs Display Size** | Coded `1920×1080`, Display Matrix **rotation `-90°`** → **Display `1080×1920` (9:16 portrait)** | **Critical gotcha:** bake rotation on pre-encode so overlays/HyperFrames never misread orientation |
| **Frame Rate / Frames** | `r_frame_rate: 30/1`, `avg_frame_rate: 356550/11881` (**30.010 fps**) · `2377` frames | Slight VFR; conform to strict **CFR `30 fps`** with `-g 30` (1 s keyframes) for glitch-free seeking in HyperFrames |
| **Duration** | Video `79.207 s` · Audio `79.252 s` | Clamp composition/timeline `data-duration` to **`79.20 s`** (or ~`78.30 s` after the 0.90 s repeat cut) |
| **Audio Stream** | AAC-LC · `48000 Hz` · Stereo (2 ch) · `129.6 kbps` | Clean match for final delivery |
| **Loudness / Dynamics** | **Integrated `-20.7 LUFS`** · `LRA: 3.6 LU` · Peak `-3.6 dB` | Very even, already speech-enhanced; boost **+6.5 dB with limiter** to hit Instagram's **`-14.0 LUFS`** target (`-1.0 dBTP` ceiling) |
| **Noise Floor / BGM Check** | 5th pct **`-64.0 dB`** · Head (0–0.7s) `-62.1 dB` · Tail (last 1.2s) `-62.9 dB` | **Confirmed clean dry voice** (despite `bg-15p-music-41p` in the filename, there is virtually no audible music bed or hiss). Ready for curated BGM + SFX + dynamic carve! |

### 3.2 Visual, Lighting & Subject Position Analysis (Measured on 40 frames at `1080×1920`)

Face detected in **40 / 40 sampled frames (100% presence)** using OpenCV Haar detection + visual frame inspection:

| Metric | Min | **Median** | Max | Notes |
| --- | --- | --- | --- | --- |
| **Face Center X** | 38.9% (`420 px`) | **53.0% (`572 px`)** | 65.9% (`712 px`) | Slightly right-of-center early; gentle natural leaning |
| **Face Center Y** | 32.8% (`630 px`) | **35.2% (`676 px`)** | 39.1% (`751 px`) | Rock-steady vertical framing |
| **Face Top (forehead)** | 16.7% (`321 px`) | **18.6% (`358 px`)** | 22.7% (`436 px`) | Hair extends higher to **~`y = 135–210 px`** (7–11%) — **tight headroom** |
| **Face Bottom (chin)** | 47.8% (`918 px`) | **52.2% (`1004 px`)** | 56.1% (`1077 px`) | Chin never drops below **`y = 1077 px`** |
| **Face Width** | 49.8% (`538 px`) | **59.8% (`646 px`)** | 64.5% (`697 px`) | Close-up talking head |
| **Overall Luma (0–255)** | — | **71.1 / 255** | — | Moody dark editorial aesthetic |
| **Chest Turtleneck Luma** | — | **41.1 / 255** | — | Near-black matte surface — **ideal natural caption backdrop** |

**Visual Observations from Real Frames (`contact_sheet.jpg`, `0.5s`, `20s`, `40s`, `60s`, `77s`):**
- **Background:** Dark teal-slate faux-marble wall — pairs naturally with warm skin tones. Very strong personal-brand look.
- **Wardrobe:** Solid matte black turtleneck + thin silver chain looping down to ~`y = 1450 px`.
- **Lighting:** Warm key light from **viewer's left / speaker's right** (nice cheek highlight, soft shadow falloff on viewer's right).
- **Framing flaw to note:** Top-left corner (`x ≈ 7–44%`, `y ≈ 0–11%`) shows a **partially cropped framed picture with a brown/gold border** and a thin peach strip along `y ≈ 0–4%`.
  - *Easy fix during editing:* On punch-ins (`1.10×–1.14×`), shift the crop anchor slightly down-right so the frame disappears completely; on base shots (`1.00×`), apply a subtle top edge vignette (`rgba(0,0,0,0.35)` → transparent by `y = 200 px`) so the eye goes straight to the speaker's eyes.
- **Hand gestures:** Expressive right-hand gestures enter lower-left/bottom around `00:27`, `00:55`, `01:03`, `01:07`, `01:15`.
- **Slight motion softness:** Brief lean-in/focus softness at `00:00.5` and `01:17`; sharpest through `00:20–01:00`.

### 3.3 Exact Safe-Zone & Caption Geometry (`1080×1920`)

- **Universal 9:16 Safe Zone** (TikTok + Reels + Shorts):
  - Vertical: **`y = 288 px` to `1248 px`**
  - Horizontal: **`x = 120 px` to `888 px`** (narrows to **`x = 780 px`** below `y = 840 px` for right-side action rail)
- **Golden Caption Zone (Black Turtleneck Chest):**
  - Top edge: **`y = 1090 px`** (strictly below lowest chin `1077 px` in 40/40 frames)
  - Bottom edge: **`y = 1245 px`** (strictly above `1248 px` UI cutoff)
  - Center horizontally (`x = 120..780 px` safe width ≈ `660 px` max-width for universal cross-post, or up to `768 px` for Reels-only)
  - **Why this works:** Contrast exceeds 15:1 naturally against the `41.1/255` black turtleneck — **no heavy box/bar needed**, just crisp type + subtle drop shadow so the thin silver chain doesn't slice thin strokes.
- **Text-behind-speaker note:** Because headroom is tight (`y ≈ 135–210 px`), avoid putting giant headline text behind the head on the un-zoomed base shot. Use **full-frame Coverr B-roll**, **chest-zone captions**, and **clean top-band kicker badges** (`y = 290–350 px`) or **split-screen graphics** instead.

### 3.4 Context & Core Message

- **Genre:** Tech / AI / Digital Privacy / Marketing Algorithm Explainer (Personal Branding Pillar #1)
- **Core Thesis:** *"Your phone isn't listening to your mic — Instagram's algorithm already predicts what you want to buy from your cross-platform digital behavior."*
- **Narrative Structure:**
  1. **Hook (`0.00–8.38s`):** Relatable scenario — talk about buying a product with a friend → instantly see an ad on Instagram.
  2. **Common Myth (`8.92–11.84s`):** "Your mobile just listened to your conversation."
  3. **Curiosity Pivot (`12.28–14.14s`):** "But the real reason is even more interesting."
  4. **Truth Reveal (`14.68–23.80s`):** It doesn't need your mic — it has your **digital behavior**.
  5. **Concrete Example & Data Pipeline (`24.22–53.82s`):** Shoe website → search → cart / wishlist → companies store actions → sell data to Meta Ads → Instagram algorithm aggregates cross-platform signals → predicts purchase intent.
  6. **Payoff Reframe (`54.26–67.74s`):** Not a random coincidence — algorithm predicted it from external app signals.
  7. **Memorable Closer (`68.42–77.80s`):** Don't fear the mic; fear an algorithm that predicts what you want before you know it.

### 3.5 Full Timestamped Transcript (Verified: `faster-whisper small` + Direct Audio Listening)

Detected language: **English (`en`, probability `0.990`)** · **268 words** · **79.25 s**

| Segment (s) | Spoken Text |
| --- | --- |
| `0.00 – 4.98` | Have you ever talked about buying a particular product with your own friend and now suddenly |
| `4.98 – 8.38` | Instagram shows advertisement about this product into your own feed. |
| `8.92 – 11.84` | And now you may think that your mobile just listen to your entire conversation. |
| `12.28 – 14.14` | But the real reason is even more interesting. |
| `14.68 – 18.86` | Your mobile or Instagram doesn't really have to listen to your conversations to understand |
| `18.86 – 20.46` | and predict what you might actually need. |
| `20.88 – 22.12` | It actually has something else. |
| `22.68 – 23.80` | It has your digital behavior. |
| `24.22 – 25.08` | Think about it. |
| `25.50 – 28.62` | You might have gone into any of the shoe websites and then searched for your own |
| `28.62 – 33.42` | favorite shoes and then added it to your cart or moved it to your own wish list and now these |
| `33.42 – 38.68` | companies store each and every action that you take inside their platform and can sell these data |
| `38.68 – 43.06` | to advertisement platforms like Meta's own advertisement platform and as you all know |
| `43.06 – 48.24` | Instagram is one such Meta's advertisement and which has this own sophisticated algorithm |
| `48.24 – 52.66` | which can use all of the signals from Meta's platform and then predict what you |
| `52.66 – 57.28` | might actually want to buy. So, the next time you see any of the advertisements in your |
| `57.28 – 61.84` | own feed it is not a random coincidence. It is that the algorithm predicted what you |
| `61.84 – 66.44` | might actually need to buy **~~in this entire~~** by using these entire signals it collected |
| `66.44 – 70.52` | from other applications. So, you do not really have to be scared about whether your mobile |
| `70.52 – 74.44` | listens to your conversation, but what you have to be scared of is Instagram has an |
| `74.44 – 77.80` | algorithm which can predict what you might actually be interested to buy. |

---

## 4. Repeated-Words Cut Sheet & Preserved Pauses

### 4.1 Cut to Execute (Repeated Words / False Start ONLY)

| # | Remove Range (s) | Removed Duration | Spoken Context | After Cut | Audio Seam Details (RMS Verified) |
| --- | --- | --- | --- | --- | --- |
| **1** | **`63.35 – 64.25`** | **`0.90 s`** | `"...need to buy [**in this entire**] by using these entire signals..."` | `"...need to buy **by using these entire signals**..."` | Clean dip `-46.9 dB` at `63.35 s` after `"buy"`; transition dip `-39.1 dB` at `64.25 s` before `"by"`. Apply `15 ms` equal-power audio crossfade & cover visually with B-roll or quick punch-in (`1.00× → 1.12×`) so no jump cut shows. |

> **Estimated post-cut duration:** `79.20 s - 0.90 s` ≈ **`78.30 s`** (fits Instagram Reels limit easily; under 90 s).

### 4.2 Flagged — DO NOT Auto-Cut (Respecting Your Rules)

| Timestamp | Observation | Why Preserved |
| --- | --- | --- |
| `32.35 – 32.80 s` | Whisper flagged low-prob word `"and"` — **RMS check proved it is pure quiet silence (`-52` to `-70.7 dB`)**, not a word. | Silent pause / breath before `"wish list"`. **Keep untouched.** |
| `40.3 – 44.9 s` | `"Meta's own advertisement platform ... Instagram is one such Meta's advertisement"` | Grammatical sentence phrasing, not a duplicate stumble. Cutting would break grammar. |
| `45.5 – 49.4 s` | `"which has this own sophisticated algorithm which can use all of the signals"` | Part of scripted flow — keep intact. |
| Throughout | Habitual phrases: `"your own"` (5×), `"actually"` (5×), `"entire"` (2× after cut) | Natural delivery habit; do not hack mid-sentence. See §9 for future script tightening. |

### 4.3 Detected Silent / Still Pauses — **ALL PRESERVED (DO NOT CUT)**

Detected via `silencedetect=noise=-35dB:d=0.4`:
`0.00–0.75s` (0.75s head), `8.39–8.83s` (0.45s), `11.96–12.41s` (0.45s), `14.21–14.70s` (0.50s), `20.43–20.99s` (0.56s), `22.07–22.76s` (0.69s), `23.91–24.53s` (0.62s), `25.10–25.58s` (0.49s), `32.35–32.88s` (0.53s), `41.93–42.35s` (0.42s), `53.83–54.37s` (0.55s), `55.08–55.55s` (0.47s), `67.95–68.54s` (0.59s), `77.84–79.25s` (1.41s tail).

> **Note:** Those natural `0.42–0.69 s` pauses actually **help** editorial pacing — they give room for riser peaks, whooshes, punch-ins, and B-roll reveals without cutting your delivery!

---

## 5. Complete Background Music Library (`Viewcci Background Songs/` — 32 Tracks)

Measured programmatically using `ffprobe` + `librosa` (HPSS percussive beat-grid linear fit, CQT chroma key estimate, spectral centroid brightness, RMS/peak/dynamic range over a 60 s representative window).

> **How to read specs:**
> - **Brightness (Hz):** `< 900 Hz` = dark/warm/mellow (sits easily under voice!) · `900–1700 Hz` = balanced · `> 1700 Hz` = bright/present (needs stronger EQ carve in 1–3 kHz!).
> - **Perc (0–1):** `< 0.10` = atmospheric/pad/piano/strings · `0.10–0.25` = light groove · `> 0.25` = drum-forward/driving.
> - **RMS / Peak Warning:** Tracks near `0 dB` peak (`> -0.5 dB`) will clip if mixed hot; always duck under voice (`-19` to `-22 dB` relative + dynamic voiceover carve).
> - **Copyright Alert:** Almost all tracks below are **commercial/copyrighted recordings**. Safe for Instagram **if added inside the IG app** (or muted during export), or short fair-use/creator tests. For **burned-in standalone MP4s** posted to YouTube/LinkedIn, prefer royalty-free tracks (e.g., HeyGen catalog via `media-use`, YouTube Audio Library, or Coverr music) to avoid Content ID claims/mutes.

### 5.1 `Informational_Educational/` (7 Tracks) — **PRIMARY FOLDER FOR THIS REEL**

| Track | Dur | BPM | Key | Bright | RMS / Peak | DR | Perc | Onsets/s | Sonic Profile & Best Use |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **`Blade Runner 2049 - Synthwave goose.mp3`** ⭐ **#1 PICK** | 227.1 s | 116.8 | G min | **669 Hz** (Dark!) | -9.6 / 0.0 dB | 4.4 dB | 0.06 | 3.25 | Deep, hypnotic dark analog synth drone. **Zero busy drums, super low spectral centroid** — leaves massive room for voice! Ideal for tech, AI, privacy, algorithm reveals, mysterious explainers. |
| **`Every Living Breathing Moment - Grant Steller.mp3`** ⭐ **#2 PICK** | 106.3 s | 102.4 | C maj | 1728 Hz | -15.3 / -0.1 dB | 21.5 dB | 0.13 | 2.28 | Cinematic, airy, thoughtful editorial build (wide dynamic range). Great for smart breakdowns, "did you know", modern storytelling explainers, softer/trustworthy tone. |
| **`New Computers - Girlfriends.mp3`** ⭐ **#3 PICK** | 131.0 s | 99.2 | C maj | 1974 Hz | -11.2 / -0.5 dB | 3.1 dB | 0.18 | 4.17 | Sleek steady modern electronic pulse, tight compressed groove. Great for fast-paced tech tutorials, SaaS/app breakdowns, listicles, digital behavior topics. |
| `Dark Red - Steve Lacy.mp3` | 174.7 s | 86.0 | D# min | 1742 Hz | -9.9 / +0.4 dB | 9.9 dB | **0.44** | 3.47 | Punchy bassline + vocals/drums (high perc). Use **hook/montage/outro** or heavily low-passed/ducked; vocals can compete with speaking. |
| `Money so big instrumental - Yeat.mp3` | 160.1 s | 138.0 | F# min | 2358 Hz | -14.6 / -1.1 dB | 8.2 dB | 0.12 | 5.20 | High-energy bright rage-synth trap instrumental. Use for hype tech flexes, money/revenue stats, fast-cut viral hooks. |
| `Not Like Us instrumental - Kendrick Lamar.mp3` | 275.9 s | 101.0 | C maj | 1756 Hz | -8.5 / +0.5 dB | 18.6 dB | 0.11 | 3.10 | Iconic west-coast bounce instrumental, loud master. Best for bold hot-takes, callouts, "exposed/myth-busting" reels with attitude. |
| `THANK YOU - Tyler, The Creator.mp3` | 99.0 s | 152.7 | D maj | 1850 Hz | -11.1 / +0.2 dB | 13.0 dB | 0.17 | 2.58 | Warm, quirky, retro-soul synth vibe. Good for reflective wrap-ups, appreciative/community posts, casual educational drops. |

### 5.2 `Challenge_Storytelling_Inspirational/` (9 Tracks)

| Track | Dur | BPM | Key | Bright | RMS / Peak | DR | Perc | Onsets/s | Sonic Profile & Best Use |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `As Time Flies - Ty_s Music.mp3` | 61.8 s | 117.4 | F# min | 989 Hz | -18.6 / -2.6 dB | 15.8 dB | 0.03 | 5.27 | Warm flowing cinematic piano/arpeggio (48 kHz, 192 kbps). Short (62 s) — great for 30–60 s origin stories, progression arcs, time-lapse reflections. |
| `Can You Hear The Music - Ludwig Goransson.mp3` | 110.2 s | 92.3 | C maj | 1598 Hz | -18.9 / -3.7 dB | 11.2 dB | 0.10 | 5.65 | Escalating tension/genius *Oppenheimer*-style strings. **Awesome for breakthroughs, "how algorithms actually work" deep-dives, science/math awe moments!** (Alt pick for Reel #1!) |
| `Dragonfly - Dana and Alden.mp3` | 357.7 s | 130.9 | E maj | 1535 Hz | -11.8 / +0.3 dB | 12.2 dB | 0.07 | 4.13 | Dreamy jazzy/indie build, organic warmth. Long-form storytelling, founder journeys, creative process. |
| `Feeling Blue - Caleb Arredondo.mp3` | 107.0 s | 113.7 | D# min | 798 Hz | -19.8 / -3.1 dB | 12.4 dB | 0.03 | 3.43 | Warm mellow sax/ambient mood. Late-night reflections, candid lessons, quiet struggle-to-clarity reels. |
| `Runaway - Kanye West.mp3` | 547.9 s | 174.0 | C# min | 1801 Hz | -10.1 / +0.6 dB | 36.2 dB | 0.16 | 2.63 | Iconic sparse piano intro → massive dynamic swell. Use **piano intro only** for luxury/dramatic hooks or bold personal confessionals. |
| `Skyfall - Adele.mp3` | 289.4 s | 75.1 | C min | 1388 Hz | -20.9 / -3.1 dB | 17.5 dB | 0.05 | 2.07 | Grand, dark, orchestral suspense. Use instrumental stems/swells for dramatic stakes, big industry reveals. |
| `Summer - Antonio Vivaldi.mp3` | 177.1 s | 142.3 | D maj | 1831 Hz | -20.6 / -3.1 dB | 14.2 dB | 0.10 | 3.60 | Intense classical string storm. Rapid montages, high-stakes tension, "things are moving fast" tech hooks. |
| `Way Down We Go - KALEO.mp3` | 214.2 s | 163.1 | D# maj | 1485 Hz | -12.6 / -2.5 dB | 13.9 dB | 0.23 | 2.97 | Gritty, slow-burn blues-rock swagger. Challenge/grit stories, dark comeback arcs, bold contrarian takes. |
| `a good man with a broken heart - LoVibe..mp3` | 118.9 s | 184.1 | E min | 1147 Hz | -9.0 / 0.0 dB | 7.3 dB | 0.11 | 3.52 | Heavy melancholic lo-fi cinematic loop (loud). Vulnerable storytelling, raw honest lessons, late-night voiceovers. |

### 5.3 `Deep_Emotional/` (8 Tracks)

| Track | Dur | BPM | Key | Bright | RMS / Peak | DR | Perc | Onsets/s | Sonic Profile & Best Use |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Dimensions - Arcade Fire with Owen Pallett.mp3` | 339.9 s | 116.0 | D# maj | **598 Hz** | -27.6 / -8.5 dB | 19.7 dB | 0.01 | 1.23 | Ultra-soft, whisper-quiet warm strings. Pure ambient glue under raw emotional speech without competing at all. |
| `Frank Saint (Slowed) - comet.mp3` | 77.9 s | 124.0 | G# maj | 822 Hz | -9.5 / -0.3 dB | 6.9 dB | 0.04 | 7.42 | Slowed hazy thick atmospheric pad. Nostalgic edits, aesthetic B-roll pauses, short poignant reels (~78 s). |
| `Karen 3 - Smaland.mp3` | 128.9 s | 99.8 | A min | 1088 Hz | -16.0 / -1.6 dB | 4.6 dB | 0.02 | 2.32 | Steady gentle indie-ambient piano/pad. Quiet honesty, journaling, personal milestones, subtle background bed. |
| `Mrs Magic - Strawberry Guy.mp3` | 222.0 s | 133.6 | D# maj | 1060 Hz | -16.4 / -0.6 dB | 10.6 dB | 0.07 | 2.07 | Lush dreamy synths, nostalgic beauty. Soft personal reflections, peaceful visual essays, sunset B-roll. |
| `New Home - Austin Farwell.mp3` | 201.7 s | 202.7* | B maj | **384 Hz** | -19.5 / -4.7 dB | 10.7 dB | 0.01 | 1.28 | Ultra-dark, intimate solo felt piano (*half-time ~101 BPM feel*). Top pick for heartfelt personal stories, "why I started", family/home reflections. |
| `Peer Pressure - Eternal Sunshine of the Spotless Mind.mp3` | 72.0 s | 152.1* | E maj | 684 Hz | -19.7 / -0.9 dB | 23.2 dB | 0.04 | 0.62 | Sparse, delicate film score (*slow rubato feel*). Poetic pauses, bittersweet memories, short emotional reels. |
| `Ylang Ylang - FKJ.mp3` | 213.1 s | 106.4 | A# min | 750 Hz | -16.4 / 0.0 dB | 17.5 dB | 0.04 | 2.03 | Iconic warm gentle piano melody. Universally loved for aesthetic personal branding, thoughtful founder talks, creative wisdom. |
| `luminary - joel sunny.mp3` | 189.1 s | 135.0 | F# min | 1792 Hz | -17.5 / -1.2 dB | 10.5 dB | 0.07 | 3.57 | Bright soaring cinematic violin. Magical turning points, big vision/inspiration, achievement reveals. |

### 5.4 `Motivational_Day In The Life/` (8 Tracks)

| Track | Dur | BPM | Key | Bright | RMS / Peak | DR | Perc | Onsets/s | Sonic Profile & Best Use |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Everybody Wants To Rule The World - Tears For Fears.mp3` | 250.7 s | 112.1 | D maj | 2308 Hz | -17.8 / -2.2 dB | 6.6 dB | 0.30 | 4.63 | Classic uplifting synth-pop stride. Day-in-the-life intros, morning routines, optimistic growth reels. |
| `Fade into You - Mazzy Star.mp3` | 296.0 s | 157.1 | E maj | 1661 Hz | -17.1 / -1.2 dB | 8.0 dB | 0.11 | 3.57 | Slow hazy dream-pop. Slow-motion aesthetic vlogs, calm evening wrap-ups. |
| `Flashing Lights - Kanye West.mp3` | 237.5 s | 90.5 | B min | 2292 Hz | -10.8 / +0.9 dB | 12.4 dB | **0.42** | 3.32 | Iconic cinematic synth strings + punchy hip-hop drums. Confident lifestyle montages, glow-up/build-in-public intros. |
| `I Wanna Be Yours - Arctic Monkeys.mp3` | 184.0 s | 67.5 | F maj | 1796 Hz | -14.4 / -0.2 dB | 13.1 dB | 0.30 | 2.17 | Moody slow rock groove. Stylish aesthetic B-roll, late-night city/work vibes. |
| `Paper Planes - M.I.A..mp3` | 204.5 s | 172.0* | G min | 2507 Hz | -12.1 / +2.3 dB | 8.1 dB | 0.35 | 6.32 | (*~86 BPM half-time feel*) Bold edgy street-pop beat. *Peak +2.3 dB — must attenuate!* Playful hustle, bold opinions. |
| `Raindance - Dave ft. Tems.mp3` | 219.9 s | 144.3 | C# maj | 1919 Hz | -12.5 / -0.3 dB | 15.5 dB | 0.38 | 4.75 | Smooth Afro-swing/melodic hip-hop bounce. Confident, warm day-in-the-life, travel/lifestyle reels. |
| `Space Cadet - Metro Boomin.mp3` | 203.6 s | 109.0 | F min | 2584 Hz | -12.8 / +0.4 dB | 14.7 dB | 0.14 | 4.35 | Bright futuristic trap ambience. Ambitious builds, late-night coding/editing montages, B-roll sequences. |
| `Timeless Instrumental - The Weeknd & Playboi Carti.mp3` | 256.0 s | 120.0 | G maj | 1774 Hz | -9.3 / +1.3 dB | 18.1 dB | 0.17 | 4.28 | Sleek modern dark-synth beat (120 BPM = **exact 15 frames/beat at 30 fps!**). Ultra-clean for B-roll beat-sync edits & tech lifestyle! |

---

## 6. Complete Sound Effects Library (`Viewcci Sound Effects/` — 20 SFX)

> **Alignment Rule:** Place each SFX so its **`peak_time_s`** lands directly on the visual cut, word hit, or card arrival:
> `audio_start = visual_hit_time - peak_time_s`
> All SFX should typically sit at **`-12` to `-18 dB` below voice peak** (except subtle `Click` / `Magic Reveal` which are already quiet!).

| Category | File | Dur (s) | **Peak @ (s)** | Bright (Hz) | RMS / Peak (dB) | When to Use | Suggested Mix Gain |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Popup** | `Click.MP3` | 0.313 | `0.165` | 4626 | -38.1 / -12.4 | UI tap, cursor click, search bar entry, subtle caption snap | `0` to `+3 dB` (already very soft) |
| **Popup** | `Pop (bubbly).MP3` | 2.168 | `0.171` | 3492 | -28.6 / -3.4 | Friendly pill/badge pop, icon bubble, IG heart/notification | `-6 dB` |
| **Popup** | `Pop (deeper).MP3` | 0.235 | `0.081` | 1290 | -15.2 / -1.3 | **Punchy dark UI card pop, keyword callout, add-to-cart!** | `-10` to `-12 dB` |
| **Popup** | `Pop.MP3` | 0.418 | `0.051` | 2212 | -21.6 / -2.5 | Crisp neutral card/text pop, list item reveal | `-8` to `-10 dB` |
| **Reveal** | `Magic Reveal.MP3` | 2.090 | `0.162` | 4472 | -33.5 / -15.1 | Light sparkle reveal, insight/tip unlock, "aha!" moment | `0` to `-2 dB` |
| **Reveal** | `Reveal (Vine Boom).mp3` | 1.255 | `0.326` | 942 | **-8.3 / -0.5** | **Heavy comedic/dramatic shock drop** (use sparingly — 1× max!) | **`-14` to `-16 dB`** (very loud!) |
| **Reveal** | `Reveal 2.MP3` | 2.821 | `0.164` | 3500 | -23.0 / -2.8 | Bright cinematic reveal, title card landing | `-8` to `-10 dB` |
| **Reveal** | `Reveal.MP3` | 1.750 | `0.100` | 2660 | -28.0 / -8.4 | Subtle clean thesis/answer reveal (**great for "digital behavior"!**) | `-4` to `-6 dB` |
| **Suspense** | `Riser (fades out).MP3` | 6.452 | `3.608` | 3945 | -28.8 / -10.5 | Soft atmospheric build into a question/cliffhanger (no harsh hit) | `-4` to `-6 dB` |
| **Suspense** | `Riser (long).MP3` | 8.150 | `5.854` | 1982 | -28.6 / -5.4 | Slow documentary build across an explanation before big reveal | `-6` to `-8 dB` |
| **Suspense** | `Riser 2.MP3` | 2.717 | `1.606` | 5017 | -26.9 / -8.0 | Short airy high-freq riser before fast punch-in or twist | `-6` to `-8 dB` |
| **Suspense** | `Riser.MP3` | 4.153 | `3.815` | 1697 | -22.8 / -2.6 | Classic tight build peaking right at the end (trim lead-in to fit!) | `-8` to `-10 dB` |
| **Transition** | `Camera Shutter (cinematic).MP3` | 6.504 | `0.343` | 794 | -27.5 / -1.0 | Dramatic snapshot/freeze-frame, evidence/screenshot reveal | `-8` to `-10 dB` |
| **Transition** | `Camera Shutter.MP3` | 0.340 | `0.130` | 4057 | -28.2 / -5.0 | Quick photo/screenshot card cut (e.g., IG ad screenshot flash) | `-6` to `-8 dB` |
| **Transition** | `Transition (build up).MP3` | 2.090 | `1.085` | 985 | -17.4 / -1.9 | Full mid-bass swell transition between story chapters | `-10` to `-12 dB` |
| **Transition** | `Transition (riser).MP3` | 0.836 | `0.327` | 1661 | -27.4 / -6.9 | Fast micro-riser into B-roll cutaway | `-6` to `-8 dB` |
| **Zoom** | `Whoosh (cinematic).MP3` | 2.168 | `0.788` | 924 | -20.0 / -2.3 | **Smooth dramatic zoom / chapter transition / B-roll fly-in** | `-9` to `-11 dB` |
| **Zoom** | `Whoosh (deep).MP3` | 0.914 | `0.186` | 699 | -22.2 / -2.6 | **Low subtle punch-in zoom on talking head** (clean, non-cheesy!) | `-9` to `-11 dB` |
| **Zoom** | `Whoosh 2.MP3` | 0.444 | `0.137` | 2700 | -26.4 / -8.5 | Quick airy swipe for text/lower-third/card slide | `-6` to `-8 dB` |
| **Zoom** | `Whoosh.MP3` | 0.862 | `0.159` | 675 | -15.4 / -0.3 | Punchy heavy whip-pan / fast cutaway transition | **`-12` to `-14 dB`** |

---

## 7. Detailed Editing Plan for `IMG_2112` (Instagram Reel #1)

> **Concept:** Sleek, dark editorial tech-mystery explainer (*"Your Phone Isn't Listening — It's Predicting"*).
> **Color Palette (derived straight from your footage):**
> - Base / Scrim: Deep Slate `#0E1518` (echoes the dark teal-marble wall)
> - Primary Text: Warm Off-White `#F5F3EE` (softer & classier than harsh `#FFFFFF`)
> - Highlight Accent: Warm Amber `#F5A623` (echoes the warm key light on your face — pops hard against black turtleneck & slate!)
> - Secondary Tech Accent: Ice Cyan `#5CC8D7` (used subtly for algorithm/signal diagrams/icons only)

### 7.1 Music Choice for This Reel

- **Primary Pick:** `Viewcci Background Songs/Informational_Educational/Blade Runner 2049 - Synthwave goose.mp3`
  - **Why:** Dark, minimal, mysterious, `669 Hz` brightness (zero vocal masking!), `116.8 BPM`, `perc = 0.06` — fits *"is your phone spying on you?"* like a glove!
  - **Level & Mix:** Start gently at `0.0 s` (`-22 dB` under voice, slowly swelling to `-16 dB` during pauses at `12.0s`, `22.7s`, `54.0s`), run **HyperFrames dynamic Voiceover Carve (`strength = 0.8`)** on the BGM against the voice track so dialogue stays razor sharp, fade out `1.5 s` at the end.
  - **Alternative Pick (less dark, more *Oppenheimer* genius-explainer):** `Challenge_Storytelling_Inspirational/Can You Hear The Music - Ludwig Goransson.mp3` (`92.3 BPM`, `1598 Hz`, rising tension).
  - **Copyright Note:** Deliver **two masters** — (A) *With BGM* (for preview / testing) and (B) *Voice + SFX Only* (so if Instagram flags commercial BGM, you can attach the IG in-app track cleanly with all SFX preserved!).

### 7.2 Beat-by-Beat Timeline & Edit Map

*(Times are source timestamps; note that after removing **`63.35–64.25 s`**, everything after `64.25 s` shifts earlier by **`-0.90 s`** -> final duration ≈ **`78.30 s`**.)*

| Time (Source) | Beat / Role | Spoken Line | Framing / Visual Action | Coverr B-Roll Query (`is_vertical:true`) | On-Screen Text / Graphic (`y=1090–1245` captions unless noted) | SFX File + Placement Rule |
| --- | --- | --- | --- | --- | --- | --- |
| `0.00 – 4.98` | **HOOK** (Frame 0 ready!) | *"Have you ever talked about buying a particular product with your own friend..."* | Frame 0 **not black**! Bold static hook card at top-chest (`y=295–430` or clean stacked intro over 0.1–2.4s) + talking head `1.00×`. Brief B-roll cutaway at `1.8–4.2s`: two friends chatting / coffee shop | `"friends talking cafe phone vertical"` | Hook title (0.1–2.6s): **IS YOUR PHONE** / **`LISTENING?`** (Amber accent) | `Pop (deeper).MP3` @ `0.15s` (start `0.07s`) |
| `4.98 – 8.38` | **HOOK PAYOFF** | *"...Instagram shows advertisement about this product into your own feed."* | Talking head `1.00×` → quick **punch-in `1.10×`** (anchor shifts down-right to hide top-left frame) at `5.2s`, then B-roll `5.8–8.1s` scrolling phone feed | `"person scrolling smartphone feed vertical"` | Chest captions (`3–4 words/group`), highlight **`ADVERTISEMENT`** | `Camera Shutter.MP3` @ `5.8s` (start `5.67s`) + `Whoosh (deep).MP3` @ `5.2s` (start `5.01s`) |
| `8.92 – 11.84` | **MYTH** | *"And now you may think that your mobile just listen to your entire conversation."* | Talking head `1.08×` (warm eye contact!) | — (keep face on screen to connect) | Chest captions + subtle mic-with-slash icon badge popping right above caption (`y=980`) or clean pill `y=310` | `Pop.MP3` @ `10.1s` (start `10.05s`) |
| `12.28 – 14.14` | **CURIOSITY PIVOT** | *"But the real reason is even more interesting."* | Hard cut back to `1.00×` wide → slow subtle push `1.00→1.05×` | — | Subtle amber highlight on **`EVEN MORE INTERESTING`** | `Transition (riser).MP3` peaking at `14.20s` (start `13.87s`) |
| `14.68 – 20.46` | **BUILDUP** | *"Your mobile or Instagram doesn't really have to listen... to understand and predict what you might actually need."* | Talking head `1.06×` + brief `17.2–19.6s` dark tech/neural-network B-roll | `"digital data network dark vertical"` | Chest captions, highlight **`PREDICT`** | `Whoosh (cinematic).MP3` @ `17.2s` (start `16.41s`) |
| `20.88 – 23.80` | **CORE REVEAL** | *"It actually has something else. It has your digital behavior."* | `20.88s` `1.00×` talking head → **`22.68s` sharp punch-in `1.14×`** (hides top-left frame!) | — | Big crisp chest callout: **`DIGITAL BEHAVIOR`** (Amber, holds 1.4s dead still!) | `Riser 2.MP3` peaking at `22.68s` (start `21.07s`) + **`Reveal.MP3`** @ `22.68s` (start `22.58s`) |
| `24.22 – 25.08` | **BREATHE** | *"Think about it."* | Hold `1.14×` (let the reveal breathe — no clutter!) | — | Caption: *Think about it.* | *(silence/BGM swell — contrast!)* |
| `25.50 – 33.42` | **EXAMPLE (Shoes)** | *"You might have gone into any of the shoe websites... favorite shoes... added it to your cart or moved it to your own wish list"* | Full-frame B-roll sequence (2 fast shots: browsing sneakers `25.8–29.2s` → shopping online/cart `29.4–32.2s`), return to talking head `1.00×` at `32.3s` (preserves natural breath!) | `"sneakers shoes closeup vertical"`, `"online shopping phone credit card"` | Subtle floating tags over B-roll: `SEARCHED` → `ADDED TO CART` → `WISH LIST` | `Click.MP3` @ `27.8s` (`27.64s`), `Pop (deeper).MP3` @ `30.1s` (`30.02s`), `Pop (bubbly).MP3` @ `31.6s` (`31.43s`) |
| `33.42 – 43.06` | **DATA PIPELINE** | *"...companies store each and every action... sell these data to advertisement platforms like Meta's..."* | `33.4–37.8s` talking head `1.06×` → `37.8–41.8s` data/server/analytics B-roll (or Lemo-Opuscar / HyperFrames mini node-flow diagram: `YOU → SITE → DATA → META ADS`!) | `"data center server code screen vertical"` | Simple 3-step node card in lower-chest / center-safe over B-roll | `Whoosh 2.MP3` @ `37.8s` (`37.66s`), `Pop.MP3` on each node step (`0.35s` stagger) |
| `43.06 – 53.82` | **ALGORITHM** | *"Instagram is one such Meta's advertisement... sophisticated algorithm... use all of the signals... predict what you might actually want to buy."* | Return to talking head `1.00×` (`43.1–46.2s`) → punch-in `1.10×` (`46.2–49.4s`) → brief eye/data/phone-glow B-roll (`49.4–52.2s`) → back to face `1.04×` | `"abstract glowing algorithm lines dark vertical"` | Highlight **`SOPHISTICATED ALGORITHM`**, **`SIGNALS`**, **`PREDICT`** | `Magic Reveal.MP3` @ `46.6s` (`46.44s`), `Whoosh (deep).MP3` @ `49.4s` (`49.21s`) |
| `54.26 – 59.06` | **TAKEAWAY** | *"So, the next time you see any of the advertisements in your own feed it is not a random coincidence."* | Clean `1.00×` talking head, calm & authoritative (rest before finale!) | — | Chest captions, highlight **`NOT A RANDOM COINCIDENCE`** | `Transition (build up).MP3` peaking at `59.40s` (start `58.32s`) |
| `59.60 – 67.74` *(post-cut `59.60–66.84`)* | **SEAMLESS REPEAT CUT** | *"It is that the algorithm predicted what you might actually need to buy [**✂ cut 63.35–64.25s**] by using these entire signals it collected from other applications."* | Talking head `1.06×` (`59.6–63.0s`) → **cover the `63.35s` cut with B-roll cutaway** (`63.0–65.9s` **source post-cut**, i.e. *"apps/notifications/data"* montage) OR tight snap punch-in `1.14×` → return to face on *"other applications"* | `"multiple smartphone apps icons glowing vertical"` | Continuous seamless caption: `need to buy` → `by using these signals` | `Whoosh (deep).MP3` @ `63.0s` (covers edit seam cleanly!) |
| `68.42 – 77.80` *(post-cut `67.52–76.90`)* | **FINAL PUNCHLINE & CTA** | *"So, you do not really have to be scared about whether your mobile listens... what you have to be scared of is Instagram has an algorithm which can predict what you might actually be interested to buy."* | Slow intentional push-in `1.00× → 1.12×` across the final 6 s (builds suspense to the last word!). Hold final frame cleanly during the preserved `1.4s` tail! | — | On *"what you have to be scared of"*: subtle Amber/Red tint word **`SCARED OF`**. Final 1.5s hold: minimalist personal-brand handle / `Follow for more tech reality` inside safe zone | `Riser.MP3` (trimmed last 2.2s) peaking @ *"algorithm"* (`~72.8s` post-cut) → soft **`Reveal (Vine Boom).mp3` at `-16 dB`** (optional subtle thud, NOT meme-loud!) |

### 7.3 Caption Design System (HyperFrames / `ffmpeg-skill`)

- **Font:** Clean bold geometric sans (`Inter` / `Montserrat` / `Plus Jakarta Sans` — bundled or local `@font-face` in `assets/fonts/`).
- **Group size:** **2–4 words** per group (conversational-energetic pacing), break on sentence end or pauses `≥ 150 ms`.
- **Size:** `58–66 px` base (portrait 1080×1920, auto-fitted via `fitTextFontSize` with `maxWidth: 660 px`). Emphasis word scales `1.08×` in `#F5A623`.
- **Placement:** Absolute full-width container, text-align center, **`top: 1095 px` to `1240 px`** (black turtleneck chest, strictly below chin & above `1248 px` UI floor).
- **Styling:** Weight `800`, uppercase or title case (consistent!), color `#F5F3EE`, active/keyword `#F5A623`, subtle shadow `0 4px 18px rgba(0,0,0,0.65)`. **No ugly rectangular background box** (turtleneck is already `41/255` dark!).
- **Exit:** Smooth `0.12 s` fade + hard `tl.set` kill per HyperFrames caption contract.

### 7.4 Audio Mastering & Mix Spec

1. **Voice Track (`IMG_2112`):**
   - Cut `63.35–64.25 s` with `15 ms` equal-power crossfade.
   - Normalize integrated loudness **`-20.7 LUFS` → `-14.0 LUFS`**, true peak ceiling **`-1.0 dBTP`**.
   - Optional gentle polish: high-pass `80 Hz` (`rumble-cut`) + subtle presence boost `+1.5 dB @ 3 kHz` only if needed after BGM mix.
2. **BGM Track (`Blade Runner 2049`):**
   - Dynamic **Voiceover Carve** (`strength = 0.8` via HyperFrames `carve.mjs` — cuts 6 speech-presence bands 250 Hz–2.5 kHz dynamically + `-19 dB` floor envelope so voice always wins while BGM swells back up in your preserved `0.42–0.69 s` pauses!).
   - Smooth `0.4 s` fade-in, `1.5 s` fade-out at end.
3. **SFX Bus:**
   - Dedicated `sfx` track/group (**never** put SFX inside the `voiceover` carve group!).
   - Follow per-file gain trims in §6.
4. **Dual Export Strategy:**
   - `exports/reel_01_with_bgm.mp4` (full mix, preview/YouTube Shorts/direct post)
   - `exports/reel_01_sfx_only.mp4` (voice + SFX only, attach trending/licensed IG audio in-app)

### 7.5 Color & Visual Polish

- Footage is already `bt709` SDR with gorgeous natural warm-skin vs cool-slate contrast. **Do NOT over-grade.**
- Gentle tweak only: lift shadows slightly (`+2–3%`) if crushed on mobile OLEDs, subtle top-edge vignette (`y = 0 → 200 px`) to minimize the cropped picture frame in the upper-left corner on `1.00×` shots.
- Match B-roll color temp subtly darker/cooler (desaturate 10–15%, slight dark scrim `rgba(14,21,24,0.28)`) so Coverr clips feel like the same cinematic world as your talking-head studio!

---

## 8. Coverr API Integration Reference (Stock Footage, B-Roll & Stills)

- **Base URL:** `https://api.coverr.co`
- **API Key:** `<COVERR_API_KEY>` *(redacted before pushing to public GitHub — store locally in a gitignored `.env` file as `COVERR_API_KEY=...` and read it from the environment).*
- **Auth methods (pick one per request):**
  - Header: `Authorization: Bearer <COVERR_API_KEY>` *(recommended)*
  - Header: `x-api-key: <COVERR_API_KEY>`
  - Query param: `?api_key=<COVERR_API_KEY>`
- **Rate limit (free tier):** ~**50 requests / hour** (cache downloaded clips locally in `assets/broll/` so you never re-fetch!).

### 8.1 Core Endpoints

| Purpose | Request | Notes |
| --- | --- | --- |
| **Search Vertical Videos (Reels 9:16)** | `GET https://api.coverr.co/videos?query=<terms>&filter=is_vertical:true&urls=true&page_size=10` | **`urls=true` is required** to get direct `mp4`, `mp4_preview`, and `mp4_download` links (defaults to `false`) |
| **AI-Generated Stills / Media** | `GET https://api.coverr.co/videos?query=<terms>&filter=is_ai_generated:true&urls=true` | Coverr is primarily **stock video & AI media** (not a traditional standalone photo library; use Pexels/Unsplash API if pure photography is ever needed) |
| **Browse Collections** | `GET https://api.coverr.co/collections?page=0&page_size=10` | Discover curated visual themes |
| **Specific Collection / Category** | `GET https://api.coverr.co/collections/:id` or `/categories/:id` | Pull themed packs |

### 8.2 Key Response Fields (`hits[]`)

`id`, `title`, `description`, `poster`, `thumbnail`, `is_vertical`, `aspect_ratio`, `duration`, `max_width`, `max_height`, `tags`, `urls.mp4`, `urls.mp4_preview`, `urls.mp4_download`.

### 8.3 Ready-to-Use PowerShell Helper Pattern (for future editing runs)

```powershell
$headers = @{ Authorization = "Bearer $env:COVERR_API_KEY" }
$q = [uri]::EscapeDataString("person scrolling smartphone")
$res = Invoke-RestMethod -Uri "https://api.coverr.co/videos?query=$q&filter=is_vertical:true&urls=true&page_size=5" -Headers $headers
$res.hits | Select-Object id, title, duration, aspect_ratio, @{n='mp4';e={$_.urls.mp4_download}}
```

---

## 9. Future Scripting & Recording Tips (From This Exact Take)

1. **Trim habitual `"your own"`:** Replacing `"your own friend / your own feed / your own favorite shoes / your own wish list"` with `"your"` makes scripts ~15% tighter and punchier with zero loss of warmth.
2. **Watch headroom & corner props:** Leave ~15% clean wall above hair and remove/shift the top-left framed picture — that unlocks dramatic **text-behind-speaker** typography and cleaner `1.00×` framing!
3. **Avoid double `"Meta's advertisement"` phrasing** in future scripts: e.g., *"sell that data to ad networks like Meta Ads — which powers Instagram's algorithm."*
4. **Pause 1 full second before speaking & after the last word** — you already did `0.75 s` head and `1.41 s` tail, which is awesome! Keep doing that!

---

## 10. Installed Video Editing & Content Creation Skills Matrix

All relevant skills currently installed at `C:\Users\pnara\.gemini\config\skills\` (plus Lemo-Opuscar library at `C:\Users\pnara\lemo-opuscar\`):

| Skill | Engine / Stack | Key Capabilities | Best Role in Personal Branding |
| --- | --- | --- | --- |
| **`ffmpeg-skill`** | Local FFmpeg 8.0.1 + Python stdlib (**42 scripts**) | Lossless/frame-accurate `cut.py`, `join.py`, `broll.py`, `fit.py` (9:16), `caption.py`, `overlay.py`, `graphics.py`, `audio.py` (duck/voice/music/SFX placement), `loudness.py`, `color.py`, `silence.py`, `scenes.py` (beats/highlights), `render.py` (project pipeline + XML/FCPXML export), `check.py` (platform compliance), `look.py` (visual inspection sheets) | **Fast backbone** for baking `-90°` rotation, VFR→CFR 30 fps conform, `-g 30` keyframes, audio repeat cut, final LUFS normalization & platform check |
| **`hyperframes`** *(+ `core`, `animation`, `audio`, `cli`, `creative`, `keyframes`, `registry`, `media-use`)* | HTML/CSS/GSAP → deterministic frame-by-frame render + Studio desktop preview | 9:16 safe-zone lint (`outside_safe_zone`), chest/word-level kinetic captions, punch-in/zoom keyframes on wrappers, **Dynamic Voiceover Carve** (`carve.mjs`), ~450 ready-made registry blocks/components, `transcribe`, `remove-background` (text-behind-speaker), `media-treatment` (grading/vignettes), interactive Studio editing | **Primary finishing engine** for polished Instagram Reels with bespoke captions, motion cards, data-pipeline graphics, punch-ins, and dynamic audio carving! |
| **`librosa`** | Python (`librosa`, `numpy`, `scipy`) | HPSS percussive beat-grid linear regression (`beat_grid.py`), RMS amplitude envelopes (`audio_envelope.py`), spectral brightness, key estimation, onset detection | **Audio intelligence** — BPM/key mapping, beat-frame cut snapping, audio-reactive pulses, exact waveform dip detection for surgical cuts |
| **`lemo-opuscar`** | `C:\Users\pnara\lemo-opuscar` (HTML/Canvas/Three.js, **99 named styles**) | Programmatic art-directed short films (`dark-documentary`, `dark-keynote`, `data-physical`, `dataviz`, `halftone-dossier`, `hologram-hud`, `iso-infographic`, `swiss-motion`, `text-flash-cuts`, `visual-investigation`, `blueprint`, `caption-news`, etc.) | **Explainer insert generator** — when a concept (e.g., *"how Meta's ad graph collects signals"*) deserves a bespoke stylized 4–6 s visual cutaway instead of stock B-roll! |
| **`video-shotcraft`** | Remotion + 124 shot cards + Ink Press template | Product promos, real page captures, beat-synced card sequences, Freesound SFX sourcing (`sfx-source.py`), interactive workbench, **Jianying/CapCut draft export** (`jianying-export/`) | Software/app showcase reels, SaaS demos, exporting editable Jianying/CapCut timelines |
| **`onetake`** | Single HTML composition + `lib/motion.js` (39 moves) + real shutter motion blur | High-end 10–30 s launch/kinetic-type films (1080p30 draft, 4K60 final), spring moves, continuous camera carries, rhythm/continuity oracle | Short punchy intro teasers, logo/brand stings, kinetic-type quote reels |
| **`walkthrough`** | Playwright capture + v3 storyboard + event-synced SFX | Live browser product demos, explainers, pitch films | Tool/website demo reels ("here's how to check your Instagram ad privacy settings") |
| **`brag`** | `latent-spaces/brag` + HyperFrames + `edge-tts` | Codebase/project teaser videos, Swiss/editorial typography, frame-0 poster baking | Tech project launches, portfolio showcases, AI build-in-public videos |
| **`reverse-any-video`** | HyperFrames Pro + `measure cuts` + frame diff | Rebuild any reference Reel frame-by-frame as an editable HyperFrames project | Recreating a viral creator's exact edit structure/pacing with your own footage |
| **`style-sampling`** | HyperFrames Pro templates (5 series) | Proven styles: Collage Explainer, Finance Explainer, Animated Science, 3D Brand, 3D True Crime | Launching recurring series episodes (when on Pro) |
| **`linkedin` / `linkedin-post-writer`** | Content strategy / 2026 heuristics | Repurposing Reel insights into high-reach LinkedIn text posts (140-char hook, zero links in body, first-comment rule) | Cross-posting each Reel into a LinkedIn post to multiply brand reach |

### Recommended Hybrid Workflow for This Series

```text
1. Pre-process (ffmpeg-skill)   → Bake -90° rotation, conform VFR→CFR 30fps (-g 30), surgical repeat cut (63.35–64.25s + 15ms crossfade)
2. B-Roll & Visuals (Coverr API + optional lemo-opuscar insert) → Fetch 5 vertical 9:16 clips matching beats; optionally render 1 bespoke algorithm diagram
3. Beat / SFX Timing (librosa)  → Align SFX peak_time_s & B-roll cuts onto natural pauses / music beats
4. Compose & Mix (HyperFrames)  → Layer talking head + punch-ins + B-roll + chest-zone captions (y=1095–1240) + BGM with Dynamic Voiceover Carve (0.8) + SFX bus
5. Master & Verify (ffmpeg-skill) → Dual export (with BGM + SFX-only), -14.0 LUFS / -1.0 dBTP, check.py --platform reels, look.py visual check
6. Repurpose (linkedin-post-writer) → Draft companion LinkedIn post from the Reel transcript
```

---

## 11. Next Steps (Waiting for Your Approval Before Editing)

When you're ready to execute, confirm these 4 choices and we'll build it cleanly:
1. **Confirm the cut:** Remove only **`in this entire` (`63.35–64.25 s`)**, preserving all silent pauses? *(Yes / Adjust)*
2. **Confirm BGM:** **`Blade Runner 2049 - Synthwave goose`** (dark tech-mystery) vs **`Can You Hear The Music`** (rising tension) vs **SFX-only** (add audio inside Instagram)?
3. **Confirm B-roll:** Fetch vertical 9:16 B-roll from **Coverr API** now into `assets/broll/` (and optionally build a 3–4 s HyperFrames/Lemo-Opuscar algorithm-flow diagram for `37.8–41.8 s`)?
4. **Confirm handle / CTA:** Text to show on the final 1.5 s hold (e.g., `@yourhandle` + short line) and preferred accent color (`#F5A623` warm amber recommended).

---

## 12. Locked Safe-Zone & Brand Spec (Updated 2026-12-31 — V11.5 Standard)

> **Supersedes the older `y = 288–1248` placeholder in §3.3 for all Instagram Reels & 3:4 Profile Grid crops.** Verified against the updated Instagram Reels `3:4` Grid View guide (`1080×1920` full canvas → `1080×1440` centered profile grid crop).

### 12.1 Mandatory Safe-Zone Coordinates (`1080×1920` Canvas)

| Zone | Coordinates (`px`) | Rule |
| --- | --- | --- |
| **Full Reel Canvas** | `x: 0–1080`, `y: 0–1920` (`9:16`) | Backgrounds, borders, textured plates, and camera zooms fill the entire canvas edge-to-edge. |
| **3:4 Grid Safe Band (Vertical)** | **`y: 240–1680`** (`1080×1440`) | **Target `y: 256–1660`.** Zero headlines, status chips, punch words, captions, bottom verdict bars, or work tickets inside `0–240 px` (top) or `1680–1920 px` (bottom). |
| **Side Gutters** | `x: 0–55` and `x: 1015–1080` | Keep text, labels, badges, and key characters strictly inside **`x: 64–1004`**. |
| **Bottom-Right UI Icon Rail** | **`x: 910–1080`, `y: 1170–1680`** | Heart / Comment / Share icons sit here during Reels playback. Keep all text, right-hand captions/bars, exhibit cards, and characters inside **`x <= 905`** whenever `y >= 1170`. |

### 12.2 Default Verification Gate (Before Every Final Render)

1. `hyperframes lint --json` → `errorCount: 0` (fix every `gsap_cold_seek_hidden_fromto_missing_reveal` and `overlapping_gsap_tweens`).
2. Overlay the `3:4` green mask (`y < 240`, `y > 1680`, `x < 55`, `x > 1015`, and `x > 910 & y: 1170–1680`) onto snapshots of every scene before rendering.
3. Keep inner animated worlds inside `overflow: hidden` stage containers underneath static `z-index: 28` borders, and keep `#transitions-layer` (`z-index: 48`) strictly **above** `#captions-layer` (`z-index: 42`) with boundary captions trimmed/delayed clear of every wipe/curtain.

### 12.3 Locked Brand Palette & Handle (`@narain_karti`)

Extracted directly from `speaker_v6_graded.mp4` (**Marble & Copper** — use uniformly across every scene):

- **Espresso Ink:** `#1A1611`
- **Deep Marble Slate:** `#1B2122` / `#1D2526` / `#252D2E`
- **Verdigris Petrol Teal:** `#3E7A82` / `#6DA1A7` / `#96C0C4`
- **Warm Parchment / Ivory:** `#EFE9DF` / `#F7F3EC` / `#E1D7C8`
- **Antique Brass:** `#D49642`
- **Kiln Rust:** `#C25536`
- **Behind-head typography:** Single formal bold sans (`Archivo` `900`, `#F7F3EC` ivory + petrol-teal shadow) at `top: 124–138 px` on close-ups (`~646 px` head width hides shorter/lowered text inside `y >= 268`); use full-screen safe-zone graphics (`11.3 s`, `23.6 s`, `40.9 s`, `52.3 s`, `66.3 s`) or clean base shots for the `3:4` profile grid cover thumbnail.
- **Audio target:** `-13.0` to `-13.5 LUFS` integrated, true peak `<= -1.0 dBTP`, outro delta `<= 2 dB`, smooth sidechain BGM ducking (`~9 dB` swing: `-8.5 dB` open / `-17.5 dB` speaking).

