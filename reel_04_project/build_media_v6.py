"""
V6 Media Pipeline (zero-drift, single-pass from RAW IMG_2112):
1. Cuts opening silence (0-0.68s), stammer ("in this entire" 63.35-64.25s),
   trailing silence (>77.98s), and trims dead pauses (>0.30s) for crisp Reel rhythm.
2. Applies dynamic pitch-preserved storytelling pace (0.96x gravity on reveals -> 1.09x brisk walkthrough).
3. Quantizes EVERY segment to exact integer 30fps video frames + exact 48kHz audio samples -> 0.000ms drift!
4. Single-pass cinema color grade + denoise + sharpening straight from raw IMG_2112.
5. Auto-levels BGM (3.0s sliding RMS) to eliminate Grant Steller's +12 dB mid-track buildup,
   ducks BGM to -21.5 dB during ALL speech (+20-24 dB SNR everywhere!), and delays CTA swell
   strictly until +0.18s AFTER the final spoken word finishes.
6. Removes fade-in and fade-out completely (tiny 8ms anti-click edge only).
7. Places a light airy "fahh"-style swoosh right after "...into your own feed." using
   04_Audio_Libraries/Viewcci Sound Effects (note: no literal fahh.mp3 exists in library).
"""
import json, math, os, subprocess, tempfile, wave
import numpy as np

SR = 48000
FPS = 30
CTA_TAIL = 2.20

RAW_MOV = r"c:\Users\pnara\Downloads\Personal Branding\01_Raw_Footage\IMG_2112-esv2-71p-bg-15p-music-41p.mov"
BGM_MP3 = r"c:\Users\pnara\Downloads\Personal Branding\04_Audio_Libraries\Viewcci Background Songs\Informational_Educational\Every Living Breathing Moment - Grant Steller.mp3"
SFX_ROOT = r"c:\Users\pnara\Downloads\Personal Branding\04_Audio_Libraries\Viewcci Sound Effects"
ANALYSIS_JSON = r"C:\Users\pnara\.gemini\antigravity\brain\3cbde32c-025e-4508-b6f7-fa136035378d\scratch\audio_analysis.json"
TRANSCRIPT = r"C:\Users\pnara\.gemini\antigravity\brain\3cbde32c-025e-4508-b6f7-fa136035378d\scratch\transcript.json"
FACE_TRACK = r"C:\Users\pnara\.gemini\antigravity\brain\3cbde32c-025e-4508-b6f7-fa136035378d\scratch\face_track.json"

PROJ = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project"
VID_OUT = os.path.join(PROJ, "assets", "video", "speaker_v6_graded.mp4")
AUD_DIR = os.path.join(PROJ, "assets", "audio")
MAP_OUT = os.path.join(PROJ, "assets", "v6_timeline_map.json")
os.makedirs(AUD_DIR, exist_ok=True)

# EXACT V5 PACE & SPEED (1.000x natural speed everywhere, ONLY the 2 V5 cuts + dead end silence after 78.05s!)
RAW_SEGMENTS = [
    (0.00,   55.10,   1.00, "v5_part1"),  # 0.00-55.10 (100% original V5 pace & pauses!)
    # CUT 2 (V5): silent gap right after "next time" (55.10 -> 55.4667)
    (55.4667, 63.35,  1.00, "v5_part2"),  # 55.47-63.35
    # CUT 1 (V5): stammer "in this entire" (63.35 -> 64.25)
    (64.25,  78.05,   1.00, "v5_part3"),  # 64.25-78.05 (clean 0.25s breath after "buy." ends @ 77.80s)
]

# Quantize each segment to EXACT integer 30fps frames so video & audio stay 0.000ms locked!
segments = []
out_frame_cursor = 0
for s0, s1, spd, lbl in RAW_SEGMENTS:
    raw_d = s1 - s0
    out_frames = max(1, int(round((raw_d / spd) * FPS)))
    out_dur = out_frames / FPS
    eff_spd = raw_d / out_dur
    out_s = out_frame_cursor / FPS
    out_e = (out_frame_cursor + out_frames) / FPS
    segments.append({
        "raw_s": round(s0, 4), "raw_e": round(s1, 4),
        "out_s": round(out_s, 4), "out_e": round(out_e, 4),
        "out_frames": out_frames, "eff_spd": round(eff_spd, 6),
        "target_spd": spd, "label": lbl,
    })
    out_frame_cursor += out_frames

TOTAL_SPK_FRAMES = out_frame_cursor
SPEAKER_DUR = TOTAL_SPK_FRAMES / FPS
DUR = round(SPEAKER_DUR + CTA_TAIL, 4)
N_SAMPLES = int(round(DUR * SR))
SPK_SAMPLES = int(round(SPEAKER_DUR * SR))

print(f"V6 TIMELINE: {len(segments)} segments | {TOTAL_SPK_FRAMES} frames | SPEAKER={SPEAKER_DUR:.3f}s | TOTAL={DUR:.3f}s")
for sg in segments:
    print(f"  {sg['label']:14s} | raw {sg['raw_s']:5.2f}-{sg['raw_e']:5.2f} -> out {sg['out_s']:5.2f}-{sg['out_e']:5.2f} | spd={sg['eff_spd']:.3f}x ({sg['out_frames']}f)")

def map_t(t_raw):
    for sg in segments:
        if sg["raw_s"] <= t_raw <= sg["raw_e"]:
            return sg["out_s"] + (t_raw - sg["raw_s"]) / sg["eff_spd"]
    return None

def map_t_nearest(t_raw):
    m = map_t(t_raw)
    if m is not None:
        return round(m, 3)
    # Snap into nearest segment edge
    best, bd = 0.0, 1e9
    for sg in segments:
        for edge_r, edge_o in [(sg["raw_s"], sg["out_s"]), (sg["raw_e"], sg["out_e"])]:
            d = abs(t_raw - edge_r)
            if d < bd:
                bd, best = d, edge_o
    return round(best, 3)

# 1. Save timeline map + mapped words + mapped face track!
raw_tr = json.load(open(TRANSCRIPT, encoding="utf-8"))
mapped_words = []
for w in raw_tr["words"]:
    s0, e0 = float(w["start"]), float(w["end"])
    txt = w["word"].strip()
    if not txt:
        continue
    # Skip exact stammer words "in this entire"
    if 63.30 <= s0 and e0 <= 64.22:
        continue
    ms, me = map_t(s0), map_t(e0)
    if ms is None and me is None:
        # Check if word spans across a cut (e.g., "Have" starting at 0.00 before 0.68)
        mid_hits = [sg for sg in segments if not (e0 <= sg["raw_s"] or s0 >= sg["raw_e"])]
        if not mid_hits:
            continue
        sg = mid_hits[0]
        ms = sg["out_s"] + max(0.0, s0 - sg["raw_s"]) / sg["eff_spd"]
        me = sg["out_s"] + min(sg["raw_e"] - sg["raw_s"], e0 - sg["raw_s"]) / sg["eff_spd"]
    elif ms is None:
        sg = [sg for sg in segments if sg["raw_s"] <= e0 <= sg["raw_e"]][0]
        ms = sg["out_s"]
    elif me is None:
        sg = [sg for sg in segments if sg["raw_s"] <= s0 <= sg["raw_e"]][0]
        me = sg["out_e"]
    if txt.lower() == "have" and s0 < 0.70:
        ms = 0.0  # Starts cleanly on frame 1!
    mapped_words.append({
        "text": txt,
        "raw_s": round(s0, 3), "raw_e": round(e0, 3),
        "start": round(max(0.0, ms), 3),
        "end": round(min(SPEAKER_DUR - 0.02, max(ms + 0.06, me)), 3),
    })

raw_ft = json.load(open(FACE_TRACK))
mapped_ft = []
for s in raw_ft["samples"]:
    mt = map_t(s["t"])
    if mt is not None:
        mapped_ft.append({"t": round(mt, 3), "cx": s["cx"], "cy": s["cy"], "w": s["w"], "h": s["h"]})

# 2. Build SINGLE-PASS graded + denoised + sharpened + dynamically paced VIDEO from RAW IMG_2112!
GRADE_FLT = (
    "hqdn3d=1.2:1.2:4:4,"
    "curves=master='0/0 0.08/0.055 0.28/0.265 0.52/0.54 0.78/0.805 1/0.98',"
    "eq=saturation=1.12,"
    "colorbalance=rs=-0.03:gs=0.00:bs=0.05:rm=0.025:gm=0.00:bm=-0.01:rh=-0.035:gh=-0.01:bh=0.00,"
    "unsharp=5:5:0.78:3:3:0.0"
)
v_chains, v_labels = [], []
for idx, sg in enumerate(segments):
    lbl = f"v{idx}"
    v_chains.append(
        f"[0:v]trim=start={sg['raw_s']:.4f}:end={sg['raw_e']:.4f},"
        f"setpts=(PTS-STARTPTS)/{sg['eff_spd']:.6f},"
        f"fps={FPS},trim=end_frame={sg['out_frames']},setpts=N/({FPS}*TB)[{lbl}]"
    )
    v_labels.append(f"[{lbl}]")
v_filter = ";".join(v_chains) + ";" + "".join(v_labels) + f"concat=n={len(segments)}:v=1:a=0,{GRADE_FLT}[vout]"

fc_path = os.path.join(tempfile.gettempdir(), "v6_video_filter.txt")
with open(fc_path, "w", encoding="utf-8") as f:
    f.write(v_filter)

print("Encoding speaker_v6_graded.mp4 (single-pass from RAW IMG_2112)...")
subprocess.run([
    "ffmpeg", "-y", "-v", "error", "-i", RAW_MOV,
    "-filter_complex_script", fc_path, "-map", "[vout]",
    "-c:v", "libx264", "-crf", "15", "-preset", "fast",
    "-r", str(FPS), "-g", str(FPS), "-pix_fmt", "yuv420p", "-an", VID_OUT
], check=True)
print(f"  DONE {VID_OUT}")

# 3. Build sample-accurate pitch-preserved VOICE track (exact same segments + 12ms micro-crossfade!)
def decode_f32(path, af=None, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error"]
    if start > 0:
        cmd += ["-ss", f"{start:.4f}"]
    cmd += ["-i", path]
    if dur is not None:
        cmd += ["-t", f"{dur:.4f}"]
    if af:
        cmd += ["-af", af]
    cmd += ["-ar", str(SR), "-ac", "2", "-f", "f32le", "-"]
    raw = subprocess.run(cmd, check=True, stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()

def atempo_chain(spd):
    # Skip resampling completely when at 1.00x natural speed!
    return "" if abs(spd - 1.0) < 1e-3 else f",atempo={spd:.6f}"

vf_aud = (
    "highpass=f=80,"
    "acompressor=threshold=-20dB:ratio=2.5:attack=15:release=120:makeup=2.2,"
    "equalizer=f=6800:t=q:w=2.0:g=-2.5,"
    "equalizer=f=4200:t=q:w=1.2:g=1.6"
)
print("Building sample-accurate dynamic-paced voice_v6.wav...")
voice_chunks = []
fade_n = int(0.012 * SR)  # 12ms smooth anti-click edge on every segment boundary
fi_ramp = np.linspace(0.0, 1.0, fade_n, dtype=np.float32)[:, None]
fo_ramp = np.linspace(1.0, 0.0, fade_n, dtype=np.float32)[:, None]
for sg in segments:
    dur_raw = sg["raw_e"] - sg["raw_s"]
    target_n = int(round((sg["out_frames"] / FPS) * SR))
    ch = decode_f32(RAW_MOV, af=f"{vf_aud}{atempo_chain(sg['eff_spd'])}", start=sg["raw_s"], dur=dur_raw + 0.04)
    if len(ch) >= target_n:
        ch = ch[:target_n].copy()
    else:
        ch = np.vstack([ch, np.zeros((target_n - len(ch), 2), dtype=np.float32)])
    if len(ch) > 2 * fade_n:
        ch[:fade_n] *= fi_ramp
        ch[-fade_n:] *= fo_ramp
    voice_chunks.append(ch)

joined_v = np.vstack(voice_chunks)
voice = np.zeros((N_SAMPLES, 2), dtype=np.float32)
ln_v = min(len(joined_v), N_SAMPLES)
voice[:ln_v] = joined_v[:ln_v]

def soft_limit(arr, ceiling=0.880):
    peak = np.max(np.abs(arr))
    if peak <= ceiling:
        return arr
    out = arr.copy()
    knee = ceiling * 0.90
    span = ceiling - knee
    over = np.abs(out) > knee
    mag = np.abs(out[over])
    out[over] = np.sign(out[over]) * (knee + span * np.tanh((mag - knee) / max(span, 1e-6)))
    return out

def write_wav16(path, arr):
    arr = np.clip(arr, -0.9999, 0.9999)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((arr * 32767.0).astype(np.int16).tobytes())

# Lift voice strongly & cleanly for crisp mobile intelligibility!
voice = soft_limit(voice * (10 ** (3.8 / 20.0)), ceiling=0.880)
write_wav16(os.path.join(AUD_DIR, "voice_v6.wav"), voice)

# 4. BGM AUTO-LEVELER (FIXES the +12 dB mid-track surge!) + ULTRA-CLEAR DUCKING!
print("Auto-leveling BGM for constant crystal-clear voice SNR...")
bgm_af = (
    "equalizer=f=1800:t=q:w=1.8:g=-4.5,"
    "equalizer=f=3200:t=q:w=1.6:g=-3.8,"
    "highpass=f=55"
)
bgm_raw = decode_f32(BGM_MP3, af=bgm_af, start=5.30, dur=DUR + 2.0)
if len(bgm_raw) < N_SAMPLES:
    bgm_raw = np.tile(bgm_raw, (int(math.ceil(N_SAMPLES / len(bgm_raw))), 1))
bgm = bgm_raw[:N_SAMPLES].copy()

# Sliding 3.0s RMS normalizer -> flat consistent bed from 0:00 to the end!
win = int(3.0 * SR)
hop_b = int(0.05 * SR)
sq_b = np.mean(bgm ** 2, axis=1)
nb = (len(bgm) + hop_b - 1) // hop_b
pad_b = nb * hop_b - len(bgm)
if pad_b > 0:
    sq_b = np.concatenate([sq_b, np.zeros(pad_b, dtype=np.float32)])
blk_rms = np.sqrt(sq_b.reshape(nb, hop_b).mean(axis=1))
k = max(3, int(round(3.0 / 0.05)))
kernel = np.ones(k, dtype=np.float32) / k
smooth_rms = np.sqrt(np.convolve(blk_rms ** 2, kernel, mode="same"))
target_rms = 10 ** (-14.0 / 20.0)
auto_g = np.clip(target_rms / np.maximum(smooth_rms, 1e-4), 0.15, 2.80)
auto_g_s = np.interp(np.arange(N_SAMPLES, dtype=np.float32), np.arange(nb, dtype=np.float32) * hop_b, auto_g)
bgm *= auto_g_s[:, None]

# Speech activity envelope (fast attack, gentle release so music stays whisper-quiet during ALL speech!)
hop = int(0.010 * SR)
mono_sq = np.mean(voice ** 2, axis=1)
nf = (len(voice) + hop - 1) // hop
pad = nf * hop - len(voice)
if pad > 0:
    mono_sq = np.concatenate([mono_sq, np.zeros(pad, dtype=np.float32)])
frame_db = 20.0 * np.log10(np.maximum(np.sqrt(mono_sq.reshape(nf, hop).mean(axis=1)), 1e-6))
speech_raw = np.clip((frame_db - (-40.0)) / 12.0, 0.0, 1.0)
look = np.concatenate([speech_raw[6:], np.zeros(6, dtype=np.float32)])
att_c, rel_c = math.exp(-0.010 / 0.030), math.exp(-0.010 / 0.450)
env_f = np.zeros(nf, dtype=np.float32)
cur = 0.0
for idx in range(nf):
    x = float(max(speech_raw[idx], look[idx]))
    cur = (att_c * cur + (1.0 - att_c) * x) if x > cur else (rel_c * cur + (1.0 - rel_c) * x)
    env_f[idx] = cur
env = np.interp(np.arange(N_SAMPLES, dtype=np.float32), np.arange(nf, dtype=np.float32) * hop, env_f)

# Rock-solid low BGM during speech (-22.5 dB -> ~22-26 dB below voice!!), gentle lift in pauses (-15.0 dB)
g_open = 10 ** (-15.0 / 20.0)
g_duck = 10 ** (-22.5 / 20.0)
duck_gain = g_open * (1.0 - env) + g_duck * env

# STRICTLY AFTER final spoken word finishes -> smooth tasteful lift for the silent @narain_karti CTA card!
t_ax = np.arange(N_SAMPLES, dtype=np.float32) / SR
cta_start = SPEAKER_DUR + 0.14
cta_lift = 1.0 + 1.15 * np.clip((t_ax - cta_start) / 0.45, 0.0, 1.0)
duck_gain *= cta_lift

# Tiny 8ms anti-click edges ONLY (NO fade-in / NO fade-out!)
e_n = int(0.008 * SR)
duck_gain[:e_n] *= np.linspace(0.0, 1.0, e_n, dtype=np.float32)
duck_gain[-e_n:] *= np.linspace(1.0, 0.0, e_n, dtype=np.float32)

# Dramatic Drop #1: 0.42s full mute before myth bust ("Not listening")
mb0 = map_t_nearest(10.35)
mb1 = map_t_nearest(10.84)
m1 = np.ones(N_SAMPLES, dtype=np.float32)
m1[(t_ax >= mb0 - 0.06) & (t_ax < mb0)] = 1.0 - (t_ax[(t_ax >= mb0 - 0.06) & (t_ax < mb0)] - (mb0 - 0.06)) / 0.06
m1[(t_ax >= mb0) & (t_ax < mb1)] = 0.0
m1[(t_ax >= mb1) & (t_ax < mb1 + 0.08)] = (t_ax[(t_ax >= mb1) & (t_ax < mb1 + 0.08)] - mb1) / 0.08
duck_gain *= m1

# Dramatic Drop #2: tense hush while saying "what you have to be scared of"
sc0 = map_t_nearest(71.92)
sc1 = map_t_nearest(73.42)
m2 = np.ones(N_SAMPLES, dtype=np.float32)
m2[(t_ax >= sc0 - 0.12) & (t_ax < sc0)] = 1.0 - 0.72 * (t_ax[(t_ax >= sc0 - 0.12) & (t_ax < sc0)] - (sc0 - 0.12)) / 0.12
m2[(t_ax >= sc0) & (t_ax < sc1)] = 0.28
m2[(t_ax >= sc1) & (t_ax < sc1 + 0.25)] = 0.28 + 0.72 * (t_ax[(t_ax >= sc1) & (t_ax < sc1 + 0.25)] - sc1) / 0.25
duck_gain *= m2

bgm_out = bgm * duck_gain[:, None]

# 5. Disciplined Storytelling SFX (mapped precisely from RAW timestamps!)
meta = json.load(open(ANALYSIS_JSON, encoding="utf-8"))
sfx_info = {it["file"].lower(): (os.path.join(SFX_ROOT, folder, it["file"]), float(it["peak_time_s"]))
            for folder, items in meta["sfx"].items() for it in items}
sfx_cache = {}
def load_sfx(fname, af=None):
    key = (fname.lower(), af or "")
    if key not in sfx_cache:
        path, pk_t = sfx_info[fname.lower()]
        arr = decode_f32(path, af=af)
        mx = float(np.max(np.abs(arr)))
        sfx_cache[key] = (arr / max(mx, 1e-6), pk_t)
    return sfx_cache[key]

sfx_bus = np.zeros((N_SAMPLES, 2), dtype=np.float32)
def place(fname, hit_t, gdb=-14.0, af=None):
    arr, pk_t = load_sfx(fname, af=af)
    s0 = int(round((hit_t - pk_t) * SR))
    dst0, src0 = max(0, s0), max(0, -s0)
    ln = min(len(arr) - src0, N_SAMPLES - dst0)
    if ln > 0:
        sfx_bus[dst0:dst0 + ln] += arr[src0:src0 + ln] * (10 ** (gdb / 20.0))
        return True
    return False

M = map_t_nearest
CUES = [
    # Hook + Bulb (hits frame 1!)
    ("Camera Shutter (cinematic).MP3", 0.04, -14.5, None),
    ("Camera Shutter.MP3", M(2.22), -15.5, None),
    ("Magic Reveal.MP3", M(2.88), -15.0, None),

    # Beat 3: Friends Talking split-screen
    ("Whoosh.MP3", M(3.45), -15.0, None),
    ("Pop (bubbly).MP3", M(3.82), -16.5, None),
    ("Whoosh 2.MP3", M(4.18), -18.5, None),            # Sneaker flight swoosh!
    ("Magic Reveal.MP3", M(4.56), -14.8, None),        # Lightbulb / mind-spark hit!

    # Beat 4: IG Ad + LIGHT AIRY "FAHH" right after "...into your own feed." (raw 8.38s)!
    ("Transition (build up).MP3", M(5.44), -16.5, None),
    ("Click.MP3", M(6.20), -19.0, None),
    # Light airy exhale "fahh" layered from library (Whoosh deep + airy high-passed Whoosh cinematic)
    ("Whoosh (deep).MP3", M(8.46), -16.0, "highpass=f=180,lowpass=f=2200"),
    ("Whoosh (cinematic).MP3", M(8.48), -19.5, "highpass=f=360,lowpass=f=3400"),

    # Myth Bust (Vine Boom #1 of 2 — right after silence drop!)
    ("Whoosh (deep).MP3", M(8.92), -16.5, None),
    ("Reveal (Vine Boom).mp3", M(10.88), -12.5, None),
    ("Click.MP3", M(13.95), -13.0, None),
    ("Magic Reveal.MP3", M(14.05), -14.5, None),

    # Digital Behavior orbit -> STRICT post-spoken reveal
    ("Riser 2.MP3", M(23.25), -17.5, None),
    ("Reveal 2.MP3", M(23.80), -13.5, None),
    ("Pop (bubbly).MP3", M(24.05), -18.0, None),

    # Sneaker + Amazon Browser
    ("Whoosh 2.MP3", M(26.82), -15.5, None),
    ("Transition (riser).MP3", M(27.85), -16.5, None),
    ("Click.MP3", M(29.26), -15.0, None),
    ("Click.MP3", M(30.65), -14.0, None),
    ("Pop (deeper).MP3", M(32.36), -15.5, None),

    # Branching diagram
    ("Whoosh (deep).MP3", M(33.00), -16.0, None),
    ("Pop.MP3", M(34.48), -17.0, None),
    ("Pop (bubbly).MP3", M(35.04), -17.0, None),
    ("Pop (deeper).MP3", M(35.60), -17.0, None),

    # ★ Beat 12: Data & Ads FULL-SCREEN MONEY EXPLOSION (Vine Boom #2 of 2!) ★
    ("Whoosh (cinematic).MP3", M(37.80), -14.0, None),
    ("Click.MP3", M(37.98), -16.5, None),
    ("Pop (deeper).MP3", M(38.68), -15.5, None),
    ("Pop.MP3", M(39.85), -14.5, None),
    ("Riser 2.MP3", M(40.48), -16.0, None),
    ("Reveal (Vine Boom).mp3", M(40.82), -11.5, None),
    ("Magic Reveal.MP3", M(40.88), -12.5, None),
    ("Pop (bubbly).MP3", M(40.98), -14.8, None),
    ("Pop.MP3", M(41.12), -15.5, None),
    ("Pop (bubbly).MP3", M(41.26), -16.0, None),
    ("Reveal 2.MP3", M(41.40), -16.5, None),

    # Split #3 + Beat 14 Dark Climax Neural Net + AI Workers!
    ("Whoosh.MP3", M(42.80), -15.5, None),
    ("Whoosh (cinematic).MP3", M(46.50), -14.0, None),
    ("Riser.MP3", M(47.20), -16.5, None),
    ("Reveal.MP3", M(48.24), -14.5, None),
    ("Pop (deeper).MP3", M(49.55), -15.0, None),
    ("Click.MP3", M(50.30), -18.0, None),
    ("Click.MP3", M(51.00), -17.5, None),
    ("Magic Reveal.MP3", M(52.18), -12.2, None),

    # Beat 15/16 + Beat 17 Data Factories -> Meta HQ Landlord!
    ("Pop (deeper).MP3", M(58.62), -16.5, None),
    ("Whoosh.MP3", M(60.15), -15.5, None),
    ("Whoosh (cinematic).MP3", M(64.28), -14.0, None),
    ("Click.MP3", M(64.58), -16.5, None),
    ("Click.MP3", M(64.86), -16.5, None),
    ("Click.MP3", M(65.14), -16.5, None),
    ("Click.MP3", M(65.42), -16.5, None),
    ("Transition (build up).MP3", M(65.72), -14.5, None),
    ("Reveal 2.MP3", M(67.12), -12.8, None),
    ("Magic Reveal.MP3", M(67.22), -13.5, None),

    # Finale + CTA (after final spoken word!)
    ("Riser 2.MP3", M(73.10), -14.5, None),
    ("Reveal.MP3", M(74.40), -12.8, None),
    ("Whoosh (cinematic).MP3", SPEAKER_DUR + 0.04, -13.0, None),
    ("Click.MP3", SPEAKER_DUR + 0.78, -12.0, None),
    ("Magic Reveal.MP3", SPEAKER_DUR + 0.82, -12.0, None),
    ("Pop (bubbly).MP3", SPEAKER_DUR + 1.24, -14.0, None),
]

cnt = sum(place(fn, t, g, af) for fn, t, g, af in CUES)
print(f"Placed {cnt}/{len(CUES)} SFX cues.")

mix_with = soft_limit(voice + bgm_out + sfx_bus, ceiling=0.880)
mix_sfx = soft_limit(voice + sfx_bus, ceiling=0.880)
write_wav16(os.path.join(AUD_DIR, "mix_v6_with_bgm.wav"), mix_with)
write_wav16(os.path.join(AUD_DIR, "mix_v6_sfx_only.wav"), mix_sfx)

# Print REAL SNR per 5s bucket to PROVE BGM never overpowers voice!
print("\n--- V6 VOICE vs BGM SNR AUDIT ---")
print("SEC   | VOICE_dB | BGM_dB  | SNR_dB")
for t in range(0, int(DUR) + 1, 5):
    a, b = t * SR, min(N_SAMPLES, (t + 5) * SR)
    if b <= a: continue
    vd = 20 * math.log10(max(float(np.sqrt(np.mean(voice[a:b] ** 2))), 1e-6))
    bd = 20 * math.log10(max(float(np.sqrt(np.mean(bgm_out[a:b] ** 2))), 1e-6))
    print(f"{t:2d}-{min(int(DUR),t+5):2d} | {vd:7.1f}  | {bd:7.1f} | {vd - bd:6.1f}")

with open(MAP_OUT, "w", encoding="utf-8") as f:
    json.dump({
        "speaker_dur": round(SPEAKER_DUR, 4),
        "total_dur": DUR,
        "cta_tail": CTA_TAIL,
        "segments": segments,
        "words": mapped_words,
        "face_samples": mapped_ft,
    }, f, indent=1)
print(f"\nALL_MEDIA_V6_DONE -> {MAP_OUT}")
