# Personal Branding — Video Production & Edit-Kit Pipeline (`@narain_karti`)

Reproducible Instagram Reels production code, motion-graphics compositions, brand system, and documentation for **@narain_karti**.

## What's Inside

- **`.agents/skills/narain-reel/`** — Reusable one-command personal-branding skill (`SKILL.md`, `references/`, `scripts/narain_reel_cli.py`) capturing the full **V11.5 Marble & Copper** pipeline, `3:4` safe zones, 5 Lemo-Opuscar storyboards, Viewcci BGM/SFX `peak_time_s` table, and procedural stereo foley bank. Trigger with `/narain-reel <video-path>` (or *"Use `narain-reel` on `<video-path>`"*).
- **`reel_05_editkit/`** — **V12 ("Dark Dossier × Creator Keynote")** built with Edit-Kit (`MotionKit` + `CreatorFX` + HyperFrames + GSAP).
  - `build_v12.py` — generates `index.html` and frame-accurate `cues.json` (43 copyright-free SFX cues, `0.0 ms` transient alignment).
  - `theme.json` — Marble & Copper brand tokens extracted from graded talking-head footage.
  - `qa_v12/v12_rendered_safezone_qa.jpg` — rendered 15-frame `3:4` safe-zone verification sheet.
- **`reel_04_project/`** — **V11.5 Anime Safe-Zone Master** and earlier build scripts (`build_v4.py`–`build_v11.py`, `patch_v11_anime_master.py`, `patch_v11_5_safezone.py`), generated PNG sprites (`assets/gen/`), and synced timeline/beat maps (`assets/v6_timeline_map.json`, `assets/v9_beat_map.json`).
  - Note: `patch_v11_anime_master.py` + `patch_v11_5_safezone.py` reproduce `index.html` cleanly from `scratch/index_v11_pre_b5.html`.
- **`Edit-Kit/`** — 41-skill HyperFrames editing & motion-design toolkit (core MIT + open-source skills listed in `Edit-Kit/CREDITS.md`).
- **`05_Docs/PERSONAL_BRANDING_PRODUCTION_MAP.md`** — master asset map, editing playbook, **§12 Locked `3:4` Safe-Zone (`y: 240–1680 px`, `x <= 905` when `y >= 1170`) & Marble & Copper Brand Spec**. *(Coverr API key redacted; set locally in `.env` as `COVERR_API_KEY`.)*
- **`exports/`** — cover PNGs tracked here; heavy `.mp4`/`.mov`/`.wav` masters and copyrighted audio libraries are excluded via `.gitignore`.

## Local Media Kept (Not Committed)

To save disk space while keeping both final reels reproducible, only the essentials remain locally:
- `exports/narain_karti_reel_12_V11_5_SAFEZONE_{WITH_BGM,SFX_ONLY}.mp4`
- `exports/narain_karti_reel_13_EDITKIT_V12_{WITH_BGM,SFX_ONLY}.mp4`
- `reel_04_project/assets/video/speaker_v6_graded.mp4` *(canonical graded source — copy/symlink to `reel_05_editkit/media/speaker_v6_graded.mp4` if re-rendering V12)*
- `reel_04_project/assets/audio/voice_v6.wav` & `mix_v11_*.wav`
- `reel_05_editkit/audio/` (`mix_with_bgm.wav`, `mix_sfx_only.wav`, `sfx.wav`, `music_raw.wav`)
- `01_Raw_Footage/`, `02_Screen_Recordings/`, `03_References/`, `04_Audio_Libraries/`

## Quick Commands

```bash
# Inspect a raw clip or QA a finished reel via the narain-reel CLI
python .agents/skills/narain-reel/scripts/narain_reel_cli.py --help

# Rebuild V12 Edit-Kit HTML + cues.json
python reel_05_editkit/build_v12.py

# Regenerate copyright-free code-made SFX + music bed
python Edit-Kit/skills/sound/scripts/sfx_music.py --cues reel_05_editkit/cues.json --dur 78.967 --out reel_05_editkit/audio --bpm 104 --mood tech --sfx-db -17

# Reproduce V11.5 Anime Safe-Zone HTML
python reel_04_project/patch_v11_anime_master.py && python reel_04_project/patch_v11_5_safezone.py
```
