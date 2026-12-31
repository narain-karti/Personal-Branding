"""
Generate updated V5 (index.html) in reel_04_project:
- Cuts BOTH repeated phrase (63.35-64.25s raw) AND "next time" gap (55.10-55.4667s post-CUT1, 11 frames @ 30fps)
- Uses speaker_v5.mp4 + mix_v5_with_bgm.wav (I=-13.3 LUFS, tense "scared of" BGM dim, energetic CTA swell!)
- NEW Beat 3 (3.45-5.44s): Two Friends Talking — speech soundwaves + chat bubble + sneaker flying mind-to-mind!
- UPGRADED Beat 12 (37.80-42.80s): 3-phase cinematic camera pan, radial starburst rays, diamond confetti burst,
  rotating Pixel beacon, swinging-leg walk, top-layer DATA crate, open-sky cash fountain, toothy grins!
- UPGRADED Beat 17 (62.73-67.23s): pull-back camera from Meta Brain -> 4 churning sawtooth factories,
  spinning roof gears, 3-puff slate smoke, lit double windows, output LEDs, exact cubic Bezier S-pipes,
  brain shockwave + synapse crackles, monocled top-hat Landlord + live equalizer bars!
- ALL 6 polish fixes + STRICT reveal-after-spoken Digital Behavior (23.80-25.15s)!
"""
import json, os, re, html, math

PROJ = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project"
TRANSCRIPT = r"C:\Users\pnara\.gemini\antigravity\brain\3cbde32c-025e-4508-b6f7-fa136035378d\scratch\transcript.json"
FACE_TRACK = r"C:\Users\pnara\.gemini\antigravity\brain\3cbde32c-025e-4508-b6f7-fa136035378d\scratch\face_track.json"

CUT1_S, CUT1_E = 63.35, 64.25
C1 = CUT1_E - CUT1_S
CUT2_S, CUT2_E = 55.10, 55.4667
D2 = CUT2_E - CUT2_S
SPEAKER_DUR = 77.9333
DUR = 80.1333

def map_t(t):
    # Raw -> post-CUT1 -> post-CUT2
    if CUT1_S <= t <= CUT1_E:
        return None
    if t > CUT1_E:
        t -= C1
    if CUT2_S <= t <= CUT2_E:
        return None
    if t > CUT2_E:
        t -= D2
    return t

def p2(t_post1):
    # Shift post-CUT1 constant timestamps after CUT2
    return round(t_post1 - D2 if t_post1 > CUT2_E else t_post1, 3)

raw_tr = json.load(open(TRANSCRIPT, encoding="utf-8"))
words = []
for w in raw_tr["words"]:
    s0, e0 = w["start"], w["end"]
    ms, me = map_t(s0), map_t(e0)
    if ms is None and me is None:
        continue
    if ms is None:
        ms = CUT1_S if s0 < CUT1_E + 0.2 else CUT2_S
    if me is None:
        me = ms + 0.12
    txt = w["word"].strip()
    if txt:
        words.append({"text": txt, "start": round(max(0.0, ms), 3), "end": round(min(SPEAKER_DUR - 0.04, max(ms + 0.08, me)), 3)})

groups, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    nxt = words[i+1] if i+1 < len(words) else None
    gap = (nxt["start"] - w["end"]) if nxt else 999
    if len(cur) >= 3 or (len(cur) >= 2 and (gap >= 0.25 or w["text"].endswith((".", ",", "?", "!")))):
        if len(cur) == 1 and gap < 0.25 and nxt:
            continue
        groups.append(cur)
        cur = []
if cur:
    groups.append(cur)

ACCENT_WORDS = {
    "instagram", "advertisement", "advertisements", "listening", "listen", "listens",
    "predict", "predicted", "digital", "behavior", "behavior.", "shoes", "cart",
    "wish", "list", "sell", "data", "meta's", "algorithm", "signals", "coincidence.",
    "scared", "interested", "buy.", "product", "interesting.", "store", "applications."
}

HIDE_RANGES = [
    (0.00, 2.15),              # Hook
    (8.92, 12.22),             # Mic Off spotlight
    (12.28, 14.62),            # Concentric flip switch (flips @ 13.95s)
    (20.88, 25.15),            # Digital Behavior orbit (STRICT reveal @ 23.80s after spoken!)
    (26.82, 27.85),            # Alpha sneaker cutout
    (33.00, 37.80),            # Branching stem
    (37.80, 42.80),            # ★ UPGRADED Data & Ads: The Deal
    (46.50, 53.95),            # Dark Climax Neural Net + 3 AI workers + 94% match
    (p2(63.10), p2(67.60)),    # ★ UPGRADED 4 Factories -> Meta HQ (covers CUT1!)
    (p2(77.25), DUR),          # 3D CTA End Card (starts AFTER "...interested to buy." ends!)
]
SPLIT_RANGES = [(3.45, 8.92), (27.85, 33.00), (42.80, 46.50), (p2(60.15), p2(63.10))]
BADGE_RANGES = [(14.68, 20.60), (p2(55.50), p2(60.15)), (p2(70.20), p2(77.10))]

def in_any(t, ranges):
    return any(a <= t <= b for a, b in ranges)

cap_html, cap_js = [], []
for gi, grp in enumerate(groups):
    gs = max(0.15 if gi == 0 else grp[0]["start"], grp[0]["start"] - 0.02)
    ge = grp[-1]["end"] + 0.10
    if gi + 1 < len(groups):
        ge = min(ge, groups[gi+1][0]["start"] - 0.02)
    mid = (gs + ge) / 2
    if in_any(mid, HIDE_RANGES) or ge <= gs + 0.08:
        continue
    for ha, hb in HIDE_RANGES:
        if gs < hb and ge > ha:
            if mid >= hb:
                gs = max(gs, hb + 0.03)
            elif mid <= ha:
                ge = min(ge, ha - 0.03)
    if ge <= gs + 0.08:
        continue
    is_split = in_any(mid, SPLIT_RANGES)
    has_badge = in_any(mid, BADGE_RANGES)
    top_px = 780 if is_split else (1218 if has_badge else 1140)
    cls_extra = " cap-split" if is_split else ""
    if len(grp) == 1:
        w = grp[0]
        c = re.sub(r"[^a-z']", "", w["text"].lower())
        ac = " cw-acc" if (w["text"].lower() in ACCENT_WORDS or c in ACCENT_WORDS) else ""
        inner = f'<div class="cap-row-main"><span class="cw cw-big{ac}" id="w-{gi}-0">{html.escape(w["text"])}</span></div>'
    else:
        w0, rest = grp[0], grp[1:]
        top_s = f'<span class="cw cw-sm" id="w-{gi}-0">{html.escape(w0["text"])}</span>'
        bots = []
        for bi, w in enumerate(rest):
            c = re.sub(r"[^a-z']", "", w["text"].lower())
            ac = " cw-acc" if (w["text"].lower() in ACCENT_WORDS or c in ACCENT_WORDS) else ""
            bots.append(f'<span class="cw cw-big{ac}" id="w-{gi}-{bi+1}">{html.escape(w["text"])}</span>')
        inner = f'<div class="cap-row-sub">{top_s}</div><div class="cap-row-main">{" ".join(bots)}</div>'
    cap_html.append(f'<div class="cap-group{cls_extra}" id="cg-{gi}" style="top:{top_px}px" data-layout-allow-overlap>{inner}</div>')
    cap_js.append(f'tl.set("#cg-{gi}", {{opacity:0, visibility:"visible"}}, {gs:.3f});')
    fade_at = max(gs + 0.10, ge - 0.08)
    cap_js.append(f'tl.fromTo("#cg-{gi}", {{opacity:0, y:12, scale:0.95}}, {{opacity:1, y:0, scale:1, duration:0.12, ease:"power3.out"}}, {gs:.3f});')
    cap_js.append(f'tl.to("#cg-{gi}", {{opacity:0, y:-10, duration:0.08, ease:"power2.in"}}, {fade_at:.3f});')
    for wi, w in enumerate(grp):
        wt = max(gs, min(ge - 0.06, w["start"]))
        cap_js.append(f'tl.fromTo("#w-{gi}-{wi}", {{opacity:0.85, scale:0.98}}, {{opacity:1, scale:1.06, duration:0.07, ease:"power2.out"}}, {wt:.3f});')
        cap_js.append(f'tl.to("#w-{gi}-{wi}", {{scale:1.0, duration:0.09, ease:"power2.out"}}, {wt+0.08:.3f});')
    cap_js.append(f'tl.set("#cg-{gi}", {{opacity:0, visibility:"hidden"}}, {ge:.3f});')

# Face-track camera rig (FIX: bulb pan x reduced ~33% so right cheek stays comfortably clear!)
ft = json.load(open(FACE_TRACK))
cam_pts, last_t = [], -1
for s in ft["samples"]:
    mt = map_t(s["t"])
    if mt is None or mt - last_t < 0.60 or mt > SPEAKER_DUR - 0.5:
        continue
    if in_any(mt, [(2.0, 5.55), (20.8, 25.3), (26.7, 54.1), (p2(60.0), p2(67.7)), (p2(70.0), DUR)]):
        continue
    dx = max(-24, min(24, round((0.50 - s["cx"]) * 1080 * 0.24, 1)))
    dy = max(-14, min(14, round((0.35 - s["cy"]) * 1920 * 0.16, 1)))
    cam_pts.append((round(mt, 2), dx, dy))
    last_t = mt

cam_js = [
    # Unified transformOrigin:"50% 0%" across 0.00-8.92s so push-down into split screen has ZERO jump!
    'tl.set("#cam-rig", {scale:1.13, x:0, y:-158, transformOrigin:"50% 0%"}, 0);',
    'tl.to("#cam-rig", {scale:1.16, y:-183, duration:2.10, ease:"power1.inOut"}, 0.05);',
    # ★ POLISH FIX: Gentler pan x (28px vs 42px) so right cheek stays well clear of frame edge! ★
    'tl.to("#cam-rig", {scale:1.11, x:28, y:-121, duration:0.28, ease:"power3.out"}, 2.18);',
    'tl.to("#cam-rig", {scale:1.11, x:24, y:-119, duration:0.75, ease:"sine.inOut"}, 2.46);',
    'tl.to("#cam-rig", {scale:1.13, x:0, y:-158, duration:0.20, ease:"power2.out"}, 3.23);',
    # ★ Smooth push-down into bottom split pane while Friends panel drops from top — face DEAD-CENTER (x:541px, eyes:1333px)! ★
    'tl.to("#cam-rig", {scale:1.10, x:-40, y:695, duration:0.42, ease:"expo.out"}, 3.45);',
    'tl.to("#cam-rig", {scale:1.11, x:-18, y:685, duration:4.90, ease:"none"}, 3.88);',
    'tl.set("#cam-rig", {scale:1.13, x:0, y:-48, transformOrigin:"50% 44%"}, 14.62);',
]
for t, dx, dy in cam_pts:
    if 14.7 <= t <= 20.4:
        cam_js.append(f'tl.to("#cam-rig", {{x:{dx}, y:{dy-48:.1f}, duration:0.55, ease:"sine.inOut"}}, {t:.2f});')
cam_js += [
    'tl.set("#cam-rig", {scale:1.15, x:0, y:-50, transformOrigin:"50% 44%"}, 25.15);',
    'tl.set("#cam-rig", {scale:1.00, x:0, y:720, transformOrigin:"50% 20%"}, 27.85);',
    'tl.to("#cam-rig", {scale:1.02, y:710, duration:5.10, ease:"none"}, 27.85);',
    'tl.set("#cam-rig", {scale:1.00, x:0, y:720, transformOrigin:"50% 20%"}, 42.80);',
    'tl.to("#cam-rig", {scale:1.02, y:710, duration:3.65, ease:"none"}, 42.80);',
    'tl.set("#cam-rig", {scale:1.12, x:0, y:-46, transformOrigin:"50% 44%"}, 53.95);',
    # Clean punch-in hides the cut at 55.10s seamlessly!
    'tl.set("#cam-rig", {scale:1.18, y:-56, transformOrigin:"50% 44%"}, 55.10);',
    'tl.set("#cam-rig", {scale:1.00, x:0, y:720, transformOrigin:"50% 20%"}, ' + f'{p2(60.15):.3f});',
    'tl.to("#cam-rig", {scale:1.02, y:710, duration:2.90, ease:"none"}, ' + f'{p2(60.15):.3f});',
    'tl.set("#cam-rig", {scale:1.12, x:0, y:-46, transformOrigin:"50% 44%"}, ' + f'{p2(67.60):.3f});',
    'tl.to("#cam-rig", {scale:1.18, y:-56, duration:0.26, ease:"power3.out"}, ' + f'{p2(70.50):.3f});',
    'tl.to("#cam-rig", {scale:1.21, y:-62, duration:6.20, ease:"power1.in"}, ' + f'{p2(70.90):.3f});',
]

# ★ BEAT 3: Mind-to-Mind Sneaker Flight Curve (cubic Bezier from Friend A's head -> Friend B's head!) ★
def cbez(p0, p1, p2p, p3, steps=10):
    pts = []
    for k in range(steps + 1):
        t = k / steps
        mt = 1 - t
        x = mt**3 * p0[0] + 3*mt**2*t * p1[0] + 3*mt*t**2 * p2p[0] + t**3 * p3[0]
        y = mt**3 * p0[1] + 3*mt**2*t * p1[1] + 3*mt*t**2 * p2p[1] + t**3 * p3[1]
        pts.append((round(x, 1), round(y, 1)))
    return pts

shoe_arc = cbez((265, 160), (420, 22), (660, 22), (815, 160), steps=10)
b3_arc_js = [f'tl.set("#b3-shoe", {{x:{shoe_arc[0][0]}, y:{shoe_arc[0][1]}, scale:0.82, opacity:0}}, 3.85);',
             'tl.to("#b3-shoe", {opacity:1, scale:1.06, duration:0.16}, 3.85);']
seg_b3 = 0.72 / (len(shoe_arc) - 1)
for si in range(1, len(shoe_arc)):
    b3_arc_js.append(f'tl.to("#b3-shoe", {{x:{shoe_arc[si][0]}, y:{shoe_arc[si][1]}, rotation:{-8 + si*1.6:.1f}, duration:{seg_b3:.3f}, ease:"none"}}, {3.85 + (si-1)*seg_b3:.3f});')
b3_arc_js.append('tl.to("#b3-shoe", {scale:0.94, duration:0.18, ease:"back.out(1.6)"}, 4.60);')

# ★ BEAT 5: Symmetrical Waveform behind Mic Tile ★
wave_bars_svg, wave_js = [], []
for wi in range(13):
    bx = 160 + wi * 62
    bh = 44 + (wi % 3) * 34
    by = 760 - bh / 2
    wave_bars_svg.append(f'<rect id="mw-{wi}" x="{bx}" y="{by:.1f}" width="18" height="{bh}" rx="9" fill="#2563EB" opacity="0.26"/>')
    wave_js.append(f'tl.to("#mw-{wi}", {{attr:{{y:{by-34:.1f}, height:{bh+68}}}, opacity:0.52, duration:0.20, yoyo:true, repeat:5, ease:"sine.inOut"}}, {8.95 + (wi%4)*0.07:.2f});')
    wave_js.append(f'tl.to("#mw-{wi}", {{attr:{{y:756, height:8}}, fill:"#E04A2F", opacity:0.32, duration:0.22, ease:"power3.out"}}, 10.88);')

# ★ BEAT 8: TRUE Curved Ellipse Orbit (dot orbits during teaser, STRICT Digital Behavior reveal @ 23.80s!) ★
sat_js = []
n_orb = 24
orb_t0, orb_t1 = 21.00, 25.05
for oi in range(n_orb + 1):
    frac = oi / n_orb
    ang = math.pi + frac * (math.pi * 1.85)
    ox = round(540 + 390 * math.cos(ang), 1)
    oy = round(960 + 250 * math.sin(ang), 1)
    ot = orb_t0 + frac * (orb_t1 - orb_t0)
    if oi == 0:
        sat_js.append(f'tl.set("#b8-sat", {{attr:{{cx:{ox}, cy:{oy}}}, opacity:0}}, {ot:.3f});')
        sat_js.append(f'tl.to("#b8-sat", {{opacity:1, duration:0.15}}, {ot:.3f});')
    else:
        sat_js.append(f'tl.to("#b8-sat", {{attr:{{cx:{ox}, cy:{oy}}}, duration:{(orb_t1-orb_t0)/n_orb:.3f}, ease:"none"}}, {ot:.3f});')

# ★ BEAT 12: ULTRA-DETAILED OPEN-SKY CASH FOUNTAIN + RADIAL STARBURST RAYS + DIAMOND CONFETTI ★
cash_targets = [
    (-165, -245, -22, False), (-110, -345,  14, True), ( -45, -280, -14, False),
    (   0, -385,   8, True),  (  55, -295,  18, False),( 115, -340, -16, True),
    ( 165, -235,  24, False), ( -85, -165, -12, True), (  85, -175,  16, True),
    (   0, -195,  -6, False),
]
bill_svg, bill_js = [], []
for i, (tx, ty, rot, is_coin) in enumerate(cash_targets):
    if is_coin:
        bill_svg.append(
            f'<g id="cash-{i}" opacity="0"><circle cx="540" cy="830" r="22" fill="#F3B23A" stroke="#182032" stroke-width="3.5"/>'
            f'<text x="540" y="839" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="25" fill="#182032">$</text></g>'
        )
    else:
        bill_svg.append(
            f'<g id="cash-{i}" opacity="0"><rect x="504" y="810" width="72" height="40" rx="6" fill="#059669" stroke="#182032" stroke-width="3.5"/>'
            f'<circle cx="540" cy="830" r="10" fill="#ECFDF5" stroke="#182032" stroke-width="2"/>'
            f'<text x="540" y="836" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="16" fill="#182032">$</text></g>'
        )
    delay = 40.82 + i * 0.026
    bill_js.append(f'tl.fromTo("#cash-{i}", {{opacity:0, x:0, y:0, scale:0.45, rotation:0}}, {{opacity:1, x:{tx}, y:{ty}, scale:1.05, rotation:{rot}, duration:0.48, ease:"power3.out"}}, {delay:.3f});')
    bill_js.append(f'tl.to("#cash-{i}", {{y:{ty-26}, rotation:{rot+(12 if i%2==0 else -12)}, duration:1.30, ease:"sine.inOut"}}, {delay+0.48:.3f});')

# Radial starburst rays + diamond confetti centered at open sky (540, 620)
burst_svg, burst_js = [], []
for bi in range(10):
    ang = (bi / 10.0) * math.pi * 2
    x1, y1 = round(540 + 42 * math.cos(ang), 1), round(620 + 42 * math.sin(ang), 1)
    x2, y2 = round(540 + 185 * math.cos(ang), 1), round(620 + 185 * math.sin(ang), 1)
    col = "#F3B23A" if bi % 2 == 0 else "#2563EB"
    burst_svg.append(f'<line id="brs-{bi}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity="0"/>')
    burst_js.append(f'tl.fromTo("#brs-{bi}", {{opacity:0, attr:{{x2:{x1}, y2:{y1}}}}}, {{opacity:0.65, attr:{{x2:{x2}, y2:{y2}}}, duration:0.32, ease:"power3.out"}}, 40.82);')
    burst_js.append(f'tl.to("#brs-{bi}", {{opacity:0, duration:0.40}}, 41.22);')

# ★ BEAT 14: NEURAL NET (shifted UP y:355..625) + alpha sneaker + live % counter ★
nn_layers = [[(180, 385 + i * 74) for i in range(4)], [(540, 355 + i * 66) for i in range(5)], [(900, 385 + i * 74) for i in range(4)]]
nn_lines_svg, nn_halos_svg, nn_nodes_svg, nn_pulses_svg, nn_js = [], [], [], [], []
li, pi_n = 0, 0
for a_i, (ax, ay) in enumerate(nn_layers[0]):
    for b_i, (bx, by) in enumerate(nn_layers[1]):
        nn_lines_svg.append(f'<line id="nl-{li}" x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" stroke="#60A5FA" stroke-width="2.5" opacity="0.24"/>')
        if (a_i + b_i) % 2 == 0:
            t0 = 46.70 + (li % 6) * 0.14
            nn_js.append(f'tl.to("#nl-{li}", {{opacity:0.95, stroke:"#F3B23A", strokeWidth:4, duration:0.16}}, {t0:.2f});')
            nn_js.append(f'tl.to("#nl-{li}", {{opacity:0.30, stroke:"#60A5FA", strokeWidth:2.5, duration:0.32}}, {t0+0.18:.2f});')
            if pi_n < 8:
                nn_pulses_svg.append(f'<circle id="np-{pi_n}" cx="{ax}" cy="{ay}" r="7" fill="#FDE047" opacity="0"/>')
                nn_js.append(f'tl.fromTo("#np-{pi_n}", {{attr:{{cx:{ax}, cy:{ay}}}, opacity:0}}, {{attr:{{cx:{bx}, cy:{by}}}, opacity:1, duration:0.30, ease:"power1.inOut", repeat:1, repeatDelay:1.1}}, {t0:.2f});')
                nn_js.append(f'tl.to("#np-{pi_n}", {{opacity:0, duration:0.12}}, {t0+1.74:.2f});')
                pi_n += 1
        li += 1
for b_i, (bx, by) in enumerate(nn_layers[1]):
    for c_i, (cx, cy) in enumerate(nn_layers[2]):
        nn_lines_svg.append(f'<line id="nl-{li}" x1="{bx}" y1="{by}" x2="{cx}" y2="{cy}" stroke="#60A5FA" stroke-width="2.5" opacity="0.24"/>')
        if (b_i + c_i) % 2 == 0:
            t0 = 47.60 + (li % 6) * 0.12
            nn_js.append(f'tl.to("#nl-{li}", {{opacity:0.95, stroke:"#F3B23A", strokeWidth:4, duration:0.16}}, {t0:.2f});')
            nn_js.append(f'tl.to("#nl-{li}", {{opacity:0.30, stroke:"#60A5FA", strokeWidth:2.5, duration:0.32}}, {t0+0.18:.2f});')
            if pi_n < 16:
                nn_pulses_svg.append(f'<circle id="np-{pi_n}" cx="{bx}" cy="{by}" r="7" fill="#FDE047" opacity="0"/>')
                nn_js.append(f'tl.fromTo("#np-{pi_n}", {{attr:{{cx:{bx}, cy:{by}}}, opacity:0}}, {{attr:{{cx:{cx}, cy:{cy}}}, opacity:1, duration:0.30, ease:"power1.inOut", repeat:1, repeatDelay:1.1}}, {t0:.2f});')
                nn_js.append(f'tl.to("#np-{pi_n}", {{opacity:0, duration:0.12}}, {t0+1.74:.2f});')
                pi_n += 1
        li += 1
ni = 0
for layer_i, layer in enumerate(nn_layers):
    for x, y in layer:
        col = "#F3B23A" if layer_i == 2 else "#3B82F6"
        nn_halos_svg.append(f'<circle id="nh-{ni}" cx="{x}" cy="{y}" r="22" fill="{col}" opacity="0"/>')
        nn_nodes_svg.append(f'<circle id="nd-{ni}" cx="{x}" cy="{y}" r="16" fill="#0F172A" stroke="{col}" stroke-width="4"/>')
        t0 = 46.65 + layer_i * 0.50 + (ni % 4) * 0.08
        nn_js.append(f'tl.to("#nd-{ni}", {{attr:{{r:21}}, fill:"{col}", duration:0.20, ease:"back.out(1.6)"}}, {t0:.2f});')
        nn_js.append(f'tl.to("#nh-{ni}", {{attr:{{r:38}}, opacity:0.28, duration:0.26}}, {t0:.2f});')
        nn_js.append(f'tl.to("#nh-{ni}", {{attr:{{r:28}}, opacity:0.12, duration:0.55, yoyo:true, repeat:3}}, {t0+0.28:.2f});')
        ni += 1

# ★ BEAT 17: EXACT CUBIC BÉZIER S-PIPES (shifted cleanly by -D2 after CUT2!) ★
pipe_defs = [
    ("#2563EB", "CART",   ((283, 625), (395, 625), (355, 865), (428, 865))),
    ("#059669", "SEARCH", ((797, 625), (685, 625), (725, 865), (652, 865))),
    ("#2563EB", "SITES",  ((283, 1285), (395, 1285), (355, 1055), (428, 1055))),
    ("#0F172A", "APPS",   ((797, 1285), (685, 1285), (725, 1055), (652, 1055))),
]
pipe_paths_svg, pkt_svg, pkt_js = [], [], []
for pi, (col, lbl, (p0, p1, p2p, p3)) in enumerate(pipe_defs):
    d_str = f"M {p0[0]} {p0[1]} C {p1[0]} {p1[1]}, {p2p[0]} {p2p[1]}, {p3[0]} {p3[1]}"
    pipe_paths_svg.append(f'<path d="{d_str}" fill="none" stroke="rgba(15,23,42,0.10)" stroke-width="20" stroke-linecap="round"/>')
    pipe_paths_svg.append(f'<path d="{d_str}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" opacity="0.88"/>')
    samples = cbez(p0, p1, p2p, p3, steps=8)
    bw = 86 if len(lbl) > 4 else 68
    for k in range(3):
        pid = f"pk-{pi}-{k}"
        pkt_svg.append(
            f'<g id="{pid}" opacity="0"><rect x="-{bw//2}" y="-19" width="{bw}" height="38" rx="10" fill="{col}" stroke="#FFFFFF" stroke-width="2.5"/>'
            f'<text x="0" y="6" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="14" fill="#FFFFFF">{lbl}</text></g>'
        )
        ts = p2(63.35) + pi * 0.16 + k * 1.05
        dur_tot = 1.05
        seg = dur_tot / (len(samples) - 1)
        pkt_js.append(f'tl.set("#{pid}", {{x:{samples[0][0]}, y:{samples[0][1]}, opacity:0, scale:0.8}}, {ts:.3f});')
        pkt_js.append(f'tl.to("#{pid}", {{opacity:1, scale:1, duration:0.12}}, {ts:.3f});')
        for si in range(1, len(samples)):
            pkt_js.append(f'tl.to("#{pid}", {{x:{samples[si][0]}, y:{samples[si][1]}, duration:{seg:.3f}, ease:"none"}}, {ts+(si-1)*seg:.3f});')
        pkt_js.append(f'tl.to("#{pid}", {{opacity:0, scale:0.6, duration:0.16}}, {ts+dur_tot-0.16:.3f});')

# Brain impact shockwave rays on Beat 17 climax!
br_rays_svg, br_rays_js = [], []
for ri in range(8):
    ang = (ri / 8.0) * math.pi * 2
    x1, y1 = round(540 + 62 * math.cos(ang), 1), round(770 + 62 * math.sin(ang), 1)
    x2, y2 = round(540 + 148 * math.cos(ang), 1), round(770 + 148 * math.sin(ang), 1)
    br_rays_svg.append(f'<line id="bray-{ri}" x1="{x1}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="#F3B23A" stroke-width="5" stroke-linecap="round" opacity="0"/>')
    br_rays_js.append(f'tl.fromTo("#bray-{ri}", {{opacity:0, attr:{{x2:{x1}, y2:{y1}}}}}, {{opacity:0.9, attr:{{x2:{x2}, y2:{y2}}}, duration:0.28, ease:"power3.out"}}, {p2(66.35):.3f});')
    br_rays_js.append(f'tl.to("#bray-{ri}", {{opacity:0, duration:0.35}}, {p2(66.66):.3f});')

pct_js = [f'tl.set("#ai-pct", {{textContent:"{pv}% MATCH"}}, {pt:.2f});' for pv, pt in [(0,49.70),(18,50.10),(39,50.55),(62,51.00),(81,51.45),(94,51.90)]]

page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>narain_karti — Reel 05 Updated (Friend-Talk Hook + Detailed Story Scenes)</title>
<script src="assets/js/gsap.min.js"></script>
<style>
  @font-face {{ font-family: 'Geist'; src: url('assets/fonts/Geist.ttf') format('truetype'); font-weight: 100 900; }}
  @font-face {{ font-family: 'GeistMono'; src: url('assets/fonts/GeistMono.ttf') format('truetype'); font-weight: 100 900; }}
  @font-face {{ font-family: 'InstrumentSerif'; src: url('assets/fonts/InstrumentSerif.ttf') format('truetype'); font-weight: 400; font-style: italic; }}
  @font-face {{ font-family: 'Archivo'; src: url('assets/fonts/Archivo.ttf') format('truetype'); font-weight: 100 900; }}
  @font-face {{ font-family: 'Inter'; src: url('assets/fonts/Inter.ttf') format('truetype'); font-weight: 100 900; }}

  :root {{
    --paper: #F6F7FA; --ink: #182032; --muted: #64748B; --blue: #2563EB;
    --blue-soft: #EFF6FF; --coral: #E04A2F; --gold: #F3B23A; --green: #059669;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 100%; height: 100%; overflow: hidden; background: #0B0F19; font-family: 'Geist', 'Inter', sans-serif; color: var(--ink); }}
  #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #0B0F19; perspective: 1400px; }}
  #cam-rig {{ position: absolute; inset: 0; width: 100%; height: 100%; z-index: 2; overflow: hidden; will-change: transform; }}
  #bot-dark {{
    position: absolute; left: 0; right: 0; bottom: 0; height: 740px;
    background: linear-gradient(to top, rgba(6,9,18,0.88) 0%, rgba(6,9,18,0.58) 42%, rgba(6,9,18,0.18) 76%, rgba(6,9,18,0) 100%);
    z-index: 10; pointer-events: none;
  }}
  .paper-bg {{
    position: absolute; inset: 0; width: 1080px; height: 1920px;
    background: radial-gradient(circle at 50% 42%, rgba(37,99,235,0.09) 0%, rgba(246,247,250,0) 58%), radial-gradient(rgba(15,23,42,0.09) 1.5px, transparent 1.5px), var(--paper);
    background-size: 100% 100%, 34px 34px, 100% 100%;
    z-index: 20; overflow: hidden; pointer-events: none; perspective: 1400px; transform-style: preserve-3d;
  }}
  .dark-climax {{
    position: absolute; inset: 0; width: 1080px; height: 1920px;
    background: radial-gradient(circle at 50% 34%, #1E3363 0%, #0E172E 68%, #070C1A 100%);
    z-index: 22; overflow: hidden; pointer-events: none; perspective: 1400px;
  }}
  .split-light {{
    position: absolute; left: 0; top: 0; width: 1080px; height: 830px;
    background: radial-gradient(circle at 50% 48%, rgba(37,99,235,0.10) 0%, rgba(246,247,250,0) 64%), radial-gradient(rgba(15,23,42,0.09) 1.5px, transparent 1.5px), var(--paper);
    background-size: 100% 100%, 30px 30px, 100% 100%;
    border-bottom: 4px solid var(--blue); box-shadow: 0 18px 48px rgba(0,0,0,0.34);
    z-index: 18; overflow: hidden; pointer-events: none; perspective: 1200px;
  }}
  .mg-cam {{ position: absolute; inset: 0; width: 1080px; height: 1920px; will-change: transform; transform-style: preserve-3d; }}
  .ring {{ position: absolute; left: 50%; top: 50%; border-radius: 50%; border: 1.5px solid rgba(37,99,235,0.16); pointer-events: none; }}
  .ui-card {{
    position: absolute; background: #FFFFFF; border: 1.5px solid rgba(15,23,42,0.09); border-radius: 28px;
    box-shadow: 0 24px 60px rgba(15,23,42,0.11), 0 4px 14px rgba(15,23,42,0.05);
  }}
  .icon-bare {{ position: absolute; border-radius: 44px; overflow: hidden; box-shadow: 0 26px 56px rgba(15,23,42,0.16); }}
  .icon-bare img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
  .pill {{
    display: inline-flex; align-items: center; gap: 10px; padding: 13px 28px; border-radius: 99px;
    font-size: 29px; font-weight: 800; letter-spacing: -0.01em;
    background: #FFFFFF; color: var(--ink); border: 2px solid rgba(24,32,50,0.10);
    box-shadow: 0 14px 32px rgba(15,23,42,0.10);
  }}
  .pill.blue {{ background: var(--blue); color: #FFFFFF; border-color: var(--blue); box-shadow: 0 16px 38px rgba(37,99,235,0.34); }}
  .pill.soft-blue {{ background: var(--blue-soft); color: var(--blue); border-color: rgba(37,99,235,0.28); }}
  .pill.coral {{ background: #FFF1F2; color: var(--coral); border-color: rgba(224,74,47,0.30); }}
  .pill.green {{ background: #ECFDF5; color: var(--green); border-color: rgba(5,150,105,0.32); }}
  .hud-sep {{ display: inline-block; width: 2.5px; height: 28px; background: #CBD5E1; border-radius: 2px; }}

  .phone-light {{
    position: absolute; left: 50%; margin-left: -146px; top: 190px;
    width: 292px; height: 590px; border-radius: 36px; background: #0F172A; padding: 7px;
    box-shadow: 0 28px 66px rgba(15,23,42,0.24); transform-style: preserve-3d;
  }}
  .phone-light video {{ width: 100%; height: 100%; border-radius: 29px; object-fit: cover; display: block; }}
  .browser-light {{
    position: absolute; left: 68px; top: 266px; width: 944px; height: 486px;
    border-radius: 24px; background: #FFFFFF; border: 1.5px solid rgba(15,23,42,0.10);
    box-shadow: 0 28px 66px rgba(15,23,42,0.16); overflow: hidden; transform-style: preserve-3d;
  }}
  .browser-top {{ height: 40px; background: #F1F5F9; display: flex; align-items: center; gap: 8px; padding: 0 16px; border-bottom: 1px solid rgba(15,23,42,0.06); }}
  .bd {{ width: 10px; height: 10px; border-radius: 50%; background: #CBD5E1; }}
  .bd.r {{ background: #F87171; }} .bd.y {{ background: #FBBF24; }} .bd.g {{ background: #34D399; }}

  #captions-layer {{ position: absolute; inset: 0; z-index: 42; pointer-events: none; }}
  .cap-group {{ position: absolute; left: 72px; right: 160px; text-align: center; line-height: 1.04; opacity: 0; visibility: hidden; }}
  .cap-split {{
    left: 110px; right: 110px; padding: 8px 26px; border-radius: 20px;
    background: rgba(15,23,42,0.88); border: 1.5px solid rgba(96,165,250,0.45);
    box-shadow: 0 14px 32px rgba(0,0,0,0.34);
  }}
  .cap-row-sub {{ margin-bottom: -1px; }}
  .cap-row-main {{ display: block; }}
  .cw {{ display: inline-block; margin: 0 5px; text-shadow: 0 5px 18px rgba(0,0,0,0.92), 0 2px 5px rgba(0,0,0,0.95); }}
  .cw-sm {{ font-family: 'Geist', sans-serif; font-size: 35px; font-weight: 600; color: rgba(248,250,252,0.92); }}
  .cw-big {{ font-family: 'Archivo', sans-serif; font-size: 60px; font-weight: 900; color: #FFFFFF; letter-spacing: -0.025em; }}
  .cap-split .cw-sm {{ font-size: 28px; text-shadow: none; }}
  .cap-split .cw-big {{ font-size: 44px; text-shadow: none; }}
  .cw-acc {{ font-family: 'InstrumentSerif', serif; font-style: italic; font-weight: 400; font-size: 68px; color: #60A5FA; text-shadow: 0 0 24px rgba(96,165,250,0.45), 0 5px 20px rgba(0,0,0,0.95); }}
  .cap-split .cw-acc {{ font-size: 50px; }}
  .ov-hidden {{ opacity: 0; }}
</style>
</head>
<body>
<div id="root" data-composition-id="reel-v5" data-width="1080" data-height="1920" data-fps="30" data-duration="{DUR:.2f}">

  <audio id="v5-mix" src="assets/audio/mix_v5_with_bgm.wav" data-start="0" data-duration="{DUR:.2f}"></audio>
  <div id="bot-dark"></div>

  <div id="cam-rig" data-layout-allow-overflow>
    <video id="speaker-base" class="clip" src="assets/video/speaker_v5_graded.mp4"
      muted playsinline data-start="0" data-duration="{SPEAKER_DUR:.2f}"
      style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;"></video>
  </div>

  <!-- BEAT 1: HOOK BELOW CHIN (0.00 - 2.15s) -->
  <div id="b1-hook" style="position:absolute;left:70px;right:160px;top:1100px;text-align:center;z-index:30;" data-layout-allow-overlap>
    <div style="font-family:'InstrumentSerif',serif;font-style:italic;font-size:66px;line-height:1.0;color:#FFFFFF;text-shadow:0 6px 26px rgba(0,0,0,0.9);">Is your phone</div>
    <div style="font-family:'Archivo',sans-serif;font-size:90px;font-weight:900;line-height:0.94;letter-spacing:-0.03em;color:#60A5FA;text-shadow:0 0 36px rgba(96,165,250,0.46),0 6px 26px rgba(0,0,0,0.95);">listening?</div>
  </div>

  <!-- BEAT 2: BULB RETICLE LOCK — GENTLER PAN SO CHEEK STAYS CLEAR! -->
  <div id="b2-bulb" class="ov-hidden" style="position:absolute;left:36px;top:790px;width:210px;height:210px;z-index:30;" data-layout-allow-overlap>
    <svg id="b2-ring" width="210" height="210" viewBox="0 0 210 210">
      <circle cx="105" cy="105" r="82" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="14 10"/>
      <circle cx="105" cy="105" r="96" fill="none" stroke="#60A5FA" stroke-width="3" opacity="0.9"/>
    </svg>
    <div id="b2-tag" class="pill blue" style="position:absolute;left:18px;top:-66px;font-size:26px;padding:10px 26px;opacity:0;">Product</div>
  </div>

  <!-- ★★★ BEAT 3: SPLIT-SCREEN "TWO FRIENDS TALKING" ABOVE SPEAKER + WHIP-SLIDE TRANSITION INTO IG AD! (3.45 - 5.44s) ★★★ -->
  <div id="b3-talk" class="split-light ov-hidden" data-layout-allow-overlap>
    <div id="b3-cam" style="position:absolute;inset:0;will-change:transform;">
      <div style="position:absolute;left:60px;right:60px;top:138px;text-align:center;">
        <div style="font-family:'Archivo',sans-serif;font-size:44px;font-weight:900;color:var(--ink);">You mention it to a <span style="font-family:'InstrumentSerif',serif;font-style:italic;font-weight:400;color:var(--blue);font-size:56px;">Friend</span></div>
      </div>

      <!-- Compact stage mapped cleanly inside y=205..775 (100% clear of seam caption y=804 & IG top bar!) -->
      <div style="position:absolute;left:0;top:205px;width:1080px;height:580px;">
        <svg width="1080" height="580" viewBox="0 0 1080 580" style="position:absolute;inset:0;">
          <rect x="0" y="512" width="1080" height="68" fill="#EAEFF6"/>
          <line x1="0" y1="512" x2="1080" y2="512" stroke="#182032" stroke-width="5"/>

          <!-- Curved dashed thought-travel arc between Friend A's mind -> Friend B's mind -->
          <path d="M 265 160 C 420 22, 660 22, 815 160" fill="none" stroke="#2563EB" stroke-width="4" stroke-dasharray="12 10" opacity="0.48"/>

          <!-- Thought bubble A -->
          <g id="th-a">
            <circle cx="228" cy="264" r="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
            <circle cx="242" cy="236" r="15" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
            <ellipse cx="265" cy="160" rx="102" ry="62" fill="#FFFFFF" stroke="#182032" stroke-width="4.5"/>
          </g>

          <!-- Thought bubble B (lights blue when shoe arrives!) -->
          <g id="th-b">
            <circle cx="852" cy="264" r="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
            <circle cx="838" cy="236" r="15" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
            <ellipse id="th-b-el" cx="815" cy="160" rx="102" ry="62" fill="#FFFFFF" stroke="#182032" stroke-width="4.5"/>
          </g>

          <!-- Speech soundwaves from Friend A's mouth -->
          <path id="sw1" d="M 326 322 Q 354 344 326 366" fill="none" stroke="#2563EB" stroke-width="5" stroke-linecap="round" opacity="0"/>
          <path id="sw2" d="M 358 308 Q 398 344 358 380" fill="none" stroke="#2563EB" stroke-width="5" stroke-linecap="round" opacity="0"/>
          <path id="sw3" d="M 390 294 Q 442 344 390 394" fill="none" stroke="#60A5FA" stroke-width="4" stroke-linecap="round" opacity="0"/>

          <!-- Floating chat bubble -->
          <g id="talk-words" opacity="0" transform="translate(435, 290)">
            <rect x="0" y="0" width="210" height="58" rx="18" fill="#2563EB" stroke="#182032" stroke-width="3.5"/>
            <text x="105" y="38" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="24" fill="#FFFFFF">"Nice shoes!"</text>
          </g>

          <!-- FRIEND A (LEFT) -->
          <g id="fr-a" transform="translate(155, 286)">
            <rect x="38" y="148" width="26" height="78" rx="11" fill="#182032"/>
            <rect x="78" y="148" width="26" height="78" rx="11" fill="#182032"/>
            <rect x="20" y="64" width="102" height="98" rx="26" fill="#2563EB" stroke="#182032" stroke-width="4.5"/>
            <circle cx="71" cy="24" r="46" fill="#D4956A" stroke="#182032" stroke-width="4.5"/>
            <path d="M27 14 Q71 -36 115 14 Q98 -8 71 -8 Q44 -8 27 14 Z" fill="#182032"/>
            <circle cx="86" cy="18" r="5" fill="#182032"/>
            <ellipse id="fa-mouth" cx="95" cy="40" rx="11" ry="8" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
          </g>

          <!-- FRIEND B (RIGHT) -->
          <g id="fr-b" transform="translate(783, 286)">
            <rect x="38" y="148" width="26" height="78" rx="11" fill="#182032"/>
            <rect x="78" y="148" width="26" height="78" rx="11" fill="#182032"/>
            <rect x="20" y="64" width="102" height="98" rx="26" fill="#E04A2F" stroke="#182032" stroke-width="4.5"/>
            <circle cx="71" cy="24" r="46" fill="#E8BA92" stroke="#182032" stroke-width="4.5"/>
            <path d="M27 14 Q71 -36 115 14 Q98 -8 71 -8 Q44 -8 27 14 Z" fill="#182032"/>
            <circle cx="56" cy="18" r="5" fill="#182032"/>
            <path id="fb-m0" d="M44 38 Q58 50 74 38" fill="none" stroke="#182032" stroke-width="4" stroke-linecap="round"/>
            <path id="fb-spark" d="M112 -30 L116 -16 L130 -12 L116 -8 L112 6 L108 -8 L94 -12 L108 -16 Z" fill="#F3B23A" stroke="#182032" stroke-width="2.5" opacity="0"/>
          </g>
        </svg>

        <!-- Alpha Sneaker gliding from Friend A's mind -> Friend B's mind! -->
        <img id="b3-shoe" src="assets/gen/real_sneaker_alpha.png" alt="" style="position:absolute;left:-70px;top:-35px;width:140px;height:70px;object-fit:contain;opacity:0;filter:drop-shadow(0 12px 18px rgba(37,99,235,0.34));"/>
      </div>
    </div>
  </div>

  <!-- BEAT 4: SPLIT #1 REAL INSTA AD (PHONE NUMBER BLURRED!) -->
  <div id="b4-split1" class="split-light ov-hidden" data-layout-allow-overlap>
    <div id="b4-phone" class="phone-light">
      <video id="vid-ig1" class="clip" src="assets/video/insta_feed_v4_blurred.mp4" muted playsinline data-start="5.44" data-duration="3.48"></video>
    </div>
  </div>

  <!-- BEAT 5: MIC OFF SPOTLIGHT (SINGLE baked slash, flatlined waves!) -->
  <div id="b5-mic" class="paper-bg ov-hidden">
    <div id="b5-cam" class="mg-cam">
      <div class="ring" style="width:460px;height:460px;margin:-430px 0 0 -230px;"></div>
      <div class="ring" style="width:740px;height:740px;margin:-570px 0 0 -370px;"></div>
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">{"".join(wave_bars_svg)}</svg>
      <div id="b5-tile" class="icon-bare" style="left:360px;top:580px;width:360px;height:360px;border-radius:72px;"><img src="assets/gen/icon_mic_off_tight.png" alt=""/></div>
      <div style="position:absolute;left:80px;right:80px;top:1010px;text-align:center;">
        <div id="b5-title" style="font-family:'InstrumentSerif',serif;font-style:italic;font-size:94px;color:var(--ink);opacity:0;">Not listening</div>
        <div id="b5-pill" style="margin-top:26px;opacity:0;"><span class="pill coral" style="font-size:34px;">Not your mic</span></div>
      </div>
    </div>
  </div>

  <!-- BEAT 6: CONCENTRIC FLIP SWITCH — FIXED DEAD-CENTER "Predicting" LABEL! -->
  <div id="b6-switch" class="paper-bg ov-hidden">
    <div id="b6-cam" class="mg-cam">
      <div style="position:absolute;left:80px;right:80px;top:690px;text-align:center;">
        <div style="font-family:'InstrumentSerif',serif;font-style:italic;font-size:70px;color:var(--muted);margin-bottom:44px;">The real reason is</div>
        <div style="position:relative;display:inline-block;width:760px;height:142px;">
          <div id="b6-ring" style="position:absolute;inset:0;border-radius:99px;border:5px solid #2563EB;opacity:0;pointer-events:none;"></div>
          <div id="b6-pill-wrap" class="ui-card" style="position:relative;width:100%;height:100%;border-radius:99px;">
            <div id="b6-thumb" style="position:absolute;left:12px;top:12px;width:368px;height:118px;border-radius:99px;background:var(--coral);box-shadow:0 14px 32px rgba(224,74,47,0.32);"></div>
            <div id="b6-l" style="position:absolute;left:12px;top:0;bottom:0;width:368px;display:flex;align-items:center;justify-content:center;z-index:2;font-size:40px;font-weight:850;color:#FFFFFF;">Listening</div>
            <div id="b6-r" style="position:absolute;left:380px;top:0;bottom:0;width:368px;display:flex;align-items:center;justify-content:center;z-index:2;font-size:40px;font-weight:850;color:var(--muted);">Predicting</div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- BEAT 7: COMPACT STATUS PILL (crisp #CBD5E1 divider!) -->
  <div id="b7-hud" class="ui-card ov-hidden" style="left:50%;margin-left:-345px;top:1090px;width:690px;padding:16px 34px;z-index:30;display:flex;align-items:center;justify-content:space-between;border-radius:99px;" data-layout-allow-overlap>
    <span style="font-size:30px;font-weight:800;color:var(--ink);">Mic <span style="color:var(--coral);">OFF</span></span>
    <span class="hud-sep"></span>
    <span style="font-size:30px;font-weight:800;color:var(--ink);">Digital Data <span id="b7-dot" style="color:var(--blue);">ON ●</span></span>
  </div>

  <!-- BEAT 8: ORBITAL DIGITAL BEHAVIOR — STRICT reveal AFTER "behavior." ends @ 23.80s! -->
  <div id="b8-orbit" class="paper-bg ov-hidden">
    <div id="b8-cam" class="mg-cam">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        <ellipse cx="540" cy="960" rx="390" ry="250" fill="none" stroke="#2563EB" stroke-width="3" stroke-dasharray="10 10" opacity="0.38"/>
        <circle id="b8-sat" cx="150" cy="960" r="14" fill="#2563EB" opacity="0"/>
      </svg>
      <div id="b8-teaser" style="position:absolute;left:100px;right:100px;top:905px;text-align:center;">
        <div style="font-family:'InstrumentSerif',serif;font-style:italic;font-size:74px;color:var(--ink);">Something else…</div>
      </div>
      <div id="b8-reveal" style="position:absolute;left:100px;right:100px;top:835px;text-align:center;opacity:0;">
        <div style="font-family:'InstrumentSerif',serif;font-style:italic;font-size:58px;color:var(--muted);">It has your</div>
        <div style="font-family:'Archivo',sans-serif;font-size:94px;font-weight:900;line-height:0.94;color:var(--blue);letter-spacing:-0.04em;">Digital<br/>Behavior</div>
      </div>
      <div id="b8-p1" class="pill" style="position:absolute;left:95px;top:700px;opacity:0;">Searches</div>
      <div id="b8-p2" class="pill soft-blue" style="position:absolute;right:95px;top:700px;opacity:0;">Shoe sites</div>
      <div id="b8-p3" class="pill soft-blue" style="position:absolute;left:105px;top:1165px;opacity:0;">Cart</div>
      <div id="b8-p4" class="pill" style="position:absolute;right:105px;top:1165px;opacity:0;">Wish list</div>
    </div>
  </div>

  <!-- BEAT 10A: ALPHA SNEAKER CUTOUT -->
  <div id="b10-shoe" class="paper-bg ov-hidden">
    <div id="b10-cam" class="mg-cam">
      <div id="b10-card" style="position:absolute;left:110px;top:670px;width:860px;height:470px;display:flex;align-items:center;justify-content:center;filter:drop-shadow(0 32px 44px rgba(15,23,42,0.22));">
        <img src="assets/gen/real_sneaker_alpha.png" alt="" style="width:100%;height:100%;object-fit:contain;"/>
      </div>
      <div style="position:absolute;left:90px;right:90px;top:1185px;text-align:center;"><span class="pill soft-blue">Shoe Website Visit</span></div>
    </div>
  </div>

  <!-- BEAT 10B: SPLIT #2 AMAZON BROWSER (BLURRED PINCODE) -->
  <div id="b10-split" class="split-light ov-hidden" data-layout-allow-overlap>
    <div style="position:absolute;left:50px;right:50px;top:194px;display:flex;justify-content:center;gap:14px;">
      <div id="st-1" class="pill" style="font-size:25px;padding:9px 24px;opacity:0.45;">1. Search</div>
      <div id="st-2" class="pill" style="font-size:25px;padding:9px 24px;opacity:0.45;">2. Cart</div>
      <div id="st-3" class="pill" style="font-size:25px;padding:9px 24px;opacity:0.45;">3. Wishlist</div>
    </div>
    <div id="b10-br" class="browser-light">
      <div class="browser-top"><div class="bd r"></div><div class="bd y"></div><div class="bd g"></div></div>
      <div style="width:100%;height:446px;overflow:hidden;position:relative;">
        <video id="vid-sh" class="clip" src="assets/video/shoes_v4_blurred.mp4" muted playsinline data-start="27.85" data-duration="5.15" style="width:100%;height:100%;object-fit:cover;transform-origin:84% 58%;"></video>
      </div>
    </div>
  </div>

  <!-- BEAT 11: BRANCHING STEM -->
  <div id="b11-stem" class="paper-bg ov-hidden">
    <div id="b11-cam" class="mg-cam">
      <div style="position:absolute;left:80px;right:80px;top:430px;text-align:center;">
        <div style="font-family:'Archivo',sans-serif;font-size:60px;font-weight:900;color:var(--ink);">Every action is <span style="color:var(--blue);">stored</span></div>
      </div>
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        <path id="sp1" d="M 380 960 C 480 960, 470 720, 560 720" fill="none" stroke="#2563EB" stroke-width="5" stroke-linecap="round" stroke-dasharray="360" stroke-dashoffset="360"/>
        <path id="sp2" d="M 380 960 L 560 960" fill="none" stroke="#2563EB" stroke-width="5" stroke-linecap="round" stroke-dasharray="220" stroke-dashoffset="220"/>
        <path id="sp3" d="M 380 960 C 480 960, 470 1200, 560 1200" fill="none" stroke="#2563EB" stroke-width="5" stroke-linecap="round" stroke-dasharray="360" stroke-dashoffset="360"/>
        <circle id="sd1" cx="380" cy="960" r="10" fill="#F3B23A" opacity="0"/>
        <circle id="sd2" cx="380" cy="960" r="10" fill="#F3B23A" opacity="0"/>
        <circle id="sd3" cx="380" cy="960" r="10" fill="#F3B23A" opacity="0"/>
      </svg>
      <div class="icon-bare" style="left:110px;top:825px;width:270px;height:270px;border-radius:56px;"><img src="assets/gen/icon_cart_tight.png" alt=""/></div>
      <div id="sn1" class="ui-card" style="left:560px;top:650px;width:435px;height:140px;display:flex;align-items:center;justify-content:space-between;padding:0 30px;opacity:0;"><div style="display:flex;align-items:center;gap:16px;"><div style="width:18px;height:18px;border-radius:50%;background:var(--blue);"></div><div style="font-size:34px;font-weight:800;">Searched</div></div><div style="font-size:24px;color:var(--green);font-weight:900;">✓</div></div>
      <div id="sn2" class="ui-card" style="left:560px;top:890px;width:435px;height:140px;display:flex;align-items:center;justify-content:space-between;padding:0 30px;opacity:0;"><div style="display:flex;align-items:center;gap:16px;"><div style="width:18px;height:18px;border-radius:50%;background:var(--blue);"></div><div style="font-size:34px;font-weight:800;">Added to Cart</div></div><div style="font-size:24px;color:var(--green);font-weight:900;">✓</div></div>
      <div id="sn3" class="ui-card" style="left:560px;top:1130px;width:435px;height:140px;display:flex;align-items:center;justify-content:space-between;padding:0 30px;opacity:0;"><div style="display:flex;align-items:center;gap:16px;"><div style="width:18px;height:18px;border-radius:50%;background:var(--blue);"></div><div style="font-size:34px;font-weight:800;">Wish List</div></div><div style="font-size:24px;color:var(--green);font-weight:900;">✓</div></div>
    </div>
  </div>

  <!-- ★★★ BEAT 12: ULTRA-DETAILED "DATA & ADS: THE DEAL" (3-PHASE CAMERA + STARBURST + CONFETTI + BEACON!) ★★★ -->
  <div id="b12-sell" class="paper-bg ov-hidden">
    <div id="b12-cam" class="mg-cam">
      <div style="position:absolute;left:70px;right:70px;top:240px;text-align:center;">
        <div style="font-family:'Archivo',sans-serif;font-size:52px;font-weight:900;color:var(--ink);letter-spacing:-0.025em;">Data &amp; Ads: <span style="font-family:'InstrumentSerif',serif;font-style:italic;font-weight:400;color:var(--blue);font-size:64px;">The Deal</span></div>
      </div>

      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        <rect x="0" y="1215" width="1080" height="705" fill="#EAEFF6"/>
        <line x1="0" y1="1215" x2="1080" y2="1215" stroke="#182032" stroke-width="5"/>

        <!-- Radial starburst behind open-sky cash fountain! -->
        {"".join(burst_svg)}

        <!-- LEFT: SHOE CO. -->
        <g id="shoe-co">
          <line x1="185" y1="640" x2="185" y2="588" stroke="#182032" stroke-width="5"/>
          <circle cx="185" cy="580" r="10" fill="#2563EB" stroke="#182032" stroke-width="3"/>
          <circle id="px-ant-w" cx="185" cy="580" r="14" fill="none" stroke="#2563EB" stroke-width="3" opacity="0.6"/>
          <rect x="64" y="654" width="268" height="568" rx="14" fill="#182032" opacity="0.10"/>
          <rect x="52" y="640" width="268" height="575" rx="14" fill="#FFFFFF" stroke="#182032" stroke-width="5"/>
          <rect x="40" y="758" width="292" height="54" rx="8" fill="#E04A2F" stroke="#182032" stroke-width="4.5"/>
          <rect x="88" y="758" width="38" height="54" fill="#FFFFFF"/><rect x="168" y="758" width="38" height="54" fill="#FFFFFF"/><rect x="248" y="758" width="38" height="54" fill="#FFFFFF"/>
          <rect x="70" y="668" width="232" height="62" rx="10" fill="#F3B23A" stroke="#182032" stroke-width="4.5"/>
          <text x="186" y="710" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="32" fill="#182032">SHOE CO.</text>
          <path d="M95 908 Q135 866 186 880 Q228 890 272 876 L278 912 L97 916 Z" fill="#059669" stroke="#182032" stroke-width="3.5"/>
          <rect x="142" y="965" width="112" height="250" rx="6" fill="#0F172A" stroke="#182032" stroke-width="4.5"/>
          <rect id="shoe-door" x="142" y="965" width="112" height="250" rx="6" fill="#2563EB" stroke="#182032" stroke-width="4"/>
        </g>

        <!-- RIGHT: META ADS HQ + pulsing green revenue LEDs -->
        <g id="meta-hq">
          <rect x="772" y="556" width="268" height="666" rx="14" fill="#182032" opacity="0.12"/>
          <rect x="760" y="542" width="268" height="673" rx="14" fill="#0F172A" stroke="#182032" stroke-width="5"/>
          <rect x="780" y="572" width="228" height="64" rx="10" fill="#2563EB" stroke="#93C5FD" stroke-width="3.5"/>
          <text x="894" y="616" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="34" fill="#FFFFFF">META ADS</text>
          <g fill="#1E3A8A" stroke="#60A5FA" stroke-width="3">
            <rect id="mw1" x="794" y="668" width="84" height="68" rx="8"/><rect id="mw2" x="910" y="668" width="84" height="68" rx="8"/>
            <rect id="mw3" x="794" y="766" width="84" height="68" rx="8"/><rect id="mw4" x="910" y="766" width="84" height="68" rx="8"/>
            <rect x="794" y="864" width="84" height="68" rx="8"/><rect x="910" y="864" width="84" height="68" rx="8"/>
          </g>
          <rect x="838" y="990" width="112" height="225" rx="6" fill="#2563EB" stroke="#93C5FD" stroke-width="3.5"/>
        </g>

        {"".join(bill_svg)}

        <!-- Seller -->
        <g id="seller" transform="translate(175, 960)">
          <rect id="s-leg1" x="38" y="160" width="28" height="92" rx="12" fill="#182032"/>
          <rect id="s-leg2" x="76" y="160" width="28" height="92" rx="12" fill="#182032"/>
          <rect x="24" y="62" width="94" height="114" rx="26" fill="#E04A2F" stroke="#182032" stroke-width="4.5"/>
          <polygon points="56,64 71,126 86,64" fill="#FFFFFF"/><polygon points="67,72 71,118 75,72" fill="#F3B23A"/>
          <circle cx="71" cy="24" r="46" fill="#D4956A" stroke="#182032" stroke-width="4.5"/>
          <path d="M27 14 Q71 -38 115 14 Q102 -8 71 -8 Q40 -8 27 14 Z" fill="#182032"/>
          <circle cx="56" cy="18" r="5" fill="#182032"/><circle cx="88" cy="18" r="5" fill="#182032"/>
          <path id="sel-m0" d="M56 40 Q72 48 86 40" fill="none" stroke="#182032" stroke-width="4" stroke-linecap="round"/>
          <g id="sel-grin" opacity="0">
            <path d="M44 34 Q72 72 98 34 Z" fill="#FFFFFF" stroke="#182032" stroke-width="4.5" stroke-linejoin="round"/>
            <line x1="48" y1="45" x2="94" y2="45" stroke="#182032" stroke-width="2.5"/><line x1="71" y1="36" x2="71" y2="54" stroke="#182032" stroke-width="2"/>
          </g>
          <g id="sp-l" opacity="0" transform="translate(122, -26)"><path d="M0 -18 L4 -4 L18 0 L4 4 L0 18 L-4 4 L-18 0 L-4 -4 Z" fill="#F3B23A" stroke="#182032" stroke-width="2.5"/></g>
          <rect x="98" y="88" width="52" height="22" rx="11" fill="#E04A2F" stroke="#182032" stroke-width="4"/>
        </g>

        <!-- Meta Exec -->
        <g id="buyer" transform="translate(615, 960)">
          <rect x="38" y="160" width="28" height="92" rx="12" fill="#182032"/>
          <rect x="76" y="160" width="28" height="92" rx="12" fill="#182032"/>
          <rect x="24" y="62" width="94" height="114" rx="26" fill="#2563EB" stroke="#182032" stroke-width="4.5"/>
          <polygon points="56,64 71,126 86,64" fill="#FFFFFF"/>
          <circle cx="71" cy="24" r="46" fill="#E8BA92" stroke="#182032" stroke-width="4.5"/>
          <path d="M27 12 Q71 -34 115 12 Q95 -10 71 -6 Q44 -10 27 12 Z" fill="#182032"/>
          <circle cx="55" cy="18" r="5" fill="#182032"/><circle cx="87" cy="18" r="5" fill="#182032"/>
          <path id="buy-m0" d="M56 40 Q71 45 86 40" fill="none" stroke="#182032" stroke-width="4" stroke-linecap="round"/>
          <g id="buy-grin" opacity="0">
            <path d="M44 34 Q71 72 98 34 Z" fill="#FFFFFF" stroke="#182032" stroke-width="4.5" stroke-linejoin="round"/>
            <line x1="48" y1="45" x2="94" y2="45" stroke="#182032" stroke-width="2.5"/><line x1="71" y1="36" x2="71" y2="54" stroke="#182032" stroke-width="2"/>
          </g>
          <g id="sp-r" opacity="0" transform="translate(22, -28)"><path d="M0 -18 L4 -4 L18 0 L4 4 L0 18 L-4 4 L-18 0 L-4 -4 Z" fill="#F3B23A" stroke="#182032" stroke-width="2.5"/></g>
          <rect x="-18" y="88" width="52" height="22" rx="11" fill="#2563EB" stroke="#182032" stroke-width="4"/>
        </g>

        <!-- Top Z-Layer DATA Crate -->
        <g id="data-crate" transform="translate(295, 1028)">
          <rect x="0" y="0" width="98" height="72" rx="12" fill="#F3B23A" stroke="#182032" stroke-width="4.5"/>
          <rect x="10" y="10" width="78" height="52" rx="7" fill="#2563EB" stroke="#182032" stroke-width="3"/>
          <text id="crate-txt" x="49" y="43" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="22" fill="#FFFFFF" opacity="0.28">DATA</text>
        </g>
      </svg>

      <div id="mf-note" style="position:absolute;left:60px;right:60px;top:1285px;text-align:center;opacity:0;">
        <span class="pill green" style="font-size:27px;padding:12px 28px;border:3px solid #182032;box-shadow:0 12px 28px rgba(15,23,42,0.12);">Data Signal → Meta · Brands Pay for Ads</span>
      </div>
    </div>
  </div>

  <!-- BEAT 13: SPLIT #3 -->
  <div id="b13-split" class="split-light ov-hidden" data-layout-allow-overlap>
    <div id="b13-phone" class="phone-light">
      <video id="vid-ig2" class="clip" src="assets/video/insta_why_story.mp4" muted playsinline data-start="42.80" data-duration="3.70"></video>
    </div>
  </div>

  <!-- BEAT 14: DARK CLIMAX (FIX: center dashed beam stops cleanly at top dot y=1032!) -->
  <div id="b14-ai" class="dark-climax ov-hidden">
    <div id="b14-cam" class="mg-cam">
      <div style="position:absolute;left:60px;right:60px;top:210px;text-align:center;z-index:12;">
        <div style="font-family:'Archivo',sans-serif;font-size:62px;font-weight:900;color:#FFFFFF;">Meta's <span id="b14-hw" style="font-family:'InstrumentSerif',serif;font-style:italic;font-weight:400;color:#F3B23A;font-size:74px;opacity:0.3;">Algorithm</span></div>
      </div>
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;z-index:2;">
        {"".join(nn_lines_svg)}{"".join(nn_halos_svg)}{"".join(nn_nodes_svg)}{"".join(nn_pulses_svg)}
        <g id="ai-workers" opacity="0">
          <rect x="70" y="1392" width="940" height="20" rx="10" fill="#2563EB" stroke="#93C5FD" stroke-width="2.5"/>
          <g id="w1" transform="translate(115, 1080)">
            <rect x="42" y="218" width="26" height="92" rx="12" fill="#60A5FA" stroke="#0F172A" stroke-width="4"/>
            <rect x="86" y="218" width="26" height="92" rx="12" fill="#60A5FA" stroke="#0F172A" stroke-width="4"/>
            <rect x="24" y="102" width="106" height="130" rx="28" fill="#E2E8F0" stroke="#0F172A" stroke-width="5"/>
            <circle cx="77" cy="164" r="18" fill="#3B82F6"/>
            <rect x="34" y="16" width="86" height="72" rx="24" fill="#1E293B" stroke="#93C5FD" stroke-width="4"/>
            <circle cx="62" cy="52" r="8" fill="#38BDF8"/><circle cx="92" cy="52" r="8" fill="#38BDF8"/>
            <line x1="77" y1="16" x2="77" y2="-10" stroke="#93C5FD" stroke-width="5"/><circle cx="77" cy="-14" r="9" fill="#F3B23A"/>
            <rect x="118" y="124" width="60" height="22" rx="11" fill="#CBD5E1" stroke="#0F172A" stroke-width="4"/>
            <rect x="152" y="88" width="96" height="58" rx="10" fill="#F3B23A" stroke="#0F172A" stroke-width="4"/>
            <text x="200" y="124" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="16" fill="#0F172A">SEARCH</text>
          </g>
          <g id="w2" transform="translate(463, 1080)">
            <circle id="w2-ping" cx="77" cy="-14" r="12" fill="none" stroke="#F3B23A" stroke-width="3.5" opacity="0"/>
            <rect x="42" y="218" width="26" height="92" rx="12" fill="#F3B23A" stroke="#0F172A" stroke-width="4"/>
            <rect x="86" y="218" width="26" height="92" rx="12" fill="#F3B23A" stroke="#0F172A" stroke-width="4"/>
            <rect x="22" y="102" width="110" height="130" rx="30" fill="#2563EB" stroke="#93C5FD" stroke-width="5"/>
            <rect x="52" y="144" width="50" height="36" rx="8" fill="#F3B23A"/>
            <rect x="34" y="16" width="86" height="72" rx="24" fill="#0F172A" stroke="#F3B23A" stroke-width="4.5"/>
            <circle cx="62" cy="52" r="9" fill="#F3B23A"/><circle cx="92" cy="52" r="9" fill="#F3B23A"/>
            <line x1="77" y1="16" x2="77" y2="-10" stroke="#F3B23A" stroke-width="5"/><circle cx="77" cy="-14" r="10" fill="#F3B23A"/>
            <rect x="-24" y="114" width="52" height="22" rx="11" fill="#3B82F6" stroke="#0F172A" stroke-width="4" transform="rotate(-18 2 125)"/>
            <rect x="126" y="114" width="52" height="22" rx="11" fill="#3B82F6" stroke="#0F172A" stroke-width="4" transform="rotate(18 152 125)"/>
          </g>
          <g id="w3" transform="translate(808, 1080)">
            <rect x="42" y="218" width="26" height="92" rx="12" fill="#059669" stroke="#0F172A" stroke-width="4"/>
            <rect x="86" y="218" width="26" height="92" rx="12" fill="#059669" stroke="#0F172A" stroke-width="4"/>
            <rect x="24" y="102" width="106" height="130" rx="28" fill="#E2E8F0" stroke="#0F172A" stroke-width="5"/>
            <circle cx="77" cy="164" r="18" fill="#059669"/>
            <rect x="34" y="16" width="86" height="72" rx="24" fill="#1E293B" stroke="#6EE7B7" stroke-width="4"/>
            <circle cx="62" cy="52" r="8" fill="#6EE7B7"/><circle cx="92" cy="52" r="8" fill="#6EE7B7"/>
            <line x1="77" y1="16" x2="77" y2="-10" stroke="#6EE7B7" stroke-width="5"/><circle cx="77" cy="-14" r="9" fill="#6EE7B7"/>
            <rect x="-24" y="124" width="60" height="22" rx="11" fill="#CBD5E1" stroke="#0F172A" stroke-width="4"/>
            <rect x="-88" y="88" width="84" height="58" rx="10" fill="#059669" stroke="#0F172A" stroke-width="4"/>
            <text x="-46" y="124" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="16" fill="#FFFFFF">CART</text>
          </g>
          <!-- POLISH FIX: Center beam stops CLEANLY at top dot y=1030 outside antenna ping ring! -->
          <path d="M 315 1140 L 455 965 M 540 1028 L 540 965 M 765 1140 L 625 965" stroke="#F3B23A" stroke-width="3.5" stroke-dasharray="10 10" opacity="0.78"/>
        </g>
      </svg>

      <div id="ai-pred" style="position:absolute;left:50%;margin-left:-240px;top:695px;width:480px;text-align:center;opacity:0;z-index:8;">
        <img src="assets/gen/real_sneaker_alpha.png" alt="" style="width:100%;height:200px;object-fit:contain;filter:drop-shadow(0 0 28px rgba(243,178,58,0.55));"/>
        <div style="margin-top:10px;"><span class="pill blue" style="font-size:26px;padding:9px 26px;">PREDICTED TO BUY</span></div>
      </div>

      <div id="ai-bar-wrap" style="position:absolute;left:160px;right:160px;top:1445px;opacity:0;z-index:8;text-align:center;">
        <div style="height:22px;border-radius:99px;background:rgba(147,197,253,0.18);overflow:hidden;border:2px solid rgba(147,197,253,0.3);">
          <div id="ai-bar-fill" style="width:0%;height:100%;border-radius:99px;background:linear-gradient(90deg, #3B82F6 0%, #F3B23A 100%);"></div>
        </div>
        <div id="ai-pct" style="font-family:'GeistMono',monospace;font-size:28px;font-weight:800;color:#F3B23A;margin-top:12px;">0% MATCH</div>
      </div>
    </div>
  </div>

  <!-- BEAT 15A + 15B -->
  <div id="b15-mid" class="ov-hidden" style="position:absolute;left:50%;margin-left:-180px;top:1095px;width:360px;text-align:center;z-index:30;" data-layout-allow-overlap>
    <span class="pill soft-blue" style="font-size:28px;padding:10px 26px;">Not Random</span>
  </div>
  <div id="b15-dual" class="ov-hidden" style="position:absolute;left:50%;margin-left:-175px;top:1095px;width:350px;text-align:center;z-index:30;pointer-events:none;" data-layout-allow-overlap>
    <div style="position:relative;display:inline-block;">
      <div class="pill coral" style="font-size:30px;padding:11px 32px;">Coincidence</div>
      <div id="b15-strike" style="position:absolute;left:-8px;right:-8px;top:50%;height:6px;margin-top:-3px;background:#E04A2F;border-radius:4px;transform-origin:left center;"></div>
    </div>
  </div>

  <!-- BEAT 16: SPLIT #4 — POLISH FIX: crisp 46px clearance between pill and phone bezel! -->
  <div id="b16-split" class="split-light ov-hidden" data-layout-allow-overlap>
    <div id="b16-pred" style="position:absolute;left:0;right:0;top:126px;text-align:center;opacity:0;">
      <span class="pill blue" style="font-size:26px;padding:8px 26px;">Algorithm Predicted</span>
    </div>
    <div id="b16-phone" class="phone-light" style="top:228px;height:552px;">
      <video id="vid-ig3" class="clip" src="assets/video/insta_activity_story.mp4" muted playsinline data-start="{p2(60.15):.3f}" data-duration="2.95"></video>
    </div>
  </div>

  <!-- ★★★ BEAT 17: ULTRA-DETAILED 4 FACTORIES → META HQ (PULL-BACK CAM + SPINNING GEARS + 3-PUFF SMOKE + BRAIN BURST!) ★★★ -->
  <div id="b17-fac" class="paper-bg ov-hidden">
    <div id="b17-cam" class="mg-cam">
      <div style="position:absolute;left:70px;right:70px;top:245px;text-align:center;">
        <div style="font-family:'Archivo',sans-serif;font-size:52px;font-weight:900;color:var(--ink);">Data Factories <span style="font-family:'InstrumentSerif',serif;font-style:italic;font-weight:400;color:var(--blue);font-size:66px;">→ Meta HQ</span></div>
      </div>
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        {"".join(pipe_paths_svg)}
        <circle id="br-wave1" cx="540" cy="770" r="68" fill="none" stroke="#2563EB" stroke-width="4" opacity="0.55"/>
        <circle id="br-wave2" cx="540" cy="770" r="68" fill="none" stroke="#F3B23A" stroke-width="3.5" opacity="0.45"/>
        {"".join(br_rays_svg)}

        <!-- FACTORY 1: SHOPPING -->
        <g id="fac1" transform="translate(65, 480)">
          <rect x="44" y="-38" width="32" height="84" rx="4" fill="#182032"/>
          <circle id="sm1a" cx="60" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/>
          <circle id="sm1b" cx="66" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/>
          <circle id="sm1c" cx="54" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/>
          <polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#E04A2F" stroke="#182032" stroke-width="5" stroke-linejoin="round"/>
          <circle id="led1" cx="196" cy="148" r="7" fill="#182032"/>
          <rect id="fw1" x="20" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw1b" x="58" y="50" width="28" height="22" rx="4" fill="#182032"/>
          <rect x="18" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
          <text x="101" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">SHOPPING</text>
        </g>

        <!-- FACTORY 2: SEARCH -->
        <g id="fac2" transform="translate(797, 480)">
          <rect x="142" y="-38" width="32" height="84" rx="4" fill="#182032"/>
          <circle id="sm2a" cx="158" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/>
          <circle id="sm2b" cx="152" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/>
          <circle id="sm2c" cx="164" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/>
          <polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#2563EB" stroke="#182032" stroke-width="5" stroke-linejoin="round"/>
          <circle id="led2" cx="22" cy="148" r="7" fill="#182032"/>
          <rect id="fw2" x="130" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw2b" x="168" y="50" width="28" height="22" rx="4" fill="#182032"/>
          <rect x="34" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
          <text x="117" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">SEARCH</text>
        </g>

        <!-- FACTORY 3: WEBSITES -->
        <g id="fac3" transform="translate(65, 1180)">
          <rect x="44" y="-38" width="32" height="84" rx="4" fill="#182032"/>
          <circle id="sm3a" cx="60" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/>
          <circle id="sm3b" cx="66" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/>
          <circle id="sm3c" cx="54" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/>
          <polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#059669" stroke="#182032" stroke-width="5" stroke-linejoin="round"/>
          <circle id="led3" cx="196" cy="148" r="7" fill="#182032"/>
          <rect id="fw3" x="20" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw3b" x="58" y="50" width="28" height="22" rx="4" fill="#182032"/>
          <rect x="18" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
          <text x="101" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">WEBSITES</text>
        </g>

        <!-- FACTORY 4: SOCIAL -->
        <g id="fac4" transform="translate(797, 1180)">
          <rect x="142" y="-38" width="32" height="84" rx="4" fill="#182032"/>
          <circle id="sm4a" cx="158" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/>
          <circle id="sm4b" cx="152" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/>
          <circle id="sm4c" cx="164" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/>
          <polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#F3B23A" stroke="#182032" stroke-width="5" stroke-linejoin="round"/>
          <circle id="led4" cx="22" cy="148" r="7" fill="#182032"/>
          <rect id="fw4" x="130" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw4b" x="168" y="50" width="28" height="22" rx="4" fill="#182032"/>
          <rect x="34" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
          <text x="117" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">SOCIAL</text>
        </g>

        <!-- CENTER: META HQ + MASTERMIND BRAIN + LANDLORD -->
        <g id="meta-master">
          <rect x="440" y="844" width="212" height="320" rx="20" fill="#182032" opacity="0.16"/>
          <rect x="428" y="830" width="224" height="322" rx="20" fill="#0F172A" stroke="#2563EB" stroke-width="5"/>
          <g transform="translate(540, 770)">
            <path d="M-46 0 C-58 -36 -22 -64 0 -48 C22 -64 58 -36 46 0 C64 26 32 54 0 42 C-32 54 -64 26 -46 0 Z" fill="#60A5FA" stroke="#182032" stroke-width="4.5"/>
            <path id="br-syn" d="M0 -44 V38 M-26 -16 Q-10 -26 0 -10 M26 -16 Q10 -26 0 -10 M-24 16 Q-8 4 0 18 M24 16 Q8 4 0 18" fill="none" stroke="#182032" stroke-width="4" stroke-linecap="round"/>
          </g>
          <g transform="translate(540, 958)">
            <rect x="-78" y="-88" width="156" height="136" rx="14" fill="#1E3A8A" stroke="#F3B23A" stroke-width="4"/>
            <path d="M-54 48 Q0 -6 54 48 Z" fill="#0F172A"/><polygon points="-14,18 0,46 14,18" fill="#FFFFFF"/>
            <circle cx="0" cy="-14" r="34" fill="#E8BA92" stroke="#182032" stroke-width="4"/>
            <rect x="-34" y="-48" width="68" height="12" rx="4" fill="#182032"/>
            <rect x="-24" y="-82" width="48" height="36" rx="4" fill="#182032" stroke="#F3B23A" stroke-width="2.5"/>
            <circle cx="-12" cy="-20" r="4" fill="#182032"/>
            <circle cx="13" cy="-20" r="9" fill="none" stroke="#F3B23A" stroke-width="3"/><circle cx="13" cy="-20" r="3.5" fill="#182032"/>
            <path d="M-18 -2 Q0 24 18 -2 Z" fill="#FFFFFF" stroke="#182032" stroke-width="3"/>
            <path id="ll-spark" d="M26 -30 L29 -22 L37 -19 L29 -16 L26 -8 L23 -16 L15 -19 L23 -22 Z" fill="#FDE047" opacity="0"/>
          </g>
          <rect x="454" y="1028" width="172" height="52" rx="10" fill="#F3B23A" stroke="#182032" stroke-width="3.5"/>
          <text x="540" y="1064" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="28" fill="#182032">META HQ</text>
          <g transform="translate(508, 1098)">
            <rect id="eq1" x="0" y="16" width="12" height="18" rx="4" fill="#60A5FA"/>
            <rect id="eq2" x="18" y="6" width="12" height="28" rx="4" fill="#F3B23A"/>
            <rect id="eq3" x="36" y="12" width="12" height="22" rx="4" fill="#60A5FA"/>
            <rect id="eq4" x="54" y="4" width="12" height="30" rx="4" fill="#059669"/>
          </g>
        </g>

        {"".join(pkt_svg)}
      </svg>
    </div>
  </div>

  <!-- BEAT 18A: POLISH FIX — crisp #CBD5E1 divider inside Mic OFF | Signals ON -->
  <div id="b18-mid" class="ui-card ov-hidden" style="left:50%;margin-left:-310px;top:1095px;width:620px;padding:14px 30px;z-index:30;display:flex;align-items:center;justify-content:space-between;border-radius:99px;" data-layout-allow-overlap>
    <span style="font-size:28px;font-weight:800;">Mic <span style="color:var(--coral);">OFF</span></span>
    <span class="hud-sep"></span>
    <span style="font-size:28px;font-weight:800;">Signals <span style="color:var(--blue);">ON ●</span></span>
  </div>
  <div id="b18-badge" class="ov-hidden" style="position:absolute;left:50%;margin-left:-260px;top:1095px;width:520px;text-align:center;z-index:30;" data-layout-allow-overlap>
    <span class="pill blue" style="font-size:32px;padding:12px 32px;">Algorithm &gt; Mic</span>
  </div>

  <!-- BEAT 18B: 3D CTA END CARD -->
  <div id="b18-end" class="paper-bg ov-hidden" style="z-index:55;">
    <div id="b18-card" class="ui-card" style="position:absolute;left:85px;right:85px;top:630px;padding:64px 48px;text-align:center;border-radius:42px;border:2px solid rgba(37,99,235,0.22);box-shadow:0 44px 110px rgba(15,23,42,0.16);transform-style:preserve-3d;">
      <div style="font-family:'InstrumentSerif',serif;font-style:italic;font-size:54px;color:var(--muted);margin-bottom:14px;">Send this to a friend · Follow</div>
      <div style="font-family:'Archivo',sans-serif;font-size:78px;font-weight:900;color:var(--ink);letter-spacing:-0.03em;">@narain_karti</div>
      <div style="position:relative;margin-top:42px;display:flex;align-items:center;justify-content:center;gap:22px;">
        <div id="cta-ring" style="position:absolute;left:50%;margin-left:-210px;width:310px;height:88px;border-radius:99px;border:4px solid #059669;opacity:0;pointer-events:none;"></div>
        <div id="cta-btn" style="position:relative;display:inline-flex;align-items:center;justify-content:center;width:310px;height:88px;border-radius:99px;background:#2563EB;color:#FFFFFF;font-family:'Archivo',sans-serif;font-size:36px;font-weight:900;box-shadow:0 18px 42px rgba(37,99,235,0.38);"><span id="cta-lbl">Follow</span></div>
        <div id="cta-save" style="width:88px;height:88px;border-radius:50%;background:#EFF6FF;border:2px solid rgba(37,99,235,0.28);display:flex;align-items:center;justify-content:center;">
          <svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.6" stroke-linejoin="round"><path id="save-path" d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>
        </div>
      </div>
    </div>
  </div>

  <div id="captions-layer" data-layout-allow-overlap>{"".join(cap_html)}</div>
  <!-- Smooth Cinema Fade-In (0.00-0.45s) & Fade-Out (79.33-80.13s) -->
  <div id="fade-curtain" style="position:absolute;inset:0;background:#0B0F19;z-index:99;pointer-events:none;opacity:1;"></div>
</div>

<script>
const tl = gsap.timeline({{ paused: true }});

// ★ Smooth Cinema Fade-In (0.00-0.45s) & Fade-Out (79.33-80.13s) ★
tl.fromTo("#fade-curtain", {{opacity:1}}, {{opacity:0, duration:0.45, ease:"power2.out"}}, 0.00);
tl.to("#fade-curtain", {{opacity:1, duration:0.70, ease:"power1.inOut"}}, {DUR - 0.88:.2f});

{chr(10).join(cam_js)}

// Beat 1
tl.to("#b1-hook", {{opacity:0, y:-16, duration:0.15, ease:"power2.in"}}, 2.00);

// Beat 2: bulb reticle + Product reveal right as "product" completes (2.88s)
tl.fromTo("#b2-bulb", {{opacity:0, scale:0.80}}, {{opacity:1, scale:1, duration:0.18, ease:"back.out(1.4)"}}, 2.20);
tl.to("#b2-ring", {{rotation:48, duration:1.10, ease:"sine.inOut", transformOrigin:"50% 50%"}}, 2.20);
tl.fromTo("#b2-tag", {{opacity:0, y:8}}, {{opacity:1, y:0, duration:0.16, ease:"back.out(1.5)"}}, 2.88);
tl.to("#b2-bulb", {{opacity:0, scale:1.08, duration:0.12, ease:"power2.in"}}, 3.36);

// ★ Beat 3: Split-screen drop-in above live speaker (synced 0.42s expo.out!) + border lock glow + silky whip-slide into Beat 4 IG Ad! ★
tl.fromTo("#b3-talk", {{opacity:1, y:-830}}, {{opacity:1, y:0, duration:0.42, ease:"expo.out"}}, 3.45);
tl.fromTo("#b3-talk", {{borderBottomColor:"#60A5FA"}}, {{borderBottomColor:"#2563EB", duration:0.28, ease:"power2.out"}}, 3.78);
tl.fromTo("#b3-cam", {{scale:1.06, y:-18}}, {{scale:1.0, y:0, duration:0.85, ease:"power2.out"}}, 3.50);
tl.to("#fa-mouth", {{attr:{{ry:13}}, duration:0.16, yoyo:true, repeat:5, ease:"sine.inOut"}}, 3.50);
tl.to("#sw1", {{opacity:0.95, duration:0.16, yoyo:true, repeat:3}}, 3.55);
tl.to("#sw2", {{opacity:0.85, duration:0.16, yoyo:true, repeat:3}}, 3.67);
tl.to("#sw3", {{opacity:0.75, duration:0.16, yoyo:true, repeat:3}}, 3.79);
tl.fromTo("#talk-words", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.22, ease:"back.out(1.6)"}}, 3.80);
{chr(10).join(b3_arc_js)}
tl.to("#th-b-el", {{fill:"#EFF6FF", stroke:"#2563EB", duration:0.22}}, 4.55);
tl.fromTo("#fb-spark", {{opacity:0}}, {{opacity:1, duration:0.20, yoyo:true, repeat:2}}, 4.58);
// Seamless edge-to-edge whip-slide swap (ZERO dark gap between cards!)
tl.to("#b3-talk", {{x:-1080, opacity:1, duration:0.32, ease:"power3.inOut"}}, 5.32);
tl.set("#b3-talk", {{opacity:0}}, 5.66);

// Beat 4: locks flush against Beat 3's right edge during whip-slide!
tl.fromTo("#b4-split1", {{opacity:1, x:1080}}, {{opacity:1, x:0, duration:0.32, ease:"power3.inOut"}}, 5.32);
tl.fromTo("#b4-phone", {{y:34, rotateY:-16, scale:0.94}}, {{y:0, rotateY:0, scale:1, duration:0.42, ease:"expo.out"}}, 5.44);
tl.to("#b4-split1", {{opacity:0, y:-24, duration:0.14}}, 8.78);

// Beat 5
tl.fromTo("#b5-mic", {{opacity:0}}, {{opacity:1, duration:0.10}}, 8.92);
tl.fromTo("#b5-tile", {{rotateY:20, scale:0.88}}, {{rotateY:-4, scale:1.0, duration:3.0, ease:"sine.inOut"}}, 8.92);
{chr(10).join(wave_js)}
tl.fromTo("#b5-title", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:0.24, ease:"back.out(1.5)"}}, 10.88);
tl.fromTo("#b5-pill", {{opacity:0, scale:0.82}}, {{opacity:1, scale:1, duration:0.20, ease:"back.out(1.6)"}}, 11.00);
tl.to("#b5-mic", {{opacity:0, duration:0.08}}, 12.14);

// Beat 6 (flips right on "interesting." @ 13.95s, perfectly centered!)
tl.fromTo("#b6-switch", {{opacity:0}}, {{opacity:1, duration:0.10}}, 12.28);
tl.to("#b6-thumb", {{x:368, backgroundColor:"#2563EB", boxShadow:"0 14px 32px rgba(37,99,235,0.34)", duration:0.28, ease:"back.out(1.4)"}}, 13.95);
tl.to("#b6-l", {{color:"#64748B", duration:0.14}}, 13.95);
tl.to("#b6-r", {{color:"#FFFFFF", duration:0.14}}, 14.00);
tl.fromTo("#b6-ring", {{scale:1.0, opacity:0.85}}, {{scale:1.14, opacity:0, duration:0.46, ease:"power2.out"}}, 13.96);
tl.to("#b6-switch", {{opacity:0, duration:0.08}}, 14.54);

// Beat 7
tl.fromTo("#b7-hud", {{opacity:0, y:18}}, {{opacity:1, y:0, duration:0.22, ease:"expo.out"}}, 14.68);
tl.to("#b7-dot", {{opacity:0.45, duration:0.45, yoyo:true, repeat:9}}, 15.00);
tl.to("#b7-hud", {{opacity:0, y:12, duration:0.12}}, 20.48);

// ★ Beat 8: STRICT reveal AFTER "behavior." finishes @ 23.80s! ★
tl.fromTo("#b8-orbit", {{opacity:0}}, {{opacity:1, duration:0.10}}, 20.88);
{chr(10).join(sat_js)}
tl.to("#b8-teaser", {{opacity:0, y:-14, duration:0.14}}, 23.66);
tl.fromTo("#b8-reveal", {{opacity:0, scale:0.84}}, {{opacity:1, scale:1, duration:0.24, ease:"back.out(1.5)"}}, 23.80);
tl.fromTo("#b8-p1", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.18, ease:"back.out(1.5)"}}, 23.88);
tl.fromTo("#b8-p2", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.18, ease:"back.out(1.5)"}}, 24.00);
tl.fromTo("#b8-p3", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.18, ease:"back.out(1.5)"}}, 24.12);
tl.fromTo("#b8-p4", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.18, ease:"back.out(1.5)"}}, 24.24);
tl.to("#b8-orbit", {{opacity:0, duration:0.08}}, 25.07);

// Beat 10A & 10B
tl.fromTo("#b10-shoe", {{opacity:0}}, {{opacity:1, duration:0.10}}, 26.82);
tl.fromTo("#b10-card", {{rotateY:-18, scale:0.90}}, {{rotateY:6, scale:1.03, duration:0.95, ease:"power1.out"}}, 26.82);
tl.to("#b10-shoe", {{opacity:0, duration:0.08}}, 27.77);

tl.fromTo("#b10-split", {{opacity:0, y:-22}}, {{opacity:1, y:0, duration:0.16}}, 27.85);
tl.to("#st-1", {{opacity:1, backgroundColor:"#2563EB", color:"#FFFFFF", scale:1.05, duration:0.18}}, 29.26);
tl.to("#vid-sh", {{scale:1.08, duration:0.50, ease:"power2.out"}}, 29.26);
tl.to("#st-1", {{opacity:0.45, backgroundColor:"#FFFFFF", color:"#182032", scale:1, duration:0.14}}, 30.60);
tl.to("#st-2", {{opacity:1, backgroundColor:"#2563EB", color:"#FFFFFF", scale:1.05, duration:0.18}}, 30.65);
tl.to("#vid-sh", {{scale:1.22, duration:0.55, ease:"power2.out"}}, 30.65);
tl.to("#st-2", {{opacity:0.45, backgroundColor:"#FFFFFF", color:"#182032", scale:1, duration:0.14}}, 32.30);
tl.to("#st-3", {{opacity:1, backgroundColor:"#2563EB", color:"#FFFFFF", scale:1.05, duration:0.18}}, 32.36);
tl.to("#b10-split", {{opacity:0, duration:0.08}}, 32.92);

// Beat 11
tl.fromTo("#b11-stem", {{opacity:0}}, {{opacity:1, duration:0.10}}, 33.00);
tl.to("#sp1", {{strokeDashoffset:0, duration:0.34}}, 34.32);
tl.fromTo("#sd1", {{opacity:0, attr:{{cx:380, cy:960}}}}, {{opacity:1, attr:{{cx:560, cy:720}}, duration:0.34}}, 34.32);
tl.to("#sd1", {{opacity:0, duration:0.08}}, 34.68);
tl.fromTo("#sn1", {{opacity:0, x:26}}, {{opacity:1, x:0, duration:0.22, ease:"expo.out"}}, 34.48);
tl.to("#sp2", {{strokeDashoffset:0, duration:0.30}}, 34.88);
tl.fromTo("#sd2", {{opacity:0, attr:{{cx:380, cy:960}}}}, {{opacity:1, attr:{{cx:560, cy:960}}, duration:0.30}}, 34.88);
tl.to("#sd2", {{opacity:0, duration:0.08}}, 35.20);
tl.fromTo("#sn2", {{opacity:0, x:26}}, {{opacity:1, x:0, duration:0.22, ease:"expo.out"}}, 35.04);
tl.to("#sp3", {{strokeDashoffset:0, duration:0.34}}, 35.44);
tl.fromTo("#sd3", {{opacity:0, attr:{{cx:380, cy:960}}}}, {{opacity:1, attr:{{cx:560, cy:1200}}, duration:0.34}}, 35.44);
tl.to("#sd3", {{opacity:0, duration:0.08}}, 35.80);
tl.fromTo("#sn3", {{opacity:0, x:26}}, {{opacity:1, x:0, duration:0.22, ease:"expo.out"}}, 35.60);
tl.to("#b11-stem", {{opacity:0, duration:0.08}}, 37.72);

// ★ Beat 12: 3-phase cinematic camera + starburst + cash fountain + toothy grins! ★
tl.fromTo("#b12-sell", {{opacity:0}}, {{opacity:1, duration:0.12}}, 37.80);
tl.fromTo("#b12-cam", {{scale:1.18, x:145}}, {{scale:1.03, x:0, duration:1.75, ease:"power2.inOut"}}, 37.80);
tl.to("#px-ant-w", {{attr:{{r:34}}, opacity:0, duration:0.85, repeat:4, ease:"power1.out"}}, 37.85);
tl.to("#shoe-door", {{attr:{{width:20}}, duration:0.32, ease:"power2.out"}}, 37.90);
tl.fromTo("#seller", {{x:155, y:960}}, {{x:365, duration:1.45, ease:"power1.inOut"}}, 38.00);
tl.to("#seller", {{y:948, duration:0.18, yoyo:true, repeat:5, ease:"sine.inOut"}}, 38.00);
tl.to("#s-leg1", {{y:-14, duration:0.18, yoyo:true, repeat:7, ease:"sine.inOut"}}, 38.00);
tl.to("#s-leg2", {{y:-14, duration:0.18, yoyo:true, repeat:7, ease:"sine.inOut"}}, 38.18);
tl.fromTo("#data-crate", {{x:275, y:1028}}, {{x:485, duration:1.45, ease:"power1.inOut"}}, 38.00);
tl.to("#crate-txt", {{opacity:1, duration:0.20}}, 38.70);
tl.to("#data-crate", {{x:525, y:1018, duration:0.42, ease:"power2.inOut"}}, 39.75);
// Punch in joyfully onto burst + grins!
tl.to("#b12-cam", {{scale:1.11, y:-16, duration:0.85, ease:"power2.out"}}, 40.80);
tl.to("#mw1, #mw2, #mw3, #mw4", {{fill:"#059669", duration:0.22}}, 40.84);
tl.set("#sel-m0, #buy-m0", {{opacity:0}}, 40.82);
tl.to("#sel-grin, #buy-grin, #sp-l, #sp-r", {{opacity:1, duration:0.16}}, 40.82);
tl.to("#seller, #buyer", {{y:948, duration:0.28, yoyo:true, repeat:3, ease:"sine.inOut"}}, 40.90);
{chr(10).join(burst_js)}
{chr(10).join(bill_js)}
tl.fromTo("#mf-note", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:0.26, ease:"back.out(1.5)"}}, 40.88);
tl.to("#b12-sell", {{opacity:0, duration:0.08}}, 42.72);

// Beat 13 & 14
tl.fromTo("#b13-split", {{opacity:0, y:-22}}, {{opacity:1, y:0, duration:0.16}}, 42.80);
tl.fromTo("#b13-phone", {{rotateY:16, scale:0.94}}, {{rotateY:0, scale:1, duration:0.40, ease:"expo.out"}}, 42.80);
tl.to("#b13-split", {{opacity:0, duration:0.08}}, 46.42);

tl.fromTo("#b14-ai", {{opacity:0}}, {{opacity:1, duration:0.12}}, 46.50);
tl.to("#b14-hw", {{opacity:1, duration:0.28}}, 48.24);
{chr(10).join(nn_js)}
tl.fromTo("#ai-workers", {{opacity:0, y:36}}, {{opacity:1, y:0, duration:0.42, ease:"expo.out"}}, 49.55);
tl.fromTo("#ai-bar-wrap", {{opacity:0}}, {{opacity:1, duration:0.22}}, 49.65);
tl.to("#ai-bar-fill", {{width:"94%", duration:2.35, ease:"power2.inOut"}}, 49.70);
{chr(10).join(pct_js)}
tl.to("#w1", {{y:1068, duration:0.32, yoyo:true, repeat:5}}, 49.75);
tl.to("#w2", {{y:1064, duration:0.28, yoyo:true, repeat:6}}, 49.85);
tl.to("#w3", {{y:1068, duration:0.32, yoyo:true, repeat:5}}, 49.95);
tl.to("#w2-ping", {{attr:{{r:38}}, opacity:0.85, duration:0.55, repeat:3, ease:"power1.out"}}, 50.10);
tl.fromTo("#ai-pred", {{opacity:0, scale:0.78, y:20}}, {{opacity:1, scale:1, y:0, duration:0.36, ease:"back.out(1.6)"}}, 52.18);
tl.to("#b14-ai", {{opacity:0, duration:0.08}}, 53.87);

// Post-CUT2 beats (shifted cleanly by -D2!)
tl.fromTo("#b15-mid", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.20, ease:"expo.out"}}, {p2(55.60):.3f});
tl.to("#b15-mid", {{opacity:0, duration:0.10}}, {p2(57.75):.3f});
tl.fromTo("#b15-dual", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.20, ease:"expo.out"}}, {p2(58.62):.3f});
tl.fromTo("#b15-strike", {{scaleX:0}}, {{scaleX:1, duration:0.22, ease:"power3.out"}}, {p2(59.08):.3f});
tl.to("#b15-dual", {{opacity:0, duration:0.10}}, {p2(60.05):.3f});

tl.fromTo("#b16-split", {{opacity:0, y:-22}}, {{opacity:1, y:0, duration:0.16}}, {p2(60.15):.3f});
tl.fromTo("#b16-phone", {{rotateY:-16, scale:0.94}}, {{rotateY:0, scale:1, duration:0.40, ease:"expo.out"}}, {p2(60.15):.3f});
tl.fromTo("#b16-pred", {{opacity:0, scale:0.82}}, {{opacity:1, scale:1, duration:0.24, ease:"back.out(1.5)"}}, {p2(61.26):.3f});
tl.to("#b16-split", {{opacity:0, duration:0.08}}, {p2(63.02):.3f});

// ★ Beat 17: Pull-back camera from Meta HQ Brain -> 4 Churning Factories + Shockwave! ★
tl.fromTo("#b17-fac", {{opacity:0}}, {{opacity:1, duration:0.12}}, {p2(63.10):.3f});
tl.fromTo("#b17-cam", {{scale:1.24, y:80}}, {{scale:1.0, y:0, duration:1.85, ease:"expo.out"}}, {p2(63.10):.3f});
tl.to("#fw1, #fw1b, #led1", {{fill:"#FDE047", duration:0.20}}, {p2(63.38):.3f});
tl.to("#fw2, #fw2b, #led2", {{fill:"#FDE047", duration:0.20}}, {p2(63.68):.3f});
tl.to("#fw3, #fw3b, #led3", {{fill:"#FDE047", duration:0.20}}, {p2(63.98):.3f});
tl.to("#fw4, #fw4b, #led4", {{fill:"#FDE047", duration:0.20}}, {p2(64.28):.3f});
tl.to("#sm1a, #sm2a, #sm3a, #sm4a", {{attr:{{cy:-124, r:26}}, opacity:0.08, duration:1.10, repeat:3, ease:"power1.out"}}, {p2(63.20):.3f});
tl.to("#sm1b, #sm2b, #sm3b, #sm4b", {{attr:{{cy:-148, r:20}}, opacity:0.05, duration:1.25, repeat:2, ease:"power1.out"}}, {p2(63.55):.3f});
tl.to("#sm1c, #sm2c, #sm3c, #sm4c", {{attr:{{cy:-168, r:16}}, opacity:0.04, duration:1.35, repeat:2, ease:"power1.out"}}, {p2(63.85):.3f});
tl.to("#br-wave1", {{attr:{{r:152}}, opacity:0.0, duration:1.20, repeat:3, ease:"power1.out"}}, {p2(63.20):.3f});
tl.to("#br-wave2", {{attr:{{r:190}}, opacity:0.0, duration:1.35, repeat:2, ease:"power1.out"}}, {p2(64.55):.3f});
tl.to("#br-syn", {{stroke:"#FDE047", duration:0.18, yoyo:true, repeat:5}}, {p2(64.65):.3f});
tl.fromTo("#ll-spark", {{opacity:0}}, {{opacity:1, duration:0.20, yoyo:true, repeat:3}}, {p2(66.35):.3f});
tl.to("#b17-cam", {{scale:1.06, duration:0.75, ease:"power2.out"}}, {p2(66.20):.3f});
{chr(10).join(br_rays_js)}
tl.to("#eq1", {{scaleY:1.8, transformOrigin:"50% 100%", duration:0.35, yoyo:true, repeat:9}}, {p2(63.20):.3f});
tl.to("#eq2", {{scaleY:0.5, transformOrigin:"50% 100%", duration:0.28, yoyo:true, repeat:12}}, {p2(63.25):.3f});
tl.to("#eq3", {{scaleY:1.9, transformOrigin:"50% 100%", duration:0.32, yoyo:true, repeat:10}}, {p2(63.30):.3f});
tl.to("#eq4", {{scaleY:0.6, transformOrigin:"50% 100%", duration:0.30, yoyo:true, repeat:11}}, {p2(63.35):.3f});
{chr(10).join(pkt_js)}
tl.to("#b17-fac", {{opacity:0, duration:0.08}}, {p2(67.52):.3f});

// Beat 18A & 18B
tl.fromTo("#b18-mid", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:0.22, ease:"expo.out"}}, {p2(70.25):.3f});
tl.to("#b18-mid", {{opacity:0, duration:0.12}}, {p2(73.68):.3f});
tl.fromTo("#b18-badge", {{opacity:0, scale:0.84}}, {{opacity:1, scale:1, duration:0.24, ease:"back.out(1.6)"}}, {p2(73.88):.3f});
tl.to("#b18-badge", {{opacity:0, duration:0.12}}, {p2(77.08):.3f});

tl.fromTo("#b18-end", {{opacity:0}}, {{opacity:1, duration:0.18}}, {p2(77.25):.3f});
tl.fromTo("#b18-card", {{rotateY:-20, rotateX:8, scale:0.88, opacity:0}}, {{rotateY:0, rotateX:0, scale:1, opacity:1, duration:0.44, ease:"expo.out"}}, {p2(77.28):.3f});
tl.to("#cta-btn", {{scale:0.91, duration:0.09, ease:"power2.in"}}, {p2(77.96):.3f});
tl.to("#cta-btn", {{scale:1.06, backgroundColor:"#059669", boxShadow:"0 18px 44px rgba(5,150,105,0.42)", duration:0.20, ease:"back.out(1.8)"}}, {p2(78.05):.3f});
tl.set("#cta-lbl", {{textContent:"Following ✓"}}, {p2(78.06):.3f});
tl.fromTo("#cta-ring", {{scale:0.96, opacity:0.9}}, {{scale:1.28, opacity:0, duration:0.48, ease:"power2.out"}}, {p2(78.06):.3f});
tl.to("#cta-btn", {{scale:1.0, duration:0.16}}, {p2(78.25):.3f});
tl.fromTo("#cta-save", {{scale:1}}, {{scale:1.22, duration:0.18, yoyo:true, repeat:1, ease:"back.out(1.6)"}}, {p2(78.48):.3f});
tl.set("#save-path", {{fill:"#2563EB"}}, {p2(78.48):.3f});

{chr(10).join(cap_js)}

window.__timelines = window.__timelines || {{}};
window.__timelines["reel-v5"] = tl;
</script>
</body>
</html>
"""

out_html = os.path.join(PROJ, "index.html")
with open(out_html, "w", encoding="utf-8") as f:
    f.write(page_html)
print(f"WROTE V5 {out_html} ({len(page_html):,} bytes, {len(cap_html)} caption groups, {len(cam_pts)} face-track keys, DUR={DUR:.2f}s)")
