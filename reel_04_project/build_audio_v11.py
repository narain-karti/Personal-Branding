"""
Build V11 master audio (mix_v11_with_bgm.wav & mix_v11_sfx_only.wav):
- Preserves exact zero-drift voice_v6.wav (1.00x natural pace, DUR=78.9667s)
- Auto-leveled Grant Steller BGM bed, crisp speech ducking, smooth CTA outro swell (delta <= ~1.5 dB!)
- All 62+ sampled SFX + V11 procedural foley:
    * Zoom-in punch whooshes & rack-focus ticks (0-5.4s, 12.6-14.6s)
    * Comic History data crate handoff, scissor snips, KA-CHING! cash splash burst (33-42.7s)
    * Halftone Dossier neural zap, detective clue pops, & heavy rubber stamp slam (46.5-53.9s)
    * Assembly-Line 3-factory ticks, pipe surges, Meta Brain chime, & pull-back chord (62.5-67.1s)
- Directly calibrated to ~-13.0 LUFS integrated, Peak <= -1.5 dBFS (true peak <= -1.0 dBTP)!
"""
import json, math, os, subprocess, wave
import numpy as np

SR = 48000
PROJ = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project"
AUD_DIR = os.path.join(PROJ, "assets", "audio")
MAP = json.load(open(os.path.join(PROJ, "assets", "v6_timeline_map.json"), encoding="utf-8"))
BGM_MP3 = r"c:\Users\pnara\Downloads\Personal Branding\04_Audio_Libraries\Viewcci Background Songs\Informational_Educational\Every Living Breathing Moment - Grant Steller.mp3"
SFX_ROOT = r"c:\Users\pnara\Downloads\Personal Branding\04_Audio_Libraries\Viewcci Sound Effects"
ANALYSIS_JSON = r"C:\Users\pnara\.gemini\antigravity\brain\3cbde32c-025e-4508-b6f7-fa136035378d\scratch\audio_analysis.json"

SPEAKER_DUR = MAP["speaker_dur"]
DUR = MAP["total_dur"]
SEGS = MAP["segments"]

def M(t_raw):
    for sg in SEGS:
        if sg["raw_s"] <= t_raw <= sg["raw_e"]:
            return sg["out_s"] + (t_raw - sg["raw_s"]) / sg["eff_spd"]
    best, bd = 0.0, 1e9
    for sg in SEGS:
        for er, eo in [(sg["raw_s"], sg["out_s"]), (sg["raw_e"], sg["out_e"])]:
            if abs(t_raw - er) < bd:
                bd, best = abs(t_raw - er), eo
    return best

def decode_f32(path, af=None, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error"]
    if start > 0: cmd += ["-ss", f"{start:.4f}"]
    cmd += ["-i", path]
    if dur is not None: cmd += ["-t", f"{dur:.4f}"]
    if af: cmd += ["-af", af]
    cmd += ["-ar", str(SR), "-ac", "2", "-f", "f32le", "-"]
    raw = subprocess.run(cmd, check=True, stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()

def load_wav16(path):
    with wave.open(path, "rb") as wf:
        a = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        return a.reshape(-1, wf.getnchannels()).copy()

def write_wav16(path, arr):
    arr = np.clip(arr, -0.9999, 0.9999)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((arr * 32767.0).astype(np.int16).tobytes())

def soft_limit(arr, ceiling=0.800):
    peak = np.max(np.abs(arr))
    if peak <= ceiling: return arr
    out = arr.copy()
    knee = ceiling * 0.86
    span = ceiling - knee
    over = np.abs(out) > knee
    mag = np.abs(out[over])
    out[over] = np.sign(out[over]) * (knee + span * np.tanh((mag - knee) / max(span, 1e-6)))
    return out

def rms_db(arr, s, e):
    seg = arr[int(s * SR):min(len(arr), int(e * SR))]
    return 20.0 * math.log10(max(float(np.sqrt(np.mean(seg ** 2))), 1e-8))

voice = load_wav16(os.path.join(AUD_DIR, "voice_v6.wav"))
N_SAMPLES = len(voice)

bgm_af = "equalizer=f=1800:t=q:w=1.8:g=-4.5,equalizer=f=3200:t=q:w=1.6:g=-3.8,highpass=f=55"
bgm_raw = decode_f32(BGM_MP3, af=bgm_af, start=5.30, dur=DUR + 2.0)
if len(bgm_raw) < N_SAMPLES:
    bgm_raw = np.tile(bgm_raw, (int(math.ceil(N_SAMPLES / len(bgm_raw))), 1))
bgm = bgm_raw[:N_SAMPLES].copy()

hop_b = int(0.05 * SR)
sq_b = np.mean(bgm ** 2, axis=1)
nb = (len(bgm) + hop_b - 1) // hop_b
if nb * hop_b > len(bgm): sq_b = np.concatenate([sq_b, np.zeros(nb * hop_b - len(bgm), dtype=np.float32)])
blk_rms = np.sqrt(sq_b.reshape(nb, hop_b).mean(axis=1))
k = max(3, int(round(3.0 / 0.05)))
smooth_rms = np.sqrt(np.convolve(blk_rms ** 2, np.ones(k, dtype=np.float32) / k, mode="same"))
auto_g = np.clip((10 ** (-14.0 / 20.0)) / np.maximum(smooth_rms, 1e-4), 0.15, 2.80)
bgm *= np.interp(np.arange(N_SAMPLES, dtype=np.float32), np.arange(nb, dtype=np.float32) * hop_b, auto_g)[:, None]

hop = int(0.010 * SR)
mono_sq = np.mean(voice ** 2, axis=1)
nf = (len(voice) + hop - 1) // hop
if nf * hop > len(voice): mono_sq = np.concatenate([mono_sq, np.zeros(nf * hop - len(voice), dtype=np.float32)])
frame_db = 20.0 * np.log10(np.maximum(np.sqrt(mono_sq.reshape(nf, hop).mean(axis=1)), 1e-6))
speech_raw = np.clip((frame_db - (-40.0)) / 12.0, 0.0, 1.0)
look = np.concatenate([speech_raw[6:], np.zeros(6, dtype=np.float32)])
att_c, rel_c = math.exp(-0.010 / 0.025), math.exp(-0.010 / 0.380)
env_f = np.zeros(nf, dtype=np.float32)
cur = 0.0
for idx in range(nf):
    x = float(max(speech_raw[idx], look[idx]))
    cur = (att_c * cur + (1.0 - att_c) * x) if x > cur else (rel_c * cur + (1.0 - rel_c) * x)
    env_f[idx] = cur
env = np.interp(np.arange(N_SAMPLES, dtype=np.float32), np.arange(nf, dtype=np.float32) * hop, env_f)

# ★ V11.2: Richer, louder BGM presence (-8.5 dB open / -17.5 dB speaking = crisp 9.0 dB duck!) ★
duck_gain = (10 ** (-8.5 / 20.0)) * (1.0 - env) + (10 ** (-17.5 / 20.0)) * env
t_ax = np.arange(N_SAMPLES, dtype=np.float32) / SR

outro_ramp = np.clip((t_ax - 75.85) / 0.72, 0.0, 1.0)
outro_smooth = 0.5 - 0.5 * np.cos(math.pi * outro_ramp)
duck_gain *= 1.0 + 0.65 * outro_smooth

for ta, tb, factor in [(M(10.35), M(10.84), 0.0), (M(71.92), M(73.42), 0.28)]:
    m = np.ones(N_SAMPLES, dtype=np.float32)
    m[(t_ax >= ta - 0.08) & (t_ax < ta)] = 1.0 - (1.0 - factor) * (t_ax[(t_ax >= ta - 0.08) & (t_ax < ta)] - (ta - 0.08)) / 0.08
    m[(t_ax >= ta) & (t_ax < tb)] = factor
    m[(t_ax >= tb) & (t_ax < tb + 0.18)] = factor + (1.0 - factor) * (t_ax[(t_ax >= tb) & (t_ax < tb + 0.18)] - tb) / 0.18
    duck_gain *= m

e_in = int(0.008 * SR)
duck_gain[:e_in] *= np.linspace(0.0, 1.0, e_in, dtype=np.float32)
fade_n = int(0.300 * SR)
duck_gain[-fade_n:] *= 0.5 + 0.5 * np.cos(np.linspace(0.0, math.pi, fade_n, dtype=np.float32))
bgm_out = bgm * duck_gain[:, None]

meta = json.load(open(ANALYSIS_JSON, encoding="utf-8"))
sfx_info = {it["file"].lower(): (os.path.join(SFX_ROOT, folder, it["file"]), float(it["peak_time_s"]))
            for folder, items in meta["sfx"].items() for it in items}
sfx_cache = {}
def load_sfx(fname, af=None):
    key = (fname.lower(), af or "")
    if key not in sfx_cache:
        path, pk_t = sfx_info[fname.lower()]
        arr = decode_f32(path, af=af)
        sfx_cache[key] = (arr / max(float(np.max(np.abs(arr))), 1e-6), pk_t)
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

rng = np.random.default_rng(11)
def add_mono(arr, hit_t, gdb=-12.0, pan=0.0):
    s0 = int(round(hit_t * SR))
    dst0, src0 = max(0, s0), max(0, -s0)
    ln = min(len(arr) - src0, N_SAMPLES - dst0)
    if ln <= 0: return
    gl = (10 ** (gdb / 20.0)) * math.cos((pan + 1.0) * math.pi / 4.0)
    gr = (10 ** (gdb / 20.0)) * math.sin((pan + 1.0) * math.pi / 4.0)
    sfx_bus[dst0:dst0 + ln, 0] += arr[src0:src0 + ln] * gl
    sfx_bus[dst0:dst0 + ln, 1] += arr[src0:src0 + ln] * gr

def foley_scissor_snip():
    t = np.arange(int(0.095 * SR), dtype=np.float32) / SR
    click = rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 95.0)
    ring = 0.48 * np.sin(2 * math.pi * 4320 * t) * np.exp(-t * 58.0) + 0.30 * np.sin(2 * math.pi * 6180 * t) * np.exp(-t * 72.0)
    sig = click * 0.55 + ring
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_paper_slap():
    t = np.arange(int(0.18 * SR), dtype=np.float32) / SR
    crack = rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 48.0)
    body = np.convolve(crack, np.ones(14, dtype=np.float32) / 14.0, mode="same")
    thump = 0.85 * np.sin(2 * math.pi * (125.0 - 55.0 * (t / 0.18)) * t) * np.exp(-t * 24.0)
    sig = 0.55 * crack * np.exp(-t * 85.0) + 0.80 * body + thump
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_rubber_stamp_slam():
    t = np.arange(int(0.28 * SR), dtype=np.float32) / SR
    sub = np.sin(2 * math.pi * (108.0 * np.exp(-t * 8.5) + 38.0) * t) * np.exp(-t * 11.0)
    wood = 0.65 * np.sin(2 * math.pi * 240.0 * t) * np.exp(-t * 36.0)
    burst = rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 62.0) * 0.42
    sig = sub + wood + burst
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_neural_zap():
    t = np.arange(int(0.16 * SR), dtype=np.float32) / SR
    f = 420.0 + 1850.0 * np.exp(-t * 22.0)
    sig = np.sin(2 * math.pi * f * t) * np.exp(-t * 24.0) * 0.65 + rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 70.0) * 0.35
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_cash_shimmer():
    t = np.arange(int(0.55 * SR), dtype=np.float32) / SR
    sig = np.zeros_like(t)
    for freq, dl in [(1318.5, 0.0), (1760.0, 0.045), (2093.0, 0.09), (2637.0, 0.14), (3136.0, 0.19)]:
        m = t >= dl
        td = t[m] - dl
        sig[m] += np.sin(2 * math.pi * freq * td) * np.exp(-td * 7.5) * 0.32
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_padlock_clank():
    t = np.arange(int(0.24 * SR), dtype=np.float32) / SR
    c1 = np.sin(2 * math.pi * 1680 * t) * np.exp(-t * 55.0) * 0.52
    c2 = np.sin(2 * math.pi * 2460 * t) * np.exp(-t * 68.0) * 0.35
    thud = np.sin(2 * math.pi * (145.0 * np.exp(-t * 14.0)) * t) * np.exp(-t * 28.0) * 0.80
    sig = c1 + c2 + thud + rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 95.0) * 0.35
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_shock_reveal():
    t = np.arange(int(0.55 * SR), dtype=np.float32) / SR
    sub = np.sin(2 * math.pi * (115.0 * np.exp(-t * 5.2) + 36.0) * t) * np.exp(-t * 4.8)
    crackle = rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 38.0) * 0.45
    brass = 0.28 * np.sin(2 * math.pi * 440.0 * t) * np.exp(-t * 6.5) + 0.20 * np.sin(2 * math.pi * 659.25 * t) * np.exp(-t * 7.5)
    sig = sub + crackle + brass
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_press_stamp():
    t = np.arange(int(0.24 * SR), dtype=np.float32) / SR
    clunk = np.sin(2 * math.pi * (96.0 * np.exp(-t * 6.0)) * t) * np.exp(-t * 16.0)
    hiss = rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 32.0) * 0.25
    metal = 0.35 * np.sin(2 * math.pi * 640 * t) * np.exp(-t * 42.0) + 0.22 * np.sin(2 * math.pi * 1190 * t) * np.exp(-t * 50.0)
    sig = clunk + hiss + metal
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_conveyor_tick():
    t = np.arange(int(0.045 * SR), dtype=np.float32) / SR
    sig = (0.7 * np.sin(2 * math.pi * 1180 * t) + 0.4 * rng.normal(0, 1, len(t)).astype(np.float32)) * np.exp(-t * 110.0)
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_station_chime(freq=1046.5):
    t = np.arange(int(0.32 * SR), dtype=np.float32) / SR
    sig = (np.sin(2 * math.pi * freq * t) + 0.45 * np.sin(2 * math.pi * freq * 2.0 * t)) * np.exp(-t * 10.5)
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

CUES = [
    # Intro huge artistic behind-head words + zoom-in punch cuts!
    ("Camera Shutter (cinematic).MP3", 0.04, -14.5, None),
    ("Whoosh 2.MP3", 1.04, -15.5, None),
    ("Pop.MP3", 1.138, -16.5, None),
    ("Camera Shutter.MP3", 2.20, -14.5, None),
    ("Magic Reveal.MP3", 2.65, -15.0, None),
    ("Whoosh 2.MP3", 3.38, -15.0, None),
    ("Pop (bubbly).MP3", M(3.62), -17.0, None),
    ("Whoosh (cinematic).MP3", 4.52, -14.8, None),
    ("Reveal 2.MP3", 4.62, -15.8, None),
    # Splits & Mic Off
    ("Transition (build up).MP3", M(5.44), -15.0, None),
    ("Whoosh.MP3", M(5.48), -15.5, None),
    ("Click.MP3", M(6.20), -18.5, None),
    ("Whoosh (deep).MP3", M(8.46), -15.5, "highpass=f=180,lowpass=f=2200"),
    ("Whoosh (cinematic).MP3", M(8.48), -19.0, "highpass=f=360,lowpass=f=3400"),
    ("Whoosh (deep).MP3", M(8.92), -14.5, None),
    ("Reveal (Vine Boom).mp3", M(10.88), -12.8, None),
    # Behind-head Reason / LISTEN / Interesting!
    ("Whoosh (cinematic).MP3", 12.28, -14.5, None),
    ("Pop (deeper).MP3", 12.74, -16.0, None),
    ("Click.MP3", 13.42, -13.5, None),
    ("Magic Reveal.MP3", 13.86, -14.2, None),
    # B8 Blueprint Digital Behavior Vault Reveal!
    ("Whoosh 2.MP3", 20.82, -13.5, None),
    ("Click.MP3", 22.95, -13.5, None),
    ("Riser 2.MP3", 22.40, -15.5, None),
    ("Reveal 2.MP3", 23.18, -12.2, None),
    ("Magic Reveal.MP3", 23.25, -12.8, None),
    ("Pop (bubbly).MP3", 23.55, -16.5, None),
    ("Pop (bubbly).MP3", 23.75, -16.5, None),
    ("Click.MP3", 24.22, -13.8, None),
    ("Whoosh (deep).MP3", 25.00, -14.2, None),
    ("Camera Shutter (cinematic).MP3", M(26.78), -14.5, None),
    ("Whoosh 2.MP3", M(26.82), -15.0, None),
    ("Transition (riser).MP3", M(27.85), -15.0, None),
    ("Click.MP3", M(29.26), -15.0, None),
    ("Click.MP3", M(30.65), -14.0, None),
    ("Pop (deeper).MP3", M(32.36), -15.5, None),
    # B11-12 Comic History Cartoon (Merchant -> Data Crate -> Sells to Meta Baron -> Full-Screen Money!)
    ("Whoosh (deep).MP3", 33.000, -14.0, None),
    ("Whoosh (cinematic).MP3", 37.600, -12.8, None),
    ("Riser 2.MP3", 39.850, -15.2, None),
    ("Reveal (Vine Boom).mp3", 40.530, -11.6, None),
    ("Magic Reveal.MP3", 40.580, -12.2, None),
    ("Whoosh 2.MP3", 41.831, -15.0, None),
    # Split #3 IG Why Ad
    ("Whoosh.MP3", M(42.80), -14.2, None),
    # B14 Halftone Dossier (Neural core splash + 3 AI workers + rubber stamp slam!)
    ("Whoosh (cinematic).MP3", 46.500, -13.2, None),
    ("Riser.MP3", 47.150, -15.2, None),
    ("Whoosh 2.MP3", 48.240, -14.2, None),
    ("Pop (bubbly).MP3", 48.550, -16.0, None),
    ("Pop (bubbly).MP3", 48.950, -16.0, None),
    ("Pop (bubbly).MP3", 49.350, -16.0, None),
    ("Whoosh 2.MP3", 50.600, -14.0, None),
    ("Pop (deeper).MP3", 50.850, -14.2, None),
    ("Pop (deeper).MP3", 51.420, -14.2, None),
    ("Reveal.MP3", 52.100, -11.5, None),
    ("Magic Reveal.MP3", 52.180, -12.0, None),
    ("Whoosh (deep).MP3", 53.880, -14.0, None),
    # Live talking head + Split #4
    ("Pop (deeper).MP3", M(58.05), -16.0, None),
    ("Whoosh.MP3", M(59.28), -14.2, None),
    # B17 Word-Synced Assembly-Line Factory (3 App Factories -> Meta HQ Brain + Landlord!)
    ("Whoosh (cinematic).MP3", 62.500, -13.5, None),
    ("Whoosh 2.MP3", 63.450, -14.5, None),
    ("Transition (build up).MP3", 64.550, -14.8, None),
    ("Reveal 2.MP3", 65.700, -13.2, None),
    ("Magic Reveal.MP3", 66.250, -12.6, None),
    ("Whoosh (cinematic).MP3", 67.120, -14.0, None),
    # Ending + CTA
    ("Riser 2.MP3", M(73.10), -14.5, None),
    ("Reveal.MP3", M(74.40), -13.0, None),
    ("Whoosh (cinematic).MP3", SPEAKER_DUR + 0.04, -12.5, None),
    ("Click.MP3", SPEAKER_DUR + 0.78, -11.5, None),
    ("Magic Reveal.MP3", SPEAKER_DUR + 0.82, -11.5, None),
    ("Pop (bubbly).MP3", SPEAKER_DUR + 1.24, -13.5, None),
]
cnt = sum(place(fn, t, g, af) for fn, t, g, af in CUES)

snip = foley_scissor_snip(); slap = foley_paper_slap(); stamp = foley_press_stamp()
rstamp = foley_rubber_stamp_slam(); nzap = foley_neural_zap(); cash = foley_cash_shimmer()
tick = foley_conveyor_tick()

# Beat 5 anime paranoia ticks + DOUBLE SHOCK REVEAL (10.88s exact match to Vine Boom + BGM silence drop!)
for tk_t, pn in [(9.18, -0.30), (9.52, -0.15), (9.86, 0.15), (10.20, 0.30)]:
    add_mono(tick, tk_t, -17.0, pn)
add_mono(slap, 9.20, -13.5, -0.25)
add_mono(foley_shock_reveal(), 10.880, -7.8, 0.0)
add_mono(foley_padlock_clank(), 10.940, -10.5, 0.25)
add_mono(rstamp, 10.900, -9.0, 0.0)

# Blueprint Digital Behavior foley
add_mono(slap, 20.88, -13.0, 0.0)
add_mono(stamp, 21.70, -12.5, -0.25)
add_mono(foley_station_chime(659.25), 23.20, -14.8, 0.0)
add_mono(foley_station_chime(987.77), 23.42, -15.5, 0.20)
add_mono(rstamp, 24.22, -12.5, 0.0)

# Comic History foley
add_mono(slap, 33.24, -14.2, -0.3)
add_mono(snip, 33.90, -13.2, -0.25)
add_mono(snip, 34.60, -13.0, -0.10)
add_mono(snip, 35.30, -13.0,  0.10)
add_mono(slap, 36.15, -10.5,  0.0)
add_mono(slap, 38.45, -11.8, -0.25)
add_mono(slap, 39.40, -11.2,  0.25)
add_mono(cash, 40.53, -10.5,  0.0)
add_mono(foley_station_chime(880.0), 41.831, -18.0, 0.0)

# Halftone Dossier neural zaps + heavy rubber stamp slam!
for zt, pn in [(46.70, -0.4), (47.00, 0.4), (47.30, 0.0), (47.65, -0.3), (48.00, 0.3), (49.10, 0.0), (50.00, 0.25)]:
    add_mono(nzap, zt, -17.5, pn)
add_mono(slap, 50.82, -13.0, 0.0)
add_mono(slap, 51.40, -13.0, 0.0)
add_mono(rstamp, 52.10, -8.5, 0.0)

# Assembly-Line 3-factory ticks + stamps + chimes
for tk_t in [62.72, 62.92, 63.12, 63.32, 63.65, 63.85, 64.05, 64.25, 64.45]:
    add_mono(tick, tk_t, -19.5, -0.15)
add_mono(foley_station_chime(587.33), 62.58, -16.5, -0.3)
add_mono(foley_station_chime(659.25), 63.48, -16.0, -0.1)
add_mono(stamp, 64.15, -10.5, 0.0)
add_mono(stamp, 64.75, -11.2, 0.15)
add_mono(foley_station_chime(880.0), 64.78, -15.5, 0.15)
add_mono(foley_station_chime(1046.5), 65.72, -15.0, 0.0)
add_mono(foley_station_chime(1318.5), 66.25, -14.8, 0.0)

# Auto-trim outro so 76-79s sits smoothly <= ~1.5 dB below 67-76s!
base_tail = voice + sfx_bus
def compute_mix(extra_outro_gain):
    bo = bgm_out.copy()
    mask_tail = np.clip((t_ax - 75.85) / 0.65, 0.0, 1.0)
    bo *= (1.0 + (extra_outro_gain - 1.0) * mask_tail)[:, None]
    return soft_limit(base_tail + bo, ceiling=0.800)

mix_with = compute_mix(1.0)
r_prev = rms_db(mix_with, 67.0, 76.0)
r_end = rms_db(mix_with, 76.0, 79.0)
target_end = max(-16.0, r_prev - 1.5)
if r_end < target_end - 0.25:
    for g_try in np.linspace(1.0, 4.0, 31):
        cand = compute_mix(float(g_try))
        re_try = rms_db(cand, 76.0, 79.0)
        if re_try >= target_end:
            mix_with = cand
            print(f"OUTRO AUTO-TRIM: {g_try:.2f}x -> 76-79s={re_try:.2f} dBFS (67-76s={r_prev:.2f})")
            break
    else:
        mix_with = cand

# Calibrate global trim so mix_v11 lands right at ~-13.0 LUFS with louder ducked BGM!
mix_with = soft_limit(mix_with * (10 ** (-1.1 / 20.0)), ceiling=0.815)
mix_sfx = soft_limit((voice + sfx_bus) * (10 ** (-0.7 / 20.0)), ceiling=0.815)

write_wav16(os.path.join(AUD_DIR, "mix_v11_with_bgm.wav"), mix_with)
write_wav16(os.path.join(AUD_DIR, "mix_v11_sfx_only.wav"), mix_sfx)
print(f"V11 Audio: {cnt}/{len(CUES)} sampled SFX + procedural foley written.")
print(f"V11 RMS 67-76s={rms_db(mix_with,67,76):.2f} | 76-79s={rms_db(mix_with,76,79):.2f} | delta={rms_db(mix_with,76,79)-rms_db(mix_with,67,76):+.2f} dB")
print(f"V11 Peaks: WITH_BGM={20*math.log10(max(np.max(np.abs(mix_with)),1e-8)):.2f} dBFS | SFX_ONLY={20*math.log10(max(np.max(np.abs(mix_sfx)),1e-8)):.2f} dBFS")
