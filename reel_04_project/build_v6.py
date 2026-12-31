"""
Generate V6 FINAL MASTER (reel_04_project/index.html):
- Reads exact zero-drift timeline mapping from assets/v6_timeline_map.json (produced by build_media_v6.py)
- NO fade-in, NO fade-out curtain (clean instant hook on frame 1, clean hold on CTA end card!)
- Unified #F6F7FA editorial aesthetic (#0E172E dark navy strictly for Beat 14 Algorithm climax)
- 2-font caption system (Archivo + InstrumentSerif italic accents), bright upcoming words (0.85 opacity)
- Uses speaker_v6_graded.mp4 (single-pass cinema grade + denoise + sharp + cuts + dynamic pacing!)
- Uses mix_v6_with_bgm.wav (auto-leveled BGM bed, +22-26 dB SNR during ALL speech, light airy "fahh"!)
- 4 DEEPLY UPGRADED flagship animations:
    1. Beat 3  — Split-screen Two Friends Talking (camera track, speech rings, pocket Wi-Fi link,
                 sneaker arc with ghost trails, glowing lightbulb, "Wait—I want those!" + whip-slide!)
    2. Beat 12 — Data & Ads: The Deal (rooftop Pixel dish, conveyor belt, sliding door, walking Seller,
                 crate intake lock, 3-beat screen shake, 46-PIECE FULL-SCREEN MONEY EXPLOSION + depth parallax!)
    3. Beat 14 — Meta's Algorithm (3D cyber grid, input tags, 4->5->4 firing neural net, camera tilt down
                 to 3 hero + 2 background articulated AI workers, scanning beam, alpha sneaker chamber, 96% MATCH!)
    4. Beat 17 — Data Factories -> Meta HQ Landlord (iconic top-hat monocled handlebar-mustache Landlord
                 with white-gloved cane & beckoning arm, liftable glowing brain dome, spinning vault dial,
                 4 sawtooth factories with rotating gears & icons, exact cubic Bezier S-pipes, 12-ray burst!)
"""
import html, json, math, os, re

PROJ = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project"
MAP = json.load(open(os.path.join(PROJ, "assets", "v6_timeline_map.json"), encoding="utf-8"))

SPEAKER_DUR = MAP["speaker_dur"]
DUR = MAP["total_dur"]
SEGS = MAP["segments"]

def M(t_raw):
    for sg in SEGS:
        if sg["raw_s"] <= t_raw <= sg["raw_e"]:
            return round(sg["out_s"] + (t_raw - sg["raw_s"]) / sg["eff_spd"], 3)
    best, bd = 0.0, 1e9
    for sg in SEGS:
        for er, eo in [(sg["raw_s"], sg["out_s"]), (sg["raw_e"], sg["out_e"])]:
            if abs(t_raw - er) < bd:
                bd, best = abs(t_raw - er), eo
    return round(best, 3)

def cbez(p0, p1, p2p, p3, steps=10):
    pts = []
    for k in range(steps + 1):
        t = k / steps
        mt = 1 - t
        pts.append((
            round(mt**3*p0[0] + 3*mt**2*t*p1[0] + 3*mt*t**2*p2p[0] + t**3*p3[0], 1),
            round(mt**3*p0[1] + 3*mt**2*t*p1[1] + 3*mt*t**2*p2p[1] + t**3*p3[1], 1),
        ))
    return pts

# Compute EXACT mapped beat boundaries from RAW script timestamps!
B1_END = M(2.15)
B2_S, B2_TAG, B2_E = M(2.18), M(2.88), M(3.40)
B3_S, B3_E = M(3.45), M(5.44)          # Friends split-screen -> whip-slide into IG Ad
B4_S, B4_E = M(5.44), M(8.88)          # IG Ad split-screen (includes fahh @ M(8.46)!)
B5_S, B5_MYTH, B5_E = M(8.92), M(10.88), M(12.22)
B6_S, B6_FLIP, B6_E = M(12.28), M(13.95), M(14.58)
B7_S, B7_E = M(14.68), M(20.52)
B8_S, B8_REV, B8_E = M(20.82), M(23.80), M(25.18)
B10A_S, B10A_E = M(26.78), M(27.85)
B10B_S, B10B_E = M(27.85), M(32.95)
B11_S, B11_E = M(33.00), M(37.76)
B12_S, B12_BURST, B12_E = M(37.80), M(40.78), M(42.76)
B13_S, B13_E = M(42.80), M(46.46)
B14_S, B14_WKR, B14_PRED, B14_E = M(46.50), M(49.15), M(52.10), M(53.95)
B15A_S, B15A_E = M(55.60), M(57.78)
B15B_S, B15B_STK, B15B_E = M(58.50), M(58.95), M(59.40)
B16_S, B16_PRED, B16_E = M(59.65), M(61.05), M(63.28)
B17_S, B17_CLIM, B17_E = M(64.28), M(67.05), M(68.02)
B18A_S, B18A_E = M(69.80), M(73.40)
B18B_S, B18B_E = M(73.55), SPEAKER_DUR - 0.06
CTA_S = SPEAKER_DUR

# Caption grouping from exact mapped words
words = MAP["words"]
groups, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    nxt = words[i+1] if i+1 < len(words) else None
    gap = (nxt["start"] - w["end"]) if nxt else 999
    if len(cur) >= 3 or (len(cur) >= 2 and (gap >= 0.22 or w["text"].endswith((".", ",", "?", "!")))):
        if len(cur) == 1 and gap < 0.22 and nxt:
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
    (0.00, B1_END),
    (B5_S, B5_E),
    (B6_S, B6_E),
    (B8_S, B8_E),
    (B10A_S, B10A_E),
    (B11_S, B11_E),
    (B12_S, B12_E),
    (B14_S, B14_E),
    (B17_S, B17_E),
    (CTA_S, DUR),
]
SPLIT_RANGES = [(B3_S, B4_E), (B10B_S, B10B_E), (B13_S, B13_E), (B16_S, B16_E)]
BADGE_RANGES = [(B7_S, B7_E), (B15A_S, B15B_E), (B18A_S, B18B_E)]

def in_any(t, ranges):
    return any(a <= t <= b for a, b in ranges)

cap_html, cap_js = [], []
for gi, grp in enumerate(groups):
    gs = max(0.05 if gi == 0 else grp[0]["start"], grp[0]["start"] - 0.02)
    ge = grp[-1]["end"] + 0.08
    if gi + 1 < len(groups):
        ge = min(ge, groups[gi+1][0]["start"] - 0.02)
    mid = (gs + ge) / 2
    if in_any(mid, HIDE_RANGES) or ge <= gs + 0.06:
        continue
    for ha, hb in HIDE_RANGES:
        if gs < hb and ge > ha:
            if mid >= hb: gs = max(gs, hb + 0.03)
            elif mid <= ha: ge = min(ge, ha - 0.03)
    if ge <= gs + 0.06:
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
    fade_at = max(gs + 0.08, ge - 0.07)
    cap_js.append(f'tl.fromTo("#cg-{gi}", {{opacity:0, y:12, scale:0.95}}, {{opacity:1, y:0, scale:1, duration:0.11, ease:"power3.out"}}, {gs:.3f});')
    cap_js.append(f'tl.to("#cg-{gi}", {{opacity:0, y:-10, duration:0.07, ease:"power2.in"}}, {fade_at:.3f});')
    for wi, w in enumerate(grp):
        wt = max(gs, min(ge - 0.05, w["start"]))
        cap_js.append(f'tl.fromTo("#w-{gi}-{wi}", {{opacity:0.86, scale:0.98}}, {{opacity:1, scale:1.06, duration:0.06, ease:"power2.out"}}, {wt:.3f});')
        cap_js.append(f'tl.to("#w-{gi}-{wi}", {{scale:1.0, duration:0.08, ease:"power2.out"}}, {wt+0.07:.3f});')
    cap_js.append(f'tl.set("#cg-{gi}", {{opacity:0, visibility:"hidden"}}, {ge:.3f});')

# Face-track camera rig (unified transformOrigin:"50% 0%" across 0..B4_E for ZERO jump!)
cam_pts, last_t = [], -1
for s in MAP["face_samples"]:
    mt = s["t"]
    if mt - last_t < 0.60 or mt > SPEAKER_DUR - 0.4:
        continue
    if in_any(mt, [(B1_END-0.1, B4_E+0.1), (B8_S-0.1, B8_E+0.1), (B10A_S-0.1, B14_E+0.1), (B16_S-0.1, B17_E+0.1), (B18A_S-0.1, DUR)]):
        continue
    dx = max(-24, min(24, round((0.50 - s["cx"]) * 1080 * 0.24, 1)))
    dy = max(-14, min(14, round((0.35 - s["cy"]) * 1920 * 0.16, 1)))
    cam_pts.append((round(mt, 2), dx, dy))
    last_t = mt

cam_js = [
    'tl.set("#cam-rig", {scale:1.13, x:0, y:-158, transformOrigin:"50% 0%"}, 0);',
    f'tl.to("#cam-rig", {{scale:1.16, y:-183, duration:{max(0.5, B1_END-0.06):.2f}, ease:"power1.inOut"}}, 0.04);',
    f'tl.to("#cam-rig", {{scale:1.11, x:28, y:-121, duration:0.26, ease:"power3.out"}}, {B2_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.11, x:24, y:-119, duration:0.65, ease:"sine.inOut"}}, {B2_S+0.26:.3f});',
    f'tl.to("#cam-rig", {{scale:1.13, x:0, y:-158, duration:0.18, ease:"power2.out"}}, {B3_S-0.22:.3f});',
    # Push speaker smoothly down while Friends split-screen slides in from top -> face DEAD-CENTER!
    f'tl.to("#cam-rig", {{scale:1.10, x:-40, y:695, duration:0.38, ease:"expo.out"}}, {B3_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.11, x:-18, y:685, duration:{max(1.0, B4_E-B3_S-0.42):.2f}, ease:"none"}}, {B3_S+0.39:.3f});',
    f'tl.set("#cam-rig", {{scale:1.13, x:0, y:-48, transformOrigin:"50% 44%"}}, {B7_S-0.04:.3f});',
]
for t, dx, dy in cam_pts:
    if B7_S <= t <= B7_E - 0.1:
        cam_js.append(f'tl.to("#cam-rig", {{x:{dx}, y:{dy-48:.1f}, duration:0.52, ease:"sine.inOut"}}, {t:.2f});')
cam_js += [
    f'tl.set("#cam-rig", {{scale:1.15, x:0, y:-50, transformOrigin:"50% 44%"}}, {B8_E:.3f});',
    f'tl.set("#cam-rig", {{scale:1.10, x:-32, y:695, transformOrigin:"50% 0%"}}, {B10B_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.11, x:-20, y:688, duration:{max(0.5, B10B_E-B10B_S-0.05):.2f}, ease:"none"}}, {B10B_S:.3f});',
    f'tl.set("#cam-rig", {{scale:1.10, x:-32, y:695, transformOrigin:"50% 0%"}}, {B13_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.11, x:-20, y:688, duration:{max(0.5, B13_E-B13_S-0.05):.2f}, ease:"none"}}, {B13_S:.3f});',
    f'tl.set("#cam-rig", {{scale:1.12, x:0, y:-46, transformOrigin:"50% 44%"}}, {B14_E:.3f});',
    f'tl.set("#cam-rig", {{scale:1.18, y:-56, transformOrigin:"50% 44%"}}, {M(55.48):.3f});',
    f'tl.set("#cam-rig", {{scale:1.10, x:-32, y:695, transformOrigin:"50% 0%"}}, {B16_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.11, x:-20, y:688, duration:{max(0.5, B16_E-B16_S-0.05):.2f}, ease:"none"}}, {B16_S:.3f});',
    f'tl.set("#cam-rig", {{scale:1.12, x:0, y:-46, transformOrigin:"50% 44%"}}, {B17_E:.3f});',
    f'tl.to("#cam-rig", {{scale:1.19, y:-58, duration:0.28, ease:"power3.out"}}, {M(71.90):.3f});',
    f'tl.to("#cam-rig", {{scale:1.22, y:-64, duration:{max(1.0, CTA_S-M(72.18)-0.1):.2f}, ease:"power1.in"}}, {M(72.18):.3f});',
]

# ─── BEAT 3: TWO FRIENDS TALKING (motion arc + ghost trails + camera pan!) ───
shoe_arc = cbez((265, 160), (420, 12), (660, 12), (815, 160), steps=12)
b3_t0, b3_flight = M(3.84), max(0.52, M(4.56) - M(3.84))
seg_b3 = b3_flight / (len(shoe_arc) - 1)
b3_arc_js = [
    f'tl.set("#b3-shoe", {{x:{shoe_arc[0][0]}, y:{shoe_arc[0][1]}, scale:0.78, opacity:0}}, {b3_t0:.3f});',
    f'tl.to("#b3-shoe", {{opacity:1, scale:1.12, duration:0.14}}, {b3_t0:.3f});',
]
b3_trails_svg, b3_trails_js = [], []
for ti in range(3):
    b3_trails_svg.append(f'<circle id="b3-tr-{ti}" cx="265" cy="160" r="{9-ti*2}" fill="{"#F3B23A" if ti%2==0 else "#2563EB"}" opacity="0"/>')
for si in range(1, len(shoe_arc)):
    ts = b3_t0 + (si - 1) * seg_b3
    b3_arc_js.append(f'tl.to("#b3-shoe", {{x:{shoe_arc[si][0]}, y:{shoe_arc[si][1]}, rotation:{-12 + si*2.0:.1f}, duration:{seg_b3:.3f}, ease:"none"}}, {ts:.3f});')
    for ti in range(3):
        idx_p = max(0, si - (ti + 1))
        b3_trails_js.append(f'tl.set("#b3-tr-{ti}", {{attr:{{cx:{shoe_arc[idx_p][0]}, cy:{shoe_arc[idx_p][1]}}}, opacity:{0.72-ti*0.20:.2f}}}, {ts:.3f});')
b3_arc_js.append(f'tl.to("#b3-shoe", {{scale:0.96, duration:0.16, ease:"back.out(1.7)"}}, {b3_t0+b3_flight:.3f});')
b3_trails_js.append(f'tl.to("#b3-tr-0, #b3-tr-1, #b3-tr-2", {{opacity:0, duration:0.14}}, {b3_t0+b3_flight:.3f});')

# ─── BEAT 5: Symmetrical Mic Waveform ───
wave_bars_svg, wave_js = [], []
for wi in range(13):
    bx = 160 + wi * 62
    bh = 44 + (wi % 3) * 34
    by = 760 - bh / 2
    wave_bars_svg.append(f'<rect id="mw-{wi}" x="{bx}" y="{by:.1f}" width="18" height="{bh}" rx="9" fill="#2563EB" opacity="0.26"/>')
    wave_js.append(f'tl.to("#mw-{wi}", {{attr:{{y:{by-34:.1f}, height:{bh+68}}}, opacity:0.52, duration:0.19, yoyo:true, repeat:5, ease:"sine.inOut"}}, {B5_S+0.03+(wi%4)*0.06:.3f});')
    wave_js.append(f'tl.to("#mw-{wi}", {{attr:{{y:756, height:8}}, fill:"#E04A2F", opacity:0.32, duration:0.20, ease:"power3.out"}}, {B5_MYTH:.3f});')

# ─── BEAT 8: TRUE Curved Ellipse Orbit (non-overlapping tiny epsilon) ───
sat_js = []
n_orb = 24
orb_t0, orb_t1 = B8_S + 0.08, B8_E - 0.12
dt_o = (orb_t1 - orb_t0) / n_orb
for oi in range(n_orb + 1):
    frac = oi / n_orb
    ang = math.pi + frac * (math.pi * 1.85)
    ox, oy = round(540 + 390 * math.cos(ang), 1), round(960 + 250 * math.sin(ang), 1)
    ot = orb_t0 + frac * (orb_t1 - orb_t0)
    if oi == 0:
        sat_js.append(f'tl.set("#b8-sat", {{attr:{{cx:{ox}, cy:{oy}}}, opacity:0}}, {ot:.3f});')
        sat_js.append(f'tl.to("#b8-sat", {{opacity:1, duration:0.14}}, {ot:.3f});')
    else:
        sat_js.append(f'tl.to("#b8-sat", {{attr:{{cx:{ox}, cy:{oy}}}, duration:{max(0.02, dt_o-0.004):.3f}, ease:"none"}}, {ot:.3f});')

# ─── ★★★ BEAT 12: 46-PIECE FULL-SCREEN MONEY EXPLOSION (top to bottom, parallax depth!) ★★★ ───
cash_svg, cash_js = [], []
burst_t = B12_BURST
# Deterministic golden-angle spread across the ENTIRE 1080×1920 frame!
for i in range(46):
    # Mix bills, big foreground bills, gold coins, and golden diamond confetti
    layer = "fg" if i >= 36 else ("mid" if i >= 14 else "bg")
    ang = (i * 2.39996) + 0.15
    rad = 260 + (i % 7) * 125 + (180 if layer == "fg" else 0)
    tx = int(round(max(-510, min(510, math.cos(ang) * rad))))
    ty = int(round(max(-860, min(880, math.sin(ang) * (rad * 1.35)))))
    rot = int(((i * 57) % 180) - 90)
    end_y = ty + (240 if i % 3 != 0 else -90)
    sc_end = 1.48 if layer == "fg" else (1.02 if layer == "mid" else 0.72)
    kind = i % 3
    if kind == 0:  # Emerald $100 Bill
        cash_svg.append(
            f'<g id="mc-{i}" opacity="0"><rect x="498" y="836" width="84" height="46" rx="7" fill="#059669" stroke="#182032" stroke-width="3.5"/>'
            f'<rect x="505" y="843" width="70" height="32" rx="4" fill="#10B981" stroke="#ECFDF5" stroke-width="1.5"/>'
            f'<circle cx="540" cy="859" r="11" fill="#ECFDF5" stroke="#182032" stroke-width="2"/>'
            f'<text x="540" y="865" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="16" fill="#182032">$</text></g>'
        )
    elif kind == 1:  # Gold Coin
        cash_svg.append(
            f'<g id="mc-{i}" opacity="0"><circle cx="540" cy="859" r="24" fill="#F3B23A" stroke="#182032" stroke-width="3.5"/>'
            f'<circle cx="540" cy="859" r="18" fill="#FDE047" stroke="#D97706" stroke-width="2"/>'
            f'<text x="540" y="868" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="25" fill="#182032">$</text></g>'
        )
    else:  # Gold/Blue Confetti Diamond or Fat Stack!
        if i % 6 == 2:
            cash_svg.append(
                f'<g id="mc-{i}" opacity="0"><rect x="496" y="840" width="88" height="38" rx="6" fill="#047857" stroke="#182032" stroke-width="3.5"/>'
                f'<rect x="530" y="840" width="20" height="38" fill="#F3B23A" stroke="#182032" stroke-width="2.5"/></g>'
            )
        else:
            col = "#FDE047" if i % 2 == 0 else "#2563EB"
            cash_svg.append(
                f'<g id="mc-{i}" opacity="0"><polygon points="540,841 554,859 540,877 526,859" fill="{col}" stroke="#182032" stroke-width="2.5"/></g>'
            )
    dly = burst_t + (i % 12) * 0.022
    cash_js.append(f'tl.fromTo("#mc-{i}", {{opacity:0, x:0, y:0, scale:0.28, rotation:0}}, {{opacity:1, x:{tx}, y:{ty}, scale:{sc_end:.2f}, rotation:{rot}, duration:0.50, ease:"power3.out"}}, {dly:.3f});')
    cash_js.append(f'tl.to("#mc-{i}", {{y:{end_y}, rotation:{rot+(42 if i%2==0 else -42)}, duration:1.05, ease:"power1.in"}}, {dly+0.52:.3f});')

# 16-ray full-bleed radial starburst!
burst_svg, burst_js = [], []
for bi in range(16):
    ang = (bi / 16.0) * math.pi * 2
    x1, y1 = round(540 + 48 * math.cos(ang), 1), round(859 + 48 * math.sin(ang), 1)
    x2, y2 = round(540 + 620 * math.cos(ang), 1), round(859 + 620 * math.sin(ang), 1)
    col = "#F3B23A" if bi % 2 == 0 else "#2563EB"
    burst_svg.append(f'<line id="brs-{bi}" x1="{x1}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{col}" stroke-width="6" stroke-linecap="round" opacity="0"/>')
    burst_js.append(f'tl.fromTo("#brs-{bi}", {{opacity:0, attr:{{x2:{x1}, y2:{y1}}}}}, {{opacity:0.58, attr:{{x2:{x2}, y2:{y2}}}, duration:0.36, ease:"power3.out"}}, {burst_t:.3f});')
    burst_js.append(f'tl.to("#brs-{bi}", {{opacity:0, duration:0.55}}, {burst_t+0.42:.3f});')

# ─── ★★★ BEAT 14: DEEP NEURAL NET + 5-BOT CONTROL ROOM ★★★ ───
nn_layers = [[(190, 385 + i * 74) for i in range(4)], [(540, 352 + i * 66) for i in range(5)], [(890, 385 + i * 74) for i in range(4)]]
nn_lines_svg, nn_halos_svg, nn_nodes_svg, nn_pulses_svg, nn_js = [], [], [], [], []
li, pi_n = 0, 0
for a_i, (ax, ay) in enumerate(nn_layers[0]):
    for b_i, (bx, by) in enumerate(nn_layers[1]):
        nn_lines_svg.append(f'<line id="nl-{li}" x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" stroke="#60A5FA" stroke-width="2.5" opacity="0.24"/>')
        if (a_i + b_i) % 2 == 0:
            t0 = B14_S + 0.16 + (li % 6) * 0.12
            nn_js.append(f'tl.to("#nl-{li}", {{opacity:0.95, stroke:"#F3B23A", strokeWidth:4.2, duration:0.15}}, {t0:.2f});')
            nn_js.append(f'tl.to("#nl-{li}", {{opacity:0.28, stroke:"#60A5FA", strokeWidth:2.5, duration:0.28}}, {t0+0.17:.2f});')
            if pi_n < 10:
                nn_pulses_svg.append(f'<circle id="np-{pi_n}" cx="{ax}" cy="{ay}" r="7.5" fill="#FDE047" opacity="0"/>')
                nn_js.append(f'tl.fromTo("#np-{pi_n}", {{attr:{{cx:{ax}, cy:{ay}}}, opacity:0}}, {{attr:{{cx:{bx}, cy:{by}}}, opacity:1, duration:0.28, ease:"power1.inOut", repeat:2, repeatDelay:0.9}}, {t0:.2f});')
                nn_js.append(f'tl.to("#np-{pi_n}", {{opacity:0, duration:0.12}}, {min(B14_E-0.18, t0+2.68):.2f});')
                pi_n += 1
        li += 1
for b_i, (bx, by) in enumerate(nn_layers[1]):
    for c_i, (cx, cy) in enumerate(nn_layers[2]):
        nn_lines_svg.append(f'<line id="nl-{li}" x1="{bx}" y1="{by}" x2="{cx}" y2="{cy}" stroke="#60A5FA" stroke-width="2.5" opacity="0.24"/>')
        if (b_i + c_i) % 2 == 0:
            t0 = B14_S + 0.90 + (li % 6) * 0.11
            nn_js.append(f'tl.to("#nl-{li}", {{opacity:0.95, stroke:"#F3B23A", strokeWidth:4.2, duration:0.15}}, {t0:.2f});')
            nn_js.append(f'tl.to("#nl-{li}", {{opacity:0.28, stroke:"#60A5FA", strokeWidth:2.5, duration:0.28}}, {t0+0.17:.2f});')
            if pi_n < 18:
                nn_pulses_svg.append(f'<circle id="np-{pi_n}" cx="{bx}" cy="{by}" r="7.5" fill="#FDE047" opacity="0"/>')
                nn_js.append(f'tl.fromTo("#np-{pi_n}", {{attr:{{cx:{bx}, cy:{by}}}, opacity:0}}, {{attr:{{cx:{cx}, cy:{cy}}}, opacity:1, duration:0.28, ease:"power1.inOut", repeat:2, repeatDelay:0.9}}, {t0:.2f});')
                nn_js.append(f'tl.to("#np-{pi_n}", {{opacity:0, duration:0.12}}, {min(B14_E-0.18, t0+2.68):.2f});')
                pi_n += 1
        li += 1
ni = 0
for layer_i, layer in enumerate(nn_layers):
    for x, y in layer:
        col = "#F3B23A" if layer_i == 2 else "#3B82F6"
        nn_halos_svg.append(f'<circle id="nh-{ni}" cx="{x}" cy="{y}" r="22" fill="{col}" opacity="0"/>')
        nn_nodes_svg.append(f'<circle id="nd-{ni}" cx="{x}" cy="{y}" r="16" fill="#0F172A" stroke="{col}" stroke-width="4"/>')
        t0 = B14_S + 0.14 + layer_i * 0.45 + (ni % 4) * 0.07
        nn_js.append(f'tl.to("#nd-{ni}", {{attr:{{r:21}}, fill:"{col}", duration:0.19, ease:"back.out(1.6)"}}, {t0:.2f});')
        nn_js.append(f'tl.to("#nh-{ni}", {{attr:{{r:40}}, opacity:0.32, duration:0.24}}, {t0:.2f});')
        nn_js.append(f'tl.to("#nh-{ni}", {{attr:{{r:28}}, opacity:0.12, duration:0.55, yoyo:true, repeat:3}}, {t0+0.26:.2f});')
        ni += 1

pct_vals = [(0, 0.00), (19, 0.42), (42, 0.88), (68, 1.38), (87, 1.88), (96, 2.38)]
pct_js = [f'tl.set("#ai-pct", {{textContent:"{pv}% MATCH"}}, {B14_WKR+0.12+dt:.2f});' for pv, dt in pct_vals]

# ─── ★★★ BEAT 17: 4 FACTORIES → META HQ LANDLORD (16 packets + 12-ray burst!) ─── ───
pipe_defs = [
    ("#E04A2F", ["CART", "ORDER"],   ((283, 625), (402, 625), (345, 920), (428, 920))),
    ("#2563EB", ["SEARCH", "QUERY"], ((797, 625), (678, 625), (735, 920), (652, 920))),
    ("#059669", ["SITES", "SCROLL"], ((283, 1300), (402, 1300), (345, 1085), (428, 1085))),
    ("#D97706", ["LIKE", "SHARE"],   ((797, 1300), (678, 1300), (735, 1085), (652, 1085))),
]
pipe_paths_svg, pkt_svg, pkt_js = [], [], []
for pi, (col, lbls, (p0, p1, p2p, p3)) in enumerate(pipe_defs):
    d_str = f"M {p0[0]} {p0[1]} C {p1[0]} {p1[1]}, {p2p[0]} {p2p[1]}, {p3[0]} {p3[1]}"
    pipe_paths_svg.append(f'<path d="{d_str}" fill="none" stroke="rgba(15,23,42,0.12)" stroke-width="24" stroke-linecap="round"/>')
    pipe_paths_svg.append(f'<path d="{d_str}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" opacity="0.90"/>')
    pipe_paths_svg.append(f'<path d="{d_str}" fill="none" stroke="#FFFFFF" stroke-width="2.5" stroke-dasharray="10 14" opacity="0.62"/>')
    samples = cbez(p0, p1, p2p, p3, steps=8)
    for k in range(4):
        lbl = lbls[k % 2]
        bw = 88 if len(lbl) > 4 else 72
        pid = f"pk-{pi}-{k}"
        pkt_svg.append(
            f'<g id="{pid}" opacity="0"><rect x="-{bw//2}" y="-19" width="{bw}" height="38" rx="10" fill="{col}" stroke="#FFFFFF" stroke-width="2.5"/>'
            f'<text x="0" y="6" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="14" fill="#FFFFFF">{lbl}</text></g>'
        )
        ts = B17_S + 0.14 + pi * 0.12 + k * 0.72
        if ts + 0.90 > B17_E:
            continue
        dur_tot = 0.88
        seg = dur_tot / (len(samples) - 1)
        pkt_js.append(f'tl.set("#{pid}", {{x:{samples[0][0]}, y:{samples[0][1]}, opacity:0, scale:0.8}}, {ts:.3f});')
        pkt_js.append(f'tl.to("#{pid}", {{opacity:1, scale:1, duration:0.10}}, {ts:.3f});')
        for si in range(1, len(samples)):
            pkt_js.append(f'tl.to("#{pid}", {{x:{samples[si][0]}, y:{samples[si][1]}, duration:{max(0.02, seg-0.003):.3f}, ease:"none"}}, {ts+(si-1)*seg:.3f});')
        pkt_js.append(f'tl.to("#{pid}", {{opacity:0, scale:0.55, duration:0.14}}, {ts+dur_tot-0.14:.3f});')

br_rays_svg, br_rays_js = [], []
for ri in range(12):
    ang = (ri / 12.0) * math.pi * 2
    x1, y1 = round(540 + 70 * math.cos(ang), 1), round(760 + 70 * math.sin(ang), 1)
    x2, y2 = round(540 + 185 * math.cos(ang), 1), round(760 + 185 * math.sin(ang), 1)
    col = "#F3B23A" if ri % 2 == 0 else "#2563EB"
    br_rays_svg.append(f'<line id="bray-{ri}" x1="{x1}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{col}" stroke-width="5.5" stroke-linecap="round" opacity="0"/>')
    br_rays_js.append(f'tl.fromTo("#bray-{ri}", {{opacity:0, attr:{{x2:{x1}, y2:{y1}}}}}, {{opacity:0.92, attr:{{x2:{x2}, y2:{y2}}}, duration:0.26, ease:"power3.out"}}, {B17_CLIM:.3f});')
    br_rays_js.append(f'tl.to("#bray-{ri}", {{opacity:0, duration:0.32}}, {B17_CLIM+0.32:.3f});')

page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920, initial-scale=1.0" />
<title>narain_karti — Reel 06 MASTER (No Fades + Paced Cuts + Full-Screen Money + Landlord HQ)</title>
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
    background: rgba(15,23,42,0.90); border: 1.5px solid rgba(96,165,250,0.45);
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
<div id="root" data-composition-id="reel-v6" data-width="1080" data-height="1920" data-fps="30" data-duration="{DUR:.2f}">

  <audio id="v6-mix" src="assets/audio/mix_v6_with_bgm.wav" data-start="0" data-duration="{DUR:.2f}"></audio>
  <div id="bot-dark"></div>

  <div id="cam-rig" data-layout-allow-overflow>
    <video id="speaker-base" class="clip" src="assets/video/speaker_v6_graded.mp4"
      muted playsinline data-start="0" data-duration="{SPEAKER_DUR:.2f}"
      style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;"></video>
  </div>

  <!-- BEAT 1: INSTANT HOOK ON FRAME 1 (NO FADE-IN!) -->
  <div id="b1-hook" style="position:absolute;left:70px;right:160px;top:1100px;text-align:center;z-index:30;" data-layout-allow-overlap>
    <div style="font-family:'InstrumentSerif',serif;font-style:italic;font-size:66px;line-height:1.0;color:#FFFFFF;text-shadow:0 6px 26px rgba(0,0,0,0.9);">Is your phone</div>
    <div style="font-family:'Archivo',sans-serif;font-size:90px;font-weight:900;line-height:0.94;letter-spacing:-0.03em;color:#60A5FA;text-shadow:0 0 36px rgba(96,165,250,0.46),0 6px 26px rgba(0,0,0,0.95);">listening?</div>
  </div>

  <!-- BEAT 2: BULB RETICLE LOCK -->
  <div id="b2-bulb" class="ov-hidden" style="position:absolute;left:36px;top:790px;width:210px;height:210px;z-index:30;" data-layout-allow-overlap>
    <svg id="b2-ring" width="210" height="210" viewBox="0 0 210 210">
      <circle cx="105" cy="105" r="82" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="14 10"/>
      <circle cx="105" cy="105" r="96" fill="none" stroke="#60A5FA" stroke-width="3" opacity="0.9"/>
    </svg>
    <div id="b2-tag" class="pill blue" style="position:absolute;left:18px;top:-66px;font-size:26px;padding:10px 26px;opacity:0;">Product</div>
  </div>

  <!-- ★★★ BEAT 3: UPGRADED SPLIT-SCREEN "TWO FRIENDS TALKING" (cam track + speech rings + pocket Wi-Fi + ghost trails + lightbulb!) ★★★ -->
  <div id="b3-talk" class="split-light ov-hidden" data-layout-allow-overlap>
    <div id="b3-cam" style="position:absolute;inset:0;will-change:transform;transform-origin:50% 50%;">
      <div style="position:absolute;left:60px;right:60px;top:128px;text-align:center;">
        <div style="font-family:'Archivo',sans-serif;font-size:44px;font-weight:900;color:var(--ink);">You mention it to a <span style="font-family:'InstrumentSerif',serif;font-style:italic;font-weight:400;color:var(--blue);font-size:56px;">Friend</span></div>
      </div>

      <div style="position:absolute;left:0;top:198px;width:1080px;height:580px;">
        <svg width="1080" height="580" viewBox="0 0 1080 580" style="position:absolute;inset:0;">
          <rect x="0" y="512" width="1080" height="68" fill="#EAEFF6"/>
          <line x1="0" y1="512" x2="1080" y2="512" stroke="#182032" stroke-width="5"/>

          <!-- Hidden pocket Wi-Fi / proximity link between their phones! -->
          <path id="b3-link" d="M 295 436 Q 540 486 785 436" fill="none" stroke="#2563EB" stroke-width="3.5" stroke-dasharray="8 8" opacity="0.5"/>
          <g id="b3-wifi" transform="translate(540, 444)" opacity="0">
            <rect x="-78" y="-18" width="156" height="36" rx="18" fill="#EFF6FF" stroke="#2563EB" stroke-width="2.5"/>
            <text x="0" y="6" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="14" fill="#2563EB">SAME WI-FI</text>
          </g>

          <!-- Dashed thought-transfer arc + glowing ghost trails -->
          <path d="M 265 160 C 420 12, 660 12, 815 160" fill="none" stroke="#2563EB" stroke-width="4.5" stroke-dasharray="12 10" opacity="0.52"/>
          {"".join(b3_trails_svg)}

          <!-- Thought bubble A -->
          <g id="th-a">
            <circle cx="228" cy="264" r="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
            <circle cx="242" cy="236" r="15" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
            <ellipse cx="265" cy="160" rx="108" ry="64" fill="#FFFFFF" stroke="#182032" stroke-width="4.5"/>
            <text x="265" y="168" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="18" fill="#64748B">IDEA</text>
          </g>

          <!-- Thought bubble B (lights blue + mini lightbulb above!) -->
          <g id="th-b">
            <circle cx="852" cy="264" r="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
            <circle cx="838" cy="236" r="15" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
            <ellipse id="th-b-el" cx="815" cy="160" rx="108" ry="64" fill="#FFFFFF" stroke="#182032" stroke-width="4.5"/>
          </g>
          <!-- Glowing lightbulb pops above Friend B's head on arrival! -->
          <g id="b3-bulb" transform="translate(815, 62)" opacity="0">
            <circle cx="0" cy="0" r="22" fill="#FDE047" stroke="#182032" stroke-width="3.5"/>
            <rect x="-8" y="18" width="16" height="10" rx="3" fill="#CBD5E1" stroke="#182032" stroke-width="2.5"/>
            <line x1="0" y1="-34" x2="0" y2="-46" stroke="#F3B23A" stroke-width="4.5" stroke-linecap="round"/>
            <line x1="-26" y1="-22" x2="-36" y2="-30" stroke="#F3B23A" stroke-width="4.5" stroke-linecap="round"/>
            <line x1="26" y1="-22" x2="36" y2="-30" stroke="#F3B23A" stroke-width="4.5" stroke-linecap="round"/>
          </g>

          <!-- Speech soundwaves -->
          <path id="sw1" d="M 326 322 Q 354 344 326 366" fill="none" stroke="#2563EB" stroke-width="5.5" stroke-linecap="round" opacity="0"/>
          <path id="sw2" d="M 358 306 Q 400 344 358 382" fill="none" stroke="#2563EB" stroke-width="5" stroke-linecap="round" opacity="0"/>
          <path id="sw3" d="M 390 292 Q 444 344 390 396" fill="none" stroke="#60A5FA" stroke-width="4.5" stroke-linecap="round" opacity="0"/>

          <!-- Floating chat bubbles -->
          <g id="talk-words" opacity="0" transform="translate(425, 276)">
            <rect x="0" y="0" width="230" height="58" rx="18" fill="#2563EB" stroke="#182032" stroke-width="3.5"/>
            <text x="115" y="38" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="24" fill="#FFFFFF">"Check these!"</text>
          </g>
          <g id="fb-reply" opacity="0" transform="translate(465, 348)">
            <rect x="0" y="0" width="248" height="52" rx="16" fill="#FFFFFF" stroke="#2563EB" stroke-width="3.5"/>
            <text x="124" y="34" text-anchor="middle" font-family="Archivo" font-weight="800" font-size="21" fill="#182032">"Ooh I need those!"</text>
          </g>

          <!-- FRIEND A (LEFT) + gesturing arm + pocket phone -->
          <g id="fr-a" transform="translate(155, 286)">
            <rect x="38" y="148" width="26" height="78" rx="11" fill="#182032"/>
            <rect x="78" y="148" width="26" height="78" rx="11" fill="#182032"/>
            <rect x="20" y="64" width="102" height="98" rx="26" fill="#2563EB" stroke="#182032" stroke-width="4.5"/>
            <rect id="fa-arm" x="108" y="78" width="44" height="20" rx="10" fill="#2563EB" stroke="#182032" stroke-width="3.5" transform="rotate(-18 112 88)"/>
            <rect x="34" y="114" width="24" height="36" rx="5" fill="#0F172A" stroke="#60A5FA" stroke-width="2.5"/>
            <circle cx="71" cy="24" r="46" fill="#D4956A" stroke="#182032" stroke-width="4.5"/>
            <path d="M27 14 Q71 -36 115 14 Q98 -8 71 -8 Q44 -8 27 14 Z" fill="#182032"/>
            <circle cx="86" cy="18" r="5" fill="#182032"/>
            <ellipse id="fa-mouth" cx="95" cy="40" rx="11" ry="8" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
          </g>

          <!-- FRIEND B (RIGHT) + pocket phone + excited reaction -->
          <g id="fr-b" transform="translate(783, 286)">
            <rect x="38" y="148" width="26" height="78" rx="11" fill="#182032"/>
            <rect x="78" y="148" width="26" height="78" rx="11" fill="#182032"/>
            <rect x="20" y="64" width="102" height="98" rx="26" fill="#E04A2F" stroke="#182032" stroke-width="4.5"/>
            <rect x="84" y="114" width="24" height="36" rx="5" fill="#0F172A" stroke="#60A5FA" stroke-width="2.5"/>
            <circle cx="71" cy="24" r="46" fill="#E8BA92" stroke="#182032" stroke-width="4.5"/>
            <path d="M27 14 Q71 -36 115 14 Q98 -8 71 -8 Q44 -8 27 14 Z" fill="#182032"/>
            <circle id="fb-eye" cx="56" cy="18" r="5" fill="#182032"/>
            <path id="fb-m0" d="M44 38 Q58 50 74 38" fill="none" stroke="#182032" stroke-width="4" stroke-linecap="round"/>
            <path id="fb-spark" d="M112 -30 L116 -16 L130 -12 L116 -8 L112 6 L108 -8 L94 -12 L108 -16 Z" fill="#F3B23A" stroke="#182032" stroke-width="2.5" opacity="0"/>
          </g>
        </svg>

        <img id="b3-shoe" src="assets/gen/real_sneaker_alpha.png" alt="" style="position:absolute;left:-76px;top:-38px;width:152px;height:76px;object-fit:contain;opacity:0;filter:drop-shadow(0 14px 20px rgba(37,99,235,0.38));"/>
      </div>
    </div>
  </div>

  <!-- BEAT 4: SPLIT #1 REAL INSTA AD (TWO-STAGE PHONE NUMBER BLUR!) -->
  <div id="b4-split1" class="split-light ov-hidden" data-layout-allow-overlap>
    <div id="b4-phone" class="phone-light">
      <video id="vid-ig1" class="clip" src="assets/video/insta_feed_v4_blurred.mp4" muted playsinline data-start="{B4_S:.3f}" data-duration="{B4_E-B4_S:.3f}"></video>
    </div>
  </div>

  <!-- BEAT 5: MIC OFF SPOTLIGHT -->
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

  <!-- BEAT 6: CONCENTRIC FLIP SWITCH -->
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

  <!-- BEAT 7: COMPACT STATUS PILL -->
  <div id="b7-hud" class="ui-card ov-hidden" style="left:50%;margin-left:-345px;top:1090px;width:690px;padding:16px 34px;z-index:30;display:flex;align-items:center;justify-content:space-between;border-radius:99px;" data-layout-allow-overlap>
    <span style="font-size:30px;font-weight:800;color:var(--ink);">Mic <span style="color:var(--coral);">OFF</span></span>
    <span class="hud-sep"></span>
    <span style="font-size:30px;font-weight:800;color:var(--ink);">Digital Data <span id="b7-dot" style="color:var(--blue);">ON ●</span></span>
  </div>

  <!-- BEAT 8: ORBITAL DIGITAL BEHAVIOR (STRICT post-spoken reveal!) -->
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
        <video id="vid-sh" class="clip" src="assets/video/shoes_v4_blurred.mp4" muted playsinline data-start="{B10B_S:.3f}" data-duration="{B10B_E-B10B_S:.3f}" style="width:100%;height:100%;object-fit:cover;transform-origin:84% 58%;"></video>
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

  <!-- ★★★ BEAT 12: DEEPLY UPGRADED "DATA & ADS: THE DEAL" + 46-PIECE FULL-SCREEN MONEY EXPLOSION! ★★★ -->
  <div id="b12-sell" class="paper-bg ov-hidden">
    <div id="b12-cam" class="mg-cam">
      <div style="position:absolute;left:70px;right:70px;top:245px;text-align:center;z-index:4;">
        <div style="font-family:'Archivo',sans-serif;font-size:54px;font-weight:900;color:var(--ink);letter-spacing:-0.025em;">Data &amp; Ads: <span style="font-family:'InstrumentSerif',serif;font-style:italic;font-weight:400;color:var(--blue);font-size:66px;">The Deal</span></div>
      </div>

      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        <rect x="0" y="1215" width="1080" height="705" fill="#EAEFF6"/>
        <line x1="0" y1="1215" x2="1080" y2="1215" stroke="#182032" stroke-width="5"/>
        <!-- Crosswalk lane lines -->
        <rect x="370" y="1235" width="60" height="14" rx="4" fill="#CBD5E1"/>
        <rect x="470" y="1235" width="60" height="14" rx="4" fill="#CBD5E1"/>
        <rect x="570" y="1235" width="60" height="14" rx="4" fill="#CBD5E1"/>
        <rect x="670" y="1235" width="60" height="14" rx="4" fill="#CBD5E1"/>

        <!-- 16-ray full-bleed radial starburst -->
        {"".join(burst_svg)}

        <!-- LEFT: SHOE CO. STOREFRONT + PIXEL RADAR + CONVEYOR BELT -->
        <g id="shoe-co">
          <line x1="185" y1="640" x2="185" y2="574" stroke="#182032" stroke-width="5"/>
          <circle cx="185" cy="566" r="11" fill="#2563EB" stroke="#182032" stroke-width="3"/>
          <circle id="px-ant-w" cx="185" cy="566" r="14" fill="none" stroke="#2563EB" stroke-width="3.5" opacity="0.65"/>
          <circle id="px-ant-w2" cx="185" cy="566" r="14" fill="none" stroke="#F3B23A" stroke-width="2.5" opacity="0.5"/>
          <rect x="64" y="654" width="268" height="568" rx="14" fill="#182032" opacity="0.10"/>
          <rect x="52" y="640" width="268" height="575" rx="14" fill="#FFFFFF" stroke="#182032" stroke-width="5"/>
          <rect x="40" y="758" width="292" height="54" rx="8" fill="#E04A2F" stroke="#182032" stroke-width="4.5"/>
          <rect x="88" y="758" width="38" height="54" fill="#FFFFFF"/><rect x="168" y="758" width="38" height="54" fill="#FFFFFF"/><rect x="248" y="758" width="38" height="54" fill="#FFFFFF"/>
          <rect x="70" y="668" width="232" height="62" rx="10" fill="#F3B23A" stroke="#182032" stroke-width="4.5"/>
          <text x="186" y="710" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="32" fill="#182032">SHOE CO.</text>
          <!-- Display window -->
          <rect x="78" y="836" width="216" height="96" rx="10" fill="#EFF6FF" stroke="#182032" stroke-width="3.5"/>
          <path d="M108 908 Q144 866 190 880 Q226 890 264 876 L270 912 L110 916 Z" fill="#059669" stroke="#182032" stroke-width="3.5"/>
          <text x="186" y="862" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="13" fill="#2563EB">PIXEL ACTIVE ●</text>
          <rect x="142" y="965" width="112" height="250" rx="6" fill="#0F172A" stroke="#182032" stroke-width="4.5"/>
          <rect id="shoe-door" x="142" y="965" width="112" height="250" rx="6" fill="#2563EB" stroke="#182032" stroke-width="4"/>
        </g>

        <!-- RIGHT: META ADS SKYSCRAPER + TICKER + 6 PULSING REVENUE WINDOWS -->
        <g id="meta-hq">
          <line x1="894" y1="542" x2="894" y2="492" stroke="#182032" stroke-width="5"/>
          <circle id="meta-top-led" cx="894" cy="484" r="10" fill="#059669" stroke="#182032" stroke-width="3"/>
          <rect x="772" y="556" width="268" height="666" rx="14" fill="#182032" opacity="0.14"/>
          <rect x="760" y="542" width="268" height="673" rx="14" fill="#0F172A" stroke="#182032" stroke-width="5"/>
          <rect x="780" y="572" width="228" height="64" rx="10" fill="#2563EB" stroke="#93C5FD" stroke-width="3.5"/>
          <text x="894" y="616" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="34" fill="#FFFFFF">META ADS</text>
          <g fill="#1E3A8A" stroke="#60A5FA" stroke-width="3">
            <rect id="mw1" x="794" y="668" width="84" height="68" rx="8"/><rect id="mw2" x="910" y="668" width="84" height="68" rx="8"/>
            <rect id="mw3" x="794" y="766" width="84" height="68" rx="8"/><rect id="mw4" x="910" y="766" width="84" height="68" rx="8"/>
            <rect id="mw5" x="794" y="864" width="84" height="68" rx="8"/><rect id="mw6" x="910" y="864" width="84" height="68" rx="8"/>
          </g>
          <rect x="794" y="952" width="200" height="24" rx="6" fill="#0F172A" stroke="#059669" stroke-width="2"/>
          <text id="meta-tk" x="894" y="969" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="13" fill="#6EE7B7">ROAS ▲ +4.2x</text>
          <rect x="838" y="994" width="112" height="221" rx="6" fill="#2563EB" stroke="#93C5FD" stroke-width="3.5"/>
        </g>

        <!-- Impact flash ring on handoff -->
        <circle id="deal-ring" cx="540" cy="1050" r="32" fill="none" stroke="#059669" stroke-width="8" opacity="0"/>

        <!-- Seller walking with swinging legs + dust puff -->
        <g id="s-dust" opacity="0"><circle cx="290" cy="1206" r="14" fill="#CBD5E1"/><circle cx="312" cy="1200" r="10" fill="#E2E8F0"/></g>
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
          <g id="sp-l" opacity="0" transform="translate(122, -26)"><path d="M0 -20 L5 -5 L20 0 L5 5 L0 20 L-5 5 L-20 0 L-5 -5 Z" fill="#F3B23A" stroke="#182032" stroke-width="2.5"/></g>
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
          <g id="sp-r" opacity="0" transform="translate(22, -28)"><path d="M0 -20 L5 -5 L20 0 L5 5 L0 20 L-5 5 L-20 0 L-5 -5 Z" fill="#F3B23A" stroke="#182032" stroke-width="2.5"/></g>
          <rect x="-18" y="88" width="52" height="22" rx="11" fill="#2563EB" stroke="#182032" stroke-width="4"/>
        </g>

        <!-- Top Z-Layer DATA Crate -->
        <g id="data-crate" transform="translate(295, 1028)">
          <rect x="0" y="0" width="98" height="72" rx="12" fill="#F3B23A" stroke="#182032" stroke-width="4.5"/>
          <rect x="10" y="10" width="78" height="52" rx="7" fill="#2563EB" stroke="#182032" stroke-width="3"/>
          <text id="crate-txt" x="49" y="43" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="22" fill="#FFFFFF" opacity="0.28">DATA</text>
        </g>
      </svg>

      <!-- ★ SEPARATE FULL-SCREEN MONEY RAIN OVERLAY (fills ENTIRE 1080×1920 screen!) ★ -->
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;z-index:8;pointer-events:none;">
        {"".join(cash_svg)}
      </svg>

      <div id="mf-note" style="position:absolute;left:60px;right:60px;top:1310px;text-align:center;opacity:0;z-index:12;">
        <span class="pill green" style="font-size:28px;padding:13px 30px;border:3px solid #182032;box-shadow:0 16px 38px rgba(15,23,42,0.18);">Data Signal → Meta · Brands Pay for Ads</span>
      </div>
    </div>
  </div>

  <!-- BEAT 13: SPLIT #3 -->
  <div id="b13-split" class="split-light ov-hidden" data-layout-allow-overlap>
    <div id="b13-phone" class="phone-light">
      <video id="vid-ig2" class="clip" src="assets/video/insta_why_story.mp4" muted playsinline data-start="{B13_S:.3f}" data-duration="{B13_E-B13_S:.3f}"></video>
    </div>
  </div>

  <!-- ★★★ BEAT 14: DEEPLY UPGRADED META'S ALGORITHM (3D GRID + NEURAL NET + 5-BOT CONTROL ROOM + HOLOGRAM!) ★★★ -->
  <div id="b14-ai" class="dark-climax ov-hidden">
    <div id="b14-cam" class="mg-cam">
      <div style="position:absolute;left:60px;right:60px;top:210px;text-align:center;z-index:12;">
        <div style="font-family:'Archivo',sans-serif;font-size:64px;font-weight:900;color:#FFFFFF;">Meta's <span id="b14-hw" style="font-family:'InstrumentSerif',serif;font-style:italic;font-weight:400;color:#F3B23A;font-size:76px;opacity:0.35;">Algorithm</span></div>
      </div>

      <!-- Input tag pills feeding neural net -->
      <div id="ai-inputs" style="position:absolute;left:58px;top:370px;z-index:10;display:flex;flex-direction:column;gap:42px;opacity:0;">
        <span style="font-family:'GeistMono',monospace;font-size:16px;font-weight:800;color:#93C5FD;background:rgba(37,99,235,0.22);border:1.5px solid #60A5FA;padding:6px 12px;border-radius:8px;">SHOES</span>
        <span style="font-family:'GeistMono',monospace;font-size:16px;font-weight:800;color:#93C5FD;background:rgba(37,99,235,0.22);border:1.5px solid #60A5FA;padding:6px 12px;border-radius:8px;">SCROLL</span>
        <span style="font-family:'GeistMono',monospace;font-size:16px;font-weight:800;color:#93C5FD;background:rgba(37,99,235,0.22);border:1.5px solid #60A5FA;padding:6px 12px;border-radius:8px;">CART</span>
        <span style="font-family:'GeistMono',monospace;font-size:16px;font-weight:800;color:#93C5FD;background:rgba(37,99,235,0.22);border:1.5px solid #60A5FA;padding:6px 12px;border-radius:8px;">WISH</span>
      </div>

      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;z-index:2;">
        <!-- 3D cyber perspective grid floor -->
        <g opacity="0.22" stroke="#3B82F6" stroke-width="2">
          <line x1="0" y1="1430" x2="1080" y2="1430"/><line x1="0" y1="1495" x2="1080" y2="1495"/><line x1="0" y1="1585" x2="1080" y2="1585"/><line x1="0" y1="1700" x2="1080" y2="1700"/>
          <line x1="180" y1="1400" x2="0" y2="1920"/><line x1="360" y1="1400" x2="220" y2="1920"/><line x1="540" y1="1400" x2="540" y2="1920"/><line x1="720" y1="1400" x2="860" y2="1920"/><line x1="900" y1="1400" x2="1080" y2="1920"/>
        </g>

        {"".join(nn_lines_svg)}{"".join(nn_halos_svg)}{"".join(nn_nodes_svg)}{"".join(nn_pulses_svg)}

        <!-- Holographic Targeting Chamber Rings around predicted sneaker -->
        <g id="holo-rings" opacity="0">
          <ellipse cx="540" cy="805" rx="225" ry="125" fill="none" stroke="#60A5FA" stroke-width="2.5" stroke-dasharray="14 10"/>
          <ellipse cx="540" cy="805" rx="170" ry="88" fill="none" stroke="#F3B23A" stroke-width="2.5" stroke-dasharray="8 8"/>
        </g>

        <g id="ai-workers" opacity="0">
          <!-- Depth-layer background analyst silhouettes -->
          <g opacity="0.34">
            <rect x="312" y="1210" width="90" height="175" rx="20" fill="#1E3A8A" stroke="#60A5FA" stroke-width="3"/>
            <rect x="328" y="1160" width="58" height="46" rx="16" fill="#0F172A" stroke="#60A5FA" stroke-width="2.5"/>
            <rect x="678" y="1210" width="90" height="175" rx="20" fill="#1E3A8A" stroke="#60A5FA" stroke-width="3"/>
            <rect x="694" y="1160" width="58" height="46" rx="16" fill="#0F172A" stroke="#60A5FA" stroke-width="2.5"/>
          </g>

          <rect x="58" y="1392" width="964" height="22" rx="11" fill="#2563EB" stroke="#93C5FD" stroke-width="2.5"/>

          <!-- HERO BOT 1: SEARCH SCANNER -->
          <g id="w1" transform="translate(104, 1080)">
            <rect x="42" y="218" width="26" height="92" rx="12" fill="#60A5FA" stroke="#0F172A" stroke-width="4"/>
            <rect x="86" y="218" width="26" height="92" rx="12" fill="#60A5FA" stroke="#0F172A" stroke-width="4"/>
            <rect x="24" y="102" width="106" height="130" rx="28" fill="#E2E8F0" stroke="#0F172A" stroke-width="5"/>
            <circle cx="77" cy="164" r="20" fill="#3B82F6"/>
            <rect x="34" y="16" width="86" height="72" rx="24" fill="#1E293B" stroke="#93C5FD" stroke-width="4"/>
            <circle class="bot-eye" cx="62" cy="52" r="8" fill="#38BDF8"/><circle class="bot-eye" cx="92" cy="52" r="8" fill="#38BDF8"/>
            <line x1="77" y1="16" x2="77" y2="-10" stroke="#93C5FD" stroke-width="5"/><circle cx="77" cy="-14" r="9" fill="#F3B23A"/>
            <rect x="118" y="124" width="60" height="22" rx="11" fill="#CBD5E1" stroke="#0F172A" stroke-width="4"/>
            <rect x="150" y="86" width="102" height="60" rx="10" fill="#F3B23A" stroke="#0F172A" stroke-width="4"/>
            <text x="201" y="122" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="16" fill="#0F172A">SEARCH</text>
          </g>

          <!-- HERO BOT 2: MASTER ANALYST -->
          <g id="w2" transform="translate(463, 1080)">
            <circle id="w2-ping" cx="77" cy="-14" r="12" fill="none" stroke="#F3B23A" stroke-width="3.5" opacity="0"/>
            <rect x="42" y="218" width="26" height="92" rx="12" fill="#F3B23A" stroke="#0F172A" stroke-width="4"/>
            <rect x="86" y="218" width="26" height="92" rx="12" fill="#F3B23A" stroke="#0F172A" stroke-width="4"/>
            <rect x="22" y="102" width="110" height="130" rx="30" fill="#2563EB" stroke="#93C5FD" stroke-width="5"/>
            <rect x="48" y="142" width="58" height="40" rx="9" fill="#F3B23A"/>
            <circle id="w2-core" cx="77" cy="162" r="11" fill="#0F172A"/>
            <rect x="34" y="16" width="86" height="72" rx="24" fill="#0F172A" stroke="#F3B23A" stroke-width="4.5"/>
            <circle class="bot-eye" cx="62" cy="52" r="9" fill="#F3B23A"/><circle class="bot-eye" cx="92" cy="52" r="9" fill="#F3B23A"/>
            <line x1="77" y1="16" x2="77" y2="-10" stroke="#F3B23A" stroke-width="5"/><circle cx="77" cy="-14" r="10" fill="#F3B23A"/>
            <rect id="w2-la" x="-24" y="114" width="52" height="22" rx="11" fill="#3B82F6" stroke="#0F172A" stroke-width="4" transform="rotate(-22 2 125)"/>
            <rect id="w2-ra" x="126" y="114" width="52" height="22" rx="11" fill="#3B82F6" stroke="#0F172A" stroke-width="4" transform="rotate(22 152 125)"/>
          </g>

          <!-- HERO BOT 3: CART TELEMETRY -->
          <g id="w3" transform="translate(822, 1080)">
            <rect x="42" y="218" width="26" height="92" rx="12" fill="#059669" stroke="#0F172A" stroke-width="4"/>
            <rect x="86" y="218" width="26" height="92" rx="12" fill="#059669" stroke="#0F172A" stroke-width="4"/>
            <rect x="24" y="102" width="106" height="130" rx="28" fill="#E2E8F0" stroke="#0F172A" stroke-width="5"/>
            <circle cx="77" cy="164" r="20" fill="#059669"/>
            <rect x="34" y="16" width="86" height="72" rx="24" fill="#1E293B" stroke="#6EE7B7" stroke-width="4"/>
            <circle class="bot-eye" cx="62" cy="52" r="8" fill="#6EE7B7"/><circle class="bot-eye" cx="92" cy="52" r="8" fill="#6EE7B7"/>
            <line x1="77" y1="16" x2="77" y2="-10" stroke="#6EE7B7" stroke-width="5"/><circle cx="77" cy="-14" r="9" fill="#6EE7B7"/>
            <rect x="-24" y="124" width="60" height="22" rx="11" fill="#CBD5E1" stroke="#0F172A" stroke-width="4"/>
            <rect x="-92" y="86" width="88" height="60" rx="10" fill="#059669" stroke="#0F172A" stroke-width="4"/>
            <text x="-48" y="122" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="16" fill="#FFFFFF">CART</text>
          </g>

          <!-- Clean converging telemetry beams (center stops strictly at y=1020 above antenna ping!) -->
          <path d="M 310 1135 L 448 962 M 540 1020 L 540 962 M 770 1135 L 632 962" stroke="#F3B23A" stroke-width="4" stroke-dasharray="10 10" opacity="0.82"/>
        </g>
      </svg>

      <div id="ai-pred" style="position:absolute;left:50%;margin-left:-240px;top:695px;width:480px;text-align:center;opacity:0;z-index:8;">
        <img src="assets/gen/real_sneaker_alpha.png" alt="" style="width:100%;height:200px;object-fit:contain;filter:drop-shadow(0 0 32px rgba(243,178,58,0.65));"/>
        <div style="margin-top:10px;"><span class="pill blue" style="font-size:26px;padding:9px 26px;">PREDICTED TO BUY</span></div>
      </div>

      <div id="ai-bar-wrap" style="position:absolute;left:150px;right:150px;top:1452px;opacity:0;z-index:8;text-align:center;">
        <div style="height:24px;border-radius:99px;background:rgba(147,197,253,0.18);overflow:hidden;border:2px solid rgba(147,197,253,0.34);">
          <div id="ai-bar-fill" style="width:0%;height:100%;border-radius:99px;background:linear-gradient(90deg, #3B82F6 0%, #F3B23A 100%);"></div>
        </div>
        <div id="ai-pct" style="font-family:'GeistMono',monospace;font-size:30px;font-weight:800;color:#F3B23A;margin-top:12px;">0% MATCH</div>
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

  <!-- BEAT 16: SPLIT #4 -->
  <div id="b16-split" class="split-light ov-hidden" data-layout-allow-overlap>
    <div id="b16-pred" style="position:absolute;left:0;right:0;top:126px;text-align:center;opacity:0;">
      <span class="pill blue" style="font-size:26px;padding:8px 26px;">Algorithm Predicted</span>
    </div>
    <div id="b16-phone" class="phone-light" style="top:228px;height:552px;">
      <video id="vid-ig3" class="clip" src="assets/video/insta_activity_story.mp4" muted playsinline data-start="{B16_S:.3f}" data-duration="{B16_E-B16_S:.3f}"></video>
    </div>
  </div>

  <!-- ★★★ BEAT 17: 4 CHURNING FACTORIES → ICONIC "META HQ LANDLORD" MOGUL! ★★★ -->
  <div id="b17-fac" class="paper-bg ov-hidden">
    <div id="b17-cam" class="mg-cam">
      <div style="position:absolute;left:70px;right:70px;top:240px;text-align:center;">
        <div style="font-family:'Archivo',sans-serif;font-size:50px;font-weight:900;color:var(--ink);">Data Factories <span style="font-family:'InstrumentSerif',serif;font-style:italic;font-weight:400;color:var(--blue);font-size:64px;">→ Meta HQ</span></div>
      </div>

      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        {"".join(pipe_paths_svg)}
        <circle id="br-wave1" cx="540" cy="760" r="70" fill="none" stroke="#2563EB" stroke-width="4.5" opacity="0.58"/>
        <circle id="br-wave2" cx="540" cy="760" r="70" fill="none" stroke="#F3B23A" stroke-width="4" opacity="0.48"/>
        {"".join(br_rays_svg)}

        <!-- FACTORY 1: SHOPPING -->
        <g id="fac1" transform="translate(65, 480)">
          <rect x="44" y="-38" width="32" height="84" rx="4" fill="#182032"/>
          <circle id="sm1a" cx="60" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/><circle id="sm1b" cx="66" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/><circle id="sm1c" cx="54" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/>
          <g id="gear1" transform="translate(174, -2)"><circle cx="0" cy="0" r="18" fill="#182032"/><circle cx="0" cy="0" r="8" fill="#FFFFFF"/><rect x="-4" y="-24" width="8" height="48" fill="#182032"/><rect x="-24" y="-4" width="48" height="8" fill="#182032"/></g>
          <polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#E04A2F" stroke="#182032" stroke-width="5" stroke-linejoin="round"/>
          <circle id="led1" cx="196" cy="148" r="8" fill="#182032"/>
          <rect id="fw1" x="20" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw1b" x="58" y="50" width="28" height="22" rx="4" fill="#182032"/>
          <rect x="18" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
          <text x="101" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">SHOPPING</text>
        </g>

        <!-- FACTORY 2: SEARCH -->
        <g id="fac2" transform="translate(797, 480)">
          <rect x="142" y="-38" width="32" height="84" rx="4" fill="#182032"/>
          <circle id="sm2a" cx="158" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/><circle id="sm2b" cx="152" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/><circle id="sm2c" cx="164" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/>
          <g id="gear2" transform="translate(44, -2)"><circle cx="0" cy="0" r="18" fill="#182032"/><circle cx="0" cy="0" r="8" fill="#FFFFFF"/><rect x="-4" y="-24" width="8" height="48" fill="#182032"/><rect x="-24" y="-4" width="48" height="8" fill="#182032"/></g>
          <polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#2563EB" stroke="#182032" stroke-width="5" stroke-linejoin="round"/>
          <circle id="led2" cx="22" cy="148" r="8" fill="#182032"/>
          <rect id="fw2" x="130" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw2b" x="168" y="50" width="28" height="22" rx="4" fill="#182032"/>
          <rect x="34" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
          <text x="117" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">SEARCH</text>
        </g>

        <!-- FACTORY 3: WEBSITES -->
        <g id="fac3" transform="translate(65, 1185)">
          <rect x="44" y="-38" width="32" height="84" rx="4" fill="#182032"/>
          <circle id="sm3a" cx="60" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/><circle id="sm3b" cx="66" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/><circle id="sm3c" cx="54" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/>
          <g id="gear3" transform="translate(174, -2)"><circle cx="0" cy="0" r="18" fill="#182032"/><circle cx="0" cy="0" r="8" fill="#FFFFFF"/><rect x="-4" y="-24" width="8" height="48" fill="#182032"/><rect x="-24" y="-4" width="48" height="8" fill="#182032"/></g>
          <polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#059669" stroke="#182032" stroke-width="5" stroke-linejoin="round"/>
          <circle id="led3" cx="196" cy="148" r="8" fill="#182032"/>
          <rect id="fw3" x="20" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw3b" x="58" y="50" width="28" height="22" rx="4" fill="#182032"/>
          <rect x="18" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
          <text x="101" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">WEBSITES</text>
        </g>

        <!-- FACTORY 4: SOCIAL -->
        <g id="fac4" transform="translate(797, 1185)">
          <rect x="142" y="-38" width="32" height="84" rx="4" fill="#182032"/>
          <circle id="sm4a" cx="158" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/><circle id="sm4b" cx="152" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/><circle id="sm4c" cx="164" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/>
          <g id="gear4" transform="translate(44, -2)"><circle cx="0" cy="0" r="18" fill="#182032"/><circle cx="0" cy="0" r="8" fill="#FFFFFF"/><rect x="-4" y="-24" width="8" height="48" fill="#182032"/><rect x="-24" y="-4" width="48" height="8" fill="#182032"/></g>
          <polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#F3B23A" stroke="#182032" stroke-width="5" stroke-linejoin="round"/>
          <circle id="led4" cx="22" cy="148" r="8" fill="#182032"/>
          <rect id="fw4" x="130" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw4b" x="168" y="50" width="28" height="22" rx="4" fill="#182032"/>
          <rect x="34" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
          <text x="117" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">SOCIAL</text>
        </g>

        <!-- ★ ICONIC CENTERPIECE: META HQ LANDLORD MOGUL (gloved cane + beckoning arm + mustache + monocle + top hat + brain!) ★ -->
        <g id="meta-master">
          <!-- Shadow & Skyscraper Body -->
          <rect x="440" y="844" width="214" height="398" rx="22" fill="#182032" opacity="0.16"/>
          <rect x="428" y="830" width="224" height="396" rx="22" fill="#0F172A" stroke="#2563EB" stroke-width="5"/>

          <!-- Left White-Gloved Arm + Golden Data Scepter/Cane! -->
          <g id="ll-left-arm" transform="translate(428, 955)">
            <path d="M0 0 Q-56 12 -64 64" fill="none" stroke="#182032" stroke-width="24" stroke-linecap="round"/>
            <path d="M0 0 Q-56 12 -64 64" fill="none" stroke="#1E3A8A" stroke-width="15" stroke-linecap="round"/>
            <circle cx="-64" cy="64" r="15" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
            <line x1="-64" y1="64" x2="-74" y2="215" stroke="#F3B23A" stroke-width="7" stroke-linecap="round"/>
            <circle cx="-64" cy="58" r="10" fill="#FDE047" stroke="#182032" stroke-width="3"/>
          </g>

          <!-- Right White-Gloved Arm beckoning packets in! -->
          <g id="ll-right-arm" transform="translate(652, 955)">
            <path d="M0 0 Q58 -16 68 -52" fill="none" stroke="#182032" stroke-width="24" stroke-linecap="round"/>
            <path d="M0 0 Q58 -16 68 -52" fill="none" stroke="#1E3A8A" stroke-width="15" stroke-linecap="round"/>
            <circle cx="68" cy="-52" r="15" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/>
          </g>

          <!-- Glowing Mastermind Brain Dome peeking beneath crown -->
          <g transform="translate(540, 760)">
            <path d="M-54 0 C-66 -40 -26 -72 0 -54 C26 -72 66 -40 54 0 C74 28 36 60 0 46 C-36 60 -74 28 -54 0 Z" fill="#60A5FA" stroke="#182032" stroke-width="4.5"/>
            <path id="br-syn" d="M0 -50 V42 M-30 -18 Q-12 -30 0 -10 M30 -18 Q12 -30 0 -10 M-28 18 Q-10 4 0 22 M28 18 Q10 4 0 22" fill="none" stroke="#182032" stroke-width="4.5" stroke-linecap="round"/>
          </g>

          <!-- Landlord Portrait Suite (Tuxedo + Bowtie + Pocket-Watch Chain + Mustache + Monocle + Tiltable Top Hat!) -->
          <g transform="translate(540, 965)">
            <rect x="-86" y="-88" width="172" height="148" rx="16" fill="#1E3A8A" stroke="#F3B23A" stroke-width="4"/>
            <!-- Tuxedo shoulders & white vest & crimson bowtie -->
            <path d="M-66 58 Q0 -6 66 58 Z" fill="#0F172A"/>
            <polygon points="-20,16 0,56 20,16" fill="#FFFFFF"/>
            <polygon points="-16,22 0,29 -16,36" fill="#E04A2F"/><polygon points="16,22 0,29 16,36" fill="#E04A2F"/><circle cx="0" cy="29" r="4.5" fill="#F3B23A"/>
            <!-- Brass pocket-watch chain -->
            <path d="M10 46 Q28 56 44 44" fill="none" stroke="#F3B23A" stroke-width="3"/>
            <!-- Face -->
            <circle cx="0" cy="-12" r="38" fill="#E8BA92" stroke="#182032" stroke-width="4"/>
            <!-- Expressive eyebrows -->
            <path id="ll-brow-l" d="M-24 -30 Q-14 -38 -4 -30" fill="none" stroke="#182032" stroke-width="4" stroke-linecap="round"/>
            <path id="ll-brow-r" d="M4 -30 Q14 -38 24 -30" fill="none" stroke="#182032" stroke-width="4" stroke-linecap="round"/>
            <!-- Eyes + Gold-rimmed Monocle + chain -->
            <circle cx="-13" cy="-20" r="4.5" fill="#182032"/>
            <circle cx="14" cy="-20" r="11" fill="rgba(255,255,255,0.28)" stroke="#F3B23A" stroke-width="3.5"/><circle cx="14" cy="-20" r="4" fill="#182032"/>
            <path d="M25 -16 Q32 4 22 24" fill="none" stroke="#F3B23A" stroke-width="2.5"/>
            <!-- Waxed handlebar mustache -->
            <path d="M-26 -2 Q-12 -10 0 -2 Q12 -10 26 -2 Q18 6 0 2 Q-18 6 -26 -2 Z" fill="#182032"/>
            <!-- Giant toothy mastermind grin! -->
            <path id="ll-grin" d="M-20 4 Q0 28 20 4 Z" fill="#FFFFFF" stroke="#182032" stroke-width="3"/>
            <line x1="-14" y1="11" x2="14" y2="11" stroke="#182032" stroke-width="2"/>
            <!-- Tiltable Silk Top Hat with Gold Band & $ pin! -->
            <g id="ll-hat" transform="translate(0, -48)">
              <rect x="-42" y="-8" width="84" height="14" rx="5" fill="#182032"/>
              <rect x="-30" y="-56" width="60" height="50" rx="5" fill="#182032" stroke="#F3B23A" stroke-width="2.5"/>
              <rect x="-30" y="-20" width="60" height="11" fill="#F3B23A"/>
              <text x="0" y="-32" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="18" fill="#FDE047">$</text>
            </g>
            <path id="ll-spark" d="M28 -36 L32 -25 L43 -21 L32 -17 L28 -6 L24 -17 L13 -21 L24 -25 Z" fill="#FDE047" opacity="0"/>
          </g>

          <!-- Signboard + Ticker + Vault Wheel + Profit Equalizer -->
          <rect x="454" y="1038" width="172" height="48" rx="10" fill="#F3B23A" stroke="#182032" stroke-width="3.5"/>
          <text x="540" y="1072" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="26" fill="#182032">META HQ</text>
          <text x="540" y="1108" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="13" fill="#6EE7B7">LIVE +4.2M/S</text>
          <g id="vault-dial" transform="translate(492, 1166)">
            <circle cx="0" cy="0" r="24" fill="#1E293B" stroke="#F3B23A" stroke-width="4"/>
            <line x1="-18" y1="0" x2="18" y2="0" stroke="#F3B23A" stroke-width="4"/>
            <line x1="0" y1="-18" x2="0" y2="18" stroke="#F3B23A" stroke-width="4"/>
            <circle cx="0" cy="0" r="7" fill="#FDE047"/>
          </g>
          <g transform="translate(534, 1146)">
            <rect id="eq1" x="0" y="18" width="13" height="22" rx="4" fill="#60A5FA"/>
            <rect id="eq2" x="19" y="8" width="13" height="32" rx="4" fill="#F3B23A"/>
            <rect id="eq3" x="38" y="14" width="13" height="26" rx="4" fill="#60A5FA"/>
            <rect id="eq4" x="57" y="4" width="13" height="36" rx="4" fill="#059669"/>
          </g>
        </g>

        {"".join(pkt_svg)}
      </svg>
    </div>
  </div>

  <!-- BEAT 18A + 18B -->
  <div id="b18-mid" class="ui-card ov-hidden" style="left:50%;margin-left:-310px;top:1095px;width:620px;padding:14px 30px;z-index:30;display:flex;align-items:center;justify-content:space-between;border-radius:99px;" data-layout-allow-overlap>
    <span style="font-size:28px;font-weight:800;">Mic <span style="color:var(--coral);">OFF</span></span>
    <span class="hud-sep"></span>
    <span style="font-size:28px;font-weight:800;">Signals <span style="color:var(--blue);">ON ●</span></span>
  </div>
  <div id="b18-badge" class="ov-hidden" style="position:absolute;left:50%;margin-left:-260px;top:1095px;width:520px;text-align:center;z-index:30;" data-layout-allow-overlap>
    <span class="pill blue" style="font-size:32px;padding:12px 32px;">Algorithm &gt; Mic</span>
  </div>

  <!-- BEAT 18B: 3D CTA END CARD (NO FADE-OUT!) -->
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
</div>

<script>
const tl = gsap.timeline({{ paused: true }});

{chr(10).join(cam_js)}

// Beat 1 (starts live & bright on frame 1!)
tl.to("#b1-hook", {{opacity:0, y:-16, duration:0.14, ease:"power2.in"}}, {B1_END-0.14:.3f});

// Beat 2: Bulb reticle
tl.fromTo("#b2-bulb", {{opacity:0, scale:0.80}}, {{opacity:1, scale:1, duration:0.18, ease:"back.out(1.4)"}}, {B2_S:.3f});
tl.to("#b2-ring", {{rotation:52, duration:{max(0.4, B2_E-B2_S):.2f}, ease:"sine.inOut", transformOrigin:"50% 50%"}}, {B2_S:.3f});
tl.fromTo("#b2-tag", {{opacity:0, y:8}}, {{opacity:1, y:0, duration:0.15, ease:"back.out(1.5)"}}, {B2_TAG:.3f});
tl.to("#b2-bulb", {{opacity:0, scale:1.08, duration:0.12, ease:"power2.in"}}, {B2_E-0.10:.3f});

// ★ Beat 3: UPGRADED Split-Screen Two Friends Talking + whip-pan + lightbulb + pocket Wi-Fi! ★
tl.fromTo("#b3-talk", {{opacity:1, y:-830}}, {{opacity:1, y:0, duration:0.38, ease:"expo.out"}}, {B3_S:.3f});
tl.fromTo("#b3-talk", {{borderBottomColor:"#60A5FA"}}, {{borderBottomColor:"#2563EB", duration:0.26, ease:"power2.out"}}, {B3_S+0.34:.3f});
tl.fromTo("#b3-cam", {{scale:1.10, x:65}}, {{scale:1.00, x:0, duration:0.85, ease:"power2.inOut"}}, {B3_S+0.08:.3f});
tl.to("#fa-mouth", {{attr:{{ry:14}}, duration:0.14, yoyo:true, repeat:5, ease:"sine.inOut"}}, {B3_S+0.05:.3f});
tl.to("#fa-arm", {{rotation:8, transformOrigin:"0% 50%", duration:0.24, yoyo:true, repeat:3, ease:"sine.inOut"}}, {B3_S+0.12:.3f});
tl.to("#sw1", {{opacity:0.95, duration:0.14, yoyo:true, repeat:3}}, {B3_S+0.08:.3f});
tl.to("#sw2", {{opacity:0.88, duration:0.14, yoyo:true, repeat:3}}, {B3_S+0.18:.3f});
tl.to("#sw3", {{opacity:0.78, duration:0.14, yoyo:true, repeat:3}}, {B3_S+0.28:.3f});
tl.fromTo("#talk-words", {{opacity:0, scale:0.72}}, {{opacity:1, scale:1, duration:0.20, ease:"back.out(1.6)"}}, {B3_S+0.30:.3f});
tl.fromTo("#b3-wifi", {{opacity:0, scale:0.8}}, {{opacity:1, scale:1, duration:0.22, ease:"back.out(1.6)"}}, {B3_S+0.55:.3f});
{chr(10).join(b3_arc_js)}
{chr(10).join(b3_trails_js)}
tl.to("#th-b-el", {{fill:"#EFF6FF", stroke:"#2563EB", duration:0.20}}, {M(4.56):.3f});
tl.fromTo("#b3-bulb", {{opacity:0, scale:0.4}}, {{opacity:1, scale:1.12, duration:0.20, ease:"back.out(1.8)"}}, {M(4.56):.3f});
tl.fromTo("#fb-reply", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.20, ease:"back.out(1.5)"}}, {M(4.66):.3f});
tl.fromTo("#fb-spark", {{opacity:0}}, {{opacity:1, duration:0.18, yoyo:true, repeat:2}}, {M(4.58):.3f});
tl.to("#fb-eye", {{attr:{{r:7.5}}, duration:0.18, yoyo:true, repeat:1}}, {M(4.56):.3f});
// Seamless edge-to-edge whip-slide into Beat 4 IG Ad!
tl.to("#b3-talk", {{x:-1080, opacity:1, duration:0.30, ease:"power3.inOut"}}, {B4_S-0.11:.3f});
tl.set("#b3-talk", {{opacity:0}}, {B4_S+0.21:.3f});

// Beat 4
tl.fromTo("#b4-split1", {{opacity:1, x:1080}}, {{opacity:1, x:0, duration:0.30, ease:"power3.inOut"}}, {B4_S-0.11:.3f});
tl.fromTo("#b4-phone", {{y:34, rotateY:-16, scale:0.94}}, {{y:0, rotateY:0, scale:1, duration:0.40, ease:"expo.out"}}, {B4_S:.3f});
tl.to("#b4-split1", {{opacity:0, y:-22, duration:0.12}}, {B4_E-0.12:.3f});

// Beat 5
tl.fromTo("#b5-mic", {{opacity:0}}, {{opacity:1, duration:0.10}}, {B5_S:.3f});
tl.fromTo("#b5-tile", {{rotateY:20, scale:0.88}}, {{rotateY:-4, scale:1.0, duration:{max(0.8, B5_E-B5_S-0.2):.2f}, ease:"sine.inOut"}}, {B5_S:.3f});
{chr(10).join(wave_js)}
tl.fromTo("#b5-title", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:0.22, ease:"back.out(1.5)"}}, {B5_MYTH:.3f});
tl.fromTo("#b5-pill", {{opacity:0, scale:0.82}}, {{opacity:1, scale:1, duration:0.19, ease:"back.out(1.6)"}}, {B5_MYTH+0.12:.3f});
tl.to("#b5-mic", {{opacity:0, duration:0.08}}, {B5_E-0.08:.3f});

// Beat 6
tl.fromTo("#b6-switch", {{opacity:0}}, {{opacity:1, duration:0.10}}, {B6_S:.3f});
tl.to("#b6-thumb", {{x:368, backgroundColor:"#2563EB", boxShadow:"0 14px 32px rgba(37,99,235,0.34)", duration:0.26, ease:"back.out(1.4)"}}, {B6_FLIP:.3f});
tl.to("#b6-l", {{color:"#64748B", duration:0.13}}, {B6_FLIP:.3f});
tl.to("#b6-r", {{color:"#FFFFFF", duration:0.13}}, {B6_FLIP+0.04:.3f});
tl.fromTo("#b6-ring", {{scale:1.0, opacity:0.85}}, {{scale:1.15, opacity:0, duration:0.44, ease:"power2.out"}}, {B6_FLIP+0.02:.3f});
tl.to("#b6-switch", {{opacity:0, duration:0.08}}, {B6_E-0.08:.3f});

// Beat 7
tl.fromTo("#b7-hud", {{opacity:0, y:18}}, {{opacity:1, y:0, duration:0.20, ease:"expo.out"}}, {B7_S:.3f});
tl.to("#b7-dot", {{opacity:0.45, duration:0.42, yoyo:true, repeat:8}}, {B7_S+0.25:.3f});
tl.to("#b7-hud", {{opacity:0, y:12, duration:0.11}}, {B7_E-0.12:.3f});

// Beat 8 (STRICT post-spoken reveal!)
tl.fromTo("#b8-orbit", {{opacity:0}}, {{opacity:1, duration:0.10}}, {B8_S:.3f});
{chr(10).join(sat_js)}
tl.to("#b8-teaser", {{opacity:0, y:-14, duration:0.13}}, {B8_REV-0.14:.3f});
tl.fromTo("#b8-reveal", {{opacity:0, scale:0.84}}, {{opacity:1, scale:1, duration:0.22, ease:"back.out(1.5)"}}, {B8_REV:.3f});
tl.fromTo("#b8-p1", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.16, ease:"back.out(1.5)"}}, {B8_REV+0.08:.3f});
tl.fromTo("#b8-p2", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.16, ease:"back.out(1.5)"}}, {B8_REV+0.18:.3f});
tl.fromTo("#b8-p3", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.16, ease:"back.out(1.5)"}}, {B8_REV+0.28:.3f});
tl.fromTo("#b8-p4", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.16, ease:"back.out(1.5)"}}, {B8_REV+0.38:.3f});
tl.to("#b8-orbit", {{opacity:0, duration:0.08}}, {B8_E-0.08:.3f});

// Beat 10A & 10B
tl.fromTo("#b10-shoe", {{opacity:0}}, {{opacity:1, duration:0.10}}, {B10A_S:.3f});
tl.fromTo("#b10-card", {{rotateY:-18, scale:0.90}}, {{rotateY:6, scale:1.03, duration:0.85, ease:"power1.out"}}, {B10A_S:.3f});
tl.to("#b10-shoe", {{opacity:0, duration:0.08}}, {B10A_E-0.08:.3f});

tl.fromTo("#b10-split", {{opacity:0, y:-22}}, {{opacity:1, y:0, duration:0.16}}, {B10B_S:.3f});
tl.to("#st-1", {{opacity:1, backgroundColor:"#2563EB", color:"#FFFFFF", scale:1.05, duration:0.17}}, {M(29.22):.3f});
tl.to("#vid-sh", {{scale:1.08, duration:0.46, ease:"power2.out"}}, {M(29.22):.3f});
tl.to("#st-1", {{opacity:0.45, backgroundColor:"#FFFFFF", color:"#182032", scale:1, duration:0.14}}, {M(30.55):.3f});
tl.to("#st-2", {{opacity:1, backgroundColor:"#2563EB", color:"#FFFFFF", scale:1.05, duration:0.17}}, {M(30.62):.3f});
tl.to("#vid-sh", {{scale:1.22, duration:0.50, ease:"power2.out"}}, {M(30.62):.3f});
tl.to("#st-2", {{opacity:0.45, backgroundColor:"#FFFFFF", color:"#182032", scale:1, duration:0.14}}, {M(32.22):.3f});
tl.to("#st-3", {{opacity:1, backgroundColor:"#2563EB", color:"#FFFFFF", scale:1.05, duration:0.17}}, {M(32.28):.3f});
tl.to("#b10-split", {{opacity:0, duration:0.08}}, {B10B_E-0.08:.3f});

// Beat 11
tl.fromTo("#b11-stem", {{opacity:0}}, {{opacity:1, duration:0.10}}, {B11_S:.3f});
tl.to("#sp1", {{strokeDashoffset:0, duration:0.30}}, {M(34.32):.3f});
tl.fromTo("#sd1", {{opacity:0, attr:{{cx:380, cy:960}}}}, {{opacity:1, attr:{{cx:560, cy:720}}, duration:0.30}}, {M(34.32):.3f});
tl.to("#sd1", {{opacity:0, duration:0.08}}, {M(34.68):.3f});
tl.fromTo("#sn1", {{opacity:0, x:26}}, {{opacity:1, x:0, duration:0.20, ease:"expo.out"}}, {M(34.48):.3f});
tl.to("#sp2", {{strokeDashoffset:0, duration:0.28}}, {M(34.88):.3f});
tl.fromTo("#sd2", {{opacity:0, attr:{{cx:380, cy:960}}}}, {{opacity:1, attr:{{cx:560, cy:960}}, duration:0.28}}, {M(34.88):.3f});
tl.to("#sd2", {{opacity:0, duration:0.08}}, {M(35.22):.3f});
tl.fromTo("#sn2", {{opacity:0, x:26}}, {{opacity:1, x:0, duration:0.20, ease:"expo.out"}}, {M(35.04):.3f});
tl.to("#sp3", {{strokeDashoffset:0, duration:0.30}}, {M(35.44):.3f});
tl.fromTo("#sd3", {{opacity:0, attr:{{cx:380, cy:960}}}}, {{opacity:1, attr:{{cx:560, cy:1200}}, duration:0.30}}, {M(35.44):.3f});
tl.to("#sd3", {{opacity:0, duration:0.08}}, {M(35.80):.3f});
tl.fromTo("#sn3", {{opacity:0, x:26}}, {{opacity:1, x:0, duration:0.20, ease:"expo.out"}}, {M(35.60):.3f});
tl.to("#b11-stem", {{opacity:0, duration:0.08}}, {B11_E-0.08:.3f});

// ★ Beat 12: 3-phase cinema camera + 3-beat screen shake + 46-PIECE FULL-SCREEN MONEY EXPLOSION! ★
tl.fromTo("#b12-sell", {{opacity:0}}, {{opacity:1, duration:0.10}}, {B12_S:.3f});
tl.fromTo("#b12-cam", {{scale:1.24, x:185, y:-10}}, {{scale:1.03, x:0, y:0, duration:1.65, ease:"power2.inOut"}}, {B12_S:.3f});
tl.to("#px-ant-w", {{attr:{{r:38}}, opacity:0, duration:0.80, repeat:4, ease:"power1.out"}}, {B12_S+0.05:.3f});
tl.to("#px-ant-w2", {{attr:{{r:52}}, opacity:0, duration:0.95, repeat:3, ease:"power1.out"}}, {B12_S+0.25:.3f});
tl.to("#shoe-door", {{attr:{{width:18}}, duration:0.30, ease:"power2.out"}}, {B12_S+0.08:.3f});
tl.fromTo("#seller", {{x:155, y:960}}, {{x:368, duration:1.38, ease:"power1.inOut"}}, {B12_S+0.16:.3f});
tl.to("#seller", {{y:946, duration:0.16, yoyo:true, repeat:5, ease:"sine.inOut"}}, {B12_S+0.16:.3f});
tl.to("#s-leg1", {{y:-15, duration:0.16, yoyo:true, repeat:7, ease:"sine.inOut"}}, {B12_S+0.16:.3f});
tl.to("#s-leg2", {{y:-15, duration:0.16, yoyo:true, repeat:7, ease:"sine.inOut"}}, {B12_S+0.32:.3f});
tl.fromTo("#s-dust", {{opacity:0, x:-40}}, {{opacity:0.75, x:30, duration:0.60, yoyo:true, repeat:1}}, {B12_S+0.22:.3f});
tl.fromTo("#data-crate", {{x:275, y:1028}}, {{x:488, duration:1.38, ease:"power1.inOut"}}, {B12_S+0.16:.3f});
tl.to("#crate-txt", {{opacity:1, duration:0.18}}, {B12_S+0.78:.3f});
tl.to("#data-crate", {{x:528, y:1016, duration:0.38, ease:"power2.inOut"}}, {M(39.72):.3f});
// Handoff flash + 3-beat screen shake + full-screen money explosion!
tl.fromTo("#deal-ring", {{attr:{{r:28}}, opacity:0.95}}, {{attr:{{r:185}}, opacity:0, duration:0.46, ease:"power2.out"}}, {burst_t:.3f});
tl.to("#b12-cam", {{scale:1.10, x:-14, y:-8, duration:0.06}}, {burst_t:.3f});
tl.to("#b12-cam", {{x:14, y:10, duration:0.06}}, {burst_t+0.06:.3f});
tl.to("#b12-cam", {{scale:1.00, x:0, y:0, duration:0.42, ease:"expo.out"}}, {burst_t+0.12:.3f});
tl.to("#mw1, #mw2, #mw3, #mw4, #mw5, #mw6", {{fill:"#059669", duration:0.20}}, {burst_t+0.02:.3f});
tl.set("#sel-m0, #buy-m0", {{opacity:0}}, {burst_t:.3f});
tl.to("#sel-grin, #buy-grin, #sp-l, #sp-r", {{opacity:1, duration:0.14}}, {burst_t:.3f});
tl.to("#seller, #buyer", {{y:940, duration:0.24, yoyo:true, repeat:3, ease:"sine.inOut"}}, {burst_t+0.08:.3f});
{chr(10).join(burst_js)}
{chr(10).join(cash_js)}
tl.fromTo("#mf-note", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:0.24, ease:"back.out(1.5)"}}, {burst_t+0.14:.3f});
tl.to("#b12-sell", {{opacity:0, duration:0.08}}, {B12_E-0.08:.3f});

// Beat 13
tl.fromTo("#b13-split", {{opacity:0, y:-22}}, {{opacity:1, y:0, duration:0.16}}, {B13_S:.3f});
tl.fromTo("#b13-phone", {{rotateY:16, scale:0.94}}, {{rotateY:0, scale:1, duration:0.38, ease:"expo.out"}}, {B13_S:.3f});
tl.to("#b13-split", {{opacity:0, duration:0.08}}, {B13_E-0.08:.3f});

// ★ Beat 14: 3-phase cinema camera (Neural Net -> AI Control Room -> Hologram 96% Reveal!) ★
tl.fromTo("#b14-ai", {{opacity:0}}, {{opacity:1, duration:0.12}}, {B14_S:.3f});
tl.fromTo("#b14-cam", {{scale:1.05, y:92}}, {{scale:1.05, y:-70, duration:{max(0.8, B14_WKR-B14_S+0.35):.2f}, ease:"power2.inOut"}}, {B14_S:.3f});
tl.fromTo("#ai-inputs", {{opacity:0, x:-24}}, {{opacity:1, x:0, duration:0.28, ease:"expo.out"}}, {B14_S+0.18:.3f});
tl.to("#b14-hw", {{opacity:1, duration:0.28}}, {M(48.20):.3f});
{chr(10).join(nn_js)}
tl.fromTo("#ai-workers", {{opacity:0, y:42}}, {{opacity:1, y:0, duration:0.38, ease:"expo.out"}}, {B14_WKR:.3f});
tl.fromTo("#ai-bar-wrap", {{opacity:0}}, {{opacity:1, duration:0.20}}, {B14_WKR+0.10:.3f});
tl.to("#ai-bar-fill", {{width:"96%", duration:2.38, ease:"power2.inOut"}}, {B14_WKR+0.12:.3f});
{chr(10).join(pct_js)}
tl.to("#w1", {{y:1066, duration:0.30, yoyo:true, repeat:6}}, {B14_WKR+0.16:.3f});
tl.to("#w2", {{y:1060, duration:0.26, yoyo:true, repeat:7}}, {B14_WKR+0.24:.3f});
tl.to("#w3", {{y:1066, duration:0.30, yoyo:true, repeat:6}}, {B14_WKR+0.32:.3f});
tl.to("#w2-la", {{rotation:12, transformOrigin:"100% 50%", duration:0.36, yoyo:true, repeat:5}}, {B14_WKR+0.20:.3f});
tl.to("#w2-ra", {{rotation:-12, transformOrigin:"0% 50%", duration:0.36, yoyo:true, repeat:5}}, {B14_WKR+0.20:.3f});
tl.to("#w2-core", {{fill:"#FDE047", duration:0.25, yoyo:true, repeat:6}}, {B14_WKR+0.20:.3f});
tl.to("#w2-ping", {{attr:{{r:42}}, opacity:0.88, duration:0.50, repeat:4, ease:"power1.out"}}, {B14_WKR+0.30:.3f});
// Pull back wide -> holographic targeting rings + sneaker prediction reveal!
tl.to("#b14-cam", {{scale:1.00, y:0, duration:0.65, ease:"expo.out"}}, {B14_PRED-0.55:.3f});
tl.fromTo("#holo-rings", {{opacity:0, scale:0.75}}, {{opacity:0.9, scale:1.02, duration:0.38, ease:"back.out(1.5)"}}, {B14_PRED-0.12:.3f});
tl.fromTo("#ai-pred", {{opacity:0, scale:0.72, y:26}}, {{opacity:1, scale:1, y:0, duration:0.34, ease:"back.out(1.7)"}}, {B14_PRED:.3f});
tl.to(".bot-eye", {{fill:"#FDE047", duration:0.18}}, {B14_PRED+0.08:.3f});
tl.to("#b14-ai", {{opacity:0, duration:0.08}}, {B14_E-0.08:.3f});

// Beat 15A + 15B
tl.fromTo("#b15-mid", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.19, ease:"expo.out"}}, {B15A_S:.3f});
tl.to("#b15-mid", {{opacity:0, duration:0.09}}, {B15A_E:.3f});
tl.fromTo("#b15-dual", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.19, ease:"expo.out"}}, {B15B_S:.3f});
tl.fromTo("#b15-strike", {{scaleX:0}}, {{scaleX:1, duration:0.20, ease:"power3.out"}}, {B15B_STK:.3f});
tl.to("#b15-dual", {{opacity:0, duration:0.09}}, {B15B_E:.3f});

// Beat 16
tl.fromTo("#b16-split", {{opacity:0, y:-22}}, {{opacity:1, y:0, duration:0.16}}, {B16_S:.3f});
tl.fromTo("#b16-phone", {{rotateY:-16, scale:0.94}}, {{rotateY:0, scale:1, duration:0.38, ease:"expo.out"}}, {B16_S:.3f});
tl.fromTo("#b16-pred", {{opacity:0, scale:0.82}}, {{opacity:1, scale:1, duration:0.22, ease:"back.out(1.5)"}}, {B16_PRED:.3f});
tl.to("#b16-split", {{opacity:0, duration:0.08}}, {B16_E-0.08:.3f});

// ★ Beat 17: Pull-back from Iconic Meta HQ Landlord Mogul -> 4 Spinning Factories -> 12-Ray Burst! ★
tl.fromTo("#b17-fac", {{opacity:0}}, {{opacity:1, duration:0.10}}, {B17_S:.3f});
tl.fromTo("#b17-cam", {{scale:1.44, y:105}}, {{scale:1.00, y:0, duration:1.55, ease:"expo.out"}}, {B17_S:.3f});
tl.to("#gear1, #gear2, #gear3, #gear4", {{rotation:360, transformOrigin:"50% 50%", duration:3.40, ease:"none"}}, {B17_S:.3f});
tl.to("#vault-dial", {{rotation:-360, transformOrigin:"50% 50%", duration:3.40, ease:"none"}}, {B17_S:.3f});
tl.to("#ll-right-arm", {{rotation:-14, transformOrigin:"0% 50%", duration:0.38, yoyo:true, repeat:6, ease:"sine.inOut"}}, {B17_S+0.15:.3f});
tl.to("#ll-brow-l, #ll-brow-r", {{y:-5, duration:0.28, yoyo:true, repeat:5}}, {B17_S+0.25:.3f});
tl.to("#fw1, #fw1b, #led1", {{fill:"#FDE047", duration:0.18}}, {B17_S+0.26:.3f});
tl.to("#fw2, #fw2b, #led2", {{fill:"#FDE047", duration:0.18}}, {B17_S+0.52:.3f});
tl.to("#fw3, #fw3b, #led3", {{fill:"#FDE047", duration:0.18}}, {B17_S+0.78:.3f});
tl.to("#fw4, #fw4b, #led4", {{fill:"#FDE047", duration:0.18}}, {B17_S+1.04:.3f});
tl.to("#sm1a, #sm2a, #sm3a, #sm4a", {{attr:{{cy:-124, r:26}}, opacity:0.08, duration:1.00, repeat:2, ease:"power1.out"}}, {B17_S+0.08:.3f});
tl.to("#sm1b, #sm2b, #sm3b, #sm4b", {{attr:{{cy:-148, r:20}}, opacity:0.05, duration:1.15, repeat:2, ease:"power1.out"}}, {B17_S+0.36:.3f});
tl.to("#sm1c, #sm2c, #sm3c, #sm4c", {{attr:{{cy:-168, r:16}}, opacity:0.04, duration:1.25, repeat:1, ease:"power1.out"}}, {B17_S+0.64:.3f});
tl.to("#br-wave1", {{attr:{{r:168}}, opacity:0.0, duration:1.05, repeat:2, ease:"power1.out"}}, {B17_S+0.12:.3f});
tl.to("#br-wave2", {{attr:{{r:210}}, opacity:0.0, duration:1.20, repeat:2, ease:"power1.out"}}, {B17_S+0.95:.3f});
tl.to("#br-syn", {{stroke:"#FDE047", duration:0.16, yoyo:true, repeat:5}}, {B17_S+1.20:.3f});
// Climax hat-tip + sparkle + burst!
tl.to("#ll-hat", {{y:-16, rotation:14, transformOrigin:"50% 100%", duration:0.28, yoyo:true, repeat:1, ease:"back.out(1.6)"}}, {B17_CLIM:.3f});
tl.fromTo("#ll-spark", {{opacity:0}}, {{opacity:1, duration:0.18, yoyo:true, repeat:3}}, {B17_CLIM:.3f});
tl.to("#b17-cam", {{scale:1.08, duration:0.65, ease:"power2.out"}}, {B17_CLIM-0.12:.3f});
{chr(10).join(br_rays_js)}
tl.to("#eq1", {{scaleY:1.8, transformOrigin:"50% 100%", duration:0.32, yoyo:true, repeat:8}}, {B17_S+0.1:.3f});
tl.to("#eq2", {{scaleY:0.5, transformOrigin:"50% 100%", duration:0.26, yoyo:true, repeat:10}}, {B17_S+0.14:.3f});
tl.to("#eq3", {{scaleY:1.9, transformOrigin:"50% 100%", duration:0.30, yoyo:true, repeat:9}}, {B17_S+0.18:.3f});
tl.to("#eq4", {{scaleY:0.6, transformOrigin:"50% 100%", duration:0.28, yoyo:true, repeat:10}}, {B17_S+0.22:.3f});
{chr(10).join(pkt_js)}
tl.to("#b17-fac", {{opacity:0, duration:0.08}}, {B17_E-0.08:.3f});

// Beat 18A + 18B
tl.fromTo("#b18-mid", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:0.20, ease:"expo.out"}}, {B18A_S:.3f});
tl.to("#b18-mid", {{opacity:0, duration:0.11}}, {B18A_E:.3f});
tl.fromTo("#b18-badge", {{opacity:0, scale:0.84}}, {{opacity:1, scale:1, duration:0.22, ease:"back.out(1.6)"}}, {B18B_S:.3f});
tl.to("#b18-badge", {{opacity:0, duration:0.11}}, {B18B_E-0.10:.3f});

// CTA End Card (NO fade-out — holds crisp & confident to the final frame!)
tl.fromTo("#b18-end", {{opacity:0}}, {{opacity:1, duration:0.16}}, {CTA_S:.3f});
tl.fromTo("#b18-card", {{rotateY:-20, rotateX:8, scale:0.88, opacity:0}}, {{rotateY:0, rotateX:0, scale:1, opacity:1, duration:0.42, ease:"expo.out"}}, {CTA_S+0.03:.3f});
tl.to("#cta-btn", {{scale:0.91, duration:0.08, ease:"power2.in"}}, {CTA_S+0.68:.3f});
tl.to("#cta-btn", {{scale:1.06, backgroundColor:"#059669", boxShadow:"0 18px 44px rgba(5,150,105,0.42)", duration:0.20, ease:"back.out(1.8)"}}, {CTA_S+0.76:.3f});
tl.set("#cta-lbl", {{textContent:"Following ✓"}}, {CTA_S+0.78:.3f});
tl.fromTo("#cta-ring", {{scale:0.96, opacity:0.9}}, {{scale:1.28, opacity:0, duration:0.46, ease:"power2.out"}}, {CTA_S+0.78:.3f});
tl.to("#cta-btn", {{scale:1.0, duration:0.15}}, {CTA_S+0.96:.3f});
tl.fromTo("#cta-save", {{scale:1}}, {{scale:1.22, duration:0.18, yoyo:true, repeat:1, ease:"back.out(1.6)"}}, {CTA_S+1.22:.3f});
tl.set("#save-path", {{fill:"#2563EB"}}, {CTA_S+1.22:.3f});

{chr(10).join(cap_js)}

window.__timelines = window.__timelines || {{}};
window.__timelines["reel-v6"] = tl;
</script>
</body>
</html>
"""

out_html = os.path.join(PROJ, "index.html")
with open(out_html, "w", encoding="utf-8") as f:
    f.write(page_html)
print(f"WROTE V6 {out_html} ({len(page_html):,} bytes, {len(cap_html)} caption groups, SPEAKER={SPEAKER_DUR:.2f}s, DUR={DUR:.2f}s)")
print(f"KEY BEATS: B3={B3_S:.2f}-{B3_E:.2f} | B4={B4_S:.2f}-{B4_E:.2f} | B8_REV={B8_REV:.2f} | B12={B12_S:.2f}->{B12_BURST:.2f}-{B12_E:.2f} | B14={B14_S:.2f}->{B14_WKR:.2f}->{B14_PRED:.2f}-{B14_E:.2f} | B17={B17_S:.2f}->{B17_CLIM:.2f}-{B17_E:.2f} | CTA={CTA_S:.2f}-{DUR:.2f}")
