"""
V9 Master Builder — narain_karti Reel 09: Lemo-Opuscar Dual Styles + Librosa Beat Sync!
Cleanly upgrades the verified V8 composition (exact 1.00x pace, Tharun behind-head depth, VP9 cutouts,
privacy blurs, massive transitions, 3D AI Detective War Room) with:
  1. Lemo-Opuscar COMIC HISTORY CARTOON (Beats 11-12, 33.00-42.76s):
       2-Panel engraved print map page on #7B6A57 wooden table, cream gutters, brass-pinned
       v9_comic_merchant & v9_comic_baron puppets on twos, scissors snipping dotted trail,
       height-is-shadow paper patches, lateral gutter whip (beat 37.849), full-screen
       v9_comic_cash_burst explosion (beat 40.530), & full 2-panel pull-back (beat 41.831)!
  2. Lemo-Opuscar ASSEMBLY-LINE DIAGRAM (Beat 17, 62.868-66.978s):
       Night Shift Palette A flat front-elevation Smartphone cut-away factory (#F2ECE0 / #1D2030 /
       #24345A / #EE9F87), 4 numbered rooms with custom v9_factory_worker, v9_factory_sieve,
       v9_factory_press, v9_factory_brain (crystalline glass dome!), colour-coded highlighted pipes
       with flanges, Nigel Holmes flat offset shadows, subtle print grain, work-ticket stub,
       camera ride from station [1]->[2]->[3]->[4] + Great Pull-Back (65.747/66.397 kick=1.0)!
  3. LIBROSA 103.531 BPM Beat-Sync Choreography across Beats 1-18 (v9_beat_map.json):
       Audio-reactive mic waveform bars, beat-locked whip-pans, kick=1.0 roulette switches &
       press stamps, and procedural Lemo-Opuscar foley master (mix_v9_with_bgm.wav).
"""
import json, math, os, re

PROJ = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project"
BEAT_MAP = json.load(open(os.path.join(PROJ, "assets", "v9_beat_map.json"), encoding="utf-8"))
TM = json.load(open(os.path.join(PROJ, "assets", "v6_timeline_map.json"), encoding="utf-8"))

BEATS = BEAT_MAP["beats"]
KICK = BEAT_MAP["kick_30fps"]
PERC = BEAT_MAP["perc_30fps"]

# First run build_v8.py in-memory concept? Actually read already-verified index.html produced by build_v8.py!
# First verify index.html exists and is V8, OR regenerate a fresh V8 snapshot into scratch if needed.
import shutil
base_v8 = r"c:\Users\pnara\Downloads\Personal Branding\scratch\index_v8_base.html"
idx_path = os.path.join(PROJ, "index.html")
os.makedirs(os.path.dirname(base_v8), exist_ok=True)
if not os.path.exists(base_v8):
    cur_txt = open(idx_path, encoding="utf-8").read()
    assert "reel-v8" in cur_txt, "Expected V8 index.html to snapshot as scratch/index_v8_base.html!"
    shutil.copy2(idx_path, base_v8)
src_v8 = open(base_v8, encoding="utf-8").read()
assert "reel-v8" in src_v8, "Corrupt index_v8_base.html!"

def must_replace(s, old, new, label):
    assert old in s, f"Missing target block for {label}: {old[:120]!r}"
    return s.replace(old, new, 1)

def must_replace_re(s, pattern, repl, label):
    out, n = re.subn(pattern, repl, s, count=1, flags=re.S)
    assert n == 1, f"Regex failed ({n} hits) for {label}: {pattern[:100]!r}"
    return out

html = src_v8

# 1. Title, composition id, audio track -> V9!
html = must_replace(html, "narain_karti — Reel 08 FINAL (Massive Cinema Transitions + 3D AI War Room + Tharun Depth)",
                    "narain_karti — Reel 09 V9 (Lemo-Opuscar Comic History + Assembly-Line + Librosa Beat Sync)", "title")
html = must_replace(html, 'data-composition-id="reel-v8"', 'data-composition-id="reel-v9"', "comp-id")
html = must_replace(html, 'window.__timelines["reel-v8"]', 'window.__timelines["reel-v9"]', "timeline-id")
html = must_replace(html, 'id="v8-mix" src="assets/audio/mix_v8_with_bgm.wav"',
                    'id="v9-mix" src="assets/audio/mix_v9_with_bgm.wav"', "audio-src")

# 2. Inject Lemo-Opuscar CSS tokens + print grain + comic & factory helpers
extra_css = """
  @font-face { font-family: 'Fraunces'; src: url('assets/fonts/Fraunces.ttf') format('truetype'); font-weight: 100 900; }
  /* ★ LEMO-OPUSCAR V9 STYLES: COMIC HISTORY CARTOON + ASSEMBLY-LINE DIAGRAM ★ */
  .comic-table {
    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 22; overflow: hidden;
    background:
      repeating-linear-gradient(11deg, rgba(43,34,25,0.06) 0 2px, transparent 2px 14px),
      radial-gradient(ellipse at 50% 45%, #8D7B66 0%, #6B5B4A 100%);
  }
  .comic-spread {
    position: absolute; left: 0; top: 0; width: 2240px; height: 1920px;
    transform-origin: 0 0; will-change: transform;
  }
  .comic-panel {
    position: absolute; top: 0; width: 1080px; height: 1920px; overflow: hidden;
    background-color: #F1E8D2;
    background-image:
      linear-gradient(rgba(43,34,25,0.07) 1.5px, transparent 1.5px),
      linear-gradient(90deg, rgba(43,34,25,0.07) 1.5px, transparent 1.5px),
      radial-gradient(circle at 20% 25%, rgba(217,177,88,0.16), transparent 52%),
      radial-gradient(circle at 82% 76%, rgba(166,204,211,0.28), transparent 56%);
    background-size: 92px 92px, 92px 92px, 100% 100%, 100% 100%;
    border: 14px solid #2B2219;
    box-shadow: 24px 28px 0 rgba(43,34,25,0.42);
  }
  .comic-tag {
    position: absolute; left: 54px; top: 185px; padding: 14px 26px; z-index: 18;
    background: #F5E9C4; border: 4px solid #2B2219;
    box-shadow: 8px 8px 0 rgba(43,34,25,0.28);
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
    position: absolute; left: 74px; right: 74px; bottom: 260px; padding: 18px 26px; z-index: 18;
    background: #F5E9C4; border: 4.5px solid #2B2219; text-align: center;
    box-shadow: 8px 8px 0 rgba(43,34,25,0.28);
    font-family: 'Archivo', sans-serif; font-size: 32px; font-weight: 800; color: #2B2219;
  }
  .comic-shout {
    position: absolute; z-index: 16; padding: 16px 34px;
    background: #FBF7EE; border: 6px solid #2B2219;
    color: #C8463A; font-family: 'Archivo', sans-serif; font-size: 56px; font-weight: 900;
    letter-spacing: -0.02em; box-shadow: 10px 10px 0 #2B2219;
    transform-origin: center center; opacity: 0;
  }
  .comic-paper-grain {
    position: absolute; inset: 0; pointer-events: none; z-index: 20; opacity: 0.14;
    background-image:
      repeating-linear-gradient(0deg, rgba(43,34,25,0.18) 0 1px, transparent 1px 4px),
      repeating-linear-gradient(90deg, rgba(43,34,25,0.10) 0 1px, transparent 1px 7px);
  }
  /* Assembly-Line Diagram (Palette A Night Shift — Fritz Kahn / Nigel Holmes) */
  .al-root {
    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 22; overflow: hidden;
    background: #F2ECE0;
  }
  .al-cam {
    position: absolute; inset: 0; width: 1080px; height: 1920px;
    transform-origin: 540px 960px; will-change: transform;
  }
  .al-plaque {
    position: absolute; display: inline-flex; align-items: center; gap: 10px;
    background: #FBF7EE; border: 3.5px solid #1D2030; border-radius: 6px;
    padding: 7px 14px; box-shadow: 6px 6px 0 rgba(29,32,48,0.22);
    font-family: 'Archivo', sans-serif; font-size: 20px; font-weight: 900;
    color: #1D2030; letter-spacing: 0.02em; z-index: 8;
  }
  .al-num {
    width: 34px; height: 34px; border-radius: 50%; border: 3.5px solid #1D2030;
    background: #FBF7EE; color: #1D2030; display: inline-flex; align-items: center;
    justify-content: center; font-family: 'GeistMono', monospace; font-size: 19px; font-weight: 900;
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
  .al-ticket {
    position: absolute; left: 66px; bottom: 130px; display: inline-flex; align-items: stretch;
    background: #FBF7EE; border: 4px solid #1D2030; border-radius: 6px;
    box-shadow: 8px 8px 0 rgba(29,32,48,0.22); z-index: 16; overflow: hidden;
  }
  .al-ticket-stub {
    background: #F3B23A; border-right: 3.5px solid #1D2030; padding: 12px 18px;
    font-family: 'GeistMono', monospace; font-size: 28px; font-weight: 900; color: #1D2030;
    display: flex; align-items: center;
  }
  .al-ticket-body {
    padding: 12px 24px; font-family: 'Archivo', sans-serif; font-size: 28px;
    font-weight: 900; color: #1D2030; display: flex; align-items: center;
  }
  .al-grain {
    position: absolute; inset: 0; pointer-events: none; z-index: 18; opacity: 0.08;
    background-image:
      repeating-linear-gradient(15deg, rgba(29,32,48,0.25) 0 1px, transparent 1px 5px),
      repeating-linear-gradient(-40deg, rgba(224,74,47,0.15) 0 1px, transparent 1px 11px);
  }
"""
html = must_replace(html, "</style>", extra_css + "\n</style>", "extra-css")

# 3. Replace BEAT 11 & BEAT 12 HTML with ★ LEMO-OPUSCAR COMIC HISTORY CARTOON (2-Panel Spread on Wooden Table!) ★
comic_html = """  <!-- ★★★ V9 LEMO-OPUSCAR STYLE #1: COMIC HISTORY CARTOON (Beats 11-12, 33.00-42.76s) ★★★ -->
  <div id="b11-comic" class="comic-table ov-hidden">
    <div id="comic-spread" class="comic-spread">
      <!-- PANEL 1: THE TRACKING MAP (x=0..1080) -->
      <div id="cp-1" class="comic-panel" style="left:0;">
        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;">
          <!-- Engraved ocean ripples & island land patches (User Digital Trail Map!) -->
          <path d="M120 710 Q320 620 560 660 Q820 695 940 820 Q970 1020 820 1160 Q640 1245 360 1210 Q110 1165 95 940 Z" fill="#A6CCD3" opacity="0.52"/>
          <path d="M100 690 Q320 595 570 638 Q845 675 965 810 Q995 1035 838 1185 Q645 1275 348 1236 Q86 1188 70 940 Z" fill="none" stroke="#2B2219" stroke-width="2" opacity="0.22"/>
          <path d="M150 735 Q335 658 552 688 Q795 722 908 835 Q935 1005 798 1132 Q632 1212 372 1182 Q140 1142 128 940 Z" fill="#DFC9A4" stroke="#2B2219" stroke-width="3.5"/>
          <!-- Engraved dotted cut-line around user's trail territory -->
          <path id="cut-line" d="M220 790 L860 790 L860 1125 L220 1125 Z" fill="none" stroke="#C8463A" stroke-width="5.5" stroke-dasharray="16 12" stroke-dashoffset="0"/>
          <!-- Engraved Compass Rose (top right) -->
          <g transform="translate(905, 290)" opacity="0.82">
            <circle cx="0" cy="0" r="62" fill="#F5E9C4" stroke="#2B2219" stroke-width="3.5"/>
            <polygon points="0,-54 11,-11 54,0 11,11 0,54 -11,11 -54,0 -11,-11" fill="#2B2219"/>
            <polygon points="0,-54 11,-11 0,0" fill="#C8463A"/>
            <text x="0" y="-68" text-anchor="middle" font-family="Fraunces" font-weight="900" font-size="22" fill="#2B2219">N</text>
          </g>
          <!-- Map Place Names (engraved serif small-caps style) -->
          <text x="540" y="758" text-anchor="middle" font-family="Fraunces" font-weight="700" font-size="28" fill="#2B2219" letter-spacing="5">YOUR BROWSER TRAIL</text>
          <!-- Km Scale Bar -->
          <g transform="translate(118, 1280)">
            <rect x="0" y="0" width="90" height="14" fill="#2B2219"/><rect x="90" y="0" width="90" height="14" fill="#F5E9C4" stroke="#2B2219" stroke-width="2.5"/>
            <text x="0" y="34" font-family="GeistMono" font-weight="800" font-size="16" fill="#2B2219">0 ACTIONS</text>
            <text x="180" y="34" text-anchor="end" font-family="GeistMono" font-weight="800" font-size="16" fill="#2B2219">100% STORED</text>
          </g>
        </svg>

        <!-- Printed Title Tag Slip -->
        <div class="comic-tag"><small>PANEL 01 · ON SITE</small>Every Action Logged</div>

        <!-- Cut-Paper Vintage Sneaker Sticker Card on Map -->
        <img id="cm-shoe" src="assets/gen/v9_comic_sneaker.png" alt="" style="position:absolute;left:50%;margin-left:-210px;top:410px;width:420px;filter:drop-shadow(18px 22px 0 rgba(43,34,25,0.28));z-index:6;"/>

        <!-- Slapping Paper Territory Patches (height shadow 34px -> 4px!) -->
        <div id="cp-p1" class="comic-patch blue" style="left:170px;top:820px;width:245px;opacity:0;transform:rotate(-5deg);">SEARCH</div>
        <div id="cp-p2" class="comic-patch brass" style="left:415px;top:848px;width:250px;opacity:0;transform:rotate(4deg);">CART</div>
        <div id="cp-p3" class="comic-patch blue" style="left:650px;top:822px;width:255px;opacity:0;transform:rotate(-3deg);">WISHLIST</div>
        <div id="cp-pixel" class="comic-patch red" style="left:245px;top:985px;width:590px;font-size:40px;opacity:0;transform:rotate(-2deg);z-index:11;">META PIXEL · TRACKED</div>

        <!-- Custom Brass-Pinned Cut-Paper Puppet: Shoe Co. Merchant! -->
        <img id="cm-merch1" src="assets/gen/v9_comic_merchant.png" alt="" style="position:absolute;left:28px;top:985px;width:320px;filter:drop-shadow(14px 16px 0 rgba(43,34,25,0.34));z-index:12;transform-origin:50% 90%;"/>
        <!-- Comic Jagged Shout Bubble (cleanly right of scissors!) -->
        <div id="cm-snip" class="comic-shout" style="left:415px;top:1142px;transform:rotate(-7deg);">SNIP!</div>
        <!-- Bottom Narration Caption Box -->
        <div class="comic-caption">Store saves every tap · fires pixel tag</div>
      </div>

      <!-- 80px Cream Comic Gutter (x=1080..1160) -->
      <div style="position:absolute;left:1080px;top:0;width:80px;height:1920px;background:#F1E8D2;border-top:14px solid #2B2219;border-bottom:14px solid #2B2219;"></div>

      <!-- PANEL 2: THE META ADS PAPER COURT (x=1160..2240) -->
      <div id="cp-2" class="comic-panel" style="left:1160px;">
        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;">
          <!-- Engraved comic rays & warm atlas horizon -->
          <path d="M0 1320 L1080 1320 L1080 1920 L0 1920 Z" fill="#DFC9A4" stroke="#2B2219" stroke-width="5"/>
          <g id="cp2-burst" opacity="0.22" stroke="#C8463A" stroke-width="6">
            <line x1="540" y1="880" x2="80" y2="380"/><line x1="540" y1="880" x2="540" y2="210"/><line x1="540" y1="880" x2="1000" y2="380"/>
            <line x1="540" y1="880" x2="40" y2="900"/><line x1="540" y1="880" x2="1040" y2="900"/><line x1="540" y1="880" x2="160" y2="1280"/><line x1="540" y1="880" x2="920" y2="1280"/>
          </g>
          <!-- Center map podium arrows showing exact truth flow -->
          <path d="M295 835 Q540 735 760 835" fill="none" stroke="#2B2219" stroke-width="5.5" stroke-dasharray="14 10"/>
          <path d="M760 1000 Q540 1105 295 1000" fill="none" stroke="#2E8D87" stroke-width="5.5" stroke-dasharray="14 10"/>
        </svg>

        <div class="comic-tag"><small>PANEL 02 · META ADS</small>Signal &amp; Ad Auction</div>

        <!-- Paper Patches cleanly above & below puppets (zero leg/cane collision!) -->
        <div id="cp2-sig" class="comic-patch blue" style="left:265px;top:510px;width:550px;font-size:30px;opacity:0;transform:rotate(-2.5deg);z-index:10;">DATA SIGNAL (FREE) →</div>
        <div id="cp2-pay" class="comic-patch brass" style="left:265px;top:1345px;width:550px;font-size:30px;opacity:0;transform:rotate(2deg);z-index:10;">AD BUDGET $$$ → META</div>

        <!-- ★ Two Custom Brass-Pinned Cut-Paper Puppets Face-Off! ★ -->
        <img id="cm-merch2" src="assets/gen/v9_comic_merchant.png" alt="" style="position:absolute;left:34px;top:635px;width:335px;filter:drop-shadow(16px 18px 0 rgba(43,34,25,0.34));z-index:12;transform-origin:50% 90%;"/>
        <img id="cm-baron" src="assets/gen/v9_comic_baron.png" alt="" style="position:absolute;right:24px;top:605px;width:385px;filter:drop-shadow(-14px 18px 0 rgba(43,34,25,0.34));z-index:12;transform-origin:50% 90%;"/>

        <!-- ★ HUGE FULL-SCREEN VINTAGE CASH BURST EXPLOSION (keeps tags/caption razor-sharp above!) ★ -->
        <img id="cm-cash" src="assets/gen/v9_comic_cash_burst.png" alt="" style="position:absolute;left:20px;top:430px;width:1040px;opacity:0;z-index:14;pointer-events:none;filter:drop-shadow(14px 18px 0 rgba(43,34,25,0.22));"/>
        <div id="cm-kaching" class="comic-shout" style="left:300px;top:375px;font-size:66px;transform:rotate(-5deg);color:#C8463A;background:#F5E9C4;z-index:18;">KA-CHING!</div>

        <div class="comic-caption">Data Signal → Meta · Brands Pay for Ads</div>
      </div>
    </div>

    <!-- Comic Gutter Whip Speed Lines Overlay -->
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

# 4. Replace BEAT 17 HTML with ★ LEMO-OPUSCAR ASSEMBLY-LINE DIAGRAM (Cut-Away Smartphone Factory!) ★
factory_html = """  <!-- ★★★ V9 LEMO-OPUSCAR STYLE #2: ASSEMBLY-LINE DIAGRAM (Beat 17, 62.868-66.978s) ★★★ -->
  <div id="b17-factory" class="al-root ov-hidden">
    <div id="al-cam" class="al-cam">
      <!-- Flat Front-Elevation Smartphone Cut-Away Silhouette + Colour-Coded Pipes + Highlight Stripes + Flanges -->
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        <!-- Outer flat Nigel Holmes offset shadow on #F2ECE0 paper -->
        <rect x="78" y="236" width="960" height="1336" rx="76" fill="#1D2030" opacity="0.14"/>
        <!-- Thick body wall (#EE9F87) with crisp ink border on both sides -->
        <rect x="60" y="218" width="960" height="1336" rx="76" fill="#EE9F87" stroke="#1D2030" stroke-width="7"/>
        <!-- Dark Indigo Cut-Away Interior Ground (#24345A) with >=36px dark margin around rooms! -->
        <rect x="98" y="264" width="884" height="1244" rx="48" fill="#24345A" stroke="#1D2030" stroke-width="6"/>
        <!-- Top Speaker Intake Notch (with chain-hung Nameplate!) -->
        <rect x="430" y="230" width="220" height="22" rx="11" fill="#1D2030"/>
        <line x1="360" y1="264" x2="360" y2="296" stroke="#F3B23A" stroke-width="4" stroke-dasharray="5 5"/>
        <line x1="720" y1="264" x2="720" y2="296" stroke="#F3B23A" stroke-width="4" stroke-dasharray="5 5"/>
        <g id="al-title-sign" transform="translate(540, 316)">
          <rect x="-204" y="-26" width="414" height="58" rx="8" fill="#1D2030" opacity="0.32"/>
          <rect x="-210" y="-32" width="420" height="58" rx="8" fill="#FBF7EE" stroke="#1D2030" stroke-width="4.5"/>
          <text x="0" y="7" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="27" fill="#1D2030" letter-spacing="2">META AD FACTORY</text>
        </g>

        <!-- Riveted Horizontal Steel Floor Slab between floors -->
        <rect x="98" y="846" width="884" height="28" fill="#EE9F87" stroke="#1D2030" stroke-width="5"/>
        <g fill="#1D2030">
          <circle cx="145" cy="860" r="4"/><circle cx="265" cy="860" r="4"/><circle cx="385" cy="860" r="4"/><circle cx="540" cy="860" r="4"/><circle cx="695" cy="860" r="4"/><circle cx="815" cy="860" r="4"/><circle cx="935" cy="860" r="4"/>
        </g>

        <!-- 4 Cut-Away Room Frames (pale wall #FBF7EE, floor strip, spot colour frames!) -->
        <!-- Room 1: SHOPPING (Vermilion #E04A2F) -->
        <rect x="140" y="388" width="380" height="420" rx="10" fill="#FBF7EE" stroke="#E04A2F" stroke-width="9"/>
        <rect x="140" y="768" width="380" height="40" fill="#E04A2F" stroke="#1D2030" stroke-width="3.5"/>
        <rect x="140" y="388" width="380" height="420" rx="10" fill="none" stroke="#1D2030" stroke-width="4"/>

        <!-- Room 2: SEARCH (Ochre #F3B23A) -->
        <rect x="560" y="388" width="380" height="420" rx="10" fill="#FBF7EE" stroke="#F3B23A" stroke-width="9"/>
        <rect x="560" y="768" width="380" height="40" fill="#F3B23A" stroke="#1D2030" stroke-width="3.5"/>
        <rect x="560" y="388" width="380" height="420" rx="10" fill="none" stroke="#1D2030" stroke-width="4"/>

        <!-- Room 3: WEBSITES (Teal #2E8D87) -->
        <rect x="140" y="920" width="380" height="475" rx="10" fill="#FBF7EE" stroke="#2E8D87" stroke-width="9"/>
        <rect x="140" y="1355" width="380" height="40" fill="#2E8D87" stroke="#1D2030" stroke-width="3.5"/>
        <rect x="140" y="920" width="380" height="475" rx="10" fill="none" stroke="#1D2030" stroke-width="4"/>

        <!-- Room 4: META HQ CORE (Electric Blue #2563EB) -->
        <rect x="560" y="920" width="380" height="475" rx="10" fill="#24345A" stroke="#2563EB" stroke-width="9"/>
        <rect x="560" y="1355" width="380" height="40" fill="#2563EB" stroke="#1D2030" stroke-width="3.5"/>
        <rect x="560" y="920" width="380" height="475" rx="10" fill="none" stroke="#1D2030" stroke-width="4"/>

        <!-- Colour-Coded Pipes (ink border + spot colour + offset highlight stripe + flanges!) -->
        <!-- Pipe 1: Vermilion [1] -> [2] -->
        <path d="M518 655 L562 655" stroke="#1D2030" stroke-width="32" stroke-linecap="butt"/>
        <path d="M518 655 L562 655" stroke="#E04A2F" stroke-width="22"/>
        <path d="M518 648 L562 648" stroke="#FCA5A5" stroke-width="4.5"/>
        <rect x="534" y="636" width="12" height="38" fill="#1D2030"/>

        <!-- Pipe 2: Ochre [2] -> Chute Down -> [3] -->
        <path d="M750 808 L750 890 L330 890 L330 924" fill="none" stroke="#1D2030" stroke-width="32" stroke-linejoin="round"/>
        <path d="M750 808 L750 890 L330 890 L330 924" fill="none" stroke="#F3B23A" stroke-width="22" stroke-linejoin="round"/>
        <path d="M744 808 L744 884 L324 884 L324 924" fill="none" stroke="#FDE68A" stroke-width="4" stroke-linejoin="round"/>
        <rect x="525" y="871" width="14" height="38" fill="#1D2030"/>

        <!-- Pipe 3: Teal [3] -> [4] Master Brain Core! -->
        <path d="M518 1190 L562 1190" stroke="#1D2030" stroke-width="32"/>
        <path d="M518 1190 L562 1190" stroke="#2E8D87" stroke-width="22"/>
        <path d="M518 1183 L562 1183" stroke="#99F6E4" stroke-width="4.5"/>
        <rect x="534" y="1171" width="12" height="38" fill="#1D2030"/>

        <!-- Pipe 4: Direct Blue Output Feeder [4] -> Feed Door Glow -->
        <path d="M750 1395 L750 1468" stroke="#1D2030" stroke-width="32"/>
        <path d="M750 1395 L750 1468" stroke="#2563EB" stroke-width="22"/>
        <path d="M744 1395 L744 1468" stroke="#93C5FD" stroke-width="4.5"/>
        <rect x="652" y="1442" width="196" height="44" rx="8" fill="#F3B23A" stroke="#1D2030" stroke-width="4"/>
        <text x="750" y="1471" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="18" fill="#1D2030">AD → YOUR FEED</text>

        <!-- Moving Cargo Signal Dots riding pipes -->
        <circle id="al-dot1" cx="520" cy="655" r="8" fill="#FDE047" stroke="#1D2030" stroke-width="2.5" opacity="0"/>
        <circle id="al-dot2" cx="750" cy="810" r="8" fill="#FFFFFF" stroke="#1D2030" stroke-width="2.5" opacity="0"/>
        <circle id="al-dot3" cx="520" cy="1190" r="8" fill="#6EE7B7" stroke="#1D2030" stroke-width="2.5" opacity="0"/>
        <circle id="al-dot4" cx="750" cy="1398" r="9" fill="#FDE047" stroke="#1D2030" stroke-width="2.5" opacity="0"/>

        <!-- Conveyor Belt Inside Room 1 -->
        <rect x="155" y="704" width="350" height="22" rx="11" fill="#1D2030"/>
        <circle cx="176" cy="715" r="6" fill="#F3B23A"/><circle cx="246" cy="715" r="6" fill="#F3B23A"/><circle cx="316" cy="715" r="6" fill="#F3B23A"/><circle cx="386" cy="715" r="6" fill="#F3B23A"/><circle cx="456" cy="715" r="6" fill="#F3B23A"/>

        <!-- Room 4 Glow Pulse Behind Glass Brain Dome -->
        <circle id="al-core-glow" cx="750" cy="1115" r="118" fill="#60A5FA" opacity="0.18"/>
      </svg>

      <!-- Custom Fritz Kahn / Nigel Holmes Cut-Out Assets inside the 4 Rooms! -->
      <!-- Room 1: Faceless Worker + Sneaker Cargo riding conveyor! -->
      <img id="al-worker" src="assets/gen/v9_factory_worker.png" alt="" style="position:absolute;left:165px;top:526px;width:168px;z-index:7;transform-origin:50% 90%;"/>
      <img id="al-cargo" src="assets/gen/v9_comic_sneaker.png" alt="" style="position:absolute;left:316px;top:628px;width:158px;z-index:7;filter:drop-shadow(6px 6px 0 rgba(29,32,48,0.22));"/>

      <!-- Room 2: Sorting Sieve & Hopper Machine! -->
      <img id="al-sieve" src="assets/gen/v9_factory_sieve.png" alt="" style="position:absolute;left:596px;top:466px;width:308px;z-index:7;transform-origin:50% 50%;"/>

      <!-- Room 3: Industrial Hydraulic Stamping Press + STAMPED Badge! -->
      <img id="al-press" src="assets/gen/v9_factory_press.png" alt="" style="position:absolute;left:200px;top:1005px;width:265px;z-index:7;transform-origin:50% 85%;"/>
      <div id="al-stamp-tag" style="position:absolute;left:212px;top:1202px;background:#E04A2F;color:#FBF7EE;border:3.5px solid #1D2030;padding:4px 14px;font-family:'GeistMono',monospace;font-size:18px;font-weight:900;opacity:0;transform:rotate(-8deg);z-index:9;">TRACKED!</div>

      <!-- Room 4: Iconic Main Brain Data Press (Crystalline Glass Dome!) -->
      <img id="al-brain" src="assets/gen/v9_factory_brain.png" alt="" style="position:absolute;left:584px;top:1022px;width:332px;z-index:7;transform-origin:50% 80%;"/>

      <!-- 4 Numbered Station Plaques ([n] ENGLISH | STAGE) stuck cleanly onto top edge of each room! -->
      <div class="al-plaque" style="left:156px;top:366px;"><span id="fn-1" class="al-num">1</span>INTAKE · SHOPPING</div>
      <div class="al-plaque" style="left:576px;top:366px;"><span id="fn-2" class="al-num">2</span>SIEVE · SEARCH</div>
      <div class="al-plaque" style="left:156px;top:898px;"><span id="fn-3" class="al-num">3</span>PRESS · WEBSITES</div>
      <div class="al-plaque" style="left:576px;top:898px;"><span id="fn-4" class="al-num">4</span>CORE · META HQ</div>

      <!-- Legend Chip Bar lives inside world camera so it NEVER floats over zoomed-in Rooms 3/4! -->
      <div class="al-legend">
        <div class="al-chip"><span class="al-dot" style="background:#E04A2F;"></span>SHOP</div>
        <div class="al-chip"><span class="al-dot" style="background:#F3B23A;"></span>SEARCH</div>
        <div class="al-chip"><span class="al-dot" style="background:#2E8D87;"></span>SITES</div>
        <div class="al-chip"><span class="al-dot" style="background:#2563EB;"></span>META HQ</div>
      </div>
    </div>

    <!-- Work-Ticket Subtitle Stub (Assembly-Line Diagram native subtitle object!) -->
    <div class="al-ticket">
      <div id="al-stub" class="al-ticket-stub">STN 01</div>
      <div id="al-ttext" class="al-ticket-body">Every app feeds the Meta HQ line</div>
    </div>
    <div class="al-grain"></div>
  </div>"""

html = must_replace_re(html,
    r'<!-- BEAT 17 LANDLORD HQ -->.*?<!-- BEAT 18A \+ 18B -->',
    factory_html + "\n\n  <!-- BEAT 18A + 18B -->",
    "replace-B17-factory")

# 5. Swap V8 B11/B12 & B17 JS choreography cleanly + wire Librosa Beat-Synced Pulses!
new_b11_b12_js = """// ★★★ V9 LEMO-OPUSCAR #1: COMIC HISTORY CARTOON (Beats 11-12, Librosa 103.5 BPM!) ★★★
tl.fromTo("#b11-comic", {opacity:1, x:1080}, {x:0, duration:0.32, ease:"expo.out"}, 33.000);
tl.fromTo("#tr-sweep", {opacity:0.92, x:1160}, {opacity:0, x:-180, duration:0.34, ease:"expo.out", immediateRender:false}, 33.000);
tl.set("#comic-spread", {scale:1.0, x:0, y:0}, 33.000);

// Panel 1: Merchant hops on twos + cuts dotted line + slaps territory patches!
tl.fromTo("#cm-merch1", {y:90, rotation:-6}, {y:-34, rotation:5, duration:0.11, ease:"steps(2)"}, 33.228);
tl.to("#cm-merch1", {y:0, rotation:0, duration:0.12, ease:"back.out(2.0)"}, 33.340);
tl.to("#cm-merch1", {x:52, y:-22, rotation:4, duration:0.10, ease:"steps(2)"}, 33.773);
tl.to("#cm-merch1", {y:0, rotation:0, duration:0.11, ease:"power2.out"}, 33.875);
tl.to("#cm-shoe", {rotation:-4, scale:1.04, duration:0.14, yoyo:true, repeat:3, ease:"steps(2)"}, 33.773);
tl.to("#cut-line", {strokeDashoffset:-160, duration:2.4, ease:"none"}, 33.773);

// Height-is-shadow slaps (34px airborne -> 4px flat paper!) on exact librosa beats!
tl.fromTo("#cp-p1", {opacity:0, scale:1.22, y:-44}, {opacity:1, scale:1, y:0, boxShadow:"4px 5px 0 rgba(43,34,25,0.34)", duration:0.20, ease:"back.out(1.8)"}, 34.319);
tl.fromTo("#cp-p2", {opacity:0, scale:1.22, y:-44}, {opacity:1, scale:1, y:0, boxShadow:"4px 5px 0 rgba(43,34,25,0.34)", duration:0.20, ease:"back.out(1.8)"}, 35.027);
tl.fromTo("#cp-p3", {opacity:0, scale:1.22, y:-44}, {opacity:1, scale:1, y:0, boxShadow:"4px 5px 0 rgba(43,34,25,0.34)", duration:0.20, ease:"back.out(1.8)"}, 35.747);

// ★ Beat 36.455: Big META PIXEL patch SLAPS down + SNIP! + micro shake!
tl.fromTo("#cp-pixel", {opacity:0, scale:1.35, y:-60}, {opacity:1, scale:1, y:0, boxShadow:"5px 6px 0 rgba(43,34,25,0.38)", duration:0.22, ease:"back.out(2.0)"}, 36.455);
tl.fromTo("#cm-snip", {opacity:0, scale:0.55}, {opacity:1, scale:1.08, duration:0.16, ease:"back.out(2.2)"}, 36.460);
tl.to("#comic-spread", {x:-16, y:10, duration:0.05}, 36.460);
tl.to("#comic-spread", {x:14, y:-8, duration:0.05}, 36.510);
tl.to("#comic-spread", {x:0, y:0, duration:0.12}, 36.560);

// ★ Beat 37.849: LATERAL GUTTER WHIP across cream gutter into Panel 2 + speed lines!
tl.fromTo("#comic-speed", {opacity:0}, {opacity:0.88, duration:0.08, yoyo:true, repeat:1}, 37.800);
tl.to("#comic-spread", {x:-1160, duration:0.30, ease:"expo.inOut"}, 37.849);

// Panel 2: Merchant & Baron face-off on twos + signal/ad-budget patches!
tl.fromTo("#cm-merch2", {y:40, rotation:-4}, {y:0, rotation:2, duration:0.18, ease:"steps(2)"}, 38.200);
tl.fromTo("#cm-baron", {y:48, rotation:4}, {y:0, rotation:-2, duration:0.18, ease:"steps(2)"}, 38.300);
tl.fromTo("#cp2-sig", {opacity:0, scale:1.25, y:-48}, {opacity:1, scale:1, y:0, boxShadow:"4px 5px 0 rgba(43,34,25,0.34)", duration:0.20, ease:"back.out(1.8)"}, 38.522);
tl.fromTo("#cp2-pay", {opacity:0, scale:1.25, y:48}, {opacity:1, scale:1, y:0, boxShadow:"4px 5px 0 rgba(43,34,25,0.34)", duration:0.20, ease:"back.out(1.8)"}, 39.869);

// ★ Beat 40.530: MASSIVE VINTAGE CASH BURST EXPLOSION + KA-CHING! + BIG SHAKE (keeps tags/caption sharp!)
tl.fromTo("#cm-cash", {opacity:0, scale:0.25, rotation:-14}, {opacity:0.96, scale:0.96, rotation:4, duration:0.38, ease:"expo.out"}, 40.530);
tl.to("#cm-cash", {scale:1.08, rotation:10, y:24, duration:1.15, ease:"power1.out"}, 40.920);
tl.fromTo("#cm-kaching", {opacity:0, scale:0.45}, {opacity:1, scale:1.10, duration:0.20, ease:"back.out(2.4)"}, 40.540);
tl.to("#cm-merch2, #cm-baron", {y:-28, duration:0.14, yoyo:true, repeat:3, ease:"steps(2)"}, 40.550);
tl.to("#comic-spread", {x:-1178, y:-14, duration:0.05}, 40.530);
tl.to("#comic-spread", {x:-1142, y:16, duration:0.05}, 40.580);
tl.to("#comic-spread", {x:-1160, y:0, duration:0.18, ease:"expo.out"}, 40.630);

// ★ Beat 41.831: PULL BACK TO THE FULL 2-PANEL COMIC SPREAD ON THE #7B6A57 WOODEN TABLE!
tl.to("#comic-spread", {scale:0.455, x:30, y:520, duration:0.48, ease:"expo.inOut"}, 41.831);
tl.set("#b11-comic", {opacity:0}, 43.180);
"""

html = must_replace_re(html,
    r'// ★ TRANSITION 8 -> B11 Stem: Skewed Editorial Wipe In! ★.*?tl\.set\("#b12-sell", \{opacity:0, clipPath:"none"\}, [0-9.]+\);',
    new_b11_b12_js,
    "replace-B11-B12-js")

# Also align Beat 14 AI War Room camera moves & decoy swaps to EXACT LIBROSA beats (47.949, 49.110, 49.679, 50.236, 50.805, 51.363, 51.920)!
html = must_replace(html, '47.80);   // Whip-Pan LEFT -> Agent A', '47.949);  // Beat 47.949 Whip-Pan LEFT -> Agent A', "b14-panA")
html = must_replace(html, '49.15); // Whip-Pan RIGHT -> Agent B', '49.110);  // Beat 49.110 Whip-Pan RIGHT -> Agent B', "b14-panB")
html = must_replace(html, '50.45);    // Tilt DOWN -> Holo-Table Roulette', '50.805);  // Beat 50.805 Tilt DOWN -> Holo-Table Roulette', "b14-tilt")
html = must_replace(html, '51.650); // ★ Crash Pull-Back 98.4% Lock!', '51.920);  // Beat 51.920 ★ Crash Pull-Back 98.4% Lock!', "b14-lock")
html = must_replace(html, '49.40);', '49.679);', "b14-g1")
html = must_replace(html, '49.95);', '50.236);', "b14-r1")
html = must_replace(html, '50.42);', '50.805);', "b14-g2")
html = must_replace(html, '50.90);', '51.363);', "b14-r2")
# Sync Beat 14 lock burst rays + sneaker lock-on onto beat 51.920!
html = html.replace("51.650);", "51.920);")
html = html.replace("51.730);", "52.000);")
html = html.replace("52.010);", "52.280);")

# Replace B17 Landlord HQ JS with ★ V9 LEMO-OPUSCAR #2: ASSEMBLY-LINE DIAGRAM (Librosa 62.868..66.978s!) ★
new_b17_js = """// ★★★ V9 LEMO-OPUSCAR #2: ASSEMBLY-LINE DIAGRAM (Beat 17, Librosa beats 62.868..66.978s!) ★★★
tl.fromTo("#b17-factory", {opacity:1, clipPath:"inset(0% 50% 0% 50%)"}, {clipPath:"inset(0% 0% 0% 0%)", duration:0.28, ease:"expo.out"}, 62.868);

// Continuous flat front-elevation camera ride: [1] -> [2] -> [3] -> [4] -> GREAT PULL-BACK!
tl.fromTo("#al-cam", {scale:1.62, x:245, y:340}, {scale:1.58, x:215, y:335, duration:0.46, ease:"power2.out"}, 62.868);
tl.to("#al-cam", {scale:1.62, x:-230, y:340, duration:0.30, ease:"expo.inOut"}, 63.425);   // Beat 63.425 -> Room 2 SIEVE
tl.to("#al-cam", {scale:1.62, x:230, y:-180, duration:0.34, ease:"expo.inOut"}, 64.017);   // Beat 64.017 (kick=1.0!) -> Room 3 PRESS
tl.to("#al-cam", {scale:1.66, x:-225, y:-180, duration:0.34, ease:"expo.inOut"}, 65.144);  // Beat 65.144 -> Room 4 CORE
tl.to("#al-cam", {scale:1.00, x:0, y:0, duration:0.56, ease:"expo.out"}, 65.747);          // Beat 65.747 -> THE GREAT PULL-BACK!
tl.fromTo("#al-cam", {scale:1.00}, {scale:1.035, duration:0.12, yoyo:true, repeat:1, ease:"power2.out", immediateRender:false}, 66.397); // kick=1.0 punch!

// Station [1]: SHOPPING — sneaker rides conveyor + worker pulls lever + badge pops ochre!
tl.to("#fn-1", {backgroundColor:"#F3B23A", scale:1.18, duration:0.18, ease:"back.out(2.0)"}, 62.880);
tl.to("#fn-1", {scale:1.0, duration:0.12}, 63.060);
tl.fromTo("#al-worker", {rotation:-4}, {rotation:8, duration:0.18, yoyo:true, repeat:3, ease:"power2.inOut"}, 62.900);
tl.fromTo("#al-cargo", {x:-36}, {x:26, duration:0.62, ease:"power1.inOut"}, 62.880);
tl.fromTo("#al-dot1", {opacity:0, attr:{cx:520}}, {opacity:1, attr:{cx:560}, duration:0.26, ease:"none"}, 63.260);
tl.to("#al-dot1", {opacity:0, duration:0.06}, 63.520);

// Station [2]: SEARCH — sieve shakes & filters ochre blocks + ticket updates!
tl.set("#al-stub", {textContent:"STN 02"}, 63.425);
tl.set("#al-ttext", {textContent:"Search queries sorted & tagged"}, 63.425);
tl.to("#fn-2", {backgroundColor:"#F3B23A", scale:1.18, duration:0.18, ease:"back.out(2.0)"}, 63.425);
tl.to("#fn-2", {scale:1.0, duration:0.12}, 63.605);
tl.fromTo("#al-sieve", {x:-8, y:0}, {x:8, y:-5, duration:0.08, yoyo:true, repeat:9, ease:"none"}, 63.425);
tl.fromTo("#al-dot2", {opacity:0, attr:{cx:750, cy:810}}, {opacity:1, attr:{cx:750, cy:890}, duration:0.18, ease:"none"}, 63.700);
tl.to("#al-dot2", {attr:{cx:330, cy:890}, duration:0.22, ease:"none"}, 63.880);
tl.to("#al-dot2", {attr:{cx:330, cy:922}, opacity:0, duration:0.10}, 64.100);

// Station [3]: WEBSITES — ★ kick=1.0 Hydraulic Press STAMPS "TRACKED!"!
tl.set("#al-stub", {textContent:"STN 03"}, 64.017);
tl.set("#al-ttext", {textContent:"Pixel press stamps every site visit"}, 64.017);
tl.to("#fn-3", {backgroundColor:"#F3B23A", scale:1.18, duration:0.18, ease:"back.out(2.0)"}, 64.017);
tl.to("#fn-3", {scale:1.0, duration:0.12}, 64.197);
tl.fromTo("#al-press", {scaleY:1.00}, {scaleY:0.90, duration:0.09, yoyo:true, repeat:3, ease:"power3.inOut"}, 64.017);
tl.fromTo("#al-stamp-tag", {opacity:0, scale:1.6}, {opacity:1, scale:1.0, duration:0.18, ease:"back.out(2.2)"}, 64.100);
tl.fromTo("#al-dot3", {opacity:0, attr:{cx:520}}, {opacity:1, attr:{cx:560}, duration:0.28, ease:"none"}, 64.780);
tl.to("#al-dot3", {opacity:0, duration:0.06}, 65.060);

// Station [4]: META HQ CORE — Brain bell jar glows, gears pulse, output shoots to AD -> YOUR FEED!
tl.set("#al-stub", {textContent:"STN 04"}, 65.144);
tl.set("#al-ttext", {textContent:"All signals feed the Meta HQ brain"}, 65.144);
tl.to("#fn-4", {backgroundColor:"#F3B23A", scale:1.22, duration:0.18, ease:"back.out(2.0)"}, 65.144);
tl.to("#fn-4", {scale:1.0, duration:0.12}, 65.324);
tl.fromTo("#al-brain", {scale:1.00}, {scale:1.07, duration:0.22, yoyo:true, repeat:3, ease:"power2.out"}, 65.144);
tl.to("#al-core-glow", {opacity:0.55, attr:{r:148}, duration:0.28, yoyo:true, repeat:3, ease:"sine.inOut"}, 65.144);
tl.fromTo("#al-dot4", {opacity:0, attr:{cy:1395}}, {opacity:1, attr:{cy:1448}, duration:0.24, ease:"none"}, 65.500);
tl.set("#al-stub", {textContent:"LIVE"}, 65.747);
tl.set("#al-ttext", {textContent:"One connected ad prediction factory"}, 65.747);

// ★ Chain-hung title sign swings gently in on Great Pull-Back!
tl.fromTo("#al-title-sign", {rotation:-3}, {rotation:2, duration:0.35, yoyo:true, repeat:2, ease:"sine.inOut", transformOrigin:"50% 0%"}, 65.747);

// ★ TRANSITION 15 (B17 -> Live Speaker OUT on exact librosa beat 66.978s!): Twin Curtains Peel Open!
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

# 6. Inject Librosa Audio-Reactive Kick Pulses (beats from v9_beat_map.json!)
beat_js_lines = ["\n// ★★★ V9 LIBROSA AUDIO-REACTIVE BEAT & KICK PULSES (103.531 BPM) ★★★"]
# Subtle opening behind-head hero beat pops (first 5s)
for bt, sel in [(0.58, "#bh-1"), (1.138, "#bh-2"), (2.287, "#bh-3"), (3.460, "#bh-4"), (4.632, "#bh-5")]:
    beat_js_lines.append(f'tl.to("{sel}", {{scale:1.055, duration:0.08, yoyo:true, repeat:1, ease:"power2.out"}}, {bt:.3f});')
# Beat 5 mic waveform kick pulses on real librosa beats!
for bt in [b for b in BEATS if 9.0 <= b <= 11.8]:
    fi = min(len(PERC)-1, int(round(bt * 30)))
    amp = max(0.35, PERC[fi])
    beat_js_lines.append(f'tl.to("#b5-tile", {{scale:{1.0 + 0.045*amp:.3f}, duration:0.08, yoyo:true, repeat:1, ease:"power2.out"}}, {bt:.3f});')
# Beat 8 orbit ring beat pulses
for bt in [b for b in BEATS if 21.0 <= b <= 24.9]:
    fi = min(len(KICK)-1, int(round(bt * 30)))
    if KICK[fi] > 0.35:
        beat_js_lines.append(f'tl.to("#b8-sat", {{attr:{{r:{round(14 + 7*KICK[fi], 1)}}}, duration:0.08, yoyo:true, repeat:1}}, {bt:.3f});')
# Beat 14 War Room: REAL kick=1.0 radar & readout pulses!
for bt in [b for b in BEATS if 46.8 <= b <= 53.5]:
    fi = min(len(KICK)-1, int(round(bt * 30)))
    if KICK[fi] >= 0.45:
        beat_js_lines.append(f'tl.to("#holo-cw", {{scale:{1.0 + 0.06*KICK[fi]:.3f}, transformOrigin:"50% 50%", duration:0.09, yoyo:true, repeat:1, ease:"power2.out"}}, {bt:.3f});')
# Sync CTA button ring pulse on late beat!
beat_js_lines.append(f'tl.to("#b18-card", {{scale:1.022, duration:0.10, yoyo:true, repeat:1, ease:"power2.out"}}, 78.147);')

html = must_replace(html, "</script>", "\n".join(beat_js_lines) + "\n</script>", "librosa-pulses")

out_path = os.path.join(PROJ, "index.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html)
print(f"WROTE V9 {out_path} ({len(html):,} bytes, Lemo-Opuscar Comic History + Assembly-Line + {len(beat_js_lines)-1} Librosa beat pulses)")
