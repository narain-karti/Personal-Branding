"""
Surgical V11.3 patch: Replace #b5-mic (8.920-12.320s) with a rich Lemo-Opuscar
Halftone Dossier / Comic Print "SUSPICION -> NOT LISTENING!" mini-animation
100% locked to the extracted Marble & Copper palette:
  #1A1611 (Espresso Ink) · #1B2122 (Deep Marble Slate) · #3E7A82 (Petrol Teal)
  #6DA1A7 / #96C0C4 (Sea-Glass) · #D49642 (Antique Brass) · #C25536 (Kiln Rust)
  #EFE9DF (Warm Parchment) · #F7F3EC (Soft Ivory)
"""
import math, os, re, shutil

PROJ = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project"
INDEX = os.path.join(PROJ, "index.html")
BACKUP = os.path.join(PROJ, "scratch", "index_v11_pre_b5.html")
os.makedirs(os.path.dirname(BACKUP), exist_ok=True)
# Note: restore from backup if it exists so re-running patch_b5_v11.py is 100% idempotent!
if os.path.exists(BACKUP):
    shutil.copy2(BACKUP, INDEX)
else:
    shutil.copy2(INDEX, BACKUP)

html = open(INDEX, encoding="utf-8").read()

def must_replace_re(s, pattern, repl, label):
    out, n = re.subn(pattern, repl, s, count=1, flags=re.S)
    assert n == 1, f"Regex failed ({n} hits) for {label}: {pattern[:100]!r}"
    return out

# 1. Clean out stale #b5-tile librosa lines that sat accidentally inside <script src="gsap.min.js">
html = re.sub(r'tl\.to\("#b5-tile"[^\n]*\r?\n', '', html)

# 2. Add Beat 5 Marble & Copper Halftone-Dossier CSS
b5_css = """
  /* ── BEAT 5: LEMO-OPUSCAR "SUSPECTED WIRETAP -> BUSTED!" (Marble & Copper) ── */
  .b5-root {
    position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 21; overflow: hidden;
    background-color: #1B2122;
    background-image:
      radial-gradient(rgba(62,122,130,0.34) 3.4px, transparent 3.5px),
      radial-gradient(rgba(212,150,66,0.16) 2.2px, transparent 2.3px);
    background-size: 26px 26px, 34px 34px;
    background-position: 0 0, 13px 13px;
  }
  .b5-frame {
    position: absolute; inset: 32px; border: 5px solid #EFE9DF; pointer-events: none; z-index: 20;
    box-shadow: inset 0 0 0 4px #3E7A82;
  }
  .b5-cam {
    position: absolute; inset: 0; width: 1080px; height: 1920px;
    transform-origin: 540px 980px; z-index: 10; will-change: transform;
  }
  .b5-stamp {
    position: absolute; left: 50%; margin-left: -300px; top: 1295px; width: 600px; z-index: 24;
    border: 9px solid #C25536; outline: 4px dashed #C25536; outline-offset: -14px;
    background: rgba(239,233,223,0.96); color: #C25536; text-align: center;
    padding: 14px 20px; font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 52px;
    letter-spacing: 0.02em; transform: rotate(-7deg); opacity: 0;
    box-shadow: 10px 12px 0 rgba(26,22,17,0.58);
  }
  .b5-bubble {
    position: absolute; left: 88px; top: 474px; z-index: 18;
    background: #EFE9DF; border: 5px solid #1A1611; border-radius: 26px;
    padding: 15px 24px; box-shadow: 9px 9px 0 #C25536; opacity: 0;
    font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 29px; color: #1A1611;
  }
  .b5-bubble::after {
    content: ""; position: absolute; left: 112px; bottom: -26px;
    border: 14px solid transparent; border-top: 18px solid #1A1611;
  }
  .b5-verdict-bar {
    position: absolute; left: 76px; right: 76px; bottom: 205px; z-index: 22;
    background: #EFE9DF; border: 5px solid #1A1611; border-radius: 12px;
    padding: 16px 24px; box-shadow: 9px 9px 0 #D49642;
    display: flex; justify-content: space-between; align-items: center;
    font-family: 'GeistMono', monospace; font-weight: 900; font-size: 21px; color: #1A1611;
  }
"""
html = html.replace("</style>", b5_css + "\n</style>", 1)

# 3. Radial antique-brass sunburst rays behind the phone on bust!
b5_rays = "".join(
    f'<line x1="735" y1="1010" x2="{735 + 420*math.cos(i*math.tau/14):.1f}" y2="{1010 + 420*math.sin(i*math.tau/14):.1f}" stroke="#D49642" stroke-width="10" stroke-linecap="round"/>'
    for i in range(14)
)

# 4. Rich Lemo-Opuscar Beat 5 HTML (Suspicious Person + Magnifying Glass + Pulsing Phone -> X-Ray Cutaway MIC OFF + Stamp Slam!)
b5_html = f"""  <!-- ★★★ V11.3 BEAT 5: LEMO-OPUSCAR "SUSPECTED WIRETAP -> NOT LISTENING!" (Marble & Copper) ★★★ -->
  <div id="b5-mic" class="b5-root ov-hidden">
    <div class="b5-frame"></div>

    <!-- Stationary Dossier Header -->
    <div style="position:absolute;left:54px;right:54px;top:172px;z-index:22;display:flex;justify-content:space-between;align-items:flex-start;">
      <div style="background:#EFE9DF;border:4.5px solid #1A1611;padding:10px 20px;box-shadow:7px 7px 0 #3E7A82;font-family:'GeistMono',monospace;font-weight:900;font-size:20px;color:#1A1611;">CASE #01 · MIC CHECK</div>
      <div id="b5-status-chip" style="background:#C25536;border:4.5px solid #1A1611;padding:10px 20px;box-shadow:7px 7px 0 #1A1611;font-family:'GeistMono',monospace;font-weight:900;font-size:20px;color:#F7F3EC;display:inline-flex;align-items:center;gap:10px;"><span id="b5-rec-dot" style="width:13px;height:13px;border-radius:50%;background:#F7F3EC;display:inline-block;"></span><span id="b5-status-txt">SUSPECTED</span></div>
    </div>
    <div style="position:absolute;left:54px;right:54px;top:250px;z-index:22;font-family:'Archivo',sans-serif;font-weight:900;font-size:66px;line-height:0.94;color:#F7F3EC;text-shadow:7px 7px 0 #3E7A82;">Is Your Phone <span style="font-family:'Fraunces',serif;font-style:italic;color:#D49642;text-shadow:6px 6px 0 #1A1611;">Listening?</span></div>

    <div id="b5-cam" class="b5-cam">
      <!-- Layer A: Sunburst behind phone & character -->
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;z-index:2;">
        <g id="b5-burst" opacity="0">{b5_rays}</g>
      </svg>

      <!-- Layer B: Table surface + Dotted Investigation Border + Paranoia Sound Waves -->
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;z-index:5;">
        <defs>
          <pattern id="b5-dots" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(20)">
            <circle cx="11" cy="11" r="4" fill="#D49642" opacity="0.20"/>
          </pattern>
        </defs>
        <rect x="58" y="425" width="964" height="1085" rx="22" fill="url(#b5-dots)" stroke="#EFE9DF" stroke-width="4" stroke-dasharray="16 10" opacity="0.90"/>
        <!-- Table plinth -->
        <rect x="58" y="1210" width="964" height="300" rx="0" fill="#252D2E" stroke="#1A1611" stroke-width="5"/>
        <line x1="58" y1="1210" x2="1022" y2="1210" stroke="#D49642" stroke-width="5"/>
        <!-- Acoustic paranoia waves traveling Person -> Phone -->
        <g id="b5-waves" opacity="0" fill="none" stroke="#C25536" stroke-width="7" stroke-linecap="round">
          <path id="b5-wv1" d="M 465 920 Q 502 975 465 1030"/>
          <path id="b5-wv2" d="M 505 890 Q 556 975 505 1060"/>
          <path id="b5-wv3" d="M 548 860 Q 612 975 548 1090"/>
        </g>
        <!-- Flatlined soundwave line revealed when mic is busted! -->
        <line id="b5-flatline" x1="448" y1="985" x2="608" y2="985" stroke="#6DA1A7" stroke-width="7" stroke-dasharray="14 10" opacity="0"/>
      </svg>

      <!-- Thought bubble above suspicious guy -->
      <div id="b5-bubble" class="b5-bubble">“Wait… is it <span style="color:#C25536;">hearing me?!</span>”</div>

      <!-- Layer C: Characters & Cutaway Phone (outer immutable translate wrappers!) -->
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;z-index:12;">
        <!-- ★ SUSPICIOUS PERSON (Left side, hunched inspecting phone w/ magnifying glass!) ★ -->
        <g transform="translate(268, 965)"><g id="b5-person">
          <!-- Shadow -->
          <ellipse cx="-10" cy="246" rx="145" ry="20" fill="#111313" opacity="0.52"/>
          <!-- Torso (Petrol Teal turtleneck sweater — matches Narain's style!) -->
          <path d="M-112 248 L-100 62 Q-92 -8 0 -10 Q96 -8 108 62 L116 248 Z" fill="#3E7A82" stroke="#1A1611" stroke-width="7" stroke-linejoin="round"/>
          <!-- Turtleneck collar -->
          <rect x="-44" y="-34" width="88" height="44" rx="14" fill="#2E4B50" stroke="#1A1611" stroke-width="6"/>
          <!-- Subtle silver chain echoing Narain! -->
          <path d="M-38 14 Q0 108 38 14" fill="none" stroke="#EFE9DF" stroke-width="4" opacity="0.88"/>
          <!-- Neck & Head -->
          <g transform="translate(12, -118)"><g id="b5-head">
            <circle cx="0" cy="0" r="88" fill="#CF9268" stroke="#1A1611" stroke-width="7"/>
            <!-- Curly dark espresso hair -->
            <path d="M-84 -12 C-98 -98 -28 -118 0 -108 C32 -122 100 -94 86 -10 C70 -56 38 -62 0 -60 C-38 -62 -68 -52 -84 -12 Z" fill="#1A1611" stroke="#1A1611" stroke-width="4"/>
            <circle cx="-54" cy="-76" r="22" fill="#1A1611"/><circle cx="-12" cy="-88" r="24" fill="#1A1611"/><circle cx="30" cy="-86" r="24" fill="#1A1611"/><circle cx="64" cy="-68" r="20" fill="#1A1611"/>
            <!-- Ear -->
            <ellipse cx="-84" cy="4" rx="16" ry="24" fill="#CF9268" stroke="#1A1611" stroke-width="6"/>
            <!-- Expressive glossy eyes (side-eye right toward phone!) -->
            <ellipse cx="-14" cy="-6" rx="22" ry="25" fill="#F7F3EC" stroke="#1A1611" stroke-width="5.5"/>
            <ellipse cx="42" cy="-6" rx="22" ry="25" fill="#F7F3EC" stroke="#1A1611" stroke-width="5.5"/>
            <circle id="b5-pup-l" cx="-4" cy="-6" r="10" fill="#1A1611"/>
            <circle id="b5-pup-r" cx="52" cy="-6" r="10" fill="#1A1611"/>
            <circle cx="-1" cy="-10" r="3.5" fill="#F7F3EC"/><circle cx="55" cy="-10" r="3.5" fill="#F7F3EC"/>
            <!-- Furrowed suspicious eyebrows -->
            <path id="b5-brow-l" d="M-38 -36 L8 -28" stroke="#1A1611" stroke-width="8" stroke-linecap="round"/>
            <path id="b5-brow-r" d="M22 -28 L66 -38" stroke="#1A1611" stroke-width="8" stroke-linecap="round"/>
            <!-- Mustache & mouth (suspicious frown -> relieved "oh!" oval) -->
            <path d="M-6 28 Q16 18 40 28" fill="none" stroke="#1A1611" stroke-width="6" stroke-linecap="round"/>
            <path id="b5-mouth-susp" d="M0 44 Q18 38 36 46" fill="none" stroke="#1A1611" stroke-width="6" stroke-linecap="round"/>
            <ellipse id="b5-mouth-oh" cx="18" cy="48" rx="14" ry="18" fill="#1A1611" opacity="0"/>
            <!-- Nervous sweat drop -->
            <path id="b5-sweat" d="M-56 -24 C-68 -6 -62 12 -52 12 C-42 12 -38 -6 -56 -24 Z" fill="#96C0C4" stroke="#1A1611" stroke-width="4" opacity="0"/>
          </g></g>
          <!-- Articulated Arm holding Giant Brass Magnifying Glass aimed at Phone! -->
          <g transform="translate(88, 62)"><g id="b5-arm">
            <rect x="-12" y="-20" width="128" height="40" rx="20" fill="#3E7A82" stroke="#1A1611" stroke-width="6"/>
            <circle cx="116" cy="0" r="24" fill="#CF9268" stroke="#1A1611" stroke-width="6"/>
            <!-- Magnifying Glass -->
            <line x1="128" y1="-12" x2="178" y2="-56" stroke="#D49642" stroke-width="14" stroke-linecap="round"/>
            <circle cx="222" cy="-94" r="56" fill="rgba(150,192,196,0.28)" stroke="#1A1611" stroke-width="10"/>
            <circle cx="222" cy="-94" r="49" fill="none" stroke="#D49642" stroke-width="6"/>
            <path d="M192 -118 Q210 -132 232 -126" fill="none" stroke="#F7F3EC" stroke-width="6" stroke-linecap="round" opacity="0.72"/>
          </g></g>
        </g></g>

        <!-- ★ SMARTPHONE (Right side — flips from suspicious glowing screen -> X-RAY MIC-OFF hardware!) ★ -->
        <g transform="translate(762, 995)"><g id="b5-phone">
          <!-- Glowing aura while "suspected" -->
          <rect id="b5-ph-glow" x="-166" y="-266" width="332" height="532" rx="52" fill="#C25536" opacity="0.22"/>
          <!-- Outer Shadow -->
          <rect x="-140" y="-240" width="298" height="498" rx="42" fill="#1A1611" opacity="0.55"/>
          <!-- Phone Body -->
          <rect x="-148" y="-250" width="296" height="496" rx="42" fill="#1A1611" stroke="#EFE9DF" stroke-width="7"/>
          <rect x="-46" y="-232" width="92" height="14" rx="7" fill="#444038"/>

          <!-- FRONT FACE (SUSPECTED MIC WAVEFORM SCREEN) -->
          <g id="b5-scr-front">
            <rect x="-126" y="-204" width="252" height="408" rx="22" fill="#EFE9DF" stroke="#1A1611" stroke-width="5"/>
            <rect x="-92" y="-176" width="184" height="42" rx="21" fill="#C25536" stroke="#1A1611" stroke-width="4"/>
            <text x="0" y="-148" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="18" fill="#F7F3EC">MIC ACTIVE?</text>
            <!-- Pulsing red mic icon -->
            <rect x="-32" y="-102" width="64" height="96" rx="32" fill="#1A1611"/>
            <path d="M-54 -44 C-54 14 54 14 54 -44 M0 4 V42 M-36 42 H36" fill="none" stroke="#1A1611" stroke-width="11" stroke-linecap="round"/>
            <circle id="b5-ph-dot" cx="0" cy="-68" r="14" fill="#C25536"/>
            <!-- Mini live bars -->
            <rect id="b5-mb1" x="-78" y="84" width="16" height="46" rx="8" fill="#C25536"/>
            <rect id="b5-mb2" x="-44" y="68" width="16" height="78" rx="8" fill="#C25536"/>
            <rect id="b5-mb3" x="-10" y="54" width="16" height="106" rx="8" fill="#C25536"/>
            <rect id="b5-mb4" x="24" y="72" width="16" height="70" rx="8" fill="#C25536"/>
            <rect id="b5-mb5" x="58" y="88" width="16" height="38" rx="8" fill="#C25536"/>
            <text x="0" y="182" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#1A1611">EAVESDROPPING?</text>
          </g>

          <!-- X-RAY CUTAWAY FACE (REVEALS HARDWARE MIC SWITCH = OFF!) -->
          <g id="b5-scr-xray" opacity="0">
            <rect x="-126" y="-204" width="252" height="408" rx="22" fill="#252D2E" stroke="#6DA1A7" stroke-width="5"/>
            <text x="0" y="-164" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="18" fill="#D49642">X-RAY · HARDWARE</text>
            <!-- Circuit traces -->
            <path d="M-86 -120 H-32 V-44 H32 V-120 H86" fill="none" stroke="#3E7A82" stroke-width="6"/>
            <path d="M-86 92 H86" fill="none" stroke="#3E7A82" stroke-width="6"/>
            <!-- Physical Mic Toggle Switch (OFF!) -->
            <rect x="-92" y="-122" width="184" height="80" rx="40" fill="#1A1611" stroke="#EFE9DF" stroke-width="5"/>
            <circle id="b5-sw-knob" cx="48" cy="-82" r="30" fill="#C25536" stroke="#EFE9DF" stroke-width="4"/>
            <text id="b5-sw-txt" x="22" y="-74" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#EFE9DF">OFF</text>
            <!-- Unslashed clean mic icon with ONE animated thick rust slash -->
            <g transform="translate(0, 42)">
              <rect x="-26" y="-56" width="52" height="78" rx="26" fill="#6C6961" stroke="#EFE9DF" stroke-width="4"/>
              <path d="M-44 -10 C-44 38 44 38 44 -10 M0 28 V58 M-28 58 H28" fill="none" stroke="#EFE9DF" stroke-width="8" stroke-linecap="round"/>
              <line id="b5-slash" x1="-56" y1="-58" x2="56" y2="56" stroke="#C25536" stroke-width="14" stroke-linecap="round" stroke-dasharray="165" stroke-dashoffset="165"/>
            </g>
            <rect x="-102" y="132" width="204" height="44" rx="10" fill="#3E7A82" stroke="#EFE9DF" stroke-width="3.5"/>
            <text x="0" y="161" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="19" fill="#F7F3EC">AUDIO: 0 BYTES</text>
          </g>
        </g></g>
      </svg>

      <!-- MASSIVE HALFTONE RUBBER STAMP SLAM! -->
      <div id="b5-stamp" class="b5-stamp">NOT LISTENING!<div style="font-size:21px;font-family:'GeistMono',monospace;letter-spacing:0.10em;margin-top:2px;">MIC IS NOT THE TRICK</div></div>
    </div>

    <!-- Bottom Dossier Verdict Plate -->
    <div class="b5-verdict-bar">
      <span id="b5-v-left">CHECKING AUDIO PERMISSIONS…</span>
      <span id="b5-v-right" style="color:#C25536;">MIC: ?</span>
    </div>
  </div>"""

html = must_replace_re(html,
    r'<!-- BEAT 5 MIC OFF \(with Iris Clip-Path transition!\) -->.*?<!-- BEAT 7 STATUS PILL -->',
    b5_html + "\n\n  <!-- BEAT 7 STATUS PILL -->",
    "replace-b5-html")

# 5. Replace Beat 5 JS timeline (strictly synced to 8.920 - 12.320s words + 10.880s Vine Boom!)
b5_js = """// ★★★ V11.3 BEAT 5: LEMO-OPUSCAR "SUSPECTED WIRETAP -> NOT LISTENING!" ★★★
tl.fromTo("#b5-mic", {opacity:1, clipPath:"circle(0% at 50% 42%)"}, {clipPath:"circle(150% at 50% 42%)", duration:0.36, ease:"expo.out"}, 8.920);
tl.fromTo("#tr-iris", {opacity:0.95, scale:0.06}, {opacity:0, scale:1.35, duration:0.42, ease:"expo.out", immediateRender:false}, 8.920);

// 8.92-9.78 "And now you may think that your mobile..." -> Suspicious leaning close-up (zero overlap!)
tl.fromTo("#b5-cam", {scale:1.10, x:18, y:24}, {scale:1.05, x:10, y:16, duration:0.84, ease:"power2.out"}, 8.920);
tl.fromTo("#b5-person", {x:-60, opacity:0}, {x:0, opacity:1, duration:0.26, ease:"back.out(1.7)"}, 8.980);
tl.fromTo("#b5-phone", {x:60, opacity:0}, {x:0, opacity:1, duration:0.26, ease:"back.out(1.7)"}, 9.040);
tl.fromTo("#b5-bubble", {opacity:0, scale:0.75, y:14}, {opacity:1, scale:1, y:0, duration:0.22, ease:"back.out(1.9)"}, 9.220);
tl.fromTo("#b5-sweat", {opacity:0, y:-10}, {opacity:1, y:8, duration:0.45, repeat:2, yoyo:true}, 9.350);
tl.to("#b5-arm", {rotation:-10, svgOrigin:"0 0", duration:0.26, yoyo:true, repeat:5, ease:"steps(2)"}, 9.250);
tl.to("#b5-head", {rotation:6, svgOrigin:"0 0", duration:0.34, yoyo:true, repeat:3, ease:"steps(2)"}, 9.300);

// 9.82-10.80 "...just listen to..." -> Gentle zoom onto pulsing Phone (keeps bubble + guy + border inside frame!)
tl.to("#b5-cam", {scale:1.11, x:-34, y:24, duration:0.34, ease:"expo.inOut"}, 9.820);
tl.to("#b5-waves", {opacity:1, duration:0.15}, 9.860);
tl.fromTo("#b5-wv1", {opacity:0.25}, {opacity:1, duration:0.14, yoyo:true, repeat:5}, 9.880);
tl.fromTo("#b5-wv2", {opacity:0.20}, {opacity:1, duration:0.14, yoyo:true, repeat:5}, 9.950);
tl.fromTo("#b5-wv3", {opacity:0.15}, {opacity:1, duration:0.14, yoyo:true, repeat:5}, 10.020);
tl.to("#b5-ph-dot", {opacity:0.2, duration:0.14, yoyo:true, repeat:6}, 9.300);
tl.to("#b5-rec-dot", {opacity:0.2, duration:0.18, yoyo:true, repeat:6}, 8.950);
tl.to("#b5-ph-glow", {opacity:0.52, duration:0.18, yoyo:true, repeat:5}, 9.750);
tl.to("#b5-mb1", {scaleY:0.4, svgOrigin:"-70 130", duration:0.14, yoyo:true, repeat:7}, 9.050);
tl.to("#b5-mb2", {scaleY:0.35, svgOrigin:"-36 146", duration:0.16, yoyo:true, repeat:6}, 9.120);
tl.to("#b5-mb3", {scaleY:0.3, svgOrigin:"-2 160", duration:0.13, yoyo:true, repeat:8}, 9.020);
tl.to("#b5-mb4", {scaleY:0.45, svgOrigin:"32 142", duration:0.15, yoyo:true, repeat:7}, 9.100);
tl.to("#b5-mb5", {scaleY:0.5, svgOrigin:"66 126", duration:0.17, yoyo:true, repeat:6}, 9.080);

// ★ 10.880s MYTH-BUST (matches 10.35-10.84 BGM silence drop + Vine Boom!): X-RAY MIC OFF + STAMP SLAM! ★
tl.to("#b5-cam", {scale:1.00, duration:0.28, ease:"expo.out"}, 10.860);
tl.to("#b5-cam", {x:-16, y:12, duration:0.05}, 10.880);
tl.to("#b5-cam", {x:14, y:-10, duration:0.05}, 10.930);
tl.to("#b5-cam", {x:0, y:0, duration:0.16, ease:"expo.out"}, 10.980);

// Flip Phone Screen -> X-Ray Hardware MIC OFF!
tl.to("#b5-waves", {opacity:0, duration:0.12}, 10.860);
tl.to("#b5-flatline", {opacity:1, duration:0.18}, 10.920);
tl.to("#b5-ph-glow", {fill:"#3E7A82", opacity:0.18, duration:0.18}, 10.880);
tl.to("#b5-scr-front", {opacity:0, duration:0.12}, 10.860);
tl.to("#b5-scr-xray", {opacity:1, duration:0.14}, 10.900);
tl.to("#b5-sw-knob", {x:-96, fill:"#6C6961", duration:0.18, ease:"back.out(1.8)"}, 10.920);
tl.to("#b5-slash", {strokeDashoffset:0, duration:0.22, ease:"power3.out"}, 10.960);

// Guy reacts ("Oh!! Not my mic!")
tl.to("#b5-bubble", {opacity:0, scale:0.8, duration:0.14}, 10.860);
tl.to("#b5-sweat", {opacity:0, duration:0.12}, 10.880);
tl.to("#b5-brow-l", {y:-10, rotation:-12, svgOrigin:"-15 -32", duration:0.16, ease:"back.out(2.0)"}, 10.900);
tl.to("#b5-brow-r", {y:-10, rotation:12, svgOrigin:"44 -32", duration:0.16, ease:"back.out(2.0)"}, 10.900);
tl.to("#b5-pup-l, #b5-pup-r", {scale:1.15, duration:0.14}, 10.900);
tl.to("#b5-mouth-susp", {opacity:0, duration:0.08}, 10.900);
tl.to("#b5-mouth-oh", {opacity:1, duration:0.12}, 10.920);
tl.to("#b5-arm", {rotation:26, svgOrigin:"0 0", duration:0.24, ease:"back.out(1.6)"}, 10.920);

// HUGE Stamp Slam + Antique Brass Sunburst!
tl.fromTo("#b5-stamp", {opacity:0, scale:2.55, rotation:-18}, {opacity:1, scale:1.0, rotation:-7, duration:0.10, ease:"power4.in"}, 10.880);
tl.to("#b5-stamp", {scale:1.05, duration:0.08, yoyo:true, repeat:1}, 10.980);
tl.fromTo("#b5-burst", {opacity:0, scale:0.3, svgOrigin:"735 1010"}, {opacity:0.82, scale:1.12, duration:0.30, ease:"expo.out"}, 10.880);
tl.to("#b5-burst", {opacity:0.18, duration:0.55}, 11.240);

// Update HUD chips cleanly!
tl.set("#b5-status-chip", {backgroundColor:"#3E7A82"}, 10.900);
tl.set("#b5-status-txt", {textContent:"CLEARED"}, 10.900);
tl.set("#b5-v-left", {textContent:"NO CONVERSATION RECORDED"}, 10.920);
tl.set("#b5-v-right", {textContent:"MIC: OFF ✓", color:"#3E7A82"}, 10.920);

tl.set("#b5-mic", {opacity:0, clipPath:"none"}, 12.320);
"""
html = must_replace_re(html,
    r'// ★ TRANSITION 2 -> B5 Mic Off:.*?tl\.set\("#b5-mic", \{opacity:0, clipPath:"none"\}, [0-9.]+\);',
    b5_js,
    "replace-b5-js")

with open(INDEX, "w", encoding="utf-8") as f:
    f.write(html)
print(f"PATCHED V11.3 BEAT 5 into {INDEX} ({len(html):,} bytes, backup at {BACKUP})")
