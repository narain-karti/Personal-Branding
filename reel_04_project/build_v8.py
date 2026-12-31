"""
Generate V8 (reel_04_project/index.html):
1. Keeps ALL V7 wins: exact 1.00x natural pace (78.97s / 2370f), VP9 alpha behind-head Tharun typography
   on natural marble wall, clean pure-white Tharun stacked subtitles + crisp dark split-seam captions,
   46-piece Full-Screen Money Explosion (B12), Iconic Meta HQ Landlord Mogul (B17), privacy blurs!
2. NEW MASSIVE GRAPHICAL TRANSITIONS ON EVERY CUT (INTO animations AND BACK TO LIVE SPEAKER!):
   - B4 Split #1 IG Ad IN        : Swipe-down shutter + 32px electric blue wipe streak
   - B5 Mic Off IN               : Expanding circular Iris Portal + glowing blue rim
   - B5 -> Live Speaker OUT      : Twin diagonal paper/blue split-curtains peel open revealing speaker!
   - B8 Digital Behavior IN      : Radial Iris expansion + shockwave ring
   - B8 -> Live Speaker OUT      : Editorial blue sweep wipe bar revealing speaker
   - B10A Sneaker IN             : 3-blade vertical shutter slam
   - B10B Amazon Split IN        : Swipe-down shutter + blue streak
   - B11 Stem IN                 : Skewed diagonal paper slam
   - B12 Deal Money IN           : Twin horizontal gate part-open reveal
   - B13 Split #3 IN             : Swipe-down shutter + blue streak
   - B13 -> B14 War Room IN      : 3D Crash-Zoom Portal vortex plunge
   - B14 -> Live Speaker OUT     : Concentric 3D Vortex Collapse back to talking head!
   - B16 Split #4 IN             : Swipe-down shutter + blue streak
   - B17 Landlord HQ IN          : Dual factory gate zoom-open reveal
   - B17 -> Live Speaker OUT     : Twin vertical split-curtains slide apart revealing speaker!
   - CTA End Card IN             : Crisp 3D perspective fold-in
3. COMPLETELY REDESIGNED BEAT 14 ("META'S ALGORITHM: AI DETECTIVE WAR ROOM & PRODUCT ROULETTE"):
   - Stationary locked HUD + 98.4% live meter wrapping a 3D perspective War Room world!
   - Dynamic 5-angle 3D camera moves: 3D overhead plunge -> Whip-Pan LEFT (Agent A TRACKER + Magnifier
     on SEARCH) -> Whip-Pan RIGHT (Agent B BEHAVIOR on CART+HOVER) -> Tilt-Down Holo-Table
     (Roulette Decoy Rejections: Headphones 38% ✕, Smartwatch 64% ✕) -> Crash Pull-Back Lock-On
     (Real Nike Sneaker 98.4% MATCH + DEPLOY AD -> FEED + all 3 AI Sleuths celebrating!)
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

B1_END = M(2.15)
B2_S, B2_TAG, B2_E = M(2.18), M(2.88), M(3.40)
B3_S, B3_E = M(3.45), M(5.44)
B4_S, B4_E = M(5.44), M(8.88)
B5_S, B5_MYTH, B5_E = M(8.92), M(10.88), M(12.24)
B6_S, B6_FLIP, B6_E = M(12.28), M(13.85), M(14.62)
B7_S, B7_E = M(14.68), M(20.52)
B8_S, B8_REV, B8_E = M(20.82), M(23.80), M(25.18)
B10A_S, B10A_E = M(26.78), M(27.85)
B10B_S, B10B_E = M(27.85), M(32.95)
B11_S, B11_E = M(33.00), M(37.76)
B12_S, B12_BURST, B12_E = M(37.80), M(40.78), M(42.76)
B13_S, B13_E = M(42.80), M(46.46)
B14_S, B14_WKR, B14_PRED, B14_E = M(46.50), M(49.15), M(51.65), M(53.95)
B15A_S, B15A_E = M(55.60), M(57.78)
B15B_S, B15B_STK, B15B_E = M(58.50), M(58.95), M(59.40)
B16_S, B16_PRED, B16_E = M(59.65), M(61.05), M(63.28)
B17_S, B17_CLIM, B17_E = M(64.28), M(67.05), M(68.02)
B18A_S, B18A_E = M(69.80), M(73.40)
B18B_S, B18B_E = M(73.55), SPEAKER_DUR - 0.06
CTA_S = SPEAKER_DUR

# Tharun signature captions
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

HIDE_RANGES = [
    (0.00, 1.55),
    (B5_S, B5_E),
    (B8_S, B8_E),
    (B10A_S, B10A_E),
    (B11_S, B11_E),
    (B12_S, B12_E),
    (B14_S, B14_E),
    (B17_S, B17_E),
    (CTA_S, DUR),
]
SPLIT_RANGES = [(B4_S, B4_E), (B10B_S, B10B_E), (B13_S, B13_E), (B16_S, B16_E)]
BADGE_RANGES = [(B6_S, B6_E), (B7_S, B7_E), (B15A_S, B15B_E), (B18A_S, B18B_E)]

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
    top_px = 730 if is_split else (1228 if has_badge else 1152)
    cls_extra = " cap-split" if is_split else ""
    if len(grp) == 1:
        w = grp[0]
        inner = f'<div class="cap-row-main"><span class="cw cw-big" id="w-{gi}-0">{html.escape(w["text"])}</span></div>'
    else:
        w0, rest = grp[0], grp[1:]
        top_s = f'<span class="cw cw-sm" id="w-{gi}-0">{html.escape(w0["text"])}</span>'
        bots = [f'<span class="cw cw-big" id="w-{gi}-{bi+1}">{html.escape(w["text"])}</span>' for bi, w in enumerate(rest)]
        inner = f'<div class="cap-row-sub">{top_s}</div><div class="cap-row-main">{" ".join(bots)}</div>'
    cap_html.append(f'<div class="cap-group{cls_extra}" id="cg-{gi}" style="top:{top_px}px" data-layout-allow-overlap>{inner}</div>')
    cap_js.append(f'tl.set("#cg-{gi}", {{opacity:0, visibility:"visible"}}, {gs:.3f});')
    fade_at = max(gs + 0.08, ge - 0.07)
    cap_js.append(f'tl.fromTo("#cg-{gi}", {{opacity:0, y:16, scale:0.94}}, {{opacity:1, y:0, scale:1, duration:0.12, ease:"power3.out"}}, {gs:.3f});')
    cap_js.append(f'tl.to("#cg-{gi}", {{opacity:0, y:-10, duration:0.07, ease:"power2.in"}}, {fade_at:.3f});')
    for wi, w in enumerate(grp):
        wt = max(gs, min(ge - 0.05, w["start"]))
        cap_js.append(f'tl.fromTo("#w-{gi}-{wi}", {{opacity:0.84, scale:0.92, filter:"blur(2.5px)"}}, {{opacity:1, scale:1.07, filter:"blur(0px)", duration:0.07, ease:"power2.out"}}, {wt:.3f});')
        cap_js.append(f'tl.to("#w-{gi}-{wi}", {{scale:1.0, duration:0.08, ease:"power2.out"}}, {wt+0.08:.3f});')
    cap_js.append(f'tl.set("#cg-{gi}", {{opacity:0, visibility:"hidden"}}, {ge:.3f});')

# Camera rig
cam_pts, last_t = [], -1
for s in MAP["face_samples"]:
    mt = s["t"]
    if mt - last_t < 0.60 or mt > SPEAKER_DUR - 0.4:
        continue
    if in_any(mt, [(0.0, B4_E+0.1), (B6_S-0.1, B6_E+0.1), (B8_S-0.1, B8_E+0.1), (B10A_S-0.1, B14_E+0.1), (B16_S-0.1, B17_E+0.1), (B18A_S-0.1, DUR)]):
        continue
    dx = max(-24, min(24, round((0.50 - s["cx"]) * 1080 * 0.24, 1)))
    dy = max(-14, min(14, round((0.35 - s["cy"]) * 1920 * 0.16, 1)))
    cam_pts.append((round(mt, 2), dx, dy))
    last_t = mt

cam_js = [
    'tl.set("#cam-rig", {scale:1.00, x:0, y:0, transformOrigin:"50% 0%"}, 0);',
    f'tl.to("#cam-rig", {{scale:1.03, y:-10, duration:{max(0.5, B1_END-0.06):.2f}, ease:"power1.inOut"}}, 0.04);',
    f'tl.to("#cam-rig", {{scale:1.05, x:18, y:-12, duration:0.26, ease:"power3.out"}}, {B2_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.05, x:14, y:-10, duration:0.75, ease:"sine.inOut"}}, {B2_S+0.26:.3f});',
    f'tl.to("#cam-rig", {{scale:1.02, x:0, y:0, duration:0.26, ease:"power2.out"}}, {B3_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.06, x:0, y:-18, duration:{max(0.5, B3_E-B3_S-0.42):.2f}, ease:"power1.inOut"}}, {B3_S+0.26:.3f});',
    f'tl.to("#cam-rig", {{scale:1.10, x:-32, y:695, duration:0.38, ease:"expo.out"}}, {B4_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.11, x:-18, y:685, duration:{max(0.8, B4_E-B4_S-0.42):.2f}, ease:"none"}}, {B4_S+0.39:.3f});',
    f'tl.set("#cam-rig", {{scale:1.00, x:0, y:0, transformOrigin:"50% 0%"}}, {B6_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.06, y:-16, duration:{max(0.8, B6_E-B6_S-0.1):.2f}, ease:"power2.out"}}, {B6_S+0.04:.3f});',
    f'tl.set("#cam-rig", {{scale:1.13, x:0, y:-48, transformOrigin:"50% 44%"}}, {B7_S-0.04:.3f});',
]
for t, dx, dy in cam_pts:
    if B7_S <= t <= B7_E - 0.1:
        cam_js.append(f'tl.to("#cam-rig", {{x:{dx}, y:{dy-48:.1f}, duration:0.52, ease:"sine.inOut"}}, {t:.2f});')
cam_js += [
    f'tl.fromTo("#cam-rig", {{scale:1.22, x:0, y:-60, transformOrigin:"50% 44%"}}, {{scale:1.15, x:0, y:-50, duration:0.34, ease:"expo.out"}}, {B8_E:.3f});',
    f'tl.set("#cam-rig", {{scale:1.10, x:-32, y:695, transformOrigin:"50% 0%"}}, {B10B_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.11, x:-20, y:688, duration:{max(0.5, B10B_E-B10B_S-0.05):.2f}, ease:"none"}}, {B10B_S:.3f});',
    f'tl.set("#cam-rig", {{scale:1.10, x:-32, y:695, transformOrigin:"50% 0%"}}, {B13_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.11, x:-20, y:688, duration:{max(0.5, B13_E-B13_S-0.05):.2f}, ease:"none"}}, {B13_S:.3f});',
    f'tl.fromTo("#cam-rig", {{scale:1.24, x:0, y:-62, transformOrigin:"50% 44%"}}, {{scale:1.12, x:0, y:-46, duration:0.36, ease:"expo.out"}}, {B14_E:.3f});',
    f'tl.set("#cam-rig", {{scale:1.18, y:-56, transformOrigin:"50% 44%"}}, {M(55.48):.3f});',
    f'tl.set("#cam-rig", {{scale:1.10, x:-32, y:695, transformOrigin:"50% 0%"}}, {B16_S:.3f});',
    f'tl.to("#cam-rig", {{scale:1.11, x:-20, y:688, duration:{max(0.5, B16_E-B16_S-0.05):.2f}, ease:"none"}}, {B16_S:.3f});',
    f'tl.fromTo("#cam-rig", {{scale:1.22, x:0, y:-58, transformOrigin:"50% 44%"}}, {{scale:1.12, x:0, y:-46, duration:0.36, ease:"expo.out"}}, {B17_E:.3f});',
    f'tl.to("#cam-rig", {{scale:1.19, y:-58, duration:0.28, ease:"power3.out"}}, {M(71.90):.3f});',
    f'tl.to("#cam-rig", {{scale:1.22, y:-64, duration:{max(1.0, CTA_S-M(72.18)-0.1):.2f}, ease:"power1.in"}}, {M(72.18):.3f});',
]

# Beat 5 Waveform
wave_bars_svg, wave_js = [], []
for wi in range(13):
    bx = 160 + wi * 62
    bh = 44 + (wi % 3) * 34
    by = 760 - bh / 2
    wave_bars_svg.append(f'<rect id="mw-{wi}" x="{bx}" y="{by:.1f}" width="18" height="{bh}" rx="9" fill="#2563EB" opacity="0.26"/>')
    wave_js.append(f'tl.to("#mw-{wi}", {{attr:{{y:{by-34:.1f}, height:{bh+68}}}, opacity:0.52, duration:0.19, yoyo:true, repeat:5, ease:"sine.inOut"}}, {B5_S+0.03+(wi%4)*0.06:.3f});')
    wave_js.append(f'tl.to("#mw-{wi}", {{attr:{{y:756, height:8}}, fill:"#E04A2F", opacity:0.32, duration:0.20, ease:"power3.out"}}, {B5_MYTH:.3f});')

# Beat 8 Orbit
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

# Beat 12 Money Explosion (46 pieces)
cash_svg, cash_js = [], []
burst_t = B12_BURST
for i in range(46):
    layer = "fg" if i >= 36 else ("mid" if i >= 14 else "bg")
    ang = (i * 2.39996) + 0.15
    rad = 260 + (i % 7) * 125 + (180 if layer == "fg" else 0)
    tx = int(round(max(-510, min(510, math.cos(ang) * rad))))
    ty = int(round(max(-860, min(880, math.sin(ang) * (rad * 1.35)))))
    rot = int(((i * 57) % 180) - 90)
    end_y = ty + (240 if i % 3 != 0 else -90)
    sc_end = 1.48 if layer == "fg" else (1.02 if layer == "mid" else 0.72)
    kind = i % 3
    if kind == 0:
        cash_svg.append(
            f'<g id="mc-{i}" opacity="0"><rect x="498" y="836" width="84" height="46" rx="7" fill="#059669" stroke="#182032" stroke-width="3.5"/>'
            f'<rect x="505" y="843" width="70" height="32" rx="4" fill="#10B981" stroke="#ECFDF5" stroke-width="1.5"/>'
            f'<circle cx="540" cy="859" r="11" fill="#ECFDF5" stroke="#182032" stroke-width="2"/>'
            f'<text x="540" y="865" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="16" fill="#182032">$</text></g>'
        )
    elif kind == 1:
        cash_svg.append(
            f'<g id="mc-{i}" opacity="0"><circle cx="540" cy="859" r="24" fill="#F3B23A" stroke="#182032" stroke-width="3.5"/>'
            f'<circle cx="540" cy="859" r="18" fill="#FDE047" stroke="#D97706" stroke-width="2"/>'
            f'<text x="540" y="868" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="25" fill="#182032">$</text></g>'
        )
    elif i % 6 == 2:
        cash_svg.append(
            f'<g id="mc-{i}" opacity="0"><rect x="496" y="840" width="88" height="38" rx="6" fill="#047857" stroke="#182032" stroke-width="3.5"/>'
            f'<rect x="530" y="840" width="20" height="38" fill="#F3B23A" stroke="#182032" stroke-width="2.5"/></g>'
        )
    else:
        col = "#FDE047" if i % 2 == 0 else "#2563EB"
        cash_svg.append(f'<g id="mc-{i}" opacity="0"><polygon points="540,841 554,859 540,877 526,859" fill="{col}" stroke="#182032" stroke-width="2.5"/></g>')
    dly = burst_t + (i % 12) * 0.022
    cash_js.append(f'tl.fromTo("#mc-{i}", {{opacity:0, x:0, y:0, scale:0.28, rotation:0}}, {{opacity:1, x:{tx}, y:{ty}, scale:{sc_end:.2f}, rotation:{rot}, duration:0.50, ease:"power3.out"}}, {dly:.3f});')
    cash_js.append(f'tl.to("#mc-{i}", {{y:{end_y}, rotation:{rot+(42 if i%2==0 else -42)}, duration:1.05, ease:"power1.in"}}, {dly+0.52:.3f});')

burst_svg, burst_js = [], []
for bi in range(16):
    ang = (bi / 16.0) * math.pi * 2
    x1, y1 = round(540 + 48 * math.cos(ang), 1), round(859 + 48 * math.sin(ang), 1)
    x2, y2 = round(540 + 620 * math.cos(ang), 1), round(859 + 620 * math.sin(ang), 1)
    col = "#F3B23A" if bi % 2 == 0 else "#2563EB"
    burst_svg.append(f'<line id="brs-{bi}" x1="{x1}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{col}" stroke-width="6" stroke-linecap="round" opacity="0"/>')
    burst_js.append(f'tl.fromTo("#brs-{bi}", {{opacity:0, attr:{{x2:{x1}, y2:{y1}}}}}, {{opacity:0.58, attr:{{x2:{x2}, y2:{y2}}}, duration:0.36, ease:"power3.out"}}, {burst_t:.3f});')
    burst_js.append(f'tl.to("#brs-{bi}", {{opacity:0, duration:0.55}}, {burst_t+0.42:.3f});')

# ★ NEW REDESIGNED BEAT 14: Plasma Orbs traveling along curved synapse conduits into the center Holo-Table! ★
wr_orbs_svg, wr_orbs_js = [], []
wr_paths = [
    ("#38BDF8", ((240, 825), (310, 1000), (410, 1115), (540, 1215))),  # Agent A Tracker -> Holo Core
    ("#10B981", ((840, 825), (770, 1000), (670, 1115), (540, 1215))),  # Agent B Behavior -> Holo Core
    ("#F3B23A", ((540, 655), (540, 825),  (540, 1020), (540, 1215))),  # Agent C Graph -> Holo Core
]
wr_pipe_svg = []
for pi, (col, (p0, p1, p2p, p3)) in enumerate(wr_paths):
    d_str = f"M {p0[0]} {p0[1]} C {p1[0]} {p1[1]}, {p2p[0]} {p2p[1]}, {p3[0]} {p3[1]}"
    wr_pipe_svg.append(f'<path d="{d_str}" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round" opacity="0.22"/>')
    wr_pipe_svg.append(f'<path d="{d_str}" fill="none" stroke="{col}" stroke-width="3.5" stroke-dasharray="10 10" opacity="0.88"/>')
    samples = cbez(p0, p1, p2p, p3, steps=8)
    for k in range(3):
        pid = f"wro-{pi}-{k}"
        wr_orbs_svg.append(f'<circle id="{pid}" cx="{samples[0][0]}" cy="{samples[0][1]}" r="9" fill="{col}" stroke="#FFFFFF" stroke-width="2.5" opacity="0"/>')
        ts = B14_S + 0.55 + pi * 0.22 + k * 1.45
        if ts + 0.90 > B14_E - 0.10: continue
        dur_t = 0.85
        seg = dur_t / (len(samples) - 1)
        wr_orbs_js.append(f'tl.set("#{pid}", {{attr:{{cx:{samples[0][0]}, cy:{samples[0][1]}}}, opacity:0}}, {ts:.3f});')
        wr_orbs_js.append(f'tl.to("#{pid}", {{opacity:1, duration:0.10}}, {ts:.3f});')
        for si in range(1, len(samples)):
            wr_orbs_js.append(f'tl.to("#{pid}", {{attr:{{cx:{samples[si][0]}, cy:{samples[si][1]}}}, duration:{max(0.02, seg-0.003):.3f}, ease:"none"}}, {ts+(si-1)*seg:.3f});')
        wr_orbs_js.append(f'tl.to("#{pid}", {{opacity:0, duration:0.12}}, {ts+dur_t-0.12:.3f});')

# Target lock bursts when sneaker locks on at B14_PRED!
wr_rays_svg, wr_rays_js = [], []
for ri in range(12):
    ang = (ri / 12.0) * math.pi * 2
    x1, y1 = round(540 + 82 * math.cos(ang), 1), round(1215 + 82 * math.sin(ang), 1)
    x2, y2 = round(540 + 250 * math.cos(ang), 1), round(1215 + 250 * math.sin(ang), 1)
    col = "#F3B23A" if ri % 2 == 0 else "#10B981"
    wr_rays_svg.append(f'<line id="wray-{ri}" x1="{x1}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity="0"/>')
    wr_rays_js.append(f'tl.fromTo("#wray-{ri}", {{opacity:0, attr:{{x2:{x1}, y2:{y1}}}}}, {{opacity:0.95, attr:{{x2:{x2}, y2:{y2}}}, duration:0.30, ease:"power3.out", immediateRender:false}}, {B14_PRED:.3f});')
    wr_rays_js.append(f'tl.to("#wray-{ri}", {{opacity:0, duration:0.42}}, {B14_PRED+0.36:.3f});')

# Beat 17 Factories -> Meta HQ Landlord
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
        if ts + 0.90 > B17_E: continue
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
<title>narain_karti — Reel 08 FINAL (Massive Cinema Transitions + 3D AI War Room + Tharun Depth)</title>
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
  #cam-rig {{ position: absolute; inset: 0; width: 100%; height: 100%; z-index: 2; overflow: hidden; will-change: transform; transform-style: preserve-3d; }}
  #bot-dark {{
    position: absolute; left: 0; right: 0; bottom: 0; height: 740px;
    background: linear-gradient(to top, rgba(6,9,18,0.88) 0%, rgba(6,9,18,0.56) 42%, rgba(6,9,18,0.16) 76%, rgba(6,9,18,0) 100%);
    z-index: 10; pointer-events: none;
  }}

  /* ★ Behind-head natural floating typography (Tharun Speaks style) ★ */
  #behind-layer {{ position: absolute; inset: 0; z-index: 5; pointer-events: none; perspective: 1200px; transform-style: preserve-3d; }}
  .bh-card {{ position: absolute; left: 0; right: 0; top: 14px; text-align: center; opacity: 0; transform-style: preserve-3d; }}
  .bh-kicker {{ font-family: 'Geist', sans-serif; font-weight: 500; font-size: 62px; line-height: 1.02; color: #FFFFFF; letter-spacing: -0.025em; text-shadow: 0 4px 16px rgba(0,0,0,0.42); margin-bottom: -6px; }}
  .bh-hero {{
    font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 204px; line-height: 0.90;
    letter-spacing: -0.045em; color: #FFFFFF; text-transform: uppercase;
    display: inline-block; transform: scaleX(0.84) scaleY(1.18); transform-origin: 50% 0%;
    text-shadow: 0 10px 30px rgba(0,0,0,0.46), 0 2px 6px rgba(0,0,0,0.28);
  }}
  .bh-strike {{ position: relative; display: inline-block; }}
  .bh-strike::after {{
    content: ""; position: absolute; left: -12px; right: -12px; top: 52%; height: 12px;
    background: #FFFFFF; border-radius: 6px; box-shadow: 0 4px 14px rgba(0,0,0,0.45); transform: rotate(-4deg);
  }}
  .glass-3d {{
    position: absolute; padding: 14px 26px; border-radius: 20px;
    background: rgba(255,255,255,0.92); backdrop-filter: blur(8px);
    border: 1.5px solid rgba(15,23,42,0.10); color: #182032;
    font-family: 'Archivo', sans-serif; font-weight: 800; font-size: 26px; letter-spacing: -0.02em;
    box-shadow: 0 20px 44px rgba(0,0,0,0.28); transform-style: preserve-3d;
  }}

  .paper-bg {{
    position: absolute; inset: 0; width: 1080px; height: 1920px;
    background: radial-gradient(circle at 50% 42%, rgba(37,99,235,0.09) 0%, rgba(246,247,250,0) 58%), radial-gradient(rgba(15,23,42,0.09) 1.5px, transparent 1.5px), var(--paper);
    background-size: 100% 100%, 34px 34px, 100% 100%;
    z-index: 20; overflow: hidden; pointer-events: none; perspective: 1400px; transform-style: preserve-3d;
  }}
  .dark-climax {{
    position: absolute; inset: 0; width: 1080px; height: 1920px;
    background: radial-gradient(circle at 50% 42%, #1B3263 0%, #0D1730 62%, #050914 100%);
    z-index: 22; overflow: hidden; pointer-events: none; perspective: 1400px; transform-style: preserve-3d;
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
    position: absolute; left: 50%; margin-left: -136px; top: 150px;
    width: 272px; height: 552px; border-radius: 34px; background: #0F172A; padding: 7px;
    box-shadow: 0 28px 66px rgba(15,23,42,0.24); transform-style: preserve-3d;
  }}
  .phone-light video {{ width: 100%; height: 100%; border-radius: 29px; object-fit: cover; display: block; }}
  .browser-light {{
    position: absolute; left: 68px; top: 254px; width: 944px; height: 452px;
    border-radius: 24px; background: #FFFFFF; border: 1.5px solid rgba(15,23,42,0.10);
    box-shadow: 0 28px 66px rgba(15,23,42,0.16); overflow: hidden; transform-style: preserve-3d;
  }}
  .browser-top {{ height: 40px; background: #F1F5F9; display: flex; align-items: center; gap: 8px; padding: 0 16px; border-bottom: 1px solid rgba(15,23,42,0.06); }}
  .bd {{ width: 10px; height: 10px; border-radius: 50%; background: #CBD5E1; }}
  .bd.r {{ background: #F87171; }} .bd.y {{ background: #FBBF24; }} .bd.g {{ background: #34D399; }}

  /* ★ MASSIVE CINEMA TRANSITION OVERLAYS LAYER (z:36, zero black gaps!) ★ */
  #transitions-layer {{ position: absolute; inset: 0; z-index: 36; pointer-events: none; overflow: hidden; }}
  .tr-blade {{ position: absolute; left: 0; top: -120px; width: 460px; height: 2200px; opacity: 0; will-change: transform, opacity; }}
  .tr-curt-l, .tr-curt-r {{
    position: absolute; top: 0; width: 560px; height: 1920px; background: var(--paper); opacity: 0;
    box-shadow: 0 0 60px rgba(15,23,42,0.35);
  }}
  .tr-curt-l {{ left: 0; border-right: 14px solid var(--blue); }}
  .tr-curt-r {{ right: 0; border-left: 14px solid var(--blue); }}
  .tr-iris-ring {{
    position: absolute; left: 50%; top: 50%; width: 2200px; height: 2200px; margin: -1100px 0 0 -1100px;
    border-radius: 50%; border: 26px solid #2563EB; box-shadow: 0 0 80px rgba(37,99,235,0.65); opacity: 0;
  }}
  .tr-portal-ring {{
    position: absolute; left: 50%; top: 48%; width: 1800px; height: 1800px; margin: -900px 0 0 -900px;
    border-radius: 50%; border: 34px solid #60A5FA; background: radial-gradient(circle, rgba(37,99,235,0.38) 0%, rgba(7,12,26,0) 65%); opacity: 0;
  }}
  .tr-sweep-bar {{
    position: absolute; top: 0; bottom: 0; left: 0; width: 140px;
    background: linear-gradient(90deg, rgba(37,99,235,0) 0%, #2563EB 50%, #60A5FA 100%); opacity: 0;
  }}

  /* ★ THARUN SPEAKS SIGNATURE SUBTITLES ★ */
  #captions-layer {{ position: absolute; inset: 0; z-index: 42; pointer-events: none; }}
  .cap-group {{ position: absolute; left: 86px; right: 86px; text-align: center; line-height: 0.94; opacity: 0; visibility: hidden; }}
  .cap-split {{ left: 80px; right: 80px; line-height: 0.96; }}
  .cap-row-sub {{ margin-bottom: -4px; }}
  .cap-row-main {{ display: block; }}
  .cw {{ display: inline-block; margin: 0 5px; text-shadow: 0 3px 12px rgba(0,0,0,0.82), 0 0 24px rgba(0,0,0,0.48); will-change: transform, filter, opacity; }}
  .cw-sm {{ font-family: 'Geist', sans-serif; font-size: 40px; font-weight: 500; color: #FFFFFF; letter-spacing: -0.025em; }}
  .cw-big {{ font-family: 'Archivo', sans-serif; font-size: 70px; font-weight: 800; color: #FFFFFF; letter-spacing: -0.035em; }}
  .cap-split .cw {{ text-shadow: none; }}
  .cap-split .cw-sm {{ font-size: 32px; font-weight: 600; color: #334155; }}
  .cap-split .cw-big {{ font-size: 52px; font-weight: 900; color: #0F172A; }}
  .ov-hidden {{ opacity: 0; }}
</style>
</head>
<body>
<div id="root" data-composition-id="reel-v8" data-width="1080" data-height="1920" data-fps="30" data-duration="{DUR:.2f}">

  <audio id="v8-mix" src="assets/audio/mix_v8_with_bgm.wav" data-start="0" data-duration="{DUR:.2f}"></audio>
  <div id="bot-dark"></div>

  <div id="cam-rig" data-layout-allow-overflow>
    <video id="speaker-base" class="clip" src="assets/video/speaker_v6_graded.mp4"
      muted playsinline data-start="0" data-duration="{SPEAKER_DUR:.2f}"
      style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:2;"></video>

    <div id="behind-layer" data-layout-allow-overlap>
      <div id="bh-1" class="bh-card" style="top:14px;"><div class="bh-kicker">ever</div><div class="bh-hero" style="font-size:210px;">TALKED</div></div>
      <div id="bh-2" class="bh-card" style="top:14px;"><div class="bh-kicker">buying a</div><div class="bh-hero" style="font-size:200px;">PRODUCT</div></div>
      <div id="bh-3" class="bh-card" style="top:16px;"><div class="bh-kicker">that one</div><div class="bh-hero" style="font-size:224px;">ITEM</div></div>
      <div id="bh-4" class="bh-card" style="top:12px;"><div class="bh-kicker">shared to</div><div class="bh-hero" style="font-size:226px;">FRIEND</div></div>
      <div id="bh-5" class="bh-card" style="top:16px;"><div class="bh-kicker">and now</div><div class="bh-hero" style="font-size:184px;">SUDDENLY</div></div>
      <div id="bh-6" class="bh-card" style="top:14px;"><div class="bh-kicker">the real</div><div class="bh-hero" style="font-size:222px;">REASON</div></div>
      <div id="bh-7" class="bh-card" style="top:20px;"><div class="bh-kicker">it's not</div><div class="bh-hero bh-strike" style="font-size:168px;">LISTENING</div></div>
      <div id="bh-8" class="bh-card" style="top:20px;"><div class="bh-kicker">even more</div><div class="bh-hero" style="font-size:146px;">INTERESTING</div></div>

      <div id="g3d-chat" class="glass-3d" style="left:46px;top:545px;opacity:0;transform:rotate(-6deg);">“Nice shoes!”</div>
      <div id="g3d-shoe" class="glass-3d" style="right:46px;top:530px;opacity:0;padding:12px 18px;transform:rotate(6deg);"><img src="assets/gen/real_sneaker_alpha.png" alt="" style="width:146px;height:72px;object-fit:contain;display:block;"/></div>
      <div id="g3d-ad" class="glass-3d" style="left:42px;top:535px;opacity:0;transform:rotate(-5deg);"><span style="color:#2563EB;">●</span> IG Ad · Now</div>
    </div>

    <video id="speaker-fg-a" class="clip" src="assets/video/speaker_fg_00_06.webm" muted playsinline data-start="0" data-duration="5.50" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:6;pointer-events:none;"></video>
    <video id="speaker-fg-b" class="clip" src="assets/video/speaker_fg_12_15.webm" muted playsinline data-start="12.20" data-duration="2.58" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:6;pointer-events:none;"></video>
  </div>

  <!-- BEAT 1 HOOK STAMP -->
  <div id="b1-hook" style="position:absolute;left:70px;right:140px;top:1145px;text-align:center;z-index:30;" data-layout-allow-overlap>
    <div style="font-family:'Geist',sans-serif;font-weight:500;font-size:48px;line-height:1.0;color:#FFFFFF;letter-spacing:-0.02em;text-shadow:0 3px 14px rgba(0,0,0,0.85);">Is your phone</div>
    <div style="font-family:'Archivo',sans-serif;font-size:84px;font-weight:900;line-height:0.94;letter-spacing:-0.035em;color:#FFFFFF;text-shadow:0 6px 24px rgba(0,0,0,0.85);">listening?</div>
  </div>

  <!-- BEAT 2 BULB LOCK -->
  <div id="b2-bulb" class="ov-hidden" style="position:absolute;left:34px;top:770px;width:210px;height:210px;z-index:30;" data-layout-allow-overlap>
    <svg id="b2-ring" width="210" height="210" viewBox="0 0 210 210">
      <circle cx="105" cy="105" r="82" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="14 10"/>
      <circle cx="105" cy="105" r="96" fill="none" stroke="#60A5FA" stroke-width="3" opacity="0.9"/>
    </svg>
    <div id="b2-tag" class="pill blue" style="position:absolute;left:18px;top:-66px;font-size:26px;padding:10px 26px;opacity:0;">Product</div>
  </div>

  <!-- BEAT 6 PILL -->
  <div id="b6-badge" class="ov-hidden" style="position:absolute;left:50%;margin-left:-260px;top:1100px;width:520px;text-align:center;z-index:30;" data-layout-allow-overlap><span class="pill blue" style="font-size:28px;padding:10px 28px;">Predicting · Not Listening</span></div>

  <!-- BEAT 4 SPLIT #1 -->
  <div id="b4-split1" class="split-light ov-hidden" data-layout-allow-overlap>
    <div id="b4-phone" class="phone-light"><video id="vid-ig1" class="clip" src="assets/video/insta_feed_v4_blurred.mp4" muted playsinline data-start="{B4_S:.3f}" data-duration="{B4_E-B4_S:.3f}"></video></div>
  </div>

  <!-- BEAT 5 MIC OFF (with Iris Clip-Path transition!) -->
  <div id="b5-mic" class="paper-bg ov-hidden" style="z-index:21;">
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

  <!-- BEAT 7 STATUS PILL -->
  <div id="b7-hud" class="ui-card ov-hidden" style="left:50%;margin-left:-345px;top:1090px;width:690px;padding:16px 34px;z-index:30;display:flex;align-items:center;justify-content:space-between;border-radius:99px;" data-layout-allow-overlap>
    <span style="font-size:30px;font-weight:800;color:var(--ink);">Mic <span style="color:var(--coral);">OFF</span></span><span class="hud-sep"></span><span style="font-size:30px;font-weight:800;color:var(--ink);">Digital Data <span id="b7-dot" style="color:var(--blue);">ON ●</span></span>
  </div>

  <!-- BEAT 8 ORBITAL DIGITAL BEHAVIOR -->
  <div id="b8-orbit" class="paper-bg ov-hidden" style="z-index:21;">
    <div id="b8-cam" class="mg-cam">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        <ellipse cx="540" cy="960" rx="390" ry="250" fill="none" stroke="#2563EB" stroke-width="3" stroke-dasharray="10 10" opacity="0.38"/>
        <circle id="b8-sat" cx="150" cy="960" r="14" fill="#2563EB" opacity="0"/>
      </svg>
      <div id="b8-teaser" style="position:absolute;left:100px;right:100px;top:905px;text-align:center;"><div style="font-family:'InstrumentSerif',serif;font-style:italic;font-size:74px;color:var(--ink);">Something else…</div></div>
      <div id="b8-reveal" style="position:absolute;left:100px;right:100px;top:835px;text-align:center;opacity:0;"><div style="font-family:'InstrumentSerif',serif;font-style:italic;font-size:58px;color:var(--muted);">It has your</div><div style="font-family:'Archivo',sans-serif;font-size:94px;font-weight:900;line-height:0.94;color:var(--blue);letter-spacing:-0.04em;">Digital<br/>Behavior</div></div>
      <div id="b8-p1" class="pill" style="position:absolute;left:95px;top:700px;opacity:0;">Searches</div>
      <div id="b8-p2" class="pill soft-blue" style="position:absolute;right:95px;top:700px;opacity:0;">Shoe sites</div>
      <div id="b8-p3" class="pill soft-blue" style="position:absolute;left:105px;top:1165px;opacity:0;">Cart</div>
      <div id="b8-p4" class="pill" style="position:absolute;right:105px;top:1165px;opacity:0;">Wish list</div>
    </div>
  </div>

  <!-- BEAT 10A SNEAKER -->
  <div id="b10-shoe" class="paper-bg ov-hidden" style="z-index:21;">
    <div id="b10-cam" class="mg-cam">
      <div id="b10-card" style="position:absolute;left:110px;top:670px;width:860px;height:470px;display:flex;align-items:center;justify-content:center;filter:drop-shadow(0 32px 44px rgba(15,23,42,0.22));"><img src="assets/gen/real_sneaker_alpha.png" alt="" style="width:100%;height:100%;object-fit:contain;"/></div>
      <div style="position:absolute;left:90px;right:90px;top:1185px;text-align:center;"><span class="pill soft-blue">Shoe Website Visit</span></div>
    </div>
  </div>

  <!-- BEAT 10B SPLIT #2 AMAZON -->
  <div id="b10-split" class="split-light ov-hidden" data-layout-allow-overlap>
    <div style="position:absolute;left:50px;right:50px;top:186px;display:flex;justify-content:center;gap:14px;">
      <div id="st-1" class="pill" style="font-size:25px;padding:9px 24px;opacity:0.45;">1. Search</div>
      <div id="st-2" class="pill" style="font-size:25px;padding:9px 24px;opacity:0.45;">2. Cart</div>
      <div id="st-3" class="pill" style="font-size:25px;padding:9px 24px;opacity:0.45;">3. Wishlist</div>
    </div>
    <div id="b10-br" class="browser-light" style="top:254px;height:452px;">
      <div class="browser-top"><div class="bd r"></div><div class="bd y"></div><div class="bd g"></div></div>
      <div style="width:100%;height:412px;overflow:hidden;position:relative;"><video id="vid-sh" class="clip" src="assets/video/shoes_v4_blurred.mp4" muted playsinline data-start="{B10B_S:.3f}" data-duration="{B10B_E-B10B_S:.3f}" style="width:100%;height:100%;object-fit:cover;transform-origin:84% 58%;"></video></div>
    </div>
  </div>

  <!-- BEAT 11 BRANCHING STEM -->
  <div id="b11-stem" class="paper-bg ov-hidden" style="z-index:21;">
    <div id="b11-cam" class="mg-cam">
      <div style="position:absolute;left:80px;right:80px;top:430px;text-align:center;"><div style="font-family:'Archivo',sans-serif;font-size:60px;font-weight:900;color:var(--ink);">Every action is <span style="color:var(--blue);">stored</span></div></div>
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        <path id="sp1" d="M 380 960 C 480 960, 470 720, 560 720" fill="none" stroke="#2563EB" stroke-width="5" stroke-linecap="round" stroke-dasharray="360" stroke-dashoffset="360"/>
        <path id="sp2" d="M 380 960 L 560 960" fill="none" stroke="#2563EB" stroke-width="5" stroke-linecap="round" stroke-dasharray="220" stroke-dashoffset="220"/>
        <path id="sp3" d="M 380 960 C 480 960, 470 1200, 560 1200" fill="none" stroke="#2563EB" stroke-width="5" stroke-linecap="round" stroke-dasharray="360" stroke-dashoffset="360"/>
        <circle id="sd1" cx="380" cy="960" r="10" fill="#F3B23A" opacity="0"/><circle id="sd2" cx="380" cy="960" r="10" fill="#F3B23A" opacity="0"/><circle id="sd3" cx="380" cy="960" r="10" fill="#F3B23A" opacity="0"/>
      </svg>
      <div class="icon-bare" style="left:110px;top:825px;width:270px;height:270px;border-radius:56px;"><img src="assets/gen/icon_cart_tight.png" alt=""/></div>
      <div id="sn1" class="ui-card" style="left:560px;top:650px;width:435px;height:140px;display:flex;align-items:center;justify-content:space-between;padding:0 30px;opacity:0;"><div style="display:flex;align-items:center;gap:16px;"><div style="width:18px;height:18px;border-radius:50%;background:var(--blue);"></div><div style="font-size:34px;font-weight:800;">Searched</div></div><div style="font-size:24px;color:var(--green);font-weight:900;">✓</div></div>
      <div id="sn2" class="ui-card" style="left:560px;top:890px;width:435px;height:140px;display:flex;align-items:center;justify-content:space-between;padding:0 30px;opacity:0;"><div style="display:flex;align-items:center;gap:16px;"><div style="width:18px;height:18px;border-radius:50%;background:var(--blue);"></div><div style="font-size:34px;font-weight:800;">Added to Cart</div></div><div style="font-size:24px;color:var(--green);font-weight:900;">✓</div></div>
      <div id="sn3" class="ui-card" style="left:560px;top:1130px;width:435px;height:140px;display:flex;align-items:center;justify-content:space-between;padding:0 30px;opacity:0;"><div style="display:flex;align-items:center;gap:16px;"><div style="width:18px;height:18px;border-radius:50%;background:var(--blue);"></div><div style="font-size:34px;font-weight:800;">Wish List</div></div><div style="font-size:24px;color:var(--green);font-weight:900;">✓</div></div>
    </div>
  </div>

  <!-- BEAT 12 MONEY EXPLOSION -->
  <div id="b12-sell" class="paper-bg ov-hidden" style="z-index:21;">
    <div id="b12-cam" class="mg-cam">
      <div style="position:absolute;left:70px;right:70px;top:245px;text-align:center;z-index:4;"><div style="font-family:'Archivo',sans-serif;font-size:54px;font-weight:900;color:var(--ink);letter-spacing:-0.025em;">Data &amp; Ads: <span style="font-family:'InstrumentSerif',serif;font-style:italic;font-weight:400;color:var(--blue);font-size:66px;">The Deal</span></div></div>
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        <rect x="0" y="1215" width="1080" height="705" fill="#EAEFF6"/><line x1="0" y1="1215" x2="1080" y2="1215" stroke="#182032" stroke-width="5"/>
        <rect x="370" y="1235" width="60" height="14" rx="4" fill="#CBD5E1"/><rect x="470" y="1235" width="60" height="14" rx="4" fill="#CBD5E1"/><rect x="570" y="1235" width="60" height="14" rx="4" fill="#CBD5E1"/><rect x="670" y="1235" width="60" height="14" rx="4" fill="#CBD5E1"/>
        {"".join(burst_svg)}
        <g id="shoe-co"><line x1="185" y1="640" x2="185" y2="574" stroke="#182032" stroke-width="5"/><circle cx="185" cy="566" r="11" fill="#2563EB" stroke="#182032" stroke-width="3"/><circle id="px-ant-w" cx="185" cy="566" r="14" fill="none" stroke="#2563EB" stroke-width="3.5" opacity="0.65"/><circle id="px-ant-w2" cx="185" cy="566" r="14" fill="none" stroke="#F3B23A" stroke-width="2.5" opacity="0.5"/><rect x="64" y="654" width="268" height="568" rx="14" fill="#182032" opacity="0.10"/><rect x="52" y="640" width="268" height="575" rx="14" fill="#FFFFFF" stroke="#182032" stroke-width="5"/><rect x="40" y="758" width="292" height="54" rx="8" fill="#E04A2F" stroke="#182032" stroke-width="4.5"/><rect x="88" y="758" width="38" height="54" fill="#FFFFFF"/><rect x="168" y="758" width="38" height="54" fill="#FFFFFF"/><rect x="248" y="758" width="38" height="54" fill="#FFFFFF"/><rect x="70" y="668" width="232" height="62" rx="10" fill="#F3B23A" stroke="#182032" stroke-width="4.5"/><text x="186" y="710" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="32" fill="#182032">SHOE CO.</text><rect x="78" y="836" width="216" height="96" rx="10" fill="#EFF6FF" stroke="#182032" stroke-width="3.5"/><path d="M108 908 Q144 866 190 880 Q226 890 264 876 L270 912 L110 916 Z" fill="#059669" stroke="#182032" stroke-width="3.5"/><text x="186" y="862" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="13" fill="#2563EB">PIXEL ACTIVE ●</text><rect x="142" y="965" width="112" height="250" rx="6" fill="#0F172A" stroke="#182032" stroke-width="4.5"/><rect id="shoe-door" x="142" y="965" width="112" height="250" rx="6" fill="#2563EB" stroke="#182032" stroke-width="4"/></g>
        <g id="meta-hq"><line x1="894" y1="542" x2="894" y2="492" stroke="#182032" stroke-width="5"/><circle id="meta-top-led" cx="894" cy="484" r="10" fill="#059669" stroke="#182032" stroke-width="3"/><rect x="772" y="556" width="268" height="666" rx="14" fill="#182032" opacity="0.14"/><rect x="760" y="542" width="268" height="673" rx="14" fill="#0F172A" stroke="#182032" stroke-width="5"/><rect x="780" y="572" width="228" height="64" rx="10" fill="#2563EB" stroke="#93C5FD" stroke-width="3.5"/><text x="894" y="616" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="34" fill="#FFFFFF">META ADS</text><g fill="#1E3A8A" stroke="#60A5FA" stroke-width="3"><rect id="mw1" x="794" y="668" width="84" height="68" rx="8"/><rect id="mw2" x="910" y="668" width="84" height="68" rx="8"/><rect id="mw3" x="794" y="766" width="84" height="68" rx="8"/><rect id="mw4" x="910" y="766" width="84" height="68" rx="8"/><rect id="mw5" x="794" y="864" width="84" height="68" rx="8"/><rect id="mw6" x="910" y="864" width="84" height="68" rx="8"/></g><rect x="794" y="952" width="200" height="24" rx="6" fill="#0F172A" stroke="#059669" stroke-width="2"/><text id="meta-tk" x="894" y="969" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="13" fill="#6EE7B7">ROAS ▲ +4.2x</text><rect x="838" y="994" width="112" height="221" rx="6" fill="#2563EB" stroke="#93C5FD" stroke-width="3.5"/></g>
        <circle id="deal-ring" cx="540" cy="1050" r="32" fill="none" stroke="#059669" stroke-width="8" opacity="0"/>
        <g id="s-dust" opacity="0"><circle cx="290" cy="1206" r="14" fill="#CBD5E1"/><circle cx="312" cy="1200" r="10" fill="#E2E8F0"/></g>
        <g id="seller" transform="translate(175, 960)"><rect id="s-leg1" x="38" y="160" width="28" height="92" rx="12" fill="#182032"/><rect id="s-leg2" x="76" y="160" width="28" height="92" rx="12" fill="#182032"/><rect x="24" y="62" width="94" height="114" rx="26" fill="#E04A2F" stroke="#182032" stroke-width="4.5"/><polygon points="56,64 71,126 86,64" fill="#FFFFFF"/><polygon points="67,72 71,118 75,72" fill="#F3B23A"/><circle cx="71" cy="24" r="46" fill="#D4956A" stroke="#182032" stroke-width="4.5"/><path d="M27 14 Q71 -38 115 14 Q102 -8 71 -8 Q40 -8 27 14 Z" fill="#182032"/><circle cx="56" cy="18" r="5" fill="#182032"/><circle cx="88" cy="18" r="5" fill="#182032"/><path id="sel-m0" d="M56 40 Q72 48 86 40" fill="none" stroke="#182032" stroke-width="4" stroke-linecap="round"/><g id="sel-grin" opacity="0"><path d="M44 34 Q72 72 98 34 Z" fill="#FFFFFF" stroke="#182032" stroke-width="4.5" stroke-linejoin="round"/><line x1="48" y1="45" x2="94" y2="45" stroke="#182032" stroke-width="2.5"/><line x1="71" y1="36" x2="71" y2="54" stroke="#182032" stroke-width="2"/></g><g id="sp-l" opacity="0" transform="translate(122, -26)"><path d="M0 -20 L5 -5 L20 0 L5 5 L0 20 L-5 5 L-20 0 L-5 -5 Z" fill="#F3B23A" stroke="#182032" stroke-width="2.5"/></g><rect x="98" y="88" width="52" height="22" rx="11" fill="#E04A2F" stroke="#182032" stroke-width="4"/></g>
        <g id="buyer" transform="translate(615, 960)"><rect x="38" y="160" width="28" height="92" rx="12" fill="#182032"/><rect x="76" y="160" width="28" height="92" rx="12" fill="#182032"/><rect x="24" y="62" width="94" height="114" rx="26" fill="#2563EB" stroke="#182032" stroke-width="4.5"/><polygon points="56,64 71,126 86,64" fill="#FFFFFF"/><circle cx="71" cy="24" r="46" fill="#E8BA92" stroke="#182032" stroke-width="4.5"/><path d="M27 12 Q71 -34 115 12 Q95 -10 71 -6 Q44 -10 27 12 Z" fill="#182032"/><circle cx="55" cy="18" r="5" fill="#182032"/><circle cx="87" cy="18" r="5" fill="#182032"/><path id="buy-m0" d="M56 40 Q71 45 86 40" fill="none" stroke="#182032" stroke-width="4" stroke-linecap="round"/><g id="buy-grin" opacity="0"><path d="M44 34 Q71 72 98 34 Z" fill="#FFFFFF" stroke="#182032" stroke-width="4.5" stroke-linejoin="round"/><line x1="48" y1="45" x2="94" y2="45" stroke="#182032" stroke-width="2.5"/><line x1="71" y1="36" x2="71" y2="54" stroke="#182032" stroke-width="2"/></g><g id="sp-r" opacity="0" transform="translate(22, -28)"><path d="M0 -20 L5 -5 L20 0 L5 5 L0 20 L-5 5 L-20 0 L-5 -5 Z" fill="#F3B23A" stroke="#182032" stroke-width="2.5"/></g><rect x="-18" y="88" width="52" height="22" rx="11" fill="#2563EB" stroke="#182032" stroke-width="4"/></g>
        <g id="data-crate" transform="translate(295, 1028)"><rect x="0" y="0" width="98" height="72" rx="12" fill="#F3B23A" stroke="#182032" stroke-width="4.5"/><rect x="10" y="10" width="78" height="52" rx="7" fill="#2563EB" stroke="#182032" stroke-width="3"/><text id="crate-txt" x="49" y="43" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="22" fill="#FFFFFF" opacity="0.28">DATA</text></g>
      </svg>
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;z-index:8;pointer-events:none;">{"".join(cash_svg)}</svg>
      <div id="mf-note" style="position:absolute;left:60px;right:60px;top:1310px;text-align:center;opacity:0;z-index:12;"><span class="pill green" style="font-size:28px;padding:13px 30px;border:3px solid #182032;box-shadow:0 16px 38px rgba(15,23,42,0.18);">Data Signal → Meta · Brands Pay for Ads</span></div>
    </div>
  </div>

  <!-- BEAT 13 SPLIT #3 -->
  <div id="b13-split" class="split-light ov-hidden" data-layout-allow-overlap>
    <div id="b13-phone" class="phone-light"><video id="vid-ig2" class="clip" src="assets/video/insta_why_story.mp4" muted playsinline data-start="{B13_S:.3f}" data-duration="{B13_E-B13_S:.3f}"></video></div>
  </div>

  <!-- ★★★ REDESIGNED BEAT 14: "AI DETECTIVE WAR ROOM & PRODUCT GUESSING ROULETTE" (5-Angle 3D Camera!) ★★★ -->
  <div id="b14-ai" class="dark-climax ov-hidden" style="z-index:23;">
    <!-- Locked HUD overlay with soft dark visor plate (zero text/bot collision during 3D pans!) -->
    <div id="b14-hud" style="position:absolute;left:0;right:0;top:0;padding:148px 50px 58px;background:linear-gradient(180deg, #070C1A 0%, #070C1A 66%, rgba(7,12,26,0) 100%);z-index:18;text-align:center;">
      <div style="display:inline-flex;align-items:center;gap:12px;padding:8px 22px;border-radius:99px;background:rgba(37,99,235,0.22);border:1.5px solid rgba(96,165,250,0.55);margin-bottom:12px;">
        <span style="width:10px;height:10px;border-radius:50%;background:#10B981;display:inline-block;"></span>
        <span style="font-family:'GeistMono',monospace;font-size:18px;font-weight:800;color:#93C5FD;">ENGINE v9 · TARGET USER #8841</span>
      </div>
      <div style="font-family:'Archivo',sans-serif;font-size:62px;font-weight:900;color:#FFFFFF;line-height:0.96;">Meta's <span style="font-family:'InstrumentSerif',serif;font-style:italic;font-weight:400;color:#F3B23A;font-size:74px;">Algorithm</span></div>
    </div>

    <!-- Stationary Live Guessing Readout Meter -->
    <div id="ai-bar-wrap" style="position:absolute;left:130px;right:130px;top:1555px;z-index:18;text-align:center;">
      <div style="height:24px;border-radius:99px;background:rgba(147,197,253,0.16);overflow:hidden;border:2px solid rgba(147,197,253,0.34);">
        <div id="ai-bar-fill" style="width:12%;height:100%;border-radius:99px;background:linear-gradient(90deg, #38BDF8 0%, #2563EB 48%, #10B981 100%);"></div>
      </div>
      <div id="ai-pct" style="font-family:'GeistMono',monospace;font-size:32px;font-weight:900;color:#FDE047;margin-top:12px;text-shadow:0 4px 16px rgba(0,0,0,0.75);">SCANNING SIGNALS… 12%</div>
    </div>

    <!-- 3D CAMERA WORLD (whip-pans left/right, tilts onto holo-table, crash-reveals 98.4%!) -->
    <div id="b14-cam" class="mg-cam" style="z-index:6;transform-origin:50% 50%;">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        <!-- 3D Isometric War Room Floor Grid + Radar Horizon -->
        <g opacity="0.24" stroke="#3B82F6" stroke-width="2">
          <line x1="0" y1="1280" x2="1080" y2="1280"/><line x1="0" y1="1380" x2="1080" y2="1380"/><line x1="0" y1="1500" x2="1080" y2="1500"/><line x1="0" y1="1660" x2="1080" y2="1660"/>
          <line x1="160" y1="1180" x2="-40" y2="1920"/><line x1="350" y1="1180" x2="210" y2="1920"/><line x1="540" y1="1180" x2="540" y2="1920"/><line x1="730" y1="1180" x2="870" y2="1920"/><line x1="920" y1="1180" x2="1120" y2="1920"/>
        </g>

        <!-- Plasma Synapse Conduits + Traveling Orbs -->
        {"".join(wr_pipe_svg)}
        {"".join(wr_orbs_svg)}
        {"".join(wr_rays_svg)}

        <!-- ★ HOLOGRAPHIC ROULETTE PEDESTAL (Center x=540, y=1215) ★ -->
        <g id="holo-pedestal" transform="translate(540, 1215)">
          <ellipse cx="0" cy="145" rx="255" ry="64" fill="#0F172A" stroke="#3B82F6" stroke-width="4.5"/>
          <ellipse cx="0" cy="138" rx="205" ry="44" fill="rgba(37,99,235,0.22)" stroke="#60A5FA" stroke-width="2.5"/>
          <!-- True-centered Concentric Spinning Radar Rings -->
          <g transform="translate(0, -12)">
            <circle id="holo-cw" cx="0" cy="0" r="185" fill="none" stroke="#38BDF8" stroke-width="3.5" stroke-dasharray="28 18" opacity="0.65"/>
            <circle id="holo-ccw" cx="0" cy="0" r="142" fill="none" stroke="#F3B23A" stroke-width="3" stroke-dasharray="14 14" opacity="0.72"/>
            <circle cx="0" cy="0" r="112" fill="rgba(15,23,42,0.62)" stroke="rgba(147,197,253,0.42)" stroke-width="2"/>
          </g>

          <!-- GUESS #1: HEADPHONES SILHOUETTE (38% REJECT — label above, badge cleanly below!) -->
          <g id="guess-1" opacity="0">
            <text x="0" y="-76" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="16" fill="#94A3B8">HEADPHONES?</text>
            <g transform="translate(0, -22)">
              <path d="M-46 8 C-46 -44 46 -44 46 8" fill="none" stroke="#CBD5E1" stroke-width="11" stroke-linecap="round"/>
              <rect x="-58" y="2" width="22" height="42" rx="10" fill="#64748B" stroke="#E2E8F0" stroke-width="2.5"/>
              <rect x="36" y="2" width="22" height="42" rx="10" fill="#64748B" stroke="#E2E8F0" stroke-width="2.5"/>
            </g>
            <g id="rej-1" opacity="0" transform="translate(0, 62)">
              <rect x="-92" y="-22" width="184" height="44" rx="10" fill="#E04A2F" stroke="#FFFFFF" stroke-width="3"/>
              <text x="0" y="7" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="18" fill="#FFFFFF">38% · SKIP</text>
            </g>
          </g>

          <!-- GUESS #2: SMARTWATCH SILHOUETTE (64% REJECT — label above, badge cleanly below!) -->
          <g id="guess-2" opacity="0">
            <text x="0" y="-78" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="16" fill="#93C5FD">SMARTWATCH?</text>
            <g transform="translate(0, -18) scale(0.86)">
              <rect x="-24" y="-56" width="48" height="26" rx="6" fill="#475569"/>
              <rect x="-24" y="18" width="48" height="26" rx="6" fill="#475569"/>
              <rect x="-36" y="-34" width="72" height="58" rx="16" fill="#1E293B" stroke="#93C5FD" stroke-width="4"/>
              <text x="0" y="3" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="18" fill="#93C5FD">12:40</text>
            </g>
            <g id="rej-2" opacity="0" transform="translate(0, 62)">
              <rect x="-92" y="-22" width="184" height="44" rx="10" fill="#E04A2F" stroke="#FFFFFF" stroke-width="3"/>
              <text x="0" y="7" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="18" fill="#FFFFFF">64% · SKIP</text>
            </g>
          </g>

          <!-- Corner Crosshair Brackets (snap tight green-gold on Nike Sneaker lock!) -->
          <g id="lock-brackets" opacity="0.48" stroke="#60A5FA" stroke-width="5" fill="none" stroke-linecap="round">
            <path d="M-138 -102 H-106 M-138 -102 V-70"/>
            <path d="M138 -102 H106 M138 -102 V-70"/>
            <path d="M-138 92 H-106 M-138 92 V60"/>
            <path d="M138 92 H106 M138 92 V60"/>
          </g>
        </g>

        <!-- ★ AGENT C ("GRAPH" — GOLD CROWN ARCHITECT at Top Center x=540, y=555) ★ -->
        <g id="ag-c" transform="translate(540, 555)">
          <circle id="agc-ping" cx="0" cy="-64" r="16" fill="none" stroke="#F3B23A" stroke-width="3.5" opacity="0"/>
          <path d="M-68 18 C-74 -44 74 -44 68 18 L52 72 L-52 72 Z" fill="#1E3A8A" stroke="#F3B23A" stroke-width="4.5"/>
          <ellipse cx="0" cy="-14" rx="52" ry="34" fill="#0F172A" stroke="#F3B23A" stroke-width="4"/>
          <circle class="ag-eye" cx="-18" cy="-14" r="8" fill="#FDE047"/><circle class="ag-eye" cx="18" cy="-14" r="8" fill="#FDE047"/>
          <line x1="-22" y1="-48" x2="-34" y2="-76" stroke="#F3B23A" stroke-width="4.5"/><circle cx="-36" cy="-78" r="7" fill="#FDE047"/>
          <line x1="22" y1="-48" x2="34" y2="-76" stroke="#F3B23A" stroke-width="4.5"/><circle cx="36" cy="-78" r="7" fill="#FDE047"/>
          <rect x="-120" y="78" width="240" height="44" rx="12" fill="#F3B23A" stroke="#0F172A" stroke-width="3.5"/>
          <text x="0" y="106" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="16" fill="#0F172A">GRAPH · FRIEND + IG</text>
        </g>

        <!-- ★ AGENT A ("TRACKER" — CYAN MAGNIFIER SLEUTH at Left x=225, y=785) ★ -->
        <g id="ag-a" transform="translate(225, 785)">
          <polygon id="scan-cone" points="35,10 215,90 155,155" fill="#38BDF8" opacity="0.22"/>
          <rect x="-52" y="18" width="104" height="106" rx="34" fill="#1E293B" stroke="#38BDF8" stroke-width="4.5"/>
          <rect x="-42" y="-44" width="84" height="62" rx="26" fill="#0F172A" stroke="#38BDF8" stroke-width="4.5"/>
          <circle class="ag-eye" cx="-16" cy="-14" r="8" fill="#38BDF8"/><circle class="ag-eye" cx="18" cy="-14" r="8" fill="#38BDF8"/>
          <g id="ag-a-lens" transform="translate(64, 34)">
            <line x1="-22" y1="0" x2="22" y2="-16" stroke="#93C5FD" stroke-width="6"/>
            <circle cx="34" cy="-22" r="22" fill="rgba(56,189,248,0.28)" stroke="#38BDF8" stroke-width="4.5"/>
          </g>
          <rect x="-135" y="-114" width="270" height="50" rx="14" fill="#0F172A" stroke="#38BDF8" stroke-width="3.5"/>
          <text x="0" y="-82" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="16" fill="#38BDF8">SEARCH: SHOES</text>
        </g>

        <!-- ★ AGENT B ("BEHAVIOR" — EMERALD ANALYST at Right x=855, y=785) ★ -->
        <g id="ag-b" transform="translate(855, 785)">
          <rect x="-52" y="18" width="104" height="106" rx="34" fill="#1E293B" stroke="#10B981" stroke-width="4.5"/>
          <rect x="-42" y="-44" width="84" height="62" rx="26" fill="#0F172A" stroke="#10B981" stroke-width="4.5"/>
          <circle class="ag-eye" cx="-18" cy="-14" r="8" fill="#6EE7B7"/><circle class="ag-eye" cx="16" cy="-14" r="8" fill="#6EE7B7"/>
          <g id="ag-b-arm" transform="translate(-64, 24)">
            <rect x="-36" y="-12" width="44" height="18" rx="9" fill="#10B981" stroke="#0F172A" stroke-width="3"/>
          </g>
          <rect x="-135" y="-114" width="270" height="50" rx="14" fill="#0F172A" stroke="#10B981" stroke-width="3.5"/>
          <text x="0" y="-82" text-anchor="middle" font-family="GeistMono" font-weight="900" font-size="16" fill="#6EE7B7">CART + 3.4s HOVER</text>
        </g>
      </svg>

      <!-- Real Nike Sneaker Target Lock inside Pedestal Crosshair (x=540, y=1190)! -->
      <div id="ai-pred" style="position:absolute;left:50%;margin-left:-215px;top:1068px;width:430px;text-align:center;opacity:0;z-index:10;">
        <img src="assets/gen/real_sneaker_alpha.png" alt="" style="width:100%;height:190px;object-fit:contain;filter:drop-shadow(0 0 34px rgba(16,185,129,0.72));"/>
        <div style="margin-top:8px;"><span class="pill green" style="font-size:24px;padding:9px 26px;background:#10B981;color:#FFFFFF;border-color:#ECFDF5;">TARGET LOCKED · DEPLOY AD</span></div>
      </div>
    </div>
  </div>

  <!-- BEAT 15A + 15B -->
  <div id="b15-mid" class="ov-hidden" style="position:absolute;left:50%;margin-left:-180px;top:1095px;width:360px;text-align:center;z-index:30;" data-layout-allow-overlap><span class="pill soft-blue" style="font-size:28px;padding:10px 26px;">Not Random</span></div>
  <div id="b15-dual" class="ov-hidden" style="position:absolute;left:50%;margin-left:-175px;top:1095px;width:350px;text-align:center;z-index:30;pointer-events:none;" data-layout-allow-overlap>
    <div style="position:relative;display:inline-block;">
      <div class="pill coral" style="font-size:30px;padding:11px 32px;">Coincidence</div>
      <div id="b15-strike" style="position:absolute;left:-8px;right:-8px;top:50%;height:6px;margin-top:-3px;background:#E04A2F;border-radius:4px;transform-origin:left center;"></div>
    </div>
  </div>

  <!-- BEAT 16 SPLIT #4 -->
  <div id="b16-split" class="split-light ov-hidden" data-layout-allow-overlap>
    <div id="b16-pred" style="position:absolute;left:0;right:0;top:116px;text-align:center;opacity:0;"><span class="pill blue" style="font-size:26px;padding:8px 26px;">Algorithm Predicted</span></div>
    <div id="b16-phone" class="phone-light" style="top:190px;height:520px;"><video id="vid-ig3" class="clip" src="assets/video/insta_activity_story.mp4" muted playsinline data-start="{B16_S:.3f}" data-duration="{B16_E-B16_S:.3f}"></video></div>
  </div>

  <!-- BEAT 17 LANDLORD HQ -->
  <div id="b17-fac" class="paper-bg ov-hidden" style="z-index:21;">
    <div id="b17-cam" class="mg-cam">
      <div style="position:absolute;left:70px;right:70px;top:240px;text-align:center;"><div style="font-family:'Archivo',sans-serif;font-size:50px;font-weight:900;color:var(--ink);">Data Factories <span style="font-family:'InstrumentSerif',serif;font-style:italic;font-weight:400;color:var(--blue);font-size:64px;">→ Meta HQ</span></div></div>
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
        {"".join(pipe_paths_svg)}
        <circle id="br-wave1" cx="540" cy="760" r="70" fill="none" stroke="#2563EB" stroke-width="4.5" opacity="0.58"/>
        <circle id="br-wave2" cx="540" cy="760" r="70" fill="none" stroke="#F3B23A" stroke-width="4" opacity="0.48"/>
        {"".join(br_rays_svg)}
        <g id="fac1" transform="translate(65, 480)"><rect x="44" y="-38" width="32" height="84" rx="4" fill="#182032"/><circle id="sm1a" cx="60" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/><circle id="sm1b" cx="66" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/><circle id="sm1c" cx="54" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/><g id="gear1" transform="translate(174, -2)"><circle cx="0" cy="0" r="18" fill="#182032"/><circle cx="0" cy="0" r="8" fill="#FFFFFF"/><rect x="-4" y="-24" width="8" height="48" fill="#182032"/><rect x="-24" y="-4" width="48" height="8" fill="#182032"/></g><polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#E04A2F" stroke="#182032" stroke-width="5" stroke-linejoin="round"/><circle id="led1" cx="196" cy="148" r="8" fill="#182032"/><rect id="fw1" x="20" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw1b" x="58" y="50" width="28" height="22" rx="4" fill="#182032"/><rect x="18" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/><text x="101" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">SHOPPING</text></g>
        <g id="fac2" transform="translate(797, 480)"><rect x="142" y="-38" width="32" height="84" rx="4" fill="#182032"/><circle id="sm2a" cx="158" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/><circle id="sm2b" cx="152" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/><circle id="sm2c" cx="164" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/><g id="gear2" transform="translate(44, -2)"><circle cx="0" cy="0" r="18" fill="#182032"/><circle cx="0" cy="0" r="8" fill="#FFFFFF"/><rect x="-4" y="-24" width="8" height="48" fill="#182032"/><rect x="-24" y="-4" width="48" height="8" fill="#182032"/></g><polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#2563EB" stroke="#182032" stroke-width="5" stroke-linejoin="round"/><circle id="led2" cx="22" cy="148" r="8" fill="#182032"/><rect id="fw2" x="130" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw2b" x="168" y="50" width="28" height="22" rx="4" fill="#182032"/><rect x="34" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/><text x="117" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">SEARCH</text></g>
        <g id="fac3" transform="translate(65, 1185)"><rect x="44" y="-38" width="32" height="84" rx="4" fill="#182032"/><circle id="sm3a" cx="60" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/><circle id="sm3b" cx="66" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/><circle id="sm3c" cx="54" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/><g id="gear3" transform="translate(174, -2)"><circle cx="0" cy="0" r="18" fill="#182032"/><circle cx="0" cy="0" r="8" fill="#FFFFFF"/><rect x="-4" y="-24" width="8" height="48" fill="#182032"/><rect x="-24" y="-4" width="48" height="8" fill="#182032"/></g><polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#059669" stroke="#182032" stroke-width="5" stroke-linejoin="round"/><circle id="led3" cx="196" cy="148" r="8" fill="#182032"/><rect id="fw3" x="20" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw3b" x="58" y="50" width="28" height="22" rx="4" fill="#182032"/><rect x="18" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/><text x="101" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">WEBSITES</text></g>
        <g id="fac4" transform="translate(797, 1185)"><rect x="142" y="-38" width="32" height="84" rx="4" fill="#182032"/><circle id="sm4a" cx="158" cy="-58" r="15" fill="#94A3B8" opacity="0.72"/><circle id="sm4b" cx="152" cy="-76" r="11" fill="#CBD5E1" opacity="0.60"/><circle id="sm4c" cx="164" cy="-92" r="9" fill="#94A3B8" opacity="0.50"/><g id="gear4" transform="translate(44, -2)"><circle cx="0" cy="0" r="18" fill="#182032"/><circle cx="0" cy="0" r="8" fill="#FFFFFF"/><rect x="-4" y="-24" width="8" height="48" fill="#182032"/><rect x="-24" y="-4" width="48" height="8" fill="#182032"/></g><polygon points="0,46 72,0 72,46 144,0 144,46 218,0 218,175 0,175" fill="#F3B23A" stroke="#182032" stroke-width="5" stroke-linejoin="round"/><circle id="led4" cx="22" cy="148" r="8" fill="#182032"/><rect id="fw4" x="130" y="50" width="28" height="22" rx="4" fill="#182032"/><rect id="fw4b" x="168" y="50" width="28" height="22" rx="4" fill="#182032"/><rect x="34" y="90" width="166" height="58" rx="10" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/><text x="117" y="128" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="22" fill="#182032">SOCIAL</text></g>
        <g id="meta-master">
          <rect x="440" y="844" width="214" height="398" rx="22" fill="#182032" opacity="0.16"/><rect x="428" y="830" width="224" height="396" rx="22" fill="#0F172A" stroke="#2563EB" stroke-width="5"/>
          <g id="ll-left-arm" transform="translate(428, 955)"><path d="M0 0 Q-56 12 -64 64" fill="none" stroke="#182032" stroke-width="24" stroke-linecap="round"/><path d="M0 0 Q-56 12 -64 64" fill="none" stroke="#1E3A8A" stroke-width="15" stroke-linecap="round"/><circle cx="-64" cy="64" r="15" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/><line x1="-64" y1="64" x2="-74" y2="215" stroke="#F3B23A" stroke-width="7" stroke-linecap="round"/><circle cx="-64" cy="58" r="10" fill="#FDE047" stroke="#182032" stroke-width="3"/></g>
          <g id="ll-right-arm" transform="translate(652, 955)"><path d="M0 0 Q58 -16 68 -52" fill="none" stroke="#182032" stroke-width="24" stroke-linecap="round"/><path d="M0 0 Q58 -16 68 -52" fill="none" stroke="#1E3A8A" stroke-width="15" stroke-linecap="round"/><circle cx="68" cy="-52" r="15" fill="#FFFFFF" stroke="#182032" stroke-width="3.5"/></g>
          <g transform="translate(540, 760)"><path d="M-54 0 C-66 -40 -26 -72 0 -54 C26 -72 66 -40 54 0 C74 28 36 60 0 46 C-36 60 -74 28 -54 0 Z" fill="#60A5FA" stroke="#182032" stroke-width="4.5"/><path id="br-syn" d="M0 -50 V42 M-30 -18 Q-12 -30 0 -10 M30 -18 Q12 -30 0 -10 M-28 18 Q-10 4 0 22 M28 18 Q10 4 0 22" fill="none" stroke="#182032" stroke-width="4.5" stroke-linecap="round"/></g>
          <g transform="translate(540, 965)">
            <rect x="-86" y="-88" width="172" height="148" rx="16" fill="#1E3A8A" stroke="#F3B23A" stroke-width="4"/><path d="M-66 58 Q0 -6 66 58 Z" fill="#0F172A"/><polygon points="-20,16 0,56 20,16" fill="#FFFFFF"/><polygon points="-16,22 0,29 -16,36" fill="#E04A2F"/><polygon points="16,22 0,29 16,36" fill="#E04A2F"/><circle cx="0" cy="29" r="4.5" fill="#F3B23A"/><path d="M10 46 Q28 56 44 44" fill="none" stroke="#F3B23A" stroke-width="3"/><circle cx="0" cy="-12" r="38" fill="#E8BA92" stroke="#182032" stroke-width="4"/><path id="ll-brow-l" d="M-24 -30 Q-14 -38 -4 -30" fill="none" stroke="#182032" stroke-width="4" stroke-linecap="round"/><path id="ll-brow-r" d="M4 -30 Q14 -38 24 -30" fill="none" stroke="#182032" stroke-width="4" stroke-linecap="round"/><circle cx="-13" cy="-20" r="4.5" fill="#182032"/><circle cx="14" cy="-20" r="11" fill="rgba(255,255,255,0.28)" stroke="#F3B23A" stroke-width="3.5"/><circle cx="14" cy="-20" r="4" fill="#182032"/><path d="M25 -16 Q32 4 22 24" fill="none" stroke="#F3B23A" stroke-width="2.5"/><path d="M-26 -2 Q-12 -10 0 -2 Q12 -10 26 -2 Q18 6 0 2 Q-18 6 -26 -2 Z" fill="#182032"/><path id="ll-grin" d="M-20 4 Q0 28 20 4 Z" fill="#FFFFFF" stroke="#182032" stroke-width="3"/><line x1="-14" y1="11" x2="14" y2="11" stroke="#182032" stroke-width="2"/><g id="ll-hat" transform="translate(0, -48)"><rect x="-42" y="-8" width="84" height="14" rx="5" fill="#182032"/><rect x="-30" y="-56" width="60" height="50" rx="5" fill="#182032" stroke="#F3B23A" stroke-width="2.5"/><rect x="-30" y="-20" width="60" height="11" fill="#F3B23A"/><text x="0" y="-32" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="18" fill="#FDE047">$</text></g><path id="ll-spark" d="M28 -36 L32 -25 L43 -21 L32 -17 L28 -6 L24 -17 L13 -21 L24 -25 Z" fill="#FDE047" opacity="0"/>
          </g>
          <rect x="454" y="1038" width="172" height="48" rx="10" fill="#F3B23A" stroke="#182032" stroke-width="3.5"/><text x="540" y="1072" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="26" fill="#182032">META HQ</text><text x="540" y="1108" text-anchor="middle" font-family="GeistMono" font-weight="800" font-size="13" fill="#6EE7B7">LIVE +4.2M/S</text>
          <g id="vault-dial" transform="translate(492, 1166)"><circle cx="0" cy="0" r="24" fill="#1E293B" stroke="#F3B23A" stroke-width="4"/><line x1="-18" y1="0" x2="18" y2="0" stroke="#F3B23A" stroke-width="4"/><line x1="0" y1="-18" x2="0" y2="18" stroke="#F3B23A" stroke-width="4"/><circle cx="0" cy="0" r="7" fill="#FDE047"/></g>
          <g transform="translate(534, 1146)"><rect id="eq1" x="0" y="18" width="13" height="22" rx="4" fill="#60A5FA"/><rect id="eq2" x="19" y="8" width="13" height="32" rx="4" fill="#F3B23A"/><rect id="eq3" x="38" y="14" width="13" height="26" rx="4" fill="#60A5FA"/><rect id="eq4" x="57" y="4" width="13" height="36" rx="4" fill="#059669"/></g>
        </g>
        {"".join(pkt_svg)}
      </svg>
    </div>
  </div>

  <!-- BEAT 18A + 18B -->
  <div id="b18-mid" class="ui-card ov-hidden" style="left:50%;margin-left:-310px;top:1095px;width:620px;padding:14px 30px;z-index:30;display:flex;align-items:center;justify-content:space-between;border-radius:99px;" data-layout-allow-overlap><span style="font-size:28px;font-weight:800;">Mic <span style="color:var(--coral);">OFF</span></span><span class="hud-sep"></span><span style="font-size:28px;font-weight:800;">Signals <span style="color:var(--blue);">ON ●</span></span></div>
  <div id="b18-badge" class="ov-hidden" style="position:absolute;left:50%;margin-left:-260px;top:1095px;width:520px;text-align:center;z-index:30;" data-layout-allow-overlap><span class="pill blue" style="font-size:32px;padding:12px 32px;">Algorithm &gt; Mic</span></div>

  <!-- BEAT 18B CTA -->
  <div id="b18-end" class="paper-bg ov-hidden" style="z-index:55;">
    <div id="b18-card" class="ui-card" style="position:absolute;left:85px;right:85px;top:630px;padding:64px 48px;text-align:center;border-radius:42px;border:2px solid rgba(37,99,235,0.22);box-shadow:0 44px 110px rgba(15,23,42,0.16);transform-style:preserve-3d;">
      <div style="font-family:'InstrumentSerif',serif;font-style:italic;font-size:54px;color:var(--muted);margin-bottom:14px;">Send this to a friend · Follow</div>
      <div style="font-family:'Archivo',sans-serif;font-size:78px;font-weight:900;color:var(--ink);letter-spacing:-0.03em;">@narain_karti</div>
      <div style="position:relative;margin-top:42px;display:flex;align-items:center;justify-content:center;gap:22px;">
        <div id="cta-ring" style="position:absolute;left:50%;margin-left:-210px;width:310px;height:88px;border-radius:99px;border:4px solid #059669;opacity:0;pointer-events:none;"></div>
        <div id="cta-btn" style="position:relative;display:inline-flex;align-items:center;justify-content:center;width:310px;height:88px;border-radius:99px;background:#2563EB;color:#FFFFFF;font-family:'Archivo',sans-serif;font-size:36px;font-weight:900;box-shadow:0 18px 42px rgba(37,99,235,0.38);"><span id="cta-lbl">Follow</span></div>
        <div id="cta-save" style="width:88px;height:88px;border-radius:50%;background:#EFF6FF;border:2px solid rgba(37,99,235,0.28);display:flex;align-items:center;justify-content:center;"><svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.6" stroke-linejoin="round"><path id="save-path" d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg></div>
      </div>
    </div>
  </div>

  <!-- ★ MASSIVE GRAPHICAL TRANSITIONS LAYER (z:36, zero dark gaps!) ★ -->
  <div id="transitions-layer" data-layout-allow-overlap>
    <div id="tr-curt-l" class="tr-curt-l"></div>
    <div id="tr-curt-r" class="tr-curt-r"></div>
    <div id="tr-iris" class="tr-iris-ring"></div>
    <div id="tr-portal" class="tr-portal-ring"></div>
    <div id="tr-sweep" class="tr-sweep-bar"></div>
    <div id="tr-bl1" class="tr-blade" style="background:#2563EB;"></div>
    <div id="tr-bl2" class="tr-blade" style="background:#F3B23A;"></div>
    <div id="tr-bl3" class="tr-blade" style="background:#F6F7FA;"></div>
    <div id="tr-split-bar" style="position:absolute;left:0;right:0;top:818px;height:22px;background:#2563EB;box-shadow:0 0 36px rgba(37,99,235,0.75);opacity:0;"></div>
  </div>

  <div id="captions-layer" data-layout-allow-overlap>{"".join(cap_html)}</div>
</div>

<script>
const tl = gsap.timeline({{ paused: true }});

{chr(10).join(cam_js)}

// ★ Beats 1-3: Tharun Behind-Head Opening + "SHARED TO FRIEND" ★
tl.fromTo("#bh-1", {{opacity:0, y:26}}, {{opacity:1, y:0, duration:0.26, ease:"expo.out"}}, 0.00);
tl.to("#bh-1", {{opacity:0, y:-18, duration:0.15, ease:"power2.in"}}, 0.94);
tl.to("#b1-hook", {{opacity:0, y:-12, duration:0.14, ease:"power2.in"}}, 1.44);

tl.fromTo("#bh-2", {{opacity:0, y:28}}, {{opacity:1, y:0, duration:0.24, ease:"expo.out"}}, 1.12);
tl.to("#bh-2", {{opacity:0, y:-18, duration:0.14, ease:"power2.in"}}, 2.02);

tl.fromTo("#bh-3", {{opacity:0, y:26}}, {{opacity:1, y:0, duration:0.24, ease:"expo.out"}}, {B2_S:.3f});
tl.to("#bh-3", {{opacity:0, y:-18, duration:0.14, ease:"power2.in"}}, {B3_S-0.16:.3f});
tl.fromTo("#b2-bulb", {{opacity:0, scale:0.80}}, {{opacity:1, scale:1, duration:0.18, ease:"back.out(1.4)"}}, {B2_S:.3f});
tl.to("#b2-ring", {{rotation:52, duration:{max(0.4, B2_E-B2_S):.2f}, ease:"sine.inOut", transformOrigin:"50% 50%"}}, {B2_S:.3f});
tl.fromTo("#b2-tag", {{opacity:0, y:8}}, {{opacity:1, y:0, duration:0.15, ease:"back.out(1.5)"}}, {B2_TAG:.3f});
tl.to("#b2-bulb", {{opacity:0, scale:1.08, duration:0.12, ease:"power2.in"}}, {B2_E-0.10:.3f});

tl.fromTo("#bh-4", {{opacity:0, scale:0.92, y:26}}, {{opacity:1, scale:1, y:0, duration:0.26, ease:"expo.out"}}, {B3_S:.3f});
tl.fromTo("#g3d-chat", {{opacity:0, x:-32, y:18}}, {{opacity:1, x:0, y:0, duration:0.28, ease:"expo.out"}}, {B3_S+0.12:.3f});
tl.fromTo("#g3d-shoe", {{opacity:0, x:32, y:16}}, {{opacity:1, x:0, y:0, duration:0.28, ease:"expo.out"}}, {B3_S+0.22:.3f});
tl.to("#g3d-chat, #g3d-shoe", {{y:-10, duration:0.65, yoyo:true, repeat:1, ease:"sine.inOut"}}, {B3_S+0.44:.3f});
tl.to("#bh-4", {{opacity:0, y:-18, duration:0.14, ease:"power2.in"}}, {M(4.42):.3f});
tl.to("#g3d-chat, #g3d-shoe", {{opacity:0, duration:0.14}}, {M(4.44):.3f});

tl.fromTo("#bh-5", {{opacity:0, scale:0.90, y:26}}, {{opacity:1, scale:1, y:0, duration:0.24, ease:"expo.out"}}, {M(4.56):.3f});
tl.fromTo("#g3d-ad", {{opacity:0, x:-22, scale:0.86}}, {{opacity:1, x:0, scale:1, duration:0.24, ease:"back.out(1.4)"}}, {M(4.68):.3f});
tl.to("#bh-5, #g3d-ad", {{opacity:0, y:-16, duration:0.14}}, {B4_S-0.16:.3f});

// ★ TRANSITION 1 -> B4 Split #1: Swipe-down shutter + Electric Blue Slam Bar! ★
tl.fromTo("#b4-split1", {{opacity:1, y:-830}}, {{opacity:1, y:0, duration:0.36, ease:"expo.out"}}, {B4_S:.3f});
tl.fromTo("#tr-split-bar", {{opacity:0.95, y:-830, scaleY:1.8}}, {{opacity:0, y:0, scaleY:0.2, duration:0.38, ease:"expo.out", immediateRender:false}}, {B4_S:.3f});
tl.fromTo("#b4-phone", {{y:34, rotateY:-16, scale:0.94}}, {{y:0, rotateY:0, scale:1, duration:0.40, ease:"expo.out"}}, {B4_S+0.08:.3f});
tl.set("#b4-split1", {{opacity:0}}, {B5_S+0.42:.3f});

// ★ TRANSITION 2 -> B5 Mic Off: Expanding Iris Circle Clip-Path + Glowing Rim Ring! ★
tl.fromTo("#b5-mic", {{opacity:1, clipPath:"circle(0% at 50% 42%)"}}, {{clipPath:"circle(150% at 50% 42%)", duration:0.38, ease:"expo.out"}}, {B5_S:.3f});
tl.fromTo("#tr-iris", {{opacity:0.95, scale:0.06}}, {{opacity:0, scale:1.35, duration:0.44, ease:"expo.out", immediateRender:false}}, {B5_S:.3f});
tl.fromTo("#b5-tile", {{rotateY:20, scale:0.88}}, {{rotateY:-4, scale:1.0, duration:{max(0.8, B5_E-B5_S-0.2):.2f}, ease:"sine.inOut"}}, {B5_S:.3f});
{chr(10).join(wave_js)}
tl.fromTo("#b5-title", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:0.22, ease:"back.out(1.5)"}}, {B5_MYTH:.3f});
tl.fromTo("#b5-pill", {{opacity:0, scale:0.82}}, {{opacity:1, scale:1, duration:0.19, ease:"back.out(1.6)"}}, {B5_MYTH+0.12:.3f});
tl.set("#b5-mic", {{opacity:0, clipPath:"none"}}, {B6_S+0.04:.3f});

// ★ TRANSITION 3 (B5 -> Live Speaker B6): Massive Twin Paper/Blue Split-Curtains Peel Open! ★
tl.set("#tr-curt-l, #tr-curt-r", {{opacity:1, x:0}}, {B6_S-0.02:.3f});
tl.to("#tr-curt-l", {{x:-620, duration:0.38, ease:"power3.inOut"}}, {B6_S:.3f});
tl.to("#tr-curt-r", {{x:620, duration:0.38, ease:"power3.inOut"}}, {B6_S:.3f});
tl.set("#tr-curt-l, #tr-curt-r", {{opacity:0, x:0}}, {B6_S+0.40:.3f});

tl.fromTo("#bh-6", {{opacity:0, scale:0.92, y:26}}, {{opacity:1, scale:1, y:0, duration:0.24, ease:"expo.out"}}, {B6_S+0.08:.3f});
tl.to("#bh-6", {{opacity:0, y:-18, duration:0.14}}, {M(13.06):.3f});
tl.fromTo("#bh-7", {{opacity:0, scale:0.90, y:24}}, {{opacity:1, scale:1, y:0, duration:0.22, ease:"expo.out"}}, {M(13.18):.3f});
tl.to("#bh-7", {{opacity:0, y:-16, duration:0.13}}, {M(13.72):.3f});
tl.fromTo("#bh-8", {{opacity:0, scale:0.90, y:26}}, {{opacity:1, scale:1, y:0, duration:0.24, ease:"expo.out"}}, {B6_FLIP:.3f});
tl.fromTo("#b6-badge", {{opacity:0, scale:0.86, y:12}}, {{opacity:1, scale:1, y:0, duration:0.20, ease:"back.out(1.4)"}}, {B6_FLIP+0.04:.3f});
tl.to("#bh-8, #b6-badge", {{opacity:0, duration:0.13}}, {B6_E-0.12:.3f});

// Beat 7
tl.fromTo("#b7-hud", {{opacity:0, y:18}}, {{opacity:1, y:0, duration:0.20, ease:"expo.out"}}, {B7_S:.3f});
tl.to("#b7-dot", {{opacity:0.45, duration:0.42, yoyo:true, repeat:8}}, {B7_S+0.25:.3f});
tl.to("#b7-hud", {{opacity:0, y:12, duration:0.11}}, {B7_E-0.12:.3f});

// ★ TRANSITION 4 (Live Speaker -> B8 Orbit): Radial Iris Expansion + Ring! ★
tl.fromTo("#b8-orbit", {{opacity:1, clipPath:"circle(0% at 50% 50%)"}}, {{clipPath:"circle(150% at 50% 50%)", duration:0.38, ease:"expo.out"}}, {B8_S:.3f});
tl.fromTo("#tr-iris", {{opacity:0.95, scale:0.06}}, {{opacity:0, scale:1.35, duration:0.44, ease:"expo.out", immediateRender:false}}, {B8_S:.3f});
{chr(10).join(sat_js)}
tl.to("#b8-teaser", {{opacity:0, y:-14, duration:0.13}}, {B8_REV-0.14:.3f});
tl.fromTo("#b8-reveal", {{opacity:0, scale:0.84}}, {{opacity:1, scale:1, duration:0.22, ease:"back.out(1.5)"}}, {B8_REV:.3f});
tl.fromTo("#b8-p1", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.16, ease:"back.out(1.5)"}}, {B8_REV+0.08:.3f});
tl.fromTo("#b8-p2", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.16, ease:"back.out(1.5)"}}, {B8_REV+0.18:.3f});
tl.fromTo("#b8-p3", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.16, ease:"back.out(1.5)"}}, {B8_REV+0.28:.3f});
tl.fromTo("#b8-p4", {{opacity:0, scale:0.75}}, {{opacity:1, scale:1, duration:0.16, ease:"back.out(1.5)"}}, {B8_REV+0.38:.3f});

// ★ TRANSITION 5 (B8 -> Live Speaker OUT): Reverse Iris Collapse + Electric Sweep Bar! ★
tl.to("#b8-orbit", {{clipPath:"circle(0% at 50% 50%)", duration:0.32, ease:"power3.in"}}, {B8_E-0.24:.3f});
tl.fromTo("#tr-sweep", {{opacity:0.92, x:-180}}, {{opacity:0, x:1160, duration:0.34, ease:"power3.out", immediateRender:false}}, {B8_E-0.12:.3f});
tl.set("#b8-orbit", {{opacity:0, clipPath:"none"}}, {B8_E+0.12:.3f});

// ★ TRANSITION 6 (Live Speaker -> B10A Sneaker): 3-Blade Vertical Shutter Slam! ★
tl.fromTo("#tr-bl1", {{opacity:1, skewX:-14, x:-650}}, {{x:1450, duration:0.42, ease:"power3.inOut", immediateRender:false}}, {B10A_S-0.14:.3f});
tl.fromTo("#tr-bl2", {{opacity:1, skewX:-14, x:-650}}, {{x:1450, duration:0.42, ease:"power3.inOut", immediateRender:false}}, {B10A_S-0.08:.3f});
tl.fromTo("#tr-bl3", {{opacity:1, skewX:-14, x:-650}}, {{x:1450, duration:0.42, ease:"power3.inOut", immediateRender:false}}, {B10A_S-0.02:.3f});
tl.set("#tr-bl1, #tr-bl2, #tr-bl3", {{opacity:0}}, {B10A_S+0.44:.3f});
tl.fromTo("#b10-shoe", {{opacity:1, x:1080}}, {{x:0, duration:0.28, ease:"expo.out"}}, {B10A_S:.3f});
tl.fromTo("#b10-card", {{rotateY:-18, scale:0.88}}, {{rotateY:6, scale:1.04, duration:0.85, ease:"power1.out"}}, {B10A_S+0.06:.3f});
tl.set("#b10-shoe", {{opacity:0}}, {B10B_S+0.36:.3f});

// ★ TRANSITION 7 -> B10B Split #2 Amazon: Slide-Down + Blue Slam Bar! ★
tl.fromTo("#b10-split", {{opacity:1, y:-830}}, {{opacity:1, y:0, duration:0.34, ease:"expo.out"}}, {B10B_S:.3f});
tl.fromTo("#tr-split-bar", {{opacity:0.95, y:-830, scaleY:1.8}}, {{opacity:0, y:0, scaleY:0.2, duration:0.36, ease:"expo.out", immediateRender:false}}, {B10B_S:.3f});
tl.to("#st-1", {{opacity:1, backgroundColor:"#2563EB", color:"#FFFFFF", scale:1.05, duration:0.17}}, {M(29.22):.3f});
tl.to("#vid-sh", {{scale:1.08, duration:0.46, ease:"power2.out"}}, {M(29.22):.3f});
tl.to("#st-1", {{opacity:0.45, backgroundColor:"#FFFFFF", color:"#182032", scale:1, duration:0.14}}, {M(30.55):.3f});
tl.to("#st-2", {{opacity:1, backgroundColor:"#2563EB", color:"#FFFFFF", scale:1.05, duration:0.17}}, {M(30.62):.3f});
tl.to("#vid-sh", {{scale:1.22, duration:0.50, ease:"power2.out"}}, {M(30.62):.3f});
tl.to("#st-2", {{opacity:0.45, backgroundColor:"#FFFFFF", color:"#182032", scale:1, duration:0.14}}, {M(32.22):.3f});
tl.to("#st-3", {{opacity:1, backgroundColor:"#2563EB", color:"#FFFFFF", scale:1.05, duration:0.17}}, {M(32.28):.3f});
tl.set("#b10-split", {{opacity:0}}, {B11_S+0.36:.3f});

// ★ TRANSITION 8 -> B11 Stem: Skewed Editorial Wipe In! ★
tl.fromTo("#b11-stem", {{opacity:1, x:1080, skewX:-6}}, {{x:0, skewX:0, duration:0.32, ease:"expo.out"}}, {B11_S:.3f});
tl.fromTo("#tr-sweep", {{opacity:0.92, x:1160}}, {{opacity:0, x:-180, duration:0.34, ease:"expo.out", immediateRender:false}}, {B11_S:.3f});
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
tl.set("#b11-stem", {{opacity:0}}, {B12_S+0.34:.3f});

// ★ TRANSITION 9 -> B12 Data & Ads: Twin Gate Part-Open + Money Explosion! ★
tl.fromTo("#b12-sell", {{opacity:1, clipPath:"inset(50% 0% 50% 0%)"}}, {{clipPath:"inset(0% 0% 0% 0%)", duration:0.32, ease:"expo.out"}}, {B12_S:.3f});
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
tl.set("#b12-sell", {{opacity:0, clipPath:"none"}}, {B13_S+0.36:.3f});

// ★ TRANSITION 10 -> B13 Split #3: Swipe-Down Shutter + Blue Slam Bar! ★
tl.fromTo("#b13-split", {{opacity:1, y:-830}}, {{opacity:1, y:0, duration:0.34, ease:"expo.out"}}, {B13_S:.3f});
tl.fromTo("#tr-split-bar", {{opacity:0.95, y:-830, scaleY:1.8}}, {{opacity:0, y:0, scaleY:0.2, duration:0.36, ease:"expo.out", immediateRender:false}}, {B13_S:.3f});
tl.fromTo("#b13-phone", {{rotateY:16, scale:0.94}}, {{rotateY:0, scale:1, duration:0.38, ease:"expo.out"}}, {B13_S+0.06:.3f});
tl.set("#b13-split", {{opacity:0}}, {B14_S+0.38:.3f});

// ★★★ TRANSITION 11 -> REDESIGNED BEAT 14: 3D Crash-Zoom Portal Plunge into AI Detective War Room! ★★★
tl.fromTo("#b14-ai", {{opacity:1, clipPath:"circle(0% at 50% 45%)"}}, {{clipPath:"circle(150% at 50% 45%)", duration:0.38, ease:"expo.out"}}, {B14_S:.3f});
tl.fromTo("#tr-portal", {{opacity:0.95, scale:0.08}}, {{opacity:0, scale:1.50, duration:0.48, ease:"expo.out", immediateRender:false}}, {B14_S:.3f});

// 5-Angle Dynamic 3D Camera Sequence inside War Room (zero HUD collision, full frame clarity!)
tl.fromTo("#b14-cam", {{scale:1.34, x:0, y:165, rotateX:12, rotateY:-8}}, {{scale:1.12, x:0, y:55, rotateX:4, rotateY:0, duration:1.25, ease:"power3.out"}}, {B14_S:.3f});
tl.to("#b14-cam", {{scale:1.26, x:175, y:25, rotateY:10, rotateX:3, duration:0.44, ease:"expo.inOut"}}, 47.80);   // Whip-Pan LEFT -> Agent A
tl.to("#b14-cam", {{scale:1.26, x:-175, y:25, rotateY:-10, rotateX:3, duration:0.48, ease:"expo.inOut"}}, 49.15); // Whip-Pan RIGHT -> Agent B
tl.to("#b14-cam", {{scale:1.24, x:0, y:-75, rotateY:0, rotateX:8, duration:0.42, ease:"expo.inOut"}}, 50.45);    // Tilt DOWN -> Holo-Table Roulette
tl.to("#b14-cam", {{scale:1.00, x:0, y:0, rotateY:0, rotateX:0, duration:0.52, ease:"expo.out"}}, {B14_PRED:.3f}); // ★ Crash Pull-Back 98.4% Lock!

// Pedestal continuous radar spin + agent idle motions + plasma orbs
tl.to("#holo-cw", {{rotation:360, transformOrigin:"50% 50%", duration:7.20, ease:"none"}}, {B14_S:.3f});
tl.to("#holo-ccw", {{rotation:-360, transformOrigin:"50% 50%", duration:7.20, ease:"none"}}, {B14_S:.3f});
tl.to("#ag-a-lens", {{rotation:16, transformOrigin:"-22px 0px", duration:0.55, yoyo:true, repeat:7, ease:"sine.inOut"}}, 47.60);
tl.to("#ag-b-arm", {{rotation:-18, transformOrigin:"0px 0px", duration:0.50, yoyo:true, repeat:7, ease:"sine.inOut"}}, 48.20);
tl.to("#agc-ping", {{attr:{{r:48}}, opacity:0.85, duration:0.75, repeat:6, ease:"power1.out"}}, {B14_S+0.30:.3f});
{chr(10).join(wr_orbs_js)}

// ★ Visual Guessing Roulette Sequence (Headphones 38% SKIP -> Smartwatch 64% SKIP -> Nike Sneaker 98.4% LOCK!) ★
tl.fromTo("#guess-1", {{opacity:0, scale:0.65}}, {{opacity:1, scale:1, duration:0.20, ease:"back.out(1.6)"}}, 49.40);
tl.set("#ai-pct", {{textContent:"TESTING GUESS #1: HEADPHONES… 38%"}}, 49.45);
tl.to("#ai-bar-fill", {{width:"38%", duration:0.45, ease:"power2.out"}}, 49.45);
tl.fromTo("#rej-1", {{opacity:0, scale:1.35}}, {{opacity:1, scale:1, duration:0.16, ease:"back.out(1.8)"}}, 49.95);
tl.to("#guess-1", {{opacity:0, scale:0.70, duration:0.16}}, 50.24);

tl.fromTo("#guess-2", {{opacity:0, scale:0.65}}, {{opacity:1, scale:1, duration:0.20, ease:"back.out(1.6)"}}, 50.42);
tl.set("#ai-pct", {{textContent:"TESTING GUESS #2: SMARTWATCH… 64%"}}, 50.45);
tl.to("#ai-bar-fill", {{width:"64%", duration:0.40, ease:"power2.out"}}, 50.45);
tl.fromTo("#rej-2", {{opacity:0, scale:1.35}}, {{opacity:1, scale:1, duration:0.16, ease:"back.out(1.8)"}}, 50.90);
tl.to("#guess-2", {{opacity:0, scale:0.70, duration:0.16}}, 51.35);

// ★ TARGET LOCKED: 98.4% MATCH NIKE SNEAKER! ★
tl.fromTo("#ai-pred", {{opacity:0, scale:0.55, y:30}}, {{opacity:1, scale:1, y:0, duration:0.36, ease:"back.out(1.8)"}}, {B14_PRED:.3f});
tl.to("#lock-brackets", {{opacity:1, stroke:"#10B981", scale:0.86, transformOrigin:"50% 50%", duration:0.28, ease:"back.out(1.7)"}}, {B14_PRED:.3f});
tl.set("#ai-pct", {{textContent:"★ TARGET LOCKED · 98.4% MATCH ★", color:"#6EE7B7"}}, {B14_PRED+0.08:.3f});
tl.to("#ai-bar-fill", {{width:"98.4%", duration:0.36, ease:"expo.out"}}, {B14_PRED:.3f});
tl.to(".ag-eye", {{fill:"#10B981", duration:0.20}}, {B14_PRED+0.12:.3f});
{chr(10).join(wr_rays_js)}

// ★ TRANSITION 12 (B14 -> Live Speaker OUT): 3D Vortex Portal Collapse Back to Talking Head! ★
tl.to("#b14-ai", {{clipPath:"circle(0% at 50% 45%)", duration:0.34, ease:"power3.in"}}, {B14_E-0.28:.3f});
tl.fromTo("#tr-portal", {{opacity:0.95, scale:1.45}}, {{opacity:0, scale:0.06, duration:0.38, ease:"power3.inOut", immediateRender:false}}, {B14_E-0.24:.3f});
tl.set("#b14-ai", {{opacity:0, clipPath:"none"}}, {B14_E+0.12:.3f});

// Beat 15-16
tl.fromTo("#b15-mid", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.19, ease:"expo.out"}}, {B15A_S:.3f});
tl.to("#b15-mid", {{opacity:0, duration:0.09}}, {B15A_E:.3f});
tl.fromTo("#b15-dual", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.19, ease:"expo.out"}}, {B15B_S:.3f});
tl.fromTo("#b15-strike", {{scaleX:0}}, {{scaleX:1, duration:0.20, ease:"power3.out"}}, {B15B_STK:.3f});
tl.to("#b15-dual", {{opacity:0, duration:0.09}}, {B15B_E:.3f});

// ★ TRANSITION 13 -> B16 Split #4: Swipe-Down Shutter + Blue Slam Bar! ★
tl.fromTo("#b16-split", {{opacity:1, y:-830}}, {{opacity:1, y:0, duration:0.34, ease:"expo.out"}}, {B16_S:.3f});
tl.fromTo("#tr-split-bar", {{opacity:0.95, y:-830, scaleY:1.8}}, {{opacity:0, y:0, scaleY:0.2, duration:0.36, ease:"expo.out", immediateRender:false}}, {B16_S:.3f});
tl.fromTo("#b16-phone", {{rotateY:-16, scale:0.94}}, {{rotateY:0, scale:1, duration:0.38, ease:"expo.out"}}, {B16_S+0.06:.3f});
tl.fromTo("#b16-pred", {{opacity:0, scale:0.82}}, {{opacity:1, scale:1, duration:0.22, ease:"back.out(1.5)"}}, {B16_PRED:.3f});
tl.set("#b16-split", {{opacity:0}}, {B17_S+0.34:.3f});

// ★ TRANSITION 14 -> B17 Landlord HQ: Dual Gate Zoom-Open Reveal! ★
tl.fromTo("#b17-fac", {{opacity:1, clipPath:"inset(0% 50% 0% 50%)"}}, {{clipPath:"inset(0% 0% 0% 0%)", duration:0.32, ease:"expo.out"}}, {B17_S:.3f});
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
tl.to("#ll-hat", {{y:-16, rotation:14, transformOrigin:"50% 100%", duration:0.28, yoyo:true, repeat:1, ease:"back.out(1.6)"}}, {B17_CLIM:.3f});
tl.fromTo("#ll-spark", {{opacity:0}}, {{opacity:1, duration:0.18, yoyo:true, repeat:3}}, {B17_CLIM:.3f});
tl.to("#b17-cam", {{scale:1.08, duration:0.65, ease:"power2.out"}}, {B17_CLIM-0.12:.3f});
{chr(10).join(br_rays_js)}
tl.to("#eq1", {{scaleY:1.8, transformOrigin:"50% 100%", duration:0.32, yoyo:true, repeat:8}}, {B17_S+0.1:.3f});
tl.to("#eq2", {{scaleY:0.5, transformOrigin:"50% 100%", duration:0.26, yoyo:true, repeat:10}}, {B17_S+0.14:.3f});
tl.to("#eq3", {{scaleY:1.9, transformOrigin:"50% 100%", duration:0.30, yoyo:true, repeat:9}}, {B17_S+0.18:.3f});
tl.to("#eq4", {{scaleY:0.6, transformOrigin:"50% 100%", duration:0.28, yoyo:true, repeat:10}}, {B17_S+0.22:.3f});
{chr(10).join(pkt_js)}

// ★ TRANSITION 15 (B17 -> Live Speaker OUT): Twin Paper Curtains Peel Left/Right Revealing Speaker! ★
tl.set("#tr-curt-l, #tr-curt-r", {{opacity:1, x:0}}, {B17_E-0.02:.3f});
tl.set("#b17-fac", {{opacity:0, clipPath:"none"}}, {B17_E+0.02:.3f});
tl.to("#tr-curt-l", {{x:-620, duration:0.38, ease:"power3.inOut"}}, {B17_E:.3f});
tl.to("#tr-curt-r", {{x:620, duration:0.38, ease:"power3.inOut"}}, {B17_E:.3f});
tl.set("#tr-curt-l, #tr-curt-r", {{opacity:0, x:0}}, {B17_E+0.40:.3f});

// Beat 18 + CTA 3D Perspective Fold-In!
tl.fromTo("#b18-mid", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:0.20, ease:"expo.out"}}, {B18A_S:.3f});
tl.to("#b18-mid", {{opacity:0, duration:0.11}}, {B18A_E:.3f});
tl.fromTo("#b18-badge", {{opacity:0, scale:0.84}}, {{opacity:1, scale:1, duration:0.22, ease:"back.out(1.6)"}}, {B18B_S:.3f});
tl.to("#b18-badge", {{opacity:0, duration:0.11}}, {B18B_E-0.10:.3f});

tl.fromTo("#b18-end", {{opacity:1, clipPath:"circle(0% at 50% 50%)"}}, {{clipPath:"circle(150% at 50% 50%)", duration:0.34, ease:"expo.out"}}, {CTA_S:.3f});
tl.fromTo("#tr-iris", {{opacity:0.9, scale:0.06}}, {{opacity:0, scale:1.35, duration:0.42, ease:"expo.out", immediateRender:false}}, {CTA_S:.3f});
tl.fromTo("#b18-card", {{rotateY:-22, rotateX:10, scale:0.84, opacity:0}}, {{rotateY:0, rotateX:0, scale:1, opacity:1, duration:0.44, ease:"expo.out"}}, {CTA_S+0.04:.3f});
tl.to("#cta-btn", {{scale:0.91, duration:0.08, ease:"power2.in"}}, {CTA_S+0.68:.3f});
tl.to("#cta-btn", {{scale:1.06, backgroundColor:"#059669", boxShadow:"0 18px 44px rgba(5,150,105,0.42)", duration:0.20, ease:"back.out(1.8)"}}, {CTA_S+0.76:.3f});
tl.set("#cta-lbl", {{textContent:"Following ✓"}}, {CTA_S+0.78:.3f});
tl.fromTo("#cta-ring", {{scale:0.96, opacity:0.9}}, {{scale:1.28, opacity:0, duration:0.46, ease:"power2.out"}}, {CTA_S+0.78:.3f});
tl.to("#cta-btn", {{scale:1.0, duration:0.15}}, {CTA_S+0.96:.3f});
tl.fromTo("#cta-save", {{scale:1}}, {{scale:1.22, duration:0.18, yoyo:true, repeat:1, ease:"back.out(1.6)"}}, {CTA_S+1.22:.3f});
tl.set("#save-path", {{fill:"#2563EB"}}, {CTA_S+1.22:.3f});

{chr(10).join(cap_js)}

window.__timelines = window.__timelines || {{}};
window.__timelines["reel-v8"] = tl;
</script>
</body>
</html>
"""

out_html = os.path.join(PROJ, "index.html")
with open(out_html, "w", encoding="utf-8") as f:
    f.write(page_html)
print(f"WROTE V8 {out_html} ({len(page_html):,} bytes, {len(cap_html)} captions, B14={B14_S:.2f}-{B14_E:.2f}, DUR={DUR:.2f}s)")
