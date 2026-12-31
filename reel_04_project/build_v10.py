"""
V10 QA Master Builder — Built directly from V9 baseline (build_v9.py + scratch/index_v8_base.html),
preserving ALL strong V9 visuals (retro 2-panel comic, AI detective war room, cutaway META AD FACTORY,
procedural 103.5 BPM Lemo-Opuscar foley, privacy blurs, Tharun behind-head depth, 46.6s/59% live face)
and applying EVERY exact QA fix requested:
  1. KA-CHING! Cash burst z-index BEHIND characters & both badges, ~30% smaller, readable at 41.2s & 42.2s
  2. Behind-head safe zone (y >= 170px), >=70% uncovered letterforms, suppress double lower captions (0-2.18s, 3.40-5.44s, 12.25-14.62s)
  3. End-card audio swell (mix_v10_with_bgm.wav from build_audio_v10.py)
  4. Crisp non-contradictory Panel 02 labels ("Ad Auction · Brands Pay Meta to Target You")
  5. Rename War Room tag "ENGINE v9" -> "META ADS ENGINE · TARGET USER #8841"
  6. Comic Panel 01: remove stray "0" scale-bar artifact + nudge merchant up cleanly above caption plaque
  7. Light-panel Split #2 captions: crisp #0F172A bold text, zero opacity/blur washout
  8. Split transition edge fixes: remove hanging box-shadow top band (~5.0s, 31.0s, 46.0s) & extend vid-ig1/vid-ig2 durations to prevent black flash
  9. META AD FACTORY docked bottom station bar (never overlaps hydraulic press during zoom pans)
 10. Status HUD divider crisp visible #CBD5E1 (3.5px x 34px)
"""
import json, os, re

PROJ = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project"
BASE_V8 = r"c:\Users\pnara\Downloads\Personal Branding\scratch\index_v8_base.html"
BEAT_MAP = json.load(open(os.path.join(PROJ, "assets", "v9_beat_map.json"), encoding="utf-8"))
BEATS = BEAT_MAP["beats"]
KICK = BEAT_MAP["kick_30fps"]
PERC = BEAT_MAP["perc_30fps"]

html = open(BASE_V8, encoding="utf-8").read()
assert "reel-v8" in html, "Expected scratch/index_v8_base.html!"

def must_replace(s, old, new, label):
    assert old in s, f"Missing target for {label}: {old[:120]!r}"
    return s.replace(old, new, 1)

def must_replace_re(s, pattern, repl, label):
    out, n = re.subn(pattern, repl, s, count=1, flags=re.S)
    assert n == 1, f"Regex failed ({n} hits) for {label}: {pattern[:100]!r}"
    return out

# ── 0. V10 Metadata & Audio Mix ──
html = must_replace(html, "narain_karti — Reel 08 FINAL (Massive Cinema Transitions + 3D AI War Room + Tharun Depth)",
                    "narain_karti — Reel 10 V10 QA MASTER (V9 Baseline + All 10 Fixes)", "title")
html = must_replace(html, 'data-composition-id="reel-v8"', 'data-composition-id="reel-v10"', "comp-id")
html = must_replace(html, 'window.__timelines["reel-v8"]', 'window.__timelines["reel-v10"]', "timeline-id")
html = must_replace(html, 'id="v8-mix" src="assets/audio/mix_v8_with_bgm.wav"',
                    'id="v10-mix" src="assets/audio/mix_v10_with_bgm.wav"', "audio-src")

# ── FIX #2: Behind-head typography safe zone (y >= 170px, >=70% uncovered letterforms) & suppress double captions! ──
old_bh_css = """  .bh-card { position: absolute; left: 0; right: 0; top: 14px; text-align: center; opacity: 0; transform-style: preserve-3d; }
  .bh-kicker { font-family: 'Geist', sans-serif; font-weight: 500; font-size: 62px; line-height: 1.02; color: #FFFFFF; letter-spacing: -0.025em; text-shadow: 0 4px 16px rgba(0,0,0,0.42); margin-bottom: -6px; }
  .bh-hero {
    font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 204px; line-height: 0.90;
    letter-spacing: -0.045em; color: #FFFFFF; text-transform: uppercase;
    display: inline-block; transform: scaleX(0.84) scaleY(1.18); transform-origin: 50% 0%;
    text-shadow: 0 10px 30px rgba(0,0,0,0.46), 0 2px 6px rgba(0,0,0,0.28);
  }"""
new_bh_css = """  .bh-card { position: absolute; left: 40px; width: 320px; top: 186px; text-align: left; opacity: 0; transform-style: preserve-3d; }
  .bh-kicker { font-family: 'Geist', sans-serif; font-weight: 600; font-size: 34px; line-height: 1.08; color: #FFFFFF; letter-spacing: -0.015em; text-shadow: 0 4px 14px rgba(0,0,0,0.75), 0 1px 4px rgba(0,0,0,0.65); margin-bottom: 4px; }
  .bh-hero {
    font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 64px; line-height: 0.94;
    letter-spacing: -0.025em; color: #FFFFFF; text-transform: uppercase;
    display: inline-block; transform-origin: 0% 0%;
    text-shadow: 0 8px 22px rgba(0,0,0,0.68), 0 2px 6px rgba(0,0,0,0.56);
  }"""
html = must_replace(html, old_bh_css, new_bh_css, "bh-css")

# Move ALL #bh-1..8 cards cleanly into safe zone (y >= 176px, left marble wall where >=85-100% of every letterform is uncovered!)
# Keep #bh-* inside #behind-layer (behind head alpha cutout for natural depth edge tuck) with crisp readable sizing!
old_bh_block = """      <div id="bh-1" class="bh-card" style="top:14px;"><div class="bh-kicker">ever</div><div class="bh-hero" style="font-size:210px;">TALKED</div></div>
      <div id="bh-2" class="bh-card" style="top:14px;"><div class="bh-kicker">buying a</div><div class="bh-hero" style="font-size:200px;">PRODUCT</div></div>
      <div id="bh-3" class="bh-card" style="top:16px;"><div class="bh-kicker">that one</div><div class="bh-hero" style="font-size:224px;">ITEM</div></div>
      <div id="bh-4" class="bh-card" style="top:12px;"><div class="bh-kicker">shared to</div><div class="bh-hero" style="font-size:226px;">FRIEND</div></div>
      <div id="bh-5" class="bh-card" style="top:16px;"><div class="bh-kicker">and now</div><div class="bh-hero" style="font-size:184px;">SUDDENLY</div></div>
      <div id="bh-6" class="bh-card" style="top:14px;"><div class="bh-kicker">the real</div><div class="bh-hero" style="font-size:222px;">REASON</div></div>
      <div id="bh-7" class="bh-card" style="top:20px;"><div class="bh-kicker">it's not</div><div class="bh-hero bh-strike" style="font-size:168px;">LISTENING</div></div>
      <div id="bh-8" class="bh-card" style="top:20px;"><div class="bh-kicker">even more</div><div class="bh-hero" style="font-size:146px;">INTERESTING</div></div>"""
new_bh_block = """      <div id="bh-1" class="bh-card" style="top:186px;"><div class="bh-kicker">ever</div><div class="bh-hero" style="font-size:66px;">TALKED</div></div>
      <div id="bh-2" class="bh-card" style="top:186px;"><div class="bh-kicker">buying a</div><div class="bh-hero" style="font-size:56px;">PRODUCT</div></div>
      <div id="bh-3" class="bh-card" style="top:186px;"><div class="bh-kicker">that one</div><div class="bh-hero" style="font-size:78px;">ITEM</div></div>
      <div id="bh-4" class="bh-card" style="top:186px;"><div class="bh-kicker">shared to</div><div class="bh-hero" style="font-size:68px;">FRIEND</div></div>
      <div id="bh-5" class="bh-card" style="top:186px;"><div class="bh-kicker">and now</div><div class="bh-hero" style="font-size:52px;">SUDDENLY</div></div>
      <div id="bh-6" class="bh-card" style="top:186px;"><div class="bh-kicker">the real</div><div class="bh-hero" style="font-size:64px;">REASON</div></div>
      <div id="bh-7" class="bh-card" style="top:186px;"><div class="bh-kicker">it's not</div><div class="bh-hero bh-strike" style="font-size:66px;">LISTEN</div></div>
      <div id="bh-8" class="bh-card" style="top:186px;"><div class="bh-kicker">even more</div><div class="bh-hero" style="font-size:58px;">CURIOUS</div></div>"""
html = must_replace(html, old_bh_block, new_bh_block, "bh-cards")

# Wait: make sure #bh-1..8 eyebrows & hero sit clearly on the open marble left side (speaker head at x=407..828!)
# Also slightly lift #b1-hook suppression -> hide #b1-hook completely (competing double text with TALKED!)
html = must_replace(html, 'tl.to("#b1-hook", {opacity:0, y:-12, duration:0.14, ease:"power2.in"}, 1.44);',
                    'tl.set("#b1-hook", {opacity:0, visibility:"hidden"}, 0.00);', "hide-b1-hook")
html = must_replace(html, '<div id="b1-hook" style="position:absolute;left:70px;right:140px;top:1145px;text-align:center;z-index:30;" data-layout-allow-overlap>',
                    '<div id="b1-hook" style="position:absolute;left:70px;right:140px;top:1145px;text-align:center;z-index:30;opacity:0;visibility:hidden;display:none;" data-layout-allow-overlap>', "disable-b1-hook-dom")

# Suppress ALL lower chest captions overlapping 0-2.15s (cg-1), 3.40-5.44s (cg-4, cg-5), and 12.25-14.62s (cg-14, cg-15, cg-16)!
for cg_id in ["cg-1", "cg-4", "cg-5", "cg-14", "cg-15", "cg-16"]:
    html = re.sub(rf'<div class="cap-group[^"]*" id="{cg_id}"[^>]*>.*?</div></div>', '', html, count=1, flags=re.S)
    # Remove any JS lines targeting this cg_id or its child words (e.g. #w-4-0)
    idx_num = cg_id.split("-")[1]
    html = "\n".join(ln for ln in html.splitlines() if f'"#{cg_id}"' not in ln and f'"#w-{idx_num}-' not in ln)

# Also remove #g3d-ad overlap if needed on 4.5-5.3s? No, #g3d-ad sits at left:42px;top:535px (way below #bh-5 at y=178..310px!). Looks great!
# And adjust #g3d-chat & #g3d-ad slightly down to top: 560px so generous air below hero word!
html = html.replace('id="g3d-chat" class="glass-3d" style="left:46px;top:545px;', 'id="g3d-chat" class="glass-3d" style="left:46px;top:570px;')
html = html.replace('id="g3d-ad" class="glass-3d" style="left:42px;top:535px;', 'id="g3d-ad" class="glass-3d" style="left:42px;top:570px;')

# ── FIX #7: Light-panel Split #2 Caption Contrast (#0F172A bold, NO hazy opacity/blur fade!) ──
html = must_replace(html,
    "  .cap-split .cw-sm { font-size: 32px; font-weight: 600; color: #334155; }\n  .cap-split .cw-big { font-size: 52px; font-weight: 900; color: #0F172A; }",
    "  .cap-split .cw-sm { font-size: 34px; font-weight: 800; color: #0F172A; }\n  .cap-split .cw-big { font-size: 54px; font-weight: 900; color: #0F172A; }",
    "cap-split-contrast")

# Remove opacity:0.84 + blur(2.5px) haze on Split #2 caption words (cg-33..cg-40, 27.85-33.00s) + ALL cap-split groups!
split_cg_nums = set(re.findall(r'class="cap-group cap-split" id="cg-(\d+)"', html))
new_lines = []
for ln in html.splitlines():
    m_w = re.search(r'"#w-(\d+)-(\d+)"', ln)
    if m_w and m_w.group(1) in split_cg_nums and 'filter:"blur(2.5px)"' in ln:
        ln = ln.replace('{opacity:0.84, scale:0.92, filter:"blur(2.5px)"}', '{opacity:1, scale:0.94, filter:"none"}')
        ln = ln.replace('{opacity:1, scale:1.07, filter:"blur(0px)"', '{opacity:1, scale:1.06, filter:"none"')
    new_lines.append(ln)
html = "\n".join(new_lines)

# ── FIX #8: Split-Transition Edge Fixes (remove hanging shadow band + extend vid-ig1/vid-ig2!) ──
html = must_replace(html,
    "border-bottom: 4px solid var(--blue); box-shadow: 0 18px 48px rgba(0,0,0,0.34);",
    "border-bottom: 5px solid var(--blue); box-shadow: none;",
    "split-light-no-hanging-shadow")
# Prevent all split panels from rendering at t=0 via immediateRender:true!
for sp_id in ["#b4-split1", "#b10-split", "#b13-split", "#b16-split"]:
    html = re.sub(
        rf'tl\.fromTo\("{sp_id}", \{{opacity:1, y:-830\}}, \{{opacity:1, y:0, duration:([0-9.]+), ease:"expo\.out"\}}',
        rf'tl.fromTo("{sp_id}", {{opacity:1, y:-830}}, {{opacity:1, y:0, duration:\1, ease:"expo.out", immediateRender:false}}',
        html
    )
# Extend vid-ig1 & vid-ig2 data-duration inside real MP4 lengths to eliminate black flash before iris/portal wipe!
html = must_replace(html, 'id="vid-ig1" class="clip" src="assets/video/insta_feed_v4_blurred.mp4" muted playsinline data-start="5.440" data-duration="3.440"',
                    'id="vid-ig1" class="clip" src="assets/video/insta_feed_v4_blurred.mp4" muted playsinline data-start="5.440" data-duration="3.580"', "extend-vid-ig1")
html = must_replace(html, 'id="vid-ig2" class="clip" src="assets/video/insta_why_story.mp4" muted playsinline data-start="42.800" data-duration="3.660"',
                    'id="vid-ig2" class="clip" src="assets/video/insta_why_story.mp4" muted playsinline data-start="42.800" data-duration="3.840"', "extend-vid-ig2")

# ── FIX #10: Status HUD Divider Contrast (#CBD5E1 crisp 3.5px x 34px!) ──
html = must_replace(html,
    ".hud-sep { display: inline-block; width: 2.5px; height: 28px; background: #CBD5E1; border-radius: 2px; }",
    ".hud-sep { display: inline-block; width: 3.5px; height: 34px; background: #CBD5E1; border-radius: 2px; flex-shrink: 0; }",
    "hud-sep-contrast")

# ── FIX #5: Rename Internal Version Tag in Beat 14 AI Detective War Room! ──
html = must_replace(html, "ENGINE v9 · TARGET USER #8841", "META ADS ENGINE · TARGET USER #8841", "rename-war-room-tag")

# ── Add V9 Lemo-Opuscar CSS (with FIX #9 docked bottom station bar!) ──
extra_css = """
  @font-face { font-family: 'Fraunces'; src: url('assets/fonts/Fraunces.ttf') format('truetype'); font-weight: 100 900; }
  .comic-table {
    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 22; overflow: hidden;
    background:
      repeating-linear-gradient(11deg, rgba(43,34,25,0.06) 0 2px, transparent 2px 14px),
      radial-gradient(ellipse at 50% 45%, #8D7B66 0%, #6B5B4A 100%);
  }
  .comic-spread { position: absolute; left: 0; top: 0; width: 2240px; height: 1920px; transform-origin: 0 0; will-change: transform; }
  .comic-panel {
    position: absolute; top: 0; width: 1080px; height: 1920px; overflow: hidden;
    background-color: #F1E8D2;
    background-image:
      linear-gradient(rgba(43,34,25,0.07) 1.5px, transparent 1.5px),
      linear-gradient(90deg, rgba(43,34,25,0.07) 1.5px, transparent 1.5px),
      radial-gradient(circle at 20% 25%, rgba(217,177,88,0.16), transparent 52%),
      radial-gradient(circle at 82% 76%, rgba(166,204,211,0.28), transparent 56%);
    background-size: 92px 92px, 92px 92px, 100% 100%, 100% 100%;
    border: 14px solid #2B2219; box-shadow: 24px 28px 0 rgba(43,34,25,0.42);
  }
  .comic-tag {
    position: absolute; left: 54px; top: 185px; padding: 14px 26px; z-index: 18;
    background: #F5E9C4; border: 4px solid #2B2219; box-shadow: 8px 8px 0 rgba(43,34,25,0.28);
    font-family: 'Fraunces', serif; font-size: 32px; font-weight: 800; color: #2B2219;
    font-variant-numeric: lining-nums; letter-spacing: 0.04em;
  }
  .comic-tag small { display: block; font-family: 'GeistMono', monospace; font-size: 18px; color: #C8463A; letter-spacing: 0.08em; }
  .comic-patch {
    position: absolute; background: #F5E9C4; border: 4px solid #2B2219;
    outline: 3px dashed #2B2219; outline-offset: -11px;
    padding: 16px 26px; font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 32px;
    color: #2B2219; text-align: center; letter-spacing: -0.01em;
    box-shadow: 34px 38px 0 rgba(43,34,25,0.26); will-change: transform, box-shadow, opacity;
  }
  .comic-patch.red { background: #E04A2F; color: #FBF7EE; outline-color: #FBF7EE; }
  .comic-patch.blue { background: #6E93D6; color: #FBF7EE; outline-color: #FBF7EE; }
  .comic-patch.brass { background: #F3B23A; color: #2B2219; outline-color: #2B2219; }
  .comic-caption {
    position: absolute; left: 56px; right: 56px; bottom: 256px; padding: 18px 24px; z-index: 18;
    background: #F5E9C4; border: 4.5px solid #2B2219; text-align: center;
    box-shadow: 8px 8px 0 rgba(43,34,25,0.28);
    font-family: 'Archivo', sans-serif; font-size: 30px; font-weight: 800; color: #2B2219;
  }
  .comic-shout {
    position: absolute; z-index: 18; padding: 16px 34px;
    background: #FBF7EE; border: 6px solid #2B2219; color: #C8463A;
    font-family: 'Archivo', sans-serif; font-size: 56px; font-weight: 900;
    letter-spacing: -0.02em; box-shadow: 10px 10px 0 #2B2219; transform-origin: center center; opacity: 0;
  }
  .comic-paper-grain {
    position: absolute; inset: 0; pointer-events: none; z-index: 20; opacity: 0.14;
    background-image:
      repeating-linear-gradient(0deg, rgba(43,34,25,0.18) 0 1px, transparent 1px 4px),
      repeating-linear-gradient(90deg, rgba(43,34,25,0.10) 0 1px, transparent 1px 7px);
  }
  .al-root { position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 22; overflow: hidden; background: #F2ECE0; }
  .al-cam { position: absolute; inset: 0; width: 1080px; height: 1920px; transform-origin: 540px 960px; will-change: transform; }
  .al-plaque {
    position: absolute; display: inline-flex; align-items: center; gap: 10px;
    background: #FBF7EE; border: 3.5px solid #1D2030; border-radius: 6px;
    padding: 7px 14px; box-shadow: 6px 6px 0 rgba(29,32,48,0.22);
    font-family: 'Archivo', sans-serif; font-size: 20px; font-weight: 900; color: #1D2030; letter-spacing: 0.02em; z-index: 8;
  }
  .al-num {
    width: 34px; height: 34px; border-radius: 50%; border: 3.5px solid #1D2030;
    background: #FBF7EE; color: #1D2030; display: inline-flex; align-items: center; justify-content: center;
    font-family: 'GeistMono', monospace; font-size: 19px; font-weight: 900;
  }
  .al-legend {
    position: absolute; left: 66px; right: 66px; top: 1585px; display: flex;
    justify-content: space-between; align-items: center; gap: 10px; z-index: 14;
  }
  .al-chip {
    display: inline-flex; align-items: center; gap: 8px; padding: 8px 14px;
    background: #FBF7EE; border: 3px solid #1D2030; border-radius: 5px;
    box-shadow: 5px 5px 0 rgba(29,32,48,0.18);
    font-family: 'GeistMono', monospace; font-size: 17px; font-weight: 900; color: #1D2030;
  }
  .al-dot { width: 14px; height: 14px; border-radius: 3px; border: 2px solid #1D2030; }
  /* ★ FIX #9: Solid bottom dock strip prevents STN 02/03 bar from overlapping hydraulic press during zoom pans! ★ */
  .al-dock {
    position: absolute; left: 0; right: 0; bottom: 0; height: 174px;
    background: #F2ECE0; border-top: 4px solid #1D2030; z-index: 22;
    display: flex; align-items: center; padding: 0 66px 26px;
    box-shadow: 0 -10px 28px rgba(29,32,48,0.10);
  }
  .al-ticket {
    display: inline-flex; align-items: stretch;
    background: #FBF7EE; border: 4px solid #1D2030; border-radius: 6px;
    box-shadow: 8px 8px 0 rgba(29,32,48,0.22); overflow: hidden;
  }
  .al-ticket-stub {
    background: #F3B23A; border-right: 3.5px solid #1D2030; padding: 12px 18px;
    font-family: 'GeistMono', monospace; font-size: 28px; font-weight: 900; color: #1D2030; display: flex; align-items: center;
  }
  .al-ticket-body {
    padding: 12px 24px; font-family: 'Archivo', sans-serif; font-size: 28px; font-weight: 900; color: #1D2030; display: flex; align-items: center;
  }
  .al-grain {
    position: absolute; inset: 0; pointer-events: none; z-index: 24; opacity: 0.08;
    background-image:
      repeating-linear-gradient(15deg, rgba(29,32,48,0.25) 0 1px, transparent 1px 5px),
      repeating-linear-gradient(-40deg, rgba(224,74,47,0.15) 0 1px, transparent 1px 11px);
  }
"""
html = must_replace(html, "</style>", extra_css + "\n</style>", "extra-css")

# ── V9 Retro 2-Panel Comic History Cartoon with FIX #1, FIX #4, FIX #6! ──
comic_html = """  <!-- ★★★ V10 (V9 BASELINE) #1: RETRO 2-PANEL COMIC HISTORY CARTOON (Fixes #1, #4, #6) ★★★ -->
  <div id="b11-comic" class="comic-table ov-hidden">
    <div id="comic-spread" class="comic-spread">
      <!-- PANEL 1: THE TRACKING MAP -->
      <div id="cp-1" class="comic-panel" style="left:0;">
        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;">
          <path d="M120 710 Q320 620 560 660 Q820 695 940 820 Q970 1020 820 1160 Q640 1245 360 1210 Q110 1165 95 940 Z" fill="#A6CCD3" opacity="0.52"/>
          <path d="M100 690 Q320 595 570 638 Q845 675 965 810 Q995 1035 838 1185 Q645 1275 348 1236 Q86 1188 70 940 Z" fill="none" stroke="#2B2219" stroke-width="2" opacity="0.22"/>
          <path d="M150 735 Q335 658 552 688 Q795 722 908 835 Q935 1005 798 1132 Q632 1212 372 1182 Q140 1142 128 940 Z" fill="#DFC9A4" stroke="#2B2219" stroke-width="3.5"/>
          <path id="cut-line" d="M220 790 L860 790 L860 1125 L220 1125 Z" fill="none" stroke="#C8463A" stroke-width="5.5" stroke-dasharray="16 12" stroke-dashoffset="0"/>
          <g transform="translate(905, 290)" opacity="0.82">
            <circle cx="0" cy="0" r="62" fill="#F5E9C4" stroke="#2B2219" stroke-width="3.5"/>
            <polygon points="0,-54 11,-11 54,0 11,11 0,54 -11,11 -54,0 -11,-11" fill="#2B2219"/>
            <polygon points="0,-54 11,-11 0,0" fill="#C8463A"/>
            <text x="0" y="-68" text-anchor="middle" font-family="Fraunces" font-weight="900" font-size="22" fill="#2B2219">N</text>
          </g>
          <text x="540" y="758" text-anchor="middle" font-family="Fraunces" font-weight="700" font-size="28" fill="#2B2219" letter-spacing="5">YOUR BROWSER TRAIL</text>
          <!-- FIX #6: Removed obscured Km Scale Bar behind merchant sleeve (eliminates stray black "0" artifact!) -->
        </svg>

        <div class="comic-tag"><small>PANEL 01 · ON SITE</small>Every Action Logged</div>
        <img id="cm-shoe" src="assets/gen/v9_comic_sneaker.png" alt="" style="position:absolute;left:50%;margin-left:-210px;top:410px;width:420px;filter:drop-shadow(18px 22px 0 rgba(43,34,25,0.28));z-index:6;"/>

        <div id="cp-p1" class="comic-patch blue" style="left:170px;top:820px;width:245px;opacity:0;transform:rotate(-5deg);">SEARCH</div>
        <div id="cp-p2" class="comic-patch brass" style="left:415px;top:848px;width:250px;opacity:0;transform:rotate(4deg);">CART</div>
        <div id="cp-p3" class="comic-patch blue" style="left:650px;top:822px;width:255px;opacity:0;transform:rotate(-3deg);">WISHLIST</div>
        <div id="cp-pixel" class="comic-patch red" style="left:245px;top:985px;width:590px;font-size:40px;opacity:0;transform:rotate(-2deg);z-index:11;">META PIXEL · TRACKED</div>

        <!-- FIX #6: Nudged merchant UP cleanly (top: 904px, width: 308px -> feet end at ~1536px, 44px clear above caption plaque!) -->
        <img id="cm-merch1" src="assets/gen/v9_comic_merchant.png" alt="" style="position:absolute;left:38px;top:904px;width:308px;filter:drop-shadow(14px 16px 0 rgba(43,34,25,0.34));z-index:12;transform-origin:50% 90%;"/>
        <div id="cm-snip" class="comic-shout" style="left:418px;top:1145px;transform:rotate(-7deg);">SNIP!</div>
        <div class="comic-caption">Store saves every tap · fires pixel tag</div>
      </div>

      <div style="position:absolute;left:1080px;top:0;width:80px;height:1920px;background:#F1E8D2;border-top:14px solid #2B2219;border-bottom:14px solid #2B2219;"></div>

      <!-- PANEL 2: AD AUCTION (FIX #1: Cash Burst BEHIND puppets & badges, ~30% smaller! FIX #4: Crisp non-contradictory copy!) -->
      <div id="cp-2" class="comic-panel" style="left:1160px;">
        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;z-index:2;">
          <path d="M0 1320 L1080 1320 L1080 1920 L0 1920 Z" fill="#DFC9A4" stroke="#2B2219" stroke-width="5"/>
          <g id="cp2-burst" opacity="0.22" stroke="#C8463A" stroke-width="6">
            <line x1="540" y1="920" x2="80" y2="380"/><line x1="540" y1="920" x2="540" y2="210"/><line x1="540" y1="920" x2="1000" y2="380"/>
            <line x1="540" y1="920" x2="40" y2="900"/><line x1="540" y1="920" x2="1040" y2="900"/><line x1="540" y1="920" x2="160" y2="1280"/><line x1="540" y1="920" x2="920" y2="1280"/>
          </g>
          <path d="M295 835 Q540 735 760 835" fill="none" stroke="#2B2219" stroke-width="5.5" stroke-dasharray="14 10"/>
          <path d="M760 1000 Q540 1105 295 1000" fill="none" stroke="#2E8D87" stroke-width="5.5" stroke-dasharray="14 10"/>
        </svg>

        <!-- ★ FIX #1: Cash Burst at z-index: 5 (BEHIND characters z:12 & BOTH badges z:15!) + ~30% smaller! ★ -->
        <img id="cm-cash" src="assets/gen/v9_comic_cash_burst.png" alt="" style="position:absolute;left:180px;top:605px;width:720px;opacity:0;z-index:5;pointer-events:none;filter:drop-shadow(10px 14px 0 rgba(43,34,25,0.20));"/>

        <div class="comic-tag"><small>PANEL 02 · AD AUCTION</small>Signal &amp; Ad Auction</div>

        <!-- Badges raised to z-index: 15 (100% readable above cash burst & visible in 2-panel desk pull-back!) -->
        <div id="cp2-sig" class="comic-patch blue" style="left:245px;top:495px;width:590px;font-size:32px;opacity:0;transform:rotate(-2deg);z-index:15;">DATA SIGNAL (FREE) →</div>
        <div id="cp2-pay" class="comic-patch brass" style="left:245px;top:1345px;width:590px;font-size:32px;opacity:0;transform:rotate(1.8deg);z-index:15;">AD BUDGET $$$ → META</div>

        <!-- Both puppets at z-index: 12 (cleanly IN FRONT of flying cash burst!) -->
        <img id="cm-merch2" src="assets/gen/v9_comic_merchant.png" alt="" style="position:absolute;left:28px;top:645px;width:330px;filter:drop-shadow(16px 18px 0 rgba(43,34,25,0.34));z-index:12;transform-origin:50% 90%;"/>
        <img id="cm-baron" src="assets/gen/v9_comic_baron.png" alt="" style="position:absolute;right:18px;top:615px;width:380px;filter:drop-shadow(-14px 18px 0 rgba(43,34,25,0.34));z-index:12;transform-origin:50% 90%;"/>

        <div id="cm-kaching" class="comic-shout" style="left:295px;top:352px;font-size:66px;transform:rotate(-5deg);color:#C8463A;background:#F5E9C4;z-index:18;">KA-CHING!</div>
        <!-- FIX #4: Crisp clarifying non-contradictory caption -->
        <div class="comic-caption">Ad Auction · Brands Pay Meta to Target You</div>
      </div>
    </div>

    <svg id="comic-speed" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;opacity:0;pointer-events:none;z-index:25;">
      <rect width="1080" height="1920" fill="#F1E8D2" opacity="0.22"/>
      <line x1="0" y1="300" x2="1080" y2="300" stroke="#2B2219" stroke-width="14"/>
      <line x1="0" y1="620" x2="1080" y2="620" stroke="#C8463A" stroke-width="20"/>
      <line x1="0" y1="960" x2="1080" y2="960" stroke="#2B2219" stroke-width="26"/>
      <line x1="0" y1="1280" x2="1080" y2="1280" stroke="#F3B23A" stroke-width="16"/>
      <line x1="0" y1="1580" x2="1080" y2="1580" stroke="#2B2219" stroke-width="14"/>
    </svg>
    <div class="comic-paper-grain"></div>
  </div>"""

html = must_replace_re(html,
    r'<!-- BEAT 11 BRANCHING STEM -->.*?<!-- BEAT 13 SPLIT #3 -->',
    comic_html + "\n\n  <!-- BEAT 13 SPLIT #3 -->",
    "replace-B11-B12-comic")

# ── V9 Cut-Away META AD FACTORY with FIX #9 (solid bottom docked STN 02/03 bar!) ──
factory_html = """  <!-- ★★★ V10 (V9 BASELINE) #2: ASSEMBLY-LINE META AD FACTORY (Fix #9: Docked bottom STN bar!) ★★★ -->
  <div id="b17-factory" class="al-root ov-hidden">
    <div id="al-cam" class="al-cam">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        <rect x="78" y="236" width="960" height="1336" rx="76" fill="#1D2030" opacity="0.14"/>
        <rect x="60" y="218" width="960" height="1336" rx="76" fill="#EE9F87" stroke="#1D2030" stroke-width="7"/>
        <rect x="98" y="264" width="884" height="1244" rx="48" fill="#24345A" stroke="#1D2030" stroke-width="6"/>
        <rect x="430" y="230" width="220" height="22" rx="11" fill="#1D2030"/>
        <line x1="360" y1="264" x2="360" y2="296" stroke="#F3B23A" stroke-width="4" stroke-dasharray="5 5"/>
        <line x1="720" y1="264" x2="720" y2="296" stroke="#F3B23A" stroke-width="4" stroke-dasharray="5 5"/>
        <g id="al-title-sign" transform="translate(540, 316)">
          <rect x="-204" y="-26" width="414" height="58" rx="8" fill="#1D2030" opacity="0.32"/>
          <rect x="-210" y="-32" width="420" height="58" rx="8" fill="#FBF7EE" stroke="#1D2030" stroke-width="4.5"/>
          <text x="0" y="7" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="27" fill="#1D2030" letter-spacing="2">META AD FACTORY</text>
        </g>
        <rect x="98" y="846" width="884" height="28" fill="#EE9F87" stroke="#1D2030" stroke-width="5"/>
        <g fill="#1D2030"><circle cx="145" cy="860" r="4"/><circle cx="265" cy="860" r="4"/><circle cx="385" cy="860" r="4"/><circle cx="540" cy="860" r="4"/><circle cx="695" cy="860" r="4"/><circle cx="815" cy="860" r="4"/><circle cx="935" cy="860" r="4"/></g>
        <rect x="140" y="388" width="380" height="420" rx="10" fill="#FBF7EE" stroke="#E04A2F" stroke-width="9"/>
        <rect x="140" y="768" width="380" height="40" fill="#E04A2F" stroke="#1D2030" stroke-width="3.5"/>
        <rect x="140" y="388" width="380" height="420" rx="10" fill="none" stroke="#1D2030" stroke-width="4"/>
        <rect x="560" y="388" width="380" height="420" rx="10" fill="#FBF7EE" stroke="#F3B23A" stroke-width="9"/>
        <rect x="560" y="768" width="380" height="40" fill="#F3B23A" stroke="#1D2030" stroke-width="3.5"/>
        <rect x="560" y="388" width="380" height="420" rx="10" fill="none" stroke="#1D2030" stroke-width="4"/>
        <rect x="140" y="920" width="380" height="475" rx="10" fill="#FBF7EE" stroke="#2E8D87" stroke-width="9"/>
        <rect x="140" y="1355" width="380" height="40" fill="#2E8D87" stroke="#1D2030" stroke-width="3.5"/>
        <rect x="140" y="920" width="380" height="475" rx="10" fill="none" stroke="#1D2030" stroke-width="4"/>
        <rect x="560" y="920" width="380" height="475" rx="10" fill="#24345A" stroke="#2563EB" stroke-width="9"/>
        <rect x="560" y="1355" width="380" height="40" fill="#2563EB" stroke="#1D2030" stroke-width="3.5"/>
        <rect x="560" y="920" width="380" height="475" rx="10" fill="none" stroke="#1D2030" stroke-width="4"/>
        <path d="M518 655 L562 655" stroke="#1D2030" stroke-width="32"/><path d="M518 655 L562 655" stroke="#E04A2F" stroke-width="22"/><path d="M518 648 L562 648" stroke="#FCA5A5" stroke-width="4.5"/><rect x="534" y="636" width="12" height="38" fill="#1D2030"/>
        <path d="M750 808 L750 890 L330 890 L330 924" fill="none" stroke="#1D2030" stroke-width="32" stroke-linejoin="round"/><path d="M750 808 L750 890 L330 890 L330 924" fill="none" stroke="#F3B23A" stroke-width="22" stroke-linejoin="round"/><path d="M744 808 L744 884 L324 884 L324 924" fill="none" stroke="#FDE68A" stroke-width="4" stroke-linejoin="round"/><rect x="525" y="871" width="14" height="38" fill="#1D2030"/>
        <path d="M518 1190 L562 1190" stroke="#1D2030" stroke-width="32"/><path d="M518 1190 L562 1190" stroke="#2E8D87" stroke-width="22"/><path d="M518 1183 L562 1183" stroke="#99F6E4" stroke-width="4.5"/><rect x="534" y="1171" width="12" height="38" fill="#1D2030"/>
        <path d="M750 1395 L750 1468" stroke="#1D2030" stroke-width="32"/><path d="M750 1395 L750 1468" stroke="#2563EB" stroke-width="22"/><path d="M744 1395 L744 1468" stroke="#93C5FD" stroke-width="4.5"/>
        <rect x="652" y="1442" width="196" height="44" rx="8" fill="#F3B23A" stroke="#1D2030" stroke-width="4"/>
        <text x="750" y="1471" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="18" fill="#1D2030">AD → YOUR FEED</text>
        <circle id="al-dot1" cx="520" cy="655" r="8" fill="#FDE047" stroke="#1D2030" stroke-width="2.5" opacity="0"/>
        <circle id="al-dot2" cx="750" cy="810" r="8" fill="#FFFFFF" stroke="#1D2030" stroke-width="2.5" opacity="0"/>
        <circle id="al-dot3" cx="520" cy="1190" r="8" fill="#6EE7B7" stroke="#1D2030" stroke-width="2.5" opacity="0"/>
        <circle id="al-dot4" cx="750" cy="1398" r="9" fill="#FDE047" stroke="#1D2030" stroke-width="2.5" opacity="0"/>
        <rect x="155" y="704" width="350" height="22" rx="11" fill="#1D2030"/>
        <circle cx="176" cy="715" r="6" fill="#F3B23A"/><circle cx="246" cy="715" r="6" fill="#F3B23A"/><circle cx="316" cy="715" r="6" fill="#F3B23A"/><circle cx="386" cy="715" r="6" fill="#F3B23A"/><circle cx="456" cy="715" r="6" fill="#F3B23A"/>
        <circle id="al-core-glow" cx="750" cy="1115" r="118" fill="#60A5FA" opacity="0.18"/>
      </svg>

      <img id="al-worker" src="assets/gen/v9_factory_worker.png" alt="" style="position:absolute;left:165px;top:526px;width:168px;z-index:7;transform-origin:50% 90%;"/>
      <img id="al-cargo" src="assets/gen/v9_comic_sneaker.png" alt="" style="position:absolute;left:316px;top:628px;width:158px;z-index:7;filter:drop-shadow(6px 6px 0 rgba(29,32,48,0.22));"/>
      <img id="al-sieve" src="assets/gen/v9_factory_sieve.png" alt="" style="position:absolute;left:596px;top:466px;width:308px;z-index:7;transform-origin:50% 50%;"/>
      <img id="al-press" src="assets/gen/v9_factory_press.png" alt="" style="position:absolute;left:200px;top:1005px;width:265px;z-index:7;transform-origin:50% 85%;"/>
      <div id="al-stamp-tag" style="position:absolute;left:212px;top:1202px;background:#E04A2F;color:#FBF7EE;border:3.5px solid #1D2030;padding:4px 14px;font-family:'GeistMono',monospace;font-size:18px;font-weight:900;opacity:0;transform:rotate(-8deg);z-index:9;">TRACKED!</div>
      <img id="al-brain" src="assets/gen/v9_factory_brain.png" alt="" style="position:absolute;left:584px;top:1022px;width:332px;z-index:7;transform-origin:50% 80%;"/>

      <div class="al-plaque" style="left:156px;top:366px;"><span id="fn-1" class="al-num">1</span>INTAKE · SHOPPING</div>
      <div class="al-plaque" style="left:576px;top:366px;"><span id="fn-2" class="al-num">2</span>SIEVE · SEARCH</div>
      <div class="al-plaque" style="left:156px;top:898px;"><span id="fn-3" class="al-num">3</span>PRESS · WEBSITES</div>
      <div class="al-plaque" style="left:576px;top:898px;"><span id="fn-4" class="al-num">4</span>CORE · META HQ</div>

      <div class="al-legend">
        <div class="al-chip"><span class="al-dot" style="background:#E04A2F;"></span>SHOP</div>
        <div class="al-chip"><span class="al-dot" style="background:#F3B23A;"></span>SEARCH</div>
        <div class="al-chip"><span class="al-dot" style="background:#2E8D87;"></span>SITES</div>
        <div class="al-chip"><span class="al-dot" style="background:#2563EB;"></span>META HQ</div>
      </div>
    </div>

    <!-- ★ FIX #9: Solid bottom-docked station bar (ZERO overlap with hydraulic press during zoom pans!) ★ -->
    <div class="al-dock">
      <div class="al-ticket">
        <div id="al-stub" class="al-ticket-stub">STN 01</div>
        <div id="al-ttext" class="al-ticket-body">Every app feeds the Meta HQ line</div>
      </div>
    </div>
    <div class="al-grain"></div>
  </div>"""

html = must_replace_re(html,
    r'<!-- BEAT 17 LANDLORD HQ -->.*?<!-- BEAT 18A \+ 18B -->',
    factory_html + "\n\n  <!-- BEAT 18A + 18B -->",
    "replace-B17-factory")

# ── JS Choreography: V9 baseline + Fix #1 cash burst scale + Fix #9 clean zoom framing! ──
new_b11_b12_js = """// ★★★ V10 (V9 BASELINE) #1: RETRO 2-PANEL COMIC (Fixes #1, #4, #6, Librosa 103.5 BPM!) ★★★
tl.fromTo("#b11-comic", {opacity:1, x:1080}, {x:0, duration:0.32, ease:"expo.out"}, 33.000);
tl.fromTo("#tr-sweep", {opacity:0.92, x:1160}, {opacity:0, x:-180, duration:0.34, ease:"expo.out", immediateRender:false}, 33.000);
tl.set("#comic-spread", {scale:1.0, x:0, y:0}, 33.000);

tl.fromTo("#cm-merch1", {y:48, rotation:-5}, {y:-20, rotation:4, duration:0.11, ease:"steps(2)"}, 33.228);
tl.to("#cm-merch1", {y:0, rotation:0, duration:0.12, ease:"back.out(2.0)"}, 33.340);
tl.to("#cm-merch1", {x:42, y:-16, rotation:3, duration:0.10, ease:"steps(2)"}, 33.773);
tl.to("#cm-merch1", {y:0, rotation:0, duration:0.11, ease:"power2.out"}, 33.875);
tl.to("#cm-shoe", {rotation:-4, scale:1.04, duration:0.14, yoyo:true, repeat:3, ease:"steps(2)"}, 33.773);
tl.to("#cut-line", {strokeDashoffset:-160, duration:2.4, ease:"none"}, 33.773);

tl.fromTo("#cp-p1", {opacity:0, scale:1.22, y:-44}, {opacity:1, scale:1, y:0, boxShadow:"4px 5px 0 rgba(43,34,25,0.34)", duration:0.20, ease:"back.out(1.8)"}, 34.319);
tl.fromTo("#cp-p2", {opacity:0, scale:1.22, y:-44}, {opacity:1, scale:1, y:0, boxShadow:"4px 5px 0 rgba(43,34,25,0.34)", duration:0.20, ease:"back.out(1.8)"}, 35.027);
tl.fromTo("#cp-p3", {opacity:0, scale:1.22, y:-44}, {opacity:1, scale:1, y:0, boxShadow:"4px 5px 0 rgba(43,34,25,0.34)", duration:0.20, ease:"back.out(1.8)"}, 35.747);
tl.fromTo("#cp-pixel", {opacity:0, scale:1.35, y:-60}, {opacity:1, scale:1, y:0, boxShadow:"5px 6px 0 rgba(43,34,25,0.38)", duration:0.22, ease:"back.out(2.0)"}, 36.455);
tl.fromTo("#cm-snip", {opacity:0, scale:0.55}, {opacity:1, scale:1.08, duration:0.16, ease:"back.out(2.2)"}, 36.460);
tl.to("#comic-spread", {x:-16, y:10, duration:0.05}, 36.460);
tl.to("#comic-spread", {x:14, y:-8, duration:0.05}, 36.510);
tl.to("#comic-spread", {x:0, y:0, duration:0.12}, 36.560);

tl.fromTo("#comic-speed", {opacity:0}, {opacity:0.88, duration:0.08, yoyo:true, repeat:1}, 37.800);
tl.to("#comic-spread", {x:-1160, duration:0.30, ease:"expo.inOut"}, 37.849);

tl.fromTo("#cm-merch2", {y:40, rotation:-4}, {y:0, rotation:2, duration:0.18, ease:"steps(2)"}, 38.200);
tl.fromTo("#cm-baron", {y:48, rotation:4}, {y:0, rotation:-2, duration:0.18, ease:"steps(2)"}, 38.300);
tl.fromTo("#cp2-sig", {opacity:0, scale:1.25, y:-48}, {opacity:1, scale:1, y:0, boxShadow:"4px 5px 0 rgba(43,34,25,0.34)", duration:0.20, ease:"back.out(1.8)"}, 38.522);
tl.fromTo("#cp2-pay", {opacity:0, scale:1.25, y:48}, {opacity:1, scale:1, y:0, boxShadow:"4px 5px 0 rgba(43,34,25,0.34)", duration:0.20, ease:"back.out(1.8)"}, 39.869);

// ★ FIX #1: Cash Burst radiates BEHIND characters & badges (~30% smaller, readable at 41.2s & 42.2s!)
tl.fromTo("#cm-cash", {opacity:0, scale:0.22, rotation:-12}, {opacity:0.94, scale:0.88, rotation:4, duration:0.38, ease:"expo.out"}, 40.530);
tl.to("#cm-cash", {scale:0.98, rotation:9, y:10, duration:1.15, ease:"power1.out"}, 40.920);
tl.fromTo("#cm-kaching", {opacity:0, scale:0.45}, {opacity:1, scale:1.06, duration:0.20, ease:"back.out(2.4)"}, 40.540);
tl.to("#cm-merch2, #cm-baron", {y:-24, duration:0.14, yoyo:true, repeat:3, ease:"steps(2)"}, 40.550);
tl.to("#comic-spread", {x:-1176, y:-12, duration:0.05}, 40.530);
tl.to("#comic-spread", {x:-1144, y:14, duration:0.05}, 40.580);
tl.to("#comic-spread", {x:-1160, y:0, duration:0.18, ease:"expo.out"}, 40.630);

tl.to("#comic-spread", {scale:0.455, x:30, y:520, duration:0.48, ease:"expo.inOut"}, 41.831);
tl.set("#b11-comic", {opacity:0}, 43.180);
"""
html = must_replace_re(html,
    r'// ★ TRANSITION 8 -> B11 Stem: Skewed Editorial Wipe In! ★.*?tl\.set\("#b12-sell", \{opacity:0, clipPath:"none"\}, [0-9.]+\);',
    new_b11_b12_js,
    "replace-B11-B12-js")

# Align Beat 14 War Room camera moves & decoy swaps to exact Librosa beats (preserved from V9!)
html = must_replace(html, '47.80);   // Whip-Pan LEFT -> Agent A', '47.949);  // Beat 47.949 Whip-Pan LEFT -> Agent A', "b14-panA")
html = must_replace(html, '49.15); // Whip-Pan RIGHT -> Agent B', '49.110);  // Beat 49.110 Whip-Pan RIGHT -> Agent B', "b14-panB")
html = must_replace(html, '50.45);    // Tilt DOWN -> Holo-Table Roulette', '50.805);  // Beat 50.805 Tilt DOWN -> Holo-Table Roulette', "b14-tilt")
html = must_replace(html, '51.650); // ★ Crash Pull-Back 98.4% Lock!', '51.920);  // Beat 51.920 ★ Crash Pull-Back 98.4% Lock!', "b14-lock")
html = must_replace(html, '49.40);', '49.679);', "b14-g1")
html = must_replace(html, '49.95);', '50.236);', "b14-r1")
html = must_replace(html, '50.42);', '50.805);', "b14-g2")
html = must_replace(html, '50.90);', '51.363);', "b14-r2")
html = html.replace("51.650);", "51.920);").replace("51.730);", "52.000);").replace("52.010);", "52.280);")

# V9 Cut-Away META AD FACTORY JS (with cleaner room framing above solid bottom dock!)
new_b17_js = """// ★★★ V10 (V9 BASELINE) #2: ASSEMBLY-LINE META AD FACTORY (Fix #9: Docked bar clears hydraulic press!) ★★★
tl.fromTo("#b17-factory", {opacity:1, clipPath:"inset(0% 50% 0% 50%)"}, {clipPath:"inset(0% 0% 0% 0%)", duration:0.28, ease:"expo.out"}, 62.868);
tl.fromTo("#al-cam", {scale:1.58, x:240, y:340}, {scale:1.54, x:212, y:335, duration:0.46, ease:"power2.out"}, 62.868);
tl.to("#al-cam", {scale:1.56, x:-226, y:340, duration:0.30, ease:"expo.inOut"}, 63.425);
tl.to("#al-cam", {scale:1.56, x:226, y:-105, duration:0.34, ease:"expo.inOut"}, 64.017);
tl.to("#al-cam", {scale:1.60, x:-222, y:-105, duration:0.34, ease:"expo.inOut"}, 65.144);
tl.to("#al-cam", {scale:0.98, x:0, y:-22, duration:0.56, ease:"expo.out"}, 65.747);
tl.fromTo("#al-cam", {scale:0.98}, {scale:1.015, duration:0.12, yoyo:true, repeat:1, ease:"power2.out", immediateRender:false}, 66.397);

tl.to("#fn-1", {backgroundColor:"#F3B23A", scale:1.18, duration:0.18, ease:"back.out(2.0)"}, 62.880);
tl.to("#fn-1", {scale:1.0, duration:0.12}, 63.060);
tl.fromTo("#al-worker", {rotation:-4}, {rotation:8, duration:0.18, yoyo:true, repeat:3, ease:"power2.inOut"}, 62.900);
tl.fromTo("#al-cargo", {x:-36}, {x:26, duration:0.62, ease:"power1.inOut"}, 62.880);
tl.fromTo("#al-dot1", {opacity:0, attr:{cx:520}}, {opacity:1, attr:{cx:560}, duration:0.26, ease:"none"}, 63.260);
tl.to("#al-dot1", {opacity:0, duration:0.06}, 63.520);

tl.set("#al-stub", {textContent:"STN 02"}, 63.425);
tl.set("#al-ttext", {textContent:"Search queries sorted & tagged"}, 63.425);
tl.to("#fn-2", {backgroundColor:"#F3B23A", scale:1.18, duration:0.18, ease:"back.out(2.0)"}, 63.425);
tl.to("#fn-2", {scale:1.0, duration:0.12}, 63.605);
tl.fromTo("#al-sieve", {x:-8, y:0}, {x:8, y:-5, duration:0.08, yoyo:true, repeat:9, ease:"none"}, 63.425);
tl.fromTo("#al-dot2", {opacity:0, attr:{cx:750, cy:810}}, {opacity:1, attr:{cx:750, cy:890}, duration:0.18, ease:"none"}, 63.700);
tl.to("#al-dot2", {attr:{cx:330, cy:890}, duration:0.22, ease:"none"}, 63.880);
tl.to("#al-dot2", {attr:{cx:330, cy:922}, opacity:0, duration:0.10}, 64.100);

tl.set("#al-stub", {textContent:"STN 03"}, 64.017);
tl.set("#al-ttext", {textContent:"Pixel press stamps every site visit"}, 64.017);
tl.to("#fn-3", {backgroundColor:"#F3B23A", scale:1.18, duration:0.18, ease:"back.out(2.0)"}, 64.017);
tl.to("#fn-3", {scale:1.0, duration:0.12}, 64.197);
tl.fromTo("#al-press", {scaleY:1.00}, {scaleY:0.90, duration:0.09, yoyo:true, repeat:3, ease:"power3.inOut"}, 64.017);
tl.fromTo("#al-stamp-tag", {opacity:0, scale:1.6}, {opacity:1, scale:1.0, duration:0.18, ease:"back.out(2.2)"}, 64.100);
tl.fromTo("#al-dot3", {opacity:0, attr:{cx:520}}, {opacity:1, attr:{cx:560}, duration:0.28, ease:"none"}, 64.780);
tl.to("#al-dot3", {opacity:0, duration:0.06}, 65.060);

tl.set("#al-stub", {textContent:"STN 04"}, 65.144);
tl.set("#al-ttext", {textContent:"All signals feed the Meta HQ brain"}, 65.144);
tl.to("#fn-4", {backgroundColor:"#F3B23A", scale:1.22, duration:0.18, ease:"back.out(2.0)"}, 65.144);
tl.to("#fn-4", {scale:1.0, duration:0.12}, 65.324);
tl.fromTo("#al-brain", {scale:1.00}, {scale:1.07, duration:0.22, yoyo:true, repeat:3, ease:"power2.out"}, 65.144);
tl.to("#al-core-glow", {opacity:0.55, attr:{r:148}, duration:0.28, yoyo:true, repeat:3, ease:"sine.inOut"}, 65.144);
tl.fromTo("#al-dot4", {opacity:0, attr:{cy:1395}}, {opacity:1, attr:{cy:1448}, duration:0.24, ease:"none"}, 65.500);
tl.set("#al-stub", {textContent:"LIVE"}, 65.747);
tl.set("#al-ttext", {textContent:"One connected ad prediction factory"}, 65.747);
tl.fromTo("#al-title-sign", {rotation:-3}, {rotation:2, duration:0.35, yoyo:true, repeat:2, ease:"sine.inOut", transformOrigin:"50% 0%"}, 65.747);

tl.set("#tr-curt-l, #tr-curt-r", {opacity:1, x:0}, 66.958);
tl.set("#b17-factory", {opacity:0, clipPath:"none"}, 66.998);
tl.to("#tr-curt-l", {x:-620, duration:0.38, ease:"power3.inOut"}, 66.978);
tl.to("#tr-curt-r", {x:620, duration:0.38, ease:"power3.inOut"}, 66.978);
tl.set("#tr-curt-l, #tr-curt-r", {opacity:0, x:0}, 67.378);
"""
html = must_replace_re(html,
    r'// ★ TRANSITION 14 -> B17 Landlord HQ: Dual Gate Zoom-Open Reveal! ★.*?tl\.set\("#tr-curt-l, #tr-curt-r", \{opacity:0, x:0\}, [0-9.]+\);',
    new_b17_js,
    "replace-B17-js")

beat_js_lines = ["\n// ★★★ V10 LIBROSA AUDIO-REACTIVE BEAT & KICK PULSES (103.531 BPM) ★★★"]
for bt, sel in [(0.58, "#bh-1"), (1.138, "#bh-2"), (2.287, "#bh-3"), (3.460, "#bh-4"), (4.632, "#bh-5")]:
    beat_js_lines.append(f'tl.to("{sel}", {{scale:1.055, duration:0.08, yoyo:true, repeat:1, ease:"power2.out"}}, {bt:.3f});')
for bt in [b for b in BEATS if 9.0 <= b <= 11.8]:
    fi = min(len(PERC)-1, int(round(bt * 30)))
    beat_js_lines.append(f'tl.to("#b5-tile", {{scale:{1.0 + 0.045*max(0.35, PERC[fi]):.3f}, duration:0.08, yoyo:true, repeat:1, ease:"power2.out"}}, {bt:.3f});')
for bt in [b for b in BEATS if 21.0 <= b <= 24.9]:
    fi = min(len(KICK)-1, int(round(bt * 30)))
    if KICK[fi] > 0.35:
        beat_js_lines.append(f'tl.to("#b8-sat", {{attr:{{r:{round(14 + 7*KICK[fi], 1)}}}, duration:0.08, yoyo:true, repeat:1}}, {bt:.3f});')
for bt in [b for b in BEATS if 46.8 <= b <= 53.5]:
    fi = min(len(KICK)-1, int(round(bt * 30)))
    if KICK[fi] >= 0.45:
        beat_js_lines.append(f'tl.to("#holo-cw", {{scale:{1.0 + 0.06*KICK[fi]:.3f}, transformOrigin:"50% 50%", duration:0.09, yoyo:true, repeat:1, ease:"power2.out"}}, {bt:.3f});')
beat_js_lines.append('tl.to("#b18-card", {scale:1.022, duration:0.10, yoyo:true, repeat:1, ease:"power2.out"}, 78.147);')
html = must_replace(html, "</script>", "\n".join(beat_js_lines) + "\n</script>", "librosa-pulses")

out_path = os.path.join(PROJ, "index.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html)
print(f"WROTE V10 {out_path} ({len(html):,} bytes, V9 baseline + all 10 QA fixes!)")
