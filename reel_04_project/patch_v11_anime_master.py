"""
V11.4 FINAL ANIME MASTER PATCH (runs cleanly from scratch/index_v11_pre_b5.html):
  1. Beat 5 (8.920-12.320s): Studio-grade /lemo-opuscar cel-anime-80s x comic-history
     "SUSPECTED WIRETAP -> X-RAY PCB SHOCK REVEAL" using keyed anime assets:
       v11_anime_suspicious.png, v11_anime_shocked.png, v11_anime_phone_xray.png
     100% locked to Marble & Copper palette + synced to 10.88s silence-drop + double shock SFX!
  2. Hard overflow:hidden inner stage clips inside B5, B8 (Blueprint), and B14 (Halftone Dossier)
     so ZERO camera zoom, pan, sunburst, robot, or border ever crosses a frame border!
  3. #transitions-layer z-index raised 36 -> 48 (above #captions-layer 42) + EVERY boundary
     caption trimmed/delayed so ZERO subtitles appear before exit/entry transitions complete!
  4. #b10-br (Amazon Cart recording) upgraded to a sleek dark-bezel computer monitor display
     with webcam dot, dark tab bar + URL pill, monitor neck, and weighted desktop stand!
"""
import math, os, re, shutil

PROJ = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project"
INDEX = os.path.join(PROJ, "index.html")
BACKUP = os.path.join(PROJ, "scratch", "index_v11_pre_b5.html")
assert os.path.exists(BACKUP), f"Missing clean backup {BACKUP}"
shutil.copy2(BACKUP, INDEX)

html = open(INDEX, encoding="utf-8").read()

def must_replace(s, old, new, label):
    assert old in s, f"Missing target for {label}: {old[:120]!r}"
    return s.replace(old, new, 1)

def must_replace_re(s, pattern, repl, label):
    out, n = re.subn(pattern, repl, s, count=1, flags=re.S)
    assert n == 1, f"Regex failed ({n} hits) for {label}: {pattern[:100]!r}"
    return out

# ── 0. Remove stale #b5-tile librosa lines that sat inside <script src="gsap.min.js"> ──
html = re.sub(r'tl\.to\("#b5-tile"[^\n]*\r?\n', '', html)

# ── 1. Raise #transitions-layer ABOVE #captions-layer so wipes cleanly cover text! ──
html = must_replace(html,
    "#transitions-layer { position: absolute; inset: 0; z-index: 36; pointer-events: none; overflow: hidden; }",
    "#transitions-layer { position: absolute; inset: 0; z-index: 48; pointer-events: none; overflow: hidden; }",
    "tr-zindex-above-caps")

# ── 2. Sleek Dark-Bezel Computer Monitor Display CSS for #b10-br (Amazon Cart recording!) ──
old_browser_css = """  .browser-light {
    position: absolute; left: 68px; top: 254px; width: 944px; height: 452px;
    border-radius: 24px; background: #F7F3EC; border: 1.5px solid rgba(26,22,17,0.10);
    box-shadow: 0 28px 66px rgba(26,22,17,0.16); overflow: hidden; transform-style: preserve-3d;
  }
  .browser-top { height: 40px; background: #EAE4DA; display: flex; align-items: center; gap: 8px; padding: 0 16px; border-bottom: 1px solid rgba(26,22,17,0.06); }"""
new_browser_css = """  .browser-light {
    position: absolute; left: 72px; top: 246px; width: 936px; height: 416px;
    border-radius: 18px; background: #1A1611; padding: 18px 14px 14px;
    border: 3.5px solid #3E7A82;
    box-shadow: 0 26px 56px rgba(26,22,17,0.34), inset 0 2px 0 rgba(239,233,223,0.14);
    overflow: hidden; transform-style: preserve-3d; z-index: 10;
  }
  .monitor-cam { position: absolute; top: 6px; left: 50%; width: 7px; height: 7px; margin-left: -3.5px; border-radius: 50%; background: #4E8A8F; box-shadow: 0 0 0 2px #252D2E; z-index: 12; }
  .monitor-screen { width: 100%; height: 100%; border-radius: 8px; overflow: hidden; background: #1B2122; border: 2px solid #252D2E; display: flex; flex-direction: column; }
  .browser-top { height: 34px; flex-shrink: 0; background: #252D2E; display: flex; align-items: center; gap: 8px; padding: 0 14px; border-bottom: 1.5px solid #1A1611; }
  .browser-url { margin-left: 12px; flex: 1; height: 22px; border-radius: 6px; background: #1A1611; border: 1px solid rgba(150,192,196,0.22); color: #EAE4DA; font-family: 'GeistMono', monospace; font-size: 13px; font-weight: 700; display: flex; align-items: center; padding: 0 12px; letter-spacing: 0.02em; }
  .monitor-neck { position: absolute; left: 50%; margin-left: -46px; top: 660px; width: 92px; height: 28px; background: linear-gradient(180deg, #1A1611 0%, #3E4749 100%); border-left: 2px solid #1A1611; border-right: 2px solid #1A1611; z-index: 8; }
  .monitor-base { position: absolute; left: 50%; margin-left: -135px; top: 686px; width: 270px; height: 16px; border-radius: 8px 8px 4px 4px; background: #1A1611; border-top: 2px solid #3E7A82; box-shadow: 0 10px 22px rgba(26,22,17,0.30); z-index: 9; }"""
html = must_replace(html, old_browser_css, new_browser_css, "monitor-css")

old_b10_br = """    <div id="b10-br" class="browser-light" style="top:254px;height:452px;">
      <div class="browser-top"><div class="bd r"></div><div class="bd y"></div><div class="bd g"></div></div>
      <div style="width:100%;height:412px;overflow:hidden;position:relative;"><video id="vid-sh" class="clip" src="assets/video/shoes_v4_blurred.mp4" muted playsinline data-start="27.850" data-duration="5.100" style="width:100%;height:100%;object-fit:cover;transform-origin:84% 58%;"></video></div>
    </div>"""
new_b10_br = """    <div id="b10-br" class="browser-light">
      <div class="monitor-cam"></div>
      <div class="monitor-screen">
        <div class="browser-top">
          <div class="bd r"></div><div class="bd y"></div><div class="bd g"></div>
          <div class="browser-url" id="b10-url">google.com/search?q=best+nike+shoes</div>
        </div>
        <div style="width:100%;flex:1;overflow:hidden;position:relative;"><video id="vid-sh" class="clip" src="assets/video/shoes_v4_blurred.mp4" muted playsinline data-start="27.850" data-duration="5.100" style="width:100%;height:100%;object-fit:cover;transform-origin:84% 58%;"></video></div>
      </div>
    </div>
    <div class="monitor-neck"></div>
    <div class="monitor-base"></div>"""
html = must_replace(html, old_b10_br, new_b10_br, "monitor-html")
# Slightly raise step pills above the dark monitor bezel!
html = must_replace(html,
    'style="position:absolute;left:50px;right:50px;top:186px;display:flex;justify-content:center;gap:14px;"',
    'style="position:absolute;left:50px;right:50px;top:174px;display:flex;justify-content:center;gap:14px;"',
    "st-pills-lift")

# ── 3. Hard overflow:hidden Inner Stage Borders for B8 Blueprint & B14 Halftone Dossier! ──
html = must_replace(html,
    """  <div id="b8-orbit" class="bp-root ov-hidden">
    <div id="b8-cam" class="bp-cam">
      <div class="bp-sheet-border"></div>""",
    """  <div id="b8-orbit" class="bp-root ov-hidden">
    <div class="bp-sheet-border" style="z-index:28;"></div>
    <div style="position:absolute;inset:40px;overflow:hidden;z-index:8;perspective:1400px;">
    <div id="b8-cam" class="bp-cam" style="inset:-40px;">""",
    "bp-inner-clip-open")
html = must_replace(html,
    """        <span>USER #8841</span>
      </div>
    </div>
  </div>

  <!-- BEAT 10A SNEAKER -->""",
    """        <span>USER #8841</span>
      </div>
    </div>
    </div>
  </div>

  <!-- BEAT 10A SNEAKER -->""",
    "bp-inner-clip-close")

html = must_replace(html,
    """  <div id="b14-ai" class="hd-root ov-hidden">
    <div class="hd-frame"></div>""",
    """  <div id="b14-ai" class="hd-root ov-hidden">
    <div class="hd-frame" style="z-index:28;"></div>""",
    "hd-frame-top")
html = must_replace(html,
    '    <div id="hd-cam" class="hd-cam">',
    '    <div style="position:absolute;inset:36px;overflow:hidden;z-index:10;"><div id="hd-cam" class="hd-cam" style="inset:-36px;">',
    "hd-inner-clip-open")
html = must_replace(html,
    """      <!-- MASSIVE HALFTONE RUBBER STAMP SLAM! -->
      <div id="hd-stamp" class="hd-stamp">PREDICTED!<div style="font-size:22px;font-family:'GeistMono',monospace;letter-spacing:0.12em;margin-top:2px;">DEPLOY SHOE AD NOW</div></div>
    </div>""",
    """      <!-- MASSIVE HALFTONE RUBBER STAMP SLAM! -->
      <div id="hd-stamp" class="hd-stamp">PREDICTED!<div style="font-size:22px;font-family:'GeistMono',monospace;letter-spacing:0.12em;margin-top:2px;">DEPLOY SHOE AD NOW</div></div>
    </div></div>""",
    "hd-inner-clip-close")

# Keep hd-bot-scout & hd-bot-analyst slightly inward so zero side clipping inside the new hard stage clip!
html = must_replace(html, '<g transform="translate(152, 1345)"><g id="hd-bot-scout">',
                    '<g transform="translate(178, 1345)"><g id="hd-bot-scout">', "hd-scout-in")
html = must_replace(html, '<g transform="translate(928, 1345)"><g id="hd-bot-analyst">',
                    '<g transform="translate(902, 1345)"><g id="hd-bot-analyst">', "hd-analyst-in")

# Dynamic monitor URL switch (Google search -> Amazon cart!) + Beat 14 pan/stamp polish!
html = must_replace(html,
    'tl.set("#hd-cam",',
    'tl.set("#b10-url", {textContent:"amazon.in/running-shoes/cart"}, 29.650);\ntl.set("#hd-cam",',
    "b10-url-switch") if 'tl.set("#hd-cam",' in html else must_replace(html,
    'tl.fromTo("#hd-cam",',
    'tl.set("#b10-url", {textContent:"amazon.in/running-shoes/cart"}, 29.650);\ntl.fromTo("#hd-cam",',
    "b10-url-switch")
html = must_replace(html,
    'tl.to("#hd-cam", {scale:1.06, x:55, y:-25, duration:0.42, ease:"expo.inOut"}, 48.24);',
    'tl.to("#hd-cam", {scale:1.04, x:22, y:-20, duration:0.42, ease:"expo.inOut"}, 48.24);', "hd-cam-l")
html = must_replace(html,
    'tl.to("#hd-cam", {scale:1.06, x:-55, y:-25, duration:0.42, ease:"expo.inOut"}, 49.40);',
    'tl.to("#hd-cam", {scale:1.04, x:-22, y:-20, duration:0.42, ease:"expo.inOut"}, 49.40);', "hd-cam-r")
html = must_replace(html,
    """  .hd-stamp {
    position: absolute; left: 50%; margin-left: -235px; top: 1222px; width: 470px; z-index: 24;
    border: 8px solid #C25536; outline: 4px dashed #C25536; outline-offset: -13px;
    background: rgba(239,233,223,0.96); color: #C25536; text-align: center;
    padding: 12px 16px; font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 46px;
    letter-spacing: 0.03em; transform: rotate(-9deg); opacity: 0;
    box-shadow: 10px 12px 0 rgba(26,22,17,0.52);
  }""",
    """  .hd-stamp {
    position: absolute; left: 50%; margin-left: -208px; top: 1240px; width: 416px; z-index: 24;
    border: 7px solid #C25536; outline: 3px dashed #C25536; outline-offset: -10px;
    background: rgba(239,233,223,0.97); color: #C25536; text-align: center;
    padding: 8px 12px; font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 36px;
    letter-spacing: 0.03em; transform: rotate(-5deg); opacity: 0;
    box-shadow: 9px 10px 0 rgba(26,22,17,0.52);
  }""",
    "hd-stamp-css")
html = must_replace(html,
    'tl.fromTo("#hd-stamp", {opacity:0, scale:2.65, rotation:-20}, {opacity:1, scale:1.0, rotation:-11, duration:0.10, ease:"power4.in"}, 52.10);',
    'tl.fromTo("#hd-stamp", {opacity:0, scale:2.65, rotation:-14}, {opacity:1, scale:1.0, rotation:-5, duration:0.10, ease:"power4.in"}, 52.10);',
    "hd-stamp-js")
html = must_replace(html,
    """<div style="font-size:22px;font-family:'GeistMono',monospace;letter-spacing:0.12em;margin-top:2px;">DEPLOY SHOE AD NOW</div>""",
    """<div style="font-size:18px;font-family:'GeistMono',monospace;letter-spacing:0.10em;margin-top:2px;">DEPLOY SHOE AD NOW</div>""",
    "hd-stamp-sub")

# ── 4. Beat 5: Lemo-Opuscar 80s Cel-Anime x Comic-History "SUSPICION -> X-RAY SHOCK REVEAL!" ──
b5_css = """
  /* ── BEAT 5: LEMO-OPUSCAR 80s CEL-ANIME "SUSPECTED WIRETAP -> X-RAY SHOCK REVEAL!" ── */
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
    position: absolute; inset: 32px; border: 5px solid #EFE9DF; pointer-events: none; z-index: 28;
    box-shadow: inset 0 0 0 4px #3E7A82;
  }
  .b5-stage {
    position: absolute; inset: 38px; overflow: hidden; z-index: 10;
  }
  .b5-cam {
    position: absolute; inset: -38px; width: 1080px; height: 1920px;
    transform-origin: 540px 980px; will-change: transform;
  }
  .b5-bubble {
    position: absolute; left: 112px; top: 446px; z-index: 20;
    background: #EFE9DF; border: 5px solid #1A1611; border-radius: 26px;
    padding: 15px 24px; box-shadow: 9px 9px 0 #C25536; opacity: 0;
    font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 30px; color: #1A1611;
  }
  .b5-bubble::after {
    content: ""; position: absolute; left: 132px; bottom: -26px;
    border: 14px solid transparent; border-top: 18px solid #1A1611;
  }
  .b5-sticky {
    position: absolute; padding: 10px 14px; background: #D49642; border: 3.5px solid #1A1611;
    font-family: 'GeistMono', monospace; font-size: 16px; font-weight: 900; color: #1A1611;
    box-shadow: 6px 6px 0 rgba(26,22,17,0.38); z-index: 7;
  }
  .b5-stamp {
    position: absolute; left: 50%; margin-left: -305px; top: 1300px; width: 610px; z-index: 25;
    border: 9px solid #C25536; outline: 4px dashed #C25536; outline-offset: -14px;
    background: rgba(239,233,223,0.97); color: #C25536; text-align: center;
    padding: 14px 20px; font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 52px;
    letter-spacing: 0.02em; transform: rotate(-6deg); opacity: 0;
    box-shadow: 10px 12px 0 rgba(26,22,17,0.62);
  }
  .b5-verdict-bar {
    position: absolute; left: 74px; right: 74px; bottom: 192px; z-index: 26;
    background: #EFE9DF; border: 5px solid #1A1611; border-radius: 12px;
    padding: 16px 24px; box-shadow: 9px 9px 0 #D49642;
    display: flex; justify-content: space-between; align-items: center;
    font-family: 'GeistMono', monospace; font-weight: 900; font-size: 21px; color: #1A1611;
  }
  .b5-flash {
    position: absolute; inset: 0; background: #F7F3EC; z-index: 29; opacity: 0; pointer-events: none;
  }
"""
html = html.replace("</style>", b5_css + "\n</style>", 1)

b5_rays = "".join(
    f'<line x1="745" y1="985" x2="{745 + 520*math.cos(i*math.tau/16):.1f}" y2="{985 + 520*math.sin(i*math.tau/16):.1f}" stroke="#D49642" stroke-width="10" stroke-linecap="round"/>'
    for i in range(16)
)
b5_speed = "".join(
    f'<line x1="745" y1="985" x2="{745 + 780*math.cos(i*math.tau/28):.1f}" y2="{985 + 780*math.sin(i*math.tau/28):.1f}" stroke="#C25536" stroke-width="{3 if i%2 else 6}" opacity="0.45"/>'
    for i in range(28)
)

b5_html = f"""  <!-- ★★★ V11.4 BEAT 5: LEMO-OPUSCAR 80s CEL-ANIME "SUSPECTED WIRETAP -> X-RAY SHOCK REVEAL!" ★★★ -->
  <div id="b5-mic" class="b5-root ov-hidden">
    <div class="b5-frame"></div>
    <div id="b5-flash" class="b5-flash"></div>

    <!-- Stationary Dossier Header -->
    <div style="position:absolute;left:58px;right:58px;top:172px;z-index:26;display:flex;justify-content:space-between;align-items:flex-start;">
      <div style="background:#EFE9DF;border:4.5px solid #1A1611;padding:10px 20px;box-shadow:7px 7px 0 #3E7A82;font-family:'GeistMono',monospace;font-weight:900;font-size:20px;color:#1A1611;">CASE #01 · MIC CHECK</div>
      <div id="b5-status-chip" style="background:#C25536;border:4.5px solid #1A1611;padding:10px 20px;box-shadow:7px 7px 0 #1A1611;font-family:'GeistMono',monospace;font-weight:900;font-size:20px;color:#F7F3EC;display:inline-flex;align-items:center;gap:10px;"><span id="b5-rec-dot" style="width:13px;height:13px;border-radius:50%;background:#F7F3EC;display:inline-block;"></span><span id="b5-status-txt">SUSPECTED</span></div>
    </div>
    <div style="position:absolute;left:58px;right:58px;top:248px;z-index:26;font-family:'Archivo',sans-serif;font-weight:900;font-size:66px;line-height:0.94;color:#F7F3EC;text-shadow:7px 7px 0 #3E7A82;">Is Your Phone <span style="font-family:'Fraunces',serif;font-style:italic;color:#D49642;text-shadow:6px 6px 0 #1A1611;">Listening?</span></div>

    <!-- Hard-clipped inner stage (ZERO pixels ever escape .b5-frame!) -->
    <div class="b5-stage">
      <div id="b5-cam" class="b5-cam">
        <!-- Atmosphere: desk lamp cone, halftone wall, anime speedlines, sticky notes -->
        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;pointer-events:none;z-index:2;">
          <defs>
            <linearGradient id="b5-lamp" x1="0.5" y1="0" x2="0.5" y2="1">
              <stop offset="0%" stop-color="#D49642" stop-opacity="0.28"/>
              <stop offset="100%" stop-color="#D49642" stop-opacity="0.0"/>
            </linearGradient>
          </defs>
          <!-- Warm angled desk lamp pool -->
          <polygon points="480,350 610,350 1040,1360 80,1360" fill="url(#b5-lamp)"/>
          <!-- Anime radial paranoia speedlines -->
          <g id="b5-speed" opacity="0">{b5_speed}</g>
          <!-- Antique brass sunburst on myth-bust -->
          <g id="b5-burst" opacity="0">{b5_rays}</g>
          <!-- Shockwave rings -->
          <circle id="b5-shock1" cx="745" cy="985" r="80" fill="none" stroke="#EFE9DF" stroke-width="10" opacity="0"/>
          <circle id="b5-shock2" cx="745" cy="985" r="80" fill="none" stroke="#D49642" stroke-width="8" opacity="0"/>
          <!-- Wooden desk table -->
          <rect x="0" y="1240" width="1080" height="680" fill="#252D2E" stroke="#1A1611" stroke-width="6"/>
          <line x1="0" y1="1240" x2="1080" y2="1240" stroke="#D49642" stroke-width="6"/>
          <!-- Acoustic paranoia arcs between guy & phone -->
          <g id="b5-waves" opacity="0" fill="none" stroke="#C25536" stroke-width="8" stroke-linecap="round">
            <path id="b5-wv1" d="M 520 885 Q 560 960 520 1035"/>
            <path id="b5-wv2" d="M 562 850 Q 618 960 562 1070"/>
            <path id="b5-wv3" d="M 608 820 Q 674 960 608 1100"/>
          </g>
          <!-- Shattering red wave shards on bust -->
          <g id="b5-shards" opacity="0" fill="#C25536" stroke="#1A1611" stroke-width="3">
            <polygon id="b5-sh1" points="560,920 595,905 585,945"/>
            <polygon id="b5-sh2" points="580,990 618,982 602,1022"/>
            <polygon id="b5-sh3" points="545,1030 578,1050 548,1072"/>
            <polygon id="b5-sh4" points="615,875 648,865 638,900"/>
            <polygon id="b5-sh5" points="545,865 568,840 582,872"/>
          </g>
          <!-- Exclamation burst marks on shock face -->
          <g id="b5-excl" opacity="0" font-family="Archivo" font-weight="900" fill="#D49642" stroke="#1A1611" stroke-width="4">
            <text x="165" y="610" font-size="88" transform="rotate(-14 165 610)">!</text>
            <text x="415" y="575" font-size="96" transform="rotate(12 415 575)">!</text>
          </g>
        </svg>

        <!-- Pinned investigation sticky notes -->
        <div class="b5-sticky" style="right:92px;top:450px;transform:rotate(6deg);">MIC ON?</div>
        <div class="b5-sticky" style="right:132px;top:526px;background:#EFE9DF;transform:rotate(-5deg);">COINCIDENCE?</div>

        <!-- Speech thought bubble -->
        <div id="b5-bubble" class="b5-bubble">“Wait… is it <span style="color:#C25536;">hearing me?!</span>”</div>

        <!-- ★ 80s CEL-ANIME CHARACTER: SUSPICIOUS -> SHOCKED HARD SWAP! ★ -->
        <img id="b5-char-susp" src="assets/gen/v11_anime_suspicious.png" alt="" style="position:absolute;left:22px;top:635px;width:548px;z-index:12;filter:drop-shadow(12px 16px 0 rgba(26,22,17,0.48));transform-origin:45% 95%;"/>
        <img id="b5-char-shock" src="assets/gen/v11_anime_shocked.png" alt="" style="position:absolute;left:18px;top:625px;width:552px;z-index:12;opacity:0;filter:drop-shadow(12px 16px 0 rgba(26,22,17,0.48));transform-origin:50% 95%;"/>

        <!-- ★ RIGHT SIDE: SUSPECTED PULSING PHONE -> ANIME X-RAY PCB CUTAWAY! ★ -->
        <div id="b5-ph-front" style="position:absolute;left:602px;top:705px;width:342px;height:520px;border-radius:42px;background:#1A1611;border:7px solid #EFE9DF;padding:18px;box-shadow:0 0 0 5px #C25536, 16px 22px 0 rgba(26,22,17,0.52);z-index:14;display:flex;flex-direction:column;align-items:center;justify-content:space-between;">
          <div style="width:94px;height:12px;border-radius:6px;background:#444038;"></div>
          <div style="width:100%;flex:1;margin:14px 0;border-radius:22px;background:#EFE9DF;border:4.5px solid #1A1611;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;padding:18px;">
            <div style="background:#C25536;color:#F7F3EC;border:4px solid #1A1611;border-radius:99px;padding:7px 20px;font-family:'GeistMono',monospace;font-weight:900;font-size:19px;">● MIC ACTIVE?</div>
            <svg width="110" height="128" viewBox="-55 -64 110 128">
              <rect x="-24" y="-56" width="48" height="74" rx="24" fill="#1A1611"/>
              <path d="M-42 -12 C-42 32 42 32 42 -12 M0 20 V50 M-28 50 H28" fill="none" stroke="#1A1611" stroke-width="10" stroke-linecap="round"/>
              <circle id="b5-led" cx="0" cy="-26" r="11" fill="#C25536"/>
            </svg>
            <div style="display:flex;align-items:center;gap:9px;height:64px;">
              <div id="b5-vu1" style="width:14px;height:28px;border-radius:7px;background:#C25536;border:2px solid #1A1611;"></div>
              <div id="b5-vu2" style="width:14px;height:52px;border-radius:7px;background:#C25536;border:2px solid #1A1611;"></div>
              <div id="b5-vu3" style="width:14px;height:64px;border-radius:7px;background:#D49642;border:2px solid #1A1611;"></div>
              <div id="b5-vu4" style="width:14px;height:44px;border-radius:7px;background:#C25536;border:2px solid #1A1611;"></div>
              <div id="b5-vu5" style="width:14px;height:24px;border-radius:7px;background:#C25536;border:2px solid #1A1611;"></div>
            </div>
            <div style="font-family:'Archivo',sans-serif;font-weight:900;font-size:24px;color:#1A1611;letter-spacing:-0.01em;">LISTENING?</div>
          </div>
          <div style="width:70px;height:6px;border-radius:3px;background:#444038;"></div>
        </div>

        <!-- ★ ANIME X-RAY CUTAWAY SMARTPHONE (exposed brass PCB + OFF switch + muted mic!) ★ -->
        <div id="b5-ph-xray" style="position:absolute;left:508px;top:630px;width:540px;opacity:0;z-index:16;transform-origin:50% 50%;">
          <img src="assets/gen/v11_anime_phone_xray.png" alt="" style="width:100%;height:auto;display:block;filter:drop-shadow(12px 18px 0 rgba(26,22,17,0.52));"/>
          <div id="b5-audio-tag" style="position:absolute;right:48px;top:24px;background:#3E7A82;color:#F7F3EC;border:4px solid #EFE9DF;padding:8px 18px;border-radius:10px;font-family:'GeistMono',monospace;font-weight:900;font-size:19px;box-shadow:6px 6px 0 #1A1611;">AUDIO: 0 BYTES</div>
          <div id="b5-off-tag" style="position:absolute;left:64px;bottom:14px;background:#D49642;color:#1A1611;border:4px solid #1A1611;padding:7px 16px;border-radius:8px;font-family:'GeistMono',monospace;font-weight:900;font-size:19px;box-shadow:6px 6px 0 #1A1611;">SWITCH: OFF ✓</div>
        </div>

        <!-- MASSIVE STAMP SLAM -->
        <div id="b5-stamp" class="b5-stamp">NOT LISTENING!<div style="font-size:21px;font-family:'GeistMono',monospace;letter-spacing:0.10em;margin-top:2px;">MIC IS NOT THE TRICK</div></div>
      </div>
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
    "replace-b5-anime-html")

# ── 5. Beat 5 Anime Choreography JS (zero overlapping tweens, exact 10.88s shock reveal!) ──
b5_js = """// ★★★ V11.4 BEAT 5: LEMO-OPUSCAR 80s CEL-ANIME "SUSPICION -> X-RAY SHOCK REVEAL!" ★★★
tl.fromTo("#b5-mic", {opacity:1, clipPath:"circle(0% at 50% 42%)"}, {opacity:1, clipPath:"circle(150% at 50% 42%)", duration:0.36, ease:"expo.out"}, 8.920);
tl.fromTo("#tr-iris", {opacity:0.95, scale:0.06}, {opacity:0, scale:1.35, duration:0.42, ease:"expo.out", immediateRender:false}, 8.920);

// Explicitly hide Act III reveal elements until 10.880s (prevent immediateRender bleed!)
tl.set("#b5-char-shock, #b5-ph-xray, #b5-stamp, #b5-excl, #b5-burst, #b5-shards, #b5-waves, #b5-speed", {opacity:0}, 8.920);

// Act I (8.92-9.78): Anime suspicious inspector pushes in!
tl.fromTo("#b5-cam", {scale:1.08, x:14, y:20}, {scale:1.02, x:6, y:8, duration:0.84, ease:"power2.out"}, 8.920);
tl.fromTo("#b5-char-susp", {x:-90, opacity:0}, {x:0, opacity:1, duration:0.24, ease:"expo.out"}, 8.960);
tl.fromTo("#b5-ph-front", {x:90, opacity:0}, {x:0, opacity:1, duration:0.24, ease:"expo.out"}, 9.020);
tl.fromTo("#b5-bubble", {opacity:0, scale:0.72, y:14}, {opacity:1, scale:1, y:0, duration:0.22, ease:"back.out(1.9)"}, 9.200);
tl.to("#b5-char-susp", {x:6, y:-4, duration:0.12, yoyo:true, repeat:6, ease:"steps(2)"}, 9.240);

// Act II (9.80-10.82): Tight anime push onto pulsing phone + paranoia speedlines & VU meter!
tl.to("#b5-cam", {scale:1.06, x:-14, y:16, duration:0.32, ease:"expo.inOut"}, 9.800);
tl.to("#b5-speed", {opacity:0.78, duration:0.22}, 9.820);
tl.to("#b5-waves", {opacity:1, duration:0.14}, 9.820);
tl.fromTo("#b5-wv1", {opacity:0.2}, {opacity:1, duration:0.14, yoyo:true, repeat:5}, 9.820);
tl.fromTo("#b5-wv2", {opacity:0.2}, {opacity:1, duration:0.14, yoyo:true, repeat:5}, 9.900);
tl.fromTo("#b5-wv3", {opacity:0.2}, {opacity:1, duration:0.14, yoyo:true, repeat:5}, 9.980);
tl.to("#b5-led, #b5-rec-dot", {opacity:0.15, duration:0.14, yoyo:true, repeat:7}, 9.050);
tl.to("#b5-vu1", {scaleY:1.8, transformOrigin:"50% 100%", duration:0.14, yoyo:true, repeat:8}, 9.050);
tl.to("#b5-vu2", {scaleY:0.45, transformOrigin:"50% 100%", duration:0.12, yoyo:true, repeat:9}, 9.080);
tl.to("#b5-vu3", {scaleY:0.35, transformOrigin:"50% 100%", duration:0.15, yoyo:true, repeat:7}, 9.100);
tl.to("#b5-vu4", {scaleY:1.4, transformOrigin:"50% 100%", duration:0.13, yoyo:true, repeat:8}, 9.060);
tl.to("#b5-vu5", {scaleY:2.0, transformOrigin:"50% 100%", duration:0.14, yoyo:true, repeat:8}, 9.120);

// ★ Act III (10.880s): IMPACT FLASH + HARD ANIME SHOCK SWAP + X-RAY CUTAWAY PCB + STAMP SLAM! ★
tl.fromTo("#b5-flash", {opacity:0}, {opacity:0.88, duration:0.04}, 10.860);
tl.to("#b5-flash", {opacity:0, duration:0.14}, 10.900);
tl.to("#b5-cam", {scale:1.00, duration:0.26, ease:"expo.out"}, 10.860);
tl.to("#b5-cam", {x:-16, y:12, duration:0.05}, 10.880);
tl.to("#b5-cam", {x:14, y:-10, duration:0.05}, 10.930);
tl.to("#b5-cam", {x:0, y:0, duration:0.14, ease:"expo.out"}, 10.980);

// Hard swap Suspicious -> Shocked anime character + "!" burst!
tl.set("#b5-char-susp", {opacity:0}, 10.880);
tl.set("#b5-bubble", {opacity:0}, 10.880);
tl.set("#b5-waves, #b5-speed", {opacity:0}, 10.880);
tl.fromTo("#b5-char-shock", {opacity:1, scale:1.12, x:-18}, {opacity:1, scale:1.0, x:0, duration:0.22, ease:"back.out(2.0)", immediateRender:false}, 10.880);
tl.fromTo("#b5-excl", {opacity:0, scale:0.4, svgOrigin:"310 590"}, {opacity:1, scale:1.12, duration:0.18, ease:"back.out(2.4)"}, 10.900);

// Shattering red wave shards burst outward!
tl.set("#b5-shards", {opacity:1}, 10.880);
tl.to("#b5-sh1", {x:-48, y:-55, rotation:-65, opacity:0, duration:0.45, ease:"power2.out"}, 10.890);
tl.to("#b5-sh2", {x:32, y:10, rotation:80, opacity:0, duration:0.42, ease:"power2.out"}, 10.890);
tl.to("#b5-sh3", {x:-60, y:62, rotation:-90, opacity:0, duration:0.48, ease:"power2.out"}, 10.890);
tl.to("#b5-sh4", {x:48, y:-70, rotation:70, opacity:0, duration:0.45, ease:"power2.out"}, 10.890);
tl.to("#b5-sh5", {x:-24, y:-82, rotation:-55, opacity:0, duration:0.44, ease:"power2.out"}, 10.890);

// Dual shockwave rings + antique brass sunburst!
tl.fromTo("#b5-shock1", {opacity:0.95, attr:{r:80}}, {opacity:0, attr:{r:420}, duration:0.44, ease:"power2.out"}, 10.880);
tl.fromTo("#b5-shock2", {opacity:0.85, attr:{r:60}}, {opacity:0, attr:{r:340}, duration:0.52, ease:"power2.out"}, 10.920);
tl.fromTo("#b5-burst", {opacity:0, scale:0.3, svgOrigin:"745 985"}, {opacity:0.82, scale:1.06, duration:0.28, ease:"expo.out"}, 10.880);
tl.to("#b5-burst", {opacity:0.20, duration:0.55}, 11.240);

// Swap pulsing Phone -> X-RAY Cutaway PCB Anime Phone!
tl.set("#b5-ph-front", {opacity:0}, 10.880);
tl.fromTo("#b5-ph-xray", {opacity:1, scale:0.74, rotation:8, y:34}, {opacity:1, scale:1.02, rotation:-1, y:0, duration:0.28, ease:"back.out(1.8)", immediateRender:false}, 10.880);
tl.to("#b5-ph-xray", {y:-10, duration:0.65, yoyo:true, repeat:1, ease:"sine.inOut"}, 11.200);

// Massive Stamp Slam!
tl.fromTo("#b5-stamp", {opacity:0, scale:2.5, rotation:-16}, {opacity:1, scale:1.0, rotation:-6, duration:0.10, ease:"power4.in"}, 10.900);
tl.to("#b5-stamp", {scale:1.05, duration:0.08, yoyo:true, repeat:1}, 11.000);

// Flip header & verdict bar cleanly!
tl.set("#b5-status-chip", {backgroundColor:"#3E7A82"}, 10.900);
tl.set("#b5-status-txt", {textContent:"CLEARED"}, 10.900);
tl.set("#b5-v-left", {textContent:"NO CONVERSATION RECORDED"}, 10.920);
tl.set("#b5-v-right", {textContent:"MIC: OFF ✓", color:"#3E7A82"}, 10.920);

tl.set("#b5-mic", {opacity:0, clipPath:"none"}, 12.320);
"""
html = must_replace_re(html,
    r'// ★ TRANSITION 2 -> B5 Mic Off:.*?tl\.set\("#b5-mic", \{opacity:0, clipPath:"none"\}, [0-9.]+\);',
    b5_js,
    "replace-b5-anime-js")

# ── 6. FIX ALL SUBTITLE/TRANSITION BOUNDARIES (zero subtitles appearing BEFORE transitions end!) ──
caption_fixes = [
    # Hide cg-5 before B4 split slides down (5.44s)!
    ('tl.to("#cg-5", {opacity:0, y:-10, duration:0.07, ease:"power2.in"}, 5.710);',
     'tl.to("#cg-5", {opacity:0, y:-10, duration:0.07, ease:"power2.in"}, 5.330);', "cg-5-to"),
    ('tl.set("#cg-5", {opacity:0, visibility:"hidden"}, 5.780);',
     'tl.set("#cg-5", {opacity:0, visibility:"hidden"}, 5.410);', "cg-5-hide"),
    # Delay cg-14 until AFTER B5->Live curtain finishes opening (12.66s)!
    ('tl.set("#cg-14", {opacity:0, visibility:"visible"}, 12.280);',
     'tl.set("#cg-14", {opacity:0, visibility:"visible"}, 12.620);', "cg-14-set"),
    ('tl.fromTo("#cg-14", {opacity:0, y:16, scale:0.94}, {opacity:1, y:0, scale:1, duration:0.12, ease:"power3.out"}, 12.280);',
     'tl.fromTo("#cg-14", {opacity:0, y:16, scale:0.94}, {opacity:1, y:0, scale:1, duration:0.10, ease:"power3.out"}, 12.620);', "cg-14-in"),
    # Hide cg-31 cleanly before 3-blade shutter at 26.64s!
    ('tl.to("#cg-31", {opacity:0, y:-10, duration:0.07, ease:"power2.in"}, 26.690);',
     'tl.to("#cg-31", {opacity:0, y:-10, duration:0.07, ease:"power2.in"}, 26.540);', "cg-31-to"),
    ('tl.set("#cg-31", {opacity:0, visibility:"hidden"}, 26.760);',
     'tl.set("#cg-31", {opacity:0, visibility:"hidden"}, 26.620);', "cg-31-hide"),
    # Delay cg-33 until AFTER B10B monitor split settles (28.21s)!
    ('tl.set("#cg-33", {opacity:0, visibility:"visible"}, 27.880);',
     'tl.set("#cg-33", {opacity:0, visibility:"visible"}, 28.180);', "cg-33-set"),
    ('tl.fromTo("#cg-33", {opacity:0, y:16, scale:0.94}, {opacity:1, y:0, scale:1, duration:0.12, ease:"power3.out"}, 27.880);',
     'tl.fromTo("#cg-33", {opacity:0, y:16, scale:0.94}, {opacity:1, y:0, scale:1, duration:0.10, ease:"power3.out"}, 28.180);', "cg-33-in"),
    # Suppress tiny 0.25s cg-50 inside B11->B13 slide (42.80-43.16s) + delay cg-51 to 43.16s!
    ('tl.set("#cg-50", {opacity:0, visibility:"visible"}, 42.790);',
     'tl.set("#cg-50", {opacity:0, visibility:"hidden"}, 42.790);', "cg-50-set"),
    ('tl.fromTo("#cg-50", {opacity:0, y:16, scale:0.94}, {opacity:1, y:0, scale:1, duration:0.12, ease:"power3.out"}, 42.790);',
     '/* cg-50 suppressed during slide */', "cg-50-in"),
    ('tl.to("#cg-50", {opacity:0, y:-10, duration:0.07, ease:"power2.in"}, 42.970);',
     '', "cg-50-to"),
    ('tl.set("#cg-51", {opacity:0, visibility:"visible"}, 43.060);',
     'tl.set("#cg-51", {opacity:0, visibility:"visible"}, 43.160);', "cg-51-set"),
    ('tl.fromTo("#cg-51", {opacity:0, y:16, scale:0.94}, {opacity:1, y:0, scale:1, duration:0.12, ease:"power3.out"}, 43.060);',
     'tl.fromTo("#cg-51", {opacity:0, y:16, scale:0.94}, {opacity:1, y:0, scale:1, duration:0.10, ease:"power3.out"}, 43.160);', "cg-51-in"),
    # Suppress tiny 0.35s cg-69 inside B16 slide (59.274-59.634s) + nudge cg-70 to 59.64s!
    ('tl.set("#cg-69", {opacity:0, visibility:"visible"}, 59.225);',
     'tl.set("#cg-69", {opacity:0, visibility:"hidden"}, 59.225);', "cg-69-set"),
    ('tl.fromTo("#cg-69", {opacity:0, y:16, scale:0.94}, {opacity:1, y:0, scale:1, duration:0.12, ease:"power3.out"}, 59.225);',
     '/* cg-69 suppressed during slide */', "cg-69-in"),
    ('tl.to("#cg-69", {opacity:0, y:-10, duration:0.07, ease:"power2.in"}, 59.514);',
     '', "cg-69-to"),
    ('tl.set("#cg-70", {opacity:0, visibility:"visible"}, 59.604);',
     'tl.set("#cg-70", {opacity:0, visibility:"visible"}, 59.640);', "cg-70-set"),
    ('tl.fromTo("#cg-70", {opacity:0, y:16, scale:0.94}, {opacity:1, y:0, scale:1, duration:0.12, ease:"power3.out"}, 59.604);',
     'tl.fromTo("#cg-70", {opacity:0, y:16, scale:0.94}, {opacity:1, y:0, scale:1, duration:0.10, ease:"power3.out"}, 59.640);', "cg-70-in"),
    # Hide cg-72 cleanly before B17 factory opens at 62.50s!
    ('tl.to("#cg-72", {opacity:0, y:-10, duration:0.07, ease:"power2.in"}, 62.587);',
     'tl.to("#cg-72", {opacity:0, y:-10, duration:0.07, ease:"power2.in"}, 62.400);', "cg-72-to"),
    ('tl.set("#cg-72", {opacity:0, visibility:"hidden"}, 62.657);',
     'tl.set("#cg-72", {opacity:0, visibility:"hidden"}, 62.470);', "cg-72-hide"),
    # Suppress tiny 0.38s cg-77 inside B17->Live curtain (67.10-67.50s)!
    ('tl.set("#cg-77", {opacity:0, visibility:"visible"}, 67.137);',
     'tl.set("#cg-77", {opacity:0, visibility:"hidden"}, 67.137);', "cg-77-set"),
    ('tl.fromTo("#cg-77", {opacity:0, y:16, scale:0.94}, {opacity:1, y:0, scale:1, duration:0.12, ease:"power3.out"}, 67.137);',
     '/* cg-77 suppressed during curtain */', "cg-77-in"),
    ('tl.to("#cg-77", {opacity:0, y:-10, duration:0.07, ease:"power2.in"}, 67.447);',
     '', "cg-77-to"),
]
for old_c, new_c, lbl in caption_fixes:
    html = must_replace(html, old_c, new_c, lbl)

with open(INDEX, "w", encoding="utf-8") as f:
    f.write(html)
print(f"WROTE V11.4 ANIME MASTER {INDEX} ({len(html):,} bytes!)")
