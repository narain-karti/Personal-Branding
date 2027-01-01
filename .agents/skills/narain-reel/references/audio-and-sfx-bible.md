# Audio, BGM, SFX & Procedural Foley Bible (`04_Audio_Libraries/`)

## 1. Exact Mixing & Rhythm Architecture (V11.5 Master Standard)

1. **Voice Chain (dry enhanced speech):** `highpass=f=80` → `acompressor=threshold=-20dB:ratio=2.5:attack=15:release=120:makeup=2.2` → de-ess `equalizer=f=6800:t=q:w=2.0:g=-2.5` → presence `equalizer=f=4200:t=q:w=1.2:g=1.6` → `12 ms` anti-click crossfades on cut boundaries.
2. **BGM EQ Carve:** `highpass=f=55`, `equalizer=f=1800:t=q:w=1.8:g=-4.5`, `equalizer=f=3200:t=q:w=1.6:g=-3.8` (carves speech intelligibility pocket!).
3. **3.0 s Sliding-RMS Auto-Leveler:** Normalizes quiet intros and loud mid-track swells toward `-14.0 dB` (clamped `0.15–2.80×`) so BGM stays flat and predictable from `0:00` to end.
4. **Lookahead `9.0 dB` Smooth Sidechain Duck:**
   - Open (pauses): **`-8.5 dB`**
   - Speaking: **`-17.5 dB`**
   - Lookahead: `60 ms` · Attack: `25 ms` · Release: `380 ms` (prevents pumping!).
5. **Dramatic Contrast Silence Drops (silence hits harder than a 5th boom!):**
   - Full mute (`factor = 0.0`) for **`0.42–0.50 s`** right before the main myth-bust shock reveal.
   - Tension dim (`factor = 0.28`) across the closing *"what to be scared of / stakes"* phrase.
6. **Outro CTA Swell & Verify:** Gently swells BGM (`1.65×` cosine ramp over `0.72 s`, tapering cleanly over the final `0.30 s`) once speech finishes; verify via `qa` that the CTA end-card RMS stays within **`<= 1.5–2.0 dB`** of the preceding speaking section (adjust swell if a quieter track drops further).
7. **Target Loudness (dual master output):**
   - `WITH_BGM`: **`-13.0` to `-13.5 LUFS`** integrated, `Peak <= -1.0 dBTP` (V11.5 measured `-13.4 LUFS`, `-2.5 dBFS`).
   - `SFX_ONLY`: Lossless `-c:v copy` mux with `mix_sfx_only.wav` (V11.5 measured `-13.0 LUFS`, `-1.8 dBFS`).

> **Copyright Warning:** `04_Audio_Libraries/Viewcci Background Songs/` holds commercial recordings. Always deliver `SFX_ONLY` alongside `WITH_BGM` so you can attach licensed IG in-app audio if Content ID flags a track. For 100% copyright-free code-made audio, fall back to `Edit-Kit/skills/sound/scripts/sfx_music.py`.

---

## 2. Background Music Selection Guide (`04_Audio_Libraries/Viewcci Background Songs/` — 32 Tracks)

### `Informational_Educational/` (Primary for Tech / AI Explainers)
| Track | BPM | Key | Bright | Best Use |
| --- | --- | --- | --- | --- |
| **`Every Living Breathing Moment - Grant Steller.mp3`** *(V11.5 pick)* | `102.4` | C maj | `1728 Hz` | Thoughtful editorial build, wide dynamics (always auto-level!) |
| **`Blade Runner 2049 - Synthwave goose.mp3`** | `116.8` | G min | `669 Hz` | Ultra-dark analog synth drone, zero busy drums, maximum voice clarity |
| **`New Computers - Girlfriends.mp3`** | `99.2` | C maj | `1974 Hz` | Sleek modern pulse for fast tutorials, SaaS, app breakdowns |
| `Dark Red - Steve Lacy.mp3` | `86.0` | D# min | `1742 Hz` | Punchy drums/vocals — hook/montage only |
| `Money so big instrumental - Yeat.mp3` | `138.0` | F# min | `2358 Hz` | Hype stats, revenue flexes, bold hooks |
| `Not Like Us instrumental - Kendrick Lamar.mp3` | `101.0` | C maj | `1756 Hz` | Hot-takes, bold myth-busting attitude |
| `THANK YOU - Tyler, The Creator.mp3` | `152.7` | D maj | `1850 Hz` | Warm reflective wrap-ups, community reels |

### `Challenge_Storytelling_Inspirational/` (9 Tracks)
- **`Can You Hear The Music - Ludwig Goransson.mp3`** (`92.3 BPM`, `1598 Hz`) — top alt pick for AI/science/algorithm awe!
- `As Time Flies - Ty_s Music.mp3` (`117.4 BPM`, `989 Hz`, `61.8 s`) — short flowing piano arcs
- `Feeling Blue - Caleb Arredondo.mp3` (`113.7 BPM`, `798 Hz`) — mellow late-night candid lessons
- `Dragonfly - Dana and Alden.mp3` (`130.9 BPM`), `Runaway - Kanye West.mp3` (piano intro), `Skyfall - Adele.mp3`, `Summer - Antonio Vivaldi.mp3`, `Way Down We Go - KALEO.mp3`, `a good man with a broken heart - LoVibe..mp3`

### `Deep_Emotional/` (8 Tracks)
- `New Home - Austin Farwell.mp3` (`384 Hz` solo piano), `Ylang Ylang - FKJ.mp3` (`106.4 BPM`, `750 Hz`), `Dimensions - Arcade Fire...` (`598 Hz`), `Karen 3 - Smaland.mp3`, `Mrs Magic - Strawberry Guy.mp3`, `Peer Pressure...`, `Frank Saint (Slowed)...`, `luminary - joel sunny.mp3`

### `Motivational_Day In The Life/` (8 Tracks)
- **`Timeless Instrumental - The Weeknd & Playboi Carti.mp3`** (`120.0 BPM` = exact `15 frames/beat` @ `30 fps`!), `Space Cadet - Metro Boomin.mp3` (`109 BPM`), `Everybody Wants To Rule The World`, `Flashing Lights`, `Raindance`, `I Wanna Be Yours`, `Fade into You`, `Paper Planes` *(attenuate `+2.3 dB` peak!)*

---

## 3. Sound Effects Alignment Catalog (`04_Audio_Libraries/Viewcci Sound Effects/` — 20 SFX)

**Alignment law:** `audio_start_s = visual_hit_time_s - peak_time_s` *(never align by file start!)*

| Folder | Filename | `peak_time_s` | Suggested Gain | Use On |
| --- | --- | --- | --- | --- |
| `Popup sounds/` | `Click.MP3` | `0.165` | `-11` to `-18 dB` | UI tap, URL switch, Follow click, micro-snap |
| `Popup sounds/` | `Pop (bubbly).MP3` | `0.171` | `-13` to `-17 dB` | Pill pop, exhibit card, bot entry |
| `Popup sounds/` | `Pop (deeper).MP3` | `0.081` | `-14` to `-16 dB` | Punchy keyword / dark UI card / Cart tap |
| `Popup sounds/` | `Pop.MP3` | `0.051` | `-14` to `-16 dB` | Neutral text/behind-head word hit |
| `Reveal sounds/` | `Magic Reveal.MP3` | `0.162` | `-11` to `-15 dB` | Insight sparkle, X-Ray reveal, CTA lock |
| `Reveal sounds/` | `Reveal (Vine Boom).mp3` | `0.326` | `-11.5` to `-16 dB` | **Max 1–2× per reel!** Main myth-bust + big deal burst |
| `Reveal sounds/` | `Reveal 2.MP3` | `0.164` | `-12` to `-16 dB` | Vault / Blueprint / Brain hub reveal |
| `Reveal sounds/` | `Reveal.MP3` | `0.100` | `-11` to `-13 dB` | Thesis / algorithm prediction lock |
| `Suspense sounds/` | `Riser (fades out).MP3` | `3.608` | `-12` to `-15 dB` | Soft cliffhanger question |
| `Suspense sounds/` | `Riser (long).MP3` | `5.854` | `-12` to `-15 dB` | Documentary build |
| `Suspense sounds/` | `Riser 2.MP3` | `1.606` | `-14` to `-16 dB` | Tight pre-reveal build |
| `Suspense sounds/` | `Riser.MP3` | `3.815` | `-14` to `-16 dB` | Finale build into prediction lock |
| `Transition sounds/` | `Camera Shutter (cinematic).MP3` | `0.343` | `-14` to `-15 dB` | Frame 0 hook hit, evidence snapshot, sneaker card |
| `Transition sounds/` | `Camera Shutter.MP3` | `0.130` | `-14` to `-15 dB` | Quick zoom/screenshot cut |
| `Transition sounds/` | `Transition (build up).MP3` | `1.085` | `-14` to `-15 dB` | Chapter transition swell |
| `Transition sounds/` | `Transition (riser).MP3` | `0.327` | `-14` to `-15 dB` | Split-screen slide-in |
| `Zoom sounds/` | `Whoosh (cinematic).MP3` | `0.788` | `-12` to `-15 dB` | Major scene / portal / curtain / CTA transition |
| `Zoom sounds/` | `Whoosh (deep).MP3` | `0.186` | `-14` to `-16 dB` | Subtle camera zoom, soft airy `"fahh"` swoosh (`hp=180,lp=2200`) |
| `Zoom sounds/` | `Whoosh 2.MP3` | `0.137` | `-13` to `-15 dB` | Behind-head word swipe, fast card whip |
| `Zoom sounds/` | `Whoosh.MP3` | `0.159` | `-14` to `-16 dB` | Hard split-screen slam |

## 4. Procedural Stereo Foley Synthesizers (Built Into `scripts/narain_reel_cli.py`)

Use these exact names in `cues.json` with `"kind": "foley"` to give animations tactile cinema feel without hunting extra MP3s:
`scissor_snip`, `paper_slap`, `rubber_stamp_slam`, `neural_zap`, `cash_shimmer`, `padlock_clank`, `shock_reveal`, `press_stamp`, `conveyor_tick`, `station_chime` *(optional `"freq"`)* — with optional stereo `"pan"` (`-1.0` left → `+1.0` right).
