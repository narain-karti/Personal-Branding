"""
Build Edit-Kit V12 ("Dark Dossier x Creator Keynote") inside reel_05_editkit/.
Uses:
  - Color-graded original footage: media/speaker_v6_graded.mp4 + voice_v6.wav
  - Exact zero-drift 265-word timestamps from reel_04_project/assets/v6_timeline_map.json
  - Edit-Kit MotionKit (MK.captions, MK.zoom, MK.lead, MK.popIn, MK.strike, MK.chipIn, MK.draw, MK.flash, MK.click)
  - Edit-Kit CreatorFX (CF.lightStage, CF.chat, CF.decode, CF.folder, CF.openFolder, CF.progress, CF.rise, CF.fall)
  - Locked Marble & Copper brand palette (brand.json) + 3:4 Grid View safe zones (y:240-1680, x<=905 if y>=1170)
  - Emits cues.json for Edit-Kit sound/scripts/sfx_music.py (100% copyright-free code-generated SFX + music!)
"""
import html as htmllib
import json, os

PROJ = r"c:\Users\pnara\Downloads\Personal Branding\reel_05_editkit"
MAP = json.load(open(r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project\assets\v6_timeline_map.json", encoding="utf-8"))
DUR = round(MAP["total_dur"], 3)        # 78.967
SPK_DUR = round(MAP["speaker_dur"], 3)  # 76.767
RAW_WORDS = MAP["words"]

# Format words for MK.captions: [[text, start, end], ...]
WORDS = [[w["text"], round(w["start"], 3), round(w["end"], 3)] for w in RAW_WORDS]

# Windows where kinetic captions hide so zero double-text ever competes with a hero word / card / stage
HIDE = [
    [0.00, 4.38],    # Beat 1: CF.chat hook card owns chest band
    [10.20, 12.18],  # Beat 3: LISTENING strike + red-X chip
    [12.95, 14.48],  # Beat 4: "the real reason is PREDICTION" decode
    [22.40, 25.28],  # Beat 6: DIGITAL BEHAVIOR + hero CF.folder
    [57.85, 59.10],  # Beat 11: COINCIDENCE strike
    [76.55, DUR],    # Beat 14: End card
]

# Frame-accurate SFX cue list (impact frames, spaced >= 0.25s, Edit-Kit cue types: pop/click/whoosh/swipe/hit/shimmer)
CUES = [
    {"t": 0.22, "cue": "hit",     "fx": "Hook badge decode"},
    {"t": 1.82, "cue": "pop",     "fx": "Chat msg 1: shoes"},
    {"t": 3.54, "cue": "click",   "fx": "Chat msg 2: friend reply"},
    {"t": 4.65, "cue": "whoosh",  "fx": "CamBox split: IG ad"},
    {"t": 5.80, "cue": "pop",     "fx": "AD IN FEED chip"},
    {"t": 8.85, "cue": "whoosh",  "fx": "CamFull myth bust"},
    {"t": 10.56,"cue": "pop",     "fx": "LISTENING hero word"},
    {"t": 11.32,"cue": "swipe",   "fx": "Strike across LISTENING"},
    {"t": 11.68,"cue": "click",   "fx": "Mic NOT recording X-chip"},
    {"t": 13.65,"cue": "hit",     "fx": "CF.decode PREDICTION"},
    {"t": 16.66,"cue": "click",   "fx": "Status strip Mic OFF"},
    {"t": 19.08,"cue": "shimmer", "fx": "Progress bar -> Predict"},
    {"t": 20.92,"cue": "whoosh",  "fx": "PiP shrink + Dark Stage"},
    {"t": 23.16,"cue": "hit",     "fx": "CF.decode DIGITAL BEHAVIOR"},
    {"t": 23.75,"cue": "shimmer", "fx": "CF.folder opens 4 papers"},
    {"t": 25.55,"cue": "whoosh",  "fx": "CamBox + dark monitor"},
    {"t": 27.56,"cue": "click",   "fx": "Tick: Searched"},
    {"t": 30.42,"cue": "click",   "fx": "Cursor click Add to Cart"},
    {"t": 31.64,"cue": "pop",     "fx": "Tick: Wish List"},
    {"t": 33.05,"cue": "whoosh",  "fx": "PiP + Data Pipeline"},
    {"t": 33.84,"cue": "pop",     "fx": "Node 1: Shoe Store"},
    {"t": 36.50,"cue": "swipe",   "fx": "Line draw -> Pixel Signal"},
    {"t": 40.32,"cue": "hit",     "fx": "Node 3: Meta Ads Auction"},
    {"t": 42.85,"cue": "whoosh",  "fx": "CamBox: IG Why This Ad"},
    {"t": 44.14,"cue": "pop",     "fx": "Meta Ads Network chip"},
    {"t": 46.55,"cue": "hit",     "fx": "Flash + Neural Console"},
    {"t": 49.90,"cue": "click",   "fx": "Neural synapses fire"},
    {"t": 51.80,"cue": "shimmer", "fx": "CF.decode HIGH INTENT"},
    {"t": 53.66,"cue": "pop",     "fx": "Sneaker prediction lock"},
    {"t": 54.28,"cue": "whoosh",  "fx": "CamFull breath"},
    {"t": 58.21,"cue": "pop",     "fx": "COINCIDENCE word"},
    {"t": 58.48,"cue": "swipe",   "fx": "Strike COINCIDENCE"},
    {"t": 59.26,"cue": "whoosh",  "fx": "CamBox: IG Your Activity"},
    {"t": 60.30,"cue": "click",   "fx": "Activity proof chip"},
    {"t": 63.15,"cue": "whoosh",  "fx": "PiP + Apps -> Folder"},
    {"t": 64.16,"cue": "swipe",   "fx": "Signal beams into folder"},
    {"t": 65.98,"cue": "shimmer", "fx": "Folder pulse complete"},
    {"t": 67.16,"cue": "whoosh",  "fx": "CamFull finale push"},
    {"t": 69.24,"cue": "pop",     "fx": "X-chip: Not the mic"},
    {"t": 71.56,"cue": "hit",     "fx": "Flash + The algorithm chip"},
    {"t": 74.12,"cue": "shimmer", "fx": "Key glow on predict"},
    {"t": 76.78,"cue": "hit",     "fx": "End card @narain_karti"},
    {"t": 77.48,"cue": "click",   "fx": "Follow -> Following click"},
]

html = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Your Phone Is Not Listening - @narain_karti (Edit Kit V12)</title>
    <script src="gsap.min.js"></script>
    <script src="motionkit.js"></script>
    <script src="creatorfx.js"></script>
    <link rel="stylesheet" href="motionkit.css" />
    <link rel="stylesheet" href="creatorfx.css" />
    <style>
      @font-face {{ font-family: "Inter Tight"; src: url("fonts/InterTight.ttf") format("truetype"); font-weight: 100 900; }}
      @font-face {{ font-family: "Instrument Serif"; src: url("fonts/InstrumentSerif-Italic.ttf") format("truetype"); font-style: italic; }}
      @font-face {{ font-family: "JetBrains Mono"; src: url("fonts/JetBrainsMono.ttf") format("truetype"); font-weight: 100 800; }}

      :root {{
        --mk-bg: #0f1415;
        --mk-text: #f5f2ea;
        --mk-ink: #14120e;
        --mk-accent: #54a7b0;
        --mk-cap-color: #82cbd3;
        --mk-accent-glow: rgba(84,167,176,0.52);
        --mk-second: #d49642;
        --mk-neg: #e05a3a;
        --mk-muted: rgba(245,242,234,0.78);
        --mk-display: "Inter Tight", sans-serif;
        --mk-serif: "Instrument Serif", serif;
        --mk-mono: "JetBrains Mono", monospace;
        --mk-cap-lead: 58px;
        --mk-cap-key: 86px;
      }}

      * {{ box-sizing: border-box; }}
      body {{ margin: 0; background: var(--mk-bg); overflow: hidden; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--mk-bg); font-family: var(--mk-display); color: var(--mk-text); }}

      /* ── Studio Background Stage (Marble & Copper Dark Glass) ── */
      #stageBg {{ position: absolute; inset: 0; z-index: 1; }}
      #stageBg .cf-blob {{ opacity: 0.55; }}

      /* ── Speaker Camera Wrapper (never fights inner MK.zoom!) ── */
      #camWrap {{
        position: absolute; inset: 0; z-index: 6; overflow: hidden;
        transform-origin: 50% 35%; clip-path: inset(0px 0px 0px 0px round 0px);
        background: #0f1415; will-change: transform, clip-path;
      }}
      #cam {{ position: absolute; inset: 0; transform-origin: 52% 42%; will-change: transform; }}
      #cam video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      .top-scrim {{
        position: absolute; left: 0; right: 0; top: 0; height: 245px; pointer-events: none;
        background: linear-gradient(to bottom, rgba(11,15,16,0.76) 0%, rgba(11,15,16,0.28) 55%, rgba(11,15,16,0) 100%);
      }}
      #camScrim {{
        position: absolute; left: 0; right: 0; bottom: 0; height: 50%; pointer-events: none;
        background: linear-gradient(to bottom, rgba(15,20,21,0) 0%, rgba(15,20,21,0.52) 48%, rgba(15,20,21,0.78) 100%);
      }}
      /* Thin rounded border ring visible when speaker is in PiP or CamBox */
      #camBorder {{
        position: absolute; z-index: 7; pointer-events: none; opacity: 0;
        border: 3px solid rgba(130,203,211,0.55); box-shadow: 0 24px 64px rgba(0,0,0,0.55);
      }}

      /* ── Overlay Layers ── */
      .mk-layer {{ position: absolute; inset: 0; z-index: 16; pointer-events: none; }}
      .fx-panel {{ position: absolute; inset: 0; z-index: 12; opacity: 0; pointer-events: none; }}

      /* ── MotionKit Caption Slot (Strictly inside 3:4 & clear of right UI rail!) ── */
      #caps {{
        position: absolute; left: 90px; width: 780px; top: 1185px; height: 260px; z-index: 26;
      }}
      #caps .mk-cap {{ column-gap: 14px; row-gap: 2px; }}
      #caps .mk-cw.key {{ letter-spacing: -0.015em; word-spacing: 0.06em; }}

      /* ── Minimal Editorial Glass Cards (Marble & Copper) ── */
      .v12-glass {{
        background: linear-gradient(155deg, rgba(28,37,38,0.88), rgba(16,21,22,0.92));
        border: 1.5px solid rgba(150,192,196,0.26);
        box-shadow: 0 26px 64px rgba(0,0,0,0.48), inset 0 1px 0 rgba(245,242,234,0.12);
        border-radius: 26px; backdrop-filter: blur(18px);
      }}
      .v12-pill {{
        display: inline-flex; align-items: center; gap: 12px; padding: 13px 26px;
        border-radius: 999px; font-family: var(--mk-display); font-weight: 700; font-size: 28px;
        color: var(--mk-text);
      }}
      .v12-eyebrow {{
        font-family: var(--mk-display); font-weight: 600; font-size: 22px; color: var(--mk-muted);
        letter-spacing: 0.01em;
      }}
      .v12-kicker-dot {{
        width: 11px; height: 11px; border-radius: 50%; background: var(--mk-accent);
        box-shadow: 0 0 12px var(--mk-accent-glow); display: inline-block;
      }}

      /* ── Phone Bezel for Real IG Recordings (y: 256-850, centered over CamBox!) ── */
      .v12-phone {{
        position: absolute; left: 50%; margin-left: -178px; top: 262px; width: 356px; height: 616px;
        border-radius: 42px; background: #14120e; padding: 11px;
        border: 2.5px solid rgba(150,192,196,0.34);
        box-shadow: 0 34px 72px rgba(0,0,0,0.58), inset 0 1px 0 rgba(245,242,234,0.18);
      }}
      .v12-phone-scr {{ width: 100%; height: 100%; border-radius: 32px; overflow: hidden; background: #0f1415; }}
      .v12-phone-scr video {{ width: 100%; height: 100%; object-fit: cover; }}

      /* ── Matte Dark Monitor for Real Shopping Recording ── */
      .v12-mon {{
        position: absolute; left: 74px; top: 262px; width: 932px; height: 486px;
        border-radius: 22px; background: #14120e; padding: 20px 14px 14px;
        border: 2.5px solid #54a7b0;
        box-shadow: 0 32px 68px rgba(0,0,0,0.56), inset 0 1px 0 rgba(245,242,234,0.15);
      }}
      .v12-mon-cam {{ position: absolute; top: 7px; left: 50%; width: 7px; height: 7px; margin-left: -3.5px; border-radius: 50%; background: #54a7b0; }}
      .v12-mon-scr {{ width: 100%; height: 100%; border-radius: 10px; overflow: hidden; display: flex; flex-direction: column; background: #0f1415; }}
      .v12-mon-bar {{ height: 36px; flex: none; background: #202829; display: flex; align-items: center; gap: 8px; padding: 0 14px; }}
      .v12-dot {{ width: 11px; height: 11px; border-radius: 50%; }}
      .v12-url {{
        margin-left: 10px; flex: 1; height: 22px; border-radius: 6px; background: #14120e;
        color: rgba(245,242,234,0.88); font-family: var(--mk-mono); font-size: 13px; font-weight: 500;
        display: flex; align-items: center; padding: 0 12px;
      }}
      .v12-mon-vid {{ flex: 1; overflow: hidden; position: relative; }}
      .v12-mon-vid video {{ width: 100%; height: 100%; object-fit: cover; }}
      .v12-mon-neck {{ position: absolute; left: 50%; margin-left: -46px; top: 746px; width: 92px; height: 24px; background: #1b2223; border-left: 2px solid #2b3536; border-right: 2px solid #2b3536; }}
      .v12-mon-base {{ position: absolute; left: 50%; margin-left: -130px; top: 768px; width: 260px; height: 13px; border-radius: 7px 7px 3px 3px; background: #14120e; border-top: 2px solid #54a7b0; }}

      /* ── Animated Cursor + Ripple for MK.click ── */
      #shCursor {{ position: absolute; left: 190px; top: 310px; width: 38px; height: 46px; z-index: 25; opacity: 0; filter: drop-shadow(0 6px 10px rgba(0,0,0,0.55)); }}
      #shRipple {{ position: absolute; left: 742px; top: 530px; width: 76px; height: 76px; border-radius: 50%; border: 4px solid #d49642; opacity: 0; z-index: 24; }}

      /* ── Beat 3 & 11 Strike Lines ── */
      .v12-strike {{
        position: absolute; height: 14px; border-radius: 7px; background: var(--mk-text);
        box-shadow: 0 4px 18px rgba(0,0,0,0.55); transform-origin: 0 50%; transform: scaleX(0);
      }}

      /* ── Hero Folder custom Marble & Copper tweak ── */
      #heroFolder .cf-lbl span {{ background: rgba(15,20,21,0.88); border-color: rgba(130,203,211,0.34); font-size: 24px; }}
      #heroFolder .cf-paper {{ background: #f5f2ea; color: #14120e; }}

      /* ── Beat 8 Node Cards ── */
      .pipe-card {{
        position: absolute; left: 112px; width: 760px; padding: 24px 30px;
        display: flex; align-items: center; gap: 22px; opacity: 0;
      }}
      .pipe-num {{
        width: 58px; height: 58px; border-radius: 16px; flex: none;
        display: grid; place-items: center; font-family: var(--mk-mono); font-weight: 700; font-size: 24px;
        background: rgba(84,167,176,0.18); border: 1.5px solid #54a7b0; color: #82cbd3;
      }}
      .pipe-title {{ font-weight: 800; font-size: 36px; color: var(--mk-text); line-height: 1.05; }}
      .pipe-sub {{ font-weight: 500; font-size: 24px; color: var(--mk-muted); margin-top: 4px; }}

      /* ── Beat 10 Neural Signal Pills ── */
      .nn-chip {{
        position: absolute; width: 186px; padding: 12px 10px; border-radius: 16px; text-align: center;
        font-weight: 700; font-size: 22px; color: var(--mk-text); opacity: 0;
      }}

      /* ── Beat 12 Source Chips around Folder ── */
      .src-chip {{
        position: absolute; padding: 14px 26px; border-radius: 999px; font-weight: 700; font-size: 26px;
        color: var(--mk-text); opacity: 0;
      }}

      /* ── End Card Button ── */
      .cta-btn {{
        display: inline-flex; align-items: center; justify-content: center; gap: 10px;
        padding: 18px 46px; border-radius: 999px; font-weight: 800; font-size: 30px;
        background: #f5f2ea; color: #14120e; box-shadow: 0 18px 44px rgba(0,0,0,0.45);
      }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{DUR}">
      <!-- Drifting Marble & Copper Dark Glass Stage -->
      <div id="stageBg"></div>

      <!-- ★ SPEAKER CAMERA WRAPPER (one unified graded video, zero jump cuts!) ★ -->
      <div id="camWrap">
        <div id="cam">
          <video id="srcVid" src="media/speaker_v6_graded.mp4" data-start="0" data-duration="{SPK_DUR}" data-track-index="0" muted playsinline></video>
        </div>
        <div class="top-scrim"></div>
        <div id="camScrim"></div>
      </div>
      <div id="camBorder"></div>

      <!-- ★ FULL-FRAME / UPPER-STAGE GRAPHICS (strictly inside 3:4 y:240-1680!) ★ -->

      <!-- Beat 2 (4.58-8.60): Real Instagram Ad Recording -->
      <div id="pB2" class="fx-panel">
        <div class="v12-eyebrow" style="position:absolute;left:0;right:0;top:250px;text-align:center;">
          <span class="v12-kicker-dot" style="margin-right:8px;"></span>Your Instagram feed
        </div>
        <div class="v12-phone" style="top:286px;height:520px;">
          <div class="v12-phone-scr">
            <video id="vidIg1" src="media/insta_feed_v4_blurred.mp4" data-start="4.58" data-duration="3.6" data-track-index="1" muted playsinline></video>
          </div>
        </div>
        <div id="b2Badge" class="v12-glass v12-pill" style="position:absolute;left:50%;margin-left:-165px;top:762px;width:330px;justify-content:center;border-color:#d49642;opacity:0;">
          <span style="width:12px;height:12px;border-radius:50%;background:#d49642;"></span>Ad in your feed
        </div>
      </div>

      <!-- Beat 6 (20.88-25.25): HERO DIGITAL BEHAVIOR + Recurring CF.folder -->
      <div id="pB6" class="fx-panel">
        <div id="b6Lead" class="mk-lead" style="left:80px;width:920px;top:290px;font-size:60px;color:rgba(245,242,234,0.88);"></div>
        <div id="b6Hero" class="mk-big cf-dec" style="left:70px;width:940px;top:372px;font-size:94px;color:#82cbd3;text-shadow:0 0 42px rgba(84,167,176,0.52);">DIGITAL BEHAVIOR</div>
        <div id="b6Sub" class="v12-eyebrow" style="position:absolute;left:80px;width:920px;top:492px;text-align:center;opacity:0;color:#d49642;">Every tap builds your ad profile</div>
      </div>

      <!-- Beat 7 (25.50-32.80): Dark-Bezel Desktop Monitor + Real Shopping Recording + Checklists -->
      <div id="pB7" class="fx-panel">
        <div class="v12-mon">
          <div class="v12-mon-cam"></div>
          <div class="v12-mon-scr">
            <div class="v12-mon-bar">
              <span class="v12-dot" style="background:#e05a3a;"></span>
              <span class="v12-dot" style="background:#d49642;"></span>
              <span class="v12-dot" style="background:#54a7b0;"></span>
              <div class="v12-url" id="b7Url">google.com/search?q=best+nike+shoes</div>
            </div>
            <div class="v12-mon-vid">
              <video id="vidSh" src="media/shoes_v4_blurred.mp4" data-start="25.50" data-duration="5.76" data-track-index="2" muted playsinline></video>
            </div>
          </div>
        </div>
        <div class="v12-mon-neck"></div>
        <div class="v12-mon-base"></div>
        <div id="shRipple"></div>
        <svg id="shCursor" viewBox="0 0 38 46"><path d="M4 3 L34 23 L19 25 L26 42 L19 45 L12 28 L4 35 Z" fill="#f5f2ea" stroke="#14120e" stroke-width="3" stroke-linejoin="round"/></svg>
        <div id="b7Chips" style="position:absolute;left:74px;width:932px;top:804px;display:flex;justify-content:center;gap:18px;">
          <div class="mk-chip v12-glass" id="b7c1" style="position:relative;font-size:28px;padding:10px 24px 10px 10px;"><span class="mk-tick" style="width:40px;height:40px;"><svg viewBox="0 0 30 30"><path id="b7t1" d="M7 15.5 L13 21 L23 9"/></svg></span>Searched</div>
          <div class="mk-chip v12-glass" id="b7c2" style="position:relative;font-size:28px;padding:10px 24px 10px 10px;"><span class="mk-tick" style="width:40px;height:40px;background:#d49642;"><svg viewBox="0 0 30 30"><path id="b7t2" d="M7 15.5 L13 21 L23 9"/></svg></span>Cart</div>
          <div class="mk-chip v12-glass" id="b7c3" style="position:relative;font-size:28px;padding:10px 24px 10px 10px;"><span class="mk-tick" style="width:40px;height:40px;"><svg viewBox="0 0 30 30"><path id="b7t3" d="M7 15.5 L13 21 L23 9"/></svg></span>Wish List</div>
        </div>
      </div>

      <!-- Beat 8 (33.00-42.65): Dark Glass Data Pipeline Architecture (Factual Clarity!) -->
      <div id="pB8" class="fx-panel">
        <div style="position:absolute;left:90px;right:90px;top:276px;">
          <div class="v12-eyebrow" style="color:#d49642;">Behind the scenes</div>
          <div style="font-weight:900;font-size:60px;line-height:0.98;letter-spacing:-0.02em;margin-top:6px;">How your clicks reach <span style="color:#82cbd3;">Meta Ads</span></div>
        </div>

        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
          <path id="pLine1" d="M 492 572 L 492 650" stroke="#54a7b0" stroke-width="6" stroke-linecap="round" fill="none"/>
          <path id="pLine2" d="M 492 784 L 492 862" stroke="#d49642" stroke-width="6" stroke-linecap="round" fill="none"/>
          <circle id="pDot1" cx="492" cy="611" r="10" fill="#82cbd3" opacity="0"/>
          <circle id="pDot2" cx="492" cy="823" r="10" fill="#d49642" opacity="0"/>
        </svg>

        <div id="pNode1" class="pipe-card v12-glass" style="top:444px;">
          <div class="pipe-num">01</div>
          <div><div class="pipe-title">Shoe Store</div><div class="pipe-sub">Saves searches, cart &amp; wish list</div></div>
        </div>
        <div id="pNode2" class="pipe-card v12-glass" style="top:656px;border-color:rgba(212,150,66,0.45);">
          <div class="pipe-num" style="border-color:#d49642;color:#f3cb89;background:rgba(212,150,66,0.16);">02</div>
          <div><div class="pipe-title">Tracking Signal (Pixel)</div><div class="pipe-sub">Site passes behavioral events to Meta</div></div>
        </div>
        <div id="pNode3" class="pipe-card v12-glass" style="top:868px;border-color:rgba(84,167,176,0.58);">
          <div class="pipe-num">03</div>
          <div style="flex:1;"><div class="pipe-title">Meta Ads Platform</div><div class="pipe-sub">Brands pay to show that shoe back to you</div></div>
          <img src="media/real_sneaker_alpha.png" alt="" style="width:128px;height:auto;filter:drop-shadow(0 12px 18px rgba(0,0,0,0.45));"/>
        </div>
        <div id="pNote" class="v12-eyebrow" style="position:absolute;left:430px;right:190px;top:1318px;font-size:21px;line-height:1.35;color:rgba(245,242,234,0.68);opacity:0;">
          Note: Brands send event signals via ad trackers and pay Meta to run retargeting ads.
        </div>
      </div>

      <!-- Beat 9 (42.80-46.46): Real IG "Why You're Seeing This Ad" -->
      <div id="pB9" class="fx-panel">
        <div class="v12-eyebrow" style="position:absolute;left:0;right:0;top:250px;text-align:center;">
          <span class="v12-kicker-dot" style="margin-right:8px;background:#d49642;"></span>Instagram · Why this ad
        </div>
        <div class="v12-phone" style="top:286px;height:520px;">
          <div class="v12-phone-scr">
            <video id="vidIg2" src="media/insta_why_story.mp4" data-start="42.80" data-duration="3.66" data-track-index="3" muted playsinline></video>
          </div>
        </div>
        <div id="b9Badge" class="v12-glass v12-pill" style="position:absolute;left:50%;margin-left:-180px;top:762px;width:360px;justify-content:center;border-color:#54a7b0;opacity:0;">
          <span class="v12-kicker-dot"></span>Meta Ads Network
        </div>
      </div>

      <!-- Beat 10 (46.50-54.05): Dark Neural Prediction Console -->
      <div id="pB10" class="fx-panel">
        <div style="position:absolute;left:90px;right:90px;top:270px;text-align:center;">
          <div class="v12-eyebrow" style="color:#82cbd3;">Prediction engine</div>
          <div id="b10Title" class="mk-big cf-dec" style="position:relative;left:auto;right:auto;margin-top:8px;font-size:74px;color:#f5f2ea;opacity:1;">META ALGORITHM</div>
        </div>

        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
          <!-- 4 signal inputs -> 3 hidden -> 1 prediction chamber -->
          <path id="nn1" d="M 183 526 C 183 610, 320 600, 320 676" stroke="#54a7b0" stroke-width="5" fill="none" stroke-linecap="round"/>
          <path id="nn2" d="M 421 526 C 421 600, 340 610, 320 676" stroke="#d49642" stroke-width="5" fill="none" stroke-linecap="round"/>
          <path id="nn3" d="M 659 526 C 659 600, 540 610, 540 676" stroke="#54a7b0" stroke-width="5" fill="none" stroke-linecap="round"/>
          <path id="nn4" d="M 897 526 C 897 600, 760 610, 760 676" stroke="#d49642" stroke-width="5" fill="none" stroke-linecap="round"/>
          <path id="nn5" d="M 320 676 C 320 756, 540 740, 540 818" stroke="#82cbd3" stroke-width="6" fill="none" stroke-linecap="round"/>
          <path id="nn6" d="M 540 676 L 540 818" stroke="#d49642" stroke-width="6" fill="none" stroke-linecap="round"/>
          <path id="nn7" d="M 760 676 C 760 756, 540 740, 540 818" stroke="#82cbd3" stroke-width="6" fill="none" stroke-linecap="round"/>
          <circle id="nnd1" cx="320" cy="676" r="18" fill="#182223" stroke="#54a7b0" stroke-width="5" opacity="0"/>
          <circle id="nnd2" cx="540" cy="676" r="22" fill="#182223" stroke="#d49642" stroke-width="5" opacity="0"/>
          <circle id="nnd3" cx="760" cy="676" r="18" fill="#182223" stroke="#54a7b0" stroke-width="5" opacity="0"/>
        </svg>

        <div id="nnc1" class="nn-chip v12-glass" style="left:90px;top:464px;">IG Activity</div>
        <div id="nnc2" class="nn-chip v12-glass" style="left:328px;top:464px;">Search</div>
        <div id="nnc3" class="nn-chip v12-glass" style="left:566px;top:464px;">Cart</div>
        <div id="nnc4" class="nn-chip v12-glass" style="left:804px;top:464px;">Wish List</div>

        <div id="b10Chamber" class="v12-glass" style="position:absolute;left:240px;width:600px;top:818px;padding:24px 32px;text-align:center;border-color:rgba(212,150,66,0.55);opacity:0;">
          <img src="media/real_sneaker_alpha.png" alt="" style="width:310px;height:auto;display:block;margin:0 auto;filter:drop-shadow(0 18px 28px rgba(0,0,0,0.55));"/>
          <div id="b10Pred" class="mk-big cf-dec" style="position:relative;left:auto;right:auto;margin-top:6px;font-size:52px;color:#d49642;">HIGH INTENT</div>
          <div class="v12-eyebrow" style="margin-top:6px;color:#82cbd3;">Predicted purchase interest</div>
        </div>

        <div id="b10BarWrap" style="position:absolute;left:432px;width:468px;top:1318px;opacity:0;">
          <div class="cf-bar" id="b10Bar" style="position:relative;width:100%;height:78px;">
            <div class="cf-track" style="left:30px;right:30px;top:35px;"></div>
            <div class="cf-fill" style="left:30px;right:30px;top:35px;background:#d49642;"></div>
            <div class="cf-rail" style="left:30px;right:30px;"><div class="cf-head" style="top:25px;"></div></div>
          </div>
          <div style="display:flex;justify-content:space-between;margin-top:10px;font-size:21px;font-weight:600;color:rgba(245,242,234,0.8);">
            <span>Collecting signals</span><span style="color:#d49642;">Likely to buy</span>
          </div>
        </div>
      </div>

      <!-- Beat 12A (59.23-63.00): Real IG "Your Activity" Proof -->
      <div id="pB12A" class="fx-panel">
        <div class="v12-eyebrow" style="position:absolute;left:0;right:0;top:250px;text-align:center;">
          <span class="v12-kicker-dot" style="margin-right:8px;"></span>Instagram · Your activity
        </div>
        <div class="v12-phone" style="top:286px;height:520px;">
          <div class="v12-phone-scr">
            <video id="vidIg3" src="media/insta_activity_story.mp4" data-start="59.23" data-duration="3.75" data-track-index="4" muted playsinline></video>
          </div>
        </div>
        <div id="b12ABadge" class="v12-glass v12-pill" style="position:absolute;left:50%;margin-left:-180px;top:762px;width:360px;justify-content:center;border-color:#d49642;opacity:0;">
          <span style="width:12px;height:12px;border-radius:50%;background:#d49642;"></span>Off-app activity
        </div>
      </div>

      <!-- Beat 12B (63.10-66.90): Other Apps -> Returning Hero Folder! -->
      <div id="pB12B" class="fx-panel">
        <div style="position:absolute;left:90px;right:90px;top:284px;text-align:center;">
          <div class="v12-eyebrow" style="color:#d49642;">Cross-app tracking</div>
          <div style="font-weight:900;font-size:62px;line-height:0.98;margin-top:8px;">Signals feed <span style="color:#82cbd3;">one profile</span></div>
        </div>
        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
          <path id="cv1" d="M 210 536 C 210 640, 440 610, 500 710" stroke="#54a7b0" stroke-width="6" fill="none" stroke-linecap="round"/>
          <path id="cv2" d="M 540 536 L 540 710" stroke="#d49642" stroke-width="6" fill="none" stroke-linecap="round"/>
          <path id="cv3" d="M 870 536 C 870 640, 640 610, 580 710" stroke="#54a7b0" stroke-width="6" fill="none" stroke-linecap="round"/>
        </svg>
        <div id="sc1" class="src-chip v12-glass" style="left:90px;top:464px;">Shopping apps</div>
        <div id="sc2" class="src-chip v12-glass" style="left:444px;top:464px;">Search</div>
        <div id="sc3" class="src-chip v12-glass" style="left:750px;top:464px;">Other sites</div>
      </div>

      <!-- Beat 14 (76.77-78.97): Editorial Keynote End Card -->
      <div id="pEnd" class="fx-panel" style="z-index:34;background:radial-gradient(ellipse 80% 60% at 50% 42%, #1d2728 0%, #0f1415 72%);">
        <div style="position:absolute;left:90px;right:90px;top:604px;text-align:center;">
          <div style="font-family:var(--mk-serif);font-style:italic;font-size:56px;color:rgba(245,242,234,0.88);">Send this to a friend who blames the mic</div>
          <div style="font-weight:900;font-size:90px;letter-spacing:-0.025em;color:#f5f2ea;margin-top:24px;">@narain_karti</div>
          <div style="font-size:28px;font-weight:600;color:#82cbd3;margin-top:10px;">Real tech &amp; AI breakdowns</div>
          <div style="margin-top:46px;display:flex;justify-content:center;">
            <div id="endBtn" class="cta-btn">Follow</div>
          </div>
        </div>
        <svg id="endCursor" viewBox="0 0 38 46" style="position:absolute;left:410px;top:1094px;width:40px;height:48px;opacity:0;filter:drop-shadow(0 8px 16px rgba(0,0,0,0.5));"><path d="M4 3 L34 23 L19 25 L26 42 L19 45 L12 28 L4 35 Z" fill="#f5f2ea" stroke="#14120e" stroke-width="3" stroke-linejoin="round"/></svg>
        <div id="endRipple" style="position:absolute;left:502px;top:954px;width:76px;height:76px;border-radius:50%;border:4px solid #54a7b0;opacity:0;"></div>
      </div>

      <!-- ★ FOREGROUND OVERLAYS ON LIVE TALKING HEAD (Strictly below chin y>=1100!) ★ -->
      <div class="mk-layer" id="front" style="z-index:22;">
        <!-- Beat 1 WhatsApp-style Friend Chat (injected by CF.chat in script) -->
        <div id="chatMount"></div>

        <!-- Beat 3 Myth Bust: LISTENING + Strike + Red X Chip -->
        <div id="b3Word" class="mk-big" style="left:80px;width:820px;top:1148px;font-size:122px;color:#e05a3a;text-shadow:0 0 36px rgba(224,90,58,0.48);">LISTENING</div>
        <div id="b3Strike" class="v12-strike" style="left:112px;width:756px;top:1202px;background:#f5f2ea;"></div>
        <div id="b3Chip" class="mk-chip v12-glass" style="left:212px;top:1296px;border-color:rgba(224,90,58,0.55);font-size:32px;">
          <span class="mk-tick mk-x"><svg viewBox="0 0 30 30"><path id="b3x" d="M8 8 L22 22 M22 8 L8 22"/></svg></span>Mic isn't listening
        </div>

        <!-- Beat 4 Curiosity Pivot -->
        <div id="b4Lead" class="mk-lead" style="left:80px;width:820px;top:1150px;font-size:62px;"></div>
        <div id="b4Word" class="mk-big cf-dec" style="left:80px;width:820px;top:1226px;font-size:108px;color:#82cbd3;text-shadow:0 0 38px rgba(84,167,176,0.52);">PREDICTION</div>

        <!-- Beat 5 Dual Telemetry Strip + Glass Progress Bar -->
        <div id="b5Wrap" style="position:absolute;left:90px;width:790px;top:1388px;opacity:0;">
          <div class="v12-glass" style="padding:18px 26px;border-radius:20px;display:flex;align-items:center;justify-content:space-between;">
            <span style="display:inline-flex;align-items:center;gap:10px;font-weight:700;font-size:25px;color:#e05a3a;"><span style="width:12px;height:12px;border-radius:50%;background:#e05a3a;"></span>Mic: OFF</span>
            <span style="width:2px;height:28px;background:rgba(245,242,234,0.22);"></span>
            <span style="display:inline-flex;align-items:center;gap:10px;font-weight:700;font-size:25px;color:#82cbd3;"><span style="width:12px;height:12px;border-radius:50%;background:#82cbd3;box-shadow:0 0 12px rgba(84,167,176,0.7);"></span>Signals: ON</span>
          </div>
          <div class="cf-bar" id="b5Bar" style="position:relative;width:100%;height:56px;margin-top:14px;">
            <div class="cf-track" style="left:28px;right:28px;top:24px;"></div>
            <div class="cf-fill" style="left:28px;right:28px;top:24px;"></div>
            <div class="cf-rail" style="left:28px;right:28px;"><div class="cf-head" style="top:14px;width:24px;height:24px;margin-left:-12px;"></div></div>
          </div>
        </div>

        <!-- Beat 11 Coincidence Strike -->
        <div id="b11Word" class="mk-big" style="left:70px;width:840px;top:1166px;font-size:96px;color:#e05a3a;text-shadow:0 0 34px rgba(224,90,58,0.48);">COINCIDENCE</div>
        <div id="b11Strike" class="v12-strike" style="left:98px;width:784px;top:1208px;"></div>

        <!-- Beat 13 Reframe Chips (Mic X -> Algorithm Check) -->
        <div id="b13No" class="mk-chip v12-glass" style="left:295px;top:1422px;border-color:rgba(224,90,58,0.55);font-size:32px;">
          <span class="mk-tick mk-x"><svg viewBox="0 0 30 30"><path id="b13x" d="M8 8 L22 22 M22 8 L8 22"/></svg></span>Not the mic
        </div>
        <div id="b13Yes" class="mk-chip v12-glass" style="left:250px;top:1422px;border-color:rgba(212,150,66,0.65);font-size:32px;">
          <span class="mk-tick" style="background:#d49642;"><svg viewBox="0 0 30 30"><path id="b13tk" d="M7 15.5 L13 21 L23 9"/></svg></span>The algorithm
        </div>
      </div>

      <!-- Recurring Hero Folder Container (lives above end card too, below flash/grain!) -->
      <div id="folderMount" style="position:absolute;inset:0;z-index:35;pointer-events:none;"></div>

      <!-- Kinetic Captions (MotionKit serif-italic + bold key word, ZERO boxes!) -->
      <div class="mk-caps" id="caps"></div>

      <!-- Subtle Cinematic Grain + Flash -->
      <div class="mk-vig" style="z-index:30;pointer-events:none;"></div>
      <div class="mk-grain" id="grain" style="z-index:31;pointer-events:none;opacity:0.045;"></div>
      <div class="mk-flash" id="flash" style="z-index:38;pointer-events:none;"></div>
    </div>

    <script>
      const WORDS = {json.dumps(WORDS)};
      const HIDE = {json.dumps(HIDE)};
      const tl = gsap.timeline({{ paused: true }});
      const MK = MotionKit(tl, {{ fps: 30 }});
      const CF = CreatorFX(tl, {{ root: "#root", fps: 30 }});

      // Drifting dark Marble & Copper studio blobs behind PiP & CamBox!
      CF.lightStage("#stageBg", ["#1a363a", "#3d2a1b", "#172729", "#2c2219"], {DUR}, "#0f1415");
      MK.grain("#grain", {DUR});

      // Kinetic Captions (hidden automatically on hero-word/chat/end-card moments!)
      MK.captions({{ words: WORDS, container: "#caps", end: {SPK_DUR}, hide: HIDE, max: 3 }});

      // Helper: Smooth Rounded Studio Camera Box (frames FULL face cleanly in lower band y:945-1640, x:130-850!)
      const FULL_CLIP = "inset(0px 0px 0px 0px round 0px)";
      const BOX_CLIP = "inset(210px 60px 780px 60px round 46px)";
      const PIP_CLIP = "inset(160px 80px 680px 80px round 66px)";

      function toCamBox(t, dur = 0.52) {{
        tl.to("#camWrap", {{ clipPath: BOX_CLIP, scale: 0.74, x: -50, y: 625, transformOrigin: "50% 35%", duration: dur, ease: "expo.inOut" }}, t);
        tl.to("#camScrim", {{ opacity: 0.25, duration: 0.25 }}, t);
        tl.set("#camBorder", {{ left: 135, top: 956, width: 710, height: 688, borderRadius: 34, opacity: 0 }}, t);
        tl.fromTo("#camBorder", {{ opacity: 0, scale: 0.98 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power2.out", immediateRender: false }}, t + dur - 0.14);
      }}
      function toPiP(t, dur = 0.52) {{
        tl.to("#camWrap", {{ clipPath: PIP_CLIP, scale: 0.34, x: 56, y: 690, transformOrigin: "0% 36%", duration: dur, ease: "expo.inOut" }}, t);
        tl.to("#camScrim", {{ opacity: 0.15, duration: 0.25 }}, t);
        tl.set("#camBorder", {{ left: 83, top: 1205, width: 313, height: 367, borderRadius: 22, opacity: 0 }}, t);
        tl.fromTo("#camBorder", {{ opacity: 0, scale: 0.96 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power2.out", immediateRender: false }}, t + dur - 0.14);
      }}
      function toCamFull(t, dur = 0.48) {{
        tl.to("#camBorder", {{ opacity: 0, duration: 0.16 }}, t);
        tl.to("#camWrap", {{ clipPath: FULL_CLIP, scale: 1, x: 0, y: 0, duration: dur, ease: "expo.inOut" }}, t);
        tl.to("#camScrim", {{ opacity: 1, duration: 0.25 }}, t);
      }}
      // Move captions subtly up/down when in CamBox vs full frame so text never touches chin or bottom UI!
      function capPos(t, topPx, leftPx = 90, widthPx = 780) {{
        tl.set("#caps", {{ top: topPx, left: leftPx, width: widthPx }}, t);
      }}

      // ★ BEAT 1 (0.00-4.36s): HOOK + REAL WHATSAPP-STYLE FRIEND CHAT ★
      MK.zoom("#cam", 0.1, {{ to: 1.07, origin: "52% 46%", inDur: 1.2, hold: 2.2, outDur: 0.8 }});
      CF.chat("#chatMount", {{
        id: "hookChat", x: 108, y: 1120, name: "Friend",
        messages: [
          {{ me: true, text: "Bro, I need those running shoes", time: "9:41 PM", t: 1.82 }},
          {{ text: "Same. Check them out tonight", time: "9:41 PM", t: 3.54, typing: 0.95 }}
        ]
      }}, 0.35);
      // Trim chat card compact height so it wraps the 2 messages cleanly inside y:1170-1500 & clear of right UI rail!
      tl.set("#hookChat", {{ width: 740, height: 326, top: 1185 }}, 0);
      tl.set("#hookChat .cf-chd", {{ height: 74 }}, 0);
      tl.set("#hookChat .cf-cbd", {{ top: 74, padding: "18px 20px", gap: 10 }}, 0);
      tl.to("#hookChat", {{ opacity: 0, y: 30, scale: 0.95, duration: 0.22, ease: "power2.in" }}, 4.28);
      tl.set("#hookChat", {{ opacity: 0, visibility: "hidden" }}, 4.52);

      // ★ BEAT 2 (4.58-8.60s): CAMBOX + REAL IG AD RECORDING ★
      toCamBox(4.58, 0.50);
      capPos(4.58, 846, 90, 800);
      tl.set("#caps", {{ "--mk-cap-lead": "42px", "--mk-cap-key": "62px" }}, 4.58);
      tl.fromTo("#pB2", {{ opacity: 0, y: 34 }}, {{ opacity: 1, y: 0, duration: 0.42, ease: "expo.out", immediateRender: false }}, 4.66);
      MK.chipIn("#b2Badge", 5.80);
      tl.to("#pB2", {{ opacity: 0, y: -26, duration: 0.24, ease: "power2.in" }}, 8.42);
      tl.set("#pB2", {{ opacity: 0 }}, 8.70);

      // ★ BEAT 3 (8.80-12.18s): CAMFULL + MYTH BUST STRIKE-THROUGH ★
      toCamFull(8.80, 0.48);
      capPos(8.80, 1185, 90, 780);
      tl.set("#caps", {{ "--mk-cap-lead": "58px", "--mk-cap-key": "86px" }}, 8.80);
      MK.zoom("#cam", 8.92, {{ to: 1.09, origin: "52% 46%", inDur: 0.7, hold: 1.9, outDur: 0.65 }});
      MK.slam("#b3Word", 10.56);
      MK.strike("#b3Strike", 11.30, 0.22);
      MK.chipIn("#b3Chip", 11.58);
      MK.draw("#b3x", 11.68, 0.22, 40);
      MK.out(["#b3Word", "#b3Strike", "#b3Chip"], 12.12, 0.16);

      // ★ BEAT 4 (12.28-14.50s): CURIOSITY PIVOT — MK.lead + CF.decode ★
      MK.zoom("#cam", 12.35, {{ to: 1.07, origin: "52% 44%", inDur: 0.6, hold: 1.2, outDur: 0.5 }});
      MK.lead("#b4Lead", [["the", 12.82], ["real", 12.98], ["reason", 13.18], ["is", 13.42]]);
      tl.set("#b4Word", {{ opacity: 1 }}, 13.46);
      CF.decode("#b4Word", 13.18, {{ stagger: 0.028, steps: 5 }});
      MK.out(["#b4Lead", "#b4Word"], 14.42, 0.18);

      // ★ BEAT 5 (14.68-20.60s): TELEMETRY STRIP + GLASS PROGRESS BAR ★
      CF.rise("#b5Wrap", 16.58, 0.36);
      CF.progress("#b5Bar", 18.85, 0.85);
      CF.fall("#b5Wrap", 20.55);

      // ★ BEAT 6 (20.88-25.25s): HERO CF.folder + DIGITAL BEHAVIOR! ★
      toPiP(20.88, 0.50);
      CF.folder({{
        id: "heroFolder", parent: "#folderMount", x: 360, y: 660, scale: 1.28,
        label: "Ad Profile · User #8841", papers: ["Search", "Shoe Sites", "Cart", "Wish List"], tone: "blue"
      }});
      tl.fromTo("#pB6", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, immediateRender: false }}, 21.15);
      MK.lead("#b6Lead", [["it", 22.68], ["has", 22.82], ["your", 22.98]]);
      CF.decode("#b6Hero", 23.08, {{ stagger: 0.030, steps: 6 }});
      CF.rise("#heroFolder", 22.95, 0.45);
      CF.openFolder("heroFolder", 23.68, 92);
      CF.rise("#b6Sub", 24.18, 0.32);
      tl.to(["#pB6", "#heroFolder"], {{ opacity: 0, y: -24, duration: 0.24, ease: "power2.in" }}, 25.18);
      tl.set(["#pB6", "#heroFolder"], {{ opacity: 0 }}, 25.44);

      // ★ BEAT 7 (25.50-32.80s): CAMBOX + DARK DESKTOP MONITOR + CURSOR CLICK + CHECKLIST TICKS! ★
      toCamBox(25.50, 0.48);
      capPos(25.50, 882, 90, 800);
      tl.set("#caps", {{ "--mk-cap-lead": "42px", "--mk-cap-key": "62px" }}, 25.50);
      tl.fromTo("#pB7", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.42, ease: "expo.out", immediateRender: false }}, 25.58);
      tl.set("#b7Url", {{ textContent: "amazon.in/running-shoes/cart" }}, 27.32);
      MK.chipIn("#b7c1", 27.56); MK.draw("#b7t1", 27.66, 0.20, 30);
      MK.click("#shCursor", "#shRipple", null, 30.42, {{ x: 580, y: 248 }}, 0.65);
      MK.chipIn("#b7c2", 30.42); MK.draw("#b7t2", 30.52, 0.20, 30);
      MK.chipIn("#b7c3", 31.64); MK.draw("#b7t3", 31.74, 0.20, 30);
      tl.to("#pB7", {{ opacity: 0, y: -24, duration: 0.24, ease: "power2.in" }}, 32.68);
      tl.set("#pB7", {{ opacity: 0 }}, 32.95);

      // ★ BEAT 8 (33.00-42.65s): DARK GLASS SIGNAL PIPELINE (Factual Pixel -> Auction!) ★
      toPiP(33.00, 0.48);
      capPos(33.00, 1170, 428, 468);
      tl.set("#caps", {{ "--mk-cap-lead": "36px", "--mk-cap-key": "52px" }}, 33.00);
      tl.fromTo("#pB8", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.36, immediateRender: false }}, 33.12);
      CF.rise("#pNode1", 33.82, 0.42);
      MK.draw("#pLine1", 35.95, 0.45, 90);
      tl.fromTo("#pDot1", {{ opacity: 0, y: -36 }}, {{ opacity: 1, y: 36, duration: 0.42, ease: "power2.in", immediateRender: false }}, 36.00);
      CF.rise("#pNode2", 36.45, 0.42);
      MK.draw("#pLine2", 39.75, 0.45, 90);
      tl.fromTo("#pDot2", {{ opacity: 0, y: -36 }}, {{ opacity: 1, y: 36, duration: 0.42, ease: "power2.in", immediateRender: false }}, 39.80);
      CF.rise("#pNode3", 40.30, 0.46);
      CF.rise("#pNote", 40.70, 0.35);
      tl.to("#pB8", {{ opacity: 0, y: -22, duration: 0.24, ease: "power2.in" }}, 42.50);
      tl.set("#pB8", {{ opacity: 0 }}, 42.76);

      // ★ BEAT 9 (42.80-46.46s): CAMBOX + REAL IG "WHY THIS AD" ★
      toCamBox(42.80, 0.46);
      capPos(42.80, 846, 90, 800);
      tl.set("#caps", {{ "--mk-cap-lead": "42px", "--mk-cap-key": "62px" }}, 42.80);
      tl.fromTo("#pB9", {{ opacity: 0, y: 32 }}, {{ opacity: 1, y: 0, duration: 0.38, ease: "expo.out", immediateRender: false }}, 42.88);
      MK.chipIn("#b9Badge", 44.12);
      tl.to("#pB9", {{ opacity: 0, y: -24, duration: 0.22, ease: "power2.in" }}, 46.28);
      tl.set("#pB9", {{ opacity: 0 }}, 46.52);

      // ★ BEAT 10 (46.50-54.05s): CLIMAX — NEURAL PREDICTION CONSOLE ★
      MK.flash("#flash", 46.52, 0.32);
      toPiP(46.52, 0.46);
      capPos(46.52, 1110, 428, 468);
      tl.set("#caps", {{ "--mk-cap-lead": "36px", "--mk-cap-key": "52px" }}, 46.52);
      tl.fromTo("#pB10", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.30, immediateRender: false }}, 46.60);
      CF.decode("#b10Title", 47.05, {{ stagger: 0.030, steps: 6 }});
      ["#nnc1", "#nnc2", "#nnc3", "#nnc4"].forEach((s, i) => MK.chipIn(s, 48.10 + i * 0.14));
      ["#nn1", "#nn2", "#nn3", "#nn4"].forEach((s, i) => MK.draw(s, 49.65 + i * 0.09, 0.38, 260));
      ["#nnd1", "#nnd2", "#nnd3"].forEach((s, i) => MK.pop(s, 50.10 + i * 0.10, 0.3));
      ["#nn5", "#nn6", "#nn7"].forEach((s, i) => MK.draw(s, 50.55 + i * 0.08, 0.36, 280));
      CF.rise("#b10Chamber", 51.05, 0.42);
      CF.decode("#b10Pred", 51.72, {{ stagger: 0.032, steps: 6 }});
      CF.rise("#b10BarWrap", 51.90, 0.32);
      CF.progress("#b10Bar", 52.05, 1.45);
      tl.to("#pB10", {{ opacity: 0, y: -24, duration: 0.24, ease: "power2.in" }}, 53.95);
      tl.set("#pB10", {{ opacity: 0 }}, 54.22);

      // ★ BEAT 11 (54.26-59.10s): CAMFULL BREATH + COINCIDENCE STRIKE ★
      toCamFull(54.26, 0.48);
      capPos(54.26, 1185, 90, 780);
      tl.set("#caps", {{ "--mk-cap-lead": "58px", "--mk-cap-key": "86px" }}, 54.26);
      MK.zoom("#cam", 54.50, {{ to: 1.07, origin: "52% 45%", inDur: 0.8, hold: 3.1, outDur: 0.6 }});
      MK.slam("#b11Word", 58.21);
      MK.strike("#b11Strike", 58.45, 0.22);
      MK.out(["#b11Word", "#b11Strike"], 59.06, 0.15);

      // ★ BEAT 12A (59.23-62.95s): CAMBOX + REAL IG "YOUR ACTIVITY" ★
      toCamBox(59.23, 0.45);
      capPos(59.23, 846, 90, 800);
      tl.set("#caps", {{ "--mk-cap-lead": "42px", "--mk-cap-key": "62px" }}, 59.23);
      tl.fromTo("#pB12A", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.36, ease: "expo.out", immediateRender: false }}, 59.30);
      MK.chipIn("#b12ABadge", 60.30);
      tl.to("#pB12A", {{ opacity: 0, y: -22, duration: 0.22, ease: "power2.in" }}, 62.82);
      tl.set("#pB12A", {{ opacity: 0 }}, 63.06);

      // ★ BEAT 12B (63.10-66.90s): OTHER APPS -> RETURNING HERO FOLDER! ★
      toPiP(63.10, 0.46);
      capPos(63.10, 1285, 428, 468);
      tl.set("#caps", {{ "--mk-cap-lead": "36px", "--mk-cap-key": "52px" }}, 63.10);
      tl.fromTo("#pB12B", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.32, immediateRender: false }}, 63.18);
      ["#sc1", "#sc2", "#sc3"].forEach((s, i) => MK.chipIn(s, 63.55 + i * 0.16));
      ["#cv1", "#cv2", "#cv3"].forEach((s, i) => MK.draw(s, 64.10 + i * 0.14, 0.45, 360));
      // Bring back the exact recurring hero folder cleanly!
      tl.set("#heroFolder", {{ x: 0, y: 78, scale: 1.18, opacity: 0 }}, 63.25);
      tl.to("#heroFolder", {{ opacity: 1, duration: 0.35, ease: "expo.out" }}, 63.90);
      tl.to("#heroFolder", {{ scale: 1.26, duration: 0.22, yoyo: true, repeat: 1, ease: "power2.out" }}, 65.90);
      tl.to(["#pB12B", "#heroFolder"], {{ opacity: 0, y: -22, duration: 0.24, ease: "power2.in" }}, 66.84);
      tl.set(["#pB12B", "#heroFolder"], {{ opacity: 0 }}, 67.10);

      // ★ BEAT 13 (67.14-76.60s): PURE CINEMA REFRAME CLOSER ★
      toCamFull(67.14, 0.48);
      capPos(67.14, 1185, 90, 780);
      tl.set("#caps", {{ "--mk-cap-lead": "58px", "--mk-cap-key": "86px" }}, 67.14);
      MK.zoom("#cam", 67.60, {{ to: 1.13, origin: "52% 44%", inDur: 8.6, hold: 0, stay: true }});
      MK.chipIn("#b13No", 69.24);
      MK.draw("#b13x", 69.34, 0.20, 40);
      MK.out("#b13No", 71.15, 0.18);
      MK.flash("#flash", 71.54, 0.28);
      MK.chipIn("#b13Yes", 71.56);
      MK.draw("#b13tk", 71.66, 0.22, 30);
      MK.out("#b13Yes", 75.90, 0.25);

      // ★ BEAT 14 (76.77-78.97s): EDITORIAL KEYNOTE END CARD ★
      tl.fromTo("#pEnd", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.34, ease: "power2.out", immediateRender: false }}, {SPK_DUR});
      tl.set("#heroFolder", {{ x: 0, y: -395, scale: 0.72, opacity: 0 }}, {SPK_DUR} - 0.01);
      tl.to("#heroFolder", {{ opacity: 1, duration: 0.42, ease: "expo.out" }}, {SPK_DUR} + 0.08);
      MK.click("#endCursor", "#endRipple", "#endBtn", 77.48, {{ x: 118, y: -120 }}, 0.46);
      tl.set("#endBtn", {{ textContent: "Following ✓", backgroundColor: "#54a7b0", color: "#f5f2ea" }}, 77.52);

      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""

with open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
with open(os.path.join(PROJ, "cues.json"), "w", encoding="utf-8") as f:
    json.dump(CUES, f, indent=2)

print(f"WROTE Edit-Kit V12 index.html ({len(html):,} bytes) + cues.json ({len(CUES)} SFX cues)!")
