"""
V11 MASTER BUILDER — narain_karti Reel 11 (Default Subtitles + Huge Artistic Behind-Head Fonts
+ Zoom-In Cuts & Rack-Focus Blur + Restored Merchant/Crate/Baron/Cash Story + Lemo-Opuscar
Halftone Dossier AI Workers & Neural Net + Word-Synced 3-Factory Assembly-Line Diagram!)

Unified Signature Palette across ALL scenes:
  #0F172A (Deep Slate Navy) · #F4EFE6 (Warm Editorial Paper) · #2563EB (Electric Cobalt)
  #E0A23A (Signal Gold/Amber) · #E04A2F (Alert Vermilion)
"""
import json, math, os, re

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

# ── 0. V11 Metadata & Audio Mix ──
html = must_replace(html, "narain_karti — Reel 08 FINAL (Massive Cinema Transitions + 3D AI War Room + Tharun Depth)",
                    "narain_karti — Reel 11 V11 MASTER (Lemo-Opuscar Halftone Dossier + Story Sync + Artistic Depth)", "title")
html = must_replace(html, 'data-composition-id="reel-v8"', 'data-composition-id="reel-v11"', "comp-id")
html = must_replace(html, 'window.__timelines["reel-v8"]', 'window.__timelines["reel-v11"]', "timeline-id")
html = must_replace(html, 'id="v8-mix" src="assets/audio/mix_v8_with_bgm.wav"',
                    'id="v11-mix" src="assets/audio/mix_v11_with_bgm.wav"', "audio-src")

# ── 1. RESTORE DEFAULT SUBTITLES, HIDE #b1-hook & REMOVE #b7-hud ("Mic OFF | Digital Data ON")! ──
html = must_replace(html, 'tl.to("#b1-hook", {opacity:0, y:-12, duration:0.14, ease:"power2.in"}, 1.44);',
                    'tl.set("#b1-hook", {opacity:0, visibility:"hidden"}, 0.00);', "hide-b1-hook")
html = must_replace(html, '<div id="b1-hook" style="position:absolute;left:70px;right:140px;top:1145px;text-align:center;z-index:30;" data-layout-allow-overlap>',
                    '<div id="b1-hook" style="position:absolute;left:70px;right:140px;top:1145px;text-align:center;z-index:30;opacity:0;visibility:hidden;display:none;" data-layout-allow-overlap>', "disable-b1-hook-dom")
html = must_replace(html,
    '  <div id="b7-hud" class="ui-card ov-hidden" style="left:50%;margin-left:-345px;top:1090px;width:690px;padding:16px 34px;z-index:30;display:flex;align-items:center;justify-content:space-between;border-radius:99px;" data-layout-allow-overlap>',
    '  <div id="b7-hud" class="ui-card ov-hidden" style="display:none;visibility:hidden;opacity:0;left:50%;margin-left:-345px;top:1090px;width:690px;padding:16px 34px;z-index:30;" data-layout-allow-overlap>',
    "remove-b7-hud-dom")
html = re.sub(r'// Beat 7\r?\ntl\.fromTo\("#b7-hud".*?tl\.to\("#b7-hud".*?\);\r?\n', '// Beat 7 HUD removed per user request!\n', html, flags=re.S)

# ── 2. ONE UNIFIED FORMAL BOLD MODERN FONT (Archivo 900) BEHIND HEAD — HUGE, CLEAR & MOSTLY VISIBLE! ──
old_bh_css = """  .bh-card { position: absolute; left: 0; right: 0; top: 14px; text-align: center; opacity: 0; transform-style: preserve-3d; }
  .bh-kicker { font-family: 'Geist', sans-serif; font-weight: 500; font-size: 62px; line-height: 1.02; color: #FFFFFF; letter-spacing: -0.025em; text-shadow: 0 4px 16px rgba(0,0,0,0.42); margin-bottom: -6px; }
  .bh-hero {
    font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 204px; line-height: 0.90;
    letter-spacing: -0.045em; color: #FFFFFF; text-transform: uppercase;
    display: inline-block; transform: scaleX(0.84) scaleY(1.18); transform-origin: 50% 0%;
    text-shadow: 0 10px 30px rgba(0,0,0,0.46), 0 2px 6px rgba(0,0,0,0.28);
  }"""
new_bh_css = """  .bh-card { position: absolute; left: 0; right: 0; top: 148px; text-align: center; opacity: 0; transform-style: preserve-3d; pointer-events: none; }
  .bh-art {
    display: inline-block; font-family: 'Archivo', sans-serif; font-weight: 900; text-transform: uppercase;
    line-height: 0.88; letter-spacing: -0.02em; color: #FFFFFF; white-space: nowrap;
    transform: scaleY(1.14); transform-origin: 50% 50%; will-change: transform, filter, opacity;
    text-shadow: 0 10px 28px rgba(15,23,42,0.78), 6px 6px 0 rgba(37,99,235,0.68);
  }
  .bh-listen { position: relative; }
  .bh-listen::after {
    content: ""; position: absolute; left: -14px; right: -14px; top: 50%; height: 18px; margin-top: -9px;
    background: #E04A2F; border: 4px solid #0F172A; transform: rotate(-4deg); border-radius: 6px;
  }"""
html = must_replace(html, old_bh_css, new_bh_css, "bh-css-unified-modern")

old_bh_block = """      <div id="bh-1" class="bh-card" style="top:14px;"><div class="bh-kicker">ever</div><div class="bh-hero" style="font-size:210px;">TALKED</div></div>
      <div id="bh-2" class="bh-card" style="top:14px;"><div class="bh-kicker">buying a</div><div class="bh-hero" style="font-size:200px;">PRODUCT</div></div>
      <div id="bh-3" class="bh-card" style="top:16px;"><div class="bh-kicker">that one</div><div class="bh-hero" style="font-size:224px;">ITEM</div></div>
      <div id="bh-4" class="bh-card" style="top:12px;"><div class="bh-kicker">shared to</div><div class="bh-hero" style="font-size:226px;">FRIEND</div></div>
      <div id="bh-5" class="bh-card" style="top:16px;"><div class="bh-kicker">and now</div><div class="bh-hero" style="font-size:184px;">SUDDENLY</div></div>
      <div id="bh-6" class="bh-card" style="top:14px;"><div class="bh-kicker">the real</div><div class="bh-hero" style="font-size:222px;">REASON</div></div>
      <div id="bh-7" class="bh-card" style="top:20px;"><div class="bh-kicker">it's not</div><div class="bh-hero bh-strike" style="font-size:168px;">LISTENING</div></div>
      <div id="bh-8" class="bh-card" style="top:20px;"><div class="bh-kicker">even more</div><div class="bh-hero" style="font-size:146px;">INTERESTING</div></div>"""
new_bh_block = """      <div id="bh-1" class="bh-card" style="top:124px;"><span class="bh-art" style="font-size:182px;">TALKED</span></div>
      <div id="bh-2" class="bh-card" style="top:128px;"><span class="bh-art" style="font-size:166px;">PRODUCT</span></div>
      <div id="bh-3" class="bh-card" style="top:124px;"><span class="bh-art" style="font-size:188px;">FRIEND</span></div>
      <div id="bh-4" class="bh-card" style="top:132px;"><span class="bh-art" style="font-size:154px;">SUDDENLY</span></div>
      <div id="bh-5" class="bh-card" style="top:124px;"><span class="bh-art" style="font-size:180px;">REASON</span></div>
      <div id="bh-6" class="bh-card" style="top:124px;"><span class="bh-art bh-listen" style="font-size:188px;">LISTEN</span></div>
      <div id="bh-7" class="bh-card" style="top:138px;"><span class="bh-art" style="font-size:132px;">INTERESTING</span></div>
      <div id="bh-8" class="bh-card" style="opacity:0;display:none;"></div>"""
html = must_replace(html, old_bh_block, new_bh_block, "bh-cards-unified-modern")

# Widen caption word gap slightly so "particular product" never touches!
html = must_replace(html, "  .cw { display: inline-block; margin: 0 5px;", "  .cw { display: inline-block; margin: 0 10px;", "cw-gap")
# Remove blur/dim haze on Split #2 + darken Split captions cleanly (#0F172A bold!)
html = must_replace(html,
    "  .cap-split .cw-sm { font-size: 32px; font-weight: 600; color: #334155; }\n  .cap-split .cw-big { font-size: 52px; font-weight: 900; color: #0F172A; }",
    "  .cap-split .cw-sm { font-size: 34px; font-weight: 800; color: #0F172A; }\n  .cap-split .cw-big { font-size: 54px; font-weight: 900; color: #0F172A; }",
    "cap-split-contrast")
split_cg_nums = set(re.findall(r'class="cap-group cap-split" id="cg-(\d+)"', html))
html = "\n".join(
    ln.replace('{opacity:0.84, scale:0.92, filter:"blur(2.5px)"}', '{opacity:1, scale:0.94, filter:"none"}')
      .replace('{opacity:1, scale:1.07, filter:"blur(0px)"', '{opacity:1, scale:1.06, filter:"none"')
    if (re.search(r'"#w-(\d+)-(\d+)"', ln) and re.search(r'"#w-(\d+)-(\d+)"', ln).group(1) in split_cg_nums and 'filter:"blur(2.5px)"' in ln)
    else ln
    for ln in html.splitlines()
)

# Clean split panel edge transitions (NO hanging dark shadow band, NO black phone flash!)
html = must_replace(html,
    "border-bottom: 4px solid var(--blue); box-shadow: 0 18px 48px rgba(0,0,0,0.34);",
    "border-bottom: 5px solid var(--blue); box-shadow: none;",
    "split-light-no-shadow")
for sp_id in ["#b4-split1", "#b10-split", "#b13-split", "#b16-split"]:
    html = re.sub(
        rf'tl\.fromTo\("{sp_id}", \{{opacity:1, y:-830\}}, \{{opacity:1, y:0, duration:([0-9.]+), ease:"expo\.out"\}}',
        rf'tl.fromTo("{sp_id}", {{opacity:1, y:-830}}, {{opacity:1, y:0, duration:\1, ease:"expo.out", immediateRender:false}}',
        html
    )
html = must_replace(html, 'id="vid-ig1" class="clip" src="assets/video/insta_feed_v4_blurred.mp4" muted playsinline data-start="5.440" data-duration="3.440"',
                    'id="vid-ig1" class="clip" src="assets/video/insta_feed_v4_blurred.mp4" muted playsinline data-start="5.440" data-duration="3.580"', "extend-vid-ig1")
html = must_replace(html, 'id="vid-ig2" class="clip" src="assets/video/insta_why_story.mp4" muted playsinline data-start="42.800" data-duration="3.660"',
                    'id="vid-ig2" class="clip" src="assets/video/insta_why_story.mp4" muted playsinline data-start="42.800" data-duration="3.840"', "extend-vid-ig2")

# Crisp status HUD divider
html = must_replace(html,
    ".hud-sep { display: inline-block; width: 2.5px; height: 28px; background: #CBD5E1; border-radius: 2px; }",
    ".hud-sep { display: inline-block; width: 3.5px; height: 34px; background: #CBD5E1; border-radius: 2px; flex-shrink: 0; }",
    "hud-sep-contrast")

# Subtle rack-focus edge blur vignette overlay (pops subtly during behind-head zoom cuts!)
blur_vig_html = '<div id="rack-vignette" style="position:absolute;inset:0;z-index:19;pointer-events:none;opacity:0;box-shadow:inset 0 0 180px 44px rgba(15,23,42,0.72);backdrop-filter:blur(0px);"></div>'
html = must_replace(html, '<div id="captions-layer"', blur_vig_html + '\n  <div id="captions-layer"', "rack-vig")

# ── 3. UNIFIED V11 CSS (Comic History + Halftone Dossier Night File + Assembly-Line Diagram) ──
extra_css = """
  @font-face { font-family: 'Fraunces'; src: url('assets/fonts/Fraunces.ttf') format('truetype'); font-weight: 100 900; }
  /* ── BLUEPRINT CYANOTYPE VAULT (Beat 8: "Something Else -> Digital Behavior!") ── */
  .bp-root {
    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 21; overflow: hidden;
    perspective: 1400px;
    background-color: #0F172A;
    background-image:
      linear-gradient(rgba(147,197,253,0.16) 1.5px, transparent 1.5px),
      linear-gradient(90deg, rgba(147,197,253,0.16) 1.5px, transparent 1.5px),
      linear-gradient(rgba(147,197,253,0.06) 1px, transparent 1px),
      linear-gradient(90deg, rgba(147,197,253,0.06) 1px, transparent 1px),
      radial-gradient(ellipse at 50% 48%, rgba(37,99,235,0.42) 0%, rgba(15,23,42,0.0) 68%);
    background-size: 96px 96px, 96px 96px, 24px 24px, 24px 24px, 100% 100%;
  }
  .bp-cam {
    position: absolute; inset: 0; width: 1080px; height: 1920px; transform-origin: 540px 960px;
    transform-style: preserve-3d; will-change: transform;
  }
  .bp-sheet-border {
    position: absolute; inset: 36px; border: 4px solid #F4EFE6; pointer-events: none;
    outline: 2px solid rgba(147,197,253,0.65); outline-offset: -14px;
  }
  .bp-ex-card {
    position: absolute; width: 356px; padding: 18px 22px; background: #F4EFE6;
    border: 4.5px solid #0F172A; border-radius: 10px; box-shadow: 9px 9px 0 #2563EB;
    opacity: 0; z-index: 12;
  }
  .bp-ex-num { font-family: 'GeistMono', monospace; font-size: 16px; font-weight: 900; color: #E04A2F; letter-spacing: 0.08em; }
  .bp-ex-lbl { font-family: 'Archivo', sans-serif; font-size: 32px; font-weight: 900; color: #0F172A; line-height: 1.05; margin-top: 2px; }
  .bp-vault-door {
    position: absolute; top: 752px; width: 342px; height: 416px; z-index: 14;
    background: #1E293B; border: 5px solid #F4EFE6;
    background-image: repeating-linear-gradient(-45deg, rgba(147,197,253,0.08) 0 12px, transparent 12px 24px);
    display: flex; align-items: center; justify-content: center;
  }
  .bp-stamp {
    position: absolute; left: 50%; margin-left: -250px; top: 1455px; width: 500px; z-index: 20;
    padding: 14px 20px; text-align: center; background: #E0A23A; border: 5px solid #0F172A;
    box-shadow: 10px 10px 0 #2563EB; font-family: 'Archivo', sans-serif; font-weight: 900;
    font-size: 38px; color: #0F172A; letter-spacing: 0.02em; opacity: 0;
  }
  /* ── COMIC HISTORY CARTOON (Beats 11-12: Merchant -> Crate -> Baron -> FULL-SCREEN Money Splash!) ── */
  .comic-table {
    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 22; overflow: hidden;
    background:
      repeating-linear-gradient(11deg, rgba(15,23,42,0.08) 0 2px, transparent 2px 14px),
      radial-gradient(ellipse at 50% 45%, #334155 0%, #0F172A 100%);
  }
  .comic-spread { position: absolute; left: 0; top: 0; width: 2240px; height: 1920px; transform-origin: 0 0; will-change: transform; }
  .comic-panel {
    position: absolute; top: 0; width: 1080px; height: 1920px; overflow: hidden;
    background-color: #F4EFE6;
    background-image:
      linear-gradient(rgba(15,23,42,0.065) 1.5px, transparent 1.5px),
      linear-gradient(90deg, rgba(15,23,42,0.065) 1.5px, transparent 1.5px),
      radial-gradient(circle at 22% 24%, rgba(224,162,58,0.16), transparent 52%),
      radial-gradient(circle at 82% 76%, rgba(37,99,235,0.14), transparent 56%);
    background-size: 88px 88px, 88px 88px, 100% 100%, 100% 100%;
    border: 14px solid #0F172A; box-shadow: 24px 28px 0 rgba(15,23,42,0.46);
  }
  .comic-tag {
    position: absolute; left: 54px; top: 184px; padding: 14px 26px; z-index: 18;
    background: #F4EFE6; border: 4.5px solid #0F172A; box-shadow: 8px 8px 0 #2563EB;
    font-family: 'Fraunces', serif; font-size: 32px; font-weight: 800; color: #0F172A;
    font-variant-numeric: lining-nums; letter-spacing: 0.02em;
  }
  .comic-tag small { display: block; font-family: 'GeistMono', monospace; font-size: 18px; color: #E04A2F; letter-spacing: 0.08em; }
  .comic-patch {
    position: absolute; background: #F4EFE6; border: 4.5px solid #0F172A;
    outline: 3px dashed #0F172A; outline-offset: -11px;
    padding: 14px 24px; font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 30px;
    color: #0F172A; text-align: center; letter-spacing: -0.01em;
    box-shadow: 14px 16px 0 rgba(15,23,42,0.28); will-change: transform, opacity;
  }
  .comic-patch.red { background: #E04A2F; color: #F4EFE6; outline-color: #F4EFE6; }
  .comic-patch.blue { background: #2563EB; color: #F4EFE6; outline-color: #F4EFE6; }
  .comic-patch.gold { background: #E0A23A; color: #0F172A; outline-color: #0F172A; }
  .comic-caption {
    position: absolute; left: 56px; right: 56px; bottom: 256px; padding: 18px 24px; z-index: 18;
    background: #0F172A; border: 4.5px solid #0F172A; text-align: center;
    box-shadow: 10px 10px 0 #E0A23A;
    font-family: 'Archivo', sans-serif; font-size: 30px; font-weight: 800; color: #F4EFE6;
  }
  .comic-shout {
    position: absolute; z-index: 18; padding: 14px 32px;
    background: #F4EFE6; border: 6px solid #0F172A; color: #E04A2F;
    font-family: 'Archivo', sans-serif; font-size: 56px; font-weight: 900;
    letter-spacing: -0.02em; box-shadow: 10px 10px 0 #0F172A; transform-origin: center center; opacity: 0;
  }
  .comic-paper-grain {
    position: absolute; inset: 0; pointer-events: none; z-index: 20; opacity: 0.11;
    background-image:
      repeating-linear-gradient(0deg, rgba(15,23,42,0.22) 0 1px, transparent 1px 4px),
      repeating-linear-gradient(90deg, rgba(15,23,42,0.12) 0 1px, transparent 1px 7px);
  }
  .crate-box {
    position: absolute; width: 138px; height: 96px; z-index: 16; opacity: 0;
    background: #E0A23A; border: 5px solid #0F172A; border-radius: 10px;
    box-shadow: 8px 8px 0 rgba(15,23,42,0.34); display: flex; flex-direction: column;
    align-items: center; justify-content: center; transform-origin: center center;
  }
  .crate-box .lbl { font-family: 'GeistMono', monospace; font-size: 26px; font-weight: 900; color: #0F172A; letter-spacing: 0.04em; line-height: 1; }
  .crate-box .sub { font-family: 'GeistMono', monospace; font-size: 13px; font-weight: 800; color: #2563EB; margin-top: 4px; }

  /* ── HALFTONE DOSSIER (Beat 14: Meta's Algorithm — Night Case File + 3 Articulated AI Workers!) ── */
  .hd-root {
    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 23; overflow: hidden;
    background-color: #0F172A;
    background-image:
      radial-gradient(rgba(37,99,235,0.30) 3.4px, transparent 3.5px),
      radial-gradient(rgba(224,162,58,0.15) 2.2px, transparent 2.3px);
    background-size: 26px 26px, 34px 34px;
    background-position: 0 0, 13px 13px;
  }
  .hd-frame {
    position: absolute; inset: 30px; border: 5px solid #F4EFE6; pointer-events: none; z-index: 20;
    box-shadow: inset 0 0 0 4px #2563EB;
  }
  .hd-hud {
    position: absolute; left: 52px; right: 52px; top: 170px; z-index: 22;
    display: flex; justify-content: space-between; align-items: flex-start;
  }
  .hd-case-chip {
    background: #F4EFE6; border: 4.5px solid #0F172A; padding: 10px 20px;
    box-shadow: 7px 7px 0 #2563EB; font-family: 'GeistMono', monospace; font-weight: 900; font-size: 20px; color: #0F172A;
  }
  .hd-rec-chip {
    background: #E04A2F; border: 4.5px solid #0F172A; padding: 10px 20px;
    box-shadow: 7px 7px 0 #0F172A; font-family: 'GeistMono', monospace; font-weight: 900; font-size: 20px; color: #F4EFE6;
    display: inline-flex; align-items: center; gap: 10px;
  }
  .hd-title {
    position: absolute; left: 52px; right: 52px; top: 248px; z-index: 22; text-align: left;
    font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 74px; line-height: 0.92;
    color: #F4EFE6; text-shadow: 7px 7px 0 #2563EB;
  }
  .hd-title em {
    font-family: 'Fraunces', serif; font-style: italic; font-weight: 900; color: #E0A23A;
    text-shadow: 6px 6px 0 #0F172A;
  }
  .hd-cam { position: absolute; inset: 0; width: 1080px; height: 1920px; transform-origin: 540px 1020px; z-index: 10; will-change: transform; }
  .hd-exhibit {
    position: absolute; left: 50%; margin-left: -200px; top: 960px; width: 400px; height: 295px;
    background: #F4EFE6; border: 6px solid #0F172A; box-shadow: 12px 12px 0 #2563EB;
    padding: 18px; text-align: center; z-index: 14;
  }
  .hd-stamp {
    position: absolute; left: 50%; margin-left: -235px; top: 1222px; width: 470px; z-index: 24;
    border: 8px solid #E04A2F; outline: 4px dashed #E04A2F; outline-offset: -13px;
    background: rgba(244,239,230,0.96); color: #E04A2F; text-align: center;
    padding: 12px 16px; font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 46px;
    letter-spacing: 0.03em; transform: rotate(-9deg); opacity: 0;
    box-shadow: 10px 12px 0 rgba(15,23,42,0.52);
  }
  .hd-meter {
    position: absolute; left: 86px; right: 86px; bottom: 205px; z-index: 22;
    background: #F4EFE6; border: 5px solid #0F172A; border-radius: 14px;
    padding: 16px 24px; box-shadow: 9px 9px 0 #E0A23A;
  }
  .hd-grain {
    position: absolute; inset: 0; pointer-events: none; z-index: 26; opacity: 0.12;
    background-image:
      repeating-linear-gradient(19deg, rgba(244,239,230,0.35) 0 1px, transparent 1px 6px),
      repeating-linear-gradient(-38deg, rgba(224,162,58,0.28) 0 1px, transparent 1px 12px);
  }

  /* ── ASSEMBLY-LINE DIAGRAM (Beat 17: 3 Other App Factories -> Meta HQ Brain + Landlord!) ── */
  .al-root { position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 22; overflow: hidden; background: #F4EFE6; }
  .al-cam { position: absolute; inset: 0; width: 1080px; height: 1920px; transform-origin: 540px 940px; will-change: transform; }
  .al-plaque {
    position: absolute; display: inline-flex; align-items: center; gap: 8px;
    background: #F4EFE6; border: 3.5px solid #0F172A; border-radius: 6px;
    padding: 6px 12px; box-shadow: 5px 5px 0 rgba(15,23,42,0.22);
    font-family: 'Archivo', sans-serif; font-size: 18px; font-weight: 900; color: #0F172A; letter-spacing: 0.02em; z-index: 12;
  }
  .al-num {
    width: 30px; height: 30px; border-radius: 50%; border: 3px solid #0F172A;
    background: #E0A23A; color: #0F172A; display: inline-flex; align-items: center; justify-content: center;
    font-family: 'GeistMono', monospace; font-size: 17px; font-weight: 900;
  }
  .al-dock {
    position: absolute; left: 0; right: 0; bottom: 0; height: 174px;
    background: #F4EFE6; border-top: 5px solid #0F172A; z-index: 22;
    display: flex; align-items: center; justify-content: center; padding: 0 56px 26px;
    box-shadow: 0 -10px 28px rgba(15,23,42,0.12);
  }
  .al-ticket {
    display: inline-flex; align-items: stretch;
    background: #FFFFFF; border: 4.5px solid #0F172A; border-radius: 8px;
    box-shadow: 8px 8px 0 #2563EB; overflow: hidden;
  }
  .al-ticket-stub {
    background: #E0A23A; border-right: 4px solid #0F172A; padding: 12px 18px;
    font-family: 'GeistMono', monospace; font-size: 26px; font-weight: 900; color: #0F172A; display: flex; align-items: center;
  }
  .al-ticket-body {
    padding: 12px 22px; font-family: 'Archivo', sans-serif; font-size: 26px; font-weight: 900; color: #0F172A; display: flex; align-items: center;
  }
  .al-grain {
    position: absolute; inset: 0; pointer-events: none; z-index: 24; opacity: 0.08;
    background-image:
      repeating-linear-gradient(15deg, rgba(15,23,42,0.28) 0 1px, transparent 1px 5px),
      repeating-linear-gradient(-40deg, rgba(224,74,47,0.16) 0 1px, transparent 1px 11px);
  }
"""
html = must_replace(html, "</style>", extra_css + "\n</style>", "extra-css")

# ── 4. REDESIGNED BEAT 8: LEMO-OPUSCAR BLUEPRINT CYANOTYPE VAULT ("SOMETHING ELSE -> DIGITAL BEHAVIOR") ──
blueprint_b8_html = """  <!-- ★★★ V11.2: LEMO-OPUSCAR BLUEPRINT CYANOTYPE VAULT ("SOMETHING ELSE -> DIGITAL BEHAVIOR") ★★★ -->
  <div id="b8-orbit" class="bp-root ov-hidden">
    <div id="b8-cam" class="bp-cam">
      <div class="bp-sheet-border"></div>
      <!-- Header Title Block -->
      <div style="position:absolute;left:70px;right:70px;top:168px;display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid rgba(244,239,230,0.6);padding-bottom:16px;z-index:10;">
        <div>
          <div style="font-family:'GeistMono',monospace;font-size:18px;font-weight:900;color:#E0A23A;letter-spacing:0.12em;">FIG. 02 · CLASSIFIED BLUEPRINT</div>
          <div style="font-family:'Archivo',sans-serif;font-size:52px;font-weight:900;color:#F4EFE6;line-height:0.96;">WHAT IG <span style="color:#E0A23A;">ACTUALLY</span> USES</div>
        </div>
        <div style="font-family:'GeistMono',monospace;font-size:16px;font-weight:800;color:#93C5FD;text-align:right;line-height:1.3;">REV. 02<br/>SCALE 1:1</div>
      </div>

      <!-- Technical Drafting Geometry + Leader Lines -->
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;z-index:4;">
        <g transform="translate(540,960)"><g id="bp-rings" opacity="0.55">
          <circle cx="0" cy="0" r="395" fill="none" stroke="#93C5FD" stroke-width="2.5" stroke-dasharray="18 14"/>
          <circle cx="0" cy="0" r="310" fill="none" stroke="#E0A23A" stroke-width="2.5" stroke-dasharray="8 10"/>
          <line x1="-450" y1="0" x2="450" y2="0" stroke="#93C5FD" stroke-width="1.5" stroke-dasharray="28 10 6 10" opacity="0.45"/>
          <line x1="0" y1="-450" x2="0" y2="450" stroke="#93C5FD" stroke-width="1.5" stroke-dasharray="28 10 6 10" opacity="0.45"/>
        </g></g>
        <!-- Leader lines connecting center Vault Core -> 4 Digital Behavior Exhibits! -->
        <path id="bp-l1" d="M 390 830 L 310 645 L 250 645" fill="none" stroke="#2563EB" stroke-width="7" stroke-linecap="round" stroke-dasharray="320" stroke-dashoffset="320"/>
        <path id="bp-l2" d="M 690 830 L 770 645 L 830 645" fill="none" stroke="#E0A23A" stroke-width="7" stroke-linecap="round" stroke-dasharray="320" stroke-dashoffset="320"/>
        <path id="bp-l3" d="M 390 1090 L 310 1290 L 250 1290" fill="none" stroke="#E04A2F" stroke-width="7" stroke-linecap="round" stroke-dasharray="320" stroke-dashoffset="320"/>
        <path id="bp-l4" d="M 690 1090 L 770 1290 L 830 1290" fill="none" stroke="#93C5FD" stroke-width="7" stroke-linecap="round" stroke-dasharray="320" stroke-dashoffset="320"/>
        <circle id="bp-d1" cx="390" cy="830" r="10" fill="#E0A23A" stroke="#0F172A" stroke-width="3" opacity="0"/>
        <circle id="bp-d2" cx="690" cy="830" r="10" fill="#E0A23A" stroke="#0F172A" stroke-width="3" opacity="0"/>
        <circle id="bp-d3" cx="390" cy="1090" r="10" fill="#E0A23A" stroke="#0F172A" stroke-width="3" opacity="0"/>
        <circle id="bp-d4" cx="690" cy="1090" r="10" fill="#E0A23A" stroke="#0F172A" stroke-width="3" opacity="0"/>
      </svg>

      <!-- Rejected Mic Wireframe Badge (20.88 - 22.65s) -->
      <div id="bp-mic-rej" style="position:absolute;left:50%;margin-left:-195px;top:465px;width:390px;padding:14px 24px;border:3.5px dashed #E04A2F;background:rgba(15,23,42,0.88);border-radius:10px;display:flex;align-items:center;justify-content:center;gap:14px;z-index:16;">
        <svg width="42" height="42" viewBox="0 0 40 40"><rect x="13" y="5" width="14" height="22" rx="7" fill="none" stroke="#F4EFE6" stroke-width="3.5"/><path d="M8 20 C8 30 32 30 32 20 M20 28 V36 M13 36 H27" fill="none" stroke="#F4EFE6" stroke-width="3.5" stroke-linecap="round"/><line x1="6" y1="6" x2="34" y2="34" stroke="#E04A2F" stroke-width="5" stroke-linecap="round"/></svg>
        <span style="font-family:'GeistMono',monospace;font-size:24px;font-weight:900;color:#E04A2F;">NOT YOUR MIC ✕</span>
      </div>

      <!-- Central Vault Reveal Chamber (684x416) -->
      <div id="bp-core" style="position:absolute;left:198px;top:752px;width:684px;height:416px;background:#F4EFE6;border:6px solid #0F172A;box-shadow:14px 14px 0 #2563EB;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;z-index:10;overflow:hidden;">
        <div style="font-family:'GeistMono',monospace;font-size:20px;font-weight:900;color:#E04A2F;letter-spacing:0.10em;margin-bottom:8px;">● TRACKING ENGINE SOURCE</div>
        <div style="font-family:'Archivo',sans-serif;font-size:84px;font-weight:900;line-height:0.90;color:#0F172A;letter-spacing:-0.03em;">DIGITAL<br/><span style="color:#2563EB;">BEHAVIOR</span></div>
        <div style="margin-top:16px;font-family:'GeistMono',monospace;font-size:18px;font-weight:800;color:#334155;">EVERY TAP · EVERY SECOND · LOGGED</div>
      </div>

      <!-- Twin Blueprint Vault Doors (swing open at 23.02s right before "digital behavior"!) -->
      <div id="bp-door-l" class="bp-vault-door" style="left:198px;transform-origin:0% 50%;border-right:3px solid #E0A23A;">
        <div style="font-family:'Archivo',sans-serif;font-size:48px;font-weight:900;color:#F4EFE6;text-align:right;padding-right:18px;">SOME<br/><span style="color:#E0A23A;">THING</span></div>
      </div>
      <div id="bp-door-r" class="bp-vault-door" style="left:540px;transform-origin:100% 50%;border-left:3px solid #E0A23A;">
        <div style="font-family:'Archivo',sans-serif;font-size:48px;font-weight:900;color:#F4EFE6;text-align:left;padding-left:18px;">ELSE<br/><span style="color:#93C5FD;">LOCKED</span></div>
      </div>

      <!-- 4 Blueprint Exhibit Cards (pop on exact leader draw!) -->
      <div id="bp-ex1" class="bp-ex-card" style="left:66px;top:565px;"><div class="bp-ex-num">EXHIBIT 01</div><div class="bp-ex-lbl">SEARCHES</div></div>
      <div id="bp-ex2" class="bp-ex-card" style="right:66px;top:565px;box-shadow:9px 9px 0 #E0A23A;"><div class="bp-ex-num">EXHIBIT 02</div><div class="bp-ex-lbl">SHOE SITES</div></div>
      <div id="bp-ex3" class="bp-ex-card" style="left:66px;top:1215px;box-shadow:9px 9px 0 #E04A2F;"><div class="bp-ex-num">EXHIBIT 03</div><div class="bp-ex-lbl">ADD TO CART</div></div>
      <div id="bp-ex4" class="bp-ex-card" style="right:66px;top:1215px;"><div class="bp-ex-num">EXHIBIT 04</div><div class="bp-ex-lbl">WISH LIST</div></div>

      <!-- Bottom Stamp ("Think about it.") -->
      <div id="bp-stamp" class="bp-stamp">THINK ABOUT IT.</div>
      <!-- Blueprint Notes Footer -->
      <div style="position:absolute;left:70px;right:70px;bottom:84px;display:flex;justify-content:space-between;font-family:'GeistMono',monospace;font-size:17px;font-weight:800;color:rgba(244,239,230,0.72);border-top:2px solid rgba(147,197,253,0.45);padding-top:14px;">
        <span>GENERAL NOTES · PATTERN MODEL</span>
        <span>USER #8841</span>
      </div>
    </div>
  </div>"""
html = must_replace_re(html,
    r'<!-- BEAT 8 ORBITAL DIGITAL BEHAVIOR -->.*?<!-- BEAT 10A SNEAKER -->',
    blueprint_b8_html + "\n\n  <!-- BEAT 10A SNEAKER -->",
    "replace-B8-blueprint")

# ── 4B. BUILD BEAT 11–12 COMIC (Merchant -> Crate Handoff -> Baron -> 32-Piece FULL-SCREEN Cash Splash!) ──
bills_svg = []
for i in range(32):
    ang = (i / 32.0) * math.tau + (0.14 if i % 2 else -0.08)
    dist = 360 + (i % 4) * 145
    kind = i % 3
    if kind == 0:
        bills_svg.append(f'<g id="cb-{i}" opacity="0"><rect x="502" y="868" width="76" height="42" rx="6" fill="#059669" stroke="#0F172A" stroke-width="4"/><rect x="509" y="875" width="62" height="28" rx="3" fill="#10B981"/><circle cx="540" cy="889" r="9" fill="#F4EFE6" stroke="#0F172A" stroke-width="2"/><text x="540" y="894" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="14" fill="#0F172A">$</text></g>')
    elif kind == 1:
        bills_svg.append(f'<g id="cb-{i}" opacity="0"><circle cx="540" cy="889" r="22" fill="#E0A23A" stroke="#0F172A" stroke-width="4"/><circle cx="540" cy="889" r="15" fill="#FDE047"/><text x="540" y="897" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#0F172A">$</text></g>')
    else:
        bills_svg.append(f'<g id="cb-{i}" opacity="0"><rect x="500" y="871" width="80" height="36" rx="5" fill="#047857" stroke="#0F172A" stroke-width="4"/><rect x="531" y="871" width="18" height="36" fill="#E0A23A" stroke="#0F172A" stroke-width="2.5"/></g>')
bills_svg_str = "".join(bills_svg)

comic_html = f"""  <!-- ★★★ V11 #1: COMIC HISTORY CARTOON (Merchant -> Data Crate -> Baron -> FULL-SCREEN Cash Splash!) ★★★ -->
  <div id="b11-comic" class="comic-table ov-hidden">
    <div id="comic-spread" class="comic-spread">
      <!-- PANEL 1: SHOE CO. STORES EVERY ACTION & MERCHANT EXITS WITH DATA CRATE -->
      <div id="cp-1" class="comic-panel" style="left:0;">
        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;">
          <!-- Storefront awning & door -->
          <rect x="0" y="1380" width="1080" height="540" fill="#DFD4C0" stroke="#0F172A" stroke-width="5"/>
          <g id="cp1-store" transform="translate(82, 415)">
            <rect x="18" y="18" width="900" height="250" rx="14" fill="#0F172A" opacity="0.16"/>
            <rect x="0" y="0" width="900" height="250" rx="14" fill="#FFFFFF" stroke="#0F172A" stroke-width="6"/>
            <rect x="34" y="24" width="380" height="74" rx="10" fill="#E0A23A" stroke="#0F172A" stroke-width="5"/>
            <text x="224" y="74" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="38" fill="#0F172A">SHOE CO.</text>
            <rect x="444" y="34" width="420" height="54" rx="10" fill="#2563EB" stroke="#0F172A" stroke-width="4.5"/>
            <text x="654" y="70" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="23" fill="#F4EFE6">LOGGING EVERY TAP ●</text>
            <!-- Striped awning -->
            <rect x="-14" y="120" width="928" height="58" rx="6" fill="#E04A2F" stroke="#0F172A" stroke-width="5"/>
            <rect x="78" y="120" width="84" height="58" fill="#F4EFE6"/><rect x="246" y="120" width="84" height="58" fill="#F4EFE6"/>
            <rect x="414" y="120" width="84" height="58" fill="#F4EFE6"/><rect x="582" y="120" width="84" height="58" fill="#F4EFE6"/>
            <rect x="750" y="120" width="84" height="58" fill="#F4EFE6"/>
            <!-- Store doorway -->
            <rect x="115" y="178" width="188" height="72" fill="#0F172A" stroke="#0F172A" stroke-width="4"/>
            <text x="625" y="222" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="22" fill="#0F172A">SEARCH · CART · WISHLIST</text>
          </g>
          <path id="cut-line" d="M180 795 L900 795 L900 1120 L180 1120 Z" fill="none" stroke="#E04A2F" stroke-width="5.5" stroke-dasharray="16 12"/>
        </svg>

        <div class="comic-tag"><small>PANEL 01 · STORED ON SITE</small>Every Action Packed</div>
        <img id="cm-shoe" src="assets/gen/v9_comic_sneaker.png" alt="" style="position:absolute;left:50%;margin-left:-195px;top:695px;width:390px;filter:drop-shadow(16px 20px 0 rgba(15,23,42,0.28));z-index:8;"/>

        <div id="cp-p1" class="comic-patch blue" style="left:118px;top:835px;width:242px;opacity:0;transform:rotate(-5deg);z-index:14;">SEARCH</div>
        <div id="cp-p2" class="comic-patch gold" style="left:418px;top:865px;width:236px;opacity:0;transform:rotate(4deg);z-index:14;">CART</div>
        <div id="cp-p3" class="comic-patch blue" style="left:710px;top:835px;width:265px;opacity:0;transform:rotate(-3deg);z-index:14;">WISHLIST</div>
        <div id="cp-pixel" class="comic-patch red" style="left:285px;top:1025px;width:540px;font-size:36px;opacity:0;transform:rotate(-1.5deg);z-index:15;">STORED AS USER DATA</div>

        <img id="cm-merch1" src="assets/gen/v9_comic_merchant.png" alt="" style="position:absolute;left:32px;top:938px;width:274px;filter:drop-shadow(14px 16px 0 rgba(15,23,42,0.34));z-index:12;transform-origin:50% 90%;"/>
        <div id="cm-crate1" class="crate-box" style="left:316px;top:1168px;transform:rotate(-6deg);"><div class="lbl">DATA</div><div class="sub">USER #8841</div></div>
        <div id="cm-snip" class="comic-shout" style="left:505px;top:1185px;transform:rotate(-6deg);">PACKED!</div>
        <div class="comic-caption">Store saves every action inside their platform</div>
      </div>

      <!-- GUTTER -->
      <div style="position:absolute;left:1080px;top:0;width:80px;height:1920px;background:#F4EFE6;border-top:14px solid #0F172A;border-bottom:14px solid #0F172A;"></div>

      <!-- PANEL 2: MERCHANT SELLS CRATE TO META BARON -> FULL-SCREEN MONEY SPLASH! -->
      <div id="cp-2" class="comic-panel" style="left:1160px;">
        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;z-index:2;">
          <path d="M0 1320 L1080 1320 L1080 1920 L0 1920 Z" fill="#DFD4C0" stroke="#0F172A" stroke-width="5"/>
          <!-- Left Shoe Co mini facade & Right Meta Ads HQ facade -->
          <rect x="28" y="455" width="285" height="110" rx="10" fill="#E04A2F" stroke="#0F172A" stroke-width="5"/>
          <text x="170" y="523" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="34" fill="#F4EFE6">SHOE CO.</text>
          <rect x="752" y="455" width="300" height="110" rx="10" fill="#2563EB" stroke="#0F172A" stroke-width="5"/>
          <text x="902" y="523" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="34" fill="#F4EFE6">META ADS</text>
          <g id="cp2-burst" opacity="0.22" stroke="#E04A2F" stroke-width="7">
            <line x1="540" y1="900" x2="60" y2="340"/><line x1="540" y1="900" x2="540" y2="190"/><line x1="540" y1="900" x2="1020" y2="340"/>
            <line x1="540" y1="900" x2="20" y2="900"/><line x1="540" y1="900" x2="1060" y2="900"/><line x1="540" y1="900" x2="140" y2="1280"/><line x1="540" y1="900" x2="940" y2="1280"/>
          </g>
          <path d="M300 845 Q540 735 765 845" fill="none" stroke="#0F172A" stroke-width="5.5" stroke-dasharray="14 10"/>
        </svg>

        <!-- Behind-puppet cash burst PNG + 32 FULL-SCREEN radiating bills & coins! -->
        <img id="cm-cash" src="assets/gen/v9_comic_cash_burst.png" alt="" style="position:absolute;left:155px;top:580px;width:770px;opacity:0;z-index:5;pointer-events:none;filter:drop-shadow(10px 14px 0 rgba(15,23,42,0.22));"/>
        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;z-index:6;">{bills_svg_str}</svg>

        <div class="comic-tag"><small>PANEL 02 · THE DEAL</small>Data → Meta Ads</div>

        <div id="cp2-sig" class="comic-patch blue" style="left:225px;top:595px;width:630px;font-size:32px;opacity:0;transform:rotate(-2deg);z-index:16;">DATA CRATE → META HQ</div>
        <div id="cp2-pay" class="comic-patch gold" style="left:215px;top:1355px;width:650px;font-size:32px;opacity:0;transform:rotate(1.6deg);z-index:16;">AD PLATFORM · $$$ DEALS</div>

        <!-- Animated Data Crate flying from Merchant -> Baron! -->
        <div id="cm-crate2" class="crate-box" style="left:270px;top:925px;z-index:15;"><div class="lbl">DATA</div><div class="sub">SHOES · TAP</div></div>

        <!-- Both smiling characters IN FRONT of cash burst (z:12) -->
        <img id="cm-merch2" src="assets/gen/v9_comic_merchant.png" alt="" style="position:absolute;left:22px;top:675px;width:335px;filter:drop-shadow(16px 18px 0 rgba(15,23,42,0.34));z-index:12;transform-origin:50% 90%;"/>
        <img id="cm-baron" src="assets/gen/v9_comic_baron.png" alt="" style="position:absolute;right:16px;top:645px;width:385px;filter:drop-shadow(-14px 18px 0 rgba(15,23,42,0.34));z-index:12;transform-origin:50% 90%;"/>

        <!-- Smile sparkle stars right beside both toothy grins! -->
        <svg id="cm-spark-l" width="60" height="60" viewBox="-30 -30 60 60" style="position:absolute;left:242px;top:695px;z-index:18;opacity:0;"><path d="M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7 Z" fill="#E0A23A" stroke="#0F172A" stroke-width="3.5"/></svg>
        <svg id="cm-spark-r" width="60" height="60" viewBox="-30 -30 60 60" style="position:absolute;right:345px;top:650px;z-index:18;opacity:0;"><path d="M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7 Z" fill="#E0A23A" stroke="#0F172A" stroke-width="3.5"/></svg>

        <div id="cm-kaching" class="comic-shout" style="left:280px;top:350px;font-size:70px;transform:rotate(-5deg);color:#E04A2F;background:#F4EFE6;z-index:19;">KA-CHING!</div>
        <div class="comic-caption">Data reaches Meta · ad budgets splash in</div>
      </div>
    </div>

    <svg id="comic-speed" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;opacity:0;pointer-events:none;z-index:25;">
      <rect width="1080" height="1920" fill="#F4EFE6" opacity="0.22"/>
      <line x1="0" y1="300" x2="1080" y2="300" stroke="#0F172A" stroke-width="14"/>
      <line x1="0" y1="620" x2="1080" y2="620" stroke="#E04A2F" stroke-width="20"/>
      <line x1="0" y1="960" x2="1080" y2="960" stroke="#0F172A" stroke-width="26"/>
      <line x1="0" y1="1280" x2="1080" y2="1280" stroke="#E0A23A" stroke-width="16"/>
      <line x1="0" y1="1580" x2="1080" y2="1580" stroke="#0F172A" stroke-width="14"/>
    </svg>
    <div class="comic-paper-grain"></div>
  </div>"""

html = must_replace_re(html,
    r'<!-- BEAT 11 BRANCHING STEM -->.*?<!-- BEAT 13 SPLIT #3 -->',
    comic_html + "\n\n  <!-- BEAT 13 SPLIT #3 -->",
    "replace-B11-B12-comic-v11")

# ── 5. REDESIGNED BEAT 14: LEMO-OPUSCAR "HALFTONE DOSSIER" (Night Case File + 3 Full-Body AI Workers!) ──
# Build 4 -> 5 -> 4 Neural Network SVG cleanly
nn_in = [(220, 620), (433, 620), (647, 620), (860, 620)]
nn_mid = [(140, 795), (340, 795), (540, 795), (740, 795), (940, 795)]
nn_out = [(240, 955), (440, 955), (640, 955), (840, 955)]
nn_edges = []
eid = 0
for (x1, y1) in nn_in:
    for (x2, y2) in nn_mid:
        nn_edges.append(f'<line id="nne-{eid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#2563EB" stroke-width="4" opacity="0.28"/>')
        eid += 1
for (x1, y1) in nn_mid:
    for (x2, y2) in nn_out:
        nn_edges.append(f'<line id="nne-{eid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#E0A23A" stroke-width="4" opacity="0.28"/>')
        eid += 1
nn_nodes = []
for i, (x, y) in enumerate(nn_in):
    nn_nodes.append(f'<circle id="nnn-i-{i}" cx="{x}" cy="{y}" r="22" fill="#F4EFE6" stroke="#0F172A" stroke-width="5"/><circle cx="{x}" cy="{y}" r="9" fill="#2563EB"/>')
for i, (x, y) in enumerate(nn_mid):
    nn_nodes.append(f'<circle id="nnn-m-{i}" cx="{x}" cy="{y}" r="26" fill="#E0A23A" stroke="#0F172A" stroke-width="5"/><circle cx="{x}" cy="{y}" r="10" fill="#0F172A"/>')
for i, (x, y) in enumerate(nn_out):
    nn_nodes.append(f'<circle id="nnn-o-{i}" cx="{x}" cy="{y}" r="20" fill="#E04A2F" stroke="#0F172A" stroke-width="5"/><circle cx="{x}" cy="{y}" r="8" fill="#F4EFE6"/>')

# Radial halftone sunburst rays for the stamp slam
hd_rays = "".join(
    f'<line x1="540" y1="1165" x2="{540 + 480*math.cos(i*math.tau/14):.1f}" y2="{1165 + 480*math.sin(i*math.tau/14):.1f}" stroke="#E0A23A" stroke-width="11" stroke-linecap="round"/>'
    for i in range(14)
)

halftone_html = f"""  <!-- ★★★ V11 #2: LEMO-OPUSCAR HALFTONE DOSSIER — META'S ALGORITHM (3 Full-Body AI Workers + Neural Splash!) ★★★ -->
  <div id="b14-ai" class="hd-root ov-hidden">
    <div class="hd-frame"></div>
    <div class="hd-hud">
      <div class="hd-case-chip">CASE #8841 · META ADS</div>
      <div class="hd-rec-chip"><span id="hd-rec-dot" style="width:14px;height:14px;border-radius:50%;background:#F4EFE6;display:inline-block;"></span>REC</div>
    </div>
    <div class="hd-title">Meta's <em>Algorithm</em></div>

    <div id="hd-cam" class="hd-cam">
      <!-- Halftone Sunburst + Neural Net + Red Corkboard Yarn -->
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;z-index:4;">
        <defs>
          <pattern id="hd-dots-gold" width="20" height="20" patternUnits="userSpaceOnUse" patternTransform="rotate(24)">
            <circle cx="10" cy="10" r="4.5" fill="#E0A23A" opacity="0.24"/>
          </pattern>
        </defs>
        <rect x="60" y="470" width="960" height="1060" rx="22" fill="url(#hd-dots-gold)" stroke="#F4EFE6" stroke-width="4" stroke-dasharray="16 10" opacity="0.88"/>
        <!-- Corner dossier crop marks -->
        <text x="86" y="510" font-family="GeistMono" font-weight="900" font-size="18" fill="#E0A23A">NEURAL MATRIX · 4→5→4 LAYERS</text>
        <text x="994" y="510" text-anchor="end" font-family="GeistMono" font-weight="900" font-size="18" fill="#93C5FD">SIGNALS LIVE</text>
        <!-- Signal label pills above input nodes -->
        <g font-family="GeistMono" font-weight="900" font-size="17" text-anchor="middle">
          <rect x="148" y="538" width="144" height="38" rx="8" fill="#2563EB" stroke="#F4EFE6" stroke-width="3"/><text x="220" y="563" fill="#F4EFE6">IG LIKES</text>
          <rect x="361" y="538" width="144" height="38" rx="8" fill="#E0A23A" stroke="#0F172A" stroke-width="3"/><text x="433" y="563" fill="#0F172A">SEARCH</text>
          <rect x="575" y="538" width="144" height="38" rx="8" fill="#E04A2F" stroke="#F4EFE6" stroke-width="3"/><text x="647" y="563" fill="#F4EFE6">CART</text>
          <rect x="788" y="538" width="144" height="38" rx="8" fill="#F4EFE6" stroke="#0F172A" stroke-width="3"/><text x="860" y="563" fill="#0F172A">FRIEND</text>
        </g>
        <!-- Neural edges & nodes -->
        {"".join(nn_edges)}
        {"".join(nn_nodes)}
        <!-- Red detective yarn strings linking 3 AI Workers -> EXHIBIT A! -->
        <path id="hd-yarn-l" d="M 205 1235 Q 315 1175 340 1155" fill="none" stroke="#E04A2F" stroke-width="6.5" stroke-dasharray="12 8"/>
        <path id="hd-yarn-r" d="M 875 1235 Q 765 1175 740 1155" fill="none" stroke="#E04A2F" stroke-width="6.5" stroke-dasharray="12 8"/>
        <path id="hd-yarn-c" d="M 540 960 L 540 1005" fill="none" stroke="#E0A23A" stroke-width="7"/>
        <!-- Stamp burst rays kept strictly behind EXHIBIT A (separate SVG z-index:2!) -->
      </svg>
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;z-index:2;">
        <g id="hd-burst-rays" opacity="0">{hd_rays}</g>
      </svg>
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;z-index:16;">
        <!-- ★ FULL-BODY AI WORKER #1: SCOUT BOT (Outer translate wrapper prevents GSAP from resetting position!) ★ -->
        <g transform="translate(152, 1345)"><g id="hd-bot-scout">
          <ellipse cx="0" cy="185" rx="76" ry="18" fill="#000000" opacity="0.34"/>
          <rect x="-44" y="102" width="32" height="80" rx="14" fill="#1E3A8A" stroke="#0F172A" stroke-width="6"/>
          <rect x="12" y="102" width="32" height="80" rx="14" fill="#1E3A8A" stroke="#0F172A" stroke-width="6"/>
          <rect x="-66" y="-8" width="132" height="122" rx="28" fill="#2563EB" stroke="#F4EFE6" stroke-width="6"/>
          <rect x="-34" y="18" width="68" height="44" rx="8" fill="#F4EFE6" stroke="#0F172A" stroke-width="4.5"/>
          <circle cx="-12" cy="40" r="8" fill="#E04A2F"/><rect x="4" y="34" width="22" height="12" rx="3" fill="#0F172A"/>
          <g transform="translate(66, 26)"><g id="scout-arm-r">
            <rect x="-6" y="-12" width="62" height="24" rx="12" fill="#F4EFE6" stroke="#0F172A" stroke-width="5"/>
            <line x1="48" y1="-2" x2="78" y2="-32" stroke="#E0A23A" stroke-width="10" stroke-linecap="round"/>
            <circle cx="94" cy="-48" r="28" fill="rgba(147,197,253,0.42)" stroke="#F4EFE6" stroke-width="6"/>
          </g></g>
          <rect x="-56" y="-108" width="112" height="92" rx="26" fill="#F4EFE6" stroke="#0F172A" stroke-width="6"/>
          <line x1="-22" y1="-108" x2="-34" y2="-142" stroke="#E0A23A" stroke-width="6"/><circle cx="-36" cy="-146" r="10" fill="#E0A23A" stroke="#0F172A" stroke-width="4"/>
          <line x1="22" y1="-108" x2="34" y2="-142" stroke="#E0A23A" stroke-width="6"/><circle cx="36" cy="-146" r="10" fill="#E0A23A" stroke="#0F172A" stroke-width="4"/>
          <circle class="hd-eye" cx="-20" cy="-64" r="14" fill="#0F172A"/><circle cx="-16" cy="-68" r="5" fill="#E0A23A"/>
          <circle class="hd-eye" cx="22" cy="-64" r="14" fill="#0F172A"/><circle cx="26" cy="-68" r="5" fill="#E0A23A"/>
          <path d="M-20 -38 Q2 -26 24 -38" fill="none" stroke="#0F172A" stroke-width="5" stroke-linecap="round"/>
          <rect x="-82" y="192" width="164" height="38" rx="8" fill="#F4EFE6" stroke="#0F172A" stroke-width="4.5"/>
          <text x="0" y="218" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="18" fill="#0F172A">SCOUT BOT</text>
        </g></g>

        <!-- ★ FULL-BODY AI WORKER #2: ANALYST BOT ★ -->
        <g transform="translate(928, 1345)"><g id="hd-bot-analyst">
          <ellipse cx="0" cy="185" rx="76" ry="18" fill="#000000" opacity="0.34"/>
          <rect x="-44" y="102" width="32" height="80" rx="14" fill="#0F172A" stroke="#F4EFE6" stroke-width="5"/>
          <rect x="12" y="102" width="32" height="80" rx="14" fill="#0F172A" stroke="#F4EFE6" stroke-width="5"/>
          <rect x="-66" y="-8" width="132" height="122" rx="28" fill="#E0A23A" stroke="#0F172A" stroke-width="6"/>
          <path d="M-40 58 L-16 32 L6 48 L36 16" fill="none" stroke="#0F172A" stroke-width="6" stroke-linecap="round"/>
          <g transform="translate(-66, 26)"><g id="analyst-arm-l">
            <rect x="-56" y="-12" width="62" height="24" rx="12" fill="#F4EFE6" stroke="#0F172A" stroke-width="5"/>
            <rect x="-92" y="-56" width="52" height="68" rx="7" fill="#F4EFE6" stroke="#0F172A" stroke-width="5"/>
            <path d="M-82 -26 L-72 -38 L-60 -22 L-50 -40" fill="none" stroke="#2563EB" stroke-width="5" stroke-linecap="round"/>
          </g></g>
          <rect x="-56" y="-108" width="112" height="92" rx="26" fill="#F4EFE6" stroke="#0F172A" stroke-width="6"/>
          <path d="M-62 -66 C-62 -128 62 -128 62 -66" fill="none" stroke="#E04A2F" stroke-width="11"/>
          <rect x="-72" y="-84" width="20" height="44" rx="9" fill="#E04A2F" stroke="#0F172A" stroke-width="4.5"/>
          <rect x="52" y="-84" width="20" height="44" rx="9" fill="#E04A2F" stroke="#0F172A" stroke-width="4.5"/>
          <circle class="hd-eye" cx="-22" cy="-64" r="14" fill="#0F172A"/><circle cx="-18" cy="-68" r="5" fill="#2563EB"/>
          <circle class="hd-eye" cx="20" cy="-64" r="14" fill="#0F172A"/><circle cx="24" cy="-68" r="5" fill="#2563EB"/>
          <rect x="-20" y="-42" width="40" height="12" rx="6" fill="#0F172A"/>
          <rect x="-92" y="192" width="184" height="38" rx="8" fill="#F4EFE6" stroke="#0F172A" stroke-width="4.5"/>
          <text x="0" y="218" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="18" fill="#0F172A">ANALYST BOT</text>
        </g></g>

        <!-- ★ FULL-BODY AI WORKER #3: CHIEF BOT (Below stamp, flanking cleanly!) ★ -->
        <g transform="translate(540, 1495)"><g id="hd-bot-chief">
          <rect x="-80" y="-48" width="160" height="90" rx="22" fill="#E04A2F" stroke="#F4EFE6" stroke-width="6"/>
          <polygon points="0,-46 -22,-28 -22,-64" fill="#0F172A"/><polygon points="0,-46 22,-28 22,-64" fill="#0F172A"/>
          <circle cx="0" cy="-46" r="9" fill="#E0A23A" stroke="#0F172A" stroke-width="3.5"/>
          <rect x="-54" y="-130" width="108" height="78" rx="22" fill="#F4EFE6" stroke="#0F172A" stroke-width="6"/>
          <path d="M-58 -114 L58 -114 L46 -146 L-46 -146 Z" fill="#0F172A" stroke="#F4EFE6" stroke-width="4"/>
          <circle cx="0" cy="-130" r="10" fill="#E0A23A"/>
          <circle class="hd-eye" cx="-20" cy="-90" r="11" fill="#0F172A"/><circle cx="-17" cy="-93" r="4" fill="#E0A23A"/>
          <circle class="hd-eye" cx="20" cy="-90" r="11" fill="#0F172A"/><circle cx="23" cy="-93" r="4" fill="#E0A23A"/>
          <g transform="translate(80, -24)"><g id="chief-arm-r">
            <rect x="-4" y="-12" width="56" height="22" rx="10" fill="#F4EFE6" stroke="#0F172A" stroke-width="5"/>
            <rect x="44" y="-42" width="18" height="44" rx="5" fill="#E0A23A" stroke="#0F172A" stroke-width="4"/>
            <rect x="30" y="0" width="46" height="18" rx="4" fill="#E04A2F" stroke="#0F172A" stroke-width="4"/>
          </g></g>
        </g></g>
      </svg>

      <!-- EXHIBIT A Pinned Evidence Card (Decoy 1 -> Decoy 2 -> REAL NIKE SNEAKER!) -->
      <div class="hd-exhibit">
        <div style="position:absolute;left:50%;margin-left:-16px;top:-22px;width:32px;height:32px;border-radius:50%;background:#E04A2F;border:4px solid #0F172A;box-shadow:0 4px 10px rgba(0,0,0,0.4);"></div>
        <div style="font-family:'GeistMono',monospace;font-weight:900;font-size:18px;color:#0F172A;letter-spacing:0.08em;border-bottom:3px dashed #0F172A;padding-bottom:6px;margin-bottom:10px;">EXHIBIT A · TOP GUESS</div>
        <div id="hd-guess-1" style="position:absolute;left:18px;right:18px;top:64px;bottom:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;">
          <svg width="110" height="90" viewBox="-55 -45 110 90"><path d="M-36 16 C-36 -30 36 -30 36 16" fill="none" stroke="#0F172A" stroke-width="11" stroke-linecap="round"/><rect x="-46" y="10" width="20" height="32" rx="8" fill="#2563EB" stroke="#0F172A" stroke-width="4"/><rect x="26" y="10" width="20" height="32" rx="8" fill="#2563EB" stroke="#0F172A" stroke-width="4"/></svg>
          <div style="margin-top:8px;background:#E04A2F;color:#F4EFE6;border:3.5px solid #0F172A;padding:6px 18px;font-family:'GeistMono',monospace;font-weight:900;font-size:20px;">HEADPHONES? · 38% ✕</div>
        </div>
        <div id="hd-guess-2" style="position:absolute;left:18px;right:18px;top:64px;bottom:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;">
          <svg width="110" height="90" viewBox="-55 -45 110 90"><rect x="-18" y="-42" width="36" height="20" rx="5" fill="#0F172A"/><rect x="-18" y="22" width="36" height="20" rx="5" fill="#0F172A"/><rect x="-32" y="-26" width="64" height="52" rx="14" fill="#E0A23A" stroke="#0F172A" stroke-width="5"/><text x="0" y="6" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="16" fill="#0F172A">12:40</text></svg>
          <div style="margin-top:8px;background:#E04A2F;color:#F4EFE6;border:3.5px solid #0F172A;padding:6px 18px;font-family:'GeistMono',monospace;font-weight:900;font-size:20px;">WATCH? · 64% ✕</div>
        </div>
        <div id="hd-target" style="position:absolute;left:18px;right:18px;top:58px;bottom:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;">
          <img src="assets/gen/real_sneaker_alpha.png" alt="" style="width:310px;height:155px;object-fit:contain;filter:drop-shadow(8px 10px 0 rgba(15,23,42,0.28));"/>
          <div style="margin-top:6px;background:#2563EB;color:#F4EFE6;border:3.5px solid #0F172A;padding:6px 20px;font-family:'GeistMono',monospace;font-weight:900;font-size:20px;">SNEAKERS · 98.4% ✓</div>
        </div>
      </div>

      <!-- MASSIVE HALFTONE RUBBER STAMP SLAM! -->
      <div id="hd-stamp" class="hd-stamp">PREDICTED!<div style="font-size:22px;font-family:'GeistMono',monospace;letter-spacing:0.12em;margin-top:2px;">DEPLOY SHOE AD NOW</div></div>
    </div>

    <!-- Bottom Prediction Confidence Meter -->
    <div class="hd-meter">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
        <span style="font-family:'GeistMono',monospace;font-weight:900;font-size:20px;color:#0F172A;">MATCH CONFIDENCE</span>
        <span id="hd-pct" style="font-family:'Archivo',sans-serif;font-weight:900;font-size:28px;color:#2563EB;">SCANNING… 12%</span>
      </div>
      <div style="height:26px;background:#DFD4C0;border:4px solid #0F172A;border-radius:8px;overflow:hidden;">
        <div id="hd-bar" style="width:12%;height:100%;background:#2563EB;"></div>
      </div>
    </div>
    <div class="hd-grain"></div>
  </div>"""

html = must_replace_re(html,
    r'<!-- ★★★ REDESIGNED BEAT 14:.*?<!-- BEAT 15A \+ 15B -->',
    halftone_html + "\n\n  <!-- BEAT 15A + 15B -->",
    "replace-B14-halftone-dossier")

# ── 6. WORD-SYNCED BEAT 17: 3 "OTHER APPLICATIONS" FACTORIES -> META HQ BRAIN + SMILING LANDLORD! ──
factory_html = """  <!-- ★★★ V11 #3: WORD-SYNCED ASSEMBLY-LINE DIAGRAM ("OTHER APPLICATIONS" -> META HQ BRAIN + LANDLORD!) ★★★ -->
  <div id="b17-factory" class="al-root ov-hidden">
    <div id="al-cam" class="al-cam">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        <!-- Header Sign (raised cleanly above Factory 1 smoke puffs!) -->
        <g id="al-title-sign" transform="translate(540, 212)">
          <rect x="-350" y="-34" width="708" height="76" rx="10" fill="#0F172A" opacity="0.22"/>
          <rect x="-358" y="-42" width="716" height="76" rx="10" fill="#0F172A" stroke="#0F172A" stroke-width="5"/>
          <text x="0" y="9" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="34" fill="#F4EFE6" letter-spacing="2">OTHER APPS → <tspan fill="#E0A23A">META HQ</tspan></text>
        </g>

        <!-- LEFT COLUMN: 3 EXTERNAL APP FACTORIES (sawtooth roofs + smokestacks!) -->
        <!-- Factory 1: SHOPPING APPS -->
        <path d="M52 385 L120 342 L120 385 L188 342 L188 385 L256 342 L256 385 L428 385 L428 730 L52 730 Z" fill="#FFFFFF" stroke="#0F172A" stroke-width="6"/>
        <rect x="358" y="318" width="42" height="68" fill="#E04A2F" stroke="#0F172A" stroke-width="5"/>
        <rect x="52" y="692" width="376" height="38" fill="#E04A2F" stroke="#0F172A" stroke-width="4"/>

        <!-- Factory 2: SEARCH & BROWSERS -->
        <path d="M52 820 L120 778 L120 820 L188 778 L188 820 L256 778 L256 820 L428 820 L428 1162 L52 1162 Z" fill="#FFFFFF" stroke="#0F172A" stroke-width="6"/>
        <rect x="358" y="754" width="42" height="68" fill="#E0A23A" stroke="#0F172A" stroke-width="5"/>
        <rect x="52" y="1124" width="376" height="38" fill="#E0A23A" stroke="#0F172A" stroke-width="4"/>

        <!-- Factory 3: OTHER WEBSITES -->
        <path d="M52 1252 L120 1210 L120 1252 L188 1210 L188 1252 L256 1210 L256 1252 L428 1252 L428 1595 L52 1595 Z" fill="#FFFFFF" stroke="#0F172A" stroke-width="6"/>
        <rect x="358" y="1186" width="42" height="68" fill="#2563EB" stroke="#0F172A" stroke-width="5"/>
        <rect x="52" y="1557" width="376" height="38" fill="#2563EB" stroke="#0F172A" stroke-width="4"/>

        <!-- Smoke puffs -->
        <g id="al-smoke-1" fill="#CBD5E1" stroke="#0F172A" stroke-width="3"><circle cx="379" cy="296" r="16"/><circle cx="398" cy="272" r="20"/></g>
        <g id="al-smoke-2" fill="#CBD5E1" stroke="#0F172A" stroke-width="3"><circle cx="379" cy="732" r="15"/><circle cx="398" cy="708" r="18"/></g>
        <g id="al-smoke-3" fill="#CBD5E1" stroke="#0F172A" stroke-width="3"><circle cx="379" cy="1164" r="15"/><circle cx="398" cy="1140" r="18"/></g>

        <!-- RIGHT CHAMBER: CENTRAL META HQ — MASTER BRAIN + SMILING LANDLORD! -->
        <rect x="556" y="385" width="478" height="1210" rx="34" fill="#0F172A" opacity="0.16" transform="translate(12,14)"/>
        <rect x="556" y="385" width="478" height="1210" rx="34" fill="#0F172A" stroke="#0F172A" stroke-width="7"/>
        <rect x="578" y="408" width="434" height="1164" rx="22" fill="#1E293B" stroke="#2563EB" stroke-width="5"/>
        <rect x="616" y="432" width="358" height="62" rx="10" fill="#2563EB" stroke="#F4EFE6" stroke-width="4"/>
        <text x="795" y="473" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="30" fill="#F4EFE6">META HQ · BRAIN</text>
        <circle id="al-core-glow" cx="795" cy="1095" r="150" fill="#2563EB" opacity="0.26"/>
        <circle id="al-core-ring" cx="795" cy="1095" r="172" fill="none" stroke="#E0A23A" stroke-width="4" stroke-dasharray="18 12" opacity="0.72"/>

        <!-- 3 FLANGED S-PIPES FEEDING ALL 3 EXTERNAL APPS -> META HQ BRAIN! -->
        <path id="al-pipe-1" d="M428 575 C495 575, 490 960, 566 960" fill="none" stroke="#0F172A" stroke-width="34" stroke-linecap="round"/>
        <path d="M428 575 C495 575, 490 960, 566 960" fill="none" stroke="#E04A2F" stroke-width="22" stroke-linecap="round"/>
        <path d="M428 575 C495 575, 490 960, 566 960" fill="none" stroke="#FCA5A5" stroke-width="4" stroke-linecap="round" opacity="0.7"/>

        <path id="al-pipe-2" d="M428 1005 C495 1005, 490 1070, 566 1070" fill="none" stroke="#0F172A" stroke-width="34" stroke-linecap="round"/>
        <path d="M428 1005 C495 1005, 490 1070, 566 1070" fill="none" stroke="#E0A23A" stroke-width="22" stroke-linecap="round"/>
        <path d="M428 1005 C495 1005, 490 1070, 566 1070" fill="none" stroke="#FDE68A" stroke-width="4" stroke-linecap="round" opacity="0.7"/>

        <path id="al-pipe-3" d="M428 1435 C495 1435, 490 1185, 566 1185" fill="none" stroke="#0F172A" stroke-width="34" stroke-linecap="round"/>
        <path d="M428 1435 C495 1435, 490 1185, 566 1185" fill="none" stroke="#2563EB" stroke-width="22" stroke-linecap="round"/>
        <path d="M428 1435 C495 1435, 490 1185, 566 1185" fill="none" stroke="#93C5FD" stroke-width="4" stroke-linecap="round" opacity="0.7"/>

        <!-- Output Ad Chute -->
        <rect x="650" y="1465" width="290" height="72" rx="12" fill="#E0A23A" stroke="#F4EFE6" stroke-width="4.5"/>
        <text x="795" y="1511" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="24" fill="#0F172A">🎯 AD → YOUR FEED</text>

        <!-- Traveling Signal Data Packets along exact Bezier pipe paths! -->
        <g id="al-pkt-1" opacity="0"><rect x="-24" y="-14" width="48" height="28" rx="6" fill="#F4EFE6" stroke="#0F172A" stroke-width="3"/><text x="0" y="5" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="11" fill="#E04A2F">CART</text></g>
        <g id="al-pkt-2" opacity="0"><rect x="-24" y="-14" width="48" height="28" rx="6" fill="#F4EFE6" stroke="#0F172A" stroke-width="3"/><text x="0" y="5" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="11" fill="#0F172A">SRCH</text></g>
        <g id="al-pkt-3" opacity="0"><rect x="-24" y="-14" width="48" height="28" rx="6" fill="#F4EFE6" stroke="#0F172A" stroke-width="3"/><text x="0" y="5" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="11" fill="#2563EB">SITE</text></g>
      </svg>

      <!-- Factory 1 Art: Worker + Sneaker -->
      <img id="al-worker" src="assets/gen/v9_factory_worker.png" alt="" style="position:absolute;left:74px;top:455px;width:162px;z-index:7;transform-origin:50% 90%;"/>
      <img id="al-cargo" src="assets/gen/v9_comic_sneaker.png" alt="" style="position:absolute;left:228px;top:565px;width:172px;z-index:7;filter:drop-shadow(6px 6px 0 rgba(15,23,42,0.22));"/>
      <!-- Factory 2 Art: Sieve -->
      <img id="al-sieve" src="assets/gen/v9_factory_sieve.png" alt="" style="position:absolute;left:108px;top:870px;width:276px;z-index:7;transform-origin:50% 50%;"/>
      <!-- Factory 3 Art: Hydraulic Pixel Press -->
      <img id="al-press" src="assets/gen/v9_factory_press.png" alt="" style="position:absolute;left:128px;top:1292px;width:225px;z-index:7;transform-origin:50% 85%;"/>
      <div id="al-stamp-tag" style="position:absolute;left:156px;top:1456px;background:#E04A2F;color:#F4EFE6;border:3.5px solid #0F172A;padding:4px 12px;font-family:'GeistMono',monospace;font-size:16px;font-weight:900;opacity:0;transform:rotate(-8deg);z-index:11;">TRACKED!</div>

      <!-- META HQ: Smiling Landlord Baron overseeing the glowing Master Brain! -->
      <img id="al-baron" src="assets/gen/v9_comic_baron.png" alt="" style="position:absolute;left:672px;top:508px;width:246px;z-index:9;filter:drop-shadow(0 10px 18px rgba(0,0,0,0.45));transform-origin:50% 90%;"/>
      <img id="al-brain" src="assets/gen/v9_factory_brain.png" alt="" style="position:absolute;left:620px;top:948px;width:350px;z-index:8;transform-origin:50% 60%;filter:drop-shadow(0 0 28px rgba(37,99,235,0.52));"/>

      <!-- Plaques -->
      <div class="al-plaque" style="left:62px;top:372px;"><span id="fn-1" class="al-num">1</span>SHOPPING APPS</div>
      <div class="al-plaque" style="left:62px;top:808px;"><span id="fn-2" class="al-num">2</span>SEARCH &amp; APPS</div>
      <div class="al-plaque" style="left:62px;top:1240px;"><span id="fn-3" class="al-num">3</span>OTHER SITES</div>
      <div class="al-plaque" style="left:612px;top:366px;background:#E0A23A;"><span id="fn-4" class="al-num" style="background:#0F172A;color:#F4EFE6;">HQ</span>META LANDLORD</div>
    </div>

    <!-- Solid bottom-docked work-ticket bar (zero overlap during zoom pans!) -->
    <div class="al-dock">
      <div class="al-ticket">
        <div id="al-stub" class="al-ticket-stub">STEP 01</div>
        <div id="al-ttext" class="al-ticket-body">You browse shopping apps</div>
      </div>
    </div>
    <div class="al-grain"></div>
  </div>"""

html = must_replace_re(html,
    r'<!-- BEAT 17 LANDLORD HQ -->.*?<!-- BEAT 18A \+ 18B -->',
    factory_html + "\n\n  <!-- BEAT 18A + 18B -->",
    "replace-B17-factory-v11")

# ── 7. GSAP CHOREOGRAPHY: Behind-Head Zoom Cuts + Blur Rack-Focus + Extra Face Zooms! ──
old_bh_js = r"""// ★ Beats 1-3: Tharun Behind-Head Opening \+ "SHARED TO FRIEND" ★.*?tl\.to\("#bh-8, #b6-badge", \{opacity:0, duration:0\.13\}, 14\.500\);"""
# Replace intro camera zooms + behind-head blocks separately cleanly:
old_cam_intro = """tl.set("#cam-rig", {scale:1.00, x:0, y:0, transformOrigin:"50% 0%"}, 0);
tl.to("#cam-rig", {scale:1.03, y:-10, duration:2.09, ease:"power1.inOut"}, 0.04);
tl.to("#cam-rig", {scale:1.05, x:18, y:-12, duration:0.26, ease:"power3.out"}, 2.180);
tl.to("#cam-rig", {scale:1.05, x:14, y:-10, duration:0.75, ease:"sine.inOut"}, 2.440);
tl.to("#cam-rig", {scale:1.02, x:0, y:0, duration:0.26, ease:"power2.out"}, 3.450);
tl.to("#cam-rig", {scale:1.06, x:0, y:-18, duration:1.57, ease:"power1.inOut"}, 3.710);"""
new_cam_intro = """tl.set("#cam-rig", {scale:1.00, x:0, y:0, transformOrigin:"50% 8%"}, 0);
tl.to("#cam-rig", {scale:1.03, y:0, duration:1.02, ease:"power1.out"}, 0.02);
// Gentle punch-zoom cuts anchored high so 100% of behind-head bold font stays inside frame!
tl.to("#cam-rig", {scale:1.07, x:-4, y:0, duration:0.18, ease:"expo.out"}, 1.04);
tl.to("#cam-rig", {scale:1.09, x:6, y:0, duration:0.20, ease:"expo.out"}, 2.20);
tl.to("#cam-rig", {scale:1.03, x:0, y:0, duration:0.14, ease:"power2.inOut"}, 3.26);
tl.to("#cam-rig", {scale:1.07, x:-4, y:0, duration:0.20, ease:"expo.out"}, 3.42);
tl.to("#cam-rig", {scale:1.09, x:0, y:0, duration:0.18, ease:"expo.out"}, 4.52);
tl.to("#cam-rig", {scale:1.10, duration:0.65, ease:"none"}, 4.70);"""
html = must_replace(html, old_cam_intro, new_cam_intro, "cam-intro-zooms")

# Also add crisp zoom-in cuts at 12.28-14.62 (Reason / LISTEN / Interesting) + speaking beats!
html = must_replace(html,
    'tl.set("#cam-rig", {scale:1.00, x:0, y:0, transformOrigin:"50% 0%"}, 12.280);\ntl.to("#cam-rig", {scale:1.06, y:-16, duration:2.24, ease:"power2.out"}, 12.320);',
    """tl.set("#cam-rig", {scale:1.01, x:0, y:0, transformOrigin:"50% 8%"}, 12.280);
tl.to("#cam-rig", {scale:1.06, y:0, duration:0.20, ease:"expo.out"}, 12.680);
tl.to("#cam-rig", {scale:1.08, y:0, duration:0.16, ease:"expo.out"}, 13.420);
tl.to("#cam-rig", {scale:1.09, y:0, duration:0.55, ease:"power2.out"}, 13.880);""",
    "cam-b6-zooms")

# Extra contextual punch-in cuts during talking-head beats
extra_face_zooms = """
// ★ V11 Contextual Speaker Punch-In Zoom Cuts ★
tl.to("#cam-rig", {scale:1.19, y:-56, duration:0.18, ease:"expo.out"}, 15.22);
tl.to("#cam-rig", {scale:1.13, y:-48, duration:0.28, ease:"power2.out"}, 18.86);
tl.to("#cam-rig", {scale:1.22, y:-60, duration:0.18, ease:"expo.out"}, 58.03);
tl.to("#cam-rig", {scale:1.14, y:-50, duration:0.35, ease:"power2.out"}, 58.95);
tl.to("#cam-rig", {scale:1.25, y:-68, duration:0.18, ease:"expo.out"}, 74.46);
"""

# Replace bh-1..5 animations with rack-focus BLUR-TO-SHARP + BLUR-OUT!
old_bh15_js = """// ★ Beats 1-3: Tharun Behind-Head Opening + "SHARED TO FRIEND" ★
tl.fromTo("#bh-1", {opacity:0, y:26}, {opacity:1, y:0, duration:0.26, ease:"expo.out"}, 0.00);
tl.to("#bh-1", {opacity:0, y:-18, duration:0.15, ease:"power2.in"}, 0.94);
tl.set("#b1-hook", {opacity:0, visibility:"hidden"}, 0.00);

tl.fromTo("#bh-2", {opacity:0, y:28}, {opacity:1, y:0, duration:0.24, ease:"expo.out"}, 1.12);
tl.to("#bh-2", {opacity:0, y:-18, duration:0.14, ease:"power2.in"}, 2.02);

tl.fromTo("#bh-3", {opacity:0, y:26}, {opacity:1, y:0, duration:0.24, ease:"expo.out"}, 2.180);
tl.to("#bh-3", {opacity:0, y:-18, duration:0.14, ease:"power2.in"}, 3.290);
tl.fromTo("#b2-bulb", {opacity:0, scale:0.80}, {opacity:1, scale:1, duration:0.18, ease:"back.out(1.4)"}, 2.180);
tl.to("#b2-ring", {rotation:52, duration:1.22, ease:"sine.inOut", transformOrigin:"50% 50%"}, 2.180);
tl.fromTo("#b2-tag", {opacity:0, y:8}, {opacity:1, y:0, duration:0.15, ease:"back.out(1.5)"}, 2.880);
tl.to("#b2-bulb", {opacity:0, scale:1.08, duration:0.12, ease:"power2.in"}, 3.300);

tl.fromTo("#bh-4", {opacity:0, scale:0.92, y:26}, {opacity:1, scale:1, y:0, duration:0.26, ease:"expo.out"}, 3.450);
tl.fromTo("#g3d-chat", {opacity:0, x:-32, y:18}, {opacity:1, x:0, y:0, duration:0.28, ease:"expo.out"}, 3.570);
tl.fromTo("#g3d-shoe", {opacity:0, x:32, y:16}, {opacity:1, x:0, y:0, duration:0.28, ease:"expo.out"}, 3.670);
tl.to("#g3d-chat, #g3d-shoe", {y:-10, duration:0.65, yoyo:true, repeat:1, ease:"sine.inOut"}, 3.890);
tl.to("#bh-4", {opacity:0, y:-18, duration:0.14, ease:"power2.in"}, 4.420);
tl.to("#g3d-chat, #g3d-shoe", {opacity:0, duration:0.14}, 4.440);

tl.fromTo("#bh-5", {opacity:0, scale:0.90, y:26}, {opacity:1, scale:1, y:0, duration:0.24, ease:"expo.out"}, 4.560);
tl.fromTo("#g3d-ad", {opacity:0, x:-22, scale:0.86}, {opacity:1, x:0, scale:1, duration:0.24, ease:"back.out(1.4)"}, 4.680);
tl.to("#bh-5, #g3d-ad", {opacity:0, y:-16, duration:0.14}, 5.280);"""

new_bh15_js = """// ★ V11 Artistic Unique-Font Behind-Head Reveals (Rack-Focus Blur + Zoom-In Cuts!) ★
tl.set("#b1-hook", {opacity:0, visibility:"hidden"}, 0.00);
tl.fromTo("#bh-1", {opacity:0, scale:0.82, y:26, filter:"blur(18px)"}, {opacity:1, scale:1.0, y:0, filter:"blur(0px)", duration:0.22, ease:"expo.out"}, 1.04);
tl.fromTo("#rack-vignette", {opacity:0}, {opacity:0.55, duration:0.16, yoyo:true, repeat:1}, 1.04);
tl.to("#bh-1", {opacity:0, scale:1.10, filter:"blur(14px)", duration:0.14, ease:"power2.in"}, 2.02);

tl.fromTo("#bh-2", {opacity:0, scale:0.80, y:30, filter:"blur(18px)"}, {opacity:1, scale:1.0, y:0, filter:"blur(0px)", duration:0.22, ease:"expo.out"}, 2.20);
tl.fromTo("#rack-vignette", {opacity:0}, {opacity:0.58, duration:0.18, yoyo:true, repeat:1, immediateRender:false}, 2.20);
tl.to("#bh-2", {opacity:0, scale:1.12, filter:"blur(14px)", duration:0.13, ease:"power2.in"}, 3.24);
tl.fromTo("#b2-bulb", {opacity:0, scale:0.80}, {opacity:1, scale:1, duration:0.18, ease:"back.out(1.4)"}, 2.220);
tl.to("#b2-ring", {rotation:52, duration:1.06, ease:"sine.inOut", transformOrigin:"50% 50%"}, 2.220);
tl.fromTo("#b2-tag", {opacity:0, y:8}, {opacity:1, y:0, duration:0.15, ease:"back.out(1.5)"}, 2.750);
tl.to("#b2-bulb", {opacity:0, scale:1.08, duration:0.12, ease:"power2.in"}, 3.220);

tl.fromTo("#bh-3", {opacity:0, scale:0.82, y:24, filter:"blur(18px)"}, {opacity:1, scale:1.0, y:0, filter:"blur(0px)", duration:0.22, ease:"expo.out"}, 3.38);
tl.fromTo("#rack-vignette", {opacity:0}, {opacity:0.52, duration:0.16, yoyo:true, repeat:1, immediateRender:false}, 3.38);
tl.fromTo("#g3d-chat", {opacity:0, x:-32, y:18}, {opacity:1, x:0, y:0, duration:0.26, ease:"expo.out"}, 3.52);
tl.fromTo("#g3d-shoe", {opacity:0, x:32, y:16}, {opacity:1, x:0, y:0, duration:0.26, ease:"expo.out"}, 3.62);
tl.to("#bh-3", {opacity:0, scale:1.10, filter:"blur(14px)", duration:0.14, ease:"power2.in"}, 4.36);
tl.to("#g3d-chat, #g3d-shoe", {opacity:0, duration:0.14}, 4.38);

tl.fromTo("#bh-4", {opacity:0, scale:0.80, y:28, filter:"blur(20px)"}, {opacity:1, scale:1.0, y:0, filter:"blur(0px)", duration:0.22, ease:"expo.out"}, 4.52);
tl.fromTo("#rack-vignette", {opacity:0}, {opacity:0.62, duration:0.18, yoyo:true, repeat:1, immediateRender:false}, 4.52);
tl.fromTo("#g3d-ad", {opacity:0, x:-22, scale:0.86}, {opacity:1, x:0, scale:1, duration:0.22, ease:"back.out(1.4)"}, 4.64);
tl.to("#bh-4, #g3d-ad", {opacity:0, filter:"blur(14px)", duration:0.14}, 5.28);"""
html = must_replace(html, old_bh15_js, new_bh15_js, "bh-15-artistic-js")

old_bh68_js = """tl.fromTo("#bh-6", {opacity:0, scale:0.92, y:26}, {opacity:1, scale:1, y:0, duration:0.24, ease:"expo.out"}, 12.360);
tl.to("#bh-6", {opacity:0, y:-18, duration:0.14}, 13.060);
tl.fromTo("#bh-7", {opacity:0, scale:0.90, y:24}, {opacity:1, scale:1, y:0, duration:0.22, ease:"expo.out"}, 13.180);
tl.to("#bh-7", {opacity:0, y:-16, duration:0.13}, 13.720);
tl.fromTo("#bh-8", {opacity:0, scale:0.90, y:26}, {opacity:1, scale:1, y:0, duration:0.24, ease:"expo.out"}, 13.850);
tl.fromTo("#b6-badge", {opacity:0, scale:0.86, y:12}, {opacity:1, scale:1, y:0, duration:0.20, ease:"back.out(1.4)"}, 13.890);
tl.to("#bh-8, #b6-badge", {opacity:0, duration:0.13}, 14.500);"""

new_bh68_js = """tl.fromTo("#bh-5", {opacity:0, scale:0.82, y:26, filter:"blur(18px)"}, {opacity:1, scale:1, y:0, filter:"blur(0px)", duration:0.22, ease:"expo.out"}, 12.68);
tl.fromTo("#rack-vignette", {opacity:0}, {opacity:0.54, duration:0.16, yoyo:true, repeat:1, immediateRender:false}, 12.68);
tl.to("#bh-5", {opacity:0, scale:1.10, filter:"blur(14px)", duration:0.12}, 13.28);

tl.fromTo("#bh-6", {opacity:0, scale:0.80, y:22, filter:"blur(16px)"}, {opacity:1, scale:1, y:0, filter:"blur(0px)", duration:0.18, ease:"expo.out"}, 13.40);
tl.to("#bh-6", {opacity:0, scale:1.10, filter:"blur(14px)", duration:0.11}, 13.78);

tl.fromTo("#bh-7", {opacity:0, scale:0.82, y:28, filter:"blur(18px)"}, {opacity:1, scale:1, y:0, filter:"blur(0px)", duration:0.22, ease:"expo.out"}, 13.86);
tl.fromTo("#rack-vignette", {opacity:0}, {opacity:0.60, duration:0.18, yoyo:true, repeat:1, immediateRender:false}, 13.86);
tl.fromTo("#b6-badge", {opacity:0, scale:0.86, y:12}, {opacity:1, scale:1, y:0, duration:0.20, ease:"back.out(1.4)"}, 13.94);
tl.to("#bh-7, #b6-badge", {opacity:0, filter:"blur(12px)", duration:0.14}, 14.52);"""
html = must_replace(html, old_bh68_js, new_bh68_js, "bh-68-artistic-js")

# ── 7B. REDESIGNED BEAT 8 BLUEPRINT VAULT JS (3D Camera Flight + Doors Open + 4 Exhibits!) ──
new_b8_js = """// ★★★ V11.2 BEAT 8: LEMO-OPUSCAR BLUEPRINT CYANOTYPE VAULT (3D Moving Camera + Vault Reveal!) ★★★
tl.fromTo("#b8-orbit", {opacity:1, clipPath:"circle(0% at 50% 50%)"}, {clipPath:"circle(150% at 50% 50%)", duration:0.36, ease:"expo.out"}, 20.820);
tl.fromTo("#tr-iris", {opacity:0.95, scale:0.06}, {opacity:0, scale:1.35, duration:0.42, ease:"expo.out", immediateRender:false}, 20.820);
// 20.82-22.68 "It actually has something else." -> 3D tilted crane push onto locked vault!
tl.fromTo("#b8-cam", {scale:1.42, x:0, y:95, rotateX:24, rotateY:-8}, {scale:1.18, x:0, y:20, rotateX:12, rotateY:3, duration:1.55, ease:"power2.out"}, 20.820);
tl.to("#bp-rings", {rotation:120, svgOrigin:"0 0", duration:4.3, ease:"none"}, 20.820);
tl.fromTo("#bp-mic-rej", {opacity:0, scale:1.35}, {opacity:1, scale:1.0, duration:0.20, ease:"back.out(2.0)"}, 21.150);
tl.to("#bp-mic-rej", {x:-60, opacity:0.22, duration:0.35, ease:"power2.in"}, 22.650);
// Vault shudders right before unlocking on "your digital behavior"!
tl.to("#bp-door-l", {x:-12, duration:0.06, yoyo:true, repeat:3}, 22.72);
tl.to("#bp-door-r", {x:12, duration:0.06, yoyo:true, repeat:3}, 22.72);
// 23.02 "your digital behavior" -> VAULT DOORS SWING WIDE + 3D CAMERA PULL-BACK!
tl.to("#bp-door-l", {scaleX:0, opacity:0.2, duration:0.34, ease:"expo.inOut"}, 23.02);
tl.to("#bp-door-r", {scaleX:0, opacity:0.2, duration:0.34, ease:"expo.inOut"}, 23.02);
tl.fromTo("#bp-core", {scale:0.86}, {scale:1.0, duration:0.30, ease:"back.out(1.7)"}, 23.08);
tl.to("#b8-cam", {scale:1.04, x:0, y:0, rotateX:4, rotateY:0, duration:0.65, ease:"expo.out"}, 23.02);
// Leader lines draw outward + 4 exhibit plates pop in!
tl.to("#bp-l1", {strokeDashoffset:0, duration:0.30, ease:"power2.out"}, 23.28);
tl.fromTo("#bp-ex1", {opacity:0, scale:0.78, y:16}, {opacity:1, scale:1, y:0, duration:0.20, ease:"back.out(1.9)"}, 23.40);
tl.to("#bp-l2", {strokeDashoffset:0, duration:0.30, ease:"power2.out"}, 23.38);
tl.fromTo("#bp-ex2", {opacity:0, scale:0.78, y:16}, {opacity:1, scale:1, y:0, duration:0.20, ease:"back.out(1.9)"}, 23.50);
tl.to("#bp-l3", {strokeDashoffset:0, duration:0.30, ease:"power2.out"}, 23.48);
tl.fromTo("#bp-ex3", {opacity:0, scale:0.78, y:-16}, {opacity:1, scale:1, y:0, duration:0.20, ease:"back.out(1.9)"}, 23.60);
tl.to("#bp-l4", {strokeDashoffset:0, duration:0.30, ease:"power2.out"}, 23.58);
tl.fromTo("#bp-ex4", {opacity:0, scale:0.78, y:-16}, {opacity:1, scale:1, y:0, duration:0.20, ease:"back.out(1.9)"}, 23.70);
// Glowing pulse dots along leaders
tl.fromTo("#bp-d1", {opacity:0, attr:{cx:390, cy:830}}, {opacity:1, attr:{cx:250, cy:645}, duration:0.42, ease:"power1.out"}, 23.55);
tl.fromTo("#bp-d2", {opacity:0, attr:{cx:690, cy:830}}, {opacity:1, attr:{cx:830, cy:645}, duration:0.42, ease:"power1.out"}, 23.65);
tl.fromTo("#bp-d3", {opacity:0, attr:{cx:390, cy:1090}}, {opacity:1, attr:{cx:250, cy:1290}, duration:0.42, ease:"power1.out"}, 23.75);
tl.fromTo("#bp-d4", {opacity:0, attr:{cx:690, cy:1090}}, {opacity:1, attr:{cx:830, cy:1290}, duration:0.42, ease:"power1.out"}, 23.85);
// 24.22 "Think about it." -> Full flat pull-back + gold stamp!
tl.to("#b8-cam", {scale:0.99, rotateX:0, rotateY:0, duration:0.48, ease:"power2.out"}, 24.22);
tl.fromTo("#bp-stamp", {opacity:0, scale:1.7, rotation:-6}, {opacity:1, scale:1, rotation:-2, duration:0.18, ease:"back.out(2.2)"}, 24.22);

// Exit Blueprint cleanly back to live speaker!
tl.to("#b8-orbit", {clipPath:"circle(0% at 50% 50%)", duration:0.32, ease:"power3.in"}, 24.940);
tl.fromTo("#tr-sweep", {opacity:0.92, x:-180}, {opacity:0, x:1160, duration:0.34, ease:"power3.out", immediateRender:false}, 25.060);
tl.set("#b8-orbit", {opacity:0, clipPath:"none"}, 25.300);
"""
html = must_replace_re(html,
    r'// ★ TRANSITION 4 \(Live Speaker -> B8 Orbit\):.*?tl\.set\("#b8-orbit", \{opacity:0, clipPath:"none"\}, [0-9.]+\);',
    new_b8_js,
    "replace-B8-js")

# ── 8. COMIC HISTORY CARTOON JS (Merchant -> Crate Handoff -> Baron -> 32-Piece Cash Splash!) ──
cash_js = []
for i in range(32):
    ang = (i / 32.0) * math.tau + (0.14 if i % 2 else -0.08)
    dist = 360 + (i % 4) * 145
    tx = dist * math.cos(ang)
    ty = dist * math.sin(ang) * 1.32
    rot = (-1 if i % 2 else 1) * (40 + (i * 19) % 140)
    dl = 40.530 + (i % 8) * 0.025
    cash_js.append(
        f'tl.fromTo("#cb-{i}", {{opacity:0, x:0, y:0, scale:0.25, rotation:0}}, '
        f'{{opacity:1, x:{tx:.0f}, y:{ty:.0f}, scale:1.25, rotation:{rot}, duration:0.52, ease:"power3.out"}}, {dl:.3f});'
        f'tl.to("#cb-{i}", {{y:{ty+190:.0f}, rotation:{rot+45}, opacity:0.88, duration:1.10, ease:"power1.in"}}, {dl+0.52:.3f});'
    )

new_b11_b12_js = """// ★★★ V11 #1: COMIC HISTORY CARTOON (Merchant -> Data Crate -> Baron -> FULL-SCREEN Cash Splash!) ★★★
tl.fromTo("#b11-comic", {opacity:1, x:1080}, {x:0, duration:0.30, ease:"expo.out"}, 33.000);
tl.fromTo("#tr-sweep", {opacity:0.92, x:1160}, {opacity:0, x:-180, duration:0.32, ease:"expo.out", immediateRender:false}, 33.000);
tl.set("#comic-spread", {scale:1.0, x:0, y:0}, 33.000);
// Contextual zoom-in on Storefront + Merchant stepping out with crate!
tl.to("#comic-spread", {scale:1.08, x:-40, y:-60, duration:1.20, ease:"power1.inOut"}, 33.30);
tl.fromTo("#cm-merch1", {x:-60, y:30, rotation:-6}, {x:0, y:-18, rotation:4, duration:0.14, ease:"steps(2)"}, 33.24);
tl.to("#cm-merch1", {y:0, rotation:0, duration:0.12, ease:"back.out(2.0)"}, 33.39);
tl.fromTo("#cm-crate1", {opacity:0, scale:0.5}, {opacity:1, scale:1, duration:0.20, ease:"back.out(1.9)"}, 33.65);
tl.fromTo("#cp-p1", {opacity:0, scale:1.24, y:-40}, {opacity:1, scale:1, y:0, duration:0.18, ease:"back.out(1.8)"}, 33.90);
tl.fromTo("#cp-p2", {opacity:0, scale:1.24, y:-40}, {opacity:1, scale:1, y:0, duration:0.18, ease:"back.out(1.8)"}, 34.60);
tl.fromTo("#cp-p3", {opacity:0, scale:1.24, y:-40}, {opacity:1, scale:1, y:0, duration:0.18, ease:"back.out(1.8)"}, 35.30);
tl.to("#cut-line", {strokeDashoffset:-160, duration:2.4, ease:"none"}, 33.80);
tl.fromTo("#cp-pixel", {opacity:0, scale:1.30, y:-50}, {opacity:1, scale:1, y:0, duration:0.22, ease:"back.out(2.0)"}, 36.15);
tl.fromTo("#cm-snip", {opacity:0, scale:0.55}, {opacity:1, scale:1.08, duration:0.16, ease:"back.out(2.2)"}, 36.15);
tl.to("#comic-spread", {x:-58, y:-48, duration:0.06}, 36.15);
tl.to("#comic-spread", {x:-24, y:-70, duration:0.06}, 36.21);
tl.to("#comic-spread", {scale:1.0, x:0, y:0, duration:0.22}, 36.32);

// Whip-pan across comic gutter -> Panel 02!
tl.fromTo("#comic-speed", {opacity:0}, {opacity:0.88, duration:0.08, yoyo:true, repeat:1}, 37.550);
tl.to("#comic-spread", {x:-1160, y:0, scale:1.0, duration:0.30, ease:"expo.inOut"}, 37.600);
tl.fromTo("#cm-merch2", {x:-80, rotation:-5}, {x:0, rotation:2, duration:0.26, ease:"steps(3)"}, 37.90);
tl.fromTo("#cm-baron", {x:80, rotation:4}, {x:0, rotation:-2, duration:0.26, ease:"steps(3)"}, 37.95);
tl.fromTo("#cp2-sig", {opacity:0, scale:1.2, y:-40}, {opacity:1, scale:1, y:0, duration:0.20, ease:"back.out(1.8)"}, 38.45);
// Animated DATA crate flies smoothly from Merchant -> Baron!
tl.fromTo("#cm-crate2", {opacity:0, x:0, y:0, rotation:-8, scale:0.8}, {opacity:1, x:0, y:-20, rotation:-4, scale:1, duration:0.18, ease:"back.out(1.8)"}, 38.45);
tl.to("#cm-crate2", {x:210, y:-120, rotation:8, duration:0.46, ease:"power1.out"}, 38.75);
tl.to("#cm-crate2", {x:420, y:10, rotation:0, scale:0.92, duration:0.42, ease:"power1.in"}, 39.21);
tl.fromTo("#cp2-pay", {opacity:0, scale:1.2, y:44}, {opacity:1, scale:1, y:0, duration:0.20, ease:"back.out(1.8)"}, 39.40);

// ★ 40.53s KICK=1.0: KA-CHING! FULL-SCREEN MONEY SPLASH + TOOTHY GRIN SPARKLES! ★
tl.to("#cm-crate2", {opacity:0, scale:0.4, duration:0.14}, 40.48);
tl.fromTo("#cm-cash", {opacity:0, scale:0.22, rotation:-12}, {opacity:0.96, scale:0.96, rotation:4, duration:0.38, ease:"expo.out"}, 40.530);
tl.to("#cm-cash", {scale:1.06, rotation:9, y:10, duration:1.15, ease:"power1.out"}, 40.920);
""" + "\n".join(cash_js) + """
tl.fromTo("#cm-kaching", {opacity:0, scale:0.45}, {opacity:1, scale:1.10, duration:0.20, ease:"back.out(2.4)"}, 40.540);
tl.fromTo("#cm-spark-l, #cm-spark-r", {opacity:0, scale:0.2, rotation:-25}, {opacity:1, scale:1.15, rotation:15, duration:0.22, ease:"back.out(2.2)", yoyo:true, repeat:3}, 40.560);
tl.to("#cm-merch2, #cm-baron", {y:-28, duration:0.14, yoyo:true, repeat:3, ease:"steps(2)"}, 40.550);
tl.to("#comic-spread", {x:-1178, y:-14, duration:0.05}, 40.530);
tl.to("#comic-spread", {x:-1142, y:16, duration:0.05}, 40.580);
tl.to("#comic-spread", {x:-1160, y:0, duration:0.18, ease:"expo.out"}, 40.630);
// Full 2-panel desk pull-back!
tl.to("#comic-spread", {scale:0.455, x:30, y:520, duration:0.48, ease:"expo.inOut"}, 41.831);
tl.set("#b11-comic", {opacity:0}, 43.180);
"""
html = must_replace_re(html,
    r'// ★ TRANSITION 8 -> B11 Stem: Skewed Editorial Wipe In! ★.*?tl\.set\("#b12-sell", \{opacity:0, clipPath:"none"\}, [0-9.]+\);',
    new_b11_b12_js,
    "replace-B11-B12-js-v11")

# ── 9. HALFTONE DOSSIER BEAT 14 JS (Neural Net Splash + 3 Articulated AI Workers + Stamp Slam!) ──
nn_fire = []
for eid in range(40):
    dt = 46.65 + (eid % 10) * 0.14
    nn_fire.append(f'tl.to("#nne-{eid}", {{opacity:0.95, strokeWidth:7, duration:0.12, yoyo:true, repeat:5}}, {dt:.2f});')
new_b14_js = """// ★★★ V11 #2: LEMO-OPUSCAR HALFTONE DOSSIER — META'S ALGORITHM! ★★★
tl.fromTo("#b14-ai", {opacity:1, clipPath:"circle(0% at 50% 45%)"}, {clipPath:"circle(150% at 50% 45%)", duration:0.36, ease:"expo.out"}, 46.500);
tl.fromTo("#tr-portal", {opacity:0.95, scale:0.08}, {opacity:0, scale:1.50, duration:0.46, ease:"expo.out", immediateRender:false}, 46.500);
tl.to("#hd-rec-dot", {opacity:0.2, duration:0.42, yoyo:true, repeat:14}, 46.60);

// Contextual Camera Moves synced word-by-word!
// 46.50-48.24 "sophisticated algorithm" -> Crash zoom into firing Neural Core!
tl.fromTo("#hd-cam", {scale:1.55, x:0, y:295}, {scale:1.30, x:0, y:220, duration:1.45, ease:"power3.out"}, 46.50);
// 48.24-50.60 "all of the signals from Meta's platform" -> Pull back + pan across Scout & Analyst bots!
tl.to("#hd-cam", {scale:1.06, x:55, y:-25, duration:0.42, ease:"expo.inOut"}, 48.24);
tl.to("#hd-cam", {scale:1.06, x:-55, y:-25, duration:0.42, ease:"expo.inOut"}, 49.40);
// 50.60-52.10 "predict what you..." -> Punch-in onto Exhibit A!
tl.to("#hd-cam", {scale:1.24, x:0, y:-160, duration:0.36, ease:"expo.inOut"}, 50.60);
// 52.10-53.95 "...might actually want to buy!" -> Stamp Slam pull-back (zero overlapping x/y tweens!)
tl.to("#hd-cam", {scale:1.00, duration:0.28, ease:"expo.out"}, 52.10);

// Neural network splashes & fires!
""" + "\n".join(nn_fire) + """
tl.to("#nnn-m-0, #nnn-m-1, #nnn-m-2, #nnn-m-3, #nnn-m-4", {scale:1.28, transformOrigin:"50% 50%", duration:0.14, stagger:0.06, yoyo:true, repeat:7}, 46.70);
tl.to("#nnn-i-0, #nnn-i-1, #nnn-i-2, #nnn-i-3", {scale:1.18, transformOrigin:"50% 50%", duration:0.16, stagger:0.08, yoyo:true, repeat:6}, 47.05);
tl.to("#nnn-o-0, #nnn-o-1, #nnn-o-2, #nnn-o-3", {scale:1.22, transformOrigin:"50% 50%", duration:0.16, stagger:0.07, yoyo:true, repeat:6}, 48.35);

// 3 Full-Body AI Workers pop in & act on comic twos!
tl.fromTo("#hd-bot-scout", {y:90, scale:0.86, opacity:0}, {y:0, scale:1, opacity:1, duration:0.28, ease:"back.out(1.9)"}, 48.35);
tl.fromTo("#hd-bot-analyst", {y:90, scale:0.86, opacity:0}, {y:0, scale:1, opacity:1, duration:0.28, ease:"back.out(1.9)"}, 48.62);
tl.fromTo("#hd-bot-chief", {y:80, scale:0.88, opacity:0}, {y:0, scale:1, opacity:1, duration:0.28, ease:"back.out(1.9)"}, 48.90);
tl.to("#scout-arm-r", {rotation:-22, transformOrigin:"0px 0px", duration:0.24, yoyo:true, repeat:10, ease:"steps(2)"}, 48.65);
tl.to("#analyst-arm-l", {rotation:18, transformOrigin:"0px 0px", duration:0.24, yoyo:true, repeat:10, ease:"steps(2)"}, 48.85);
tl.to("#hd-bot-scout, #hd-bot-analyst", {y:-16, duration:0.26, yoyo:true, repeat:9, ease:"steps(2)"}, 49.00);
tl.to("#hd-yarn-l, #hd-yarn-r", {strokeDashoffset:-100, duration:3.5, ease:"none"}, 48.50);

// Decoy Guesses -> Real Sneaker Target Lock -> HUGE RUBBER STAMP SLAM!
tl.fromTo("#hd-guess-1", {opacity:0, scale:0.72}, {opacity:1, scale:1, duration:0.18, ease:"back.out(1.8)"}, 50.80);
tl.set("#hd-pct", {textContent:"HEADPHONES… 38%"}, 50.80);
tl.to("#hd-bar", {width:"38%", backgroundColor:"#E04A2F", duration:0.35, ease:"power2.out"}, 50.80);
tl.to("#hd-guess-1", {opacity:0, scale:0.78, duration:0.12}, 51.30);

tl.fromTo("#hd-guess-2", {opacity:0, scale:0.72}, {opacity:1, scale:1, duration:0.18, ease:"back.out(1.8)"}, 51.40);
tl.set("#hd-pct", {textContent:"SMARTWATCH… 64%"}, 51.40);
tl.to("#hd-bar", {width:"64%", backgroundColor:"#E0A23A", duration:0.35, ease:"power2.out"}, 51.40);
tl.to("#hd-guess-2", {opacity:0, scale:0.78, duration:0.12}, 51.98);

// ★ 52.10s: SNEAKER LOCK + 2.6x -> 1.0x RUBBER STAMP SLAM + SCREEN SHAKE! ★
tl.fromTo("#hd-target", {opacity:0, scale:0.65}, {opacity:1, scale:1, duration:0.22, ease:"back.out(2.0)"}, 52.08);
tl.to("#hd-bar", {width:"98.4%", backgroundColor:"#2563EB", duration:0.28, ease:"expo.out"}, 52.08);
tl.set("#hd-pct", {textContent:"★ 98.4% MATCH · LOCKED!"}, 52.10);
tl.fromTo("#chief-arm-r", {rotation:-45}, {rotation:24, duration:0.12, ease:"power3.in"}, 52.00);
tl.fromTo("#hd-stamp", {opacity:0, scale:2.65, rotation:-20}, {opacity:1, scale:1.0, rotation:-11, duration:0.10, ease:"power4.in"}, 52.10);
tl.to("#hd-stamp", {scale:1.06, duration:0.08, yoyo:true, repeat:1}, 52.20);
tl.fromTo("#hd-burst-rays", {opacity:0, scale:0.3, transformOrigin:"540px 1165px"}, {opacity:0.9, scale:1.15, duration:0.32, ease:"expo.out"}, 52.10);
tl.to("#hd-burst-rays", {opacity:0, duration:0.55}, 52.65);
tl.to("#hd-cam", {x:-16, y:12, duration:0.05}, 52.10);
tl.to("#hd-cam", {x:14, y:-10, duration:0.05}, 52.15);
tl.to("#hd-cam", {x:0, y:0, duration:0.14, ease:"expo.out"}, 52.20);

// Portal Collapse back to Live Speaker!
tl.to("#b14-ai", {clipPath:"circle(0% at 50% 45%)", duration:0.34, ease:"power3.in"}, 53.670);
tl.fromTo("#tr-portal", {opacity:0.95, scale:1.45}, {opacity:0, scale:0.06, duration:0.38, ease:"power3.inOut", immediateRender:false}, 53.710);
tl.set("#b14-ai", {opacity:0, clipPath:"none"}, 54.070);
"""
html = must_replace_re(html,
    r'// ★★★ TRANSITION 11 -> REDESIGNED BEAT 14:.*?tl\.set\("#b14-ai", \{opacity:0, clipPath:"none"\}, [0-9.]+\);',
    new_b14_js,
    "replace-B14-js-v11")

# ── 10. WORD-SYNCED BEAT 17 ASSEMBLY-LINE FACTORY JS ("OTHER APPLICATIONS" -> META HQ!) ──
def bez(p0, p1, p2, p3, steps=8):
    pts = []
    for k in range(steps + 1):
        u = k / steps
        x = (1-u)**3*p0[0] + 3*(1-u)**2*u*p1[0] + 3*(1-u)*u**2*p2[0] + u**3*p3[0]
        y = (1-u)**3*p0[1] + 3*(1-u)**2*u*p1[1] + 3*(1-u)*u**2*p2[1] + u**3*p3[1]
        pts.append((x, y))
    return pts

def pipe_packet_js(sel, pts, t0, dur=0.58):
    lines = [f'tl.set("{sel}", {{opacity:0, x:{pts[0][0]:.1f}, y:{pts[0][1]:.1f}}}, {t0:.3f});',
             f'tl.to("{sel}", {{opacity:1, duration:0.06}}, {t0:.3f});']
    dt = dur / (len(pts) - 1)
    for i in range(1, len(pts)):
        lines.append(f'tl.to("{sel}", {{x:{pts[i][0]:.1f}, y:{pts[i][1]:.1f}, duration:{dt:.3f}, ease:"none"}}, {t0 + (i-1)*dt:.3f});')
    lines.append(f'tl.to("{sel}", {{opacity:0, duration:0.08}}, {t0+dur:.3f});')
    return "\n".join(lines)

p1_js = pipe_packet_js("#al-pkt-1", bez((428,575),(495,575),(490,960),(566,960)), 63.10, 0.56) + "\n" + pipe_packet_js("#al-pkt-1", bez((428,575),(495,575),(490,960),(566,960)), 65.80, 0.58)
p2_js = pipe_packet_js("#al-pkt-2", bez((428,1005),(495,1005),(490,1070),(566,1070)), 63.75, 0.56) + "\n" + pipe_packet_js("#al-pkt-2", bez((428,1005),(495,1005),(490,1070),(566,1070)), 65.85, 0.58)
p3_js = pipe_packet_js("#al-pkt-3", bez((428,1435),(495,1435),(490,1185),(566,1185)), 64.25, 0.56) + "\n" + pipe_packet_js("#al-pkt-3", bez((428,1435),(495,1435),(490,1185),(566,1185)), 65.90, 0.58)

new_b17_js = """// ★★★ V11 #3: WORD-SYNCED ASSEMBLY-LINE DIAGRAM ("OTHER APPLICATIONS" -> META HQ!) ★★★
tl.fromTo("#b17-factory", {opacity:1, clipPath:"inset(0% 50% 0% 50%)"}, {clipPath:"inset(0% 0% 0% 0%)", duration:0.26, ease:"expo.out"}, 62.500);
// 62.50-63.45 "...need to buy": zoom tightly onto SHOPPING APPS factory!
tl.fromTo("#al-cam", {scale:1.68, x:310, y:430}, {scale:1.62, x:290, y:415, duration:0.90, ease:"power2.out"}, 62.500);
tl.fromTo("#al-worker", {rotation:-5}, {rotation:9, duration:0.18, yoyo:true, repeat:5, ease:"power2.inOut"}, 62.55);
tl.fromTo("#al-cargo", {x:-32}, {x:28, duration:0.75, ease:"power1.inOut"}, 62.55);
tl.to("#fn-1", {backgroundColor:"#E04A2F", color:"#F4EFE6", scale:1.18, duration:0.16, ease:"back.out(2.0)"}, 62.58);

// 63.45-64.65 "using these entire signals": whip across SEARCH -> WEBSITES factories!
tl.set("#al-stub", {textContent:"SIGNALS"}, 63.45);
tl.set("#al-ttext", {textContent:"Search & website actions become signals"}, 63.45);
tl.to("#al-cam", {scale:1.58, x:285, y:-45, duration:0.32, ease:"expo.inOut"}, 63.45);
tl.fromTo("#al-sieve", {x:-8}, {x:8, y:-4, duration:0.08, yoyo:true, repeat:9, ease:"none"}, 63.50);
tl.to("#al-cam", {scale:1.58, x:285, y:-460, duration:0.32, ease:"expo.inOut"}, 64.08);
tl.fromTo("#al-press", {scaleY:1.0}, {scaleY:0.89, duration:0.09, yoyo:true, repeat:3, ease:"power3.inOut"}, 64.15);
tl.fromTo("#al-stamp-tag", {opacity:0, scale:1.6}, {opacity:1, scale:1.0, duration:0.18, ease:"back.out(2.2)"}, 64.22);

// 64.75-65.70 "...it collected": push into META HQ Master Brain + smiling Landlord!
tl.set("#al-stub", {textContent:"COLLECTED"}, 64.75);
tl.set("#al-ttext", {textContent:"Meta HQ & Landlord gather every packet"}, 64.75);
tl.to("#al-cam", {scale:1.48, x:-275, y:-55, duration:0.36, ease:"expo.inOut"}, 64.75);
tl.fromTo("#al-baron", {y:16, rotation:-3}, {y:-10, rotation:3, duration:0.24, yoyo:true, repeat:4, ease:"steps(2)"}, 64.80);
tl.fromTo("#al-brain", {scale:1.0}, {scale:1.08, duration:0.22, yoyo:true, repeat:4, ease:"power2.out"}, 64.80);
tl.to("#al-core-glow", {opacity:0.62, attr:{r:182}, duration:0.24, yoyo:true, repeat:4, ease:"sine.inOut"}, 64.80);
tl.to("#al-core-ring", {rotation:180, transformOrigin:"795px 1095px", duration:2.4, ease:"none"}, 64.75);

// 65.70-67.15 "...from other applications": GREAT PULL-BACK showing ALL 3 factories pumping simultaneously!
tl.set("#al-stub", {textContent:"ALL APPS"}, 65.70);
tl.set("#al-ttext", {textContent:"Other apps feed signals → ads in your feed"}, 65.70);
tl.to("#al-cam", {scale:0.96, x:0, y:-26, duration:0.52, ease:"expo.out"}, 65.70);
tl.to("#al-smoke-1, #al-smoke-2, #al-smoke-3", {y:-16, opacity:0.35, duration:0.75, yoyo:true, repeat:3, ease:"sine.inOut"}, 62.60);
""" + "\n" + p1_js + "\n" + p2_js + "\n" + p3_js + """

tl.set("#tr-curt-l, #tr-curt-r", {opacity:1, x:0}, 67.10);
tl.set("#b17-factory", {opacity:0, clipPath:"none"}, 67.14);
tl.to("#tr-curt-l", {x:-620, duration:0.36, ease:"power3.inOut"}, 67.12);
tl.to("#tr-curt-r", {x:620, duration:0.36, ease:"power3.inOut"}, 67.12);
tl.set("#tr-curt-l, #tr-curt-r", {opacity:0, x:0}, 67.50);
"""
html = must_replace_re(html,
    r'// ★ TRANSITION 14 -> B17 Landlord HQ: Dual Gate Zoom-Open Reveal! ★.*?tl\.set\("#tr-curt-l, #tr-curt-r", \{opacity:0, x:0\}, [0-9.]+\);',
    new_b17_js,
    "replace-B17-js-v11")

# Add contextual face zoom cuts + Librosa pulses!
beat_js_lines = [extra_face_zooms, "\n// ★★★ V11 LIBROSA BEAT PULSES (103.531 BPM) ★★★"]
for bt in [b for b in BEATS if 9.0 <= b <= 11.8]:
    fi = min(len(PERC)-1, int(round(bt * 30)))
    beat_js_lines.append(f'tl.to("#b5-tile", {{scale:{1.0 + 0.045*max(0.35, PERC[fi]):.3f}, duration:0.08, yoyo:true, repeat:1, ease:"power2.out"}}, {bt:.3f});')
for bt in [b for b in BEATS if 21.0 <= b <= 24.9]:
    fi = min(len(KICK)-1, int(round(bt * 30)))
    if KICK[fi] > 0.35:
        beat_js_lines.append(f'tl.to("#bp-core", {{scale:{1.0 + 0.03*KICK[fi]:.3f}, duration:0.08, yoyo:true, repeat:1}}, {bt:.3f});')
beat_js_lines.append('tl.to("#b18-card", {scale:1.022, duration:0.10, yoyo:true, repeat:1, ease:"power2.out"}, 78.147);')
html = must_replace(html, "</script>", "\n".join(beat_js_lines) + "\n</script>", "librosa-pulses-v11")

# ── 11. UNIFIED SIGNATURE PALETTE: "MARBLE & COPPER" (Extracted directly from speaker_v6_graded.mp4!) ──
# Source pixels: Shadows #17130C / Turtleneck #1F1C14 | Slate Marble #4C5457-#6B7E81 | Veins #BEB5AE
#                Terracotta Skin Key #BC713E / #996746 | Brass Frame #8F6650
PALETTE_MAP = {
    # Deep Espresso / Obsidian Marble Dark Grounds & Ink (replaces cold SaaS navy)
    "#0F172A": "#1A1611",
    "#182032": "#1A1611",
    "#0B0F19": "#161919",
    "#050914": "#111313",
    "#0D1730": "#1F2728",
    "#1B3263": "#2E4042",
    "#1E293B": "#252D2E",
    "#1E3A8A": "#2E4B50",
    # Signature Verdigris Petrol Teal & Sea-Glass (replaces generic #2563EB electric blue)
    "#2563EB": "#3E7A82",
    "#60A5FA": "#6DA1A7",
    "#93C5FD": "#96C0C4",
    # Antique Brass & Burnished Ochre (replaces bright lemon yellow / raw gold)
    "#E0A23A": "#D49642",
    "#F3B23A": "#D49642",
    "#FBBF24": "#DFAA58",
    "#FDE047": "#E8C374",
    "#FDE68A": "#EBD4A0",
    # Kiln Rust / Burnished Terracotta (harmonizes red stamps & alerts with skin warmth)
    "#E04A2F": "#C25536",
    "#F87171": "#D67C60",
    "#FCA5A5": "#E3A793",
    "#FFF1F2": "#F6EAE4",
    # Muted Petrol-Sage Accents (replaces neon emerald greens so bills & badges feel cohesive)
    "#059669": "#2F666B",
    "#10B981": "#4E8A8F",
    "#047857": "#245257",
    "#34D399": "#71A9AD",
    "#ECFDF5": "#E7F0EE",
    # Warm Marble Vein Parchment & Stone Neutrals (replaces stark cool white/slate grays)
    "#F6F7FA": "#EFE9DF",
    "#F4EFE6": "#EFE9DF",
    "#DFD4C0": "#E1D7C8",
    "#EFF6FF": "#E8EEEE",
    "#F1F5F9": "#EAE4DA",
    "#CBD5E1": "#C4BCB2",
    "#64748B": "#6C6961",
    "#334155": "#444038",
    "#FFFFFF": "#F7F3EC",
}
RGBA_MAP = [
    ("rgba(15,23,42,", "rgba(26,22,17,"),
    ("rgba(6,9,18,", "rgba(20,17,13,"),
    ("rgba(37,99,235,", "rgba(62,122,130,"),
    ("rgba(147,197,253,", "rgba(150,192,196,"),
    ("rgba(224,162,58,", "rgba(212,150,66,"),
    ("rgba(246,247,250,", "rgba(239,233,223,"),
    ("rgba(244,239,230,", "rgba(239,233,223,"),
]
# Single-pass regex so replacement targets never double-replace each other!
hex_re = re.compile("|".join(re.escape(k) for k in PALETTE_MAP.keys()), re.IGNORECASE)
html = hex_re.sub(lambda m: PALETTE_MAP[m.group(0).upper()], html)
for old_rg, new_rg in RGBA_MAP:
    html = html.replace(old_rg, new_rg)

# Give Blueprint & Halftone Dossier dark slate-petrol walls (subtle green-slate depth echoing the marble wall!)
html = html.replace(".bp-root {\n    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 21; overflow: hidden;\n    perspective: 1400px;\n    background-color: #1A1611;",
                    ".bp-root {\n    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 21; overflow: hidden;\n    perspective: 1400px;\n    background-color: #1D2526;")
html = html.replace(".hd-root {\n    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 23; overflow: hidden;\n    background-color: #1A1611;",
                    ".hd-root {\n    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 23; overflow: hidden;\n    background-color: #1B2122;")
html = html.replace(".comic-table {\n    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 22; overflow: hidden;\n    background:\n      repeating-linear-gradient(11deg, rgba(26,22,17,0.08) 0 2px, transparent 2px 14px),\n      radial-gradient(ellipse at 50% 45%, #444038 0%, #1A1611 100%);",
                    ".comic-table {\n    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 22; overflow: hidden;\n    background:\n      repeating-linear-gradient(11deg, rgba(26,22,17,0.10) 0 2px, transparent 2px 14px),\n      radial-gradient(ellipse at 50% 45%, #3C494B 0%, #1A1D1D 100%);")

# Ensure pre-made vintage illustration PNGs blend harmoniously with warm editorial tones (skip live video & real sneaker!)
html = html.replace("</style>", "\n  img[src*='v9_'] { filter: saturate(0.88) sepia(0.08) contrast(1.03); }\n  .al-root { background: #EFE9DF; }\n  .paper-bg { background: #EFE9DF !important; }\n  .split-light { background: #EFE9DF !important; }\n</style>", 1)

out_path = os.path.join(PROJ, "index.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html)
print(f"WROTE V11 MARBLE & COPPER {out_path} ({len(html):,} bytes!)")
