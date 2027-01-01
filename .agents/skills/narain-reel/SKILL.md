---
name: narain-reel
description: >-
  End-to-end Instagram Reels production pipeline for @narain_karti's signature
  V11.5 Marble & Copper look (1080x1920, 30fps, 3:4 safe-zone locked). Use
  whenever the user asks to edit a self-recorded video in their personal brand
  style, runs /narain-reel, or wants a full reel with screen recordings,
  Lemo-Opuscar animations (80s cel-anime, blueprint vault, comic history,
  halftone dossier, 3-factory assembly-line), behind-head punch words, synced
  Viewcci BGM/SFX + procedural foley, dual WITH_BGM/SFX_ONLY exports, cover
  posters, and a post-launch Story teaser.
---

# Narain Reel — Signature Personal Branding Production Skill (`@narain_karti`)

Turns a single raw self-recorded talking-head video into a verified, high-retention **V11.5-level Instagram Reel** locked to `@narain_karti`'s extracted **Marble & Copper** brand system, **3:4 profile-grid safe zone**, peak-aligned **Viewcci BGM + SFX + procedural foley**, **5 reusable Lemo-Opuscar visual storytelling templates**, dual MP4 masters (`WITH_BGM` + lossless `SFX_ONLY`), high-CTR cover images, and a 9.5 s cliffhanger Story teaser.

> **One-command trigger:** *"Use `narain-reel` on `<video-path>`"* (or `/narain-reel <video-path>`).

## Dependencies & Skill Routing

Always reuse installed skills instead of reimplementing their capabilities:

| Installed Skill / Tool | Exact Role in This Pipeline |
| --- | --- |
| **`ffmpeg-skill`** | Pre-encode rotation bake (`-90°`), VFR→CFR `30 fps` conform, `-g 30` keyframes, privacy blurs, lossless `SFX_ONLY` mux, platform checks. |
| **`librosa`** | BPM, HPSS percussive beat grid, kick/percussive envelopes, and silence/RMS dip detection for surgical stammer cuts and beat-locked visuals. |
| **`image-generator`** *(subagent)* | Custom Marble & Copper character sprites, cutaway hardware props (chroma-keyed to RGBA PNGs), and 2 curiosity-gap `9:16` cover posters. |
| **`lemo-opuscar`** | Visual art direction & named scene styles: `cel-anime-80s`, `comic-history`, `halftone-dossier`, `blueprint`, `assembly-line-diagram`. |
| **`hyperframes` / `hyperframes-core` / `hyperframes-animation` / `hyperframes-cli`** | Deterministic HTML/CSS/GSAP composition (single paused timeline), `lint --json` cold-seek validation, `snapshot`, GPU `render --quality delivery`. |
| **`linkedin-post-writer`** *(optional)* | Repurposes the verified Reel transcript into a high-reach companion LinkedIn post after delivery. |
| **`Edit-Kit` (`/edit`, `/fx`, `/sound`, `/qa`)** *(alternate style)* | Use only if the user explicitly requests the clean dark-glass Apple-Keynote style (`V12`) instead of the animated `V11.5` storytelling style. |

Read these bundled references before designing scenes or mixing audio:
- **[references/visual-and-brand-system.md](references/visual-and-brand-system.md)** — Marble & Copper palette, fonts, behind-head rules, `3:4` safe zones, transition z-index law, GSAP cold-seek traps, and all **5 reusable storyboard blueprints**.
- **[references/audio-and-sfx-bible.md](references/audio-and-sfx-bible.md)** — Complete `32` BGM + `20` SFX catalog from `04_Audio_Libraries/`, exact `peak_time_s` values, auto-leveling + `9.0 dB` ducking + silence drops + procedural foley recipes.

---

## Workflow (Follow Strictly in Order)

### Phase 0 — Mandatory Intake Gate (Ask Once, Before Any Editing!)

Inspect the raw clip first with `scripts/narain_reel_cli.py probe` (never guess duration, rotation, or face position). Then ask the user **one concise message** covering only what isn't already provided:

1. **Screen recordings / real proof clips:** Which phone or desktop recordings should appear inside the split screens (e.g., feed scroll, search/checkout, settings proof)? Remind them to flag any private phone numbers, pincodes, delivery addresses, or personal handles to blur.
2. **Reference videos / style tweaks:** Any new motion-graphic reference clips, or keep the default V11.5 Marble & Copper look?
3. **Cuts vs. pauses:** Remove **stammers / repeated words ONLY** (preserving natural pauses) — or also tighten long silent gaps? *(Never speed up speech unless explicitly asked; default = `1.00×` natural pace.)*
4. **Audio choice:** Auto-pick best BGM from `04_Audio_Libraries/Viewcci Background Songs/`, specify a track, or `SFX_ONLY` (attach IG trending audio in-app)?
5. **Handle & CTA:** Confirm `@narain_karti` (or override) + desired closing line / cover preference / companion Story teaser (`yes/no`).

If the user says *"just do it"*, proceed with V11.5 defaults (`1.00×` pace, stammers-only cut, `Every Living Breathing Moment - Grant Steller.mp3`, `@narain_karti`, both `WITH_BGM` + `SFX_ONLY`).

### Phase 1 — Measure, Extract Palette & Transcribe

1. Run `python scripts/narain_reel_cli.py probe "<raw_video>" --output work/probe.json`.
   - Note rotation (`-90°` iPhone MOVs must be baked!), VFR→CFR, HDR vs SDR, loudness, and SNR (`side_data_list` shows rotation). Check face position from an extracted reference frame during Phase 1/2.
2. Run `python scripts/narain_reel_cli.py palette "<raw_video>" --output work/palette.json`.
   - Locks every scene to the speaker's actual footage tones (default fallback: V11.5 **Marble & Copper**: `#1A1611`, `#1B2122`/`#1D2526`/`#252D2E`, `#3E7A82`/`#6DA1A7`/`#96C0C4`, `#EFE9DF`/`#F7F3EC`, `#D49642`, `#C25536`).
3. Transcribe with exact word-level timestamps (using `hyperframes transcribe` or `faster-whisper`) and save to `work/transcript.json`.
4. Detect BPM & beat grid using `librosa` (`work/beat_map.json`) — anchor transition pops, neural ticks, and conveyor steps to real beats where natural.
5. **Privacy check:** Scan every provided screen recording frame-by-frame for phone numbers, pincodes, home addresses, or unrelated ad breaks; blur regions with FFmpeg `delogo`/`boxblur` before composing.

### Phase 2 — Prep Single-Pass Graded Footage + Dry Voice

Run `scripts/narain_reel_cli.py prep` to produce **zero-drift integer-frame** `speaker_graded.mp4` (`1080×1920`, `30 fps CFR`, `-g 30`, `-an`) + `voice.wav` (`48 kHz` stereo, `1.00×` natural pace unless asked otherwise) + `timeline_map.json`:
- **Cinema grade chain:** `hqdn3d=1.2:1.2:4:4` → gentle S-curve → `saturation=1.12` → cool-shadow/warm-skin `colorbalance` → `unsharp=5:5:0.78`.
- **Voice polish chain:** `highpass=f=80` → `acompressor=threshold=-20dB:ratio=2.5:attack=15:release=120:makeup=2.2` → de-ess `6800 Hz -2.5 dB` → presence `4200 Hz +1.6 dB` → `12 ms` anti-click crossfades on every cut edge.
- **Never cut natural silence unless requested**; only remove verified duplicate stammers/false starts at RMS dips.

### Phase 3 — Script-Locked Storyboard (Reveal-After-Speech Rule!)

Build a beat table mapping **exact mapped timestamps** (`M(t_raw)`) to visual beats before writing HTML:
- **Hard Timing Law:** **NO text, icon, badge, or reveal card may appear BEFORE the speaker finishes saying that concept.**
- **Vary every 2–4 s:** Never leave >2.5 s of static talking head without a subtle zoom (`1.00→1.12×`, anchor away from corner props), punch word, or visual cutaway.
- **Map each story function to one of the 5 reusable templates** (full HTML/SVG/GSAP specs in [references/visual-and-brand-system.md](references/visual-and-brand-system.md)):
  1. **Hook & Tension (`0–5 s`):** Clean live opening (no fade-in black frame!) + bold behind-head `Archivo 900` punch words (`top: 124–138 px`) + zoom cuts.
  2. **Myth Bust / Skepticism:** `cel-anime-80s × comic-history` 3-act **Suspicion → X-Ray Shock Reveal** (hard sprite swap + brass sunburst + stamp slam + double-shock SFX).
  3. **Core Mechanism Reveal:** `blueprint` **Cyanotype Vault** (rotating brass rings + swinging vault doors + 4 exhibit leader cards + verdict stamp).
  4. **Real UI Proof Split Screens:** Mobile recordings in dark iPhone bezel (`y: 248–710 px`); **browser/desktop recordings in matte Espresso (`#1A1611`) desktop monitor** (webcam dot, teal rim, dynamic URL swap, neck + weighted stand).
  5. **Storytelling Pipeline & Climax:** `comic-history` **2-Panel Deal/Flow** (radiating particles strictly **behind** characters & badges!) + `halftone-dossier` **Neural Net & 3 Articulated SVG Bots** + `assembly-line-diagram` **3 External Factories → Master Brain Hub** with docked floating work-ticket.
- **Factual Honesty Check:** Verify every label on animated diagrams matches real-world facts; if the spoken line simplifies something (e.g., Pixel signal vs "selling data"), keep labels accurate and flag the nuance for a pinned comment.
- **Custom Sprites:** Dispatch parallel `image-generator` subagents on solid chroma green/flat backgrounds matching Marble & Copper colors, then chroma-key cleanly to RGBA PNGs (verify zero green halo before composing).

### Phase 4 — Audio Stacking, Rhythm & Mix (`scripts/narain_reel_cli.py mix`)

Follow [references/audio-and-sfx-bible.md](references/audio-and-sfx-bible.md) verbatim:
1. Pick BGM from `04_Audio_Libraries/Viewcci Background Songs/` matching mood & low spectral centroid (`< 1800 Hz` leaves vocal clarity; default tech explainer: `Every Living Breathing Moment - Grant Steller.mp3` or `Blade Runner 2049 - Synthwave goose.mp3`).
2. **3.0 s sliding-RMS auto-leveler** flattens mid-track swells so BGM never surges over speech.
3. **Lookahead `9.0 dB` smooth ducking:** `-8.5 dB` open in pauses → `-17.5 dB` speaking (`25 ms` attack / `380 ms` release, `60 ms` lookahead).
4. **Silence hits harder than boom:** Carve a `0.42–0.50 s` full BGM mute (`factor=0.0`) right before the main myth-bust reveal, and a subtle tension dim (`0.28×`) on the closing *"what to be scared of"* beat.
5. **Peak-aligned SFX (`sfx_start = visual_hit_time - peak_time_s`)** using `04_Audio_Libraries/Viewcci Sound Effects/` + **procedural stereo-panned foley** (`scissor_snip`, `paper_slap`, `rubber_stamp_slam`, `neural_zap`, `cash_shimmer`, `padlock_clank`, `shock_reveal`, `press_stamp`, `conveyor_tick`, `station_chime`).
6. **Outro CTA swell & verify:** Smoothly swell BGM (`1.65×` cosine ramp over `0.72 s`) during the silent CTA card and taper over `0.30 s`; confirm `qa` outro RMS delta stays within **`<= 1.5–2.0 dB`** of the preceding speaking section (zero abrupt outro plunge), soft-limited to **`-13.0` to `-13.5 LUFS`**, **`Peak <= -1.0 dBTP`**.
7. Generate **BOTH** `mix_with_bgm.wav` AND `mix_sfx_only.wav` (for posting with in-app IG trending audio if copyrighted BGM triggers Content ID).

### Phase 5 — Build HyperFrames Composition & Pre-Render Gate

1. Keep **ONE** paused GSAP timeline (`window.__timelines[...]`), **zero** inline code inside `<script src="...">`, **zero** overlapping tweens on the same property, and **always** set `immediateRender: false` + explicit `opacity: 1` in both `fromVars` and `toVars` for cold-seek reveal sprites.
2. **Border Clip Law:** Wrap every framed animation's inner camera world inside `overflow: hidden` beneath static `z-index: 28` border frames.
3. **Transition–Subtitle Law:** Set `#transitions-layer` to `z-index: 48` (strictly **above** `#captions-layer` `z-index: 42`). Trim, delay, or suppress every caption group overlapping any shutter, iris, blade, portal, or curtain transition.
4. **3:4 Safe-Zone Law:** Keep all chips, headers, badges, exhibits, comic plaques, bots, bars, tickets, and CTA cards strictly inside **`y: 240–1680 px`** (`target 256–1660`), **`x: 64–1004 px`**, and **`x <= 905 px` whenever `y >= 1170 px`** (clears IG's bottom-right Heart/Comment/Share rail). Keep close-up behind-head words at `top: 124–138 px` for 9:16 readability.
5. Run `hyperframes lint --json` → **MUST be `errorCount: 0`**.
6. Run `hyperframes snapshot --at <key beats + EVERY transition boundary>` → run `scripts/narain_reel_cli.py safezone` to overlay the green `3:4` + UI rail mask → **visually read every sheet and fix any clip, halo, overlap, or premature caption BEFORE rendering.**

### Phase 6 — Render, Lossless Dual Mux & Final QA

1. Render `WITH_BGM`: `hyperframes render --quality delivery -o exports/<name>_WITH_BGM.mp4`.
2. Mux `SFX_ONLY` **losslessly** (`-c:v copy`, takes `< 2 s`):
   `ffmpeg -y -v error -i "<WITH_BGM.mp4>" -i "<mix_sfx_only.wav>" -map 0:v:0 -map 1:a:0 -c:v copy -af "apad=pad_dur=0.1" -c:a aac -b:a 256k -ar 48000 -shortest "<SFX_ONLY.mp4>"`.
3. Run `scripts/narain_reel_cli.py qa "<WITH_BGM.mp4>" --sfx-only "<SFX_ONLY.mp4>" --output-dir qa/` → verify:
   - `1080×1920`, `30/1 fps`, exact frame count & duration, `~9–11 Mbps`
   - `-13.0` to `-13.5 LUFS` integrated, `Peak <= -1.0 dBTP` (`WITH_BGM` & `SFX_ONLY`)
   - Outro RMS delta `<= ~2.0 dB`
   - Visually inspect the **16-frame rendered QA contact sheet** (cold render workers must match snapshots identically!).
4. *(Never overwrite raw footage or prior approved versions!)*

### Phase 7 — Packaging Extras (When Requested)

1. **2 High-CTR Cover Posters (`1080×1920` PNG, Marble & Copper):** Dispatch 2 parallel `image-generator` calls — **(A) Portrait Poster** from sharpest expression frame (locked eye contact, top-left props removed, curiosity-gap headline that does **NOT** spoil the twist) + **(B) Dossier Macro Poster** (tactile cutaway prop + evidence pins). Verify both inside the `1080×1440` (`3:4`) center crop.
2. **Post-Launch Story Teaser (`~9.5 s`, `-14.0 LUFS`):** Cut the strongest visual myth-bust + pivot line (`~5.3 s`), flash + sub-bass drop into a Marble & Copper cliffhanger card with open space for a native **IG Poll sticker** + mini cover preview + `WATCH THE REEL` pill (`y: 248–1592 px`). Advise posting **15–30 min AFTER the Reel goes live** (never as a pre-launch "coming soon" trailer).
3. **5-Hashtag Pack:** 1 exact topic + 1 emotional/niche + 1 comment-driving industry tag + 1 brand series pillar + 1 broad evergreen tag (skip `#fyp`/`#viral`).

---

## Utility Scripts (`scripts/narain_reel_cli.py`)

```bash
# 1. Inspect source video (specs, rotation metadata, loudness, SNR) -> JSON file
python scripts/narain_reel_cli.py probe "01_Raw_Footage/clip.mov" --output work/probe.json

# 2. Extract studio dominant palette clusters from footage -> JSON file
python scripts/narain_reel_cli.py palette "work/speaker_graded.mp4" --output work/palette.json

# 3. Single-pass grade, CFR 30fps bake, surgical cuts, polished voice WAV -> dir
python scripts/narain_reel_cli.py prep "01_Raw_Footage/clip.mov" --cuts "63.35-64.25" --output-dir work/

# 4. Auto-leveled BGM + 9 dB duck + silence drops + peak-aligned SFX + foley -> dual WAVs
python scripts/narain_reel_cli.py mix --voice work/voice.wav --cues work/cues.json --bgm "Every Living Breathing Moment - Grant Steller.mp3" --audio-lib "04_Audio_Libraries" --output-dir work/audio/

# 5. Overlay 3:4 Grid View (y:240-1680) + bottom-right UI rail mask on snapshots or MP4
python scripts/narain_reel_cli.py safezone "exports/reel_WITH_BGM.mp4" --times "1.0,11.3,23.6,40.9,52.3,66.3,78.2" --output qa/safezone_sheet.jpg

# 6. Final probe + ebur128 + per-section RMS + outro delta + 16-frame QA contact sheet
python scripts/narain_reel_cli.py qa "exports/reel_WITH_BGM.mp4" --sfx-only "exports/reel_SFX_ONLY.mp4" --output-dir qa/
```

## Common Mistakes (Learned Across V1 → V11.5)

- **GSAP `immediateRender` bleed:** Revealed sprites (e.g., shocked face / X-Ray phone) show up *before* the reveal if `fromTo` uses `opacity: 1` without `immediateRender: false`. Always add `tl.set(..., {opacity:0}, sceneStart)` **and** `immediateRender: false` **and** `opacity: 1` in both `fromVars`/`toVars`.
- **Subtitle bleeding over transitions:** Keep `#transitions-layer` at `z-index: 48` (above `#captions-layer` `42`) and trim/delay boundary captions out of transition windows.
- **Unclipped zoom/pan crossing borders:** Wrap animated inner scenes in `overflow: hidden` beneath static `z-index: 28` frame borders.
- **Lowered behind-head text:** Putting short words at `top >= 268 px` on close-ups hides them behind a `~646 px` head. Keep them at `top: 124–138 px` and pick a full-screen graphic frame for the `3:4` grid cover.
- **Raw WhatsApp voice notes pasted on the end:** A `20.7 kbps` Opus PTT note drops `-10+ LU` and sounds thin/sharp compared to enhanced camera audio — always record add-on CTAs on the same camera/Voice Memos mic.
- **Commercial BGM copyright:** Tracks in `04_Audio_Libraries/Viewcci Background Songs/` are commercial recordings — always deliver the lossless `SFX_ONLY` master alongside `WITH_BGM`.
